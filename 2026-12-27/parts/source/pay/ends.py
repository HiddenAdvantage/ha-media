from PIL import Image,ImageDraw,ImageFont
im=Image.open('../no10/c1.png').convert('RGB');W=im.width
# text block is y 360-620; clear it with the row colour beside it
px=im.load()
for y in range(350,640):
  c=px[60,y]
  for x in range(150,930):px[x,y]=c
f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-BoldItalic.ttf',56);d=ImageDraw.Draw(im)
for i,t in enumerate(["It's 12 questions,",'and it takes about','3 minutes.']):d.text((540,410+i*76),t,font=f,fill=(1,28,67),anchor='mm')
im.save('c1.png')
