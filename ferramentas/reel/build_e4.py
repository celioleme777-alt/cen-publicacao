import sys, subprocess, os, json
sys.path.insert(0,'/home/claude/work')
from cap import layer
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/home/claude/work/e4')
OUT=sys.argv[1] if len(sys.argv)>1 else 'REEL_ESC04_v1.mp4'
XF=0.5; C='/home/claude/work/e4/clips/'
END_START=166.6; END_LEN=4.6; TOTAL=END_START+END_LEN
SEG=[('T01',0.0,0.00,12.72),('T11',0.0,12.72,23.18),('T04',0.0,23.18,28.44),('T03',0.0,28.44,40.00),('T02',0.0,40.00,50.80),
     ('T05',0.0,50.80,61.20),('T06',2.0,61.20,68.90),('T07',0.0,68.90,80.16),('T08',0.0,80.16,91.60),('T18',0.0,91.60,101.50),
     ('T17',0.0,101.50,109.68),('T09',0.0,109.68,118.74),('T12',0.0,118.74,128.44),('T13',0.0,128.44,138.70),('T19',0.0,138.70,146.42),
     ('T14',0.0,146.42,155.42),('T15',0.0,155.42,162.62),('T16',0.0,162.62,TOTAL)]
RM='MATEUS 24:21'; RD='DANIEL 9:27'; R3='1 TESSALONICENSES 5:3'; R24='2 TESSALONICENSES 2:4'; R9='1 TESSALONICENSES 5:9'
CAP=[(0.00,'O mundo está esperando um homem que traga *paz*.',None),(2.80,'E ele vai aparecer.',None),
(4.52,'No episódio passado, falamos do arrebatamento da Igreja.',None),(8.04,'Agora vamos ver o que acontece na terra',None),(10.38,'depois que a Igreja for levada.',None),
(12.72,'Jesus disse em Mateus 24:21:',None),(15.40,'“Porque haverá então *grande tribulação*,',RM),(17.68,'como nunca houve desde o princípio do mundo até agora,',RM),(21.42,'nem jamais haverá.”',RM),
(23.18,'A Grande Tribulação é um período de *sete anos*.',None),(26.12,'É a última semana da profecia de Daniel.',None),
(28.44,'E como ela começa?',None),(30.54,'Com um *acordo de paz*.',None),(32.98,'Está escrito em Daniel 9:27:',None),(34.70,'“Com muitos ele fará uma aliança',RD),(36.90,'que durará uma semana.”',RD),
(39.34,'Aqui a Bíblia se refere a uma semana de anos,',None),(41.44,'ou sete anos.',None),
(43.80,'Um *líder mundial* vai surgir',None),(45.48,'como a solução para as crises do planeta:',None),(48.60,'guerras, economia, fome, Oriente Médio.',None),
(52.94,'Ele vai firmar uma aliança com Israel.',None),(55.46,'O mundo inteiro vai respirar aliviado.',None),(57.64,'Vai parecer o *herói* que todos esperavam.',None),
(61.20,'Mas Paulo nos avisou em 1 Tessalonicenses 5:3:',None),(65.28,'Quando disserem “Paz e segurança”,',R3),(67.82,'então, de repente, a *destruição* virá sobre eles.',R3),
(71.56,'No meio desses sete anos, a *máscara cai*.',None),(74.70,'Daniel diz que, no meio da semana,',None),(76.46,'ele vai acabar com os sacrifícios e as ofertas no templo,',None),(80.16,'e ali será colocado o *sacrilégio terrível*.',None),
(83.34,'E o que é esse sacrilégio terrível?',None),(86.20,'É esse líder entrando no templo, em Jerusalém,',None),(88.72,'e exigindo ser *adorado* como se fosse Deus.',None),
(92.30,'Paulo descreve a cena em 2 Tessalonicenses 2:4:',None),(96.58,'“Este se opõe e se exalta acima de tudo',R24),(98.96,'o que se chama Deus ou é objeto de adoração,',R24),(102.08,'chegando até a assentar-se no santuário de Deus,',R24),(105.30,'proclamando que ele mesmo é Deus.”',R24),
(107.76,'Esse homem é o *anticristo*.',None),
(109.68,'E por que Deus vai permitir esse tempo?',None),(111.54,'Primeiro, para tratar com *Israel*.',None),(113.78,'Depois de séculos rejeitando o Messias,',None),(116.14,'um remanescente vai reconhecer *Jesus*.',None),
(118.74,'Segundo, para julgar as nações',None),(120.72,'que se levantaram contra Deus.',None),(123.14,'E terceiro, para revelar o anticristo',None),(125.50,'e todo o sistema de *engano* que ele vai liderar.',None),
(128.44,'E onde estará a Igreja?',None),(130.28,'No céu, *com Jesus*.',None),(132.52,'Está escrito em 1 Tessalonicenses 5:9:',None),
(138.70,'“Porque Deus não nos destinou para a *ira*,',R9),(140.72,'mas para recebermos a salvação',R9),(142.80,'por meio de nosso Senhor Jesus Cristo.”',R9),
(146.42,'A Grande Tribulação não foi revelada',None),(148.82,'para colocar medo no coração de quem é de Jesus.',None),(152.18,'Foi revelada para despertar *urgência*.',None),
(155.42,'Se você tem alguém que ainda não conhece Jesus,',None),(158.04,'o tempo de falar é *hoje*.',None),(159.90,'O tempo de falar é *agora*.',None),
(162.62,'Em Cristo,',None),(163.84,'eu não fui destinado para a *ira*!',None)]
W=[(a,b,t) for a,b,t in json.load(open('words.json'))]
def last_word_end(t0,t1):
    e=[b for a,b,_ in W if a>=t0-0.05 and a<t1]
    return max(e) if e else t1
