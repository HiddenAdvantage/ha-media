import sys,json,subprocess,io,base64,random,cv2,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
w=json.load(open('w.json'));S=lambda i:w[i]['start']-.04
ST,FX,CT=113/30,853/30,1308/30
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
# captions: (first word, last word+1, style) y=story navy on yellow, p=pill on calendar, c=white on chest
Y=[(13,16),(16,20),(20,24),(24,26),(26,30),(30,33),(33,38),(38,43),(43,47),(47,51),(51,54),(54,58),(58,61),(61,65),(65,70),(70,75),(75,78),(78,81),(81,85),(85,89),(89,94)]
Pp=[(94,99),(99,104),(104,108),(108,110)]
F=[(110,113),(113,116),(116,120),(120,122),(133+1,139),(139,143),(143,146),(146,149),(149,151),(151,155),(162,166),(166,171)]
C=[[0,ST,"75 hours a week to 40\nwithout revenue dropping",'h']]
for L,k,end in((Y,'y',S(94)),(Pp,'p',FX),(F,'c',CT)):
  for n,(a,q) in enumerate(L):
    s={13:ST,110:FX}.get(a,S(a));e=(S(L[n+1][0]) if n+1<len(L) else end)
    if q==122:e=S(122)
    if q==155:e=S(155)
    C.append([s,e,' '.join(x['text'] for x in w[a:q]),k])
T={k:S(v) for k,v in dict(five=15,he=20,paid=22,coach=22,strat=29,cant=30,slow=40,head=48,loyal=57,firing=61,unc=64,avoid=67,helped=70,feel=76,decis=80,saw=83,letgo=85,go=88,team=90,done=93,cut=94,fire=36,h75=100,h40=103,rev=109,who=112,isnt=116,ask=120,q1=122,q2=126,no=138,keep=139,loyal2=145,av=146,unc2=149,say=151,sp=155,pick=162,day=165,have=169).items()}
T.update(ST=ST,FX=FX,CT=CT,q2x=w[133]['end'],q1x=w[125]['end'],spx=w[161]['end'],feel0=S(9))
random.seed(4);K=['#FF6B57','#00A3EE','#F6C64C','#7A5CE0','#17A673','#FF9A3D'];cw=540/7
def half(x0,full):
  y0,rh=150,74;h=f'<div class=a style="left:{x0}px;top:0;width:540px;height:1920px;background:{"#FFE3DE" if full else "#F2FBF6"}"></div>'
  for i in range(7):h+=f'<div class=a style="left:{x0+i*cw}px;top:92px;width:{cw}px;text-align:center;font:700 36px/50px Poppins;color:#5b6880">{"SMTWTFS"[i]}</div>'+(f'<div class=a style="left:{x0+i*cw}px;top:92px;width:2px;height:1828px;background:{"#f3c9c2" if full else "#cfe9da"}"></div>' if i else '')
  for c in range(7):
    r=0 if full else 11;end=24 if full else 19
    if not full and c in(0,6):continue
    while r<end:
      l=min(random.choice([2,3,3]),end-r);h+=f'<div class="a bk" style="left:{x0+c*cw+4}px;top:{y0+r*rh+3}px;width:{cw-8}px;height:{rh*l-6}px;border-radius:10px;background:{random.choice(K)}"></div>';r+=l
  return h
