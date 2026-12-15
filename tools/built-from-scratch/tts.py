import sys, soundfile as sf, json
sys.path.insert(0,'/home/claude/bfs')
from episodes import EPISODES
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kk/kokoro-v1.0.onnx','/home/claude/kk/voices-v1.0.bin')
voice='am_michael' if 'am_michael' in k.get_voices() else 'af_heart'
out={}
for e in EPISODES:
    lines=[e['hook'][2]]+[s[1] for s in e['steps']]+[e['fact'][1],e['end'][2]]
    durs=[]
    for i,t in enumerate(lines):
        a,sr=k.create(t,voice=voice,speed=1.05,lang='en-us')
        p=f"/home/claude/bfs/audio/p{e['part']}_{i}.wav"; sf.write(p,a,sr); durs.append(len(a)/sr)
    out[e['part']]=durs; print(e['part'],round(sum(durs),1),flush=True)
json.dump(out,open('/home/claude/bfs/audio/durs.json','w'))
print(voice)
