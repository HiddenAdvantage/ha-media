import json,soundfile as sf,numpy as np
y,s=sf.read('voice.wav');j=json.load(open('j.json'));D=j['shift'];f=lambda a,b:y[int(a*s):int(b*s)].copy()
a,b=f(j['H'],21.66667+D),f(33.1+D,41.6+D);n=int(.004*s);r=np.linspace(0,1,n)
for q in(a,b):q[:n]*=r;q[-n:]*=r[::-1]
sf.write('clip2.wav',np.concatenate([a,b,np.zeros(int(.4*s))]),s);print(D,(len(a)+len(b))/s)
