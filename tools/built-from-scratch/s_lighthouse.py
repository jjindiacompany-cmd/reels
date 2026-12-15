from engine import *
accent = '#e53935'
prog = 0
CX = 540; BASEY = 1220; TOPY = 690; NC = 14
SEA = 1210

def hw(y):
    u = (y - TOPY) / (BASEY - TOPY); return 92 + 88 * u ** 2.4

def night():
    return ease((prog - 5.0) / 0.8)

def background(c, gt):
    n = night()
    top = mix('#4aa3e0', '#0b1a33', n); bot = mix('#cfeaff', '#41557e', n)
    g = cairo.LinearGradient(0, 0, 0, SEA); g.add_color_stop_rgba(0, *top); g.add_color_stop_rgba(1, *bot)
    c.set_source(g); c.rectangle(0, 0, W, SEA + 2); c.fill()
    if n < 1: sun(c, 0.2 + gt * 0.5, '#fff3b0', 55, True) if n < 0.5 else None
    if n > 0:
        for i in range(40):
            x = (i * 263) % W; y = 520 + (i * 97) % 600
            c.set_source_rgba(1, 1, 1, 0.8 * n * (0.5 + 0.5 * math.sin(i + gt * 40))); c.arc(x, y, 2.5, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 1, 0.9, n); c.arc(900, 620, 40, 0, 2 * math.pi); c.fill()
    sea = mix('#2079b0', '#0e2c4d', n); sea2 = mix('#0f4d7a', '#06182c', n)
    g = cairo.LinearGradient(0, SEA, 0, H); g.add_color_stop_rgba(0, *sea); g.add_color_stop_rgba(1, *sea2)
    c.set_source(g); c.rectangle(0, SEA, W, H - SEA); c.fill()
    # rock
    fillpoly(c, [(250, 1330), (330, BASEY + 10), (420, BASEY - 10), (660, BASEY - 10), (760, BASEY + 15), (840, 1330), (900, 1400), (180, 1400)], mix('#5f5a55', '#2c2a28', n))
    # waves
    for i in range(8):
        y = SEA + 60 + i * 80; ph = gt * 30 + i
        c.set_source_rgba(1, 1, 1, 0.35 * (1 - 0.5 * n)); c.set_line_width(5); c.move_to(0, y)
        for x in range(0, W + 20, 20): c.line_to(x, y + 10 * math.sin(x / 50 + ph))
        c.stroke()
    sp = abs(math.sin(gt * 25))
    c.set_source_rgba(1, 1, 1, 0.7 * sp); c.arc(220, 1330 - 60 * sp, 30 * sp + 5, 0, 2 * math.pi); c.fill()
    c.arc(860, 1330 - 50 * sp, 26 * sp + 5, 0, 2 * math.pi); c.fill()

def L1(c, a, t):
    al = ease(a)
    for k in range(3):
        y = BASEY - 2 + k * 14; w = 210 + k * 40
        setc(c, '#8d8680', al); c.rectangle(CX - w, y, 2 * w, 12); c.fill()

def course(c, i, col_l='#efe8dc', col_r='#b9b1a3'):
    y1 = BASEY - i * (BASEY - TOPY) / NC; y0 = BASEY - (i + 1) * (BASEY - TOPY) / NC
    pts = [(CX - hw(y1), y1), (CX + hw(y1), y1), (CX + hw(y0), y0), (CX - hw(y0), y0)]
    poly(c, pts)
    g = cairo.LinearGradient(CX - 180, 0, CX + 180, 0); g.add_color_stop_rgba(0, *hexc(col_l)); g.add_color_stop_rgba(1, *hexc(col_r))
    c.set_source(g); c.fill_preserve(); setc(c, '#8b8376'); c.set_line_width(3); c.stroke()
    n = 5; off = 0.5 if i % 2 else 0
    for k in range(n):
        u = (k + off) / n * 2 - 1
        c.move_to(CX + u * hw(y1), y1); c.line_to(CX + u * hw(y0), y0)
    c.stroke()

