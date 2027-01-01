import sys,json;from playwright.sync_api import sync_playwright as P;import os
d,k,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs('fr_'+d,exist_ok=True);PL=json.load(open('plan.json'));N=int(PL[d]['end']*25) if d in PL else int(json.load(open('T1.json'))['end']*25)
with P() as p:
  g=p.chromium.launch().new_page(viewport={'width':1920,'height':1080});g.goto(f'file:///home/claude/bdc/{"p1" if d=="d1a" else d}.html');g.wait_for_timeout(700)
  for f in range(k,N,n):
    if os.path.exists(f'fr_{d}/{f:05d}.jpg'):continue
    g.evaluate(f'R({f/25+.0001})');g.screenshot(path=f'fr_{d}/t{k}.jpg',type='jpeg',quality=95);os.rename(f'fr_{d}/t{k}.jpg',f'fr_{d}/{f:05d}.jpg')
