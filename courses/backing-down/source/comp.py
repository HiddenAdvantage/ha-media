import cv2,numpy as np,subprocess,json,sys
from pin import Pin
d=sys.argv[1];lead=0.35;au=d+'.wav'
if d=='d1a':
  T=json.load(open('T1.json'));D=json.load(open('w1b.json'))['d'];N=int(T['end']*25);lead=0;au='v1b.wav';B='/home/claude/bd/'
  SEG=[(B+'A',0,T['s2'],1470,.92,0,0,70),(B+'A',T['s2'],T['s3'],1480,1.0,0,0,40),(B+'B',T['s4'],T['s5'],430,.92,-1,24.5+D,70),(B+'C',T['s7'],999,1470,.92,1,53.45+D,70)]
else:
  pl=json.load(open('plan.json'))[d];N=int(pl['end']*25);SEG=[(*x[:6],x[6],70) for x in pl['av']]
w=np.zeros((Pin.Y1-Pin.Y0,Pin.X1-Pin.X0),np.float32);w[10:-10,10:-10]=1;w=cv2.GaussianBlur(w,(0,0),4)[...,None]
class V_:
  def __init__(z,n):z.F=cv2.VideoCapture(n+'_f.mkv');z.A=cv2.VideoCapture(n+'_a.mkv');z.R=cv2.VideoCapture(n+'.mp4');z.P=Pin();z.i=-1
  def get(z,j):
    while z.i<j:
      a,f=z.F.read();b,m=z.A.read();c,r=z.R.read()
      if not(a and b and c):break
      q=z.P.box(r);g=f[Pin.Y0:Pin.Y1,Pin.X0:Pin.X1]
      if q is None:q=r[Pin.Y0:Pin.Y1,Pin.X0:Pin.X1]
      f[Pin.Y0:Pin.Y1,Pin.X0:Pin.X1]=(q*w+g*(1-w)).astype(np.uint8)
      z.c=(f[250:1500].copy(),m[250:1500,:,0].copy());z.i+=1
    return z.c
P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -i {au} -af adelay={int(lead*1000)},apad,alimiter=limit=0.84:level=false -t {N/25} -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 1 -movflags +faststart {d}_v.mp4'.split(),stdin=subprocess.PIPE)
V={}
for i in range(N):
  t=i/25;f=cv2.imread(f'fr_{d}/{i:05d}.jpg')
  for c,a,b,cx,s,dr,a0,top in SEG:
    if a<=t<b:
      if c not in V:V.clear();V[c]=V_(c)
      j=max(int(round((t-lead-a0)*25)),0);fg,m=V[c].get(j);s2=s*(1+.03*min(1,(t-a)/6))
      fg=cv2.resize(fg,None,fx=s2,fy=s2,interpolation=cv2.INTER_CUBIC if s2>1 else cv2.INTER_AREA);m=cv2.resize(m,(fg.shape[1],fg.shape[0])).astype(np.float32)/255
      m=np.clip((m-.06)/.88,0,1);e=1-(1-min(1,(t-a)/.35))**3 if dr else 1
      x=int(cx-540*s2+dr*(1-e)*900);h,wd=fg.shape[:2];x0,x1=max(0,x),min(1920,x+wd);y1=min(1080,top+h)
      if x1>x0:
        q=m[:y1-top,x0-x:x1-x,None];f[top:y1,x0:x1]=(fg[:y1-top,x0-x:x1-x]*q+f[top:y1,x0:x1]*(1-q)).astype(np.uint8)
  P.stdin.write(f.tobytes())
P.stdin.close();P.wait();print(d,'done',N);open(d+'.done','w').write('1')
