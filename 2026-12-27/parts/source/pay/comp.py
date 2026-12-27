import cv2,numpy as np,json,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from plate import plate
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';W,H=1080,1920
PIN=[];SC,TOP,CX=.95,760,540
def white(vid):
  V,P=plate(vid);return V,262/np.maximum(P,1)
def place(f,G,sc=SC,top=TOP):
  q=np.clip(f*G,0,255).astype(np.uint8)
  q[:,:6]=255;q[:,-6:]=255;q[:6]=255
  # head top is at y=360, body centre x=537 in the source
  M=np.float32([[sc,0,CX-537*sc],[0,sc,top-360*sc]])
  o=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_CUBIC,borderValue=(255,255,255))
  # lapel pin sits beside the captions and reads as punctuation: fill it with jacket cloth
  y0,y1,x0,x1=1150,1260,612,700;r=o[y0:y1,x0:x1];v=r.min(2)
  n,lb,st,ce=cv2.connectedComponentsWithStats((v>105).astype(np.uint8),connectivity=8);m=np.zeros(v.shape,np.uint8)
  for i in range(1,n):
    if 20<st[i,4]<500 and st[i,0]>0 and st[i,0]+st[i,2]<x1-x0:m[lb==i]=255
  PIN.append(int(m.any()))
  if m.any():o[y0:y1,x0:x1]=cv2.inpaint(r,cv2.dilate(m,np.ones((13,13),np.uint8)),5,cv2.INPAINT_TELEA)
  return cv2.cvtColor(o,cv2.COLOR_BGR2RGB)
def wrap(ws,f,mx):
  d=ImageDraw.Draw(Image.new('L',(9,9)));L=lambda q:d.textlength(' '.join(q),font=f)
  if L(ws)<=(mx if mx>600 else 480) and len(ws)<4 or len(ws)<2:return [' '.join(ws)]
  if len(ws)<2:return [' '.join(ws)]
  k=min(range(1,len(ws)),key=lambda k:max(L(ws[:k]),L(ws[k:])));r=[' '.join(ws[:k]),' '.join(ws[k:])]
  assert max(d.textlength(x,font=f) for x in r)<=mx,(r,[d.textlength(x,font=f) for x in r]);return r
def cap(ws,y=1188,size=52,mx=560):
  f=ImageFont.truetype(F,size);L=wrap(ws,f,mx);lh=int(size*1.24)
  sh=Image.new('L',(W,H),0);d=ImageDraw.Draw(sh);P=[(540,y+(i-(len(L)-1)/2)*lh,t) for i,t in enumerate(L)]
  for x,yy,t in P:d.text((x,yy),t,font=f,fill=255,anchor='mm',stroke_width=3)
  sh=sh.filter(ImageFilter.GaussianBlur(6)).point(lambda v:int(v*.75))
  im=Image.merge('RGBA',[Image.new('L',(W,H),v) for v in(6,16,40)]+[sh]);d=ImageDraw.Draw(im)
  for x,yy,t in P:d.text((x,yy),t,font=f,fill='white',anchor='mm')
  return im
def label(t):
  im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,41);n=d.textlength(t,font=f);assert n+48<=696,n
  d.rounded_rectangle((540-n/2-24,296,540+n/2+24,372),16,fill=(1,28,67,255));d.text((540,335),t,font=f,fill=(246,198,76),anchor='mm');return im
def over(g,o):
  a=o[:,:,3:4].astype(np.uint16);return ((g*(255-a)+o[:,:,:3]*a)//255).astype(np.uint8)
HOOK=[4,8,11,13,16,19,22,26,30,35]
if __name__=='__main__':
  w=json.load(open('w.json'));V,G=white('av1.mp4');lab=label('BUILDING INSTEAD OF SELLING');O=[];s=0
  for e in HOOK:
    c=cap([x['text'] for x in w[s:e]]);c.alpha_composite(lab);O.append((w[s]['start']-.05 if s else 0,np.array(c)));s=e
  p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 25 -i - -i av1.mp4 -map 0:v -map 1:a -t 8.72 -vf fps=30 -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart test.mp4'.split(),stdin=subprocess.PIPE)
  for k in range(219):
    p.stdin.write(over(place(V[k],G),[o for t,o in O if t<=k/25][-1]).tobytes())
  p.stdin.close();p.wait()
