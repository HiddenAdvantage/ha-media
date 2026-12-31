import json,sys,subprocess,re
sys.path.insert(0,'/home/claude/ha-media/2026-12-26/parts/source')
import importlib.util as u
s=u.spec_from_file_location('a','/home/claude/ha-media/2026-12-26/parts/source/al.py');a=u.module_from_spec(s);s.loader.exec_module(a)
def lufs(f):
  e=subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
T=lufs('/home/claude/bd/v1.wav')
R='/tmp/claude-tool-results/a3178b60-b6a0-5465-b2fd-86ff68e1ddfe/'
F=dict(d1='toolu_01CF5gUCoxdAUzxytd82KqgB-fae860d6',d2='toolu_01HHeouJS2yH8nLCgPFx8Mk5-18ebe251',d3='toolu_0172KwJUVQrkbsS863rdWbXu-fa59c0c0')
for d in F:
  g=T-lufs(d+'.mp3')
  subprocess.run(f'ffmpeg -v error -y -i {d}.mp3 -af silenceremove=start_periods=1:start_threshold=-45dB,atempo=1.06,volume={g}dB,alimiter=limit=0.84:level=false -ar 48000 -ac 1 {d}.wav',shell=True,check=True)
  P=json.load(open(R+F[d]+'.txt'))['media'][0]['prompt']
  paras=[p for p in P.replace('self-differentiation','self differentiation').split('\n\n')];S=' '.join(paras).split()
  r=a.align(d+'.wav',S);i=0;out=[]
  for k,p in enumerate(paras):
    n=len(p.split());
    for q in range(i,i+n):r[q]['p']=k
    i+=n
  json.dump(r,open(d+'.json','w'));print('##',d,round(g,1),len(r),r[-1]['end'])
  print(' '.join(f"{i}:{x['text']}@{x['start']:.1f}" for i,x in enumerate(r)))
  gaps=[(round(y['start']-x['end'],2),x['text']) for x,y in zip(r,r[1:]) if y['start']-x['end']>.9];print('gaps',gaps)
