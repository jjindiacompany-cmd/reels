import cairo, math, subprocess, os, json, sys
W, H, FPS = 1080, 1920, 30
GY = 1330  # ground line
FONT = "Poppins"

def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def easeout(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

def setc(c, col, a=None):
    r, g, b, aa = hexc(col) if isinstance(col, str) else col
    c.set_source_rgba(r, g, b, aa if a is None else a)

def mix(c1, c2, t):
    a = hexc(c1); b = hexc(c2)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))

def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def poly(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()

def fillpoly(c, pts, col, a=None, stroke=None, lw=3):
    poly(c, pts); setc(c, col, a)
    if stroke: c.fill_preserve(); setc(c, stroke); c.set_line_width(lw); c.stroke()
    else: c.fill()

def font(c, size, bold=True):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def wrap(c, text, maxw):
    out = []
    for para in text.split('\n'):
        words = para.split(); line = ''
        for w in words:
            t = (line + ' ' + w).strip()
            if c.text_extents(t).x_advance > maxw and line: out.append(line); line = w
            else: line = t
        out.append(line)
    return out

def text_c(c, s, x, y, size, col='#ffffff', bold=True, shadow=True, a=1.0):
    font(c, size, bold); e = c.text_extents(s); tx = x - e.x_advance / 2
    if shadow:
        c.move_to(tx + 4, y + 5); c.set_source_rgba(0, 0, 0, 0.45 * a); c.show_text(s)
    c.move_to(tx, y); setc(c, col, a); c.show_text(s)

def block_text(c, s, cx, top, size, maxw, col='#ffffff', a=1.0, lh=1.18):
    font(c, size); lines = wrap(c, s, maxw); y = top + size
    for ln in lines:
        text_c(c, ln, cx, y, size, col, a=a); y += size * lh
    return y

# ---------- shared scenery helpers ----------
def sky(c, top, bot, y1=GY):
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgba(0, *hexc(top)); g.add_color_stop_rgba(1, *hexc(bot))
    c.set_source(g); c.rectangle(0, 0, W, y1 + 2); c.fill()

def ground(c, top, bot, y0=GY):
    g = cairo.LinearGradient(0, y0, 0, H); g.add_color_stop_rgba(0, *hexc(top)); g.add_color_stop_rgba(1, *hexc(bot))
    c.set_source(g); c.rectangle(0, y0, W, H - y0); c.fill()

def hills(c, col, base, amp, n, phase=0, a=1.0):
    c.move_to(0, H)
    for i in range(0, W + 21, 20):
        y = base - amp * (0.5 + 0.5 * math.sin(i / W * math.pi * n + phase)) * (0.7 + 0.3 * math.sin(i / 97.0 + phase))
        c.line_to(i, y)
    c.line_to(W, H); c.close_path(); setc(c, col, a); c.fill()

def pine(c, x, y, h, col='#2f5d3a', trunk='#5b3a22'):
    setc(c, trunk); c.rectangle(x - h * 0.05, y - h * 0.15, h * 0.1, h * 0.15); c.fill()
    for i in range(3):
        w = h * (0.42 - i * 0.1); yy = y - h * 0.12 - i * h * 0.25
        fillpoly(c, [(x - w, yy), (x + w, yy), (x, yy - h * 0.42)], col)

def palm(c, x, y, h, col='#2e7d32', trunk='#8d6e48'):
    c.set_line_width(h * 0.06); setc(c, trunk); c.move_to(x, y); c.curve_to(x + h * 0.05, y - h * 0.4, x + h * 0.15, y - h * 0.7, x + h * 0.1, y - h); c.stroke()
    tx, ty = x + h * 0.1, y - h
    for ang in (-160, -125, -90, -55, -20, 200):
        a = math.radians(ang); ex, ey = tx + math.cos(a) * h * 0.42, ty + math.sin(a) * h * 0.25 + h * 0.12
        c.move_to(tx, ty); c.curve_to(tx + math.cos(a) * h * 0.2, ty - h * 0.12, ex, ey - h * 0.05, ex, ey)
        c.set_line_width(h * 0.05); setc(c, col); c.stroke()

def sun(c, t, col='#ffd54f', r=60, glow=True):
    x = 140 + 800 * t; y = 980 - 200 * math.sin(math.pi * (0.1 + 0.8 * t))
    if glow:
        g = cairo.RadialGradient(x, y, r * 0.5, x, y, r * 2.6); g.add_color_stop_rgba(0, *hexc(col, 0.45)); g.add_color_stop_rgba(1, *hexc(col, 0))
        c.set_source(g); c.arc(x, y, r * 2.6, 0, 2 * math.pi); c.fill()
    setc(c, col); c.arc(x, y, r, 0, 2 * math.pi); c.fill()

def cloud(c, x, y, s, a=0.85):
    c.set_source_rgba(1, 1, 1, a)
    for dx, dy, r in ((0, 0, 40), (45, -18, 50), (95, 0, 40), (48, 10, 42)):
        c.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); c.fill()

