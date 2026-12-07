#!/usr/bin/env python3
"""Synthesise a placeholder sound bed from a film spec: quiet pad + a tick on every hard cut + riser/impact at flash.
Pure numpy, 48 kHz stereo 16-bit WAV. This is a PLACEHOLDER bed, not Apple-grade sound design (see docs/limits.md).
usage: sound.py SPEC.json OUT.wav"""
import sys, json, wave
import numpy as np
SR = 48000
spec = json.load(open(sys.argv[1])); fn, fd = spec["fps"]
t_of = lambda f: f*fd/fn
scenes = []; f = 0
for sc in spec["scenes"]: scenes.append((f, sc)); f += sc["dur_f"]
dur = f*fd/fn; N = int(round(dur*SR)); rng = np.random.default_rng(3)
t = np.arange(N)/SR
au = spec.get("audio", {})
# pad: root + fifth + octave, slow swell, light tremolo
root = au.get("root_hz", 110.0)
pad = sum(a*np.sin(2*np.pi*root*r*t + p) for a, r, p in [(.5, 1, 0), (.3, 1.5, 1.1), (.22, 2, 2.3), (.12, 3, .4)])
env = np.minimum(1, t/2.0)*np.minimum(1, (dur-t)/1.5)
pad *= env*(0.85+0.15*np.sin(2*np.pi*0.18*t))*au.get("pad_gain", 0.10)
L = pad.copy(); R = np.roll(pad, 240)  # tiny Haas offset for width
def add(sig, at, gain, pan=0.0):
    i = int(at*SR); j = min(N, i+len(sig))
    if i >= N: return
    s = sig[:j-i]*gain
    L[i:j] += s*(1-max(0, pan)); R[i:j] += s*(1+min(0, pan))
def tick(ms=22):
    n = int(SR*ms/1000); x = rng.normal(0, 1, n)*np.exp(-np.arange(n)/(n*0.18))
    x = np.diff(x, prepend=0)  # crude high-pass
    return x/np.abs(x).max()
def impact(sec=1.4):
    n = int(SR*sec); tt = np.arange(n)/SR
    return (np.sin(2*np.pi*(46+30*np.exp(-tt*9))*tt)*np.exp(-tt*3.2)); 
def riser(sec):
    n = int(SR*sec); x = rng.normal(0, 1, n); k = np.ones(40)/40
    x = np.convolve(x, k, "same"); ramp = (np.arange(n)/n)**2.2
    return x*ramp/np.abs(x).max()
for start, sc in scenes:
    if start > 0 and sc["type"] in ("word", "type", "stack", "ui"):
        add(tick(), t_of(start), au.get("tick_gain", 0.35), pan=rng.uniform(-.3, .3))
    if sc.get("flash_f") is not None:
        at = t_of(start+sc["flash_f"]); add(riser(0.9), max(0, at-0.9), 0.25); add(impact(), at, 0.8)
    if sc["type"] == "endcard": add(impact(2.0)*0.5, t_of(start), 0.35)
out = np.stack([L, R], 1); pk = np.abs(out).max()
out = out/max(pk, 1e-9)*au.get("peak", 0.5)   # peak ~ -6 dBFS
with wave.open(sys.argv[2], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out*32767).astype("<i2").tobytes())
print(f"wrote {sys.argv[2]} {dur:.3f}s")
