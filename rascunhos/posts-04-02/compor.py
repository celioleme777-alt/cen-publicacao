import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD='/home/claude/work/fonts/'
PF=FD+'playfair-display-latin-800-normal.woff2'; MS=FD+'montserrat-latin-500-normal.woff2'
GOLD=(236,200,120,255); WHITE=(255,255,255,255)
def cover(im,W,H):
    r=max(W/im.width,H/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-W)//2; y=0 if im.height>H else 0
    y=min((im.height-H)//3, im.height-H)
    return im.crop((x,y,x+W,y+H))
def spaced(d,y,s,f,col,tr,W):
    w=sum(f.getlength(c) for c in s)+tr*(len(s)-1); x=(W-w)/2
    for c in s: d.text((x,y),c,font=f,fill=col); x+=f.getlength(c)+tr
def fit(lines,size,maxw):
    while True:
        f=ImageFont.truetype(PF,size)
        if max(f.getlength(l) for l in lines)<=maxw: return f
        size-=2
def compor(src,out,W,H,lines,ref,top,size,shade_h):
    im=cover(Image.open(src).convert('RGB'),W,H).convert('RGBA')
    from PIL import ImageStat
    mb=ImageStat.Stat(im.crop((0,0,W,int(shade_h*0.7))).convert('L')).mean[0]; amax=int(min(245,max(190,190+(mb-80)*1.3)))
    g=Image.new('L',(1,H)); 
    for yy in range(H): g.putpixel((0,yy), int(amax*max(0,1-yy/shade_h)**1.3))
    sh=Image.new('RGBA',(W,H),(5,12,30,0)); sh.putalpha(g.resize((W,H)))
    im=Image.alpha_composite(im,sh)
    txt=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(txt)
    hf=ImageFont.truetype(MS,22); spaced(d,top,'CRISTO EM NÓS',hf,(235,235,235,255),6,W)
    d.line([(W/2-26,top+40),(W/2+26,top+40)],fill=GOLD,width=2)
    f=fit(lines,size,W-170); y=top+80; lh=int(f.size*1.0)
    for i,l in enumerate(lines):
        w=f.getlength(l); d.text(((W-w)/2,y),l,font=f,fill=WHITE if i==0 else GOLD); y+=lh
    y+=int(f.size*0.42); d.line([(W/2-32,y),(W/2+32,y)],fill=GOLD,width=2); y+=26
    rf=ImageFont.truetype(MS,28); spaced(d,y,ref,rf,WHITE,9,W)
    a=txt.split()[3]; s=Image.new('RGBA',(W,H),(0,0,0,0)); s.putalpha(a.point(lambda v:int(v*0.75))); s=s.filter(ImageFilter.GaussianBlur(7))
    im=Image.alpha_composite(im,s); im=Image.alpha_composite(im,txt)
    im.convert('RGB').save(out,'JPEG',quality=93)
if __name__=='__main__':
    src,out,ref=sys.argv[1:4]; lines=sys.argv[4:]
    compor(src,out,1080,1350,lines,ref,60,92,760)
