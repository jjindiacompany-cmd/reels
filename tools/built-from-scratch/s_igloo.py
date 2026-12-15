from engine import *
accent = '#29b6f6'
CX, RX, RY = 520, 360, 400
prog = 0

def background(c, gt):
    sky(c, '#0d2b4e', '#9fd0f0')
    sun(c, 0.25 + gt * 0.5, '#fff3c4', 50)
    hills(c, '#dfeaf5', GY - 60, 140, 2.2, 0.6)
    hills(c, '#c9dcef', GY - 10, 70, 3.1, 2.0)
    ground(c, '#f2f8fd', '#bcd3ea')
    for i in range(9):  # footprints
        x = 300 + i * 30 + 20 * math.sin(i); y = 1800 - i * 50
        c.save(); c.translate(x + (12 if i % 2 else -12), y); c.scale(10, 16); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); setc(c, '#a9c3dd', 0.7); c.fill()

def hw(h): return RX * math.sqrt(max(0.0, 1 - h * h))
def yy(h): return GY - RY * h

def band_path(c, h0, h1):
    n = 24
    c.move_to(CX - hw(h0), yy(h0))
    for i in range(1, n + 1):
        h = h0 + (h1 - h0) * i / n; c.line_to(CX - hw(h), yy(h))
    for i in range(n, -1, -1):
        h = h0 + (h1 - h0) * i / n; c.line_to(CX + hw(h), yy(h))
    c.close_path()

def band(c, h0, h1, a, idx):
    if a <= 0: return
    c.save()
    xl = CX - hw(h0); xr = CX + hw(h0)
    c.rectangle(xl - 5, 0, (xr - xl + 10) * a, H); c.clip()
    band_path(c, h0, h1)
    g = cairo.LinearGradient(CX - RX, 0, CX + RX, 0); g.add_color_stop_rgba(0, *hexc('#ffffff')); g.add_color_stop_rgba(1, *hexc('#a9c7e3'))
    c.set_source(g); c.fill_preserve(); c.clip()
    setc(c, '#7fa6c9'); c.set_line_width(4)
    c.move_to(xl, yy(h0)); c.line_to(xr, yy(h0)); c.stroke()
    hm = (h0 + h1) / 2; wm = hw(hm); n = max(2, int(7 * wm / RX + 0.5))
    off = 0.5 if idx % 2 else 0
    for k in range(n + 1):
        x = CX - wm + (k + off) * (2 * wm / n)
        c.move_to(x, yy(h0)); c.line_to(x + (CX - x) * 0.06, yy(h1)); c.stroke()
    c.restore()

def L1(c, a, t):  # circle mark
    c.save(); c.set_dash([22, 14]); setc(c, '#4f7fae'); c.set_line_width(6)
    c.save(); c.translate(CX, GY); c.scale(RX + 10, 42); c.arc(0, 0, 1, math.pi, math.pi + 2 * math.pi * a); c.restore(); c.stroke(); c.restore()

def L2(c, a, t):  # cut pits + block pile
    for i, (x, w) in enumerate(((380, 90), (500, 80), (610, 90))):
        al = ease(a * 3 - i) * (1 - ease(prog - 2.2))
        setc(c, '#9db9d4', al); c.rectangle(x, GY - 6, w, 26); c.fill()
    n = int(a * 6 + 0.001)
    for i in range(n):
        r, col = divmod(i, 2)
        x = 880 + col * 98; y = GY + 20 - (r + 1) * 58
        rrect(c, x, y, 96, 56, 6); setc(c, '#f7fbff'); c.fill_preserve(); setc(c, '#8fb3d6'); c.set_line_width(3); c.stroke()

def L3(c, a, t): band(c, 0.0, 0.26, a, 0)

def L4(c, a, t):
    bands = [(0.26, 0.46), (0.46, 0.63), (0.63, 0.78), (0.78, 0.9)]
    for i, (h0, h1) in enumerate(bands):
        band(c, h0, h1, max(0, min(1, a * 4 - i)), i + 1)

def L5(c, a, t):
    dy = -(1 - easeout(a)) * 420
    c.save(); c.translate(0, dy); band(c, 0.9, 1.0, 1.0, 5)
    c.restore()

def L6(c, a, t):
    tx, rx, ry = 215, 125, 125
    c.save(); c.rectangle(0, 0, W, H); c.clip()
    c.save(); c.translate(tx, GY + 10); c.scale(rx, ry * a + 0.01); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(tx - rx, 0, tx + rx, 0); g.add_color_stop_rgba(0, *hexc('#ffffff')); g.add_color_stop_rgba(1, *hexc('#a9c7e3'))
    c.set_source(g); c.fill(); c.restore()
    al = ease(a * 2 - 0.8)
    # warm doorway glow
    gx, gy = tx - 45, GY + 10
    g = cairo.RadialGradient(gx, gy - 30, 5, gx, gy - 30, 110); g.add_color_stop_rgba(0, 1, 0.7, 0.3, 0.55 * al); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    c.set_source(g); c.arc(gx, gy - 30, 110, 0, 2 * math.pi); c.fill()
    c.save(); c.translate(gx, gy); c.scale(52, 70); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.set_source_rgba(0.2, 0.12, 0.08, al); c.fill()
    # vent
    setc(c, '#3b5875', al); c.arc(CX + 30, yy(0.86), 11, 0, 2 * math.pi); c.fill()
    for i in range(3):
        ph = (t * 40 + i / 3) % 1
        c.set_source_rgba(1, 1, 1, 0.5 * al * (1 - ph)); c.arc(CX + 30 + 15 * math.sin(ph * 6), yy(0.86) - 30 - ph * 120, 10 + ph * 18, 0, 2 * math.pi); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
