import cv2,numpy as np,subprocess,json,sys
d=sys.argv[1];pl=json.load(open('plan.json'))[d];N=int(pl['end']*25);PAD=.35
class V_:
  def __init__(z,n):z.F=cv2.VideoCapture(n+'_f.mkv');z.A=cv2.VideoCapture(n+'_a.mkv');z.i=-1
  def get(z,j):
    while z.i<j:
      a,f=z.F.read();b,m=z.A.read()
      if not a or not b:break
      z.c=(f[250:1500].copy(),m[250:1500,:,0].copy());z.i+=1
    return z.c
P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -i {d}.wav -af adelay=350,apad,alimiter=limit=0.84:level=false -t {N/25} -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 1 -movflags +faststart {d}_v.mp4'.split(),stdin=subprocess.PIPE)
V={}
for i in range(N):
  t=i/25;f=cv2.imread(f'fr_{d}/{i:05d}.jpg')
  for c,a,b,cx,s,dr,a0 in pl['av']:
    if a<=t<b:
      if c not in V:V.clear();V[c]=V_(c)
      j=max(int(round((t-PAD-a0)*25)),0);fg,m=V[c].get(j);s2=s*(1+.03*min(1,(t-a)/6))
      fg=cv2.resize(fg,None,fx=s2,fy=s2,interpolation=cv2.INTER_AREA);m=cv2.resize(m,(fg.shape[1],fg.shape[0])).astype(np.float32)/255
      m=np.clip((m-.06)/.88,0,1);e=1-(1-min(1,(t-a)/.35))**3 if dr else 1
      x=int(cx-540*s2+dr*(1-e)*900);top=70;h,w=fg.shape[:2];x0,x1=max(0,x),min(1920,x+w);y1=min(1080,top+h)
      if x1>x0:
        q=m[:y1-top,x0-x:x1-x,None];f[top:y1,x0:x1]=(fg[:y1-top,x0-x:x1-x]*q+f[top:y1,x0:x1]*(1-q)).astype(np.uint8)
  P.stdin.write(f.tobytes())
P.stdin.close();P.wait();print(d,'done',N)

open(d+'.done','w').write('1')
