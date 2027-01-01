import json,subprocess,re,numpy as np,wave
R='/tmp/claude-tool-results/a3178b60-b6a0-5465-b2fd-86ff68e1ddfe/'
def lufs(f):return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
def rd(f):w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)
def wr(f,x):
  w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes(x.clip(-32767,32767).astype(np.int16).tobytes())
T=lufs('/home/claude/bd/v1.wav')
def new(n,f):
  subprocess.run(['python3','dl.py',n+'.mp3',R+f],check=True)
  subprocess.run(f'ffmpeg -v error -y -i {n}.mp3 -af atempo=1.06,volume={T-lufs(n+".mp3")}dB,alimiter=limit=0.84:level=false -ar 48000 -ac 1 {n}.wav',shell=True,check=True)
  W=[dict(text=x['text'],start=x['start']/1.06,end=x['end']/1.06) for x in json.load(open(R+f))['media'][0]['words'] if x['type']=='word']
  return rd(n+'.wav'),W
def fade(x):
  k=480;x=x.copy();r=np.linspace(0,1,k);x[:k]*=r;x[-k:]*=r[::-1];return x
s=lambda t:int(round(t*48000))
# Day 1
v=rd('/home/claude/bd/v1.wav');w=json.load(open('/home/claude/bd/w.json'));n,N=new('n1','toolu_01ScCXQv224LX1krzXCnyAro-bfa91c31.txt')
it=next(i for i,x in enumerate(N) if x['text'].strip('".')=='It')
print([x['text'] for x in N[:it]][-4:],N[it-1]['end'],N[it]['start'],'old',w[30]['end'],w[31]['start'],w[72]['end'],w[73]['start'])
c0=(w[30]['end']+w[31]['start'])/2;c1=w[73]['start']-.1
a=max(0,N[0]['start']-(w[31]['start']-c0));b=min((N[it-1]['end']+N[it]['start'])/2,N[it-1]['end']+.35)
seg=n[s(a):s(b)];wr('v1b.wav',np.concatenate([fade(v[:s(c0)]),fade(seg),fade(v[s(c1):])]))
d=c0+(b-a)-c1
W=w[:31]+[dict(x,start=x['start']-a+c0,end=x['end']-a+c0) for x in N[:it]]+[dict(x,start=x['start']+d,end=x['end']+d) for x in w[73:]]
json.dump(dict(w=W,d=d),open('w1b.json','w'));print('shift',d,len(w),len(W),len(rd('v1b.wav'))/48000)
# Day 2
o=rd('d2.wav');O=json.load(open('d2.json'));n,N=new('n2','toolu_01PbUurZhqh1WN4VTxqw8eGa-f8592697.txt')
c0=(O[328]['end']+O[329]['start'])/2;a=max(0,N[0]['start']-(O[329]['start']-c0))
wr('d2.new.wav',np.concatenate([fade(o[:s(c0)]),fade(n[s(a):])]))
W=O[:329]+[dict(x,start=x['start']-a+c0,end=x['end']-a+c0) for x in N];json.dump(W,open('d2.new.json','w'))
print(O[329]['text'],c0,' '.join(f"{i}:{x['text']}@{x['start']:.1f}" for i,x in enumerate(W) if i>326),W[-1]['end'])
