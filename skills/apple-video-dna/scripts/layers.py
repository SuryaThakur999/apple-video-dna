"""'layers' scene: free-form compositing for per-letter, per-colour, per-effect fidelity.
Each element carries role (primary|secondary|tertiary), exact text, per-letter colours, keyframed properties, effects.
Every drawn element is also logged to a manifest so audit.py can check letters, colours, effects and hierarchy per frame.
Element schema (all positions are fractions of the frame; sizes are px at 1080p height and scale with frame height):
 id, role, kind: text|rect|glow|line
 text, weight(bold|semi|reg), size, track(px), color "#rrggbb", letter_colors ["#..",..] or color_runs [{from,to,color}]
 x, y (0..1), anchor "c|l|r" (text), w,h (rect, fraction), radius, fill, outline, outline_w
 in_f, out_f (scene-local frames; out_f optional)
 enter {kind: fade|rise|letters|scale|blur|cut, f, ease, dist, stagger_f}   exit {kind: fade|cut, f}
 keys {opacity|x|y|scale|rot|blur|track: [[frame, value, ease?], ...]}   (piecewise, ease applies to the segment ending at that key)
 effects: blur (px), glow {r, k, color}, shadow {dx,dy,blur,k}
"""
import math
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

def interp(keys, lf, ease, default):
    if not keys: return default
    if lf <= keys[0][0]: return keys[0][1]
    for a, b in zip(keys, keys[1:]):
        if lf <= b[0]:
            t = (lf - a[0])/max(1e-9, b[0]-a[0]); e = b[2] if len(b) > 2 else "linear"
            return a[1] + (b[1]-a[1])*ease(e, t)
    return keys[-1][1]

def letter_colors(el, n, hexc, default):
    if "letter_colors" in el: return [hexc(c) for c in el["letter_colors"]]
    cols = [default]*n
    for r in el.get("color_runs", []):
        for i in range(r["from"], min(n, r["to"])): cols[i] = hexc(r["color"])
    return cols

