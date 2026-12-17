from engine import *
accent = '#1e88e5'
prog = 0
si = 0
CX = 540
BASEY = GY - 18          # top of foundation
TOPY = 905               # top of tower
BW, TW = 165, 100        # half widths bottom / top
HUBY = 868; R = 330      # sail hub & radius

def hw(y):
    u = (y - TOPY) / (BASEY - TOPY); return TW + (BW - TW) * u

def background(c, gt):
    sky(c, '#3d8fdc', '#cfe9ff')
    sun(c, 0.1 + gt * 0.6, '#fff59d', 52)
    cloud(c, 60 + gt * 120, 640, 0.9); cloud(c, 760 - gt * 60, 560, 0.7); cloud(c, 420 + gt * 40, 760, 0.55)
    # far windmills
    for x, s in ((120, 0.55), (930, 0.45), (820, 0.32)):
        y = GY - 40
        setc(c, '#7f9bb8'); poly(c, [(x - 26 * s, y), (x + 26 * s, y), (x + 15 * s, y - 150 * s), (x - 15 * s, y - 150 * s)]); c.fill()
        c.set_line_width(7 * s)
        for k in range(4):
            a = gt * 20 * (1 + s) + k * math.pi / 2
            c.move_to(x, y - 150 * s); c.line_to(x + math.cos(a) * 110 * s, y - 150 * s + math.sin(a) * 110 * s)
        c.stroke()
    ground(c, '#8fcf5a', '#4f8f2c', GY - 40)
    # canal
    setc(c, '#5aa9e6'); poly(c, [(0, GY + 40), (W, GY + 10), (W, GY + 46), (0, GY + 80)]); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3)
    for i in range(6):
        x = (i * 190 + gt * 400) % (W + 100) - 50; c.move_to(x, GY + 52 - x * 0.03); c.line_to(x + 60, GY + 50 - x * 0.03)
    c.stroke()
    # tulip rows
    cols = ['#e53935', '#fdd835', '#ec407a', '#ff7043', '#ab47bc']
    for r in range(5):
        y0 = 1470 + r * 92; col = cols[r % len(cols)]
        setc(c, '#3f7f25'); c.rectangle(0, y0 + 14, W, 18); c.fill()
        for k in range(28):
            x = k * 40 + (r % 2) * 20
            setc(c, col); c.arc(x, y0 + 4, 19, 0, 2 * math.pi); c.fill(); c.arc(x - 9, y0 - 6, 9, 0, 2 * math.pi); c.arc(x + 9, y0 - 6, 9, 0, 2 * math.pi); c.fill()

def L1(c, a, t):
    s = ease(a); w = (BW + 40) * s
    if w < 2: return
    stones(c, CX - w, BASEY, 2 * w, 40, 2, max(1, int(8 * s)), '#a39e96', '#6d6862')

def tower(c, ytop):
    pts = [(CX - hw(BASEY), BASEY), (CX + hw(BASEY), BASEY), (CX + hw(ytop), ytop), (CX - hw(ytop), ytop)]
    poly(c, pts)
    g = cairo.LinearGradient(CX - BW, 0, CX + BW, 0); g.add_color_stop_rgba(0, *hexc('#c0573a')); g.add_color_stop_rgba(0.45, *hexc('#a8452c')); g.add_color_stop_rgba(1, *hexc('#6e2a1a'))
    c.set_source(g); c.fill()
    c.save(); poly(c, pts); c.clip()
    c.set_source_rgba(0.25, 0.08, 0.04, 0.45); c.set_line_width(2)
    y = BASEY
    row = 0
    while y > ytop:
        c.move_to(0, y); c.line_to(W, y)
        off = 20 if row % 2 else 0
        for x in range(CX - 200 + off, CX + 200, 40): c.move_to(x, y); c.line_to(x, y - 18)
        y -= 18; row += 1
    c.stroke(); c.restore()

