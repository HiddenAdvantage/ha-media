import json,subprocess,numpy as np,soundfile as sf
import al
T=1.08
subprocess.run(['ffmpeg','-v','error','-y','-i','k0.wav','-af',f'atempo={T},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000','-ac','1','voice.wav'],check=True)
r=al.align('voice.wav',al.S);json.dump(r,open('w.json','w'));o=json.load(open('w.json'))
y,sr=sf.read('voice.wav');n=sr//200
def quiet(t,a=.15,b=.1):
  k=range(int((t-a)*200),int((t+b)*200));e=[(np.sqrt((y[i*n:(i+1)*n]**2).mean()),i) for i in k];m=min(e);return round(m[1]/200,3),round(20*np.log10(m[0]+1e-9))
for i in(35,58,88,133,169):print(i,r[i]['text'],round(r[i]['start'],2),'cut',quiet(r[i]['start']))
print('len',len(y)/sr)
# method check on the noon voice, whose times are known
w=json.load(open('../demo21/w.json'));tx=[];ix=[]
for i,x in enumerate(w):
  p=x['text'].split('-') if x['text']=='tug-of-war' else [x['text'].strip('"')]
  tx+=p;ix+=[i]*len(p)
q=al.align('../demo21/voice.wav',tx);e=[abs(a['start']-w[i]['start']) for a,i in zip(q,ix)];print('noon check: median err',round(float(np.median(e)),3),'95%',round(float(np.percentile(e,95)),3))
