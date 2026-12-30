import cv2,numpy as np,subprocess,json
T=json.load(open('T.json'));N=1599
class V_:
  def __init__(z,n):z.F=cv2.VideoCapture(n+'_f.mkv');z.A=cv2.VideoCapture(n+'_a.mkv');z.i=-1
  def get(z,j):
    while z.i<j:
      a,f=z.F.read();b,m=z.A.read()
      if not a or not b:break
      z.c=(f[250:1500].copy(),m[250:1500,:,0].copy());z.i+=1
    return z.c
V={k:V_(k) for k in 'ABC'}
ST=dict(A=0,B=24.5,C=53.45)
# clip, start, end, center x, scale, slide dir
SEG=[('A',0,T['s2'],1470,.92,0),('A',T['s2'],T['s3'],1480,1.0,0),('B',T['s4'],T['s5'],430,.92,-1),('C',T['s7'],99,1470,.92,1)]
P=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -i v1.wav -af apad,alimiter=limit=0.84:level=false -t 63.96 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart /mnt/user-data/outputs/Backing-Down-Sample.mp4'.split(),stdin=subprocess.PIPE)
for i in range(N):
  t=i/25;f=cv2.imread(f'fr/{i:05d}.jpg')
  for c,a,b,cx,s,d in SEG:
    if a<=t<b:
      j=max(int(round((t-ST[c])*25)),0);fg,m=V[c].get(j);s2=s*(1+.03*min(1,(t-a)/6))
      fg=cv2.resize(fg,None,fx=s2,fy=s2,interpolation=cv2.INTER_CUBIC if s2>1 else cv2.INTER_AREA);m=cv2.resize(m,(fg.shape[1],fg.shape[0])).astype(np.float32)/255
      m=np.clip((m-.06)/.88,0,1);e=1-(1-min(1,(t-a)/.35))**3 if d else 1
      x=int(cx-540*s2+d*(1-e)*900);top=70 if s<.95 else 40;h,w=fg.shape[:2]
      x0,x1=max(0,x),min(1920,x+w);y1=min(1080,top+h)
      if x1>x0:
        q=m[:y1-top,x0-x:x1-x,None];f[top:y1,x0:x1]=(fg[:y1-top,x0-x:x1-x]*q+f[top:y1,x0:x1]*(1-q)).astype(np.uint8)
  P.stdin.write(f.tobytes())
P.stdin.close();P.wait()