def render(film, sc, lf, img, helpers, manifest=None, gframe=0):
    hexc, font, text_w, ease = helpers
    W, H = film.W, film.H; k = H/1080.0
    out = img.convert("RGBA")
    for el in sorted(sc["elements"], key=lambda e: e.get("z", 0)):
        in_f = el.get("in_f", 0); out_f = el.get("out_f", sc["dur_f"])
        if lf < in_f or lf >= out_f: continue
        t = lf - in_f; keys = el.get("keys", {})
        en = el.get("enter", {"kind": "cut"}); ex = el.get("exit", {"kind": "cut"})
        ef = max(1, en.get("f", 1)); p = 1.0 if en["kind"] == "cut" else ease(en.get("ease", "out"), t/ef)
        alpha = interp(keys.get("opacity"), lf, ease, 1.0)
        if ex["kind"] == "fade": alpha *= min(1.0, max(0.0, (out_f-1-lf)/max(1, ex.get("f", 6))))
        x = interp(keys.get("x"), lf, ease, el.get("x", .5)); y = interp(keys.get("y"), lf, ease, el.get("y", .5))
        sc_ = interp(keys.get("scale"), lf, ease, 1.0); rot = interp(keys.get("rot"), lf, ease, 0.0)
        blur = interp(keys.get("blur"), lf, ease, el.get("blur", 0.0)); track = interp(keys.get("track"), lf, ease, el.get("track", 0.0))*k
        kind = el.get("kind", "text"); dist = en.get("dist", 0.03)*H
        per_letter = None; dy = 0.0
        if en["kind"] == "fade": alpha *= p
        elif en["kind"] == "rise": alpha *= p; dy = (1-p)*dist
        elif en["kind"] == "scale": alpha *= p; sc_ *= 0.85+0.15*p
        elif en["kind"] == "blur": alpha *= p; blur += (1-p)*en.get("px", 24)
        elif en["kind"] == "letters" and kind == "text":
            n = len(el["text"]); stg = en.get("stagger_f", 1.2)
            per_letter = [ease(en.get("ease", "out"), (t - i*stg)/ef) if t >= i*stg else 0.0 for i in range(n)]
        if alpha <= 0.002 and per_letter is None: continue
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        px, py = x*W, y*H + dy; rec = {"id": el.get("id"), "role": el.get("role"), "kind": kind, "alpha": round(alpha, 4), "x": round(x, 4), "y": round(y, 4), "scale": round(sc_, 4), "blur": round(blur, 2), "rot": rot}
        if kind == "text":
            size = el["size"]*k*sc_; f = font(el.get("weight", "bold"), size); txt = el["text"]
            cols = letter_colors(el, len(txt), hexc, hexc(el.get("color", "#f5f5f7")))
            w = text_w(txt, f, track); anchor = el.get("anchor", "c")
            x0 = px - w/2 if anchor == "c" else (px if anchor == "l" else px - w)
            asc, desc = f.getmetrics(); y0 = py - (asc+desc)/2; cx = x0
            for i, c in enumerate(txt):
                a = alpha*(per_letter[i] if per_letter else 1.0)
                ldy = (1-(per_letter[i] if per_letter else 1))*en.get("dist", .35)*size if per_letter else 0
                if a > 0.003 and c != " ":
                    col = cols[i]; d.text((cx, y0+ldy), c, font=f, fill=(col[0], col[1], col[2], int(255*a)))
                cx += f.getlength(c) + track
            rec.update({"text": txt, "size_px": round(size, 1), "weight": el.get("weight", "bold"), "colors": sorted({"#%02x%02x%02x" % tuple(c[:3]) for c in cols}), "letters_visible": sum(1 for a in (per_letter or [1]*len(txt)) if a > .5)})
            if alpha*(max(per_letter) if per_letter else 1) <= .002: continue
        elif kind in ("rect", "line"):
            rw, rh = el.get("w", .2)*W*sc_, el.get("h", .1)*H*sc_ if kind == "rect" else max(2, el.get("h", .002)*H)
            fill = hexc(el.get("fill", "#1c1c1e")); fa = int(fill[3]*alpha)
            box = (px-rw/2, py-rh/2, px+rw/2, py+rh/2)
            d.rounded_rectangle(box, radius=el.get("radius", 0)*k, fill=(fill[0], fill[1], fill[2], fa),
                                outline=(hexc(el["outline"])[:3]+(fa,)) if el.get("outline") else None, width=int(el.get("outline_w", 2)))
            rec.update({"fill": el.get("fill"), "w": round(rw), "h": round(rh)})
        elif kind == "glow":
            r = el.get("r", .15)*H*sc_; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            g = np.exp(-(((xx-px)**2+(yy-py)**2)/(2*r*r)))*alpha*el.get("k", .6); c = hexc(el.get("color", "#ffffff"))
            arr = np.zeros((H, W, 4), np.uint8); arr[..., 0], arr[..., 1], arr[..., 2] = c[0], c[1], c[2]; arr[..., 3] = (g*255).astype(np.uint8)
            L = Image.fromarray(arr, "RGBA"); rec.update({"color": el.get("color")})
        if rot: L = L.rotate(-rot, center=(px, py), resample=Image.BICUBIC)
        gl = el.get("glow")
        if gl and kind != "glow":
            G = L.filter(ImageFilter.GaussianBlur(gl.get("r", 24)*k)); a = G.getchannel("A").point(lambda v: int(v*gl.get("k", .6)))
            G.putalpha(a); out = Image.alpha_composite(out, G); rec["glow"] = gl
        sh = el.get("shadow")
        if sh and kind != "glow":
            S = Image.new("RGBA", (W, H), (0, 0, 0, 0)); S.putalpha(L.getchannel("A").point(lambda v: int(v*sh.get("k", .5))))
            S = S.filter(ImageFilter.GaussianBlur(sh.get("blur", 20)*k)); S = Image.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 0)), S)
            S = S.transform(S.size, Image.AFFINE, (1, 0, -sh.get("dx", 0)*k, 0, 1, -sh.get("dy", 10)*k)); out = Image.alpha_composite(out, S); rec["shadow"] = sh
        if blur > 0.3 and kind != "glow": L = L.filter(ImageFilter.GaussianBlur(blur*k))
        out = Image.alpha_composite(out, L)
        if manifest is not None: manifest.append(rec)
    return out
