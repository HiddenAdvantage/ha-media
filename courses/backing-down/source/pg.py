import json,base64,re,sys
exec(open('/home/claude/bd/page.py').read().split("days=['MON'")[0].split("logo=")[1].split("T=dict")[0].join(["b=lambda p:base64.b64encode(open(p,'rb').read()).decode()\nlogo=",""]))
src=open('/home/claude/bd/page.py').read()
exec(src[src.index('def man('):src.index("days=['MON'")])
PAD=.35
W={d:json.load(open(d+'.json')) for d in('d1','d2','d3')}
im=lambda f:'data:image/jpeg;base64,'+b(f)
SAP='radial-gradient(1300px 1000px at 76% 45%,#2F66B0,#154384 55%,#0A2B5E)';NAV='radial-gradient(1300px 1000px at 78% 50%,#0A3472,#011C43 65%)';IV='linear-gradient(120deg,#F4EDDF,#FDFBF6)';GR='linear-gradient(180deg,#E4E8EF,#F4F6F9)';NC='radial-gradient(1300px 900px at 50% 40%,#0A3472,#011C43 75%)'
RC='<div class=a style="left:1080px;top:140px;width:960px;height:960px;border-radius:50%;background:radial-gradient(circle,#7FA9DE,#4A80C6 70%);opacity:.75"></div>'
RCN='<div class=a style="left:1060px;top:70px;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(circle,#3A6DB3,#164A91 70%)"></div>'
LC='<div class=a style="left:-130px;top:140px;width:1000px;height:1000px;border-radius:50%;background:#E4D8C0"></div>'
FL='<div class=a style="left:0;top:880px;width:1920px;height:200px;background:#D3D9E3"></div>'
DK='<rect x=0 y=1000 width=1920 height=80 fill="#A9B4C4"/>'
def el(h,x,y,w=None,i=0,o=999,k='up',cls='',st='',hh=None):
  return f'<div class="a e {cls}" data-i="{i:.3f}" data-o="{o:.3f}" data-k="{k}" style="left:{x}px;top:{y}px;'+(f'width:{w}px;' if w else 'white-space:nowrap;')+(f'height:{hh}px;' if hh else '')+st+f'">{h}</div>'
fs=lambda n,l=None,c=None:f'font-size:{n}px;line-height:{l or round(n*1.16)}px;'+(f'color:{c};' if c else '')
CK=lambda s,c='#0A7A43':f'<svg width={s} height={s} viewBox="0 0 24 24"><circle cx=12 cy=12 r=12 fill="{c}"/><path d="M6.500 12.500l4 4 7.500-8.500" stroke="#fff" stroke-width=3 fill=none stroke-linecap=round stroke-linejoin=round /></svg>'
XX=lambda s:f'<svg width={s} height={s} viewBox="0 0 24 24"><circle cx=12 cy=12 r=12 fill="#8a94a6"/><path d="M7.500 7.500l9 9M16.500 7.500l-9 9" stroke="#fff" stroke-width=3 stroke-linecap=round /></svg>'
def step(n,t,x,y,w,i,o=999,h=130,f=46,done=0):
  return el(f'<div class=a style="left:26px;top:{(h-76)//2}px;width:76px;height:76px;border-radius:50%;background:#F6C64C;text-align:center;font-size:44px;line-height:76px">{n}</div><div style="margin-left:128px;height:{h}px;display:flex;align-items:center;{fs(f)}">{t}</div>',x,y,w,i,o,cls='card',st='padding-right:24px;')
def phone(x,y,rows,i=0,o=999,w=620):
  r=''.join(f'<div style="font-size:27px;line-height:32px;margin-top:22px;color:#003882">{l}</div><div class=fld id="{id}" style="background:#FFF7E3;border:3px solid #F6C64C;border-radius:14px;height:{hh}px;margin-top:8px;padding:10px 18px;font-size:33px;line-height:40px;font-weight:700;position:relative;white-space:pre-wrap"></div>' for l,id,hh in rows)
  return el(f'<div style="background:#fff;border-radius:52px;height:100%;overflow:hidden"><div style="background:#011C43;color:#fff;font-size:38px;line-height:96px;text-align:center">Catch Log</div><div style="padding:6px 34px"><div style="background:#003882;color:#fff;border-radius:10px;font-size:26px;line-height:52px;padding-left:20px;margin-top:18px">Backing Down Moment</div>{r}</div></div>',x,y,w,i,o,hh=960,st='background:#1d2433;border-radius:70px;padding:18px;box-shadow:0 26px 60px rgba(1,28,67,.3);')
