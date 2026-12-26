import json
w=json.load(open('w.json'));T=lambda i:round(w[i]['start']-.03,3)
caps=[(29,34,"Watch how fast this happens."),(34,39,"An employee hands you work"),(39,43,"that isn't good enough."),(43,45,"You're disappointed."),(45,52,"Then the tug-of-war starts in your head."),(52,60,"“Do I have time to stop and explain"),(60,64,"what they did wrong"),(64,69,"and how to fix it?"),(69,77,"Or is it faster to do it myself"),(77,83,"and explain it to them later?”"),(83,88,"So you do it yourself,"),(88,96,"and you never get around to explaining it."),(138,146,"You'd show them how to fix it now,"),(146,153,"so you're not fixing the same thing"),(153,156,"again next week."),(156,159,"That's your answer.")]
C=[[T(a),T(b),t] for a,b,t in caps]
lines=[(96,105,"Here's a faster way to make the right decision.",0),(105,109,"Stop for ten seconds.",0),(109,115,"Say what you're feeling out loud:",0),(115,126,"“I'm disappointed,\nand I don't think\nI have time\nfor this.”",1),(126,129,"Then ask yourself,",0),(129,138,"“What would I do\nif I didn't\nfeel this?”",1)]
L=[[T(a),T(b),t,q] for a,b,t,q in lines]
html='''<!DOCTYPE html><meta charset=utf8><style>
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#EEF1F5;font-family:Poppins;color:#011C43;overflow:hidden;position:relative}
.s{position:absolute;inset:0;display:none}.a{position:absolute}
#cap{left:180px;width:720px;top:1098px;height:152px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;font-size:58px;line-height:70px;text-wrap:balance}
.lab{left:50%;transform:translateX(-50%);top:296px;height:90px;border-radius:18px;background:#011C43;color:#F6C64C;font-weight:700;font-size:54px;line-height:92px;padding:0 34px;white-space:nowrap}
.lap{left:90px;width:900px;background:#fff;border:20px solid #1d232d;border-radius:34px 34px 10px 10px;overflow:hidden}
.base{left:36px;width:1008px;height:26px;background:#B9C1CC;border-radius:4px 4px 26px 26px}
.r{position:absolute;left:92px;width:676px;display:flex;justify-content:space-between;font-weight:500;font-size:42px;line-height:56px;white-space:nowrap}
.b{font-weight:700}.fix{color:#0A7A43;font-weight:700}
.cm{position:absolute;left:92px;height:62px;border-radius:14px;background:#F6C64C;font-weight:600;font-size:33px;line-height:63px;padding:0 20px;white-space:nowrap;transform-origin:left top}
.cm.ok{background:#CFEBDA;color:#0A6237}
.big{left:192px;width:696px;top:430px;height:640px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;font-size:86px;line-height:106px;text-wrap:balance}
.q>div{background:#011C43;color:#fff;border-radius:44px;padding:52px 34px;font-size:64px;line-height:88px;white-space:pre}
.it{position:absolute;left:192px;width:696px;height:112px;border-radius:20px;background:#fff;display:flex;align-items:center;gap:24px;padding:0 28px;font-weight:600;font-size:42px;white-space:nowrap;box-shadow:0 4px 14px #011c4318}
.bx{width:52px;height:52px;border:5px solid #011C43;border-radius:12px;position:relative;flex:none}
.bx svg{position:absolute;left:-2px;top:-8px}
</style><body>
<div class=s id=s1><div class="a lap" id=L1 style="top:330px;height:700px"><div id=inbox style="position:absolute;inset:0;background:#DCE4EE"><div id=msg style="position:absolute;left:72px;top:190px;width:716px;height:270px;background:#fff;border-radius:28px;padding:36px 40px;box-shadow:0 14px 40px #011c4330"><div style="font-size:34px;font-weight:600;color:#44546c">New message</div><div style="font-size:52px;font-weight:700;line-height:66px;margin-top:14px">Here's the customer proposal.</div></div></div><div id=P1 style="position:absolute;inset:0;background:#fff"></div>
<svg id=cur style="position:absolute;width:70px;height:80px" viewBox="0 0 70 80"><path d="M6 4L6 60L21 46L31 70L42 65L32 42L52 42Z" fill="#011C43" stroke="#fff" stroke-width=5 /></svg></div><div class="a base" style="top:1030px"></div></div>
<div class=s id=s2><div class=a id=pl style="left:0;top:0;height:1920px;background:#CFE3F6"></div><div class=a id=pr style="right:0;top:0;height:1920px;background:#FBE3A3"></div><div class=a id=dv style="top:0;width:14px;height:1920px;background:#011C43"></div>
<svg class=a style="left:0;top:790px" width=1080 height=120><path id=rope d="" stroke="#8A6A3C" stroke-width=22 fill=none /><path id=rope2 d="" stroke="#C9A567" stroke-width=10 stroke-dasharray="16 14" fill=none /></svg><div class=a id=knot style="top:806px;width:88px;height:88px;border-radius:50%;background:#011C43;border:10px solid #F6C64C"></div>
<div class=a id=tl style="top:500px;text-align:center;font-weight:700;line-height:1.18;white-space:nowrap">Explain<br>it now?</div><div class=a id=tr style="top:500px;text-align:center;font-weight:700;line-height:1.18;white-space:nowrap">Do it<br>myself?</div></div>
<div class=s id=s3><div class="a lab">FEELING DECIDES</div><div id=s3a><div class="a lap" style="top:416px;height:620px"><div id=P3></div></div><div class="a base" style="top:1036px"></div></div><div id=s3b><div class=a style="left:192px;top:424px;font-weight:700;font-size:54px">To-do list</div><div id=its></div></div></div>
<div class=s id=s4><div class="a big" id=big></div></div>
<div class=s id=s5><div class="a lab">YOU DECIDE</div><div class="a lap" style="top:416px;height:640px"><div id=P5></div><div id=toast style="position:absolute;left:62px;width:736px;height:80px;border-radius:20px;background:#011C43;color:#fff;font-weight:700;font-size:43px;line-height:82px;text-align:center;white-space:nowrap">Here's the fixed proposal.</div></div><div class="a base" style="top:1056px"></div></div>
<div class=a id=cap></div>
<script>
const C=__C__,L=__L__,Tm=__T__;const $=i=>document.getElementById(i);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),E=x=>1-Math.pow(1-cl(x),3),p=(t,a,d)=>E((t-a)/d);
const type=(s,t,a,d)=>s.slice(0,Math.ceil(cl((t-a)/d)*s.length));
const el=(x,y,w,h,k)=>{const n=2*Math.PI*Math.max(w,h);return `<svg style="position:absolute;left:0;top:0;overflow:visible" width=860 height=660><path d="M${x+w*.12},${y+h*.16} C${x+w*.45},${y-h*.16} ${x+w*1.05},${y-h*.02} ${x+w},${y+h*.55} C${x+w*.95},${y+h*1.12} ${x+w*.1},${y+h*1.12} ${x},${y+h*.55} C${x-w*.02},${y+h*.15} ${x+w*.2},${y} ${x+w*.42},${y-h*.02}" pathLength=100 stroke="#E3231B" stroke-width=9 fill=none stroke-linecap=round stroke-dasharray="${100*k} 200" opacity="${k>0?1:0}"/></svg>`};
function prop(y,nm,tot,dt){return `<div class="r b" style="top:${y[0]}px;font-size:46px">Customer Proposal</div><div class=r style="top:${y[1]}px"><span>Dear ${nm},</span></div><div class=r style="top:${y[2]}px"><span>Website design</span><span>$4,000</span></div><div class=r style="top:${y[3]}px"><span>Monthly support</span><span>$1,500</span></div><div style="position:absolute;left:92px;width:676px;top:${y[4]-6}px;height:4px;background:#011C43"></div><div class="r b" style="top:${y[4]}px"><span>Total:</span><span>${tot}</span></div><div class=r style="top:${y[5]}px"><span>Start date: ${dt}</span></div>`}
const bl='<span style="display:inline-block;width:250px;border-bottom:4px solid #011C43;height:44px;vertical-align:bottom"></span>';
const f=s=>`<span class=fix>${s}</span>`;
const Y1=[50,150,250,326,410,526],Y3=[36,124,212,284,360,460],Y5=[8,68,206,256,314,450];
function render(t){for(const i of[1,2,3,4,5])$('s'+i).style.display='none';
 const c=C.find(c=>t>=c[0]&&t<c[1]);$('cap').innerHTML='<span></span>';const sp=$('cap').firstChild;sp.textContent=c?c[2]:'';sp.style.cssText=c&&t>=Tm[43]&&t<Tm[83]?'background:#fff;border-radius:24px;padding:2px 30px':'';
 if(t<Tm[43]){$('s1').style.display='block';const o=p(t,8.5,.25);
  $('msg').style.transform=`translateY(${(1-p(t,6.5,.3))*60}px)`;
  $('P1').style.opacity=o;$('P1').innerHTML=prop(Y1,'[Customer Name]','$6,500',bl)+el(200,136,418,84,p(t,9.35,.25))+el(600,400,190,76,p(t,9.65,.25))+el(322,512,262,84,p(t,9.95,.25));
  const m=p(t,7.4,.8);$('cur').style.left=(760-230*m)+'px';$('cur').style.top=(560-200*m)+'px';$('cur').style.opacity=1-o;$('cur').style.transform=`scale(${t>8.32&&t<8.45?.8:1})`}
 else if(t<Tm[83]){$('s2').style.display='block';const i=p(t,Tm[43],.35);
  const b=t<Tm[45]?0:t<Tm[52]?Math.sin((t-Tm[45])*5.2)*.8:t<Tm[69]?.85*p(t,Tm[52],.6):.85-1.75*p(t,Tm[69],.9);
  const j=t<Tm[45]?0:18*Math.sin(t*13)+9*Math.sin(t*21);const x=540+105*b+j;
  $('pl').style.width=x*i+'px';$('pr').style.width=(1080-x)*i+'px';$('dv').style.left=x-7+'px';$('dv').style.opacity=i;$('knot').style.left=x-44+'px';$('knot').style.opacity=i;
  const wob=6*Math.sin(t*30);const d=`M${-40},${60} Q${x/2},${60+wob} ${x},60 T1120,60`;$('rope').setAttribute('d',d);$('rope2').setAttribute('d',d);$('rope').style.opacity=$('rope2').style.opacity=i;
  const wl=x-14-192,wr=888-x-14;for(const[n,cx,wd]of[['tl',192+wl/2,wl],['tr',888-wr/2,wr]]){const e=$(n),fs=Math.min(92,wd/(n=='tl'?4.0:4.05)); e.style.fontSize=fs+'px';e.style.left=cx-300+'px';e.style.width='600px';e.style.top=(620-fs*1.18)+'px';e.style.opacity=i}}
 else if(t<Tm[96]){$('s3').style.display='block';const a=t<Tm[88];$('s3a').style.display=a?'block':'none';$('s3b').style.display=a?'none':'block';
  if(a){const n=t<20.2?'[Customer Name]':f(type('Dana',t,20.2,.22)),q=t<20.52?'$6,500':f(type('$5,500',t,20.52,.22)),d=t<20.84?bl:f(type('January 11',t,20.84,.25));
   $('P3').innerHTML=prop(Y3,n,q,d)}
  else{const N=[['Pay the invoices',22.25],['Call Dana back',21.85],['Answer emails',21.5]];let h='',y=516;let ex=516;
   for(const[s,a]of N){const k=p(t,a,.22);if(t<a)continue;h+=`<div class=it style="top:${y-(1-k)*50}px;opacity:${k}"><div class=bx>${t>a+.2?'<svg width=60 height=60><path d="M12 32L25 46L52 12" stroke="#0A7A43" stroke-width=9 fill=none stroke-linecap=round /></svg>':''}</div>${s}</div>`;y+=132*k;}
   h+=`<div class=it style="top:${y}px;background:#F6C64C"><div class=bx style="background:#fff"></div>Explain it to them later</div>`;$('its').innerHTML=h}}
 else if(t<Tm[138]){$('s4').style.display='block';const l=L.find(l=>t>=l[0]&&t<l[1])||L[L.length-1];const k=p(t,l[0],.18);$('big').className='a big'+(l[3]?' q':'');$('big').innerHTML='<div></div>';$('big').firstChild.textContent=l[2];$('big').firstChild.style.transform=`scale(${.94+.06*k})`;}
 else{$('s5').style.display='block';const g=[35.45,35.8,36.15],z=[33.95,34.4,34.8],txt=["Add the customer's name.","Check the total. It should be $5,500.","Add a start date."],cy=[126,374,510];
  let h=prop(Y5,t<g[0]?'[Customer Name]':f('Dana'),t<g[1]?'$6,500':f('$5,500'),t<g[2]?bl:f('January 11'));
  for(let i=0;i<3;i++){const k=p(t,z[i],.2);if(t<z[i]||(i==2&&t>36.6))continue;h+=`<div class="cm${t>=g[i]?' ok':''}" style="top:${cy[i]}px;transform:scale(${.7+.3*k});opacity:${k}">${t>=g[i]?'✓ Fixed':txt[i]}</div>`}
  $('P5').innerHTML=h;const k=p(t,36.6,.3);$('toast').style.top=620-108*k+'px'}
}
</script>'''
Tm={i:T(i) for i in (43,45,52,69,83,88,96,138)}
open('page.html','w').write(html.replace('__C__',json.dumps(C)).replace('__L__',json.dumps(L)).replace('__T__',json.dumps(Tm)))
