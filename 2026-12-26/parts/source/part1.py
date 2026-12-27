from comp import *;from ink import *
w=json.load(open('w.json'));V,G=white('av1.mp4');END=8.7333;hk=w[16]['start']-.04
Z=78;X=215
def B(t,x,y,z,s,u=.3,c=INK,an='start',e=None):
  q=T(t,x,y,z,s,u,c,'H',an,e);q['a'].update({'stroke':c,'stroke-width':2.6,'stroke-linejoin':'round'});return q
def tick(y,s):return check(X+12,y+4,64,s,w=13,e=hk)
rows=[(310,'Finish your app',1),(455,'Sell it to customers',0),(600,'Build another one',1)]
e=[]
for y,t,k in rows:
  e+=[rect(X,y,84,84,-2,.1,r=10,e=hk),B(t,X+112,y+66,Z,-2,.1,e=hk)]
  if k:e.append(tick(y,-2))
# red circle goes round the empty box as he says "selling"
sx=w[7]['start']-.1
e.append(P("M200,470 C225,418 330,424 324,492 C318,566 196,572 186,500 C182,462 214,434 262,432",sx,.35,c='#E3231B',w=11,e=hk))
a=hk+.05;y0=316
e+=[rect(232,y0,250,410,a,.35,r=32),rect(310,y0+30,94,86,a+.35,.2,r=14),check(331,y0+50,52,a+.55,w=11),T('Finished app',357,y0+184,46,a+.7,.3),T('Customers:',357,y0+264,52,a+1.05,.3),B('0',357,y0+376,120,a+1.4,.2,c='#D3241C',an='middle'),
 rect(598,y0,250,410,a+1.95,.35,r=32),rect(676,y0+30,94,86,a+2.3,.2,r=14),P(f'M723,{y0+50} L723,{y0+98}',a+2.5,.1),P(f'M699,{y0+74} L747,{y0+74}',a+2.6,.1),T('New app',723,y0+194,62,a+2.75,.35)]+[P(f'M640,{y0+q} L{r},{y0+q-3}',a+3.15+i*.15,.15,w=7) for i,(q,r) in enumerate([(248,806),(300,770),(352,792)])]
O=[];s=16
for q in HOOK[5:]:O.append((w[s]['start']-.05,np.array(cap([x['text'] for x in w[s:q]]))));s=q
def frame(t,ink):
  g=place(V[min(int(t*25+.001),len(V)-1)],G);g[:760]=over(g[:760],ink.at(t,760));c=[o for q,o in O if q<=t]
  return over(g,c[-1]) if c else g
if __name__=='__main__':
  ink=Ink(e)
  for b in ink.boxes():
    if not(192<=b[1] and b[3]<=888 and b[2]>=280):print('SAFE?',b)
  p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -video_track_timescale 15360 p1v.mp4'.split(),stdin=subprocess.PIPE)
  for n in range(262):p.stdin.write(frame(n/30,ink).tobytes())
  p.stdin.close();p.wait();ink.close()
