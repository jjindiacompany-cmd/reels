from engine import *
import random
accent = '#5d7a1f'
prog = 0
si = 0
CX = 520; WX0, WX1 = 240, 800; WT = 1110; TOP = 745; GB = 1400
ST = ['#cfc6b2', '#bdb39d', '#ded6c4', '#aca28c']

def olive(c, x, y, h):
    setc(c, '#6d5a44'); c.set_line_width(h * .1); c.move_to(x, y); c.curve_to(x - h * .1, y - h * .3, x + h * .1, y - h * .4, x, y - h * .6); c.stroke()
    for dx, dy, r, col in ((-.22, -.65, .24, '#7c9160'), (.2, -.68, .25, '#7c9160'), (0, -.85, .27, '#93a876')): setc(c, col); c.arc(x + dx * h, y + dy * h, r * h, 0, 7); c.fill()

def background(c, gt):
    sky(c, '#3e9fe0', '#d9f0fb')
    sun(c, 0.1 + gt * 0.8, '#fff59d', 54)
    cloud(c, 70 + gt * 70, 650, .7); cloud(c, 830 - gt * 40, 700, .5)
    hills(c, '#a9bd74', 1330, 130, 2.2, 1.2)
    # distant little trulli
    for x, s in ((930, 1.0), (1030, .8), (60, .7)):
        setc(c, '#f7f4ec'); c.rectangle(x - 45 * s, 1290 - 50 * s, 90 * s, 60 * s); c.fill(); fillpoly(c, [(x - 52 * s, 1290 - 48 * s), (x, 1290 - 150 * s), (x + 52 * s, 1290 - 48 * s)], '#8e8a80')
    ground(c, '#a3b866', '#7a8f45', 1300)
    olive(c, 960, 1470, 260); olive(c, 70, 1450, 210)
    # red soil foreground + dry wall
    setc(c, '#b5623c'); c.move_to(0, 1600); c.curve_to(300, 1570, 800, 1580, W, 1610); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    r = random.Random(5)
    for row in range(3):
        x = -20
        while x < W: w = 50 + r.random() * 40; setc(c, r.choice(ST)); rrect(c, x, 1570 - row * 26, w - 4, 24, 7); c.fill(); x += w

def L1(c, a, t):
    f = ease(a); w = 380 * f
    c.save(); c.translate(CX, GB); c.scale(max(1, w), max(1, 78 * f)); c.arc(0, 0, 1, 0, 7); c.restore(); setc(c, '#b5623c'); c.fill()
    g = ease((a - .4) / .6)
    if g > 0:
        c.save(); c.translate(CX, GB + 4); c.scale(345 * g, 60 * g); c.arc(0, 0, 1, 0, 7); c.restore(); setc(c, '#d9d2c0'); c.fill()
        setc(c, '#a79e89', g); c.set_line_width(4)
        for x0, y0, x1, y1 in ((-200, -10, -90, 20), (-90, 20, -40, -24), (60, 30, 160, -8), (160, -8, 240, 14)): c.move_to(CX + x0 * g, GB + y0 * g); c.line_to(CX + x1 * g, GB + y1 * g)
        c.stroke()
    if 0 < a < 1:
        c.save(); c.translate(CX + w * .7, GB); c.rotate(.5 * math.sin(a * 45)); setc(c, '#c58b4f'); c.rectangle(-7, -210, 14, 190); c.fill(); fillpoly(c, [(-32, -40), (32, -40), (20, 28), (-20, 28)], '#cfd8dc'); c.restore()

def rough(c, x0, x1, yb, yt, rows, seed, f=1.0):
    r = random.Random(seed); rh = (yb - yt) / rows
    for k in range(rows):
        if k / rows > f: break
        x = x0
        while x < x1 - 4:
            w = min(x1 - x, 44 + r.random() * 46)
            if x1 - x - w < 24: w = x1 - x
            col = r.choice(ST); rrect(c, x + 1.5, yb - (k + 1) * rh + 1.5, w - 3, rh - 3, 7); setc(c, col); c.fill_preserve(); setc(c, '#80765f'); c.set_line_width(2.5); c.stroke(); x += w

# cutaway: left wall thickness is shown as two skins with a gap
T = 110; SK = 34
def door(c, al=1, frame='#80765f'):
    c.move_to(CX - 62, GB); c.line_to(CX - 62, GB - 150); c.arc(CX, GB - 150, 62, math.pi, 2 * math.pi); c.line_to(CX + 62, GB); c.close_path()

def interior(c):
    setc(c, '#8c8069'); c.rectangle(WX0 + T, WT, WX1 - WX0 - 2 * T, GB - WT); c.fill()

def cutwall(c, f, fill):
    for s in (0, 1):
        xa = WX0 if s == 0 else WX1 - T
        setc(c, '#6b5f49'); c.rectangle(xa, GB - (GB - WT) * min(1, f), T, (GB - WT) * min(1, f)); c.fill()
        rough(c, xa, xa + SK, GB, WT, 8, 11 + s, f); rough(c, xa + T - SK, xa + T, GB, WT, 8, 21 + s, f)
        if fill > 0:
            r = random.Random(31 + s); n = int(95 * fill)
            for i in range(n):
                y = GB - 8 - (GB - WT - 12) * i / 95; x = xa + SK + 4 + r.random() * (T - 2 * SK - 8); setc(c, r.choice(['#a89c83', '#92856c', '#c0b59d', '#b5623c'])); c.arc(x, y, 6 + r.random() * 5, 0, 7); c.fill()

