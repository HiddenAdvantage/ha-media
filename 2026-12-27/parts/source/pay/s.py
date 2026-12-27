import al,json,re,sys
S="""Payroll is Friday. You still haven't asked them to pay you. You're under immense pressure, but you don't want to pester your customer or make them angry. So in your head, asking for the money they owe you turns into a much bigger problem than it is. Before you call, write down what you know and what you're guessing. “They owe me $4,000, and it was due on the 15th.” That's a fact. “They'll get angry if I ask.” That's a guess. On the call, only say the facts. “The $4,000 invoice was due on the 15th. When will you send the payment?” Then stop talking. If you want to apologize or say there's no rush, that's the feeling talking. Let them answer. After the call, write what they really said next to what you guessed. The next time you're scared to ask, read that first. Get unstuck. Start growing your business today by taking our free Fear Factor Assessment. It's 12 questions, and it takes about 3 minutes.""".split()
X={'$4,000':'four thousand dollars','15th':'fifteenth','12':'twelve','3':'three'}
def run(wav):
  sp=[];ix=[]
  for i,w in enumerate(S):
    k=w.strip('“”.,?!')
    q=(X.get(k,k)).split()
    if k=='$4,000' and S[i+1]=='invoice':q=['four','thousand','dollar']
    sp+=q;ix+=[i]*len(q)
  r=al.align(wav,sp);o=[]
  for i,w in enumerate(S):
    z=[r[j] for j in range(len(r)) if ix[j]==i];o.append({'text':w,'start':z[0]['start'],'end':z[-1]['end']})
  return o
if __name__=='__main__':
  w=run('v0.wav');json.dump(w,open('w.json','w'));print(' '.join(f"{i}:{x['text']}@{x['start']:.2f}" for i,x in enumerate(w)));print(w[-1])
