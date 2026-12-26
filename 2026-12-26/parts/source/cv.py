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
c=cv2.VideoCapture('av.mp4');c.set(1,55);r,g=c.read();g=cv2.cvtColor(g,cv2.COLOR_BGR2RGB)
g=np.vstack([cv2.resize(g[:60],(W,60+SH)),g[60:H-SH]]);im=Image.fromarray(g).convert('RGBA');im.alpha_composite(lab)
f=ImageFont.truetype(F,62);d=ImageDraw.Draw(im);L=["If somebody else does","this, what am I","here for?"]
n=max(d.textlength(t,font=f) for t in L);print(n)
d.rounded_rectangle((540-n/2-0-24,990,540+n/2+24,1250),22,fill=(1,28,67,255))
for i,t in enumerate(L):d.text((540,1042+i*78),t,font=f,fill='white',anchor='mm')
im.convert('RGB').save('/mnt/user-data/outputs/Wont-Hand-It-Off-Cover.jpg',quality=93)
im.convert('RGB').resize((432,768)).save('cov.jpg')