def shadow_ellipse(c, x, y, w, h, a=0.22):
    c.save(); c.translate(x, y); c.scale(w, h); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, a); c.fill()

def stones(c, x, y, w, h, rows, cols, base='#9e9e9e', line='#616161', jitter=0.0, offset=True):
    setc(c, base); c.rectangle(x, y, w, h); c.fill()
    setc(c, line); c.set_line_width(3)
    rh = h / rows
    for r in range(rows + 1):
        c.move_to(x, y + r * rh); c.line_to(x + w, y + r * rh)
    c.stroke()
    cw = w / cols
    for r in range(rows):
        off = (cw / 2 if (offset and r % 2) else 0)
        for k in range(cols + 1):
            xx = x + k * cw + off
            if x < xx < x + w: c.move_to(xx, y + r * rh); c.line_to(xx, y + (r + 1) * rh)
    c.stroke()

# isometric helpers
ISO = dict(cx=540, oy=860, s=56, ky=0.5, kz=1.0)
def isop(x, y, z=0):
    s = ISO['s']; cx = ISO['cx']; oy = ISO['oy']
    return (cx + (x - y) * 0.866 * s, oy + (x + y) * ISO['ky'] * s - z * s * ISO['kz'])

def isobox(c, x0, y0, x1, y1, z0, z1, top, left, right, lines=None):
    P = isop
    # visible faces: top, front-left (y=y1), front-right (x=x1)
    fillpoly(c, [P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)], left)
    fillpoly(c, [P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)], right)
    fillpoly(c, [P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)], top)
    if lines:
        setc(c, lines); c.set_line_width(2)
        for pts in ([P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)], [P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)], [P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)]):
            poly(c, pts); c.stroke()

# ---------- overlay UI ----------
def badge(c, part, accent):
    s = f"BUILT FROM SCRATCH · PART {part}"; font(c, 40); e = c.text_extents(s)
    w = e.x_advance + 70; x = (W - w) / 2; y = 86
    rrect(c, x, y, w, 76, 38); c.set_source_rgba(0.08, 0.06, 0.05, 0.78); c.fill()
    rrect(c, x, y, w, 76, 38); setc(c, accent); c.set_line_width(4); c.stroke()
    c.move_to(x + 35, y + 53); c.set_source_rgba(1, 1, 1, 1); c.show_text(s)

def progress(c, k, frac, accent):
    x0, y0, w, h = 190, 190, 700, 14
    rrect(c, x0, y0, w, h, 7); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    fw = w * min(1, (k + frac) / 6)
    if fw > 14: rrect(c, x0, y0, fw, h, 7); setc(c, accent); c.fill()
    for i in range(1, 6):
        xx = x0 + w * i / 6; c.set_source_rgba(1, 1, 1, 0.5); c.rectangle(xx - 1.5, y0, 3, h); c.fill()

def step_caption(c, k, text, accent, a):
    s = f"STEP {k}/6"; font(c, 46); e = c.text_extents(s); w = e.x_advance + 56; x = (W - w) / 2; y = 240
    rrect(c, x, y, w, 72, 36); setc(c, accent, a); c.fill()
    c.move_to(x + 28, y + 52); c.set_source_rgba(1, 1, 1, a); c.show_text(s)
    block_text(c, text, W / 2, 330, 70, 920, a=a)

class Episode:
    def __init__(self, meta, P):
        self.m = meta; self.P = P  # P: module with background(c,t), layers list, accent, name
    def structure(self, c, prog, t):
        k = int(prog); frac = prog - k
        for i, L in enumerate(self.P.layers):
            if i < k: L(c, 1.0, t)
            elif i == k and frac > 0: L(c, frac, t)

