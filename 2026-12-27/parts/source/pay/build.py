import sys
from comp import *;from ink import *
w=json.load(open('w.json'));S=lambda i:w[i]['start']-.04
BF,DU,AF,CT=10.6667,19.0,S(123),34.9
RED,GRN,NAVY='#E3231B','#0A7A43','#011C43';HK=S(11)
def B(t,x,y,z,s,u=.3,c=INK,an='middle',e=None,f='H',sw=2.4):
  q=T(t,x,y,z,s,u,c,f,an,e);q['a'].update({'stroke':c,'stroke-width':sw,'stroke-linejoin':'round'});return q
e=[]
# 1 hook: everything there from frame zero
for y,t,k in[(306,'Finish the job',1),(438,'Send the invoice',1),(600,"Ask why they haven't paid",0)]:
  e+=[rect(208,y,74,74,-2,.1,r=9,e=HK),B(t,304,y+57,60,-2,.1,an='start',e=HK)]
  if k:e.append(check(219,y+4,56,-2,w=12,e=HK))
e+=[B('Payroll:',792,372,58,-2,.1,e=HK),T('FRIDAY',786,466,51,-2,.1,c=RED,f='M',e=HK)]
def loop(s,g,wd):return P(f"M{200-g},{612} C{214},{574-g} {296+g},{576-g} {298+g},{632} C{298+g},{694+g} {192-g},{698+g} {190-g},{640} C{188-g},{596-g} {226},{574-g} {262},{584-g}",s,.4,c=RED,w=wd,e=HK)
e+=[loop(-2,0,10),loop(S(5),7,9)]
# 2 bridge: small box grows
z=[S(29),S(46),540,520,.4,1]
for q in[rect(200,302,680,436,HK+.05,.4,r=40,j=4),B('Ask for the',540,476,132,HK+.35,.35),B('$4,000.',540,664,196,HK+.65,.35)]:q.update(z=z,e=BF);e.append(q)
# 3 BEFORE, full screen
E_=DU
e+=[T('BEFORE',540,392,104,BF,.3,c=NAVY,f='M',e=E_)]
h=BF+.4
e+=[P("M540,470 L542,1090",h,.3,w=8,e=E_),B('FACT',362,528,92,S(53),.3,c=GRN,e=E_),B('GUESS',720,528,92,S(56),.35,c=RED,e=E_),P("M200,556 L884,552",h+.3,.3,w=8,e=E_)]
e+=[B('“They owe',362,652,70,S(59),.3,e=E_),B('me $4,000.',362,730,70,S(61),.6,e=E_),B('Due on',362,838,70,S(66),.25,e=E_),B('the 15th.”',362,916,70,S(68),.45,e=E_),check(318,962,96,S(72),w=17,e=E_)]
e+=[B("“They'll",720,652,70,S(73),.2,e=E_),B('get angry',720,730,70,S(74),.4,e=E_),B('if I ask.”',720,808,70,S(76),.4,e=E_),B('?',720,1056,170,S(81),.25,c=RED,e=E_)]
# 4 DURING, over his head
E_=AF
e+=[T('DURING',540,370,84,DU,.3,c=NAVY,f='M',e=E_)]
s=S(83)
e+=[P("M216,452 Q216,434 234,434 L292,434 Q310,434 310,452 L310,596 Q310,614 292,614 L234,614 Q216,614 216,596 L216,448",s,.4,w=8,e=E_),P("M248,456 L278,456",s+.35,.1,w=7,e=E_),P("M256,592 L270,592",s+.4,.1,w=9,e=E_)]
e+=[P("M372,402 L858,402 Q884,402 884,428 L884,612 Q884,638 858,638 L384,638 Q358,638 358,612 L358,556 L326,530 L358,518 L358,428 Q358,402 380,401",S(86),.45,c=NAVY,w=8,e=E_)]
e+=[B('“The $4,000 invoice',621,457,52,S(89),.95,e=E_),B('was due on the 15th.',621,509,52,S(92),.75,e=E_),B('When will you',621,561,52,S(97),.35,c=NAVY,e=E_),B('send the payment?”',621,613,52,S(100),.5,c=NAVY,e=E_)]
a=S(108)
e+=[B("“I'm sorry to bother you”",440,722,51,a,.6,e=E_),B('“No rush”',800,722,51,S(113),.35,e=E_)]
e+=[P("M200,712 C300,700 560,716 680,699",S(117),.25,c=RED,w=13,e=E_),P("M702,712 C760,700 840,712 888,700",S(118),.2,c=RED,w=13,e=E_)]
# 5 AFTER
E_=CT
e+=[T('AFTER',540,370,84,AF,.3,c=NAVY,f='M',e=E_)]
s=S(125)
e+=[P("M540,412 L541,736",s,.25,w=7,e=E_),P("M200,486 L884,483",s+.2,.25,w=7,e=E_),B('WHAT THEY SAID',714,462,49,S(127),.55,c=GRN,e=E_),B('WHAT I GUESSED',364,462,49,S(133),.5,c=RED,e=E_)]
e+=[B("“I'll send",724,592,66,S(130),.25,e=E_),B('it today.”',724,668,66,S(131),.35,e=E_),B("“They'll",364,592,66,S(135),.25,e=E_),B('get angry.”',364,668,66,S(135)+.25,.35,e=E_)]
e+=[P("M566,580 C574,500 852,494 874,590 C888,690 830,722 716,722 C596,722 552,680 560,596 C566,552 604,520 660,512",S(143),.45,c=GRN,w=10,e=E_)]
def capnavy(ws):
  im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,56);t=' '.join(ws);l=wrap(ws,f,696) if d.textlength(t,font=f)>696 else [t]
  for i,t in enumerate(l):d.text((540,1190+(i-(len(l)-1)/2)*68),t,font=f,fill=(1,28,67),anchor='mm')
  return im
