import pypdf,re
from pypdf.generic import StreamObject,NameObject,TextStringObject
from reportlab.pdfbase.pdfmetrics import stringWidth
def esc(s):
  return ''.join(c if c in '' or 32<=ord(c)<127 else '\\%03o'%c.encode('cp1252')[0] for c in s.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')).encode()
E={('d1',0):[("Set up your Catch Log from the attached file (steps on the last","Set up your Catch Log on your phone today (steps on the last")],
('d1',5):[("Use the Catch Log attached to this lesson. Pick one option. Use one, not both.","Use the Catch Log on the Day 1 course page. Pick one option. Use one, not both."),("Open the attached ","Open the "),(" text file."," on the Day 1 course page."),("Save the attached ","Save the "),("Typing inside the lesson page may not save.","Typing in your web browser may not save.")],
('d2',1):[("The tight throat. The held breath. The stomach drop. That's your signal that the moment is here.","The guilt. The anxiety. Wanting them to stop being upset with you. Name it: “There it is.”"),
("That's your brain ringing the same alarm","That's the same feeling from Day 1, trying"),("from Day 1. Feeling bad doesn't mean you did something wrong. It means the alarm went off.","to make it stop. It doesn't mean you did something wrong. Your survival instincts just kicked in.")],
('d2',3):[("Notice where you feel it in your body: throat, breath, stomach, or somewhere else.","Notice what you feel: guilt, anxiety, or wanting them to stop being upset with you. Name it.")],
('d3',0):[("Illustration only: 3 a week × 52 = 156 a year.","Say it's 3 a week. 3 × 52 = 156 a year."),("Illustration only: $1,500 × 12 times = $18,000 a year.","Say it's $1,500 once a month. $1,500 × 12 = $18,000 a year.")],
('d3',1):[("Every time you hold, you're teaching your","Every time you hold, you're showing"),("body that it's safe. Over the next several months, many people find their backing down patterns","yourself that you can feel uncomfortable and still make the right decision. In 30 days, take the"),("get easier to spot.","Fear Factor Assessment again and see if your Backing Down score has changed.")]}
for i in range(10):E[('log',i)]=[("Where I felt it (throat, breath, stomach, other):","What I felt (guilt, anxiety, other):")]
for i in (0,1):E[('log',i)].append(("Where did your body react?","What feeling came up when they pushed back?"))
E[('log',0)].append(("Editing inside the lesson page may not save","Typing in your web browser may not save"))
OUT=dict(d1='Backing-Down-Day-1-Worksheet',d2='Backing-Down-Day-2-Worksheet',d3='Backing-Down-Day-3-Worksheet',log='Backing-Down-Catch-Log')
for n in OUT:
  w=pypdf.PdfWriter(clone_from=n+'.pdf')
  for i,p in enumerate(w.pages):
    if (n,i) not in E:continue
    d=p.get_contents().get_data()
    for a,b in E[(n,i)]:
      c=0
      for q in (a,a.replace("'","’"),a.replace("'","‘")):
        for enc in (esc(q),q.encode('cp1252')):
          if not c and d.count(enc):
            c=d.count(enc);nb=b.replace("'","’") if "’" in q else b;d=d.replace(enc,esc(nb))
      if c!=1:print('!!',n,i,c,a[:50])
    s=StreamObject();s._data=d;p[NameObject('/Contents')]=w._add_object(s.flate_encode())
    for an in p.get('/Annots') or []:
      an=an.get_object()
      for k in('/TU',):
        if k in an and 'felt' in an[k]:an[NameObject(k)]=TextStringObject('What I felt')
  w.write(f'out/{OUT[n]}.pdf')
t=open('log.txt').read()
for a,b in (("Where I felt it (throat, breath, stomach, other):","What I felt (guilt, anxiety, other):"),):
  assert a in t;t=t.replace(a,b)
open('out/Backing-Down-Catch-Log-Notes-Template.txt','w').write(t)
import pypdfium2 as P
from PIL import Image
L=[(0,'d1',0),(1,'d1',5),(2,'d2',1),(3,'d2',3),(4,'d3',0),(5,'d3',1),(6,'log',0),(7,'log',2)]
o=Image.new('RGB',(4*600,2*777),'white')
for i,n,k in L:
  D=P.PdfDocument(f'out/{OUT[n]}.pdf');D.init_forms();o.paste(D[k].render(scale=600/612).to_pil().convert('RGB').resize((600,777)),((i%4)*600,(i//4)*777))
o.save('sheet2.png')
for n in OUT:
  r=pypdf.PdfReader(f'out/{OUT[n]}.pdf');x=' '.join(p.extract_text() for p in r.pages).lower();print(n,len(r.pages),len(r.get_fields() or {}),[k for k in('throat','breath','stomach','alarm','lesson','whop','illustration','attached','body') if k in x])