def details(c, al):
    # door, windows, stage gallery
    setc(c, '#3e2723', al); c.move_to(CX - 40, BASEY); c.line_to(CX - 40, BASEY - 95); c.arc(CX, BASEY - 95, 40, math.pi, 2 * math.pi); c.line_to(CX + 40, BASEY); c.close_path(); c.fill()
    setc(c, '#1b5e20', al); c.rectangle(CX - 40, BASEY - 70, 80, 6); c.fill()
    for y in (1110, 990):
        setc(c, '#fbf3e4', al); rrect(c, CX - 22, y, 44, 56, 8); c.fill()
        setc(c, '#2e7d32', al); c.set_line_width(4); rrect(c, CX - 22, y, 44, 56, 8); c.stroke()
    gy = 1065
    setc(c, '#4e342e', al); c.rectangle(CX - hw(gy) - 70, gy, 2 * hw(gy) + 140, 12); c.fill()
    c.set_line_width(4)
    for k in range(-5, 6): x = CX + k * (hw(gy) + 70) / 5; c.move_to(x, gy); c.line_to(x, gy - 38)
    c.move_to(CX - hw(gy) - 70, gy - 38); c.line_to(CX + hw(gy) + 70, gy - 38); c.stroke()

def L2(c, a, t):
    y = BASEY - ease(a) * (BASEY - TOPY)
    if y < BASEY - 2: tower(c, y)
    if a > 0.75: details(c, (a - 0.75) / 0.25)

def cap(c):
    setc(c, '#33691e'); c.move_to(CX - TW - 22, TOPY + 4); c.curve_to(CX - TW, TOPY - 95, CX + TW, TOPY - 95, CX + TW + 22, TOPY + 4); c.close_path(); c.fill()
    setc(c, '#1b4010'); c.set_line_width(4)
    for k in (-0.5, 0, 0.5):
        c.move_to(CX + k * TW, TOPY + 2); c.line_to(CX + k * TW * 0.7, TOPY - 68)
    c.stroke()
    setc(c, '#3e2723'); c.rectangle(CX - TW - 26, TOPY - 2, 2 * TW + 52, 12); c.fill()
    # tail pole down to the ground at the back
    setc(c, '#5d4037'); c.set_line_width(11); c.move_to(CX + 40, TOPY - 20); c.line_to(CX + 330, BASEY + 10); c.stroke()
    c.set_line_width(6); c.move_to(CX + 200, 1120); c.line_to(CX + 110, 1035); c.stroke()

def L3(c, a, t):
    f = easeout(a)
    c.save(); c.translate(0, -(1 - f) * 260); c.set_source_rgba(1, 1, 1, 1)
    cap(c); c.restore()
    if 0.2 < a < 1 and prog < 3.999:
        u = (a - 0.2) / 0.8
        c.set_source_rgba(1, 1, 1, 0.8 * math.sin(u * math.pi)); c.set_line_width(6)
        c.arc(CX, TOPY - 40, 150, math.radians(200 + 60 * u), math.radians(250 + 60 * u)); c.stroke()

def hub(c, al=1.0):
    setc(c, '#4e342e', al); c.arc(CX, HUBY, 26, 0, 2 * math.pi); c.fill()
    setc(c, '#8d6e63', al); c.arc(CX, HUBY, 12, 0, 2 * math.pi); c.fill()

def gear(c, x, y, r, teeth, ang, col, al):
    setc(c, col, al)
    for k in range(teeth):
        a = ang + k * 2 * math.pi / teeth
        c.save(); c.translate(x + math.cos(a) * r, y + math.sin(a) * r); c.rotate(a); c.rectangle(-4, -7, 16, 14); c.restore(); c.fill()
    c.arc(x, y, r, 0, 2 * math.pi); c.set_line_width(12); c.stroke()
    c.set_line_width(7)
    for k in range(4):
        a = ang + k * math.pi / 2; c.move_to(x, y); c.line_to(x + math.cos(a) * r, y + math.sin(a) * r)
    c.stroke()

