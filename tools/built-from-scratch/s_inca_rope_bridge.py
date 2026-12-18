from engine import *
accent = '#c2410c'
prog = 0
si = 0
ROPE = '#dcb866'; ROPED = '#a37c33'
XL, XR, TY = 255, 825, 1120   # cliff edges, cliff top

def background(c, gt):
    sky(c, '#3f93d6', '#cdeafa')
    sun(c, 0.1 + gt * 0.8, '#fff59d', 52)
    cloud(c, 620 - gt * 80, 640, 0.75); cloud(c, 90 + gt * 50, 730, 0.55)
    # snowy Andes
    for x, y, w in ((200, 820, 330), (560, 760, 380), (900, 840, 330)):
        fillpoly(c, [(x - w, 1300), (x, y), (x + w, 1300)], '#7d8fa6')
        fillpoly(c, [(x - w * 0.2, y + (1300 - y) * 0.2), (x, y), (x + w * 0.2, y + (1300 - y) * 0.2), (x + w * 0.07, y + (1300 - y) * 0.15), (x - w * 0.06, y + (1300 - y) * 0.23)], '#ffffff')
    hills(c, '#8aa35a', 1290, 120, 2.6, 1.0)
    # far canyon wall and river
    setc(c, '#8f6a4b'); c.rectangle(0, 1240, W, 700); c.fill()
    g = cairo.LinearGradient(0, 1560, 0, 1920); g.add_color_stop_rgba(0, *hexc('#2fa7b8')); g.add_color_stop_rgba(1, *hexc('#14677a')); c.set_source(g); c.rectangle(0, 1620, W, 300); c.fill()
    c.set_source_rgba(1, 1, 1, .5); c.set_line_width(6)
    for i in range(12):
        x = (i * 173 + gt * 1500) % 1200 - 60; y = 1650 + (i * 47) % 230; c.move_to(x, y); c.curve_to(x + 20, y - 8, x + 40, y + 8, x + 70, y)
    c.stroke()
    for side in (0, 1):
        pts = [(-10, TY), (XL, TY), (XL + 12, 1250), (XL - 25, 1400), (XL + 5, 1560), (XL - 40, 1930), (-10, 1930)]
        if side: pts = [(W - x, y) for x, y in pts]
        fillpoly(c, pts, '#a9794f')
        for k, yy in enumerate((1240, 1390, 1560, 1720)):
            p2 = [(-10, yy), (XL - 20 - 10 * (k % 2), yy + 16), (XL - 24, yy + 44), (-10, yy + 30)]
            if side: p2 = [(W - x, y) for x, y in p2]
            fillpoly(c, p2, '#8c6140')
        p3 = [(-10, TY - 6), (XL + 4, TY - 6), (XL + 4, TY + 26), (-10, TY + 34)]
        if side: p3 = [(W - x, y) for x, y in p3]
        fillpoly(c, p3, '#7fa04b')
    # grass tufts
    setc(c, '#c9b458'); c.set_line_width(5)
    for x in (25, 60, 1010, 1050):
        for d in (-14, -6, 2, 10): c.move_to(x, TY); c.line_to(x + d * 1.6, TY - 44)
    c.stroke()

def cat(x, y0, sag):
    u = (x - XL) / (XR - XL); return y0 + sag * 4 * u * (1 - u)
def rope(c, y0, sag, w, frac=1.0, x0=XL - 70, x1=XR + 70, col=ROPE):
    for lw, cc in ((w + 4, ROPED), (w, col)):
        c.set_line_width(lw); setc(c, cc); xe = x0 + (x1 - x0) * frac; x = x0; first = True
        while True:
            xx = min(max(x, XL), XR); y = cat(xx, y0, sag)
            (c.move_to if first else c.line_to)(x, y); first = False
            if x >= xe: break
            x = min(x + 12, xe)
        c.stroke()
    # twist marks
    setc(c, ROPED); c.set_line_width(3); x = x0
    while x < x0 + (x1 - x0) * frac - 8:
        xx = min(max(x, XL), XR); y = cat(xx, y0, sag); c.move_to(x, y + w / 2); c.line_to(x + 9, y - w / 2); x += 22
    c.stroke()

def coil(c, x, y, r, al=1):
    for k in range(4):
        c.save(); c.translate(x, y - k * 13); c.scale(r, r * .38); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        setc(c, ROPE if k % 2 else '#cfa750', al); c.fill_preserve(); setc(c, ROPED, al); c.set_line_width(4); c.stroke()

def used(): return 1 - ease((prog - 2.0) / 0.6)
def L1(c, a, t):
    al = used()
    if al <= 0: return
    f = ease(a); n = int(9 * f + .99)
    # cords stretched between two stakes in the foreground view
    rrect(c, 130, 830, 820, 190, 26); setc(c, '#3b2a1a', al * min(1, a * 5)); c.fill()
    nn = min(6, int(6 * f) + 1)
    if prog < 1 or a < 1 or prog <= 1:
        for k in range(nn):
            y = 860 + k * 26; xe = 170 + 740 * ease(f * 6 - k if f < 1 else 1); c.set_line_width(8); setc(c, ROPE, al); c.move_to(170, y); c.line_to(xe, y); c.stroke()
            setc(c, ROPED, al); c.set_line_width(2.5); x = 170
            while x < xe - 10: c.move_to(x, y + 4); c.line_to(x + 8, y - 4); x += 16
            c.stroke()

