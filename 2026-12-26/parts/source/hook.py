import json,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
W,H,SH=1080,1920,70
w=json.load(open('w.json'))[:29]
script="If somebody else does this, what am I here for? You want the help. But you don't know what you'd do all day if somebody else did your job.".split()
assert len(script)==29
groups=[(0,5),(5,10),(10,14),(14,18),(18,23),(23,29)]
def cap(txt,hl=()):
  f=ImageFont.truetype(F,66);ws=txt.split();lines=[];cur=[]
  d=ImageDraw.Draw(Image.new('L',(9,9)))
  L=lambda q:d.textlength(' '.join(q),font=f)
  if L(ws)<=640:lines=[ws]
  else:
    k=min(range(1,len(ws)),key=lambda k:max(L(ws[:k]),L(ws[k:])));lines=[ws[:k],ws[k:]]
  im=Image.new('RGBA',(W,H),(0,0,0,0));sh=Image.new('L',(W,H),0);ds=ImageDraw.Draw(sh);di=ImageDraw.Draw(im)
  y=1040-len(lines)*41
  pts=[]
  for l in lines:
    t=' '.join(l);pts.append((540,y+41,t));y+=82
  for x,yy,t in pts:ds.text((x,yy),t,font=f,fill=255,anchor='mm',stroke_width=6)
  sh=sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(230,int(v*1.6)))
  im=Image.merge('RGBA',[Image.new('L',(W,H),v) for v in(10,14,24)]+[sh]);di=ImageDraw.Draw(im)
  for x,yy,t in pts:di.text((x,yy),t,font=f,fill='white',anchor='mm')
  return im
lab=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(lab);f=ImageFont.truetype(F,54);t="WON'T HAND IT OFF";n=d.textlength(t,font=f)
d.rounded_rectangle((540-n/2-34,296,540+n/2+34,386),18,fill=(1,28,67,255));d.text((540,342),t,font=f,fill=(246,198,76),anchor='mm')
O=[]
for a,b in groups:
  im=cap(' '.join(script[a:b]));im.alpha_composite(lab);O.append((w[a]['start'] if a else 0,np.array(im)))
c=cv2.VideoCapture('av.mp4');N=int(6.49*25)+1
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','25','-i','-','-i','av.mp4','-map','0:v','-map','1:a','-t','6.5','-vf','fps=30','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','part1.mp4'],stdin=subprocess.PIPE)
V=[]
while len(V)<N+1:
  r,g=c.read()
  if not r:break
  V.append(g)
M={0:2,1:3,2:4,3:4,4:5,5:5}
for k in range(len(V)):
  g=V[M.get(k,k)]
  g=cv2.cvtColor(g,cv2.COLOR_BGR2RGB)
  top=cv2.resize(g[:60],(W,60+SH),interpolation=cv2.INTER_LINEAR)
  g=np.vstack([top,g[60:H-SH]])
  o=[x for s,x in O if s<=k/25+.02][-1]
  al=o[:,:,3:4].astype(np.uint16);g=((g*(255-al)+o[:,:,:3]*al)//255).astype(np.uint8)
  p.stdin.write(g.tobytes())
p.stdin.close();p.wait()
