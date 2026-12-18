from engine import *
import random
accent = '#b7791f'
prog = 0
si = 0
AX, AY = 560, 800                          # apex
BL, BC, BR = (110, 1330), (640, 1400), (1000, 1320)   # base: left, front corner, right
NC = 14

def background(c, gt):
    sky(c, '#4aa5df', '#fbe3b4')
    sun(c, 0.08 + gt * 0.84, '#fff3b0', 58)
    cloud(c, 80 + gt * 50, 690, .55)
    hills(c, '#ecc98a', 1310, 70, 2.3, .5)
    ground(c, '#e8c07c', '#cf9f58', 1285)
    # Nile in the foreground
    g = cairo.LinearGradient(0, 1560, 0, 1920); g.add_color_stop_rgba(0, *hexc('#3fa4c0')); g.add_color_stop_rgba(1, *hexc('#1f7391'))
    c.move_to(0, 1590); c.curve_to(300, 1560, 700, 1620, W, 1575); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source(g); c.fill()
    c.move_to(0, 1590); c.curve_to(300, 1560, 700, 1620, W, 1575); c.set_line_width(16); setc(c, '#6ea24b'); c.stroke()
    c.set_source_rgba(1, 1, 1, .45); c.set_line_width(5)
    for i in range(12): x = (i * 173 + gt * 900) % 1200 - 60; y = 1650 + (i * 47) % 230; c.move_to(x, y); c.line_to(x + 60, y)
    c.stroke()
    palm(c, 40, 1560, 210); palm(c, 985, 1555, 240); palm(c, 110, 1575, 150)

def lerp(p, q, u): return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
A = (AX, AY)
def course(c, k, f=1.0, smooth=False):
    u0, u1 = k / NC, (k + 1) / NC
    l0, m0, r0 = (lerp(p, A, u0) for p in (BL, BC, BR))
    hgt = (lerp(BC, A, u0)[1] - lerp(BC, A, u1)[1]) * f
    l1, m1, r1 = (l0[0], l0[1] - hgt), (m0[0], m0[1] - hgt), (r0[0], r0[1] - hgt)
    # top ledge
    back = lerp((BL[0] + BR[0] - BC[0], BL[1] + BR[1] - BC[1]), A, u0)
    fillpoly(c, [l1, m1, r1, (back[0], back[1] - hgt)], '#f0d49c')
    fillpoly(c, [l0, m0, m1, l1], '#dcb473'); fillpoly(c, [m0, r0, r1, m1], '#b98a4b')
    setc(c, '#8f6733'); c.set_line_width(2.5); n = max(2, 16 - k)
    for a, b, a1, b1, nn in ((l0, m0, l1, m1, n), (m0, r0, m1, r1, max(2, int(n * .7)))):
        for j in range(nn + 1):
            u = min(1, max(0, (j + (.5 if k % 2 else 0)) / nn)); p = lerp(a, b, u); q = lerp(a1, b1, u); c.move_to(*p); c.line_to(*q)
        c.move_to(*a); c.line_to(*b); c.move_to(*a1); c.line_to(*b1)
    c.stroke()

def used(p): return 1 - ease((prog - p) / .6)
def person(c, x, y, s, ph, al=1):
    setc(c, '#7a4a2a', al); c.set_line_width(7 * s); st = math.sin(ph) * 13 * s
    c.move_to(x, y - 34 * s); c.line_to(x - st, y); c.move_to(x, y - 34 * s); c.line_to(x + st, y); c.move_to(x, y - 62 * s); c.line_to(x - 26 * s, y - 50 * s); c.stroke()
    setc(c, '#ffffff', al); c.rectangle(x - 10 * s, y - 46 * s, 20 * s, 20 * s); c.fill(); setc(c, '#7a4a2a', al); c.rectangle(x - 9 * s, y - 70 * s, 18 * s, 26 * s); c.fill(); c.arc(x, y - 80 * s, 11 * s, 0, 7); c.fill()

def L1(c, a, t):
    f = ease(a); back = (BL[0] + BR[0] - BC[0], BL[1] + BR[1] - BC[1]); m = ((BL[0] + BR[0]) / 2, (BL[1] + BR[1]) / 2)
    q = [lerp(m, p, f * 1.03) for p in (BL, BC, BR, back)]
    fillpoly(c, q, '#f3d9a2', stroke='#b07d3c', lw=5)
    if prog < 1:
        setc(c, '#c0392b'); c.set_line_width(4)
        for p in q: c.move_to(p[0], p[1]); c.line_to(p[0], p[1] - 60)
        for i in range(4): c.move_to(q[i][0], q[i][1] - 50); c.line_to(q[(i + 1) % 4][0], q[(i + 1) % 4][1] - 50)
        c.stroke(); person(c, 350 + 200 * a, 1480, 1.3, a * 30); person(c, 700 - 120 * a, 1500, 1.3, a * 30 + 1)

