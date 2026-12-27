import soundfile as sf,numpy as np
y,s=sf.read('voice.wav');n=int(.004*s);r=np.linspace(0,1,n)
A,D0,D1=10.6667,19.0,34.9
def f(a,b,o):
  q=y[int(round(a*s)):int(round(b*s))].copy()
  if a>0:q[:n]*=r
  q[-n:]*=r[::-1];sf.write(o,np.concatenate([q,np.zeros(int(.4*s))]),s);print(o,len(q)/s)
f(0,A,'a1.wav');f(D0,D1,'a2.wav')
