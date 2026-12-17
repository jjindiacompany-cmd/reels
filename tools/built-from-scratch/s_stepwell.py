from engine import *
accent = '#f4511e'
prog = 0
si = 0
CX = 540
TOPY = 820; BOTY = 1640      # pit rim / floor
TW, BW = 470, 120            # half widths
NL = 13

def hw(y):
    u = (y - TOPY) / (BOTY - TOPY); return TW + (BW - TW) * u

def lvl_y(i):                 # top edge of level i (0 = top)
    return TOPY + (BOTY - TOPY) * i / NL

def pit_pts(depth=1.0):
    yb = TOPY + (BOTY - TOPY) * depth
    return [(CX - TW, TOPY), (CX + TW, TOPY), (CX + hw(yb), yb), (CX - hw(yb), yb)]

def rain_amt():
    return ease((prog - 5.0) / 0.4) * (1 if si == 6 else 0)

def background(c, gt):
    r = rain_amt()
    top = mix('#f6b26b', '#7d8aa0', r); bot = mix('#ffe8c2', '#c9cfd8', r)
    g = cairo.LinearGradient(0, 0, 0, TOPY); g.add_color_stop_rgba(0, *top); g.add_color_stop_rgba(1, *bot)
    c.set_source(g); c.rectangle(0, 0, W, TOPY + 2); c.fill()
    if r < 1: sun(c, 0.25 + gt * 0.5, '#fff3c4', 50)
    hills(c, '#d39a64', TOPY - 30, 90, 2.5, 1.0)
    for x in (90, 980):
        setc(c, '#6f8f3a'); c.arc(x, TOPY - 70, 55, 0, 2 * math.pi); c.fill(); c.arc(x + 40, TOPY - 40, 40, 0, 2 * math.pi); c.fill()
        setc(c, '#6d4c41'); c.rectangle(x - 6, TOPY - 40, 12, 40); c.fill()
    # earth cross-section
    g = cairo.LinearGradient(0, TOPY, 0, H); g.add_color_stop_rgba(0, *hexc('#c9935a')); g.add_color_stop_rgba(1, *hexc('#8a5a32'))
    c.set_source(g); c.rectangle(0, TOPY, W, H - TOPY); c.fill()
    setc(c, '#b07a45'); c.rectangle(0, TOPY, W, 14); c.fill()
    c.set_source_rgba(0.35, 0.2, 0.08, 0.25)
    for i in range(70):
        x = (i * 211) % W; y = TOPY + 40 + (i * 137) % (H - TOPY - 60)
        c.arc(x, y, 4 + i % 5, 0, 2 * math.pi); c.fill()
    # groundwater layer
    g = cairo.LinearGradient(0, BOTY - 30, 0, H); g.add_color_stop_rgba(0, *hexc('#3b87c4', 0.75)); g.add_color_stop_rgba(1, *hexc('#1d4f7a', 0.9))
    c.set_source(g); c.move_to(0, H)
    for x in range(0, W + 21, 20): c.line_to(x, BOTY - 30 + 6 * math.sin(x / 45 + gt * 20))
    c.line_to(W, H); c.close_path(); c.fill()
    text_c(c, "groundwater", 170, BOTY + 90, 36, '#e3f2fd', shadow=False, a=0.8)
    if r > 0:
        for i in range(4): cloud(c, 60 + i * 260 + gt * 50, 560 + (i % 2) * 70, 1.1, a=0.9 * r)
        c.set_source_rgba(0.85, 0.9, 1, 0.7 * r); c.set_line_width(3)
        for i in range(90):
            x = (i * 97 + gt * 900) % W; y = (i * 263 + gt * 9000) % (H - 200)
            c.move_to(x, y); c.line_to(x - 8, y + 34)
        c.stroke()

def L1(c, a, t):
    f = ease(a)
    if f <= 0: return
    poly(c, pit_pts(f)); setc(c, '#5a3a22'); c.fill()
    yb = TOPY + (BOTY - TOPY) * f
    # dirt piles at the rim
    for x in (CX - TW - 20, CX + TW + 20):
        s = ease(min(1, a * 1.5)) * (1 - ease((prog - 2.0) / 0.5))
        if s > 0:
            setc(c, '#9b6b3e'); c.save(); c.translate(x, TOPY); c.scale(90 * s, 45 * s); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.fill()
    if f > 0.9:
        g = (f - 0.9) / 0.1
        setc(c, '#4fc3f7', g); c.rectangle(CX - hw(yb) + 4, yb - 18, 2 * hw(yb) - 8, 18); c.fill()

def L2(c, a, t):
    f = ease(a)
    yt = BOTY - (BOTY - TOPY) * f
    c.save(); c.rectangle(0, yt, W, H); c.clip()
    poly(c, pit_pts(1)); setc(c, '#d9a46a'); c.fill()
    poly(c, pit_pts(1)); c.clip()
    c.set_source_rgba(0.55, 0.33, 0.15, 0.5); c.set_line_width(2)
    y = TOPY
    k = 0
    while y < BOTY:
        c.move_to(0, y); c.line_to(W, y)
        for x in range(0 + (k % 2) * 30, W, 60): c.move_to(x, y); c.line_to(x, y + 21)
        y += 21; k += 1
    c.stroke(); c.restore()

