from engine import *
import random
accent = '#b3261e'
prog = 0
si = 0
VX, VY = 850, 890             # vanishing point
X0, X1 = 170, 910             # front cut
FTOP, FBOT = 1200, 1570
LV = [1570, 1470, 1375, 1285, 1200]   # layer boundaries bottom->top

def background(c, gt):
    sky(c, '#5aa9e0', '#f3e7c9', VY + 20)
    sun(c, 0.1 + gt * 0.8, '#fff3b0', 54)
    cloud(c, 120 + gt * 70, 690, 0.7); cloud(c, 800 - gt * 50, 640, 0.6)
    hills(c, '#a7b56a', VY + 30, 120, 2.4, .4); hills(c, '#8fa653', VY + 40, 60, 3.4, 2.1)
    # ruins on a hill
    setc(c, '#efe3c8')
    for k in range(5): c.rectangle(120 + k * 34, 812, 14, 62); c.fill()
    c.rectangle(110, 800, 172, 14); c.fill(); fillpoly(c, [(106, 800), (196, 764), (286, 800)], '#e4d4b2')
    ground(c, '#9db555', '#6f8a3b', VY + 20)
    for k in range(7):  # cypress rows follow the road edges
        z = 0.96 - k * .15; s = 1 - z; h = 60 + 330 * s; y = FTOP - 10 + (VY + 24 - FTOP) * z
        for sd in (-1, 1):
            xe = (X0 if sd < 0 else X1); x = xe + (VX - xe) * z + sd * (26 + 190 * s)
            setc(c, '#2f5a34'); c.save(); c.translate(x, y - h * .5); c.scale(h * .13, h * .5); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()

def front(x, y): return x
def surf_quad(y):   # road surface from front edge at level y to horizon
    return [(X0, y), (X1, y), (VX + 22, VY + 24), (VX - 22, VY + 24)]

def lvl(): return 0
def L1(c, a, t):
    f = ease(a); d = (FBOT - FTOP) * f
    # trench: dark opening with cut earth face
    q = [(X0, FTOP), (X1, FTOP), (VX + 22, VY + 24), (VX - 22, VY + 24)]
    fillpoly(c, q, mix('#9db555', '#6b4a2c', min(1, a * 3)))
    setc(c, '#7d5634'); c.rectangle(0, FTOP, W, 720 * min(1, a * 4)); c.fill()      # cutaway earth
    setc(c, '#6f8a3b'); c.rectangle(0, FTOP - 14, X0, 22); c.rectangle(X1, FTOP - 14, W - X1, 22); c.fill()
    rnd = random.Random(4); setc(c, '#94693f')
    for _ in range(110):
        x = rnd.random() * W; y = FTOP + 20 + rnd.random() * 690 * min(1, a * 4)
        c.arc(x, y, 4 + rnd.random() * 7, 0, 7); c.fill()
    fillpoly(c, [(X0, FTOP), (X1, FTOP), (X1 - 20, FTOP + d), (X0 + 20, FTOP + d)], '#4a3019')
    if 0 < a < 1:
        c.save(); c.translate(540 + 200 * math.sin(a * 12), FTOP + d); c.rotate(.5 * math.sin(a * 40)); setc(c, '#c58b4f'); c.rectangle(-7, -190, 14, 170); c.fill()
        fillpoly(c, [(-34, -40), (34, -40), (22, 24), (0, 40), (-22, 24)], '#cfd8dc'); c.restore()

def band(c, i, f, base, draw):
    yb, yt = LV[i], LV[i + 1]; y = yb - (yb - yt) * f
    c.save(); c.rectangle(X0 + 6, y, X1 - X0 - 12, yb - y + 1); c.clip(); setc(c, base); c.paint(); draw(yb, yt); c.restore()
    # surface receding at this level (seen inside trench from above)
    k = (LV[0] - y) / (LV[0] - LV[4]); yy = FTOP + 0
    setc(c, base); poly(c, surf_quad(FTOP)); c.save(); c.clip(); c.rectangle(0, VY, W, (FTOP - VY) * 1.0); c.set_source_rgba(*hexc(base, min(1, f * 1.5))[:3], min(1, f * 1.5)); c.fill()
    c.restore()

