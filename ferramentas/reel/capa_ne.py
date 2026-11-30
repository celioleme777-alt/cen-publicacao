from PIL import Image, ImageDraw, ImageFont, ImageFilter
src=Image.open('/tmp/p12_8.png').convert('RGB')
S=0
bg=Image.new('RGB',(1080,1920))
shifted=Image.new('RGB',(1080,1920)); shifted.paste(src.crop((0,0,1080,1920-S)),(0,S))
# fill: stretched top rows, heavily blurred
fill=Image.new('RGB',(1080,S+240),(18,20,28))
bg.paste(shifted)
mask=Image.new('L',(1,S+240))
for y in range(S+240): mask.putpixel((0,y),255 if y<S-120 else int(255*max(0,1-(y-(S-120))/340)**1.5))
mask=mask.resize((1080,S+240))
bg.paste(fill,(0,0),mask)
g=Image.new('L',(1,1920))
for y in range(1920): g.putpixel((0,y),int(200*max(0,1-y/1100)**1.2))
g=g.resize((1080,1920))
bg=Image.composite(Image.new('RGB',(1080,1920),(10,12,20)),bg,g)
C='/home/claude/work/fonts/Cinzel[wght].ttf'
def F(s,w):
    f=ImageFont.truetype(C,s);f.set_variation_by_axes([w]);return f
FH=F(44,600);FT=F(84,900);FR=F(46,700)
WHITE=(255,255,255);GOLD=(232,196,106)
txt=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(txt)
def tr_text(y,s,f,fill,tr):
    w=sum(f.getlength(c) for c in s)+tr*(len(s)-1);x=(1080-w)/2
    for c in s: d.text((x,y),c,font=f,fill=fill);x+=f.getlength(c)+tr
tr_text(140,'CRISTO EM NÓS',FH,WHITE+(235,),6)
lines=[('EM CRISTO,',WHITE),('EU TENHO UM',GOLD),('PROPÓSITO!',GOLD)]
y=210
for s,c in lines:
    w=FT.getlength(s);d.text(((1080-w)/2,y),s,font=FT,fill=c+(255,));y+=96
d.line((440,y+28,640,y+28),fill=GOLD+(255,),width=3)
tr_text(y+60,'NEEMIAS 6:3',FR,WHITE+(245,),7)
a=txt.split()[3]
sh=Image.new('RGBA',(1080,1920),(0,0,0,0));sh.putalpha(a.point(lambda v:int(v*0.7)))
sh=sh.filter(ImageFilter.GaussianBlur(7))
out=bg.convert('RGBA');out.alpha_composite(sh,(3,5));out.alpha_composite(txt)
out.convert('RGB').save('CAPA_PROPOSITO.jpg',quality=93)