os.makedirs('cap',exist_ok=True)
track=[]
def add(img,dur,name):
    p=f'cap/{name}.png'; img.save(p); track.append((p,dur))
if CAP[0][0]>0: add(layer(None,None,True),CAP[0][0],'c000')
for i,(s,txt,ref) in enumerate(CAP):
    nxt=CAP[i+1][0] if i+1<len(CAP) else END_START
    end=min(nxt,last_word_end(s,nxt)+0.6) if i+1<len(CAP) else END_START
    add(layer(txt,ref,True),end-s,f'c{i+1:03d}')
    if end<nxt-0.01: add(layer(None,None,True),nxt-end,f'g{i+1:03d}')
with open('cap/list.txt','w') as f:
    for p,d in track: f.write(f"file '{os.path.abspath(p)}'\nduration {d:.3f}\n")
    f.write(f"file '{os.path.abspath(track[-1][0])}'\n")
def font(p,s,w):
    ft=ImageFont.truetype(p,s); ft.set_variation_by_axes([w]); return ft
CZ=font('/home/claude/work/fonts/Cinzel[wght].ttf',96,700)
MR=font('/home/claude/work/fonts/Montserrat[wght].ttf',36,500)
MB=font('/home/claude/work/fonts/Montserrat[wght].ttf',44,700)
ec=Image.new('RGBA',(1080,1920),(0,0,0,140)); txt=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(txt)
def ct(y,s,f,col,tr=0):
    w=sum(f.getlength(c) for c in s)+tr*(len(s)-1); x=(1080-w)/2
    for c in s: d.text((x,y),c,font=f,fill=col); x+=f.getlength(c)+tr
