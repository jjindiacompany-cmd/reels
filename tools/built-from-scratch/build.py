import sys, os, json, importlib, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/bfs')
from engine import *
from episodes import EPISODES

SR = 24000
OUT = '/home/claude/bfs/out'; os.makedirs(OUT, exist_ok=True)
durs_all = json.load(open('/home/claude/bfs/audio/durs.json'))

def music(total, part):
    sr = 44100; n = int(total * sr); t = np.arange(n) / sr
    rng = np.random.default_rng(part)
    root = 196.0 * 2 ** (((part * 5) % 12) / 12)   # vary key
    bpm = 96 + (part % 4) * 4; beat = 60 / bpm
    prog_ = [0, 5, 3, 4] if part % 2 else [0, 3, 5, 4]
    scale = [0, 2, 4, 7, 9, 12, 14]
    out = np.zeros(n)
    # pad
    for b in range(int(total / (beat * 8)) + 1):
        deg = prog_[b % 4]; f0 = root * 2 ** ([0, 2, 4, 5, 7, 9][deg % 6] / 12) / 2
        s0 = int(b * beat * 8 * sr); s1 = min(n, int((b + 1) * beat * 8 * sr))
        if s0 >= n: break
        tt = t[s0:s1] - t[s0]; env = np.minimum(1, tt / 0.8) * np.minimum(1, (tt[-1] - tt + 1e-3) / 0.8)
        for m, amp in ((1, 0.5), (1.5, 0.25), (2, 0.2)):
            out[s0:s1] += amp * 0.08 * env * np.sin(2 * np.pi * f0 * m * tt + rng.random())
    # plucks + ticks
    nb = int(total / (beat / 2))
    for i in range(nb):
        s0 = int(i * beat / 2 * sr)
        if s0 >= n: break
        L = min(n - s0, int(0.6 * sr)); tt = np.arange(L) / sr
        if i % 2 == 0 or rng.random() < 0.3:
            deg = prog_[(i // 16) % 4]
            f = root * 2 ** ((scale[(deg + rng.integers(0, 5)) % 7]) / 12)
            env = np.exp(-tt * 7)
            out[s0:s0 + L] += 0.12 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
        Lt = min(n - s0, int(0.05 * sr)); nz = rng.standard_normal(Lt) * np.exp(-np.arange(Lt) / sr * 90)
        nz = np.diff(np.concatenate([[0], nz]))  # brighten
        out[s0:s0 + Lt] += (0.05 if i % 2 else 0.08) * nz
        if i % 4 == 0:  # soft knock
            Lk = min(n - s0, int(0.15 * sr)); tk = np.arange(Lk) / sr
            out[s0:s0 + Lk] += 0.18 * np.sin(2 * np.pi * 80 * tk * np.exp(-tk * 12)) * np.exp(-tk * 25)
    fade = np.minimum(1, np.minimum(t / 1.0, (total - t) / 1.5)); out *= fade
    out /= (np.abs(out).max() + 1e-9)
    return out, sr

def build(e):
    part = e['part']; key = e['key']
    mod = importlib.import_module('s_' + key.replace('-', '_'))
    durs = durs_all[str(part)]
    ep = Episode(e, mod)
    vid, starts, total = render_episode(ep, durs, OUT)
    # voice track
    v = np.zeros(int((total + 0.5) * SR))
    for i, d in enumerate(durs):
        a, sr = sf.read(f'/home/claude/bfs/audio/p{part}_{i}.wav'); s0 = int((starts[i] + 0.25) * SR)
        v[s0:s0 + len(a)] += a[:len(v) - s0]
    sf.write(f'{OUT}/p{part}_voice.wav', v, SR)
    m, msr = music(total + 0.5, part); sf.write(f'{OUT}/p{part}_music.wav', m, msr)
    final = f"{OUT}/{e['date']}_night_built-from-scratch-{part:02d}-{key}.mp4"
    tmp = final.replace('.mp4', '.tmp.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', f'{OUT}/p{part}_voice.wav', '-i', f'{OUT}/p{part}_music.wav',
                    '-filter_complex', '[1:a]aresample=44100,volume=1.4[v];[2:a]volume=0.13[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]',
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, final); os.remove(vid)
    json.dump({'starts': starts, 'total': total}, open(f'{OUT}/p{part}_timing.json', 'w'))
    print('done', part, round(total, 1), final, flush=True)

if __name__ == '__main__':
    for p in sys.argv[1:]:
        build([e for e in EPISODES if e['part'] == int(p)][0])
