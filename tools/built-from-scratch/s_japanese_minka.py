from engine import *
accent = '#8e24aa'
prog = 0
si = 0
GL, GR = 120, 600          # front gable wall x
EAVE = 1150                # wall top / roof base
APX = ((GL + GR) / 2, EAVE - (GR - GL) / 2 * math.tan(math.radians(60)))
DX, DY = 360, -105         # depth direction (oblique)
OV = 45                    # thatch overhang

def d(p, f=1.0):
    return (p[0] + DX * f, p[1] + DY * f)

def background(c, gt):
    sky(c, '#7fb4e0', '#e7f2fb')
    sun(c, 0.2 + gt * 0.5, '#fffde7', 48)
    cloud(c, 80 + gt * 60, 560, 0.8); cloud(c, 800 - gt * 40, 620, 0.6)
    hills(c, '#7d97ad', GY - 230, 330, 2.2, 0.8)          # mountains
    hills(c, '#e8eef3', GY - 330, 120, 2.2, 0.8, a=0.0)
    hills(c, '#4f7a5a', GY - 110, 200, 3.2, 2.2)
    for x in range(-20, W + 40, 70):
        pine(c, x, GY - 80 + 30 * math.sin(x), 130, '#2f5d3a')
    ground(c, '#9cc46a', '#5e8f3a', GY - 30)
    # rice paddies
    for r in range(4):
        y0 = 1470 + r * 110
        setc(c, '#a9d1e6', 0.75); poly(c, [(40 - r * 20, y0), (W - 40 + r * 20, y0 - 20), (W - 40 + r * 20, y0 + 70), (40 - r * 20, y0 + 90)]); c.fill()
        setc(c, '#6aa84f'); c.set_line_width(4)
        for k in range(18):
            x = 70 + k * 56; c.move_to(x, y0 + 60); c.line_to(x - 4, y0 + 34); c.move_to(x, y0 + 60); c.line_to(x + 6, y0 + 36)
        c.stroke()
    # falling snow at the end
    n = ease((prog - 5.0) / 1.0) if si != 6 else 0
    if n > 0:
        for i in range(60):
            x = (i * 173 + gt * 300 * (1 + i % 3)) % W; y = (i * 331 + gt * 2600 * (1 + (i % 4) * 0.3)) % (GY + 200)
            c.set_source_rgba(1, 1, 1, 0.85 * n); c.arc(x, y, 4 + i % 3, 0, 2 * math.pi); c.fill()

def front_tri():
    return [(GL - OV, EAVE + 25), APX, (GR + OV, EAVE + 25)]

def L1(c, a, t):
    pts = [(GL + k * (GR - GL) / 4, GY) for k in range(5)] + [d((GR, GY), k / 4) for k in range(1, 5)]
    for i, (x, y) in enumerate(pts):
        f = ease(a * len(pts) - i)
        if f <= 0: continue
        c.save(); c.translate(x, y - (1 - f) * 120)
        c.scale(40, 14); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        setc(c, '#8f8a83'); c.fill_preserve(); setc(c, '#5f5b55'); c.set_line_width(3); c.stroke()

def L2(c, a, t):
    h = ease(min(1, a * 1.4)) * (GY - EAVE)
    setc(c, '#5d3a1f')
    pts = [(GL + k * (GR - GL) / 4, GY) for k in range(5)] + [d((GR, GY), k / 4) for k in range(1, 5)]
    for x, y in pts:
        c.rectangle(x - 11, y - 8 - h, 22, h); c.fill()
    b = ease((a - 0.6) / 0.4)
    if b > 0:
        c.set_line_width(16); setc(c, '#6d4524')
        c.move_to(GL - 15, EAVE + 4); c.line_to(GL - 15 + (GR - GL + 30) * b, EAVE + 4); c.stroke()
        p0 = (GR, EAVE + 4); p1 = d(p0, b); c.move_to(*p0); c.line_to(*p1); c.stroke()
        c.set_line_width(10)
        c.move_to(GL, EAVE + 75); c.line_to(GL + (GR - GL) * b, EAVE + 75); c.stroke()

