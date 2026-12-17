from PIL import Image, ImageDraw, ImageFont, ImageFilter
src=Image.open('/tmp/ca_E16.png').convert('RGB')
S=300
bg=Image.new('RGB',(1080,1920))
bg.paste(src.crop((0,0,1080,1920-S)),(0,S))
top=src.crop((0,0,1080,30)).resize((1080,S+30),Image.BICUBIC).filter(ImageFilter.GaussianBlur(8))
bg.paste(top.crop((0,0,1080,S)),(0,0))
m=Image.linear_gradient('L').resize((1080,60))
bg.paste(top.crop((0,S-30,1080,S+30)),(0,S-30),Image.eval(m,lambda v:255-v))
g=Image.new('L',(1,1920))
for y in range(1920): g.putpixel((0,y),int(170*max(0,1-y/1050)**1.3))
g=g.resize((1080,1920))
bg=Image.composite(Image.new('RGB',(1080,1920),(10,12,20)),bg,g)
C='/home/claude/work/fonts/Cinzel[wght].ttf'
def F(s,w):
    f=ImageFont.truetype(C,s);f.set_variation_by_axes([w]);return f
FH=F(44,600);FT=F(92,900);FR=F(46,700)
WHITE=(255,255,255);GOLD=(232,196,106)
txt=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(txt)
def tr_text(y,s,f,fill,tr):
    w=sum(f.getlength(c) for c in s)+tr*(len(s)-1);x=(1080-w)/2
    for c in s: d.text((x,y),c,font=f,fill=fill);x+=f.getlength(c)+tr
tr_text(190,'CRISTO EM NÓS',FH,WHITE+(235,),6)
lines=[('EM CRISTO,',WHITE),('EU ESTOU PRONTO',GOLD),('PARA ENCONTRAR',GOLD),('O SENHOR',GOLD),('NOS ARES!',GOLD)]
y=270
for s,c in lines:
    w=FT.getlength(s);d.text(((1080-w)/2,y),s,font=FT,fill=c+(255,));y+=106
d.line((440,y+28,640,y+28),fill=GOLD+(255,),width=3)
tr_text(y+60,'1 TESSALONICENSES 4:17',FR,WHITE+(245,),7)
a=txt.split()[3]
sh=Image.new('RGBA',(1080,1920),(0,0,0,0));sh.putalpha(a.point(lambda v:int(v*0.7)))
sh=sh.filter(ImageFilter.GaussianBlur(7))
out=bg.convert('RGBA');out.alpha_composite(sh,(3,5));out.alpha_composite(txt)
out.convert('RGB').save('/tmp/capa0.jpg',quality=93)
