from engine import *
import random
accent = '#ffb300'
prog = 0
P = isop
WALLH = 2.4
BLOCKS = [(0, 0, 10, 3.2), (0, 3.2, 3.2, 6.8), (6.8, 3.2, 10, 6.8), (0, 6.8, 10, 10)]
TW = (6.8, 0.7, 8.6, 2.5)   # tower footprint on back block
TOWH = 4.6
rnd = random.Random(7)
SPECK = [(rnd.random(), rnd.random()) for _ in range(40)]

def setiso(): ISO.update(cx=540, oy=930, s=54, ky=0.55, kz=1.0)

def background(c, gt):
    setiso()
    sky(c, '#f2a65a', '#fde6c3')
    sun(c, 0.1 + gt * 0.8, '#fff3b0', 70)
    setc(c, '#3aa0c8'); c.rectangle(0, 760, W, 70); c.fill()
    setc(c, '#ffffff', 0.35); c.rectangle(0, 760, W, 4); c.fill()
    hills(c, '#e9c98f', 900, 120, 1.3, 0.8)
    ground(c, '#e8c98f', '#c79f62', 880)
    palm(c, 60, 1200, 420, '#4f8a2b'); palm(c, 1010, 1900, 380, '#4f8a2b')

def speck_face(c, pts, al):
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = pts
    setc(c, '#b39a72', 0.55 * al)
    for u, v in SPECK:
        x = ax + (bx - ax) * u + (dx - ax) * v; y = ay + (by - ay) * u + (dy - ay) * v
        c.arc(x, y, 3.5, 0, 2 * math.pi); c.fill()

def block(c, x0, y0, x1, y1, z0, z1, top='#efe0c2'):
    isobox(c, x0, y0, x1, y1, z0, z1, top, '#dcc6a0', '#c9b088', '#a89070')
    speck_face(c, [P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)], 1)
    speck_face(c, [P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)], 1)