ct(700,'CRISTO',CZ,(255,255,255,255),6); ct(815,'EM NÓS',CZ,(255,255,255,255),6)
ct(1000,'Uma verdade por dia sobre',MR,(235,235,235,255)); ct(1055,'quem você é em Cristo',MR,(235,235,235,255))
ct(1190,'@cristoemnoscelioleme',MB,(232,196,106,255))
a=txt.split()[3]; sh=Image.new('RGBA',(1080,1920),(0,0,0,0)); sh.putalpha(a.point(lambda v:int(v*0.7))); sh=sh.filter(ImageFilter.GaussianBlur(6))
ec.alpha_composite(sh,(0,3)); ec.alpha_composite(txt); ec.save('endcard.png')
os.makedirs('seg',exist_ok=True)
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
segfiles=[]
ZM={'T18':1.25,'T17':1.3}
for k,(c,off,s,e) in enumerate(SEG):
    pre=XF/2 if k>0 else 0; post=XF/2 if k<len(SEG)-1 else 0
    L=(e-s)+pre+post; src=C+f'{c}.mp4'; avail=dur(src)-off-0.05
    fac=min(max(1.0,L/avail),1.3)
    out=f'seg/s{k:02d}.mp4'
    vf=f"trim=start={off}:duration={min(avail,L/fac):.3f},setpts=(PTS-STARTPTS)*{fac:.4f},tpad=stop_mode=clone:stop_duration={L:.3f},fps=30,scale={int(1080*ZM.get(c,1))}:{int(1920*ZM.get(c,1))}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,trim=duration={L:.3f},setpts=PTS-STARTPTS"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out],check=True)
    segfiles.append((out,L,s,fac)); print(c,round(L,2),'fac',round(fac,3))
inputs=[]; fc=[]; prev='[0:v]'
for i,(p,L,s,f) in enumerate(segfiles): inputs+=['-i',p]
for i in range(1,len(segfiles)):
    off=SEG[i][2]-XF/2
    lab=f'[x{i}]'; fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}{lab}"); prev=lab
subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',';'.join(fc),'-map',prev,'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','bg.mp4'],check=True)
print('bg',dur('bg.mp4'))
fc=(f"[1:v]format=rgba,setpts=PTS-STARTPTS[cap];[0:v][cap]overlay=0:0:eof_action=pass:enable='lt(t,{END_START})'[v1];"
    f"[2:v]format=rgba,fade=t=in:st={END_START}:d=0.7:alpha=1[ec];[v1][ec]overlay=0:0:enable='gte(t,{END_START})'[v2];"
    f"[v2]fade=t=out:st={TOTAL-1.3:.2f}:d=1.3[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i','bg.mp4','-f','concat','-safe','0','-i','cap/list.txt','-loop','1','-t',f'{TOTAL}','-i','endcard.png',
  '-filter_complex',fc,'-map','[v]','-t',f'{TOTAL}','-r','30','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','video_nosound.mp4'],check=True)
TR='/mnt/user-data/outputs/reel1/TRILHA_REINO_PODER.mp3'
afc=(f"[0:a]aresample=48000,pan=mono|c0=c0,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad=whole_dur={TOTAL}[vo];"
     f"[vo]asplit=2[vo1][vo2];"
     f"[1:a]aresample=48000,atrim=start=24.99,asetpts=PTS-STARTPTS,volume=0.30,afade=t=in:st=0:d=1.0,atrim=duration={TOTAL},afade=t=out:st={TOTAL-2.5:.2f}:d=2.5[tr];"
     f"[tr][vo2]sidechaincompress=threshold=0.04:ratio=4:attack=20:release=400[trd];"
     f"[vo1][trd]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-v','error','-y','-i','voz.m4a','-stream_loop','-1','-i',TR,'-filter_complex',afc,'-map','[a]','-t',f'{TOTAL}','-ac','2','-ar','48000','-f','s16le','mix.raw'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','video_nosound.mp4','-f','s16le','-ar','48000','-ac','2','-i','mix.raw','-map','0:v','-map','1:a','-map_metadata','-1','-c:v','copy','-c:a','aac','-b:a','256k','-shortest',OUT],check=True)
print('done',dur(OUT))
