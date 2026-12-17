import sys, subprocess, os, json
sys.path.insert(0,'/home/claude/work')
from cap import layer
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/home/claude/work/vw')
OUT=sys.argv[1] if len(sys.argv)>1 else 'REEL_VIUVA_v1.mp4'
XF=0.5; C='/home/claude/work/vi/clips/'
END_START=168.3; END_LEN=4.6; TOTAL=END_START+END_LEN
SEG=[('V08',0.0,0.0,4.1),('V01',0.0,4.1,7.9),('V02',0.0,7.9,12.0),('V03',0.0,12.0,17.8),('V04',0.0,17.8,25.1),
     ('V05',0.0,25.1,33.1),('V06',0.0,33.1,43.0),('V07',0.0,43.0,51.8),('V09',0.0,51.8,62.6),('V10',0.0,62.6,74.2),
     ('V11',0.0,74.2,80.2),('V12',0.0,80.2,86.6),('V15',0.0,86.6,98.0),('V16',0.0,98.0,110.0),('V17',0.0,110.0,121.4),
     ('V18',0.0,121.4,133.6),('V13b',0.0,133.6,147.3),('V19',0.0,147.3,157.7),('V14',0.0,157.7,TOTAL)]
R1='2 REIS 4:2'; R2='2 REIS 4:3-4'; R3='2 REIS 4:6'; F='FILIPENSES 4:19'
CAP=[(0.00,'O que parece *pouco* nas suas mãos',None),(2.04,'vira *muito* nas mãos de Deus.',None),
(4.16,'A mulher de um profeta ficou viúva',None),(6.14,'e cheia de dívidas.',None),
(7.96,'O credor estava vindo para levar',None),(9.46,'os dois filhos dela como escravos.',None),
(12.08,'Ela correu até Eliseu.',None),(14.00,'E Eliseu fez uma pergunta',None),(15.38,'em 2 Reis 4:2:',None),
(17.84,'“Diga-me, o que você',R1),(18.86,'tem *em casa*?”',R1),(20.52,'Ela respondeu:',R1),
(21.68,'“Tua serva não tem nada',R1),(22.86,'além de uma vasilha de azeite.”',R1),
(25.18,'Repare: ela disse “nada”.',None),(27.04,'Mas tinha *azeite*.',None),
(28.12,'E o azeite, na Bíblia,',None),(29.82,'é figura da *unção do Espírito Santo*.',None),
(33.18,'Eliseu mandou, em 2 Reis 4:3-4:',None),(37.54,'“Vá pedir emprestadas vasilhas',R2),(39.40,'a todos os vizinhos.',R2),
(41.46,'Mas peça *muitas*.',R2),(43.02,'Depois entre em casa com seus filhos',R2),(44.78,'e feche a porta.',R2),
(46.38,'Derrame daquele azeite em cada vasilha',R2),(48.64,'e vá separando as que você for enchendo.”',R2),
(51.86,'Ela obedeceu.',None),(53.28,'Derramou, e o azeite *não acabava*.',None),
(55.78,'Encheu uma vasilha, depois outra,',None),(58.20,'e mais outra.',None),(58.98,'E está escrito em 2 Reis 4:6:',None),
(62.64,'“Quando todas as vasilhas estavam cheias,',R3),(65.76,'ela disse a um dos filhos:',R3),(67.10,'‘Traga-me mais uma’.',R3),
(68.68,'Mas ele respondeu: ‘Já acabaram’.',R3),(70.96,'Então o azeite *parou de correr*.”',R3),
(73.24,'Você entende?',None),(74.24,'O azeite só parou',None),(75.26,'quando *faltou vasilha*.',None),
(77.10,'O limite estava no tamanho',None),(78.36,'do que ela *preparou para receber*.',None),
(80.26,'Ela vendeu o azeite,',None),(82.30,'pagou toda a dívida,',None),(83.36,'e ela e os filhos viveram do que sobrou.',None),
(86.64,'Repare: ela não ficou rica,',None),(88.78,'mas teve o suficiente e ainda *sobrou*.',None),
(91.66,'Nós não cremos na teologia da prosperidade.',None),(94.36,'Nós cremos na *provisão de Deus*.',None),
(96.68,'Ele supre tudo o que você precisa,',None),(98.58,'no tempo certo, e ainda faz *sobrar*.',None),
(101.64,'Paulo escreveu em Filipenses 4:19:',None),(104.34,'“O meu Deus suprirá',F),(106.06,'todas as necessidades de vocês,',F),
(108.74,'de acordo com as suas',F),(109.72,'*gloriosas riquezas* em Cristo Jesus.”',F),
(111.90,'Olhe a medida.',None),(113.24,'Deus não supre de acordo com',None),(114.50,'o tamanho da sua *necessidade*.',None),
(116.42,'Ele supre de acordo com',None),(117.74,'as *gloriosas riquezas* dEle,',None),(119.90,'em Cristo Jesus.',None),
(121.42,'E tem mais.',None),(122.44,'Muita gente tem necessidade',None),(124.22,'e não vê a provisão.',None),
(126.12,'O que move a mão de Deus',None),(127.18,'é a *fé*.',None),(128.32,'A viúva tinha uma dívida enorme,',None),
(130.46,'mas foi a *fé* dela,',None),(131.62,'pedindo muitas vasilhas',None),(133.22,'e começando a derramar,',None),
(135.12,'que fez o azeite *correr*.',None),(137.08,'Deus trabalha assim.',None),(138.68,'Ele pega o que está na sua mão,',None),
(140.78,'coloca a *unção* e *multiplica*.',None),(143.30,'O talento que você acha pequeno,',None),(145.40,'a ideia que parece simples,',None),
(147.30,'o pouco que sobrou no fim do mês.',None),(149.94,'Talvez você esteja olhando para a sua vida',None),
(152.06,'e dizendo: eu não tenho nada.',None),(154.62,'Olhe de novo.',None),(156.02,'O que você tem *em casa*?',None),
(157.70,'Entregue a Deus,',None),(158.76,'feche a porta,',None),(159.68,'comece a derramar',None),(160.62,'e prepare vasilhas.',None),
(163.06,'*Muitas* vasilhas.',None),(165.26,'Em Cristo, eu vivo',None),(166.26,'a *provisão de Deus*!',None)]
W=json.load(open('words.json'))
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
for k,(c,off,s,e) in enumerate(SEG):
    pre=XF/2 if k>0 else 0; post=XF/2 if k<len(SEG)-1 else 0
    L=(e-s)+pre+post; src=C+f'{c}.mp4'; avail=dur(src)-off-0.05
    fac=max(1.0,L/avail)
    out=f'seg/s{k:02d}.mp4'
    vf=f"trim=start={off}:duration={min(avail,L/fac):.3f},setpts=(PTS-STARTPTS)*{fac:.4f},fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,trim=duration={L:.3f},setpts=PTS-STARTPTS"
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
