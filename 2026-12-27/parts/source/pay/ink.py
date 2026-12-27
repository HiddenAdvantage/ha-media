# hand-drawn whiteboard layer: strokes and handwriting that draw on over time
import base64,json,random
from playwright.sync_api import sync_playwright
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
D='fonts/package/files/'
HEAD=f'''<meta charset=utf8><style>@font-face{{font-family:H;src:url(data:font/woff2;base64,{b(D+"patrick-hand-latin-400-normal.woff2")})}}@font-face{{font-family:M;src:url(data:font/woff2;base64,{b(D+"permanent-marker-latin-400-normal.woff2")})}}body{{margin:0;background:transparent}}svg{{position:absolute;left:0;top:0}}</style><svg width=1080 height=1920 id=S></svg><script>
let E=[];function load(e){{E=e;S.innerHTML='';e.forEach((x,i)=>{{const n=document.createElementNS('http://www.w3.org/2000/svg',x.d?'path':'text');for(const k in x.a)n.setAttribute(k,x.a[k]);
 if(x.d){{n.setAttribute('d',x.d);n.setAttribute('pathLength',100);n.setAttribute('fill',x.fill||'none');}}else{{n.textContent=x.t;const c=document.createElementNS('http://www.w3.org/2000/svg','clipPath');c.id='c'+i;c.innerHTML='<rect/>';S.appendChild(c);n.setAttribute('clip-path','url(#c'+i+')')}}S.appendChild(n);x.n=n;if(!x.d){{const q=n.getBBox();x.q=q}}}})}}
function R(t){{E.forEach((x,i)=>{{let k=Math.max(0,Math.min(1,(t-x.s)/x.u));const on=t>=x.s&&(!x.e||t<x.e);x.n.style.display=on?'':'none';if(!on)return;if(x.m){{const q=1-Math.pow(1-Math.min(1,(t-x.s)/.35),3);x.n.setAttribute('transform','translate(0,'+(-x.m*(1-q))+')');k=1}}
 if(x.z){{const z=x.z,q0=Math.max(0,Math.min(1,(t-z[0])/(z[1]-z[0]))),q=q0*q0*(3-2*q0),g=z[4]+(z[5]-z[4])*q;x.n.setAttribute('transform',`translate(${{z[2]}},${{z[3]}}) scale(${{g}}) translate(${{-z[2]}},${{-z[3]}})`)}}
 if(x.d&&!x.fill){{x.n.setAttribute('stroke-dasharray',(100*k)+' 200')}}else if(!x.d){{const q=x.q,r=document.querySelector('#c'+i+' rect');r.setAttribute('x',q.x-6);r.setAttribute('y',q.y-10);r.setAttribute('height',q.height+20);r.setAttribute('width',(q.width+12)*k)}}}})}}
function box(){{return E.filter(x=>!x.d).map(x=>[x.t,x.q.x,x.q.y,x.q.x+x.q.width,x.q.y+x.q.height])}}</script>'''
INK='#15181d'
def P(d,s,u=.25,c=INK,w=7,e=None):return dict(d=d,s=s,u=u,e=e,a={'stroke':c,'stroke-width':w,'stroke-linecap':'round','stroke-linejoin':'round'})
def T(t,x,y,z,s,u=.3,c=INK,f='H',an='middle',e=None):return dict(t=t,s=s,u=u,e=e,a={'x':x,'y':y,'font-size':z,'font-family':f,'fill':c,'text-anchor':an})
def rect(x,y,w,h,s,u=.3,r=18,j=3,seed=0,**k):
  q=random.Random(seed or int(x*7+y));g=lambda:q.uniform(-j,j)
  return P(f"M{x+r+g()},{y+g()} L{x+w-r+g()},{y+g()} Q{x+w},{y} {x+w+g()},{y+r} L{x+w+g()},{y+h-r} Q{x+w},{y+h} {x+w-r},{y+h+g()} L{x+r},{y+h+g()} Q{x},{y+h} {x+g()},{y+h-r} L{x+g()},{y+r} Q{x},{y} {x+r+8},{y+g()-2}",s,u,**k)
def check(x,y,z,s,c='#0A7A43',w=9,**k):return P(f"M{x},{y+z*.5} L{x+z*.36},{y+z*.86} L{x+z},{y}",s,.15,c=c,w=w,**k)
class Ink:
  def __init__(s,els):
    s.p=sync_playwright().start();s.b=s.p.chromium.launch();s.g=s.b.new_page(viewport={'width':1080,'height':1920});s.g.set_content(HEAD);s.g.evaluate('Promise.all([document.fonts.load("40px H"),document.fonts.load("40px M")])');s.g.evaluate('e=>load(e)',els)
  def boxes(s):return s.g.evaluate('box()')
  def at(s,t,h=1920):
    import io,numpy as np;from PIL import Image
    s.g.evaluate(f'R({t})');return np.array(Image.open(io.BytesIO(s.g.screenshot(type='png',omit_background=True,clip={'x':0,'y':0,'width':1080,'height':h}))).convert('RGBA'))
  def close(s):s.b.close();s.p.stop()