def L2(c, a, t):
    al = used()
    if al <= 0: return
    f = ease(a)
    rrect(c, 130, 830, 820, 190, 26); setc(c, '#3b2a1a', al * min(1, a * 4)); c.fill()
    # fat braid with three strands growing left->right
    xe = 170 + 740 * f; c.save(); c.rectangle(150, 820, xe - 150, 210); c.clip()
    for k, cc in enumerate(('#e3c070', '#cda24a', '#f0d491')):
        for lw, col in ((44, ROPED), (36, cc)):
            c.set_line_width(lw); setc(c, col, al)
            x = 170
            while x <= 910:
                y = 925 + 38 * math.sin(x / 48 + k * 2.094); (c.move_to if x == 170 else c.line_to)(x, y); x += 8
            c.stroke()
    c.restore()
    n = int(6 * f + .01)
    for k in range(n): coil(c, (60 + (k % 3) * 70) if k < 3 else (880 + (k % 3) * 70), TY - 8, 34, al)

ROPES = [(TY - 5, 85, 17), (TY - 1, 88, 17), (TY + 3, 91, 17), (TY + 7, 94, 17), (TY - 150, 120, 14), (TY - 138, 124, 14)]
def L3(c, a, t):
    for k, (y, s, w) in enumerate(ROPES):
        f = ease(a * 2.2 - k * 0.22) if a < 1 else 1
        if f > 0: rope(c, y, s + (14 * math.sin(t * 90 + k) if prog < 4 else 0), w, f)

def L4(c, a, t):
    f = ease(a)
    for s in (0, 1):
        x = 40 if not s else 840
        h = 190 * f
        c.save(); c.rectangle(x - 10, TY + 6 - h, 220, h); c.clip()
        stones(c, x, TY - 180, 200, 186, 5, 4, '#a7a29a', '#6f6a62'); c.restore()
    if f > .85:
        for x in (XL - 40, XR + 10):
            setc(c, ROPE); c.rectangle(x, TY - 165, 30, 40); c.fill(); c.rectangle(x, TY - 22, 30, 40); c.fill()
            setc(c, ROPED); c.set_line_width(3)
            for j in range(4): c.move_to(x, TY - 155 + j * 10); c.line_to(x + 30, TY - 159 + j * 10); c.move_to(x, TY - 12 + j * 10); c.line_to(x + 30, TY - 16 + j * 10)
            c.stroke()

def L5(c, a, t):
    f = ease(a); n = 23; setc(c, ROPE); c.set_line_width(5)
    for k in range(1, n):
        # two teams meet in the middle
        d = min(k, n - k) / (n / 2)
        if d > f * 1.02: continue
        x = XL + (XR - XL) * k / n; x2 = XL + (XR - XL) * (k + .5) / n; x0 = XL + (XR - XL) * (k - .5) / n
        c.move_to(x0, cat(x0, TY - 144, 122)); c.line_to(x, cat(x, TY, 88)); c.line_to(x2, cat(x2, TY - 144, 122))
    c.stroke()

def L6(c, a, t):
    f = ease(a); n = 34
    for k in range(n):
        if k / n > f: break
        x = XL + (XR - XL) * (k + .5) / n; y = cat(x, TY, 88)
        setc(c, '#8a5f2c' if k % 2 else '#b98a45'); c.rectangle(x - 8, y - 15, 15, 17); c.fill()
    if f > .5:   # walker
        u = (f - .5) * 2 if a < 1 else .5 + .3 * math.sin(t * 14); u = .1 + .75 * u if a < 1 else u
        x = XL + (XR - XL) * u; y = cat(x, TY, 88) - 14; b = abs(math.sin(t * 160)) * 5
        setc(c, '#4e342e'); c.set_line_width(11); st = math.sin(t * 160) * 14
        c.move_to(x, y - 45 - b); c.line_to(x - st, y); c.move_to(x, y - 45 - b); c.line_to(x + st, y); c.stroke()
        fillpoly(c, [(x - 30, y - 40 - b), (x + 30, y - 40 - b), (x + 12, y - 98 - b), (x - 12, y - 98 - b)], '#d32f2f')
        setc(c, '#ffd54f'); c.rectangle(x - 25, y - 56 - b, 50, 7); c.fill()
        setc(c, '#a1673f'); c.arc(x, y - 112 - b, 17, 0, 7); c.fill(); fillpoly(c, [(x - 26, y - 116 - b), (x + 26, y - 116 - b), (x + 11, y - 142 - b), (x - 11, y - 142 - b)], '#1565c0')

layers = [L1, L2, L3, L4, L5, L6]