def render_episode(ep, durs, outdir):
    P = ep.P; m = ep.m; acc = P.accent
    GAP = 0.6
    scene_lens = [d + GAP for d in durs]
    scene_lens[0] += 0.4; scene_lens[-1] += 0.9
    total = sum(scene_lens)
    starts = [sum(scene_lens[:i]) for i in range(len(scene_lens))]
    bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    tmp = f"{outdir}/p{m['part']}_video.tmp.mp4"
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    nf = int(round(total * FPS))
    for f in range(nf):
        t = f / FPS; gt = t / total
        si = max(i for i in range(len(starts)) if starts[i] <= t + 1e-9); lt = t - starts[si]; L = scene_lens[si]
        if si == 0:   # hook: finished build
            prog = 6.0
        elif 1 <= si <= 6:
            k = si - 1
            prog = k + ease(min(1, (lt - 0.15) / (L * 0.7)))
            if si == 1 and lt < 0.5:
                prog = 0.0
        else:
            prog = 6.0
        P.prog = prog; P.si = si
        c.save(); P.background(c, gt); c.restore()
        c.save(); ep.structure(c, prog, gt); c.restore()
        if hasattr(P, 'after'): c.save(); P.after(c, prog, gt, si); c.restore()
        # rewind flash at start of step 1
        if si == 1 and lt < 0.5:
            c.set_source_rgba(1, 1, 1, 0.55 * (1 - lt / 0.5)); c.paint()
            text_c(c, "⟲ REWIND", W / 2, 1000, 80, a=1 - lt / 0.5)
        badge(c, m['part'], acc)
        if si == 0:
            a = 1.0   # full hook readable on the very first frame
            # dark band for legibility
            g = cairo.LinearGradient(0, 60, 0, 640); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.35, 0, 0, 0, 0.45 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
            c.set_source(g); c.rectangle(0, 60, W, 580); c.fill()
            sz = 96; font(c, sz)
            while c.text_extents(m['hook'][0]).x_advance > 960: sz -= 2; font(c, sz)
            text_c(c, m['hook'][0], W / 2, 330, sz, a=1.0)
            block_text(c, m['hook'][1], W / 2, 380, 58, 900, col='#ffe082', a=a)
        elif 1 <= si <= 6:
            k = si - 1; a = ease(lt / 0.3)
            g = cairo.LinearGradient(0, 40, 0, 720); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.4, 0, 0, 0, 0.5 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
            c.set_source(g); c.rectangle(0, 40, W, 680); c.fill()
            progress(c, k, ease(min(1, lt / (L * 0.8))), acc)
            step_caption(c, si, m['steps'][k][0], acc, a)
        elif si == 7:
            a = ease(lt / 0.4)
            progress(c, 6, 0, acc)
            rrect(c, 90, 250, 900, 560, 40); c.set_source_rgba(0.06, 0.05, 0.05, 0.88 * a); c.fill()
            rrect(c, 90, 250, 900, 560, 40); setc(c, acc, a); c.set_line_width(6); c.stroke()
            text_c(c, "DID YOU KNOW?", W / 2, 345, 56, col=mix(acc, '#ffffff', 0.45), a=a)
            lines = m['fact'][0].split('\n'); y = 450
            for i, ln in enumerate(lines):
                big = (i == 1); sz = 92 if big else 54
                font(c, sz)
                while c.text_extents(ln).x_advance > 820: sz -= 4; font(c, sz)
                text_c(c, ln, W / 2, y + sz * 0.8, sz, col=('#ffe082' if big else '#ffffff'), a=a); y += sz * 1.35 + 10
        else:
            a = ease(lt / 0.4)
            text_c(c, m['end'][0], W / 2, 330, 64, a=a) if len(m['end'][0]) < 28 else block_text(c, m['end'][0], W / 2, 270, 62, 940, a=a)
            b = ease((lt - 1.2) / 0.5)
            if b > 0:
                rrect(c, 140, 470, 800, 230, 34); setc(c, acc, 0.95 * b); c.fill()
                text_c(c, "NEXT", W / 2, 540, 46, a=b)
                s = m['end'][1]; sz = 62; font(c, sz)
                while c.text_extents(s).x_advance > 740: sz -= 3; font(c, sz)
                text_c(c, s, W / 2, 630, sz, a=b)
                rrect(c, 200, 735, 680, 80, 40); c.set_source_rgba(0.06, 0.05, 0.05, 0.8 * b); c.fill()
                text_c(c, "Follow so you don't miss it", W / 2, 790, 46, col='#ffe082', a=b)
        ff.stdin.write(surf.get_data())
    ff.stdin.close(); ff.wait()
    return tmp, starts, total
