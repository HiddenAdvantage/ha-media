import sys,json,subprocess,io,base64,cv2,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from plate import plate
w=json.load(open('w.json'));S=lambda i:w[i]['start']-.04
BF,DU,AF,CT=10.6667,19.0,S(123),34.9
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
# captions: hook is a single line from frame zero
G=[(2,11)]+[(a,q) for a,q in zip([11,15,19,23,27,31,35,38,42,44],[15,19,23,27,31,35,38,42,44,47])]
N=[(47,50),(50,55),(55,59),(59,63),(63,70),(70,73),(73,79),(79,82)]
D=[(82,85),(85,89),(103,106),(106,111),(111,116),(116,120),(120,123)]
A=[(123,126),(126,131),(131,136),(136,139),(139,143),(143,146)]
C=[]
def add(L,end,kind):
  for k,(a,q) in enumerate(L):
    s={2:0,47:BF,82:DU,123:AF}.get(a,S(a));e=S(q) if k+1==len(L) or L[k+1][0]!=q else {47:BF,82:DU,123:AF}.get(q,S(q))
    t=' '.join(x['text'] for x in w[a:q])
    if a==2:t="You still haven't asked them to pay you."
    C.append([s,min(e,end),t,kind])
add(G,BF,'c');add(N,DU,'n');add(D,AF,'c');add(A,CT,'a')
T={k:S(v) for k,v in dict(ask=31,big=46,know=52,guess=56,q1=59,q1e=69,fact=70,q2=73,q2e=78,isg=79,s1=89,s1e=96,s2=97,s2e=103,stop=103,sorry=108,rush=113,strike=116,let=120,said=127,saidt=130,gu=133,gut=135,read=143).items()};T.update(BF=BF,DU=DU,AF=AF,CT=CT,q1x=w[69]['end'],q2x=w[78]['end'],s1x=w[96]['end'],s2x=w[102]['end'])
ph='<svg viewBox="0 0 24 24" fill="#fff"><path d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.600 21 3 13.400 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.300.2 2.500.6 3.600.1.300 0 .700-.200 1z"/></svg>'
note='<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/></svg>'
H=f'''<meta charset=utf8><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:Poppins;color:#0b1a33}}
.a{{position:absolute}}.sc{{position:absolute;inset:0;display:none}}
#cap{{left:192px;width:696px;text-align:center;font-weight:700;font-size:54px;line-height:66px;transform:translateY(-50%)}}
.top{{left:192px;top:290px;width:696px;height:126px;border-radius:34px;display:flex;align-items:center;gap:24px;padding:0 26px}}
.ic{{width:88px;height:88px;border-radius:50%;flex:none;padding:19px}}
.card{{background:#fff;box-shadow:0 10px 34px rgba(0,10,40,.42)}}
.tag{{position:absolute;right:24px;top:-26px;border-radius:14px;color:#fff;font-weight:700;font-size:44px;line-height:66px;padding:0 26px}}
.nh{{font-weight:600;font-size:35px;color:#5b6880;line-height:44px}}.nt{{font-weight:700;font-size:45px;line-height:62px;margin-top:10px}}
.ghost{{visibility:hidden}}</style><body>
<div class=sc id=hook><div class="a top card" id=pay><div style="width:92px;height:92px;border-radius:22px;background:#E3231B;color:#fff;text-align:center;font:700 25px/32px Poppins;padding-top:8px">FRI<div style="font-size:42px;line-height:44px">$</div></div><div><div style="font:600 28px/34px Poppins;color:#5b6880">Reminder</div><div style="font:700 48px/56px Poppins">Payroll is Friday</div></div></div>
<div class="a card" id=bar><div class=a id=bt1 style="font-weight:700;white-space:nowrap">Customer owes you $4,000</div><div class=a id=bt2 style="font-weight:700;white-space:nowrap;text-align:center;width:100%;left:0">Ask for the $4,000</div><div class=a id=btn style="border-radius:50%;background:#1fae54">{ph}</div></div></div>
<div class=sc id=before style="background:#FFF8E7"><div class=a style="left:0;top:0;width:1080px;height:1920px;background:repeating-linear-gradient(180deg,transparent 0 94px,#efe3c8 94px 97px)"></div>
<div class=a style="left:192px;top:292px;width:696px;height:100px;background:#0b1a33;border-radius:26px;color:#fff;font:700 50px/100px Poppins;text-align:center;letter-spacing:1px">BEFORE THE CALL</div>
<div class="a card" id=k1 style="left:192px;top:450px;width:696px;height:238px;border-radius:30px;padding:30px 34px"><div class=nh>What I know</div><div class=nt id=n1></div><div class=tag id=t1 style="background:#0A7A43">FACT</div></div>
<div class="a card" id=k2 style="left:192px;top:756px;width:696px;height:178px;border-radius:30px;padding:30px 34px"><div class=nh>What I'm guessing</div><div class=nt id=n2></div><div class=tag id=t2 style="background:#D3241C">GUESS</div></div></div>
<div class=sc id=during><div class="a top" style="background:#0b1a33;color:#fff"><div class=ic style="background:#1fae54" id=pulse>{ph}</div><div style="font:700 45px/54px Poppins">DURING THE CALL<div id=clock style="font:500 31px/38px Poppins;color:#a9b9d6">00:00</div></div></div>
<div class="a card" id=say style="left:192px;top:948px;width:696px;border-radius:36px;padding:22px 32px;font-weight:700;font-size:49px;line-height:62px"><div id=s1></div><div id=s2></div></div>
<div class=a id=sorry style="left:192px;top:1152px;width:696px;height:94px;background:#fde7e6;border-radius:32px;text-align:center;font:700 42px/94px Poppins;color:#D3241C;box-shadow:0 10px 30px rgba(0,10,40,.35)"><span style="position:relative"><span id=so></span><i id=ln style="position:absolute;left:-10px;top:47%;height:8px;border-radius:4px;background:#D3241C"></i></span></div>
<div class="a card" id=dots style="left:420px;top:1140px;width:240px;height:104px;border-radius:52px"><i class=a style="left:52px"></i><i class=a style="left:106px"></i><i class=a style="left:160px"></i></div></div>
<style>#dots i{{top:38px;width:28px;height:28px;border-radius:50%;background:#5b6880}}</style>
<div class=sc id=after><div class="a top" style="background:#0b1a33;color:#fff"><div class=ic style="background:#D9971E;border-radius:22px">{note}</div><div style="font:700 48px/56px Poppins">AFTER THE CALL</div></div>
<div class="a card" id=g1 style="left:192px;top:1074px;width:340px;height:174px;border-radius:26px;padding:14px 8px;text-align:center"><div style="font:700 31px/40px Poppins;color:#D3241C">WHAT I GUESSED</div><div style="font:700 42px/49px Poppins;margin-top:4px">They'll get<br>angry.</div></div>
<div class="a card" id=g2 style="left:548px;top:1074px;width:340px;height:174px;border-radius:26px;padding:14px 8px;text-align:center"><div style="font:700 31px/40px Poppins;color:#0A7A43">WHAT THEY SAID</div><div style="font:700 42px/49px Poppins;margin-top:4px">I'll send it<br>today.</div></div></div>
<div class=a id=cap></div>
<script>const T={json.dumps(T)},C={json.dumps(C)};const $=i=>document.getElementById(i),cl=(x)=>Math.max(0,Math.min(1,x)),p=(t,a,d)=>cl((t-a)/d),eo=x=>1-Math.pow(1-x,3),io=x=>x*x*(3-2*x),L=(a,b,k)=>a+(b-a)*k,bk=x=>x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);
function type(el,s,k){{const n=Math.round(s.length*cl(k));el.innerHTML=s.slice(0,n)+(k>0&&k<1?'<b style="color:#1677ff;font-weight:500">|</b>':'')+'<span class=ghost>'+s.slice(n)+'</span>'}}
function pop(el,t,a){{const k=p(t,a,.28);el.style.opacity=k>0?1:0;el.style.transform='scale('+(k>0?bk(k):0)+')'}}
function R(t){{const s=t<T.BF?'hook':t<T.DU?'before':t<T.AF?'during':'after';for(const i of['hook','before','during','after'])$(i).style.display=i==s?'block':'none';
 if(s=='hook'){{const u=t<.7?t:t>3.2&&t<4.1?t-3.2:9;const v=u<.9?Math.sin(u*70)*7*(1-u/.9):0;$('pay').style.transform='translateX('+v+'px)';
  const g=io(p(t,T.ask,T.big-T.ask+.1)),B=$('bar').style,W=L(696,1010,g),h=L(98,900,g),x=540-W/2;B.left=x+'px';B.top=L(1150,1140,g)+'px';B.width=W+'px';B.height=h+'px';B.borderRadius=L(49,64,g)+'px';
  const m=p(t,T.ask-.1,.2);$('bt1').style.cssText+=';left:38px;top:0;line-height:98px;font-size:39px;opacity:'+(1-m);const f=L(44,68,g);$('bt2').style.cssText+=';opacity:'+m+';font-size:'+f+'px;line-height:'+L(98,112,g)+'px;width:'+(g>.02?W+'px':(W-90)+'px');
  const d=L(80,430,g),sh=g>.75?Math.sin(t*60)*9:0,pu=t<T.ask?1+.05*Math.sin(t*7):1;const n=$('btn').style;n.width=n.height=d+'px';n.left=L(W-d-9,W/2-d/2,io(p(g,.3,.6)))+sh+'px';n.top=L(9,150,Math.min(1,g*2.4))+'px';n.padding=d*.21+'px';n.transform='scale('+pu+')';{{const a=g<.5?[31,174,84]:[245,158,11],z=g<.5?[245,158,11]:[227,35,27],h2=g<.5?g*2:g*2-1;n.background=`rgb(${{L(a[0],z[0],h2)}},${{L(a[1],z[1],h2)}},${{L(a[2],z[2],h2)}})`}}}}
 if(s=='before'){{pop($('k1'),t,T.know);pop($('k2'),t,T.guess);type($('n1'),'They owe me $4,000, and it was due on the 15th.',(t-T.q1)/(T.q1x-T.q1));type($('n2'),"They'll get angry if I ask.",(t-T.q2)/(T.q2x-T.q2));pop($('t1'),t,T.fact);pop($('t2'),t,T.isg)}}
 if(s=='during'){{const c=Math.floor(t-T.DU);$('clock').textContent='00:'+String(c).padStart(2,'0');$('pulse').style.transform='scale('+(1+.05*Math.sin(t*6))+')';
  const o=p(t,T.stop-.02,.16);$('say').style.opacity=t<T.s1||t>=T.stop?0:1;$('say').style.transform='translateY('+L(26,0,eo(p(t,T.s1,.2)))+'px)';type($('s1'),'“The $4,000 invoice was due on the 15th.',(t-T.s1)/(T.s1x-T.s1));type($('s2'),'When will you send the payment?”',(t-T.s2)/(T.s2x-.35-T.s2));
  const q='“Sorry to bother you. No rush.”';$('sorry').style.opacity=t<T.sorry-.05||t>=T.let?0:1;type($('so'),q,(t-T.sorry)/(T.strike-.12-T.sorry));$('ln').style.width='calc('+(100*eo(p(t,T.strike,.3)))+'% + '+(t>T.strike?20:0)+'px)';$('ln').style.opacity=t>=T.strike?1:0;
  const d1=(t>=T.stop+.12&&t<T.sorry-.35)||t>=T.let;$('dots').style.opacity=d1?1:0;[...$('dots').children].forEach((e,i)=>e.style.transform='translateY('+(-10*Math.max(0,Math.sin(t*8-i*.8)))+'px)')}}
 if(s=='after'){{pop($('g2'),t,T.said);pop($('g1'),t,T.gu);const k=p(t,T.read,.25);$('g2').style.outline=k>0?'9px solid rgba(10,122,67,'+k+')':'none'}}
 const c=C.find(c=>t>=c[0]&&t<c[1]),e=$('cap');if(c){{e.textContent=c[2];e.style.display='block';e.style.top={{c:1052,n:1056,a:1000}}[c[3]]+'px';e.style.color=c[3]=='n'?'#0b1a33':'#fff';e.style.fontSize=(c[3]=='a'?50:54)+'px';e.style.lineHeight=(c[3]=='a'?60:66)+'px';e.style.padding=c[0]==0?'0':'0 70px';e.style.textWrap='balance';e.style.textShadow=c[3]=='n'?'none':'0 3px 14px rgba(0,10,40,.9),0 0 5px rgba(0,10,40,.75)'}}else e.style.display='none'}}
</script>'''
def load(v):
  F,P=plate(v);return F,262/np.maximum(P,1)
