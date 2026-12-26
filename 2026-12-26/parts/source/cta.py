from PIL import Image,ImageDraw,ImageFont
i=Image.open('endstill.png').convert('RGB');i.save('c0.png')
bg=(229,230,222);d=ImageDraw.Draw(i);d.rectangle((0,250,1080,655),fill=bg)
f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-BoldItalic.ttf',52)
for k,t in enumerate(["It shows you which","hidden fear is hurting","your business the most."]):
  assert d.textlength(t,font=f)<=696;d.text((540,410+k*76),t,font=f,fill=(1,28,67),anchor='mm')
i.save('c1.png');a=Image.open('c0.png');o=Image.new('RGB',(1090,960));o.paste(a.resize((540,960)),(0,0));o.paste(i.resize((540,960)),(550,0));o.save('c.png')
