import sys
from comp import *;from ink import *
w=json.load(open('w_old.json'));nw=json.load(open('w.json'));J=json.load(open('j.json'));D=J['shift'];H0=J['H'];S=lambda i:w[i]['start']-.04
A,BF,DU,AF,CT=8.7333,S(58),21.6667,33.1,41.6
def B(t,x,y,z,s,u=.3,c=INK,an='middle',e=None,f='H',sw=2.4):
  q=T(t,x,y,z,s,u,c,f,an,e);q['a'].update({'stroke':c,'stroke-width':sw,'stroke-linejoin':'round'});return q
RED='#E3231B';GRN='#0A7A43';NAVY='#011C43'
e=[]
# the step
z=BF
e+=[B('Message 100 people',540,392,84,S(41),.5,e=z),B('you already know',540,486,84,S(44),.4,e=z)]
n=S(53)
for i in range(8):
  x=240+i*86;t=S(47)+i*.07;e+=[P(f"M{x},{560} a24,24 0 1 1 -1,0",t,.12,w=7,e=n+.45),P(f"M{x-34},{684} C{x-32},{620} {x+32},{620} {x+34},{684}",t+.06,.12,w=7,e=n+.45)]
e+=[P("M410,540 L670,540 Q704,540 704,574 L704,668 Q704,702 670,702 L520,702 L470,742 L476,702 L410,702 Q376,702 376,668 L376,574 Q376,540 410,540",n+.5,.3,c=RED,w=9,e=z),B('No.',540,656,118,S(57)-.1,.2,c=RED,e=z)]
# BEFORE
z=DU
e+=[T('BEFORE',540,372,88,BF,.3,c=NAVY,f='M',e=z),B("Today's goal: 10 no's",540,456,66,S(60),.6,e=z)]
t0,t1=S(67),S(77)+.2
for i in range(10):
  x=254+(i%5)*122;y=488+(i//5)*94
  e+=[rect(x,y,78,78,S(65)+i*.05,.12,r=9,e=z),check(x+13,y+8,58,t0+(t1-t0)*i/9,w=12,e=z)]
e+=[B('Done for today!',540,736,64,S(78),.4,c=GRN,e=S(83)),B('Tomorrow: 10 more',540,738,64,S(83)+.02,.45,e=z)]
# DURING, full screen
z=S(98)
e+=[T('DURING',540,392,100,DU,.3,c=NAVY,f='M',e=AF)]
def bubble(x,y,ww,h,s,c,right,e_):
  tail=f"L{x+ww-60},{y+h} L{x+ww-22},{y+h+40} L{x+ww-26},{y+h-20}" if right else f"L{x+60},{y+h} L{x+20},{y+h+40} L{x+26},{y+h-20}"
  d=(f"M{x+30},{y} L{x+ww-30},{y} Q{x+ww},{y} {x+ww},{y+30} L{x+ww-2},{y+h-30} L{x+ww-26},{y+h-20} L{x+ww-22},{y+h+40} L{x+ww-64},{y+h} L{x+30},{y+h} Q{x},{y+h} {x},{y+h-30} L{x},{y+30} Q{x},{y} {x+34},{y-1}" if right else
     f"M{x+30},{y} L{x+ww-30},{y} Q{x+ww},{y} {x+ww},{y+30} L{x+ww},{y+h-30} Q{x+ww},{y+h} {x+ww-30},{y+h} L{x+64},{y+h} L{x+22},{y+h+40} L{x+26},{y+h-20} Q{x},{y+h-10} {x},{y+h-34} L{x},{y+30} Q{x},{y} {x+34},{y-1}")
  return P(d,s,.35,c=c,w=8,e=e_)
e+=[bubble(196,470,430,150,S(89),INK,0,z),B('No thanks.',411,568,84,S(91)-.15,.25,e=z),bubble(250,740,634,170,S(92),NAVY,1,z),B('What do you use now?',567,848,71,S(93),.55,c=NAVY,e=z)]
h=S(98)
e+=[P("M540,470 L542,1070",h+.1,.3,w=8,e=AF),B('FACT',362,520,86,h+.25,.25,c=GRN,e=AF),B('OPINION',722,520,86,h+.45,.3,c=RED,e=AF),P("M200,548 L884,544",h+.6,.25,w=8,e=AF)]
def card(cx,ls,s,c):
  r=[dict(rect(cx-160,590,320,238,s,.1,c=c,seed=5),m=130)]
  return r+[dict(B(t,cx,656+i*66,56,s,.1),m=130) for i,t in enumerate(ls)]
for q in card(722,["“Nobody's",'going to pay','for that”'],S(102),RED)+card(362,['“I already pay','somebody','to do that”'],S(111),GRN):q['e']=AF;e.append(q)
e+=[B('It already',362,930,72,S(124),.3,c=GRN,e=AF),B('happened.',362,1006,72,S(127),.3,c=GRN,e=AF),B("It's a",722,930,72,S(130),.2,c=RED,e=AF),B('guess.',722,1006,72,S(132),.25,c=RED,e=AF)]
# AFTER
z=S(151);y=S(162)
e+=[T('AFTER',540,376,88,AF,.3,c=NAVY,f='M',e=CT)]
a=S(134)
e+=[P("M540,410 L541,736",a,.2,w=7,e=z),B('FACT',362,470,64,a+.15,.2,c=GRN,e=z),B('OPINION',722,470,64,a+.3,.25,c=RED,e=z)]
e+=[B(t,362,560+i*58,48,a+.5+i*.12,.15,e=z) for i,t in enumerate(['“I already pay','somebody','to do that”'])]+[B(t,722,560+i*58,48,a+.8+i*.12,.15,e=z) for i,t in enumerate(["“Nobody's",'going to pay','for that”'])]
e+=[P("M590,500 L860,716",S(140),.2,c=RED,w=16,e=z),P("M862,498 L588,720",S(140)+.25,.2,c=RED,w=16,e=z)]
L='“I already pay somebody to do that”'
e+=[B('FACT',540,456,70,S(151),.25,c=GRN,e=CT)]+[B(L,540,528+i*58,46,t,.35,e=CT) for i,t in enumerate([S(152),S(155),S(159)])]
e+=[P("M250,478 C420,462 760,462 862,486 C900,530 896,640 858,660 C700,680 360,680 222,656 C180,620 184,520 214,488 C240,474 300,470 330,470",y,.45,c=RED,w=9,e=CT),B('Research this.',540,738,64,S(165),.35,c=RED,e=CT)]
# captions: chest (white) with him on screen, navy under the full-screen graphic
G1=[38,43,47,50,53,58, 62,67,70,74,78,83,85,88]
G2=[92,98,102,108,111,118,121,128,133]
G3=[137,140,144,148,151,155,159,162,165,169]
def capnavy(ws):
  im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,56);l=wrap(ws,f,696) if d.textlength(' '.join(ws),font=f)>696 else [' '.join(ws)]
  for i,t in enumerate(l):d.text((540,1190+(i-(len(l)-1)/2)*68),t,font=f,fill=(1,28,67),anchor='mm')
  return im
