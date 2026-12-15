from engine import *
accent = '#8bc34a'
prog = 0
X0, X1 = 270, 810          # wall span
LOGH = 36; NLOG = 10
BASE = GY - 36
TOP = BASE - NLOG * LOGH

def background(c, gt):
    sky(c, '#4f9fe0', '#d4ecff')
    sun(c, 0.2 + gt * 0.6, '#ffe082', 55)
    cloud(c, 90 + gt * 60, 660, 1.0); cloud(c, 800 - gt * 40, 720, 0.8)
    hills(c, '#8fbf8a', GY - 120, 180, 1.6, 0.3)
    for i in range(14):
        x = i * 82 + 20; pine(c, x, GY - 40 + (i % 3) * 8, 220 + (i * 37) % 90, '#2f6b3a')
    ground(c, '#7cb342', '#4e7d2d')
    for x, y in ((50, 1760), (1040, 1800), (150, 1900)):
        pine(c, x, y, 300, '#275c31')

def log(c, x0, x1, y, h, col='#c8915a', end=True):
    rrect(c, x0, y, x1 - x0, h, h / 2); setc(c, col); c.fill()
    setc(c, '#e3b07a', 0.8); c.rectangle(x0 + h / 2, y + 6, x1 - x0 - h, 5); c.fill()
    setc(c, '#8a5a33', 0.8); c.rectangle(x0 + h / 2, y + h - 8, x1 - x0 - h, 4); c.fill()
    if end:
        for ex in (x0 + h / 2, x1 - h / 2):
            setc(c, '#e8c290'); c.arc(ex, y + h / 2, h / 2 - 1, 0, 2 * math.pi); c.fill()
            setc(c, '#a8723f'); c.set_line_width(2); c.arc(ex, y + h / 2, h / 4, 0, 2 * math.pi); c.stroke()

def L1(c, a, t):
    shadow_ellipse(c, 540, GY + 30, 380 * ease(a * 1.5), 70, 0.0)
    c.save(); c.translate(540, GY + 10); c.scale(400 * ease(a * 1.4) + 1, 80); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); setc(c, '#a1887f', 0.9); c.fill()
    for i, x in enumerate((X0 - 20, X1 - 50)):
        al = ease(a * 2 - 0.6 - i * 0.3)
        if al > 0:
            rrect(c, x, BASE + 4 - 20 * (1 - al), 80, 34, 8); setc(c, '#9e9e9e', al); c.fill_preserve(); setc(c, '#616161', al); c.set_line_width(3); c.stroke()

def pile(c, a_strip, a_notch):
    for i in range(4):
        y = GY + 120 - i * 34 - (0 if i < 3 else 0)
        x0 = 840 + (i % 2) * 20; x1 = 1060
        col = mix('#6d4c41', '#d29a62', ease(a_strip * 4 - i))
        log(c, x0, x1, y, 32, col)
        if a_notch > 0 and i == 3:
            al = ease(a_notch)
            for nx in (x0 + 40, x1 - 60):
                c.save(); c.arc(nx, y, 16 * al, 0, math.pi); setc(c, '#5d3b1e', al); c.fill(); c.restore()

def L2(c, a, t):
    pile(c, a, 0)
    for i in range(6):
        al = ease(a * 2 - i * 0.2)
        setc(c, '#5d4037', al * 0.8); c.save(); c.translate(830 + i * 40, GY + 150 + (i % 2) * 12); c.rotate(0.4 * i); c.rectangle(-12, -4, 24, 8); c.restore(); c.fill()

def L3(c, a, t):
    pile(c, 1, a)

def L4(c, a, t):
    n = a * NLOG
    for i in range(NLOG):
        f = max(0, min(1, n - i))
        if f <= 0: break
        y = BASE - (i + 1) * LOGH - (1 - easeout(f)) * 160
        c.save(); setc(c, '#000000', 0); log(c, X0 - 30, X1 + 30, y, LOGH, '#c8915a' if i % 2 else '#bd8550'); c.restore()

def L5(c, a, t):
    setc(c, '#efe2c4'); c.set_line_width(7)
    xr = X0 + (X1 - X0) * a
    for i in range(1, NLOG):
        y = BASE - i * LOGH
        c.move_to(X0 - 5, y); c.line_to(xr, y)
    c.stroke()

def L6(c, a, t):
    # roof gable + roof
    r = easeout(a)
    dy = -(1 - r) * 250
    c.save(); c.translate(0, dy)
    apex = TOP - 230
    c.save(); poly(c, [(X0 - 10, TOP), (X1 + 10, TOP), (540, apex + 40)]); c.clip()
    for i in range(8):
        log(c, X0 - 20, X1 + 20, TOP - (i + 1) * 30, 30, '#c08650', end=False)
    c.restore()
    fillpoly(c, [(X0 - 70, TOP + 30), (540, apex), (560, apex + 18), (X0 - 40, TOP + 52)], '#5d4037')
    fillpoly(c, [(X1 + 70, TOP + 30), (540, apex), (520, apex + 18), (X1 + 40, TOP + 52)], '#6d4c41')
    c.restore()
    al = ease(a * 2 - 0.5)
    # door + window
    rrect(c, 495, BASE - 200, 110, 200, 8); setc(c, '#4e342e', al); c.fill()
    setc(c, '#ffca28', al); c.arc(585, BASE - 100, 7, 0, 2 * math.pi); c.fill()
    for wx in (330, 630):
        setc(c, '#3e2723', al); c.rectangle(wx, BASE - 230, 90, 80); c.fill()
        setc(c, '#ffe082', al * 0.9); c.rectangle(wx + 8, BASE - 222, 74, 64); c.fill()
        setc(c, '#3e2723', al); c.rectangle(wx + 42, BASE - 222, 6, 64); c.rectangle(wx + 8, BASE - 193, 74, 6); c.fill()
    # chimney
    ch = ease(a * 1.6 - 0.4)
    if ch > 0:
        cx0, cw = 745, 80; ctop = TOP - 210
        hgt = (BASE - ctop) * ch
        stones(c, cx0, BASE - hgt, cw, hgt, max(1, int(hgt / 40)), 2, '#9e9e9e', '#6b6b6b')
        if ch >= 1:
            for i in range(4):
                ph = (t * 30 + i / 4) % 1
                c.set_source_rgba(0.9, 0.9, 0.9, 0.55 * (1 - ph)); c.arc(cx0 + 40 + 40 * ph + 10 * math.sin(ph * 7), ctop - 20 - ph * 220, 18 + 30 * ph, 0, 2 * math.pi); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