def L3(c, a, t):
    f = ease(a)
    c.set_line_width(14); setc(c, '#7a5230')
    l, ap, r = front_tri()
    # back gable (thin, behind)
    if f > 0.6:
        g = (f - 0.6) / 0.4
        setc(c, '#6d4524', g); c.set_line_width(9)
        c.move_to(*d(l)); c.line_to(*d(ap)); c.line_to(*d(r)); c.stroke()
        c.move_to(*ap); c.line_to(*d(ap)); c.set_line_width(12); c.stroke()
    setc(c, '#7a5230'); c.set_line_width(14)
    for p in (l, r):
        q = (p[0] + (ap[0] - p[0]) * min(1, f * 1.5), p[1] + (ap[1] - p[1]) * min(1, f * 1.5))
        c.move_to(*p); c.line_to(*q); c.stroke()
    # rafters along the right slope
    n = 6
    c.set_line_width(9)
    for k in range(1, n + 1):
        g = ease(f * (n + 2) - k - 1)
        if g <= 0: continue
        e = d(r, k / n); top = d(ap, k / n)
        c.move_to(*e); c.line_to(e[0] + (top[0] - e[0]) * g, e[1] + (top[1] - e[1]) * g); c.stroke()
    # cross beam in the gable
    if f > 0.5:
        y = EAVE - 190; half = (EAVE - y) / math.tan(math.radians(60))
        setc(c, '#6d4524', (f - 0.5) * 2); c.set_line_width(10)
        c.move_to(GL - OV + half + 20, y); c.line_to(GR + OV - half - 20, y); c.stroke()

def slope_pt(u, v):
    # point on right roof plane: u along slope (0 eave -> 1 ridge), v along depth (0 front -> 1 back)
    _, ap, r = front_tri()
    x = r[0] + (ap[0] - r[0]) * u + DX * v; y = r[1] + (ap[1] - r[1]) * u + DY * v
    return (x, y)

def L4(c, a, t):
    n = 7; f = ease(a)
    setc(c, '#a1887f'); c.set_line_width(7)
    for k in range(1, n):
        g = ease(f * (n + 1) - k)
        if g <= 0: continue
        u = k / n; p0 = slope_pt(u, 0); p1 = slope_pt(u, g); c.move_to(*p0); c.line_to(*p1); c.stroke()
    # rope knots
    for k in range(1, n):
        for j in range(1, 7):
            g = ease((f - 0.35) * 3 - (k + j) * 0.08)
            if g <= 0: continue
            x, y = slope_pt(k / n, j / 6)
            setc(c, '#e6c07a', g); c.set_line_width(4); c.arc(x, y, 9, 0, 2 * math.pi); c.stroke()
    vis = ease(a * 2.5) * (1 - ease((prog - 4.0) / 0.3))
    if vis > 0:
        x0, y0 = 650, 1190
        rrect(c, x0, y0, 360, 250, 26); c.set_source_rgba(0.1, 0.08, 0.1, 0.82 * vis); c.fill()
        setc(c, '#8d6e63', vis); c.save(); c.translate(x0 + 180, y0 + 105); c.rotate(-0.5); c.rectangle(-130, -12, 260, 24); c.restore(); c.fill()
        c.save(); c.translate(x0 + 180, y0 + 105); c.rotate(0.5); c.rectangle(-130, -12, 260, 24); c.restore(); c.fill()
        setc(c, '#e6c07a', vis); c.set_line_width(7)
        for k in range(5):
            c.save(); c.translate(x0 + 180, y0 + 105); c.rotate(0.9 - k * 0.45); c.scale(40, 18); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke()
        text_c(c, "tied with rope — no nails", x0 + 180, y0 + 225, 30, '#ffe082', a=vis, shadow=False)

def thatch_plane(c, f):
    l, ap, r = front_tri()
    pts = [r, ap, d(ap), d(r)]
    c.save()
    poly(c, [slope_pt(0, -0.02), slope_pt(f, -0.02), slope_pt(f, 1.02), slope_pt(0, 1.02)]); c.clip()
    poly(c, pts)
    g = cairo.LinearGradient(r[0], r[1], ap[0], ap[1]); g.add_color_stop_rgba(0, *hexc('#a07c3c')); g.add_color_stop_rgba(1, *hexc('#d9b56a'))
    c.set_source(g); c.fill()
    c.set_source_rgba(0.45, 0.32, 0.12, 0.55); c.set_line_width(2)
    for k in range(70):
        v = k / 70; p0 = slope_pt(0, v); p1 = slope_pt(1, v)
        c.move_to(*p0); c.line_to(p0[0] + (p1[0] - p0[0]) * 0.98, p0[1] + (p1[1] - p0[1]) * 0.98)
    c.stroke()
    for u in (0.33, 0.66):
        c.set_source_rgba(0.35, 0.25, 0.1, 0.35); c.set_line_width(6); c.move_to(*slope_pt(u, 0)); c.line_to(*slope_pt(u, 1)); c.stroke()
    c.restore()

