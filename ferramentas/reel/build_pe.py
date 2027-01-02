import sys, subprocess, os, json
sys.path.insert(0,'/home/claude/work')
from cap import layer
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/home/claude/work/pe')
OUT=sys.argv[1] if len(sys.argv)>1 else 'REEL_PESCA_v1.mp4'
XF=0.5; C='/home/claude/work/pe/clips/'
END_START=111.9; END_LEN=4.6; TOTAL=END_START+END_LEN
SEG=[('PM01',0.0,0.00,11.84),('PM02',0.0,11.84,23.04),('PM03b',0.0,23.04,36.14),('PM04b',0.0,36.14,44.92),('PM05',0.0,44.92,57.06),
     ('PM06',0.0,57.06,68.96),('PM07',0.0,68.96,80.06),('PM10',0.0,80.06,89.42),('PM08',0.0,89.42,97.52),('PM09',0.0,97.52,107.36),('PM11',0.0,107.36,TOTAL)]
L4='LUCAS 5:4'; L5='LUCAS 5:5 (ARA)'; L6='LUCAS 5:6'
CAP=[(0.00,'Antes de a rede encher no mar,',None),(2.84,'a *palavra* já tinha sido lançada.',None),
(5.50,'Pedro era pescador profissional',None),(7.52,'e conhecia o lago de Genesaré',None),(9.74,'como a palma da sua mão.',None),
(11.84,'Naquela noite, ele e os sócios',None),(13.82,'trabalharam até o amanhecer.',None),(16.52,'*Nada.* Nenhum peixe.',None),
(18.84,'De manhã, já cansados,',None),(20.98,'estavam lavando as redes.',None),
(23.04,'Jesus entrou no barco de Pedro,',None),(25.22,'ensinou a multidão',None),(26.62,'e depois disse em Lucas 5:4:',None),
(28.80,'“Vá para onde as águas são *mais fundas*”,',L4),(32.28,'e a todos:',L4),(33.48,'“Lancem as redes para a pesca.”',L4),
(36.14,'Pense nisso:',None),(37.34,'um carpinteiro dando instrução de pesca',None),(40.00,'para um pescador experiente,',None),(41.64,'na hora errada,',None),(42.94,'depois de uma noite perdida.',None),
(44.92,'E Pedro respondeu em Lucas 5:5',None),(46.82,'numa frase que a versão Almeida',None),(48.74,'traduz assim:',None),
(50.30,'“Mestre, havendo trabalhado toda a noite,',L5),(53.32,'nada apanhamos,',L5),(54.18,'mas sobre a tua palavra',L5),(56.10,'*lançarei as redes.*”',L5),
(57.06,'Repare:',None),(58.20,'antes de lançar a rede na água,',None),(60.76,'Pedro lançou a rede',None),(62.04,'*sobre a palavra.*',None),
(64.00,'A pesca aconteceu primeiro',None),(65.52,'no *mundo espiritual*.',None),(66.84,'Depois apareceu no mar.',None),
(68.96,'Está escrito no versículo 6:',None),(71.16,'“Quando o fizeram,',L6),(72.54,'pegaram tal quantidade de peixes',L6),(74.04,'que as redes começaram a rasgar-se.”',L6),
(76.36,'Os dois barcos ficaram tão cheios',None),(78.48,'que começaram a afundar.',None),
(80.06,'O mesmo mar.',None),(82.38,'As mesmas redes.',None),(83.90,'Os mesmos homens.',None),(85.10,'O que mudou foi a *palavra*',None),(86.66,'que eles lançaram antes.',None),
(89.42,'Talvez você tenha trabalhado',None),(90.92,'a noite inteira,',None),(92.08,'no seu negócio, no seu casamento,',None),(94.06,'na oração pelos seus filhos,',None),(95.94,'e até agora, nada.',None),
(97.52,'Antes de olhar para o mar,',None),(99.66,'olhe para a *Palavra*.',None),(101.24,'Abra a boca,',None),(102.66,'declare a sua vida',None),(104.46,'e lance as redes de novo.',None),
(107.36,'Em Cristo, sobre a Tua palavra',None),(110.38,'*eu lanço as redes!*',None)]
W=[(a,b,t) for a,b,t in json.load(open('v/words.json'))]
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
    ft=ImageFont.truetype(p,s)
    if w: ft.set_variation_by_axes([w])
    return ft
CZ=font('/home/claude/work/fonts/cinzel-latin-700-normal.woff2',96,None)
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
ZM={}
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