def L1(c, a, t):
    n = int(a * 9 + 0.001)
    for i in range(n):
        x = 10.8 + (i % 3) * 0.55; y = 7.4 + (i // 3) * 0.6; z = (i // 6) * 0.3
        isobox(c, x, y, x + 0.5, y + 0.45, 0, 0.35, '#f3e7cf', '#dccbab', '#cbb895', '#a89070')
    if a > 0.5:
        al = (a - 0.5) * 2; x, y = P(11.5, 9.8, 0)
        setc(c, '#eeeeee', al); c.rectangle(x - 26, y - 60, 52, 60); c.fill(); setc(c, '#9e9e9e', al); c.set_line_width(3); c.rectangle(x - 26, y - 60, 52, 60); c.stroke()

def L2(c, a, t):
    for i, (x0, y0, x1, y1) in enumerate(BLOCKS):
        f = ease(a * 1.6 - i * 0.2)
        if f > 0: block(c, x0, y0, x1, y1, 0, WALLH * f + 0.01)
    if a > 0.92:
        al = (a - 0.92) / 0.08
        for x in (1.3, 4.5, 7.6):
            fillpoly(c, [P(x, 10, 0), P(x + 1.1, 10, 0), P(x + 1.1, 10, 1.6), P(x, 10, 1.6)] if x == 4.5 else [P(x, 10, 1.0), P(x + 0.7, 10, 1.0), P(x + 0.7, 10, 1.8), P(x, 10, 1.8)], '#5d4037', al)

def L3(c, a, t):
    for (x0, y0, x1, y1) in BLOCKS:
        f = ease(a * 1.5)
        pts = [P(x0, y0, WALLH), P(x1, y0, WALLH), P(x1, y1, WALLH), P(x0, y1, WALLH)]
        fillpoly(c, pts, '#c7a56a', f)
        setc(c, '#a3824a', f); c.set_line_width(2)
        for k in range(1, 10):
            u = k / 10
            c.move_to(*P(x0 + (x1 - x0) * u, y0, WALLH)); c.line_to(*P(x0 + (x1 - x0) * u, y1, WALLH))
        c.stroke()
        # beam ends on front faces
        bf = ease(a * 2 - 0.4)
        if bf > 0 and y1 == 10:
            for k in range(12):
                x = x0 + 0.4 + k * 0.8
                px, py = P(x, 10, WALLH - 0.3); setc(c, '#5d4037', bf); c.arc(px, py, 6, 0, 2 * math.pi); c.fill()
        if bf > 0 and x1 == 10:
            for k in range(12):
                y = y0 + 0.4 + k * 0.8
                if y < y1:
                    px, py = P(10, y, WALLH - 0.3); setc(c, '#5d4037', bf); c.arc(px, py, 6, 0, 2 * math.pi); c.fill()

def L4(c, a, t):
    al = ease(a)
    x, y = P(5, 5, 0)
    shadow_ellipse(c, x, y, 70 * al + 1, 24, 0.25 * al)
    if al > 0.05:
        c.save(); c.translate(x, y); c.scale(al, al); palm(c, 0, 0, 230, '#3f7f2a'); c.restore()

def tower(c, h, open_al):
    x0, y0, x1, y1 = TW
    block(c, x0, y0, x1, y1, WALLH, WALLH + h)
    if open_al > 0:
        zt = WALLH + h
        for k in range(2):   # slots on front (y1) and right (x1) faces
            xa = x0 + 0.25 + k * 0.85
            fillpoly(c, [P(xa, y1, zt - 2.0), P(xa + 0.45, y1, zt - 2.0), P(xa + 0.45, y1, zt - 0.3), P(xa, y1, zt - 0.3)], '#3e2a1c', open_al)
            ya = y0 + 0.25 + k * 0.85
            fillpoly(c, [P(x1, ya, zt - 2.0), P(x1, ya + 0.45, zt - 2.0), P(x1, ya + 0.45, zt - 0.3), P(x1, ya, zt - 0.3)], '#3e2a1c', open_al)
        # crenellations
        for k in range(4):
            xa = x0 + k * 0.6
            isobox(c, xa, y1 - 0.25, xa + 0.3, y1, zt, zt + 0.3, '#efe0c2', '#dcc6a0', '#c9b088')

def L5(c, a, t):
    tower(c, TOWH * ease(a) + 0.01, ease(a * 3 - 2))

def arrow(c, x0, y0, x1, y1, col, al, ph):
    c.set_line_width(12); setc(c, col, al); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_dash([30, 22], -ph * 52); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); c.set_dash([])
    ang = math.atan2(y1 - y0, x1 - x0)
    fillpoly(c, [(x1 + 26 * math.cos(ang), y1 + 26 * math.sin(ang)), (x1 + 22 * math.cos(ang + 2.3), y1 + 22 * math.sin(ang + 2.3)), (x1 + 22 * math.cos(ang - 2.3), y1 + 22 * math.sin(ang - 2.3))], col, al)

def L6(c, a, t):
    al = ease(a)
    x0, y0, x1, y1 = TW; zt = WALLH + TOWH
    setc(c, '#5d4037', al); c.set_line_width(5)
    c.move_to(*P(x0, y0, zt)); c.line_to(*P(x1, y1, zt)); c.move_to(*P(x1, y0, zt)); c.line_to(*P(x0, y1, zt)); c.stroke()
    ph = (t * 60) % 1
    tx, ty = P((x0 + x1) / 2, (y0 + y1) / 2, zt)
    arrow(c, tx - 330, ty - 60, tx - 70, ty - 10, '#1e88e5', al, ph)
    arrow(c, tx - 20, ty + 40, tx - 20, ty + 230, '#1e88e5', al, ph)
    arrow(c, tx + 60, ty + 200, tx + 60, ty + 30, '#e53935', al, ph)
    arrow(c, tx + 80, ty - 20, tx + 320, ty - 90, '#e53935', al, ph)

layers = [L1, L2, L3, L4, L5, L6]
