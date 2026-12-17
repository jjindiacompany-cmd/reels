from engine import *
accent = '#d84315'
prog = 0
si = 0
# lower block and upper (stepped back) block
LX0, LX1, LTOP = 170, 910, 1010
UX0, UX1, UTOP = 360, 760, 760
MUD = '#9a6a45'; BRICK = '#c69063'; PLASTER = '#d9a273'

def background(c, gt):
    sky(c, '#2f8fd8', '#bfe3fb')
    sun(c, 0.15 + gt * 0.7 if not (2.0 <= prog < 3.0) else 0.15 + (prog - 2.0) * 0.7, '#fff59d', 58)
    cloud(c, 700 - gt * 60, 600, 0.7)
    # mesas
    setc(c, '#c97b4f'); poly(c, [(0, GY - 120), (60, GY - 300), (300, GY - 300), (360, GY - 120)]); c.fill()
    setc(c, '#b0663f'); poly(c, [(640, GY - 120), (720, GY - 260), (1000, GY - 260), (1080, GY - 150), (1080, GY - 120)]); c.fill()
    ground(c, '#e2b47e', '#c38a55', GY - 120)
    for x, y, h in ((80, 1420, 120), (990, 1460, 150)):
        setc(c, '#4f8a3c'); rrect(c, x - 14, y - h, 28, h, 14); c.fill()
        rrect(c, x - 44, y - h * 0.7, 18, h * 0.35, 9); c.fill(); rrect(c, x - 44, y - h * 0.45, 40, 16, 8); c.fill()
        rrect(c, x + 26, y - h * 0.85, 18, h * 0.4, 9); c.fill(); rrect(c, x + 8, y - h * 0.5, 36, 16, 8); c.fill()

def gone():                      # foreground props are used up while the walls go up
    return ease((prog - 3.0) / 0.8)

def L1(c, a, t):
    al = 1 - gone()
    if al <= 0: return
    s = ease(min(1, a * 1.5))
    x, y = 300, 1650
    c.save(); c.translate(x, y); c.scale(200 * s + 1, 70 * s + 1); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    setc(c, MUD, al); c.fill()
    # straw strands
    n = int(40 * ease((a - 0.3) / 0.7))
    setc(c, '#f2d16b', al); c.set_line_width(4)
    for i in range(n):
        ang = i * 2.4 + (t * 20 if prog < 1 else 0); r = (i * 37) % 160
        px = x + math.cos(ang) * r; py = y + math.sin(ang) * r * 0.32
        c.move_to(px - 14, py - 4); c.line_to(px + 14, py + 4)
    c.stroke()
    # hoe
    if a > 0.2:
        sw = math.sin(t * 90) * 0.25 if prog < 1 else 0
        c.save(); c.translate(430, 1560); c.rotate(-0.7 + sw)
        setc(c, '#6d4c41', al); c.rectangle(-6, -180, 12, 220); c.fill()
        setc(c, '#78909c', al); c.rectangle(-30, 30, 60, 20); c.fill(); c.restore()

def mould(c, x, y, fill, al):
    w, h = 110, 55
    for k in range(4):
        bx = x + k * (w + 14)
        if fill > k / 4:
            f = min(1, (fill - k / 4) * 4)
            setc(c, MUD, al * f); c.rectangle(bx, y, w, h); c.fill()
    setc(c, '#8d5a2b', al); c.set_line_width(12)
    c.rectangle(x - 8, y - 6, 4 * (w + 14) + 2, h + 12); c.stroke()
    for k in range(1, 4): c.move_to(x + k * (w + 14) - 7, y - 6); c.line_to(x + k * (w + 14) - 7, y + h + 6)
    c.stroke()

def L2(c, a, t):
    al = 1 - gone()
    if al <= 0: return
    mould(c, 560, 1560, ease(a), al * ease(a * 4))

def L3(c, a, t):
    al = 1 - gone()
    if al <= 0: return
    dry = ease(a)
    col = mix(MUD, '#e0b07c', dry)
    rows, cols = 3, 7
    n = int(rows * cols * ease(min(1, a * 2)))
    for i in range(n):
        r, k = divmod(i, cols)
        x = 120 + k * 125 + (r % 2) * 30; y = 1740 + r * 60
        setc(c, col, al); c.rectangle(x, y, 100, 38); c.fill()
        setc(c, '#7a4e2c', al * 0.5); c.set_line_width(2); c.rectangle(x, y, 100, 38); c.stroke()
    if 0 < a < 1 and prog < 3:
        wk = min(4, 1 + int(a * 4))
        rrect(c, 760, 1420, 250, 80, 40); c.set_source_rgba(0.1, 0.08, 0.06, 0.75); c.fill()
        text_c(c, f"week {wk}", 885, 1475, 44, '#ffe082', shadow=False)
    # heat shimmer
    if 0 < a < 1:
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3)
        for k in range(5):
            x = 200 + k * 160; y = 1700 - (t * 600 + k * 30) % 80
            c.move_to(x, y)
            for j in range(6): c.line_to(x + 8 * math.sin(j + t * 100), y - j * 10)
            c.stroke()

