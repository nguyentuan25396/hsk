# Tạo file âm thanh bằng Kokoro-82M v1.1-zh (Apache-2.0)
import json,os,subprocess,sys
import numpy as np, soundfile as sf
from kokoro import KModel, KPipeline
REPO='hexgrad/Kokoro-82M-v1.1-zh'
lines=json.load(open('audio/lines.json'))
os.makedirs('audio/f',exist_ok=True)
model=KModel(repo_id=REPO).eval()
en=KPipeline(lang_code='a',repo_id=REPO,model=False)
def en_callable(t): return next(en(t)).phonemes
zh=KPipeline(lang_code='z',repo_id=REPO,model=model,en_callable=en_callable)
idx={}
todo=[l for l in lines if not os.path.exists('audio/f/'+l['f'])]
print('todo',len(todo),'of',len(lines),flush=True)
for n,l in enumerate(todo):
    parts=[r.audio.numpy() for r in zh(l['t'],voice=l['v'],speed=l['sp'])]
    a=np.concatenate(parts+[np.zeros(2400,dtype=np.float32)])
    sf.write('/tmp/x.wav',a,24000)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/x.wav','-ac','1','-b:a','40k','audio/f/'+l['f']],check=True)
    if n%50==0: print(n,flush=True)
for l in lines: idx[l['k']]=l['f']
json.dump(idx,open('audio/index.json','w'),ensure_ascii=False,separators=(',',':'))
print('done')