def L2(c, a, t):
    n = a * 3
    for i in range(3):
        f = max(0, min(1, n - i))
        if f > 0:
            c.save(); c.translate(0, -(1 - easeout(f)) * 150); course(c, i); c.restore()
    vis = ease(a * 2) * (1 - ease((prog - 2.0) / 0.3))
    if vis > 0:   # dovetail inset
        x0, y0 = 700, 840
        rrect(c, x0, y0, 330, 220, 26); c.set_source_rgba(0.1, 0.1, 0.12, 0.75 * vis); c.fill()
        setc(c, '#efe8dc', vis)
        poly(c, [(x0 + 30, y0 + 70), (x0 + 140, y0 + 70), (x0 + 120, y0 + 110), (x0 + 160, y0 + 150), (x0 + 30, y0 + 150)]); c.fill()
        setc(c, '#cfc6b8', vis)
        poly(c, [(x0 + 300, y0 + 70), (x0 + 150, y0 + 70), (x0 + 130, y0 + 110), (x0 + 170, y0 + 150), (x0 + 300, y0 + 150)]); c.fill()
        text_c(c, "dovetail joint", x0 + 165, y0 + 205, 34, '#ffe082', a=vis, shadow=False)

def L3(c, a, t):
    n = 3 + a * (NC - 3)
    for i in range(3, NC):
        f = max(0, min(1, n - i))
        if f <= 0: break
        c.save(); c.translate(0, -(1 - easeout(f)) * 120); course(c, i); c.restore()

def L4(c, a, t):
    al = ease(a)
    y = BASEY - 10
    c.save(); c.move_to(CX - 34, y); c.line_to(CX - 34, y - 80); c.arc(CX, y - 80, 34, math.pi, 2 * math.pi); c.line_to(CX + 34, y); c.close_path()
    setc(c, '#3e2723', al); c.fill(); c.restore()
    for yy in (1020, 880, 760):
        lit = night()
        setc(c, mix('#2b2b33', '#ffcc66', lit), al); rrect(c, CX - 13, yy, 26, 48, 12); c.fill()

def L5(c, a, t):
    f = ease(a)
    c.save(); c.rectangle(0, TOPY + 8 - 220 * f, W, 400); c.clip()
    setc(c, '#37474f'); c.rectangle(CX - 130, TOPY - 14, 260, 22); c.fill()
    setc(c, '#263238'); c.set_line_width(4)
    for k in range(9): x = CX - 120 + k * 30; c.move_to(x, TOPY - 14); c.line_to(x, TOPY - 50)
    c.move_to(CX - 125, TOPY - 50); c.line_to(CX + 125, TOPY - 50); c.stroke()
    glow = night()
    setc(c, mix('#a7d8f0', '#fff59d', glow)); c.rectangle(CX - 72, TOPY - 130, 144, 116); c.fill()
    setc(c, '#263238'); c.set_line_width(6)
    for x in (CX - 72, CX - 24, CX + 24, CX + 72): c.move_to(x, TOPY - 130); c.line_to(x, TOPY - 14)
    c.stroke()
    c.arc(CX, TOPY - 130, 82, math.pi, 2 * math.pi); setc(c, '#c62828'); c.fill()
    setc(c, '#263238'); c.rectangle(CX - 4, TOPY - 250, 8, 40); c.fill(); c.arc(CX, TOPY - 212, 12, 0, 2 * math.pi); c.fill()
    c.restore()

def L6(c, a, t):
    al = ease(a)
    lx, ly = CX, TOPY - 72
    g = cairo.RadialGradient(lx, ly, 10, lx, ly, 260); g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.8 * al); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
    c.set_source(g); c.arc(lx, ly, 260, 0, 2 * math.pi); c.fill()
    ang = (t * 70) % (2 * math.pi)
    sx = math.cos(ang)
    for side in (1, -1):
        L = 900 * abs(sx) + 120; dirx = side * (1 if sx >= 0 else -1)
        spread = 60 + 40 * (1 - abs(sx))
        g = cairo.LinearGradient(lx, ly, lx + dirx * L, ly); g.add_color_stop_rgba(0, 1, 0.95, 0.6, (0.55 if side == 1 else 0.25) * al); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
        c.set_source(g); poly(c, [(lx, ly - 18), (lx + dirx * L, ly - spread), (lx + dirx * L, ly + spread), (lx, ly + 18)]); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
