import numpy as np,soundfile as sf,subprocess,sys
def tight(i,keep=.08,tempo=1.1):
  y,sr=sf.read(f't{i}.wav');n=sr//100
  r=20*np.log10(np.sqrt((y[:len(y)//n*n].reshape(-1,n)**2).mean(1))+1e-9);q=r<r.max()-38
  # runs of silence
  runs=[];a=None
  for k,v in enumerate(list(q)+[False]):
    if v and a is None:a=k
    if not v and a is not None:
      if k-a>=12 or a==0 or k>=len(q):runs.append((a,k))
      a=None
  out=[];pos=0;half=int(keep/2*sr);f=int(.006*sr);w=np.linspace(0,1,f)
  segs=[]
  for a,b in runs:
    A,B=a*n,b*n
    e=0 if A==0 else A+half
    if e>pos:segs.append((pos,e))
    pos=B-half if B<len(y)-n else len(y)
  if pos<len(y):segs.append((pos,len(y)))
  for s,e in segs:
    c=y[max(s,0):e].copy()
    if len(c)>2*f:c[:f]*=w;c[-f:]*=w[::-1]
    out.append(c)
  sf.write(f'k{i}.wav',np.concatenate(out),sr)
  subprocess.run(['ffmpeg','-v','error','-y','-i',f'k{i}.wav','-af',f'atempo={tempo},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000','-ac','1',f'v{i}.wav'],check=True)
  print(i,len(np.concatenate(out))/sr,sf.info(f'v{i}.wav').duration)
import importlib
tight(int(sys.argv[1]),.08,float(sys.argv[2]))