def front_edge(c, f):
    l, ap, r = front_tri()
    T = 40
    for p in (l, r):
        q = (p[0] + (ap[0] - p[0]) * f, p[1] + (ap[1] - p[1]) * f)
        sx = -1 if p is l else 1
        poly(c, [p, q, (q[0] + sx * T * 0.9, q[1] - T * 0.45), (p[0] + sx * T, p[1] + 4)])
        setc(c, '#c9a35a'); c.fill_preserve(); setc(c, '#7a5a26'); c.set_line_width(3); c.stroke()

def L5(c, a, t):
    f = ease(a)
    thatch_plane(c, f)
    front_edge(c, f)

def gable_face(c, al):
    l, ap, r = front_tri()
    inset = [(GL - 6, EAVE + 20), (APX[0], APX[1] + 52), (GR + 6, EAVE + 20)]
    poly(c, inset); setc(c, '#5b3a22', al); c.fill()
    c.save(); poly(c, inset); c.clip()
    setc(c, '#3e2716', al); c.set_line_width(3)
    for x in range(GL, GR, 34): c.move_to(x, 600); c.line_to(x, EAVE + 20)
    c.stroke()
    for y, wdt in ((EAVE - 150, 220), (EAVE - 330, 120)):
        setc(c, '#fdf6e3', al); c.rectangle(APX[0] - wdt / 2, y, wdt, 80); c.fill()
        setc(c, '#4e342e', al); c.set_line_width(3)
        for k in range(1, int(wdt / 28)): c.move_to(APX[0] - wdt / 2 + k * 28, y); c.line_to(APX[0] - wdt / 2 + k * 28, y + 80)
        c.move_to(APX[0] - wdt / 2, y + 40); c.line_to(APX[0] + wdt / 2, y + 40); c.stroke()
    c.restore()
    # ground-floor front wall
    setc(c, '#f3ead6', al); c.rectangle(GL, EAVE + 20, GR - GL, GY - EAVE - 20); c.fill()
    setc(c, '#5d3a1f', al)
    for x in (GL, GL + 120, GL + 240, GL + 360, GR - 14): c.rectangle(x, EAVE + 20, 14, GY - EAVE - 20); c.fill()
    c.rectangle(GL, EAVE + 20, GR - GL, 14); c.fill()
    # shoji doors
    setc(c, '#fffaf0', al); c.rectangle(GL + 134, EAVE + 50, 226, GY - EAVE - 50); c.fill()
    setc(c, '#6d4c41', al); c.set_line_width(3)
    for k in range(1, 8): c.move_to(GL + 134 + k * 28, EAVE + 50); c.line_to(GL + 134 + k * 28, GY)
    for y in range(int(EAVE + 80), GY, 36): c.move_to(GL + 134, y); c.line_to(GL + 360, y)
    c.stroke()
    # side wall
    sw = [(GR, EAVE + 20), d((GR, EAVE + 20)), d((GR, GY)), (GR, GY)]
    poly(c, sw); setc(c, '#d9ccb3', al); c.fill()
    setc(c, '#5d3a1f', al); c.set_line_width(12)
    for k in range(5):
        p = d((GR, EAVE + 20), k / 4); c.move_to(*p); c.line_to(p[0], p[1] + GY - EAVE - 20); c.stroke()

def L6(c, a, t):
    al = ease(a)
    gable_face(c, al)
    # redraw thatch on top so it covers wall tops
    thatch_plane(c, 1); front_edge(c, 1)
    # villagers on the roof during this step (yui)
    if si == 6:
        for k, (u, v) in enumerate(((0.25, 0.2), (0.5, 0.45), (0.3, 0.7), (0.62, 0.8))):
            g = ease(min(a * 4 - k * 0.5, (1 - a) * 6))
            if g <= 0: continue
            x, y = slope_pt(u, v); bob = 6 * math.sin(t * 120 + k)
            setc(c, '#263238', g); c.set_line_width(7)
            c.move_to(x, y - 10); c.line_to(x, y - 50 + bob); c.stroke()
            c.arc(x, y - 66 + bob, 13, 0, 2 * math.pi); c.fill()
            setc(c, '#e0b960', g); c.save(); c.translate(x + 22, y - 44 + bob); c.rotate(-0.5); c.rectangle(-24, -8, 48, 16); c.restore(); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
