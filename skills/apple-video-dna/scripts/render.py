#!/usr/bin/env python3
"""Spec-driven, frame-accurate film renderer. Python 3 + Pillow + numpy + ffmpeg. No paid services.

usage: render.py SPEC.json OUT_VIDEO_ONLY.mp4 [--frames A:B] [--png DIR]
Timing unit is the FRAME (integer). Time in seconds = frame * 1001/24000 for 23.976 fps specs.
Every effect is a pure function of (frame index, spec), so renders are deterministic.
"""
import json, sys, os, subprocess, math, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# ---------- easing ----------
def bezier(x1, y1, x2, y2):
    def f(t):
        if t <= 0: return 0.0
        if t >= 1: return 1.0
        lo, hi = 0.0, 1.0
        for _ in range(40):
            m = (lo + hi) / 2
            x = 3*(1-m)**2*m*x1 + 3*(1-m)*m*m*x2 + m**3
            if x < t: lo = m
            else: hi = m
        m = (lo + hi) / 2
        return 3*(1-m)**2*m*y1 + 3*(1-m)*m*m*y2 + m**3
    return f
EASE = {  # curves are ASSUMPTIONS: the study marks Apple's exact easings unverified
    "linear": lambda t: min(1.0, max(0.0, t)),
    "out": bezier(0.16, 1, 0.3, 1),
    "inout": bezier(0.65, 0, 0.35, 1),
    "soft": bezier(0.25, 0.1, 0.25, 1),
}
def ease(name, t): return EASE[name](t)

# ---------- fonts ----------
def font_candidates(weight):
    n = {"bold": "Bold", "semi": "SemiBold", "reg": "Regular"}[weight]
    return [f"{ROOT}/fonts/Inter-{n}.ttf",
            f"/usr/share/fonts/truetype/liberation/LiberationSans-{'Bold' if weight!='reg' else 'Regular'}.ttf",
            f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if weight!='reg' else ''}.ttf"]
_fc = {}
def font(weight, size):
    k = (weight, int(size))
    if k not in _fc:
        for p in font_candidates(weight):
            if os.path.exists(p):
                _fc[k] = ImageFont.truetype(p, int(size)); break
        else: _fc[k] = ImageFont.load_default()
    return _fc[k]

def hexc(s, a=255):
    s = s.lstrip("#"); return (int(s[0:2],16), int(s[2:4],16), int(s[4:6],16), a)

# ---------- text helpers ----------
def text_w(txt, f, track=0): return sum(f.getlength(c) for c in txt) + track*(len(txt)-1)

def draw_letters(layer, txt, f, cx, cy, color, track=0, alphas=None, dys=None, scale_x=1.0):
    """Draw txt centred at (cx,cy), per-letter alpha/offset. alphas/dys are lists per char."""
    d = ImageDraw.Draw(layer)
    w = text_w(txt, f, track); x = cx - w/2
    asc, desc = f.getmetrics(); y0 = cy - (asc+desc)/2
    for i, c in enumerate(txt):
        a = 1.0 if alphas is None else alphas[i]
        dy = 0 if dys is None else dys[i]
        if a > 0.003 and c != " ":
            col = (color[0], color[1], color[2], int(color[3]*a))
            d.text((x, y0+dy), c, font=f, fill=col)
        x += f.getlength(c) + track