def brick_wall(c, x0, x1, ybot, ytop, col=BRICK):
    if ybot - ytop < 1: return
    stones(c, x0, ytop, x1 - x0, ybot - ytop, max(1, int((ybot - ytop) / 34)), int((x1 - x0) / 70), col, '#8a5a36')

def L4(c, a, t):
    f = ease(a)
    # lower block rises in the first 65%, upper block after
    lf = ease(min(1, f / 0.65)); uf = ease(max(0, (f - 0.55) / 0.45))
    brick_wall(c, LX0, LX1, GY, GY - (GY - LTOP) * lf)
    if uf > 0:
        brick_wall(c, UX0, UX1, LTOP, LTOP - (LTOP - UTOP) * uf)
    # openings (door + windows) kept free
    setc(c, '#4a2c1a')
    if lf > 0.6: c.rectangle(470, GY - 190 * min(1, (lf - 0.6) / 0.4 * 1.2), 110, 190 * min(1, (lf - 0.6) / 0.4 * 1.2)); c.fill()
    if lf > 0.95:
        c.rectangle(250, 1130, 90, 80); c.rectangle(720, 1130, 90, 80); c.fill()
    if uf > 0.95:
        c.rectangle(520, 860, 80, 70); c.fill()

def vigas(c, f, y, x0, x1, n):
    for k in range(n):
        g = ease(f * (n + 2) - k)
        if g <= 0: continue
        x = x0 + 40 + k * (x1 - x0 - 80) / (n - 1)
        yy = y - (1 - g) * 200
        setc(c, '#6d4524'); c.arc(x, yy, 17, 0, 2 * math.pi); c.fill()
        setc(c, '#a57447'); c.arc(x, yy, 10, 0, 2 * math.pi); c.fill()

def L5(c, a, t):
    f = ease(a)
    vigas(c, min(1, f * 1.6), LTOP + 26, LX0, LX1, 9)
    vigas(c, max(0, f * 1.6 - 0.6), UTOP + 26, UX0, UX1, 5)
    if f > 0.6:
        g = (f - 0.6) / 0.4
        setc(c, '#a97650', g); c.rectangle(LX0 - 6, LTOP - 14, LX1 - LX0 + 12, 16); c.fill()
        c.rectangle(UX0 - 6, UTOP - 14, UX1 - UX0 + 12, 16); c.fill()

def L6(c, a, t):
    f = ease(a)
    # plaster wipes left -> right
    c.save(); c.rectangle(0, 0, LX0 + (LX1 - LX0 + 40) * f, H); c.clip()
    g = cairo.LinearGradient(0, UTOP, 0, GY); g.add_color_stop_rgba(0, *hexc('#e2ad7d')); g.add_color_stop_rgba(1, *hexc('#c98d5d'))
    c.set_source(g)
    rrect(c, LX0, LTOP - 14, LX1 - LX0, GY - LTOP + 14, 14); c.fill()
    c.set_source(g); rrect(c, UX0, UTOP - 14, UX1 - UX0, LTOP - UTOP + 14, 14); c.fill()
    c.set_source_rgba(0.5, 0.3, 0.15, 0.25); c.rectangle(LX0, GY - 18, LX1 - LX0, 18); c.fill()
    c.restore()
    vigas(c, 1, LTOP + 26, LX0, LX1, 9); vigas(c, 1, UTOP + 26, UX0, UX1, 5)
    # door, windows, ladder appear after plaster
    al = ease((a - 0.5) / 0.4)
    if al > 0:
        setc(c, '#2f5d8a', al); c.rectangle(470, GY - 190, 110, 190); c.fill()
        setc(c, '#5d3a1f', al); c.set_line_width(6); c.rectangle(470, GY - 190, 110, 190); c.stroke()
        for x, y, w, h in ((250, 1130, 90, 80), (720, 1130, 90, 80), (520, 860, 80, 70)):
            setc(c, '#2f5d8a', al); c.rectangle(x, y, w, h); c.fill()
            setc(c, '#5d3a1f', al); c.set_line_width(6); c.rectangle(x, y, w, h); c.stroke()
            c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.stroke()
        # ladder to the upper roof
        setc(c, '#6d4524', al); c.set_line_width(9)
        c.move_to(800, GY); c.line_to(850, LTOP - 60); c.move_to(860, GY); c.line_to(905, LTOP - 60); c.stroke()
        c.set_line_width(6)
        for k in range(1, 8):
            u = k / 8; c.move_to(800 + 50 * u, GY - (GY - LTOP + 60) * u); c.line_to(860 + 45 * u, GY - (GY - LTOP + 60) * u)
        c.stroke()
        # chilli ristra by the door
        for k in range(8):
            setc(c, '#c62828', al); c.save(); c.translate(610 + (k % 2) * 10, GY - 170 + k * 16); c.scale(9, 14); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