ic=lambda c,s:f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="{c}" style="flex:none"><circle cx="12" cy="8" r="4.600"/><path d="M3 21c0-5 4-8 9-8s9 3 9 8z"/></svg>'
ck='<svg viewBox="0 0 24 24" width="50" height="50" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" style="flex:none"><path d="M4 13l5 5L20 6"/></svg>'
paper=''.join(f'<div class="a pp" style="left:{566+(i%2)*14}px;top:{756-i*27}px;width:250px;height:48px;border-radius:9px;background:#fff;border:3px solid #d8c48b"><i class=a style="left:20px;top:17px;width:{120+i*7%60}px;height:9px;border-radius:5px;background:#b9c2d2"></i></div>' for i in range(8))
days=''.join(f'<div class=a style="left:{26+(i%7)*92}px;top:{104+(i//7)*62}px;width:92px;text-align:center;font:700 34px/62px Poppins;color:{"#011C43" if 0<=i-5<31 else "transparent"}">{i-4}</div>' for i in range(5,35))
H=f'''<meta charset=utf8><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Poppins;color:#011C43;background:transparent}}.a{{position:absolute}}.s{{position:absolute;inset:0;display:none}}.yb{{position:absolute;inset:0;background:linear-gradient(180deg,#FFD762,#F6C64C)}}
#cap{{left:192px;width:696px;text-align:center;font-weight:700;transform:translateY(-50%);white-space:pre-line;text-wrap:balance}}.bx{{border-radius:30px;box-shadow:0 14px 34px rgba(60,40,0,.4);color:#fff;font-weight:700;text-align:center;display:flex;align-items:center;justify-content:center;gap:16px}}.ghost{{visibility:hidden}}
.tag{{position:absolute;background:#0A7A43;border-radius:22px;color:#fff;font:700 40px/50px Poppins;height:76px;display:flex;align-items:center;justify-content:center;gap:12px}}</style><body>
<div class=yb id=bg><div class=a style="left:-120px;top:1450px;display:flex;opacity:.6">{ic("#EBB732",560)}<span style="margin-left:-180px"></span>{ic("#EBB732",560)}<span style="margin-left:-180px"></span>{ic("#EBB732",560)}</div></div><div class=s id=cal>{half(0,1)}{half(540,0)}<div class=a style="left:535px;top:0;width:10px;height:1920px;background:#fff"></div></div>
<div class=s id=hook><div class=a style="left:180px;top:286px;width:720px;text-align:center;font:700 68px/80px Poppins">He had the strategy.</div><div class=a style="left:535px;top:530px;width:10px;height:60px;background:#011C43"></div><div class="a bx" id=hf style="left:192px;top:380px;width:696px;height:166px;background:#E3231B;font-size:58px;line-height:68px">His feelings<br>were in charge.</div><div class="a bx" style="left:192px;top:586px;width:696px;height:150px;border-radius:32px;background:#011C43;font-size:50px;line-height:62px;display:block;padding-top:13px">Steve owns a <span style="color:#F6C64C">$5 million</span><br>electrical business</div></div>
<div class=s id=story>
<div class=a id=l1 style="left:535px;top:390px;width:10px;height:90px;background:#011C43"></div><div class=a id=l2 style="left:535px;top:420px;width:10px;height:390px;background:#011C43"></div>
<div class="a bx" id=f1 style="left:252px;top:292px;width:576px;height:116px;background:#E3231B;font-size:62px">His feelings</div>
<div class="a bx" id=sv style="left:192px;top:452px;width:696px;height:120px;background:#011C43;font-size:56px">{ic("#fff",66)}Steve</div>
<div class=tag id=t0 style="left:192px;top:606px;width:696px;height:110px;background:#fff;color:#011C43;font-size:46px;border-radius:28px;box-shadow:0 12px 30px rgba(60,40,0,.35)"><svg viewBox="0 0 24 24" width=58 height=58 fill="#E9A800"><path d="M13.500 1 4 14h6.500L9.500 23 20 9.500h-7z"/></svg>$5 million a year</div><div class=tag id=t1 style="left:192px;top:606px;width:338px">{ck}Coaches</div><div class=tag id=t2 style="left:550px;top:606px;width:338px">{ck}Strategy</div>
{paper}<div class="a bx" id=ho style="left:192px;top:800px;width:696px;height:122px;background:#E3231B;font-size:54px">{ic("#fff",64)}<span id=hot></span></div>
<div id=tm>{"".join(f'<div class=a style="left:{x}px;top:922px;width:8px;height:52px;background:#011C43"></div><div class="a bx tb" style="left:{x-103}px;top:966px;width:214px;height:104px;background:#fff;color:#011C43;font-size:40px">{ic("#011C43",48)}Team</div>' for x in(295,536,777))}</div></div>
<div class=s id=words><div class=a id=w0 style="left:192px;top:310px;width:696px;text-align:center;font:700 46px/60px Poppins">Why he kept his<br>head of operations:</div><div class=a style="left:140px;top:500px;width:800px;text-align:center"><span id=wl style="position:relative;display:inline-block;font:700 150px/170px Poppins">LOYAL<i class=a id=wx style="left:-20px;top:46%;height:22px;border-radius:11px;background:#E3231B;transform:rotate(-3deg);transform-origin:left"></i></span></div><div class=a id=wu style="left:142px;top:720px;width:796px;text-align:center;font:700 84px/100px Poppins;color:#D3170F">UNCOMFORTABLE</div><div class="a bx" id=dl style="left:192px;top:880px;width:696px;height:150px;background:#fff;color:#011C43;font-size:50px"><span>Fire them:</span><span id=dt style="color:#D3170F"></span></div></div>
<div class=s id=dec><div class="a bx" id=d1 style="left:192px;top:340px;width:696px;height:170px;background:#E3231B;font-size:86px">His feelings</div><div class=a id=ar style="left:528px;top:510px;width:24px;height:150px;background:#011C43"></div><div class=a id=ah style="left:490px;top:640px;border:50px solid transparent;border-top:56px solid #011C43;border-bottom:0"></div><div class="a bx" id=d2 style="left:192px;top:706px;width:696px;height:270px;background:#fff;color:#011C43;font-size:58px;line-height:72px;display:block;padding-top:30px"><span style="font-size:42px;line-height:56px;color:#5b6880">The decision</span><br>Keep the head<br>of operations</div></div>
<div class="a" id=qt style="left:192px;top:290px;width:696px;height:470px;background:#fff;border-radius:38px;box-shadow:0 18px 54px rgba(1,28,67,.45);padding:28px 40px;display:none"><div style="font:700 46px/61px Poppins;text-wrap:balance">“I finally fired the head of ops I'd been protecting out of comfort, not loyalty.”</div><div style="width:120px;height:9px;border-radius:5px;background:#E3231B;margin:18px 0 14px"></div><div style="font:600 32px/44px Poppins;color:#3b4a66">Steve, $5M a year,<br>electrical industry. Results vary.</div></div>
<div class=s id=free><div class="a bx" id=sv2 style="left:192px;top:800px;width:696px;height:110px;background:#011C43;font-size:52px">{ic("#fff",60)}Steve</div>{"".join(f'<div class=a style="left:{x}px;top:910px;width:8px;height:64px;background:#011C43"></div><div class="a bx t3" style="left:{x-103}px;top:966px;width:214px;height:104px;background:#0A7A43;font-size:40px">{ck}Team</div>' for x in(295,536,777))}</div>
<div class=s id=nums><div class=a style="left:192px;top:786px;width:338px;height:232px;background:#E3231B;border-radius:36px 0 0 0;color:#fff;text-align:center;font:700 146px/158px Poppins">75<div style="font:700 43px/50px Poppins">hours a week</div></div><div class=a id=n40 style="left:550px;top:786px;width:338px;height:232px;background:#0A7A43;border-radius:0 36px 0 0;color:#fff;text-align:center;font:700 146px/158px Poppins"><span id=cnt>75</span><div style="font:700 43px/50px Poppins">hours a week</div></div><div class=a style="left:530px;top:786px;width:20px;height:232px;background:#fff"></div><div class=a id=sr style="left:192px;top:1024px;width:696px;height:84px;background:#011C43;border-radius:0 0 36px 36px;color:#fff;text-align:center;font:700 50px/84px Poppins">Same revenue.</div></div>
<div class=s id=fix>
<div id=x1>{"".join(f'<div class="a bx" id=p{i} style="left:{192+i*241}px;top:390px;width:214px;height:260px;border-radius:36px;background:#011C43">{ic("#fff",150)}</div>' for i in range(3))}<div class=a id=qm style="left:566px;top:330px;width:110px;height:110px;border-radius:50%;background:#fff;color:#E3231B;text-align:center;font:700 84px/112px Poppins;box-shadow:0 8px 24px rgba(60,40,0,.4)">?</div></div>
<div id=x2><div class="a" id=qc style="left:192px;top:290px;width:696px;height:424px;background:#fff;border-radius:36px;box-shadow:0 14px 40px rgba(60,40,0,.4);text-align:center;padding:24px 24px"><div style="font:600 42px/56px Poppins;color:#5b6880" id=qa></div><div style="font:700 55px/68px Poppins" id=qb></div></div><div class=a id=NO style="left:392px;top:566px;width:296px;height:160px;background:#E3231B;border-radius:30px;border:9px solid #fff;color:#fff;text-align:center;font:700 122px/142px Poppins;box-shadow:0 12px 34px rgba(110,0,0,.5)">NO</div></div>
<div id=x3><div class=a style="left:142px;top:290px;width:796px;text-align:center"><span style="position:relative;display:inline-block;font:700 122px/140px Poppins">LOYAL<i class=a id=lx style="left:-20px;top:46%;height:18px;border-radius:9px;background:#E3231B;transform:rotate(-3deg)"></i></span></div><div class="a bx" id=uc style="left:192px;top:456px;width:696px;height:240px;background:#E3231B;font-size:62px;line-height:76px;display:block;padding-top:42px">Avoiding an<br>uncomfortable talk</div></div>
<div id=x4><div class="a" id=bb style="left:192px;top:290px;width:696px;height:424px;background:#fff;border-radius:44px 44px 44px 10px;box-shadow:0 14px 40px rgba(60,40,0,.4);padding:30px 40px"><div style="font:600 42px/56px Poppins;color:#5b6880">Say it out loud:</div><div style="font:700 56px/72px Poppins;margin-top:8px" id=bt></div></div></div>
<div id=x5><div class="a" style="left:192px;top:290px;width:696px;height:424px;background:#fff;border-radius:36px;box-shadow:0 14px 40px rgba(60,40,0,.4);overflow:hidden"><div style="background:#011C43;color:#fff;text-align:center;font:700 44px/92px Poppins">Have the conversation</div>{days}<svg class=a style="left:0;top:0" width="696" height="424"><path id=ci d="M322 262 C326 222 408 218 412 258 C416 302 330 304 322 262 C320 244 340 228 366 226" fill="none" stroke="#E3231B" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="1.05"/></svg></div></div></div>
<div class=a id=cap></div>
<script>const T={json.dumps(T)},C={json.dumps(C)};const $=i=>document.getElementById(i),A=c=>[...document.querySelectorAll(c)],cl=x=>Math.max(0,Math.min(1,x)),p=(t,a,d)=>cl((t-a)/d),eo=x=>1-Math.pow(1-x,3),io=x=>x*x*(3-2*x),L=(a,b,k)=>a+(b-a)*k,bk=x=>x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);
const sh=(i,v)=>$(i).style.display=v?'block':'none';function pop(e,t,a){{const k=p(t,a,.26);e.style.opacity=k>0?1:0;e.style.transform='scale('+(k>0?bk(k):0)+')'}}
function type(e,s,k){{const n=Math.round(s.length*cl(k));e.innerHTML=s.slice(0,n)+(k>0&&k<1?'<b style="color:#1677ff;font-weight:500">|</b>':'')+'<span class=ghost>'+s.slice(n)+'</span>'}}
function R(t){{const wo=t>=T.loyal-.45&&t<T.helped,de=t>=T.helped&&t<T.saw,fr=t>=T.letgo&&t<T.cut,nu=t>=T.cut&&t<T.FX;
 sh('hook',t<T.ST);sh('story',t>=T.ST&&t<T.letgo&&!wo&&!de);sh('words',wo);sh('dec',de);sh('free',fr);sh('nums',nu);sh('cal',nu);sh('fix',t>=T.FX);sh('qt',t>=T.letgo&&t<T.FX);
 if(t<T.ST){{const k=p(t,T.feel0,.5);$('hf').style.transform='scale('+(1+.05*Math.sin(k*Math.PI))+')'}}
 if(t>=T.ST&&t<T.letgo){{const d=t>=T.saw?Math.pow(p(t,T.saw,.5),2):0;$('f1').style.transform='translateY('+d*-420+'px) rotate('+d*-14+'deg)';$('l1').style.opacity=t<T.saw?1:0;const up=t>=T.saw?io(p(t,T.saw+.15,.35)):0;$('sv').style.transform='translateY('+(-160*up)+'px)';
  pop($('t0'),t,T.five);if(t>=T.he)$('t0').style.opacity=0;pop($('t1'),t,T.coach);pop($('t2'),t,T.strat);const dim=t>T.cant&&t<T.saw;for(const i of['t1','t2'])if(dim)$(i).style.opacity=.35;
  const on=t>=T.fire;if(on)for(const i of['t1','t2'])$(i).style.opacity=0;$('ho').style.visibility=on?'visible':'hidden';$('l2').style.opacity=on?1:0;pop($('ho'),t,T.fire);type($('hot'),t<T.head?'Who?':'Head of operations',1);
  $('tm').style.opacity=on?(t>T.slow?.5:1):0;A('.pp').forEach((e,i)=>{{const a=T.slow-.5+i*.17,k=p(t,a,.22);e.style.opacity=k>0?1:0;e.style.transform='translateY('+(-140*(1-eo(k)))+'px) rotate('+[2,-3,1,-1,3][i%5]+'deg)'}})}}
 if(wo){{pop($('wl'),t,T.loyal-.05);const x=eo(p(t,T.unc-.1,.25));$('wx').style.width='calc('+100*x+'% + '+(x>0?40:0)+'px)';$('wl').style.color=t>T.unc?'#9a8a52':'#011C43';pop($('wu'),t,T.unc);pop($('dl'),t,T.avoid-.25);const q=['Monday','next week','next month'];const n=Math.min(2,Math.max(0,Math.floor((t-T.avoid+.25)/.36)));$('dt').textContent=q[n]}}
 if(de){{const k=p(t,T.feel,.5);$('d1').style.transform='scale('+(1+.07*Math.sin(k*Math.PI))+')';const g=eo(p(t,T.feel+.2,.35));$('ar').style.height=150*g+'px';$('ah').style.opacity=g>.95?1:0;pop($('d2'),t,T.decis-.35)}}
 if(t>=T.letgo&&t<T.FX)pop($('qt'),t,T.letgo);if(fr){{A('.t3').forEach((e,i)=>pop(e,t,T.team-.1+i*.14))}}
 if(nu){{const k=io(p(t,T.h75-.1,T.h40-T.h75+.25));$('n40').style.opacity=k>.03?1:0;$('cnt').textContent=Math.round(L(75,40,k));$('n40').style.background=k<1?'#E3231B':'#0A7A43';pop($('sr'),t,T.h40+.45);$('cal').style.clipPath='inset(0 0 '+100*(1-io(p(t,T.cut,.3)))+'% 0)'}}
 if(t>=T.FX){{const s=t<T.ask+.4?1:t<T.keep?2:t<T.say?3:t<T.pick?4:5;for(let i=1;i<6;i++)sh('x'+i,s==i);
  if(s==1){{for(let i=0;i<3;i++)pop($('p'+i),t,T.FX-.2+i*.1);$('p1').style.background=t>T.isnt?'#E3231B':'#011C43';pop($('qm'),t,T.isnt)}}
  if(s==2){{pop($('qc'),t,T.ask+.4);type($('qa'),'“If they quit today,',(t-T.q1)/(T.q1x-T.q1));type($('qb'),'would I try to talk them into staying?”',(t-T.q2)/(T.q2x-T.q2));pop($('NO'),t,T.no)}}
  if(s==3){{const x=eo(p(t,T.loyal2,.3));$('lx').style.width='calc('+100*x+'% + '+(x>0?40:0)+'px)';pop($('uc'),t,T.av)}}
  if(s==4){{pop($('bb'),t,T.say);type($('bt'),"“I'm avoiding this conversation because it's uncomfortable.”",(t-T.sp)/(T.spx-T.sp))}}
  if(s==5)$('ci').style.strokeDashoffset=1.05*(1-eo(p(t,T.day,.4)))}}
 const c=C.find(c=>t>=c[0]&&t<c[1]),e=$('cap');if(c){{const k=c[3];e.textContent=c[2];e.style.display='block';e.style.color=k=='y'?'#011C43':'#fff';const ch=k=='h'||k=='c';e.style.fontSize=(ch?46:52)+'px';e.style.lineHeight=(ch?56:62)+'px';e.style.top=(ch?1180:k=='y'?1170:1186)+'px';e.style.textShadow=ch?'0 3px 14px rgba(0,10,40,.9),0 0 5px rgba(0,10,40,.75)':'none';e.style.background=k=='p'?'#011C43':'none';e.style.borderRadius='26px';e.style.padding=k=='p'?'10px 20px 8px':k=='h'?'0':ch?'0 46px':'0 20px';if(k=='h'){{e.style.fontSize='44px';e.style.lineHeight='54px'}}}}else e.style.display='none'}}
</script>'''
class load:
  def __init__(k,v):v=v[:2];k.f=cv2.VideoCapture(v+'_f.mkv');k.a=cv2.VideoCapture(v+'_a.mkv');k.i=-1;k.n=int(cv2.VideoCapture(v+'.mp4').get(7));k.c=None
  def get(k,i):
    i=min(i,k.n-1)
    if i<k.i or i>k.i+60:k.f.set(1,i);k.a.set(1,i);k.i=i-1
    while k.i<i:
      ok,f=k.f.read();_,a=k.a.read();k.i+=1
      if ok:k.c=(f[:,:,::-1],a[:,:,0])
    return k.c
