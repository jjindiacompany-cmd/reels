from engine import *
accent = '#ef6c00'
prog = 0
CX = 540; RX = 385; EY = 62; WH = 260
BOT = GY + 20            # floor centre y
TOPY = BOT - WH          # wall top centre y
CROWN = TOPY - 235

def arc_y(base, x):      # front arc
    u = (x - CX) / RX; return base + EY * math.sqrt(max(0, 1 - u * u))

def background(c, gt):
    sky(c, '#2f86d1', '#c4e6ff')
    sun(c, 0.15 + gt * 0.7, '#fff59d', 55)
    cloud(c, 100 + gt * 80, 690, 1.0); cloud(c, 780 - gt * 50, 640, 0.75)
    hills(c, '#8aa3c0', GY - 150, 260, 2.4, 0.4)
    hills(c, '#6d8db0', GY - 70, 150, 3.4, 1.9)
    ground(c, '#a5d16a', '#6a9f3a', GY - 60)
    hills(c, '#93c45a', GY - 40, 20, 5, 0.3)
    for i, (x, y) in enumerate(((150, 1560), (260, 1620), (860, 1590), (950, 1680), (200, 1760))):
        x += 25 * math.sin(gt * 6 + i)
        setc(c, '#4e342e'); c.rectangle(x - 22, y + 10, 7, 30); c.rectangle(x + 16, y + 10, 7, 30); c.fill()
        c.save(); c.translate(x, y); c.scale(48, 30); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); setc(c, '#fafafa'); c.fill()
        setc(c, '#4e342e'); c.arc(x + (46 if i % 2 else -46), y - 10, 16, 0, 2 * math.pi); c.fill()

def wall_path(c, x0, x1, top, bot):
    n = 30; c.move_to(x0, arc_y(top, x0))
    for i in range(n + 1): x = x0 + (x1 - x0) * i / n; c.line_to(x, arc_y(top, x))
    for i in range(n, -1, -1): x = x0 + (x1 - x0) * i / n; c.line_to(x, arc_y(bot, x))
    c.close_path()

def cover_path(c):
    n = 40
    c.move_to(CX - RX, TOPY)
    c.line_to(CX - 62, CROWN)
    c.line_to(CX + 62, CROWN)
    c.line_to(CX + RX, TOPY)
    for i in range(n, -1, -1): x = CX - RX + 2 * RX * i / n; c.line_to(x, arc_y(BOT, x)) if False else None
    c.line_to(CX + RX, arc_y(BOT, CX + RX))
    for i in range(n, -1, -1): x = CX - RX + 2 * RX * i / n; c.line_to(x, arc_y(BOT, x))
    c.close_path()

def door(c, al, fancy=False):
    dx0, dx1 = CX - 45, CX + 45; db = arc_y(BOT, CX); dt = db - 175
    setc(c, '#e65100', al); c.rectangle(dx0 - 10, dt - 10, dx1 - dx0 + 20, db - dt + 10); c.fill()
    setc(c, '#ff8f00' if fancy else '#bf360c', al); c.rectangle(dx0, dt, dx1 - dx0, db - dt); c.fill()
    if fancy:
        setc(c, '#ffd54f', al); c.set_line_width(4)
        for k in range(3):
            y = dt + 30 + k * 50; c.rectangle(dx0 + 14, y, dx1 - dx0 - 28, 34)
        c.stroke()

def L1(c, a, t):
    s = ease(a)
    c.save(); c.translate(CX, BOT); c.scale(RX * s + 1, EY * s + 0.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    setc(c, '#c08a4f'); c.fill_preserve(); setc(c, '#8d5f2f'); c.set_line_width(4); c.stroke()
    door(c, ease(a * 2 - 1))

def L2(c, a, t):
    s = ease(a); x0 = CX - RX * s; x1 = CX + RX * s
    c.save(); wall_path(c, x0, x1, TOPY, BOT); c.clip()
    setc(c, '#f3e2c0', 0.25); c.paint()
    setc(c, '#c77d2e'); c.set_line_width(6)
    for k in range(-30, 30):
        x = CX + k * 30
        c.move_to(x, TOPY - 10); c.line_to(x + 300, BOT + 80); c.move_to(x, TOPY - 10); c.line_to(x - 300, BOT + 80)
    c.stroke(); c.restore()
    setc(c, '#a0601e'); c.set_line_width(5); wall_path(c, x0, x1, TOPY, BOT); c.stroke()
    door(c, 1)

def crown(c, al):
    c.save(); c.translate(CX, CROWN); c.scale(62, 16); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    setc(c, '#ff8f00', al); c.set_line_width(9); c.stroke()
    setc(c, '#e65100', al); c.set_line_width(3)
    for k in range(8):
        ang = k * math.pi / 4; c.move_to(CX, CROWN); c.line_to(CX + 62 * math.cos(ang), CROWN + 16 * math.sin(ang))
    c.stroke()

def L3(c, a, t):
    h = ease(a) * (BOT - CROWN)
    for x in (CX - 30, CX + 30):
        setc(c, '#ef6c00'); c.rectangle(x - 8, BOT - h, 16, h); c.fill()
    if a > 0.6: crown(c, (a - 0.6) / 0.4)
    door(c, 1)

def L4(c, a, t):
    N = 40; n = int(N * ease(a))
    setc(c, '#e08a2e'); c.set_line_width(5)
    for k in range(n):
        ang = 2 * math.pi * k / N + math.pi / 2
        ex = CX + RX * math.cos(ang); ey = TOPY + EY * math.sin(ang)
        sx = CX + 62 * math.cos(ang); sy = CROWN + 16 * math.sin(ang)
        c.move_to(sx, sy); c.line_to(ex, ey)
    c.stroke(); crown(c, 1); door(c, 1)

def L5(c, a, t):
    f = ease(a)
    c.save(); top = BOT + EY + 10 - (BOT + EY + 10 - CROWN + 20) * f
    c.rectangle(0, top, W, H); c.clip()
    cover_path(c); setc(c, '#e9dcc0'); c.fill()
    c.restore()
    if f > 0.95: crown(c, 1)
    door(c, 1)

def L6(c, a, t):
    f = ease(a)
    cover_path(c); setc(c, '#fbfaf6', f); c.fill()
    # roof shading
    c.save(); cover_path(c); c.clip()
    g = cairo.LinearGradient(CX - RX, 0, CX + RX, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0.5, 0.55, 0.6, 0.35 * f)
    c.set_source(g); c.paint(); c.restore()
    setc(c, '#5d4037', f); c.set_line_width(7)
    for frac in (0.3, 0.65):
        y = TOPY + (BOT - TOPY) * frac; n = 30
        c.move_to(CX - RX, arc_y(y, CX - RX))
        for i in range(n + 1): x = CX - RX + 2 * RX * i / n; c.line_to(x, arc_y(y, x))
        c.stroke()
    for k in (-0.6, -0.2, 0.2, 0.6):
        c.move_to(CX + 62 * k, CROWN + 6); c.line_to(CX + RX * k, arc_y(TOPY, CX + RX * k)); c.stroke()
    crown(c, 1); door(c, 1, fancy=f > 0.5)
    if f >= 1:
        for i in range(3):
            ph = (t * 30 + i / 3) % 1
            c.set_source_rgba(0.85, 0.85, 0.85, 0.5 * (1 - ph)); c.arc(CX + 20 * math.sin(ph * 6), CROWN - 30 - ph * 200, 14 + 24 * ph, 0, 2 * math.pi); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
