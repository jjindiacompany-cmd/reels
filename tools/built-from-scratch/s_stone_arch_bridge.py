from engine import *
accent = '#78909c'
prog = 0
CX, SPRING = 540, 1180
RI, RO = 250, 325
PL0, PL1, PR0, PR1 = 170, 290, 790, 910
WATER = 1240
DECK = SPRING - RO - 30   # road surface y
NV = 17

def background(c, gt):
    sky(c, '#5fb0e6', '#e3f4ff', WATER)
    sun(c, 0.15 + gt * 0.7, '#fff59d', 50)
    cloud(c, 90 + gt * 60, 660, 1.0); cloud(c, 800 - gt * 40, 700, 0.8)
    hills(c, '#7fb36a', 1080, 220, 1.5, 0.9)
    # banks
    fillpoly(c, [(0, DECK + 20), (PL0 + 10, DECK + 20), (PL0 + 40, WATER + 40), (0, WATER + 60)], '#6d8f3e')
    fillpoly(c, [(W, DECK + 20), (PR1 - 10, DECK + 20), (PR1 - 40, WATER + 40), (W, WATER + 60)], '#6d8f3e')
    g = cairo.LinearGradient(0, WATER, 0, H); g.add_color_stop_rgba(0, *hexc('#3f8fc4')); g.add_color_stop_rgba(1, *hexc('#1d5a85'))
    c.set_source(g); c.rectangle(0, WATER, W, H - WATER); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(4)
    for i in range(10):
        y = WATER + 40 + i * 60; x = (i * 137 + gt * 900) % (W + 200) - 100
        c.move_to(x, y); c.line_to(x + 120, y); c.stroke()
    fillpoly(c, [(0, WATER + 60), (PL0 + 40, WATER + 40), (PL0 + 10, H), (0, H)], '#5b7a33', 0.0)

def L1(c, a, t):
    h = (WATER + 40 - SPRING) * ease(a)
    for x0, x1 in ((PL0, PL1), (PR0, PR1)):
        if h > 2: stones(c, x0, WATER + 40 - h, x1 - x0, h, max(1, int(h / 42)), 3, '#b0a492', '#7d715f')

def centering(c, al, dy=0):
    if al <= 0: return
    c.save(); c.translate(0, dy)
    setc(c, '#8d6e63', al); c.set_line_width(14)
    c.arc(CX, SPRING, RI - 10, math.pi, 2 * math.pi); c.stroke()
    c.set_line_width(8)
    for k in range(1, 8):
        ang = math.pi + k * math.pi / 8
        x = CX + (RI - 10) * math.cos(ang); y = SPRING + (RI - 10) * math.sin(ang)
        c.move_to(x, y); c.line_to(x, WATER + 30)
    for k in range(1, 8, 2):
        ang = math.pi + k * math.pi / 8; ang2 = math.pi + (k + 1) * math.pi / 8
        c.move_to(CX + (RI - 10) * math.cos(ang), SPRING + (RI - 10) * math.sin(ang)); c.line_to(CX + (RI - 10) * math.cos(ang2), WATER + 30)
    c.stroke()
    c.move_to(CX - RI, SPRING); c.line_to(CX + RI, SPRING); c.stroke()
    c.restore()

def L2(c, a, t):
    rem = ease(prog - 5) if prog > 5 else 0
    if rem >= 1: return
    al = 1 - rem
    c.save()
    if a < 1:
        top = WATER + 40 - (WATER + 40 - (SPRING - RI)) * ease(a) - 20
        c.rectangle(0, top, W, H); c.clip()
    centering(c, al, rem * 220)
    c.restore()

def vous(c, i, dy=0, col='#c9bda9', edge='#7d715f'):
    a0 = math.pi + i * math.pi / NV; a1 = math.pi + (i + 1) * math.pi / NV
    pts = [(CX + RI * math.cos(a0), SPRING + RI * math.sin(a0) + dy), (CX + RO * math.cos(a0), SPRING + RO * math.sin(a0) + dy),
           (CX + RO * math.cos(a1), SPRING + RO * math.sin(a1) + dy), (CX + RI * math.cos(a1), SPRING + RI * math.sin(a1) + dy)]
    fillpoly(c, pts, col, stroke=edge, lw=4)

ORDER = []
for k in range(8): ORDER += [k, NV - 1 - k]

def L3(c, a, t):
    n = a * 16
    for j, i in enumerate(ORDER):
        f = max(0, min(1, n - j))
        if f <= 0: break
        vous(c, i, -(1 - easeout(f)) * 120)

def L4(c, a, t):
    dy = -(1 - easeout(a)) * 520
    vous(c, 8, dy, '#e6d3a8', '#8a6d3b')
    if a > 0.85:
        x, y = CX, SPRING - RO - 8
        text_c(c, "KEYSTONE", x, y - 30, 40, '#ffe082', a=(a - 0.85) / 0.15 * (1 - ease(prog - 4.3)))

def L5(c, a, t):
    f = ease(a)
    top = SPRING - (SPRING - (DECK - 50)) * f
    c.save(); c.rectangle(0, top, W, H); c.clip()
    c.save()
    c.move_to(PL0 - 40, DECK); c.line_to(PR1 + 40, DECK); c.line_to(PR1, SPRING); c.line_to(CX + RO, SPRING)
    c.arc_negative(CX, SPRING, RO, 0, math.pi); c.line_to(PL0, SPRING); c.close_path(); c.clip()
    stones(c, PL0 - 40, DECK, PR1 - PL0 + 80, SPRING - DECK, 6, 9, '#bfb29e', '#857864')
    c.restore()
    setc(c, '#6d6255'); c.rectangle(PL0 - 60, DECK - 18, PR1 - PL0 + 120, 22); c.fill()
    stones(c, PL0 - 60, DECK - 60, PR1 - PL0 + 120, 42, 1, 14, '#a99c88', '#6f6352')
    c.restore()
    for i in range(NV): vous(c, i, 0) if i != 8 else vous(c, 8, 0, '#e6d3a8', '#8a6d3b')

def L6(c, a, t):
    al = ease(a)
    # reflection shimmer under the arch
    c.save(); c.translate(CX, WATER + 10); c.scale(RI, 40); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.12 * al); c.fill()
    if al > 0.6:
        x = 120 + ((t * 2200) % 840)
        y = DECK - 60
        setc(c, '#3e2723'); c.arc(x, y - 70, 14, 0, 2 * math.pi); c.fill()
        c.set_line_width(10); c.move_to(x, y - 55); c.line_to(x, y - 22); c.stroke()
        sw = math.sin(t * 600) * 10
        c.set_line_width(8); c.move_to(x, y - 22); c.line_to(x + sw, y); c.move_to(x, y - 22); c.line_to(x - sw, y); c.stroke()

layers = [L1, L2, L3, L4, L5, L6]
