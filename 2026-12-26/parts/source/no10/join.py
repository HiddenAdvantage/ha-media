import json,numpy as np,soundfile as sf,parselmouth
import al
o,sr=sf.read('voice_old.wav');n,_=sf.read('v4.wav');w=json.load(open('w_old.json'))
H,T=3.8667,8.7333
rms=lambda y:np.sqrt((y[abs(y)>.01]**2).mean());g=rms(o[:int(H*sr)])/rms(n);n=n*g
i=np.where(abs(n)>.004)[0];n=n[max(0,i[0]-int(.03*sr)):i[-1]+int(.05*sr)]
F=int(np.ceil(len(n)/sr*30));n=np.pad(n,(0,int(F/30*sr)-len(n)))
f=int(.004*sr);r=np.linspace(0,1,f);a=o[:int(H*sr)].copy();a[-f:]*=r[::-1];n[:f]*=r;b=o[int(T*sr):].copy();b[:f]*=r
y=np.concatenate([a,n,b]);y=np.clip(y,-.84,.84);sf.write('voice.wav',y,sr);sf.write('n.wav',n,sr)
S="Your market research should have already told you whether people will buy it. If you skipped that step, this fix will help you research it. If you did research, you're avoiding selling by making a new app, because that makes you more comfortable.".split()
q=al.align('n.wav',S);L=F/30
W=w[:16]+[{**x,'start':x['start']+H,'end':x['end']+H} for x in q]+[{**x,'start':x['start']+H+L-T,'end':x['end']+H+L-T} for x in w[35:]]
json.dump(W,open('w.json','w'));json.dump({'H':H,'L':L,'shift':H+L-T},open('j.json','w'))
P=lambda v:np.median((lambda p:p[p>0])(parselmouth.Sound(v,sr).to_pitch(pitch_floor=65,pitch_ceiling=300).selected_array['frequency']))
print('gain',round(g,2),'len',L,'total',len(y)/sr,'pitch old/new',round(P(o[:int(H*sr)])),round(P(n)),round(P(o[int(T*sr):])))
print(' '.join(f"{i}:{x['text']}@{x['start']:.2f}" for i,x in enumerate(W) if 14<i<64))