# ---------- backgrounds ----------
def gradient_bg(W, H, colors, angle_deg=35, blob=None, seed=1):
    """Placeholder footage: diagonal gradient + soft glow 'object'. NOT real footage."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    a = math.radians(angle_deg)
    t = (xx*math.cos(a) + yy*math.sin(a)); t = (t - t.min())/(t.max()-t.min())
    cs = np.array([hexc(c)[:3] for c in colors], np.float32)
    seg = t*(len(cs)-1); i = np.clip(seg.astype(int), 0, len(cs)-2); fr = (seg-i)[..., None]
    img = cs[i]*(1-fr) + cs[i+1]*fr
    if blob:
        bx, by, br = blob["x"]*W, blob["y"]*H, blob["r"]*min(W, H)
        g = np.exp(-(((xx-bx)**2 + (yy-by)**2)/(2*br*br)))[..., None]
        img = img*(1-g*blob.get("k", .6)) + np.array(hexc(blob.get("color", "#ffffff"))[:3], np.float32)*g*blob.get("k", .6)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

class ClipReader:
    """Decode a user clip to W×H RGB frames via ffmpeg pipe (cover-crop, loops if short)."""
    def __init__(self, path, W, H, fps, start=0.0):
        self.path, self.W, self.H, self.fps, self.start = path, W, H, fps, start
        self._open()
    def _open(self):
        vf = f"fps={self.fps},scale={self.W}:{self.H}:force_original_aspect_ratio=increase,crop={self.W}:{self.H}"
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(self.start), "-i", self.path, "-vf", vf,
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    def next(self):
        n = self.W*self.H*3; b = self.p.stdout.read(n)
        if len(b) < n: self.p.kill(); self._open(); b = self.p.stdout.read(n)
        return Image.frombytes("RGB", (self.W, self.H), b)

# ---------- scene renderers: each returns RGB PIL image for local frame lf of dur n ----------
class Film:
    def __init__(self, spec):
        self.s = spec; self.W, self.H = spec["size"]; self.fps_n, self.fps_d = spec["fps"]
        self.fps = self.fps_n/self.fps_d
        self.theme = spec.get("theme", {})
        self.scenes = []; f = 0
        for sc in spec["scenes"]:
            sc = dict(sc); sc["start"] = f; f += sc["dur_f"]; sc["end"] = f; self.scenes.append(sc)
        self.total = f
        self.cache = {}; self.clips = {}; self.mf = None; self.cur = 0; self.manifest = {}
        rng = np.random.default_rng(spec.get("seed", 7))
        self.grain = [rng.normal(0, 1, (self.H//2, self.W//2)).astype(np.float32) for _ in range(6)]

    def log(self, sc, text, role, size, alpha, color="#f5f5f7"):
        """Manifest record for legacy scene types, so audit.py sees every drawn string. Full visibility = alpha >= 0.99."""
        if self.mf is not None and alpha > 0.002:
            self.mf.append({"id": f"{sc.get('id', sc['type'])}", "role": role, "kind": "text", "text": text, "alpha": round(alpha, 4), "size_px": round(size, 1),
                            "colors": [color.lower()], "letters_visible": len(text) if alpha >= 0.99 else 0})

    def sec(self, f): return f*self.fps_d/self.fps_n

    def base(self, sc):
        k = id(sc)
        if k not in self.cache:
            src = sc.get("bg", {"solid": "#000000"})
            if "solid" in src: img = Image.new("RGB", (self.W, self.H), hexc(src["solid"])[:3])
            elif "gradient" in src:
                g = src["gradient"]; pad = 1.0 + sc.get("push", [1, 1])[1]*0 + 0.0
                img = gradient_bg(self.W, self.H, g["colors"], g.get("angle", 35), g.get("blob"))
            else: img = None
            self.cache[k] = img
        return self.cache[k]

    def bg_frame(self, sc, lf):
        src = sc.get("bg", {"solid": "#000000"})
        if "clip" in src:
            k = id(sc)
            if k not in self.clips: self.clips[k] = ClipReader(src["clip"], self.W, self.H, self.fps, src.get("start", 0))
            img = self.clips[k].next()
        else:
            img = self.base(sc)
        z0, z1 = sc.get("push", [1.0, 1.0])
        if (z0, z1) != (1.0, 1.0):
            t = ease(sc.get("push_ease", "soft"), lf/max(1, sc["dur_f"]-1)); z = z0 + (z1-z0)*t
            cw, ch = self.W/z, self.H/z; x0, y0 = (self.W-cw)/2, (self.H-ch)/2
            img = img.resize((self.W, self.H), Image.BICUBIC, box=(x0, y0, x0+cw, y0+ch))
        return img.copy()

    def render_scene(self, sc, lf):
        t = sc["type"]; img = self.bg_frame(sc, lf).convert("RGBA")
        lay = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0)); n = sc["dur_f"]
        col = hexc(sc.get("color", self.theme.get("fg", "#f5f5f7")))
        W, H = self.W, self.H
        if t == "footage":
            for ov in sc.get("overlays", []): self.overlay(lay, ov, lf, col)
        elif t == "word":      # one big word/phrase per card (kinetic volley card)
            size = sc.get("size", 0.2*H); f = font(sc.get("weight", "bold"), size)
            txt = sc["text"]; tr = sc.get("track", -0.02*size)
            ef = sc.get("enter_f", 0); rise = sc.get("rise", 0.0)*H
            p = 1.0 if ef == 0 else ease("out", lf/ef)
            draw_letters(lay, txt, f, W/2, H/2 + (1-p)*rise, col, tr, [p]*len(txt)); self.log(sc, txt, "primary", size, p, sc.get("color", self.theme.get("fg", "#f5f5f7")))
        elif t == "type":      # lines with per-letter stagger entrance
            self.type_lines(lay, sc, lf, col)
        elif t == "stack":     # spec stack: giant numeral over small qualifier, built row by row
            rows = sc["rows"]; gap = sc.get("stagger_f", 6); y = H*sc.get("y", 0.28)
            for i, r in enumerate(rows):
                p = ease("out", (lf - i*gap)/sc.get("enter_f", 14)) if lf >= i*gap else 0
                big = font("bold", sc.get("big", 0.16*H)); sm = font("reg", sc.get("small", 0.04*H))
                draw_letters(lay, r["big"], big, W/2, y + (1-p)*0.03*H, col, -0.02*sc.get("big", 0.16*H), [p]*len(r["big"]))
                draw_letters(lay, r["small"], sm, W/2, y + big.size*0.72 + (1-p)*0.03*H, hexc(sc.get("sub", "#86868b")), 1, [p]*len(r["small"]))
                self.log(sc, r["big"], "primary", big.size, p); self.log(sc, r["small"], "secondary", sm.size, p, sc.get("sub", "#86868b"))
                y += sc.get("row_h", 0.27)*H
        elif t == "ui":        # code-drawn UI vignette: window card with typed lines + progress bar
            self.ui_card(lay, sc, lf)
        elif t == "endcard":
            p = ease("inout", (lf - sc.get("delay_f", 8))/sc.get("fade_f", 24)) if lf >= sc.get("delay_f", 8) else 0
            f = font("semi", sc.get("size", 0.07*H)); draw_letters(lay, sc["logo"], f, W/2, H*0.46, col, 2, [p]*len(sc["logo"])); self.log(sc, sc["logo"], "primary", f.size, p)
            if sc.get("legal"):
                fl = font("reg", 0.022*H); draw_letters(lay, sc["legal"], fl, W/2, H*0.9, hexc("#86868b"), 0.5, [p*0.9]*len(sc["legal"])); self.log(sc, sc["legal"], "tertiary", fl.size, p, "#86868b")
        elif t == "layers":
            import layers
            img = layers.render(self, sc, lf, Image.alpha_composite(img, lay), (hexc, font, text_w, ease), self.mf, self.cur)
            lay = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        else: raise SystemExit(f"unknown scene type {t}")
        img = Image.alpha_composite(img, lay).convert("RGB")
        # transitions inside the scene
        fi, fo = sc.get("fade_in_f", 0), sc.get("fade_out_f", 0)
        a = 1.0
        if fi and lf < fi: a = min(a, lf/fi)
        if fo and lf >= n-fo: a = min(a, (n-1-lf)/fo)
        if a < 1.0: img = Image.blend(Image.new("RGB", img.size, (0, 0, 0)), img, max(0.0, a))
        # single-frame flash insert (study: Mac Studio f79 pattern)
        if sc.get("flash_f") is not None and lf == sc["flash_f"]:
            img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), 0.85)
        return img

    def overlay(self, lay, ov, lf, col):
        f = font(ov.get("weight", "semi"), ov.get("size", 0.06*self.H)); a0 = ov.get("in_f", 0)
        p = ease("out", (lf - a0)/ov.get("enter_f", 16)) if lf >= a0 else 0
        self.log({"id": "overlay", "type": "footage"}, ov["text"], "primary", f.size, p, ov.get("color", "#f5f5f7"))
        draw_letters(lay, ov["text"], f, self.W*ov.get("x", .5), self.H*ov.get("y", .5) + (1-p)*0.02*self.H, hexc(ov.get("color", "#f5f5f7")), ov.get("track", 0), [p]*len(ov["text"]))

    def type_lines(self, lay, sc, lf, col):
        lines = sc["lines"]; size = sc.get("size", 0.11*self.H); f = font(sc.get("weight", "bold"), size)
        lh = sc.get("line_h", 1.12)*size; y = self.H/2 - lh*(len(lines)-1)/2
        stg, ent = sc.get("letter_stagger_f", 1.2), sc.get("enter_f", 14); tr = -0.02*size
        base = 0
        for L in lines:
            n = len(L); al, dy = [], []
            for i in range(n):
                p = ease("out", (lf - (base + i)*stg)/ent) if lf >= (base+i)*stg else 0
                al.append(p); dy.append((1-p)*0.35*size)
            draw_letters(lay, L, f, self.W/2, y, col, tr, al, dy); self.log(sc, L, "primary", size, min(al) if al else 0, sc.get("color", self.theme.get("fg", "#f5f5f7")))
            base += n + sc.get("line_gap_letters", 3); y += lh

    def ui_card(self, lay, sc, lf):
        W, H = self.W, self.H; d = ImageDraw.Draw(lay)
        cw, ch = W*0.56, H*0.58; x0, y0 = (W-cw)/2, (H-ch)/2
        p = ease("out", lf/12)
        y0 += (1-p)*0.03*H
        d.rounded_rectangle((x0, y0, x0+cw, y0+ch), radius=26, fill=(28, 28, 30, int(255*p)), outline=(70, 70, 74, int(255*p)), width=2)
        for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
            d.ellipse((x0+28+i*30, y0+26, x0+46+i*30, y0+44), fill=hexc(c, int(255*p)))
        mono = font("reg", 0.03*H); chars = int(lf*sc.get("cps", 1.6)); left = chars
        for j, ln in enumerate(sc.get("code", [])):
            shown = ln[:max(0, left)]; left -= len(ln)
            d.text((x0+40, y0+90+j*0.052*H), shown, font=mono, fill=hexc(sc.get("accent", "#64d2ff") if j % 2 == 0 else "#d1d1d6"))
            if left <= 0: break
        if "progress" in sc:
            q = ease("inout", lf/max(1, sc["dur_f"]-1))
            by = y0+ch-60; d.rounded_rectangle((x0+40, by, x0+cw-40, by+14), radius=7, fill=(58, 58, 60, 255))
            d.rounded_rectangle((x0+40, by, x0+40+(cw-80)*q, by+14), radius=7, fill=hexc(sc.get("accent", "#64d2ff")))

    def finish(self, img, f):
        """Film grain + soft vignette, deterministic per frame."""
        g = self.theme.get("grain", 0.0)
        if g > 0:
            a = np.asarray(img, np.float32)
            n = self.grain[f % len(self.grain)]
            n = np.kron(n, np.ones((2, 2), np.float32))[:self.H, :self.W]
            img = Image.fromarray(np.clip(a + n[..., None]*g*255, 0, 255).astype(np.uint8), "RGB")
        return img

    def frame(self, f):
        self.cur = f; self.mf = [] if self.s.get("_manifest") else None
        for sc in self.scenes:
            if sc["start"] <= f < sc["end"]:
                r = self.finish(self.render_scene(sc, f - sc["start"]), f)
                if self.mf is not None: self.manifest[f] = {"scene": sc.get("id", sc["type"]), "elements": self.mf}
                return r
        raise IndexError(f)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--frames"); ap.add_argument("--png"); ap.add_argument("--manifest", help="write per-frame element manifest JSON (layers scenes) for audit.py")
    a = ap.parse_args()
    spec = json.load(open(a.spec)); spec["_manifest"] = bool(a.manifest); film = Film(spec)
    lo, hi = (0, film.total)
    if a.frames: lo, hi = map(int, a.frames.split(":"))
    if a.png:
        os.makedirs(a.png, exist_ok=True)
        for f in range(lo, hi): film.frame(f).save(f"{a.png}/f{f:05d}.png")
        return
    W, H = film.W, film.H
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-framerate", f"{film.fps_n}/{film.fps_d}", "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
           "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", str(spec.get("crf", 16)),
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
           "-g", str(round(film.fps*2)), "-bf", "2", "-r", f"{film.fps_n}/{film.fps_d}", "-an", a.out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(lo, hi):
        p.stdin.write(film.frame(f).tobytes())
        if f % 48 == 0: print(f"frame {f}/{hi}", file=sys.stderr)
    p.stdin.close(); rc = p.wait()
    if a.manifest: json.dump(film.manifest, open(a.manifest, "w"))
    sys.exit(rc)
if __name__ == "__main__": main()