def build(day):
  S=lambda i:round(W[day][i]['start']-.05+PAD,3)
  sc=[];X=dict(F={},type=[],cnt=[],strike=[],ring=[])  # scenes: (start,bg,html)
  cal=lambda i,o=999,mon=1:''.join(el(d,300+j*212+(56 if j==5 else 0),70,196,i+j*.05,o,'pop','c',f'height:150px;border-radius:24px;background:{"#F6C64C" if j==4 else "#fff"};font-size:46px;line-height:150px;box-shadow:0 10px 24px rgba(1,28,67,.14);') for j,d in enumerate(['MON','TUE','WED','THU','FRI','<div style="line-height:54px;padding-top:21px">NEXT<br>WED</div>']))+el('Job due',300+4*212-22,236,240,i+.3,o,'pop','c red','height:88px;border-radius:20px;font-size:46px;line-height:88px;')
  if day=='d1':
    a=0
    h=FL+f'<svg class=a width=1920 height=1080 style="left:0;top:0">{man("me",400,430,1.7,"#F0BE98",H1,"#1d3a6e",0,B1)}{DK}</svg>'
    o=S(33)-.1
    h+=el('Here’s how to catch it.',820,110,None,0.2,S(5)-.1,st=fs(76,88))
    h+=el('After they push back,<br>what do you feel?',820,110,None,S(5),o,st=fs(76,88))
    h+=el('Anxiety',820,350,None,S(18),o,'pop','bub red',fs(80,90))+el('Guilt',1260,350,None,S(21),o,'pop','bub red',fs(80,90))
    h+=el('“I want them to stop<br>being upset with me.”',820,560,None,S(23),o,'pop','bub red',fs(72,84))
    h+=el('Name it.',820,130,None,S(36)-.1,st=fs(130,140))
    h+=el('“There it is.',820,350,None,S(41),k='pop',cls='bub wh',st=fs(84,96)+'border-bottom-left-radius:8px;')
    h+=el('I feel guilty, and I want<br>to change my answer.”',820,570,None,S(44),k='pop',cls='bub wh',st=fs(68,82)+'border-top-left-radius:8px;')
    X['F']['me']=[[0,'flat',0],[S(12),'wob',-7],[S(33),'flat',-3],[S(41),'talk',-3],[S(54)-.3,'flat',-3]];X['ring'].append([400,520,250,S(12),S(36)])
    sc.append((a,GR,h))
    h=el('You might still give in.',110,150,None,S(54),S(62)-.1,st=fs(112))+el('That’s fine today.',110,320,None,S(59),S(62)-.1,st=fs(112,None,'#0A7A43'))
    h+=el('You can’t change something<br>you don’t notice.',110,120,None,S(62),st=fs(104,120))
    dots=''.join(el('',110+j*212,500,170,S(70)+j*.06,k='pop',st=f'height:170px;border-radius:50%;background:#fff;box-shadow:0 10px 24px rgba(1,28,67,.14);') for j in range(8))
    h+=dots+el(CK(170,'#F6C64C').replace('stroke="#fff"','stroke="#011C43"'),110+4*212,500,None,S(75),k='pop')+el('Today, just catch one.',110,770,1700,S(75),cls='bub navy c',st=fs(84,110))
    sc.append((S(54)-.05,IV,h))
    q=S(97)-.1
    h=phone(1180,60,[('What happened','f0',108),('What I felt','f1',62),('What I actually thought before they reacted','f2',108),('What I did or said instead','f3',108)],S(77)-.1)
    h+=el('Wait for a real one.',110,130,None,S(77),q,st=fs(96))+el('Don’t dig up an old one.',110,320,None,S(82),q,st=fs(66,None,'#B81D1D'))+el('You won’t remember exactly<br>what you were thinking.',110,440,None,S(88),q,st=fs(58,70))
    h+=el('Right after it happens,<br>write down two things:',110,100,None,S(97),st=fs(70,84))
    h+=step(1,'What did you actually think?',110,330,980,S(114),h=150,f=50)+step(2,'What did you do instead?',110,520,980,S(123),h=150,f=50)
    h+=el('The gap between them is<br>what we work on in Day 2.',110,750,980,S(129),cls='bub navy',st=fs(60,74))
    X['type']+=[['f0','An employee said Friday isn’t enough time.',S(105),1.4],['f1','Guilt',S(109),.4],['f2','Friday is realistic. I need it by Friday.',S(117),1.2],['f3','I said next Wednesday’s fine.',S(125),.9]]
    sc.append((S(77)-.05,IV,h))
    q=S(187)-.1
    h=RCN+el(f'<img src="{im("w1.jpg")}" style="width:100%;display:block;border-radius:14px">',90,300,390,S(144),q,k='pop',st='box-shadow:0 20px 50px rgba(0,0,0,.45);border-radius:14px;')+el('Your Day 1 worksheet',90,150,None,S(144),q,st=fs(66,None,'#F6C64C'))
    h+=step(1,'Pick your type of business',520,300,560,S(149),q,h=150,f=42)+step(2,'Read the list and circle three',520,480,560,S(158),q,h=150,f=42)+step(3,'Set up your Catch Log',520,660,560,S(171),q,h=150,f=42)
    h+=el('Start Day 2',110,240,None,S(187),st=fs(140,150,'#fff'))+el('after you catch one,',110,450,None,S(190),st=fs(72,84,'#fff'))+el('or after 72 hours,',110,550,None,S(194),st=fs(72,84,'#fff'))+el('whichever comes first.',110,680,None,S(199),st=fs(66,80,'#F6C64C'))
    sc.append((S(143)-.05,NAV,h));av=[('d1c',S(143)-.05,999,1470,.92,1,42.9)]
  if day=='d2':
    q=S(12)-.1
    h=RC+el(f'<img src="{logo}" style="width:430px">',110,96,None,0,q)+el('Day 2',110,330,None,.1,q,st=fs(60,None,'#F6C64C'))+el('Pause<br>and Hold',104,410,None,.2,q,st=fs(165,172,'#fff')+'letter-spacing:-3px;')
    h+=el('<div style="font-size:42px;color:#5b6880">Less than 72 hours, no catch yet?</div>Stop here. Come back<br>when you catch one.',110,150,940,S(12),cls='card',st='padding:38px 50px 44px;'+fs(62,76))
    h+=el('<div style="font-size:42px;color:#5b6880">Longer than 72 hours?</div>Go to <span style="color:#B81D1D">page 4</span> and pick<br>a practice moment.',110,540,940,S(36),cls='card',st='padding:38px 50px 44px;'+fs(62,76))
    sc.append((0,SAP,h))
    h=phone(1190,60,[('What happened','f0',108),('What I felt','f1',62),('What I actually thought before they reacted','f2',108),('What I did or said instead','f3',108)],S(59)-.2,S(106)-.1)
    q=S(106)-.1
    h+=el('What did you<br>actually think?',110,120,None,S(59),q,st=fs(100,112))+el('Turn it into<br>one short sentence.',110,420,None,S(72),S(97)-.1,st=fs(72,86,'#003882'))+el('“I need it<br>by Friday.”',110,440,900,S(101),q,'pop','bub wh',fs(120,132)+'padding:44px 56px;')
    X['type']+=[['f0','An employee said Friday isn’t enough time.',S(59),.01],['f1','Guilt',S(59),.01],['f2','Friday is realistic. I need it by Friday.',S(59),.01],['f3','I said next Wednesday’s fine.',S(59),.01]];X['hl']=['f2',S(64)]
    h+=el('Your holding line',0,130,1920,S(124),cls='c',st=fs(92,None,'#003882'))
    h+=el('“I hear you, and',158,390,None,S(108),k='left',cls='bub navy',st=fs(76,104)+'border-radius:36px 0 0 36px;')+el('I need it by Friday.”',888,390,None,S(106),cls='bub wh',st=fs(76,104)+'border-radius:0 36px 36px 0;')
    h+=el(CK(90)+'<span style="margin-left:28px">You heard them.</span>',190,690,None,S(128),st='display:flex;align-items:center;'+fs(64))+el(CK(90)+'<span style="margin-left:28px">You told them where you stand.</span>',190,830,None,S(131),st='display:flex;align-items:center;'+fs(64))
    sc.append((S(59)-.05,IV,h))
    h=FL+cal(S(138)-.1)+f'<svg class=a width=1920 height=1080 style="left:0;top:0">{man("me",330,590,1.35,"#F0BE98",H1,"#1d3a6e",0,B1)}{man("em",1590,590,1.35,"#C98A5E",H2,"#A88B5C")}{DK}</svg>'
    h+=el('“That’s not<br>enough time.”',930,420,None,S(142)-.1,S(153)-.1,'pop','bub wh','border-bottom-right-radius:8px;')
    h+=el('Guilt',560,430,None,S(147),S(161)-.1,'pop','bub red',fs(72,84))+el('“There it is.”',560,610,None,S(153),S(161)-.1,'pop','bub wh',fs(66,78)+'border-top-left-radius:8px;')
    h+=el('One slow<br>breath out',1066,440,320,S(156),S(161)-.1,'breath','c','height:320px;border-radius:50%;background:#2F66B0;color:#fff;padding-top:96px;'+fs(48,60))
    h+=el('“I hear you, and<br>I need it by Friday.”',560,480,None,S(161)+.2,k='pop',cls='bub navy',st=fs(66,82)+'border-bottom-left-radius:8px;')
    X['F']['me']=[[0,'flat',0],[S(145),'wob',-7],[S(153),'talk',-3],[S(156),'flat',0],[S(161)+.2,'talk',0]];X['F']['em']=[[0,'talk',3],[S(145)-.2,'sad',3]];X['ring'].append([330,680,210,S(145),S(156)])
    sc.append((S(138)-.05,GR,h))
    q=S(211)-.1;R=['“The customer’s waiting on it...”','“And we’re already behind...”','“And I’d give you more time if I could...”']
    h=LC+el('You’re going to want<br>to explain.',900,90,None,S(170),q,st=fs(80,94))
    for j,(t,i) in enumerate(zip(R,(178,181,184))):h+=el(t,900,320+j*124,None,S(i),S(189)-.05,'pop','bub wh',fs(43,54)+'padding:24px 34px;')
    h+=el('It’s the same feeling<br>from Day 1:',900,340,None,S(189),q,st=fs(60,74,'#5b6880'))+el('“Make it stop.”',900,530,900,S(196),q,'pop','bub red',fs(80,96))+el('“Don’t be disappointed in me.”',900,740,None,S(204),q,'pop','bub red',fs(50,72))
    h+=el('Feeling bad',900,170,900,S(211),cls='bub red',st=fs(96,120))+el('doesn’t mean',900,390,None,S(213),st=fs(64))+el('You did something<br>wrong',900,500,900,S(215),cls='bub wh',st=fs(76,90))+el('Your survival instincts<br>just kicked in.',900,790,900,S(222),cls='bub navy',st=fs(62,74))
    sc.append((S(165)-.05,IV,h))
    q=S(250)-.1
    circ=lambda x,c:f'<circle cx={x} cy=430 r=290 fill="{c}"/>'
    h=f'<svg class=a width=1920 height=1080 style="left:0;top:0"><defs><clipPath id=c1><circle cx=520 cy=430 r=290 /></clipPath><clipPath id=c2><circle cx=1400 cy=430 r=290 /></clipPath></defs>{circ(520,"#E4D8C0")}{circ(1400,"#7FA9DE")}<g clip-path="url(#c1)">{man("em",520,340,1.35,"#C98A5E",H2,"#A88B5C")}</g><g clip-path="url(#c2)">{man("me",1400,340,1.35,"#F0BE98",H1,"#1d3a6e",0,B1)}</g></svg>'
    h+=el('Their reaction',220,742,600,S(227),q,cls='c',st=fs(68))+el('belongs to them',220,826,600,S(229),q,cls='c',st=fs(52,None,'#5b6880'))+el('My decision',1100,742,600,S(232),q,cls='c',st=fs(68))
    h+=el('You can care how they feel. It’s not your job to fix it.',110,920,1700,S(238),q,cls='bub navy c',st=fs(52,64)+'padding:24px;')
    h+=el('Let it be quiet for a second.',0,56,1920,S(250),S(268)-.1,cls='c',st=fs(70))
    h+=el('“I know that’s not what<br>you were hoping for.”',1000,770,820,S(268),S(277)-.1,'pop','bub wh c',fs(56,68)+'border-top-right-radius:8px;')
    h+=el('“I hear you, and<br>I need it by Friday.”',1000,770,820,S(277),k='pop',cls='bub navy c',st=fs(60,72)+'border-top-right-radius:8px;')+el('No new reasons.',220,810,600,S(284),k='pop',cls='bub red c',st=fs(56,68))
    X['F']['em2']=[[0,'sad',3]];X['F']['me2']=[[0,'flat',0],[S(268),'talk',-2],[S(277)-.3,'flat',0],[S(277),'talk',0],[S(284)-.2,'ok',0]]
    h=h.replace('id="em"','id="em2"').replace('id="me"','id="me2"')
    sc.append((S(227)-.05,GR,h))
    row=lambda t,l,y,i,g:el(f'<div style="height:150px;display:flex;align-items:center;justify-content:space-between;padding:0 50px 0 56px"><span>{t}</span><span style="display:flex;align-items:center;color:{"#0A7A43" if g else "#5b6880"};font-size:46px;white-space:nowrap;gap:24px">{l}{CK(84) if g else XX(84)}</span></div>',210,y,1500,i,cls='card',st='white-space:nowrap;'+fs(48))
    h=el('There’s one rule',0,60,1920,S(287),cls='c',st=fs(64,None,'#F6C64C'))+el('A new fact can change your answer.',0,150,1920,S(290),cls='c',st=fs(84,None,'#fff'))
    h+=row('“Two people are out sick this week.”','New fact',320,S(302),1)+row('A sigh','Not a new fact',500,S(313),0)+row('A frown','Not a new fact',680,S(316),0)+el('Only a reaction? You hold.',210,880,1500,S(320),k='pop',cls='c',st='background:#F6C64C;border-radius:34px;'+fs(78,140))
    sc.append((S(287)-.05,NC,h))
    q=S(347)-.1
    h=RC+el(f'<img src="{im("w2.jpg")}" style="width:100%;display:block;border-radius:14px">',90,300,390,S(329),q,k='pop',st='box-shadow:0 20px 50px rgba(0,0,0,.35);border-radius:14px;')+el('Your Day 2 worksheet',90,150,None,S(329),q,st=fs(66,None,'#F6C64C'))
    h+=step(1,'Page 1: build your holding line',520,330,560,S(333),q,h=170,f=40)+step(2,'Type it into your Catch Log',520,540,560,S(340),q,h=170,f=42)
    h+=el('Next time somebody<br>pushes back:',110,100,None,S(347),S(367)-.1,st=fs(68,80,'#fff'))
    q=S(367)-.1
    for n,(t,i) in enumerate((('Name the feeling',352),('Breathe out',355),('Say your line once',358),('Write down what happened',362))):h+=step(n+1,t,110,310+n*170,900,S(i),q,h=140,f=50)
    q2=S(388)-.1
    h+=el('Give yourself<br>time to practice.',110,170,None,S(367),q2,st=fs(96,110,'#fff'))+el('Try it in a real moment<br>before we make it<br>automatic.',110,480,900,S(374),q2,cls='card',st='padding:44px 50px;white-space:nowrap;'+fs(60,78))
    h+=el('Come back for Day 3',110,110,None,S(388),st=fs(82,96,'#F6C64C'))
    h+=el(CK(84)+'<span style="margin-left:28px">After you use your line once</span>',110,270,920,S(393),cls='card',st='display:flex;align-items:center;white-space:nowrap;padding:34px 40px;'+fs(48))+el(CK(84)+'<span style="margin-left:28px">Or after 72 hours</span>',110,450,920,S(399),cls='card',st='display:flex;align-items:center;white-space:nowrap;padding:34px 40px;'+fs(48))+el('whichever comes first',110,620,None,S(404),st=fs(52,64,'#fff'))
    h+=el('You’ll learn to make this<br>an automatic response.',110,760,920,S(407),k='pop',st='background:#F6C64C;border-radius:36px;padding:34px 50px;'+fs(62,76))
    sc.append((S(329)-.05,SAP,h))
    av=[('d2a',0,S(59)-.05,1470,.92,0,0),('d2b',S(165)-.05,S(227)-.05,430,.92,-1,48.45),('d2c',S(329)-.05,999,1470,.92,1,94.68)]
  if day=='d3':
    q=S(6)-.1
    h=RC+el(f'<img src="{logo}" style="width:430px">',110,96,None,0,q)+el('Day 3',110,330,None,.1,q,st=fs(60,None,'#F6C64C'))+el('Make It<br>Automatic',104,410,None,.2,q,st=fs(158,168,'#fff')+'letter-spacing:-3px;')
    h+=el('<div style="font-size:42px;color:#5b6880;margin-bottom:10px">My holding line</div>“I hear you, and<br>I need it by Friday.”',110,80,900,S(6),cls='card',st='padding:34px 50px 38px;'+fs(72,86))
    h+=el(CK(80)+'<span style="margin-left:26px">Already used it? Good.</span>',110,460,900,S(16),cls='card',st='display:flex;align-items:center;white-space:nowrap;padding:28px 40px;'+fs(50))+el(CK(80)+'<span style="margin-left:26px">Haven’t yet? That’s okay.</span>',110,620,900,S(22),cls='card',st='display:flex;align-items:center;white-space:nowrap;padding:28px 40px;'+fs(50))+el('Today we get you ready<br>for the next one.',110,790,900,S(31),cls='bub navy',st=fs(58,70))
    sc.append((0,SAP,h))
    q=S(86)-.1
    bx=lambda l,v,x,w,i,o,id='',c='#011C43',y=330:el(f'<div style="font-size:40px;color:#5b6880">{l}</div><div id="{id}" style="font-size:170px;line-height:190px;color:{c};letter-spacing:-4px">{v}</div>',x,y,w,i,o,cls='card c',st='padding:36px 10px 40px;')
    op=lambda s,x,i,o:el(s,x,390,140,i,o,cls='c',st=fs(120))
    h=el('What is this costing you?',110,110,None,S(41),q,st=fs(100))
    h+=bx('Moments a week','3',110,560,S(56),q)+op('×',680,S(66),q)+bx('Weeks','52',830,340,S(69),q)+op('=',1180,S(70),q)+bx('Moments a year','156',1330,480,S(70)+.25,q,c='#B81D1D')
    h+=el('And that leaves out the ones you haven’t learned to catch yet.',110,740,1700,S(71),q,cls='bub navy c',st='white-space:nowrap;'+fs(48,74))
    h+=el('Now pick one that cost you something real.',110,110,None,S(86),st=fs(74))
    h+=bx('Extra work you gave away','$1,500',110,660,S(94))if 0 else ''
    h+=bx('Extra work you gave away','$1,500',110,690,S(94),999)+op('×',800,S(104),999)+bx('Once a month','12',940,340,S(107),999)+op('=',1280,S(110),999)+el('<div style="font-size:40px;color:#5b6880">A year</div><div id=yr style="font-size:112px;line-height:190px;color:#B81D1D;letter-spacing:-4px">$0</div>',1390,330,470,S(110),cls='card c',st='padding:36px 0 40px;')
    X['cnt'].append(['yr',1500,18000,S(111),S(114),'$'])
    h+=el('You never decided to spend that money.',110,700,1740,S(116),cls='c',st=fs(66))+el('A feeling spent it for you.',110,820,1740,S(123),k='pop',cls='bub red c',st=fs(84,110))
    sc.append((S(40)-.05,IV,h))
    g1='<svg width=460 height=330 viewBox="0 0 460 330"><path d="M40 30V300H430" stroke="#8a94a6" stroke-width=8 fill=none stroke-linecap=round /><rect x=60 y=60 width=140 height=70 rx=16 fill="#2F66B0"/><rect x=200 y=60 width=100 height=70 rx=16 fill="#B81D1D"/><rect x=200 y=180 width=130 height=70 rx=16 fill="none" stroke="#8a94a6" stroke-width=6 stroke-dasharray="16 12"/><rect x=300 y=180 width=130 height=70 rx=16 fill="#2F66B0"/></svg>'
    p=lambda x,s:f'<circle cx={x} cy=110 r=34 fill="{s}"/><path d="M{x-56} 250 c0 -120 112 -120 112 0Z" fill="#A88B5C"/>'
    g2=f'<svg width=460 height=330 viewBox="0 0 460 330">{p(80,"#C98A5E")}{p(190,"#F0BE98")}<path d="M270 180H380M340 140l42 40-42 40" stroke="#B81D1D" stroke-width=18 fill=none stroke-linecap=round stroke-linejoin=round /><path d="M420 60V290" stroke="#011C43" stroke-width=20 stroke-linecap=round /></svg>'
    g3='<svg width=460 height=330 viewBox="0 0 460 330"><path d="M40 30V300H430" stroke="#8a94a6" stroke-width=8 fill=none stroke-linecap=round /><path d="M60 270L150 210L230 205L410 205" stroke="#B81D1D" stroke-width=16 fill=none stroke-linecap=round stroke-linejoin=round /><path d="M230 205L410 60" stroke="#8a94a6" stroke-width=10 stroke-dasharray="18 16" fill=none stroke-linecap=round /></svg>'
    cd=lambda g,t,x,i:el(g+f'<div style="margin-top:26px">{t}</div>',x,230,540,i,k='pop',cls='card c',st='padding:40px 20px 0;'+fs(50,62),hh=560)
    h=el('It’s not just money.',0,80,1920,S(129),cls='c',st=fs(88))+cd(g1,'The next job<br>starts late',110,S(134),)+cd(g2,'Your team learns<br>to push',690,S(143))+cd(g3,'Your business<br>stays stuck',1270,S(155))+el('Financial freedom stays out of reach.',110,850,1700,S(164),cls='bub navy c',st=fs(74,96))
    sc.append((S(129)-.05,GR,h))
    h=LC+el('How do you fix it for good?',900,110,None,S(170),st=fs(60))+el('<span style="position:relative">Willpower<i class=a id=wp style="left:-10px;top:62px;height:20px;border-radius:10px;background:#B81D1D"></i></span>',896,210,None,S(178),st=fs(140))
    X['strike'].append(['wp',800,S(184)])
    h+=el('It’s hard to decide<br>when somebody’s<br>upset with you.',900,450,900,S(185),cls='bub red',st=fs(68,82))+el('So decide<br>ahead of time.',900,800,900,S(206),k='pop',cls='bub navy',st=fs(84,92)+'padding:24px 44px;')
    sc.append((S(170)-.05,IV,h))
    q=S(237)-.1
    h=el('Your standing rule',0,90,1920,S(212),cls='c',st=fs(100,None,'#F6C64C'))+el('Pick one situation that keeps happening',0,240,1920,S(216),q,cls='c',st=fs(64,None,'#fff'))
    for j,(t,i) in enumerate((('One<br>person',222),('One kind<br>of request',224),('One time<br>of the week',228))):h+=el(t,150+j*560,410,500,S(i),q,'pop','card c',fs(68,82)+'padding:70px 0;')
    h+=el('Choose just one.',460,790,1000,S(234),q,'pop','c','background:#F6C64C;border-radius:34px;'+fs(84,140))
    h+=el('“Every time <span id=bl style="color:#B81D1D"></span>,<br>I pause, then I say my holding line<br>and stick to it.”',150,270,1620,S(241),cls='card',st='padding:60px 70px;'+fs(74,104))
    X['swap']=['bl','this happens','somebody pushes back<br>on a deadline',S(261)]
    h+=el('Say it out loud once.',150,860,790,S(281),cls='c',st='background:#F6C64C;border-radius:34px;'+fs(56,120))+el('Type it into your Catch Log.',980,860,790,S(286),cls='c',st='background:#F6C64C;border-radius:34px;'+fs(50,120))
    sc.append((S(212)-.05,NC,h))
    days=''.join(f'<div class=a style="left:{40+(j%5)*150}px;top:{150+(j//5)*140}px;width:130px;height:120px;border-radius:18px;background:{"#F6C64C" if j==12 else "#E9EDF3"}"></div>' for j in range(20))
    h=el(f'<div style="background:#011C43;color:#fff;font-size:48px;line-height:110px;text-align:center;border-radius:34px 34px 0 0">This month</div>{days}',110,130,810,S(293),k='pop',cls='card',hh=760)
    h+=f'<svg class="a e" data-i="{S(302)}" data-o=999 data-k=pop style="left:{110+40+300-35}px;top:{130+150+280-40}px" width=200 height=200><ellipse cx=100 cy=100 rx=92 ry=84 fill=none stroke="#B81D1D" stroke-width=14 /></svg>'
    h+=el('Where will this<br>come up next?',1010,120,None,S(293),st=fs(84,98))
    for j,(t,i) in enumerate((('The meeting',302),('The call',305),('The person',308))):h+=el(CK(64,'#2F66B0')+f'<span style="margin-left:24px">{t}</span>',1010,370+j*110,None,S(i),st='display:flex;align-items:center;'+fs(60))
    h+=el('Picture yourself pausing<br>and saying your line.',1010,730,None,S(310),st=fs(56,68,'#003882'))+el('Write that down too.',1010,905,800,S(317),k='pop',cls='bub navy',st=fs(56,60)+'padding:24px 44px;')
    sc.append((S(293)-.05,GR,h))
    q=S(344)-.1
    h=RC+el('Every time you hold,<br>you’re showing yourself:',110,130,None,S(326),q,st=fs(68,82,'#fff'))+el('You can feel<br><span style="color:#B81D1D">uncomfortable</span>',110,360,920,S(334),q,cls='card',st='padding:40px 50px;'+fs(80,94))+el('and still make the<br><span style="color:#0A7A43">right decision.</span>',110,650,920,S(338),q,cls='card',st='padding:40px 50px;'+fs(80,94))
    h+=el('That skill is called',110,240,None,S(344),st=fs(62,None,'#F6C64C'))+el('Self-<br>differentiation',104,330,None,S(348),st=fs(128,140,'#fff')+'letter-spacing:-3px;')+el('Entrepreneurs who make it<br>to $100M had to learn<br>the same skill.',110,670,920,S(350),cls='card',st='padding:40px 50px;white-space:nowrap;'+fs(58,74))
    sc.append((S(321)-.05,SAP,h))
    q=S(381)-.1;q2=S(412)-.1
    h=RCN+el('Congratulations!',110,150,None,S(367)-.1,q,st=fs(104,None,'#F6C64C'))
    for j,t in enumerate(('Day 1: See It','Day 2: Pause and Hold','Day 3: Make It Automatic')):h+=el(CK(90)+f'<span style="margin-left:30px">{t}</span>',110,360+j*180,920,S(372)+j*.35,q,cls='card',st='display:flex;align-items:center;padding:30px 40px;white-space:nowrap;'+fs(49))
    h+=el('Today',110,130,None,S(381),q2,st=fs(56,None,'#F6C64C'))+el('Set up your rule on your<br>Day 3 worksheet',110,210,920,S(381),q2,cls='card',st='padding:40px 50px;'+fs(62,76))+el('30 days from now',110,520,None,S(392),q2,st=fs(56,None,'#F6C64C'))+el('Take the Fear Factor<br>Assessment again and<br>see if your score has changed',110,600,920,S(397),q2,cls='card',st='padding:40px 50px;'+fs(60,76))
    h+=el(f'<img src="{logo}" style="width:560px">',110,210,None,S(412))+el('More free courses<br>are waiting for you.',110,460,None,S(422),st=fs(88,104,'#fff'))+el('hiddenadvantage.co',110,740,None,S(424),k='pop',st='background:#F6C64C;border-radius:24px;padding:0 50px;'+fs(68,130))
    sc.append((S(366)-.05,NAV,h))
    av=[('d3a',0,S(40)-.05,1470,.92,0,0),('d3b',S(170)-.05,S(212)-.05,430,.92,-1,52.85),('d3c',S(321)-.05,999,1470,.92,1,100.7)]
  end=W[day][-1]['end']+PAD+(.9 if day!='d3' else 1.6)
  css=re.search(r'<style>(.*?)</style>',src,re.S).group(1).replace('{{','{').replace('}}','}')
  face=src[src.index('function face('):src.index('const talk')].replace('{{','{').replace('}}','}')
  H=f'<meta charset=utf8><style>{css}</style><body>'+''.join(f'<div class=s style="background:{bg}">{h}</div>' for _,bg,h in sc)
  H+=f'<script>const B={json.dumps([s[0] for s in sc]+[999])},X={json.dumps(X)};'+'''const $=i=>document.getElementById(i),cl=x=>Math.max(0,Math.min(1,x)),p=(t,a,d)=>cl((t-a)/d),eo=x=>1-Math.pow(1-x,3),io=x=>x*x*(3-2*x),bk=x=>x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);const talk=t=>Math.sin(t*21)>-.1?'open':'flat';'''+face+'''
const SS=[...document.querySelectorAll('.s')];
window.R=t=>{let n=B.findIndex((b,i)=>t<B[i+1]);SS.forEach((s,i)=>s.style.display=i==n?'block':'none');
SS[n].querySelectorAll('.e').forEach(e=>{const d=e.dataset,i=+d.i,o=+d.o;let k=d.k;const out=1-p(t,o,.12);if(t<i||out<=0){e.style.opacity=0;return}
if(k=='pop'){const q=p(t,i,.3);e.style.opacity=out;e.style.transform='scale('+(q>0?bk(q):0)+')'}else if(k=='left'){const q=eo(p(t,i,.4));e.style.opacity=q*out;e.style.transform='translateX('+(1-q)*-260+'px)'}else if(k=='breath'){const q=p(t,i,.25);e.style.opacity=q*out;e.style.transform='scale('+(1.12-.34*io(p(t,i,2)))+')'}else{const q=eo(p(t,i,.4));e.style.opacity=q*out;e.style.transform='translateY('+(1-q)*60+'px)'}});
for(const id in X.F){let c=X.F[id][0];for(const f of X.F[id])if(t>=f[0])c=f;const g=$(id);if(!g)continue;face(id,c[1]=='talk'?talk(t):c[1],c[2]);if(!g.dataset.t)g.dataset.t=g.getAttribute('transform');g.setAttribute('transform',c[1]=='wob'?g.dataset.t.replace(/translate\\(([\\d.]+),/,(m,x)=>'translate('+(+x+Math.sin(t*38)*5)+','):g.dataset.t)}
for(const [id,s,a,d] of X.type){const e=$(id);if(e)e.textContent=s.slice(0,Math.round(s.length*p(t,a,d)))}
if(X.hl){const e=$(X.hl[0]);if(t>X.hl[1]){e.style.background='#F6C64C'}}
for(const [id,a,b,s,e,pre] of X.cnt){$(id).textContent=pre+(Math.round((a+(b-a)*io(p(t,s,e-s)))/100)*100).toLocaleString('en-US')}
for(const [id,w,a] of X.strike)$(id).style.width=eo(p(t,a,.35))*w+'px';
if(X.swap)$(X.swap[0]).innerHTML=t>X.swap[3]?X.swap[2]:X.swap[1];
}</script>'''
  open(day+'.html','w').write(H);return dict(end=end,av=av,B=[s[0] for s in sc])
if __name__=='__main__':json.dump({d:build(d) for d in W},open('plan.json','w'));print(open('plan.json').read())