def L3(c, a, t):
    n = a * NL
    for i in range(NL):
        g = ease(n - (NL - 1 - i))          # bottom first
        if g <= 0: continue
        y0 = lvl_y(i); y1 = lvl_y(i + 1)
        # ledge (lighter top face)
        setc(c, '#f0c58c', g)
        poly(c, [(CX - hw(y0), y0), (CX + hw(y0), y0), (CX + hw(y0) - 10, y0 + 12), (CX - hw(y0) + 10, y0 + 12)]); c.fill()
        setc(c, '#9c6a3c', g); c.set_line_width(3)
        c.move_to(CX - hw(y0), y0 + 12); c.line_to(CX + hw(y0), y0 + 12); c.stroke()
        # shadow under ledge
        c.set_source_rgba(0.3, 0.15, 0.05, 0.25 * g); c.rectangle(CX - hw(y0), y0 + 12, 2 * hw(y0), 10); c.fill()

def stair(c, x, y0, y1, flip, g):
    # one triangular flight: from ledge y0 down to ledge y1
    h = y1 - y0; steps = 6; sw = h * 0.9 / steps
    setc(c, '#fbe0b0', g)
    pts = [(x, y0 + 12)]
    for k in range(steps):
        pts.append((x + flip * sw * k, y0 + 12 + h * k / steps)); pts.append((x + flip * sw * (k + 1), y0 + 12 + h * k / steps))
    pts.append((x + flip * sw * steps, y1 + 12)); pts.append((x, y1 + 12))
    poly(c, pts); c.fill_preserve(); setc(c, '#7a4a22', g); c.set_line_width(3); c.stroke()

def L4(c, a, t):
    n = a * (NL - 1)
    for i in range(NL - 1):
        g = ease(n - (NL - 2 - i))
        if g <= 0: continue
        y0 = lvl_y(i); y1 = lvl_y(i + 1); w = hw(y1)
        span = 2 * w - 40; nf = max(2, int(span / 120))
        for k in range(nf):
            x = CX - w + 20 + k * span / nf
            flip = 1 if k % 2 == 0 else -1
            stair(c, x + (0 if flip == 1 else span / nf * 0.9), y0, y1, flip, g)

def L5(c, a, t):
    f = ease(a)
    if f <= 0: return
    x0, x1 = CX - 300, CX + 300; base = TOPY + 6; top = TOPY - 190
    c.save(); c.rectangle(0, base - (base - top + 60) * f, W, H); c.clip()
    setc(c, '#c98b52'); c.rectangle(x0 - 20, top - 30, x1 - x0 + 40, 34); c.fill()
    setc(c, '#e0a868'); c.rectangle(x0 - 30, top - 52, x1 - x0 + 60, 24); c.fill()
    setc(c, '#d79a5e'); c.rectangle(x0, top, x1 - x0, base - top); c.fill()
    for row in range(2):
        yb = top + 18 + row * 92
        for k in range(7):
            x = x0 + 22 + k * 82
            setc(c, '#5a3a22'); c.move_to(x, yb + 76); c.line_to(x, yb + 30); c.arc(x + 30, yb + 30, 30, math.pi, 2 * math.pi); c.line_to(x + 60, yb + 76); c.close_path(); c.fill()
            setc(c, '#b97a44'); c.rectangle(x + 60, yb, 22, 80); c.fill()
    # small domed chhatris
    for x in (x0 + 10, x1 - 10, CX):
        setc(c, '#e0a868'); c.arc(x, top - 52, 34, math.pi, 2 * math.pi); c.fill()
        setc(c, '#b97a44'); c.rectangle(x - 3, top - 100, 6, 16); c.fill()
    c.restore()

def L6(c, a, t):
    f = ease(a)
    lv = 5.5                                   # water reaches this level
    yw = BOTY - (BOTY - lvl_y(lv)) * f
    yw = min(yw, BOTY - 18)
    c.save(); poly(c, pit_pts(1)); c.clip()
    g = cairo.LinearGradient(0, yw, 0, BOTY); g.add_color_stop_rgba(0, *hexc('#2f9ad0', 0.88)); g.add_color_stop_rgba(1, *hexc('#14567d', 0.95))
    c.set_source(g); c.rectangle(0, yw, W, BOTY - yw + 4); c.fill()
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(4)
    for k in range(3):
        y = yw + 10 + k * 26; c.move_to(CX - hw(y), y)
        for x in range(int(CX - hw(y)), int(CX + hw(y)) + 10, 20): c.line_to(x, y + 4 * math.sin(x / 30 + t * 60 + k))
        c.stroke()
    c.restore()

layers = [L1, L2, L3, L4, L5, L6]