def L2(c, a, t):
    f = ease(a); rnd = random.Random(1)
    def d(yb, yt):
        for k in range(26):
            x = X0 + 10 + (k % 13) * 58 + rnd.random() * 14; y = yb - 26 - (k // 13) * 48
            c.save(); c.translate(x + 24, y); c.rotate(rnd.random() - .5); c.scale(34, 25); c.arc(0, 0, 1, 0, 7); c.restore(); setc(c, rnd.choice(['#9a9288', '#857d73', '#aaa298'])); c.fill_preserve(); setc(c, '#5b544c'); c.set_line_width(3); c.stroke()
    band(c, 0, f, '#6b6259', d)

def L3(c, a, t):
    f = ease(a); rnd = random.Random(2)
    def d(yb, yt):
        for _ in range(150):
            x = X0 + rnd.random() * (X1 - X0); y = yt + rnd.random() * (yb - yt); r = 7 + rnd.random() * 8
            fillpoly(c, [(x, y - r), (x + r, y), (x + r * .4, y + r), (x - r, y + r * .5)], rnd.choice(['#8f7b66', '#b9a58b', '#a3522f', '#776654']))
    band(c, 1, f, '#d6c8ad', d)

def L4(c, a, t):
    f = ease(a); rnd = random.Random(3)
    def d(yb, yt):
        for _ in range(420):
            x = X0 + rnd.random() * (X1 - X0); y = yt + rnd.random() * (yb - yt)
            setc(c, rnd.choice(['#c9743f', '#f2dc9c', '#b98f4d', '#8c6d3b'])); c.arc(x, y, 2 + rnd.random() * 4, 0, 7); c.fill()
    band(c, 2, f, '#dfb968', d)

_rows = None
def rows():
    global _rows
    if _rows is None:
        rnd = random.Random(7); _rows = []
        z = 0.0; r = 0
        while z < .985:
            z2 = z + (1 - z) * .16; n = 7; cuts = [0] + sorted((k + (rnd.random() - .5) * .45) / n for k in range(1, n)) + [1]
            _rows.append((z, z2, cuts, [rnd.choice(['#8b8f96', '#7b7f87', '#9a9ea5', '#858078']) for _ in range(n)])); z = z2; r += 1
            if r > 22: break
    return _rows
def cam(u, f): return 30 * f * (1 - (2 * u - 1) ** 2)     # camber
def P(u, z, f):
    xl = X0 + (VX - 22 - X0) * z; xr = X1 + (VX + 22 - X1) * z; y = FTOP + (VY + 24 - FTOP) * z
    return (xl + (xr - xl) * u, y - cam(u, f) * (1 - z))
def paving(c, f, cf):
    fillpoly(c, surf_quad(FTOP), '#4b4e54')
    R = rows(); n = len(R)
    for i, (z, z2, cuts, cols) in enumerate(R):
        if (n - 1 - i) / n > f * 1.02: continue
        for k in range(len(cols)):
            a0, a1 = cuts[k] + .006, cuts[k + 1] - .006; m = (a0 + a1) / 2
            dz = (z2 - z) * .06
            fillpoly(c, [P(a0, z + dz, cf), P(m, z + dz * .3, cf), P(a1, z + dz, cf), P(a1 + .004, z2 - dz, cf), P(m, z2 - dz * .3, cf), P(a0 - .004, z2 - dz, cf)], cols[k])
    # front face of slabs
    g = ease(f * 4)
    if g > 0:
        yb = LV[3]
        for k in range(7):
            u0, u1 = k / 7, (k + 1) / 7; p0, p1 = P(u0, 0, cf), P(u1, 0, cf)
            fillpoly(c, [(p0[0] + 3, p0[1]), ((p0[0] + p1[0]) / 2, P((u0 + u1) / 2, 0, cf)[1]), (p1[0] - 3, p1[1]), (p1[0] - 8, yb - 3), (p0[0] + 8, yb - 3)], ['#70747b', '#7f838a'][k % 2], a=g)

def L5(c, a, t):
    if prog > 5: return
    setc(c, '#4b4e54', ease(a * 4)); c.rectangle(X0 + 6, LV[4], X1 - X0 - 12, LV[3] - LV[4]); c.fill()
    paving(c, ease(a), 0)

def L6(c, a, t):
    f = ease(min(1, a * 1.5))
    setc(c, '#4b4e54'); c.rectangle(X0 + 6, LV[4], X1 - X0 - 12, LV[3] - LV[4]); c.fill()
    paving(c, 1, f)
    # ditches with water
    for s in (-1, 1):
        xe = X0 - 12 if s < 0 else X1 + 12
        fillpoly(c, [(xe, FTOP - 8), (xe + s * 130, FTOP - 8), (VX + s * 34, VY + 24), (VX + s * 26, VY + 24)], '#5a3d22', a=f)
        fillpoly(c, [(xe + s * 8, FTOP - 8), (xe + s * 118, FTOP - 8), (xe + s * 62, FTOP - 8 + 85 * f)], '#3b2615', a=f)
        fillpoly(c, [(xe + s * 30, FTOP + 26), (xe + s * 96, FTOP + 26), (xe + s * 62, FTOP + 75)], '#4fc3f7', a=f)
        fillpoly(c, [(xe + s * 34, FTOP - 8), (xe + s * 92, FTOP - 8), (VX + s * 31, VY + 24), (VX + s * 28, VY + 24)], '#4fc3f7', a=f * .9)
    g = ease((a - .55) / .4)
    if g > 0:   # milestone
        x, y = 60, FTOP - 16; setc(c, '#e9dfc9', g); rrect(c, x - 34, y - 150 * g, 68, 150 * g, 26); c.fill()
        if g > .9: text_c(c, "MILE", x, y - 85, 24, '#6b5b45', shadow=False); text_c(c, "XVI", x, y - 50, 30, '#6b5b45', shadow=False)
    if si == 6 and a < 1 or (prog < 6 and a > 0):   # rain
        c.set_source_rgba(.8, .93, 1, .75 * math.sin(math.pi * min(1, a))); c.set_line_width(4)
        for i in range(50): x = (i * 137) % 1080; y = 600 + (i * 91 + t * 30000) % 620; c.move_to(x, y); c.line_to(x - 6, y + 34)
        c.stroke()

layers = [L1, L2, L3, L4, L5, L6]