yy=np.linspace(0,1,1920)[:,None,None];BG=np.clip(np.where(yy<.6,np.array([221,231,243])+(yy/.6)*(np.array([243,246,250])-np.array([221,231,243])),np.array([243,246,250])),0,255).astype(np.float32)*np.ones((1,1080,1),np.float32);BG=cv2.resize(BG,(1080,1920)).astype(np.uint8)
SC,TOP=1.3,452;MM=np.float32([[SC,0,540-537*SC],[0,SC,TOP-360*SC]])
def av(F,G,t):
  q=np.clip(F[min(int(t*25),len(F)-1)]*G,0,255).astype(np.uint8);q[:,:6]=255;q[:,-6:]=255
  y0,y1,x0,x1=765,890,610,708;r=q[y0:y1,x0:x1];n,lb,st,_=cv2.connectedComponentsWithStats((r.min(2)>105).astype(np.uint8),connectivity=8);m=np.zeros(r.shape[:2],np.uint8)
  for i in range(1,n):
    if 20<st[i,4]<550 and st[i,0]>0 and st[i,0]+st[i,2]<x1-x0:m[lb==i]=255
  if m.any():q[y0:y1,x0:x1]=cv2.inpaint(r,cv2.dilate(m,np.ones((13,13),np.uint8)),5,cv2.INPAINT_TELEA)
  o=cv2.cvtColor(cv2.warpAffine(q,MM,(1080,1920),flags=cv2.INTER_CUBIC,borderValue=(255,255,255)),cv2.COLOR_BGR2RGB)
  return cv2.multiply(o,BG,scale=1/255.)