def L4(c, a, t):
    al = ease(a * 2)
    hub(c, al)
    # windshaft stub
    setc(c, '#6d4c41', al); c.rectangle(CX - 9, HUBY - 9, 60, 18); c.fill()
    vis = ease(a * 2.5) * (1 - ease((prog - 4.0) / 0.3))
    if vis > 0:
        x0, y0 = 650, 980
        rrect(c, x0, y0, 360, 300, 28); c.set_source_rgba(0.08, 0.1, 0.14, 0.82 * vis); c.fill()
        rot = t * 40
        setc(c, '#8d6e63', vis); c.rectangle(x0 + 20, y0 + 70, 200, 16); c.fill()
        gear(c, x0 + 135, y0 + 130, 62, 16, rot, '#d7a86e', vis)
        gear(c, x0 + 245, y0 + 150, 30, 8, -rot * 2, '#bcaaa4', vis)
        setc(c, '#bdbdbd', vis); c.rectangle(x0 + 215, y0 + 200, 60, 16); c.fill(); c.rectangle(x0 + 215, y0 + 218, 60, 14); c.fill()
        text_c(c, "brake wheel + gears", x0 + 180, y0 + 280, 32, '#ffe082', a=vis, shadow=False)

def sail(c, ang, frame, canvas):
    c.save(); c.translate(CX, HUBY); c.rotate(ang)
    L = R * frame
    setc(c, '#5d4037'); c.rectangle(0, -7, L, 14); c.fill()
    if frame > 0.25:
        x0 = R * 0.22; x1 = L
        if x1 > x0:
            w = 70
            setc(c, '#6d4c41'); c.set_line_width(4)
            c.rectangle(x0, 8, x1 - x0, w); c.stroke()
            for k in range(int((x1 - x0) / 32) + 1):
                x = x0 + k * 32; c.move_to(x, 8); c.line_to(x, 8 + w)
            c.move_to(x0, 8 + w / 2); c.line_to(x1, 8 + w / 2); c.stroke()
            if canvas > 0:
                cx1 = x0 + (x1 - x0) * canvas
                setc(c, '#f5ecd7', 0.95); c.rectangle(x0, 10, cx1 - x0, w - 4); c.fill()
                setc(c, '#d9ccb0'); c.set_line_width(2)
                for k in range(1, 4): c.move_to(x0, 10 + k * w / 4); c.line_to(cx1, 10 + k * w / 4)
                c.stroke()
    c.restore()

ANG0 = math.radians(-50)

def L5(c, a, t):
    if prog > 5.0001: return
    fr = ease(min(1, a * 1.6)); cv = ease((a - 0.5) / 0.5)
    for k in range(4): sail(c, ANG0 + k * math.pi / 2, fr, cv)
    hub(c)

def L6(c, a, t):
    spin = t * 55 * ease(a)
    for k in range(4): sail(c, ANG0 + spin + k * math.pi / 2, 1, 1)
    hub(c)
    al = ease(a)
    # wind lines
    for i in range(5):
        ph = (t * 18 + i * 0.21) % 1; x = -200 + ph * 1500; y = 640 + i * 85
        c.set_source_rgba(1, 1, 1, 0.55 * al * math.sin(ph * math.pi)); c.set_line_width(5)
        c.move_to(x, y); c.curve_to(x + 60, y - 20, x + 120, y + 20, x + 180, y); c.stroke()
    # flour sacks at the door
    for k, (x, y) in enumerate(((CX - 120, BASEY + 2), (CX - 175, BASEY + 6), (CX + 105, BASEY + 4))):
        s = ease((a - 0.3 - k * 0.15) / 0.3)
        if s <= 0: continue
        setc(c, '#efe3c8', s); c.move_to(x - 26, y); c.curve_to(x - 32, y - 50, x - 14, y - 70, x, y - 72); c.curve_to(x + 14, y - 70, x + 32, y - 50, x + 26, y); c.close_path(); c.fill()
        setc(c, '#8d6e63', s); c.rectangle(x - 10, y - 66, 20, 6); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
