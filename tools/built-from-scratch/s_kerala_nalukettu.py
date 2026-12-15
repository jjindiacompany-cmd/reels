from engine import *
accent = '#ff7043'
prog = 0
P = isop
ISO.update(cx=540, oy=900, s=56, ky=0.55, kz=1.0)
WALLH = 2.0
BLOCKS = [(0, 0, 10, 2.6, 'x'), (0, 2.6, 2.6, 7.4, 'y'), (7.4, 2.6, 10, 7.4, 'y'), (0, 7.4, 10, 10, 'x')]
CY0, CY1 = 3.4, 6.6   # courtyard

def background(c, gt):
    ISO.update(cx=540, oy=900, s=56, ky=0.55, kz=1.0)
    sky(c, '#3d97d8', '#d9f1ff')
    sun(c, 0.15 + gt * 0.7, '#fff176', 55)
    cloud(c, 80 + gt * 50, 690, 0.9); cloud(c, 820 - gt * 30, 640, 0.7)
    hills(c, '#5c9e4a', GY - 260, 160, 1.4, 1.2)
    ground(c, '#7cb342', '#4f8a2b', GY - 260)
    for x, y, h in ((70, 1120, 420), (1010, 1080, 460), (140, 1880, 380), (980, 1900, 360)):
        palm(c, x, y, h)

def L1(c, a, t):
    z = 0.45 * ease(a) + 0.01
    isobox(c, -0.4, -0.4, 10.4, 10.4, 0, z, '#bdb4a3', '#968d7c', '#857c6c')

def walls(c, a, x0, y0, x1, y1):
    z1 = 0.45 + WALLH * a
    isobox(c, x0, y0, x1, y1, 0.45, z1, '#c0643c', '#a4522f', '#8f4526', '#7a3a1f')

def L2(c, a, t):
    for i, (x0, y0, x1, y1, ax) in enumerate(BLOCKS):
        walls(c, ease(a * 1.6 - i * 0.2), x0, y0, x1, y1)
    if a > 0.9:
        al = (a - 0.9) / 0.1
        for x in (1.5, 4.2, 6.0, 8.5):   # windows on front face y=10
            fillpoly(c, [P(x, 10, 1.0), P(x + 0.8, 10, 1.0), P(x + 0.8, 10, 1.9), P(x, 10, 1.9)], '#3e2112', al)
        for y in (1.2, 8.5):
            fillpoly(c, [P(10, y, 1.0), P(10, y + 0.7, 1.0), P(10, y + 0.7, 1.9), P(10, y, 1.9)], '#3e2112', al)

def pillars():
    pts = []
    for v in (CY0, 4.6, 5.4, CY1):
        pts += [(v, CY0), (v, CY1), (CY0, v), (CY1, v)]
    return sorted(set(pts), key=lambda p: p[0] + p[1])

def L3(c, a, t):
    # verandah floor ring
    isobox(c, 2.6, 2.6, 7.4, 7.4, 0.45, 0.6, '#a1887f', '#8d6e63', '#795548')
    isobox(c, CY0, CY0, CY1, CY1, 0.3, 0.45, '#9e9e9e', '#7d7d7d', '#6d6d6d')
    hh = 0.6 + WALLH * 0.95 * ease(a)
    for (x, y) in pillars():
        isobox(c, x - 0.12, y - 0.12, x + 0.12, y + 0.12, 0.6, hh, '#7b4a22', '#5d3a1a', '#4a2c12')

def L4(c, a, t):
    al = ease(a)
    # courtyard floor glow & tulsi thara
    g = [P(CY0 + 0.15, CY0 + 0.15, 0.46), P(CY1 - 0.15, CY0 + 0.15, 0.46), P(CY1 - 0.15, CY1 - 0.15, 0.46), P(CY0 + 0.15, CY1 - 0.15, 0.46)]
    fillpoly(c, g, '#7fc4ef', 0.55 * al)
    isobox(c, 4.6, 4.6, 5.4, 5.4, 0.45, 0.45 + 0.9 * al + 0.01, '#e0e0e0', '#bdbdbd', '#a5a5a5')
    if al > 0.5:
        x, y = P(5.0, 5.0, 1.4)
        for ang in range(0, 360, 40):
            r = math.radians(ang); setc(c, '#2e7d32', al); c.arc(x + math.cos(r) * 18, y - 18 + math.sin(r) * 10, 14, 0, 2 * math.pi); c.fill()
    # sky light beam
    c.save(); poly(c, [P(CY0, CY0, 6), P(CY1, CY0, 6), P(CY1, CY1, 0.5), P(CY0, CY1, 0.5)])
    c.set_source_rgba(1, 1, 0.85, 0.18 * al); c.fill(); c.restore()
    if al > 0.3:
        x, y = P(CY1, CY0, 4.6)
        text_c(c, "nadumuttam", x + 80, y - 10, 40, '#ffffff', a=min(1, (al - 0.3) * 3) * (1 - ease(prog - 4.4)))

def roof(c, x0, y0, x1, y1, ax, h, cols, lines=None, al=1.0):
    zb = 0.45 + WALLH; zr = zb + h; o = 0.35
    if ax == 'x':
        ym = (y0 + y1) / 2
        back = [P(x0 - o, y0 - o, zb), P(x1 + o, y0 - o, zb), P(x1 + o, ym, zr), P(x0 - o, ym, zr)]
        front = [P(x0 - o, ym, zr), P(x1 + o, ym, zr), P(x1 + o, y1 + o, zb), P(x0 - o, y1 + o, zb)]
        end = [P(x1 + o, y0 - o, zb), P(x1 + o, y1 + o, zb), P(x1 + o, ym, zr)]
    else:
        xm = (x0 + x1) / 2
        back = [P(x0 - o, y0 - o, zb), P(xm, y0 - o, zr), P(xm, y1 + o, zr), P(x0 - o, y1 + o, zb)]
        front = [P(xm, y0 - o, zr), P(x1 + o, y0 - o, zb), P(x1 + o, y1 + o, zb), P(xm, y1 + o, zr)]
        end = [P(x0 - o, y1 + o, zb), P(x1 + o, y1 + o, zb), P(xm, y1 + o, zr)]
    for pts, col in ((back, cols[0]), (front, cols[1]), (end, cols[2])):
        fillpoly(c, pts, col, al)
        if lines:
            setc(c, lines, al); c.set_line_width(2.5)
            n = 9
            for i in range(1, n):
                f = i / n
                if len(pts) == 4:
                    ax_, ay = pts[0][0] + (pts[3][0] - pts[0][0]) * f, pts[0][1] + (pts[3][1] - pts[0][1]) * f
                    bx, by = pts[1][0] + (pts[2][0] - pts[1][0]) * f, pts[1][1] + (pts[2][1] - pts[1][1]) * f
                    c.move_to(ax_, ay); c.line_to(bx, by)
            c.stroke()

def L5(c, a, t):
    h = 1.7 * ease(a) + 0.01
    for (x0, y0, x1, y1, ax) in BLOCKS:
        roof(c, x0, y0, x1, y1, ax, h, ('#8d6e63', '#a1887f', '#795548'), lines='#5d4037', al=0.85)

def L6(c, a, t):
    for i, (x0, y0, x1, y1, ax) in enumerate(BLOCKS):
        al = ease(a * 1.6 - i * 0.2)
        if al > 0: roof(c, x0, y0, x1, y1, ax, 1.7, ('#9c3f1d', '#c4572b', '#a8481f'), lines='#7a2e12', al=al)

layers = [L1, L2, L3, L4, L5, L6]
