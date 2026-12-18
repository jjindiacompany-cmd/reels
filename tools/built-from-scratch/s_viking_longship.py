from engine import *
accent = '#1565c0'
prog = 0
si = 0
OAK = '#b07a43'; DK = '#6b4323'
CX, DECK, KEEL = 540, 1235, 1400   # midship deck line, keel bottom

def background(c, gt):
    sky(c, '#4b86b8', '#f6e3c5')
    sun(c, 0.1 + gt * 0.8, '#ffe9a8', 54)
    cloud(c, 90 + gt * 60, 700, 0.7); cloud(c, 780 - gt * 60, 640, .6)
    fillpoly(c, [(-20, 1330), (-20, 900), (110, 820), (260, 980), (400, 1330)], '#5c7387'); fillpoly(c, [(60, 852), (110, 820), (172, 886), (120, 900)], '#f5f9fc')
    fillpoly(c, [(700, 1330), (860, 900), (960, 790), (1100, 940), (1100, 1330)], '#536a7e'); fillpoly(c, [(905, 850), (960, 790), (1030, 865), (960, 890)], '#f5f9fc')
    # fjord water
    g = cairo.LinearGradient(0, 1250, 0, 1500); g.add_color_stop_rgba(0, *hexc('#4d8fb0')); g.add_color_stop_rgba(1, *hexc('#2c6f93')); c.set_source(g); c.rectangle(0, 1262, W, 700); c.fill()
    sh = 1 - ease((prog - 5.5) / .5)     # beach slides away as the ship is launched
    if sh > 0:
        dy = 620 * (1 - sh)
        c.move_to(0, 1345 + dy); c.curve_to(300, 1315 + dy, 760, 1320 + dy, W, 1350 + dy); c.line_to(W, H); c.line_to(0, H); c.close_path(); setc(c, '#cdb58a'); c.fill()
        setc(c, '#b89d70')
        for i in range(40): c.arc((i * 211) % 1080, 1400 + dy + (i * 67) % 480, 5 + i % 5, 0, 7); c.fill()

def boff(t):   # bob once afloat
    k = ease((prog - 5.5) / .5); return k * 8 * math.sin(t * 60)

def hull_y(u, lev):   # u -1..1 along the ship; lev 0 keel .. 1 deck
    top = DECK - 235 * abs(u) ** 3.2; bot = KEEL - 150 * abs(u) ** 3.0 - 60 * abs(u) ** 8
    return bot + (top - bot) * lev
def hx(u, lev): return CX + u * (395 + 35 * lev)

def line(c, lev, u0=-1, u1=1, n=50):
    for i in range(n + 1):
        u = u0 + (u1 - u0) * i / n; p = (hx(u, lev), hull_y(u, lev)); (c.move_to if i == 0 else c.line_to)(*p)

def stem(c, s, g):   # curved ends with a spiral
    x, y = hx(s, 0), hull_y(s, 0); xt, yt = hx(s, 1), hull_y(s, 1)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((34, DK), (22, '#8d5c30')):
        c.set_line_width(lw); setc(c, col); c.move_to(hx(s * .9, 0), hull_y(s * .9, 0))
        c.curve_to(x + s * 18, y - 10, xt + s * 36, yt + 60, xt + s * 24, yt - 100 * g); c.stroke()
    if g > .9:
        for lw, col in ((26, DK), (15, '#c48a4c')):
            c.set_line_width(lw); setc(c, col)
            for i in range(40):
                th = i / 39 * 3.6 * math.pi; r = 44 * (1 - i / 46); X = xt + s * 24 - s * 44 + s * r * math.cos(th); Y = yt - 100 - r * math.sin(th); (c.move_to if i == 0 else c.line_to)(X, Y)
            c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def L1(c, a, t):
    f = ease(min(1, a * 1.8)); g = ease((a - .45) / .5)
    c.save(); c.translate(0, boff(t))
    c.set_line_width(30); setc(c, DK); line(c, 0, -.9 * f, .9 * f); c.stroke()
    c.set_line_width(12); setc(c, '#8d5c30'); line(c, 0.02, -.9 * f, .9 * f); c.stroke()
    if g > 0: stem(c, -1, g); stem(c, 1, g)
    c.restore()
    if prog < 5.4:
        setc(c, '#7b5a3a')
        for x in (330, 540, 750): c.rectangle(x - 22, KEEL + 10, 44, 34); c.fill()

def used(p): return 1 - ease((prog - p) / .7)
def L2(c, a, t):
    al = used(2.0)
    if al <= 0: return
    f = ease(a)
    # log splitting in front
    y = 1560
    op = 34 * f
    for s in (-1, 1):
        setc(c, '#8a5a30', al); rrect(c, 180, y + s * op - (44 if s < 0 else 0), 480, 44, 18); c.fill()
        setc(c, '#e0b27a', al); c.rectangle(195, y + s * op - (8 if s < 0 else 0), 450, 8); c.fill()
    n = int(5 * f + .01)
    for k in range(n): setc(c, '#d9a868' if k % 2 else '#c8955a', al); c.rectangle(700, y + 30 - k * 24, 270, 19); c.fill()
    if a < 1:
        c.save(); c.translate(420, y - 40 - 80 * abs(math.cos(a * 16))); c.rotate(-.2); setc(c, '#6d4424', al); c.rectangle(-8, -150, 16, 170); c.fill(); fillpoly(c, [(-14, -8), (14, -8), (46, 56), (-46, 56)], '#cfd8dc', a=al); c.restore()

