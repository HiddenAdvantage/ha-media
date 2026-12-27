import json,sys,subprocess,re
from pocketsphinx import Decoder
def align(wav,words):
  pcm=subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
  d=Decoder(lm=None,loglevel='FATAL')
  t=[]
  M={'10':'ten','100':'hundred',"no's":'nose'}
  for w in words:
    x=re.sub(r"^['\"]+|['\".,?!]+$",'',w.lower()) if w.lower().strip('.,')!="no's" else "no's"
    x=M.get(x,x);t.append(x)
    if d.lookup_word(x) is None:print('missing',x);
  for w,p in(('assessment','AH S EH S M AH N T'),):
    if d.lookup_word(w) is None:d.add_word(w,p,True)
  d.set_align_text(' '.join(t));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
  s=[(re.sub(r'\(\d+\)','',g.word),g.start_frame/100,(g.end_frame+1)/100) for g in d.seg() if not g.word.startswith('<') and g.word!='sil' and not g.word.startswith('[')]
  assert len(s)==len(words),(len(s),len(words));return [{'text':w,'start':a,'end':b} for w,(_,a,b) in zip(words,s)]
S="""You finished your app. But instead of selling it to customers, you started building another one. Building another app feels more comfortable than finding out if anybody wants to buy the one you already have. The gurus will tell you to message 100 people you already know and ask who needs your app. But you're dreading the no. So today, your goal is to get 10 no's. Every no gets you closer to done. Once you have 10, you're finished for the day. Tomorrow, go get 10 more. When somebody says no, ask, 'What do you use now?' Then sort the answer. 'Nobody's going to pay for that' is an opinion. 'I already pay somebody to do that' is a fact. A fact is something that already happened. An opinion is a guess. Afterward, you'll want to take it personally. Cross out the opinions. They don't get to change your idea. Then research the facts. If the same one keeps coming up, that's what you might need to tweak. Get unstuck. Start growing your business today by taking our free Fear Factor Assessment. It shows you which hidden fear is hurting your business the most.""".split()
if __name__=='__main__':
  import statistics as st
  w=json.load(open('../demo21/w.json'))
  try:
    r=align('../demo21/voice.wav',[x['text'] for x in w]);e=[a['start']-b['start'] for a,b in zip(r,w)];print('check vs known: median',st.median(e),'max',max(map(abs,e)))
  except Exception as x:print('check err',x)
  r=align('v0.wav',S);json.dump(r,open('w.json','w'));print(' '.join(f"{i}:{x['text']}@{x['start']:.2f}" for i,x in enumerate(r)))