def block(c, x, y, s, al=1, col=('#dcb473', '#b98a4b', '#f0d49c')):
    setc(c, col[0], al); c.rectangle(x, y - 60 * s, 90 * s, 60 * s); c.fill()
    fillpoly(c, [(x + 90 * s, y), (x + 116 * s, y - 16 * s), (x + 116 * s, y - 76 * s), (x + 90 * s, y - 60 * s)], col[1], a=al)
    fillpoly(c, [(x, y - 60 * s), (x + 26 * s, y - 76 * s), (x + 116 * s, y - 76 * s), (x + 90 * s, y - 60 * s)], col[2], a=al)

def L2(c, a, t):
    al = used(4.0)
    if al <= 0: return
    f = ease(a); n = int(8 * f + .99)
    for k in range(n):
        r, i = divmod(k, 4); g = 1 if k < n - 1 or a >= 1 else ease((8 * f) % 1 + .01)
        block(c, 130 + i * 128 + r * 30, 1545 - r * 64 - 80 * (1 - g), 1, al * g)

WHITE = ('#fbf7ea', '#ddd3bb', '#ffffff')
def L3(c, a, t):
    al = used(5.4)
    if al <= 0: return
    f = easeout(a); x = -330 + 760 * f; y = 1715 + 6 * math.sin(t * 60)
    block(c, x + 70, y - 22, 1, al, WHITE); block(c, x + 190, y - 22, 1, al, WHITE)
    c.move_to(x - 20, y - 50); c.curve_to(x + 60, y + 50, x + 330, y + 50, x + 420, y - 60); c.line_to(x + 385, y - 22); c.line_to(x + 30, y - 22); c.close_path(); setc(c, '#8a5a2e', al); c.fill()
    setc(c, '#6b4423', al); c.rectangle(x + 338, y - 250, 10, 235); c.fill()
    fillpoly(c, [(x + 350, y - 245), (x + 480, y - 225), (x + 470, y - 70), (x + 350, y - 60)], '#fff6df', a=al)

def L4(c, a, t):
    al = used(5.2)
    if al <= 0: return
    u = a if a < 1 else .5 + .5 * math.sin(t * 8) * 0 + .5
    x = 760 - 260 * ease(u); y = 1500
    # wet sand track
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(44); setc(c, '#a97a3d', .75 * al); c.move_to(x - 60, y + 6); c.line_to(1010, y + 6); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    setc(c, '#6b4423', al); rrect(c, x + 20, y - 14, 190, 18, 9); c.fill(); block(c, x + 45, y - 14, 1.15, al)
    c.set_line_width(4); setc(c, '#efe0b9', al); c.move_to(x + 20, y - 8); c.line_to(x - 200, y - 46); c.stroke()
    for k in range(4): person(c, x - 60 - k * 46, y + 10, 1.15, t * 200 + k if a < 1 else k, al)
    if 0 < a < 1:
        setc(c, '#4fc3f7')
        for k in range(8): c.arc(x - 16 - (k * 7) % 30, y - 60 + (a * 900 + k * 17) % 66, 5, 0, 7); c.fill()

def L5(c, a, t):
    f = ease(a) * NC
    for k in range(NC):
        g = min(1, max(0, f - k)) if a < 1 else 1
        if g > 0: course(c, k, g)
    if prog < 5.35:    # ramp
        al = min(1, a * 5) * (1 - ease((prog - 5.0) / .35)); hh = min(1, f / NC) * .62
        p = lerp(BC, A, hh); q = lerp(BR, A, hh)
        fillpoly(c, [(1075, 1440), (960, 1470), p, lerp(p, q, .35)], '#c99a58', a=al, stroke=None)
        fillpoly(c, [(960, 1470), p, (p[0], p[1] + 20 + 260 * hh), (900, 1478)], '#a87b40', a=al)

CA, CL, CC, CR = (AX, AY - 50), (64, 1334), (640, 1408), (1042, 1323)     # smooth casing encloses the steps
def L6(c, a, t):
    f = ease(a); yb = 1420; yt = CA[1]; y = yt + (yb - yt) * f       # casing goes on from the top down
    c.save(); c.rectangle(0, 0, W, y); c.clip()
    gl = cairo.LinearGradient(BL[0], 0, BC[0], 0); gl.add_color_stop_rgba(0, *hexc('#f3ecd9')); gl.add_color_stop_rgba(1, *hexc('#ffffff'))
    poly(c, [CA, CL, CC]); c.set_source(gl); c.fill(); fillpoly(c, [CA, CC, CR], '#d6cbb0')
    setc(c, '#cfc3a6', .6); c.set_line_width(2)
    for k in range(1, NC):
        l, m, r = (lerp(p, CA, k / NC) for p in (CL, CC, CR)); c.move_to(*l); c.line_to(*m); c.line_to(*r)
    c.stroke(); c.restore()
    if f > .95:
        s = .6 + .4 * math.sin(t * 60); c.set_source_rgba(1, 1, .85, .9 * s); c.set_line_width(5)
        for k in range(8):
            an = k * math.pi / 4; c.move_to(CA[0] + math.cos(an) * 22, CA[1] + math.sin(an) * 22); c.line_to(CA[0] + math.cos(an) * (46 + 10 * s), CA[1] + math.sin(an) * (46 + 10 * s))
        c.stroke()

layers = [L1, L2, L3, L4, L5, L6]
