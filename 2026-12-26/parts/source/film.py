import subprocess
from playwright.sync_api import sync_playwright as S
A,B=195,1153
p=subprocess.Popen('ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -vf format=yuv420p -c:v libx264 -crf 16 -preset veryfast -r 30 -video_track_timescale 15360 m_tmp.mp4'.split(),stdin=subprocess.PIPE)
with S() as q:
  b=q.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file:///home/claude/work/demo21/page.html');g.evaluate('document.fonts.ready')
  for n in range(A,B):
    g.evaluate(f'render({n/30+.001})');p.stdin.write(g.screenshot(type='jpeg',quality=95))
  b.close()
p.stdin.close();assert p.wait()==0
