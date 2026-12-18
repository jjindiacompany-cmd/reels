from engine import *
accent = '#00838f'
prog = 0
si = 0
CX, CY, R = 400, 1180, 235
WD = '#a06a38'; DK = '#5f3d20'

def rotang(t):
    k = max(0, prog - 5.55) / .45
    return min(1, k) * t * 75

def background(c, gt):
    sky(c, '#58b0e6', '#dff2f5')
    sun(c, 0.1 + gt * 0.8, '#fff59d', 54)
    cloud(c, 560 + gt * 60, 660, .7); cloud(c, 60 - gt * 20, 640, .55)
    hills(c, '#8cc084', 1290, 260, 1.6, 2.6); hills(c, '#6dab66', 1320, 120, 2.8, .6)
    for x, y, h in ((1020, 1330, 260), (940, 1325, 190), (40, 1180, 190)): pine(c, x, y, h)
    ground(c, '#6aa757', '#3e7438')
    # bank on the left (high ground for the flume)
    c.move_to(0, 960); c.curve_to(90, 960, 130, 985, 140, 1060); c.curve_to(150, 1250, 150, 1380, 120, 1480); c.line_to(0, 1500); c.close_path(); setc(c, '#5d9850'); c.fill()
    c.move_to(140, 1050); c.curve_to(152, 1250, 150, 1380, 120, 1480); c.line_to(60, 1490); c.curve_to(100, 1350, 110, 1200, 100, 1060); c.close_path(); setc(c, '#8a6a48'); c.fill()
    # hilltop stream
    c.set_line_width(22); setc(c, '#49b6dd'); c.move_to(0, 968); c.line_to(95, 974); c.stroke()

def L1(c, a, t):
    f = ease(a)
    w = 1080 * f; wet = ease((prog - 5.6) / .3)
    c.move_to(130, 1400); c.curve_to(300, 1490, 560, 1490, 130 + w, 1440); c.line_to(130 + w, 1540); c.curve_to(560, 1600, 260, 1590, 110, 1500); c.close_path()
    setc(c, '#6d4c30'); c.fill_preserve(); setc(c, '#4c331d'); c.set_line_width(8); c.stroke()
    if wet > 0:
        c.save(); c.move_to(150, 1430); c.curve_to(300, 1510, 560, 1510, 1080, 1462); c.line_to(1080, 1532); c.curve_to(560, 1590, 270, 1580, 130, 1500); c.close_path(); setc(c, '#2fa3c9', wet); c.fill_preserve(); c.clip()
        c.set_source_rgba(1, 1, 1, .6 * wet); c.set_line_width(6)
        for i in range(14): x = (i * 97 + t * 4000) % 1150; y = 1480 + (i * 31) % 70; c.move_to(x, y); c.line_to(x + 50, y - 2)
        c.stroke(); c.restore()
    if 0 < a < 1:
        x = 130 + min(w, 850); c.save(); c.translate(x, 1480); c.rotate(.5 * math.sin(a * 50)); setc(c, '#c58b4f'); c.rectangle(-7, -200, 14, 180); c.fill(); fillpoly(c, [(-34, -40), (34, -40), (20, 30), (-20, 30)], '#cfd8dc'); c.restore()

def L2(c, a, t):
    f = ease(a); h = 480 * min(1, f * 1.3); r = ease((a - .65) / .35)
    c.save(); c.rectangle(440, 1440 - h, 520, h); c.clip(); stones(c, 470, 960, 450, 480, 11, 8, '#b7ae9f', '#857c6e'); c.restore()
    if r > 0:
        dy = -160 * (1 - r)
        fillpoly(c, [(430, 975 + dy), (540, 800 + dy), (850, 800 + dy), (960, 975 + dy)], '#9c4a35')
        setc(c, '#7c3728'); c.set_line_width(5)
        for k in range(1, 5): u = k / 5; c.move_to(540 - 110 * u, 800 + 175 * u + dy); c.line_to(850 + 110 * u, 800 + 175 * u + dy)
        c.stroke()
        setc(c, '#5b3a21', r); rrect(c, 770, 1270, 100, 170, 12); c.fill(); setc(c, '#ffe7a0', r); c.rectangle(730, 1060, 80, 80); c.fill(); setc(c, DK, r); c.set_line_width(8); c.rectangle(730, 1060, 80, 80); c.move_to(770, 1060); c.line_to(770, 1140); c.stroke()

