import json,sys,io;from playwright.sync_api import sync_playwright as P;from PIL import Image
pl=json.load(open('plan.json'));d=sys.argv[1];end=pl[d]['end'];N=int(sys.argv[2]);ts=eval(sys.argv[3]) if len(sys.argv)>3 else [end*(i+.5)/N for i in range(N)]
with P() as p:
  g=p.chromium.launch().new_page(viewport={'width':1920,'height':1080});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(f'file:///home/claude/bdc/{d}.html');g.wait_for_timeout(700);c=4;o=Image.new('RGB',(c*560,-(-len(ts)//c)*315))
  for i,t in enumerate(ts):g.evaluate(f'R({t})');o.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((556,313)),((i%c)*560,(i//c)*315))
  o.save(f's_{d}.jpg',quality=88);print(er[:3],[round(t,1) for t in ts])