def closed(): return ease((prog - 4.0) / .5)
def L2(c, a, t):
    cl = closed()
    if cl >= 1: return
    f = ease(a); c.save(); c.rectangle(WX0, GB - (GB - WT) * f, WX1 - WX0, (GB - WT) * f); c.clip(); interior(c); c.restore(); cutwall(c, f, 0)

def L3(c, a, t):
    if closed() >= 1: return
    cutwall(c, 1, ease(a))
    if 0 < a < 1:
        setc(c, '#a89c83')
        for k in range(10):
            u = (k / 10 + a * 5) % 1
            for xa in (WX0, WX1 - T): c.arc(xa + T / 2 + (k % 3 - 1) * 9, WT - 190 + 180 * u, 8, 0, 7); c.fill()

ND = 13
def dome_x(u): return (WX1 - WX0 - T) / 2 * math.sqrt(max(0, 1 - u ** 1.7))
def L4(c, a, t):
    f = ease(a)
    if prog >= 4.98 and prog > 5 and closed() >= 1 and prog >= 6: return
    hD = 290
    for k in range(ND):
        g = ease(f * (ND + 2) - k) if a < 1 else 1
        if g <= 0: continue
        u = k / ND; w = dome_x(u); y = WT - hD * u; h = hD / ND
        c.save(); c.translate(0, -90 * (1 - g)); rough(c, CX - w, CX + w, y, y - h, 1, 50 + k); c.restore()

NS = 17
def cone(c, f):
    for k in range(NS):
        g = ease(f * (NS + 2) - k) if f < 1 else 1
        if g <= 0: continue
        u = k / NS; y = WT + 14 - (WT + 14 - TOP) * u; h = (WT + 14 - TOP) / NS
        if g >= 1: wb = (WX1 - WX0 + 70) / 2 * (1 - u) ** .93 + 4; fillpoly(c, [(CX - wb, y), (CX + wb, y), (CX + wb - 8, y - h), (CX - wb + 8, y - h)], '#6b675c')
        w = (WX1 - WX0 + 70) / 2 * (1 - u) ** .93 + 10; r = random.Random(70 + k); x = CX - w
        while x < CX + w - 2:
            ww = min(CX + w - x, 34 + r.random() * 36); yy = y - 70 * (1 - g)
            fillpoly(c, [(x, yy), (x + ww - 2, yy), (x + ww - 5, yy - h - 2), (x + 3, yy - h - 2)], r.choice(['#8f8b80', '#7f7b70', '#9d998d', '#88846f']), a=g, stroke=None); x += ww
        setc(c, '#5f5b50', g); c.set_line_width(3); c.move_to(CX - w, y - 70 * (1 - g)); c.line_to(CX + w, y - 70 * (1 - g)); c.stroke()

def L5(c, a, t):
    # outer wall closes up, then slabs climb the cone
    g = ease(min(1, a * 3))
    c.save(); c.rectangle(WX0, WT, WX1 - WX0, (GB - WT)); c.clip(); c.push_group(); rough(c, WX0, WX1, GB, WT, 8, 90); door(c); setc(c, '#3e2f20'); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(g); c.restore()
    cone(c, ease(max(0, (a - .15) / .85)))

def L6(c, a, t):
    f = ease(min(1, a * 1.5))
    c.save(); c.rectangle(WX0 - 4, 0, (WX1 - WX0 + 8) * f, H); c.clip()
    setc(c, '#fbfaf5'); rrect(c, WX0 - 4, WT + 4, WX1 - WX0 + 8, GB - WT - 4, 10); c.fill(); setc(c, '#e4e0d2'); c.rectangle(WX0 - 4, GB - 20, WX1 - WX0 + 8, 20); c.fill()
    door(c); setc(c, '#2e6b5a'); c.fill_preserve(); setc(c, '#cfc6b2'); c.set_line_width(14); c.stroke()
    setc(c, '#8ecae6'); c.rectangle(CX - 205, 1210, 66, 72); c.rectangle(CX + 139, 1210, 66, 72); c.fill_preserve(); setc(c, '#2e6b5a'); c.set_line_width(9); c.stroke()
    c.restore()
    cone(c, 1)
    g = ease((a - .55) / .4)
    if g > 0:
        dy = -120 * (1 - g); setc(c, '#fbfaf5', g); fillpoly(c, [(CX - 30, TOP + 22 + dy), (CX + 30, TOP + 22 + dy), (CX + 14, TOP - 34 + dy), (CX - 14, TOP - 34 + dy)], '#fbfaf5', a=g); c.arc(CX, TOP - 54 + dy, 25, 0, 7); setc(c, '#fbfaf5', g); c.fill()
        c.set_line_width(5); setc(c, '#d1c9b5', g); c.arc(CX, TOP - 54 + dy, 25, 0, 7); c.stroke()
        for x in (WX0 + 40, WX1 - 40):
            setc(c, '#b5623c', g); fillpoly(c, [(x - 30, GB - 44), (x + 30, GB - 44), (x + 20, GB + 8), (x - 20, GB + 8)], '#b5623c', a=g)
            for i in range(7): setc(c, '#e53972' if i % 2 else '#4c8a3c', g); c.arc(x - 28 + i * 9, GB - 56 - (i * 13) % 26, 12, 0, 7); c.fill()

layers = [L1, L2, L3, L4, L5, L6]
