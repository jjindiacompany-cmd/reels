import sys, importlib, json, cairo
sys.path.insert(0, '/home/claude/bfs')
from engine import *
from episodes import EPISODES
key = sys.argv[1]; progs = [float(x) for x in sys.argv[2].split(',')]
mod = importlib.import_module('s_' + key)
m = [e for e in EPISODES if e['key'].startswith(key.replace('_', '-'))][0] if False else None
ep = Episode({'part': 0}, mod)
for p in progs:
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    mod.prog = p; mod.si = 3
    c.save(); mod.background(c, 0.5); c.restore()
    c.save(); ep.structure(c, p, 0.5); c.restore()
    if hasattr(mod,'after'): mod.after(c,p,0.5,3)
    badge(c, 9, mod.accent); step_caption(c, 3, "Lay the first ring, then ramp it into a spiral", mod.accent, 1)
    surf.write_to_png(f'/home/claude/bfs/prev_{key}_{p}.png')
