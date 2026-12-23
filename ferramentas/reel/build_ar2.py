import sys, subprocess, os, json
sys.path.insert(0,'/home/claude/work')
from cap import layer
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/home/claude/work/arr')
OUT=sys.argv[1] if len(sys.argv)>1 else 'REEL_ARREBATAMENTO_v1.mp4'
XF=0.5; C='/home/claude/work/e3/clips/'
END_START=168.89; END_LEN=4.6; TOTAL=END_START+END_LEN
SEG=[('R01b',0.0,0.00,9.27),('E03',0.0,9.27,15.57),('E04',3.0,15.57,21.27),('E05b',0.6,21.27,30.70),('E06',0.0,30.70,34.02),
     ('R05c',2.7,34.02,41.89),('R02b',0.0,41.89,49.19),('E12',0.0,49.19,53.50),('R03c',0.0,53.50,63.70),('E07',0.0,63.70,66.44),('E08b',0.0,66.44,73.80),('E09',0.0,73.80,86.10),('R07',0.0,86.10,98.62),
     ('R04b',1.0,98.62,103.26),('R06d',2.5,103.26,107.52),('E11',0.0,107.52,120.12),('R08',2.5,120.12,132.26),('E10',0.0,132.26,143.66),('R09',0.0,143.66,155.26),('E15',0.0,155.26,TOTAL)]
RJ='JOÃO 14:3'; R1='1 TESSALONICENSES 4:16-17'; RC='1 CORÍNTIOS 15:52'; R59='1 TESSALONICENSES 5:9'; RA='APOCALIPSE 3:10'; RM='MATEUS 24:36'; RR='ROMANOS 10:9'
CAP=[(0.56,'Um dia, num *abrir e fechar de olhos*,',None),(3.72,'a Igreja de Jesus vai sair da terra.',None),(6.26,'Jesus prometeu, e Ele *cumpre*.',None),
(9.29,'Na noite antes da cruz,',None),(10.79,'Jesus disse aos discípulos, em João 14:3:',None),
(14.07,'“E, quando eu for e preparar lugar,',RJ),(16.77,'voltarei e os levarei para mim,',RJ),(19.23,'para que vocês estejam *onde eu estiver*.”',RJ),
(21.29,'Paulo explica como isso vai acontecer,',None),(24.20,'em 1 Tessalonicenses 4:16-17:',None),
(28.78,'“o próprio Senhor descerá dos céus,',R1),(30.72,'e os mortos em Cristo ressuscitarão primeiro.',R1),(34.02,'Depois, nós, os que estivermos vivos,',R1),
(36.28,'seremos *arrebatados* com eles nas nuvens,',R1),(38.42,'para o encontro com o Senhor nos ares.”',R1),
(41.97,'A palavra que Paulo usou, no grego,',None),(44.19,'é *harpazo*:',None),(45.67,'ser tomado de repente,',None),(47.05,'arrancado com força.',None),
(49.19,'É o próprio Senhor',None),(51.07,'tirando a Sua Igreja da terra.',None),(53.56,'E vai ser *muito rápido*.',None),(55.56,'Em 1 Coríntios 15:52:',None),
(59.06,'“num momento, num *abrir e fechar de olhos*,',RC),(61.80,'ao som da última trombeta.”',RC),
(63.74,'Os mortos em Cristo vão ressuscitar,',None),(66.44,'e nós seremos *transformados*.',None),(68.52,'Um corpo novo e glorioso,',None),
(70.08,'que não adoece,',None),(71.56,'não envelhece e não morre.',None),
(73.80,'Agora, preste atenção:',None),(75.94,'quando acontece o arrebatamento?',None),(77.76,'Nós cremos que ele acontece',None),(78.76,'*antes* da tribulação.',None),
(80.64,'Paulo diz em 1 Tessalonicenses 5:9:',None),(83.80,'“Deus não nos destinou para a *ira*.”',R59),
(85.68,'E Jesus prometeu à Igreja, em Apocalipse 3:10:',None),(89.48,'“eu também o *guardarei* da hora da provação',RA),(93.10,'que está para vir sobre todo o mundo.”',RA),
(95.28,'Não *na* hora, mas *da* hora.',None),
(98.62,'Repare: o arrebatamento e a segunda vinda',None),(101.22,'são dois momentos diferentes.',None),
(103.26,'No arrebatamento, Jesus vem *buscar* a Igreja',None),(105.60,'e nos encontra nos ares.',None),
(107.54,'Na segunda vinda, Ele volta *com* a Igreja,',None),(110.68,'todo olho O verá,',None),(112.22,'e os Seus pés vão pisar o Monte das Oliveiras.',None),
(115.66,'E quando vai ser?',None),(116.74,'Jesus disse em Mateus 24:36:',None),
(120.18,'“Quanto ao dia e à hora ninguém sabe,',RM),(122.62,'nem os anjos dos céus, nem o Filho,',RM),(125.02,'senão somente o Pai.”',RM),
(126.60,'Pode ser a *qualquer momento*.',None),(128.86,'Por isso o arrebatamento',None),(130.56,'não é assunto para dar medo.',None),
(132.32,'Paulo chama de “a *bendita esperança*”,',None),(134.54,'em Tito 2:13.',None),(136.46,'É a noiva esperando o noivo.',None),
(138.50,'E a pergunta que importa é outra:',None),(141.20,'se fosse hoje, você estaria *pronto*?',None),
(143.70,'Viva perto de Jesus,',None),(145.44,'cheio do Espírito Santo,',None),(146.72,'com a *lâmpada acesa*.',None),
(148.84,'Se você ainda não entregou a sua vida a Jesus,',None),(151.10,'*hoje* é o dia.',None),(152.98,'Está escrito em Romanos 10:9:',None),
(155.26,'“Se você confessar com a sua boca',RR),(157.12,'que Jesus é Senhor',RR),(158.34,'e crer em seu coração',RR),
(160.12,'que Deus o ressuscitou dentre os mortos,',RR),(162.40,'será *salvo*.”',RR),
(165.01,'Em Cristo,',None),(166.19,'eu estou *pronto* para encontrar o Senhor nos ares!',None)]
W=[(a,b,t) for a,b,t in json.load(open('words2.json'))]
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
    fac=min(max(1.0,L/avail),1.3)
    out=f'seg/s{k:02d}.mp4'
    vf=f"trim=start={off}:duration={min(avail,L/fac):.3f},setpts=(PTS-STARTPTS)*{fac:.4f},tpad=stop_mode=clone:stop_duration={L:.3f},fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,trim=duration={L:.3f},setpts=PTS-STARTPTS"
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