G1=[6,11,15,19,23,27,31,35,38,42,44,47];G2=[50,55,59,63,70,73,79,82];G3=[85,89,92,97,101,103,106,111,116,120,123,126,131,136,139,143,146]
O=[(-1,None)];s=3
for q,fn in[(x,cap) for x in G1]+[(x,capnavy) for x in G2]+[(x,cap) for x in G3]:
  O.append((BF if s==47 else DU if s==82 else S(s),np.array(fn([x['text'] for x in w[s:q]]))));s=q
def frame(t,ink,V):
  t+=.004
  if BF<=t<DU:g=np.full((H,W,3),255,np.uint8);h=1130
  else:
    v,G=V[0] if t<BF else V[1];k=t if t<BF else t-DU
    g=place(v[min(int(k*25),len(v)-1)],G);h=760
  g[:h]=over(g[:h],ink.at(t,h));c=[o for q,o in O if q<=t][-1]
  return g if c is None else over(g,c)
if __name__=='__main__':
  ink=Ink(e)
  for b in ink.boxes():
    if not(188<=b[1] and b[3]<=892 and b[2]>=280):print('SAFE?',b)
  if sys.argv[1]=='test':
    V=[white('../no10/av1.mp4')]*2 if sys.argv[2]=='old' else [white('b1.mp4'),white('b2.mp4')]
    im=[Image.fromarray(frame(float(t),ink,V)).resize((432,768)) for t in sys.argv[4:]];n=5;o=Image.new('RGB',(n*437,((len(im)+n-1)//n)*773),'red')
    for i,x in enumerate(im):o.paste(x,(i%n*437,i//n*773))
    o.save(sys.argv[3])
  else:
    V=[white('b1.mp4'),white('b2.mp4')]
    p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360 pv.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(round(CT*30)):p.stdin.write(frame(n/30,ink,V).tobytes())
    print('pin filled',sum(PIN),'of',len(PIN));p.stdin.close();assert p.wait()==0
  ink.close()
