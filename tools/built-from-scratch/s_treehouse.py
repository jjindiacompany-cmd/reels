from engine import *
accent = '#2e7d32'
prog = 0
si = 0
WOOD = '#b9824f'; DARK = '#6b4226'; BARK = '#7a5236'
FX0, FX1, FY = 240, 840, 1170      # floor
HX0, HX1, HY = 345, 735, 985       # house walls (top y)

def blob(c, x, y, r, col):
    setc(c, col); c.arc(x, y, r, 0, 2 * math.pi); c.fill()

def background(c, gt):
    sky(c, '#4fb3e8', '#d8f1fb')
    sun(c, 0.1 + gt * 0.8, '#fff176', 56)
    cloud(c, 60 + gt * 70, 720, 0.7); cloud(c, 850 - gt * 60, 660, 0.6)
    hills(c, '#8fc98a', GY + 10, 190, 2.2, 0.6); hills(c, '#6fb36b', GY + 40, 120, 3.1, 2.0)
    ground(c, '#62a353', '#3f7a39', GY + 20)
    for x, y, h in ((70, GY + 60, 200), (1010, GY + 50, 220), (930, GY + 30, 140)): pine(c, x, y, h)
    for i in range(26):
        x = (i * 197) % 1080; y = GY + 120 + (i * 83) % 420
        setc(c, '#ffe082' if i % 3 else '#ffffff'); c.arc(x, y, 6, 0, 2 * math.pi); c.fill()

def sway(t): return 5 * math.sin(t * 70)

def L1(c, a, t):
    g = easeout(a); sw = sway(t)
    c.save(); c.translate(540, GY + 130); c.scale(0.15 + 0.85 * g, 0.05 + 0.95 * g); c.translate(-540, -(GY + 130))
    shadow_ellipse(c, 540, GY + 135, 260, 34)
    # canopy
    for x, y, r, col in ((330, 880, 150, '#2f7d3b'), (760, 880, 155, '#2f7d3b'), (540, 800, 190, '#2f7d3b'), (400, 780, 140, '#3c9248'), (690, 770, 145, '#3c9248'), (540, 730, 140, '#4caf58'), (270, 960, 100, '#3c9248'), (820, 965, 100, '#3c9248')):
        blob(c, x + sw * (1400 - y) / 500, y, r, col)
    # trunk
    c.move_to(455, GY + 140); c.curve_to(490, GY + 60, 488, 1100, 492, 900); c.line_to(588, 900)
    c.curve_to(592, 1100, 590, GY + 60, 625, GY + 140); c.close_path(); setc(c, BARK); c.fill()
    setc(c, '#5d3d27'); c.set_line_width(5)
    for x, y0, y1 in ((515, 1000, 1120), (560, 1060, 1240), (520, 1230, 1400), (575, 1300, 1420)): c.move_to(x, y0); c.line_to(x + 4, y1)
    c.stroke()
    c.set_line_width(44); setc(c, BARK); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(520, 1000); c.line_to(390, 860); c.move_to(560, 1000); c.line_to(700, 850); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.restore()

def L2(c, a, t):
    f = ease(a)
    for s in (-1, 1):
        x = 540 + s * (48 + 34 * 1) + s * 160 * (1 - f)
        setc(c, '#546e7a'); c.rectangle(min(x, x - s * 70), 1219, 70, 20); c.fill()
        rrect(c, x - 13, 1204, 26, 50, 6); setc(c, '#90a4ae'); c.fill()
    if 0 < a < 1:   # wrench
        c.save(); c.translate(700 - 60 * f, 1229); c.rotate(math.sin(a * 20) * 0.5)
        setc(c, '#eceff1'); c.rectangle(0, -10, 170, 20); c.fill(); c.arc(0, 0, 30, 0, 2 * math.pi); c.fill()
        setc(c, '#546e7a'); c.arc(0, 0, 15, 0, 2 * math.pi); c.fill(); c.restore()

def L3(c, a, t):
    f = ease(a); dy = -260 * (1 - f)
    setc(c, '#455a64')
    for s in (-1, 1): c.rectangle(540 + s * 82 - 26, 1196 + dy, 52, 24); c.fill()
    setc(c, DARK); c.rectangle(FX0 + 20, FY + 6 + dy, FX1 - FX0 - 40, 34); c.fill()
    setc(c, '#8a5a36'); c.rectangle(FX0 + 20, FY + 6 + dy, FX1 - FX0 - 40, 10); c.fill()