O=[];s=35
for q,fn in[(x,cap) for x in G1]+[(x,capnavy) for x in G2]+[(x,cap) for x in G3]:
  O.append((A if s==35 else DU if s==88 else AF if s==133 else S(s),np.array(fn([x['text'].replace("'What",'“What').replace("now?'",'now?”').replace("'Nobody's","“Nobody's").replace("that'",'that”').replace('that”s',"that's").replace("'I","“I") for x in w[s:q]]))));s=q
AV2='av2.mp4'
for q in e:
  q['s']+=D
  if q['e']:q['e']+=D
O=[(t+D,o) for t,o in O];BR=O[0][0];DU+=D;AF+=D;CT+=D
# the new bridge
N=lambda i:nw[i]['start']-.04
z=BR;m=N(41)
e+=[rect(214,312,84,84,H0+.02,.2,r=10,e=z),B('Market research',326,378,80,H0+.1,.6,an='start',e=z)]
e+=[B('Will people buy it?',540,506,72,N(24),.7,e=m),B('Skipped it?',540,620,72,N(29),.45,c=RED,e=m),B('This fix will help.',540,716,72,N(34),.6,c=GRN,e=m)]
e+=[check(226,316,64,N(43),w=13,e=z)]
def face(x,y,s,c,up):return [P(f"M{x},{y-56} a56,56 0 1 1 -1,0",s,.25,c=c,w=9,e=z),P(f"M{x-20},{y-16} L{x-20},{y-8}",s+.2,.08,c=c,w=11,e=z),P(f"M{x+20},{y-16} L{x+20},{y-8}",s+.24,.08,c=c,w=11,e=z),P(f"M{x-26},{y+(16 if up else 30)} Q{x},{y+(42 if up else 6)} {x+26},{y+(16 if up else 30)}",s+.3,.15,c=c,w=9,e=z)]
e+=[B('Selling',362,494,72,N(47),.35,e=z)]+face(362,592,N(47)+.35,RED,0)+[B('uncomfortable',362,722,56,N(47)+.8,.4,c=RED,e=z)]
e+=[B('New app',718,494,72,N(51),.35,e=z)]+face(718,592,N(53),GRN,1)+[B('comfortable',718,722,56,N(57),.45,c=GRN,e=z)]
C=[];s=16
for q in [20,24,29,34,37,41,45,48,53,56,59]:C.append((H0 if s==16 else N(s),np.array(cap([x['text'] for x in nw[s:q]]))));s=q
O=C+O
def frame(t,ink,V,G):
  t+=.012
  if DU<=t<AF:g=np.full((H,W,3),255,np.uint8);h=1100
  else:
    k=t-H0 if t<DU else t-AF+(DU-H0);z=1.03 if t<DU else .95
    g=place(V[min(int(k*25+.001),len(V)-1)],G,z);h=760
  g[:h]=over(g[:h],ink.at(t,h));return over(g,[o for q,o in O if q<=t][-1])
def safe(ink):
  for b in ink.boxes():
    if not(188<=b[1] and b[3]<=892 and b[2]>=280):print('SAFE?',b)
if __name__=='__main__':
  test=len(sys.argv)>1;V,G=white('av1.mp4' if test else AV2);ink=Ink(e);safe(ink)
  if test:
    im=[Image.fromarray(frame(float(t),ink,V,G)).resize((405,720)) for t in sys.argv[2:]];n=6;o=Image.new('RGB',(n*410,((len(im)+n-1)//n)*725),'red')
    for i,x in enumerate(im):o.paste(x,(i%n*410,i//n*725))
    o.save(sys.argv[1])
  else:
    p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360 p2v.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(116,round(CT*30)):p.stdin.write(frame(n/30,ink,V,G).tobytes())
    p.stdin.close();assert p.wait()==0
  ink.close()