NST = 6
def strake(c, k, f, col):
    l0, l1 = k / NST, (k + 1) / NST + .03
    pts = []
    n = 40
    for i in range(n + 1): u = -.97 * f + 1.94 * f * i / n; pts.append((hx(u, l0), hull_y(u, l0)))
    for i in range(n, -1, -1): u = -.97 * f + 1.94 * f * i / n; pts.append((hx(u, l1), hull_y(u, l1)))
    fillpoly(c, pts, col, stroke=DK, lw=4)
    if f > .95:
        setc(c, '#3a3f45')
        for i in range(17):
            u = -.9 + 1.8 * i / 16; c.arc(hx(u, l0 + .035), hull_y(u, l0 + .035) - 4, 4.5, 0, 7); c.fill()

def L3(c, a, t):
    c.save(); c.translate(0, boff(t))
    for k in range(NST):
        f = ease(a * 1.25 * NST - k) if a < 1 else 1
        if f > 0: strake(c, k, f, ['#b9834a', '#a9743d'][k % 2])
    c.restore()

def L4(c, a, t):
    f = ease(a); c.save(); c.translate(0, boff(t))
    c.set_line_width(7); setc(c, '#1d1712')
    for k in range(1, NST): line(c, k / NST + .01, -.97, -.97 + 1.94 * ease(f * 1.6 - k * .12)); c.stroke()
    c.restore()
    if 0 < a < 1:   # tar bucket
        setc(c, '#4e342e'); fillpoly(c, [(760, 1500), (880, 1500), (865, 1610), (775, 1610)], '#6d4c33'); c.save(); c.translate(820, 1500); c.scale(60, 18); c.arc(0, 0, 1, 0, 7); c.restore(); setc(c, '#15100c'); c.fill()
        setc(c, '#eee3cf')
        for i in range(5): c.arc(640 + i * 18, 1590 - (i % 2) * 16, 20, 0, 7); c.fill()

def L5(c, a, t):
    f = ease(a); c.save(); c.translate(0, boff(t))
    # ribs poke above the deck line then settle
    for k in range(11):
        u = -.8 + 1.6 * k / 10; g = ease(f * 13 - k) if a < 1 else 1
        if g <= 0: continue
        x = hx(u, 1); y = hull_y(u, 1); top = 46
        setc(c, '#7d4f28'); c.rectangle(x - 8, y - top - 170 * (1 - g), 16, top + 6); c.fill(); setc(c, '#d9a868'); c.rectangle(x - 8, y - top - 170 * (1 - g), 16, 8); c.fill()
    c.restore()

def L6(c, a, t):
    b = boff(t); c.save(); c.translate(0, b)
    m = ease(min(1, a * 2.4))
    # mast
    setc(c, '#7a4d27'); c.rectangle(CX - 11, DECK - 490 * m + 10, 22, 490 * m); c.fill()
    s = ease((a - .35) / .4)
    if s > 0:
        yt = DECK - 455; h = 330 * s; bl = 26 * math.sin(t * 50)
        setc(c, '#7a4d27'); c.rectangle(CX - 262, yt - 12, 524, 18); c.fill()
        for k in range(8):
            x0 = CX - 250 + k * 62.5; x1 = x0 + 62.5
            c.move_to(x0, yt); c.curve_to(x0 + bl * .3, yt + h * .4, x0 + bl, yt + h * .7, x0, yt + h); c.line_to(x1, yt + h); c.curve_to(x1 + bl, yt + h * .7, x1 + bl * .3, yt + h * .4, x1, yt); c.close_path(); setc(c, '#c62828' if k % 2 == 0 else '#f7efe0'); c.fill()
        c.set_line_width(4); setc(c, '#5d4a35')
        for sx in (-1, 1): c.move_to(CX, DECK - 480); c.line_to(CX + sx * 350, hull_y(.85, 1))
        c.stroke()
    o = ease((a - .6) / .35)
    if o > 0:
        for k in range(9):   # shields + oars
            u = -.68 + 1.36 * k / 8; x = hx(u, 1); y = hull_y(u, 1) + 8
            sw = 24 * math.sin(t * 60 + .0)
            c.set_line_width(9); setc(c, '#d2a067', o); c.move_to(x, y + 30); c.line_to(x - 46 + sw, y + 30 + 190 * o); c.stroke()
            setc(c, ['#1e4f8f', '#e0a92e', '#9b2d24'][k % 3], o); c.arc(x, y, 34, 0, 7); c.fill(); setc(c, '#2b2b2b', o); c.set_line_width(4); c.arc(x, y, 34, 0, 7); c.stroke(); setc(c, '#cfd8dc', o); c.arc(x, y, 10, 0, 7); c.fill()
    c.restore()

def after(c, p, gt, si_):
    k = ease((p - 5.5) / .5)
    if k <= 0: return
    # sea in front of the hull
    for j, (y, col, al) in enumerate(((1352, '#2f7ba1', .92), (1420, '#256a8d', 1), (1520, '#1d5875', 1))):
        yy = y + 500 * (1 - k); c.move_to(0, H)
        for x in range(0, W + 21, 20): c.line_to(x, yy + 12 * math.sin(x / 85 + gt * 80 * (1 if j % 2 else -1) + j))
        c.line_to(W, H); c.close_path(); setc(c, col, al); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