def L4(c, a, t):
    f = ease(a)
    c.set_line_width(24); setc(c, DARK)
    b = ease(min(1, a * 1.8))
    for s in (-1, 1):
        x0, y0 = 540 + s * 56, 1345; x1, y1 = 540 + s * 250, FY + 34
        c.move_to(x0, y0); c.line_to(x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)
    c.stroke()
    n = 12; w = (FX1 - FX0) / n
    for k in range(n):
        g = ease(f * (n + 3) - k) if a < 1 else 1
        if g <= 0: continue
        setc(c, WOOD if k % 2 else '#c8935f', min(1, g)); c.rectangle(FX0 + k * w, FY - 12 - 120 * (1 - min(1, g)), w - 3, 22); c.fill()

def walls(c, dy):
    for k in range(13):
        w = (HX1 - HX0) / 13
        setc(c, '#d29a62' if k % 2 else '#c98d55'); c.rectangle(HX0 + k * w, HY + dy, w + 1, FY - 12 - HY); c.fill()
    setc(c, DARK); c.set_line_width(8); c.rectangle(HX0, HY + dy, HX1 - HX0, FY - 12 - HY); c.stroke()
    rrect(c, 400, HY + 40 + dy, 100, 84, 8); setc(c, '#bfe9ff'); c.fill(); rrect(c, 400, HY + 40 + dy, 100, 84, 8); setc(c, DARK); c.set_line_width(8); c.stroke()
    c.move_to(450, HY + 40 + dy); c.line_to(450, HY + 124 + dy); c.stroke()
    setc(c, '#7b3f1d'); rrect(c, 590, HY + 46 + dy, 88, FY - 12 - HY - 46, 10); c.fill()
    setc(c, '#ffd54f'); c.arc(662, HY + 118 + dy, 6, 0, 2 * math.pi); c.fill()

def L5(c, a, t):
    f = ease(a); dy = 330 * (1 - f)
    if a < 1:
        setc(c, '#efe0b9'); c.set_line_width(6); c.move_to(HX0 + 30, 820); c.line_to(HX0 + 30, HY + dy); c.move_to(HX1 - 30, 820); c.line_to(HX1 - 30, HY + dy); c.stroke()
    walls(c, dy)

def L6(c, a, t):
    f = ease(min(1, a * 1.6)); dy = -200 * (1 - f)
    fillpoly(c, [(HX0 - 50, HY + 12 + dy), (540, 845 + dy), (HX1 + 50, HY + 12 + dy)], '#b5483a')
    setc(c, '#8e3529'); c.set_line_width(5)
    for k in range(1, 5):
        u = k / 5; hw = (HX1 - HX0 + 100) / 2 * u; y = 845 + (HY + 12 - 845) * u + dy; c.move_to(540 - hw, y); c.line_to(540 + hw, y)
    c.stroke()
    g = ease((a - 0.45) / 0.5)
    if g > 0:
        setc(c, DARK, g); c.set_line_width(9)
        for x in (FX0 + 8, FX0 + 55, HX0 - 12, HX1 + 12, FX1 - 55, FX1 - 8): c.move_to(x, FY - 12); c.line_to(x, FY - 12 - 80 * g)
        for x0, x1 in ((FX0 + 4, HX0 - 8), (HX1 + 8, FX1 - 4)):
            for yy in (80, 42): c.move_to(x0, FY - 12 - yy * g); c.line_to(x1, FY - 12 - yy * g)
        c.stroke()
        # rope ladder
        setc(c, '#f0dcae', g); c.set_line_width(7); y1 = FY + (GY + 120 - FY) * g
        c.move_to(770, FY + 10); c.line_to(775, y1); c.move_to(825, FY + 10); c.line_to(832, y1); c.stroke()
        setc(c, WOOD, g); c.set_line_width(11); y = FY + 45
        while y < y1: c.move_to(762, y); c.line_to(838, y); y += 36
        c.stroke()
        # lantern glow
        gl = cairo.RadialGradient(540, HY + 40, 2, 540, HY + 40, 70); gl.add_color_stop_rgba(0, 1, .9, .5, .9 * g); gl.add_color_stop_rgba(1, 1, .9, .5, 0)
        c.set_source(gl); c.arc(540, HY + 40, 70, 0, 7); c.fill(); setc(c, '#ffd54f', g); c.arc(540, HY + 40, 13, 0, 7); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
