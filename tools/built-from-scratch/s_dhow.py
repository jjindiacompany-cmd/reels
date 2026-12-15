from engine import *
accent = '#00897b'
prog = 0
KY = 1370
XS, XK0, XK1, XB = 205, 300, 800, 935
SY, BY = 1135, 1085   # stern top y, bow top y
NST = 7

def Bot(x):
    if x <= XK0: return SY + (KY - SY) * ((x - XS) / (XK0 - XS)) ** 0.55
    if x <= XK1: return KY
    return KY - (KY - BY) * ((x - XK1) / (XB - XK1)) ** 0.6

def Top(x):
    u = (x - XS) / (XB - XS); return SY + (BY - SY) * u + 45 * math.sin(math.pi * u)

def background(c, gt):
    sky(c, '#4aa6dc', '#fde3b8', 1190)
    sun(c, 0.2 + gt * 0.6, '#fff3b0', 60)
    cloud(c, 100 + gt * 50, 700, 0.9)
    g = cairo.LinearGradient(0, 1190, 0, 1300); g.add_color_stop_rgba(0, *hexc('#2b8cbf')); g.add_color_stop_rgba(1, *hexc('#46b0d6'))
    c.set_source(g); c.rectangle(0, 1190, W, 110); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3)
    for i in range(6):
        x = (i * 190 + gt * 600) % (W + 100) - 50; c.move_to(x, 1230 + (i % 3) * 20); c.line_to(x + 70, 1230 + (i % 3) * 20); c.stroke()
    ground(c, '#efd6a2', '#d6b376', 1290)
    setc(c, '#ffffff', 0.6); c.set_line_width(5); c.move_to(0, 1296)
    for x in range(0, W + 20, 20): c.line_to(x, 1296 + 6 * math.sin(x / 40 + gt * 20))
    c.stroke()

def L1(c, a, t):
    for x in (360, 550, 740):
        setc(c, '#6d4c41'); c.rectangle(x - 30, KY + 10, 60, 40); c.fill()
    x1 = XK0 + (XK1 - XK0) * ease(a)
    setc(c, '#4e342e'); c.rectangle(XK0 - 10, KY - 4, x1 - XK0 + 10, 22); c.fill()

def post(c, xs, a, stern=True):
    n = 30; pts = []
    for i in range(n + 1):
        u = i / n
        x = XS + (XK0 - XS) * (1 - u) if stern else XK1 + (XB - XK1) * u
        pts.append((x, Bot(x)))
    if stern: pts = pts[::-1]
    m = max(2, int(len(pts) * ease(a)))
    c.move_to(*pts[0])
    for p in pts[1:m]: c.line_to(*p)
    setc(c, '#4e342e'); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def L2(c, a, t):
    post(c, XS, a, True); post(c, XB, a, False)

def strake(c, j, col):
    n = 60; f0 = j / NST; f1 = (j + 1) / NST
    xs = [XS + (XB - XS) * i / n for i in range(n + 1)]
    c.move_to(xs[0], Bot(xs[0]) + (Top(xs[0]) - Bot(xs[0])) * f0)
    for x in xs: c.line_to(x, Bot(x) + (Top(x) - Bot(x)) * f0)
    for x in xs[::-1]: c.line_to(x, Bot(x) + (Top(x) - Bot(x)) * f1)
    c.close_path(); setc(c, col); c.fill_preserve(); setc(c, '#6b3f1f'); c.set_line_width(3); c.stroke()

def L3(c, a, t):
    n = a * NST
    for j in range(NST):
        if n - j <= 0: break
        c.save()
        if n - j < 1: c.rectangle(XS - 20, 0, (XB - XS + 40) * ease(n - j), H); c.clip()
        strake(c, j, '#b9784a' if j % 2 else '#a96b40'); c.restore()
    L2(c, 1, t)

def L4(c, a, t):
    xr = XS + (XB - XS) * ease(a)
    setc(c, '#f2e4bf'); c.set_line_width(4)
    for j in range(1, NST):
        f = j / NST
        x = XS + 30
        while x < min(xr, XB - 20):
            y = Bot(x) + (Top(x) - Bot(x)) * f
            c.move_to(x - 6, y - 7); c.line_to(x + 6, y + 7); x += 26
    c.stroke()

def L5(c, a, t):
    al = ease(a)
    setc(c, '#5d4037', al)
    for k in range(14):
        x = XS + 40 + k * 50
        if x > XB - 30: break
        c.rectangle(x - 6, Top(x) - 26, 12, 30); c.fill()
    c.set_line_width(14); c.move_to(XS + 10, Top(XS + 10) - 22)
    for x in range(XS + 10, XB - 10, 10): c.line_to(x, Top(x) - 22)
    setc(c, '#6d4c41', al); c.stroke()

def L6(c, a, t):
    f = ease(a * 1.5)
    mx0, my0 = 590, Top(590) - 20
    mx1, my1 = 640, 700
    c.set_line_width(16); setc(c, '#4e342e')
    c.move_to(mx0, my0); c.line_to(mx0 + (mx1 - mx0) * f, my0 + (my1 - my0) * f); c.stroke()
    s = ease(a * 1.6 - 0.6)
    if s > 0:
        ya0 = (300, 1010); ya1 = (930, 650)
        peak = (ya1[0] + (ya0[0] - ya1[0]) * (1 - s) * 0, ya1[1])
        tail = (ya0[0] + (ya1[0] - ya0[0]) * (1 - s), ya0[1] + (ya1[1] - ya0[1]) * (1 - s))
        clew = (700, Top(700) - 40)
        clew = (ya1[0] + (clew[0] - ya1[0]) * s, ya1[1] + (clew[1] - ya1[1]) * s)
        fillpoly(c, [ya1, tail, clew], '#f4ecda', stroke='#bfae8a', lw=4)
        setc(c, '#d8cbb0'); c.set_line_width(3)
        for k in range(1, 5):
            u = k / 5; px = ya1[0] + (tail[0] - ya1[0]) * u; py = ya1[1] + (tail[1] - ya1[1]) * u
            c.move_to(px, py); c.line_to(clew[0], clew[1]); c.stroke()
        setc(c, '#5d4037'); c.set_line_width(10); c.move_to(*ya1); c.line_to(*tail); c.stroke()
    if f >= 1:
        wv = math.sin(t * 400) * 8
        fillpoly(c, [(mx1, my1 - 10), (mx1 + 60, my1 + wv), (mx1, my1 + 30)], '#c62828')

layers = [L1, L2, L3, L4, L5, L6]