def over(g,o):
  a=o[:,:,3:4].astype(np.uint16);return ((g*(255-a)+o[:,:,:3]*a)//255).astype(np.uint8)
V=[load('b1.mp4'),load('b2.mp4')]
pw=sync_playwright().start();br=pw.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920});pg.set_content(H);pg.evaluate('document.fonts.ready')
def frame(t):
  t+=.004;pg.evaluate(f'R({t})');bf=BF<=t<DU
  o=np.array(Image.open(io.BytesIO(pg.screenshot(type='png',omit_background=True))).convert('RGBA'))
  return o[:,:,:3] if bf else over(av(*V[0],t) if t<BF else av(*V[1],t-DU),o)
if sys.argv[1]=='test':
  im=[Image.fromarray(frame(float(t))).resize((432,768)) for t in sys.argv[3:]];n=6;o=Image.new('RGB',(n*437,((len(im)+n-1)//n)*773),'red')
  for i,x in enumerate(im):o.paste(x,(i%n*437,i//n*773))
  o.save(sys.argv[2])
else:
  p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360 pv.mp4'.split(),stdin=subprocess.PIPE)
  for n in range(round(CT*30)):p.stdin.write(frame(n/30).tobytes())
  p.stdin.close();assert p.wait()==0
br.close();pw.stop()
