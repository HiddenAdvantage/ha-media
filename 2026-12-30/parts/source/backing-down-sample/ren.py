import sys;from playwright.sync_api import sync_playwright as P
k,n=int(sys.argv[1]),int(sys.argv[2]);import os;os.makedirs('fr',exist_ok=True)
with P() as p:
  g=p.chromium.launch().new_page(viewport={'width':1920,'height':1080});g.goto('file:///home/claude/bd/p.html');g.wait_for_timeout(700)
  for f in range(k,1599,n):g.evaluate(f'R({f/25+.0001})');g.screenshot(path=f'fr/{f:05d}.jpg',type='jpeg',quality=95)