SC=.95;MM=np.float32([[SC,0,540-537*SC],[0,SC,752-360*SC]])
yy=np.linspace(0,1,1920)[:,None,None];YB=np.repeat((np.array([255,215,98])+yy*(np.array([246,198,76])-np.array([255,215,98]))),1080,1).round().astype(np.uint8)
def blend(g,o,a):a=a[:,:,None].astype(np.uint16);return ((g*(255-a)+o.astype(np.uint16)*a)//255).astype(np.uint8)
FZ=False
def person(g,V,t):
  global FZ;FZ=V.n<200
  F_,A_=V.get(12 if FZ and t<.02 else int(t*25+.01));a=cv2.warpAffine(A_,MM,(1080,1920),flags=cv2.INTER_LINEAR);o=cv2.warpAffine(np.ascontiguousarray(F_),MM,(1080,1920),flags=cv2.INTER_LINEAR)
  return blend(g,o,a)
pw=sync_playwright().start();br=pw.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920});pg.set_content(H);pg.evaluate('document.fonts.ready')
def frame(t,V):
  t+=.004;pg.evaluate(f'R({t})');on=t<ST or t>=FX
  if on:pg.evaluate("document.getElementById('bg').style.display='none'")
  else:pg.evaluate("document.getElementById('bg').style.display='block'")
  o=np.array(Image.open(io.BytesIO(pg.screenshot(type='png',omit_background=True))).convert('RGBA'))
  if not on:return o[:,:,:3]
  g=person(YB,V[0] if t<ST else V[1],t if t<ST else t-FX) if V else YB
  return blend(g,o[:,:,:3],o[:,:,3])
if sys.argv[1]=='test':
  V=[load('b1.mp4'),load('b2.mp4')] if sys.argv[2]=='v' else None
  im=[Image.fromarray(frame(float(t),V)).resize((432,768)) for t in sys.argv[4:]];n=8;o=Image.new('RGB',(n*437,((len(im)+n-1)//n)*773),'black')
  for i,x in enumerate(im):o.paste(x,(i%n*437,i//n*773))
  o.save(sys.argv[3])
else:
  V=[load('b1.mp4'),load('b2.mp4')]
  p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360 pv.mp4'.split(),stdin=subprocess.PIPE)
  for n in range(round(CT*30)):p.stdin.write(frame(n/30,V).tobytes())
  p.stdin.close();assert p.wait()==0
br.close();pw.stop()