def L3(c, a, t):
    f = ease(a); dx = -420 * (1 - f)
    # support post + axle end
    setc(c, DK); fillpoly(c, [(CX - 70, 1470), (CX - 40, 1470), (CX - 4, CY + 6), (CX - 22, CY + 6)], DK); fillpoly(c, [(CX + 70, 1470), (CX + 40, 1470), (CX + 4, CY + 6), (CX + 22, CY + 6)], DK)
    setc(c, '#8a5a30'); c.rectangle(CX + dx - 20, CY - 24, 130, 48); c.fill()
    setc(c, '#c48d52'); c.arc(CX + dx, CY, 36, 0, 7); c.fill(); setc(c, DK); c.set_line_width(7); c.arc(CX + dx, CY, 36, 0, 7); c.stroke(); c.arc(CX + dx, CY, 10, 0, 7); c.fill()

def L4(c, a, t):
    f = ease(a); c.save(); c.translate(CX, CY); c.rotate(rotang(t))
    n = 8
    for k in range(n):
        g = ease(f * 10 - k) if a < 1 else 1
        if g <= 0: continue
        c.save(); c.rotate(k * 2 * math.pi / n); setc(c, WD); c.rectangle(-11, -R * g, 22, R * g); c.fill(); setc(c, DK); c.set_line_width(3); c.rectangle(-11, -R * g, 22, R * g); c.stroke(); c.restore()
    rg = ease((a - .4) / .6)
    if rg > 0:
        for r, w in ((R, 30), (R - 58, 18)):
            c.set_line_width(w + 6); setc(c, DK); c.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * rg); c.stroke(); c.set_line_width(w); setc(c, WD); c.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * rg); c.stroke()
    setc(c, '#c48d52'); c.arc(0, 0, 34, 0, 7); c.fill(); setc(c, DK); c.arc(0, 0, 10, 0, 7); c.fill(); c.restore()

NB = 18
def L5(c, a, t):
    f = ease(a); ra = rotang(t); wet = ease((prog - 5.6) / .3)
    for k in range(NB):
        g = ease(f * (NB + 2) - k) if a < 1 else 1
        if g <= 0: continue
        an = (k * 2 * math.pi / NB + ra) % (2 * math.pi)      # 0 = top, clockwise
        c.save(); c.translate(CX, CY); c.rotate(an); c.translate(0, -R - 80 * (1 - g))
        if wet > 0 and .1 < an < 2.4: fillpoly(c, [(-24, -42), (20, -30), (20, 8), (-24, 8)], '#49b6dd', a=wet)
        c.set_line_width(11); setc(c, '#7d4f28', g); c.move_to(-30, -50); c.line_to(-24, 8); c.line_to(26, 8); c.line_to(30, -18); c.stroke(); c.restore()

def L6(c, a, t):
    f = ease(min(1, a * 1.9)); y = 908; xe = CX + 12
    xx = 60 + (xe - 60) * f
    setc(c, DK)
    for x in (150, 270):
        if xx > x: c.rectangle(x, y + 22, 18, 1480 - y if x == 150 else 60); c.fill()
    setc(c, WD); c.rectangle(40, y, xx - 40, 34); c.fill(); setc(c, '#7d4f28'); c.rectangle(40, y + 26, xx - 40, 10); c.fill()
    w = ease((a - .55) / .2)
    if w > 0:
        setc(c, '#49b6dd'); c.rectangle(40, y - 8, (xe - 40) * w, 14); c.fill()
        if w >= .99:
            c.set_line_width(34); setc(c, '#6fcbe8', .95); c.move_to(xe - 6, y + 4); c.curve_to(xe + 40, y + 4, xe + 62, y + 30, xe + 66, y + 80); c.stroke()
            c.set_source_rgba(1, 1, 1, .8)
            for i in range(16):
                u = (i / 16 + t * 60) % 1; an = .5 + i * .13; c.arc(CX + (R + 60 + 16 * math.sin(i * 5)) * math.sin(an + u * 1.6), CY - (R + 40) * math.cos(an + u * 1.6), 5 + i % 4, 0, 7); c.fill()
            for i in range(18):
                u = (i / 18 + t * 70) % 1; c.arc(CX + 60 + (i * 53) % 160 - 40, 1500 - 60 * u * (1 - u) * 4, 6 + i % 5, 0, 7); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
