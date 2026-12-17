import sys, subprocess, os, json
sys.path.insert(0,'/home/claude/work')
from cap import layer
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir('/home/claude/work/sm')
OUT=sys.argv[1] if len(sys.argv)>1 else 'REEL_SAMUEL_v1.mp4'
XF=0.5; C='/home/claude/work/sm/clips/'
END_START=167.8; END_LEN=4.6; TOTAL=END_START+END_LEN
SEG=[('S01',0.0,0.0,6.3),('S15',0.0,6.3,16.4),('S22',0.0,16.4,23.9),('S02',0.0,23.9,31.6),('S03',0.0,31.6,41.9),
     ('S07',0.0,41.9,49.4),('S04',0.0,49.4,57.9),('S05',0.0,57.9,63.5),('S08',0.0,63.5,75.5),('S06',0.0,75.5,83.1),
     ('S16',0.0,83.1,93.4),('S10',0.0,93.4,100.0),('S17',0.0,100.0,110.3),('S18',0.0,110.3,116.6),('S19',0.0,116.6,121.3),
     ('S20',0.0,121.3,126.2),('S21',0.0,126.2,131.0),('S13',0.0,131.0,136.8),('S11',0.0,136.8,145.2),('S12',0.0,145.2,156.4),('S14',0.0,156.4,TOTAL)]
R1='1 SAMUEL 3:1'; R3='1 SAMUEL 3:3'; R10='1 SAMUEL 3:10'; R19='1 SAMUEL 3:19'; R20='1 SAMUEL 3:20'; RJ='JOÃO 10:27'
CAP=[(0.00,'Deus está *falando* com você.',None),(4.06,'A pergunta é: você está *ouvindo*?',None),
(6.44,'Samuel nasceu da oração de Ana,',None),(8.72,'uma mulher que não podia ter filhos.',None),
(10.48,'E, ainda menino,',None),(11.80,'foi levado ao santuário de Siló',None),(14.04,'para servir ao Senhor.',None),
(16.60,'Eli, o sacerdote, já velho e quase cego,',None),(19.70,'estava deitado no seu lugar.',None),
(21.32,'E a Bíblia diz em 1 Samuel 3:1:',None),(24.12,'“Naqueles dias raramente o Senhor falava,',R1),
(27.24,'e as visões não eram frequentes.”',R1),(29.72,'Um tempo de *silêncio*.',None),
(31.80,'Mas olhe o detalhe do versículo 3:',None),(34.08,'“A *lâmpada de Deus* ainda não havia se apagado,',R3),
(36.84,'e Samuel estava deitado no santuário do Senhor,',R3),(39.96,'onde se encontrava a arca de Deus.”',R3),
(42.10,'Você entende?',None),(43.42,'O céu parecia fechado para uma nação inteira.',None),
(45.82,'Mas tinha um menino dormindo *perto da presença*.',None),
(49.64,'E Deus chamou: “Samuel!”',None),(51.52,'Ele levantou correndo e foi até Eli:',None),
(54.52,'“Estou aqui, o senhor me chamou?”',None),(56.88,'Não era Eli.',None),
(58.18,'Uma vez. Duas. *Três vezes*.',None),(61.54,'Deus insistindo com um menino.',None),
(63.78,'Até que Eli entendeu',None),(65.90,'e ensinou o menino a responder.',None),
(68.42,'E, quando a voz veio de novo,',None),(70.02,'Samuel disse, em 1 Samuel 3:10:',None),
(72.16,'“*Fala*, pois o teu servo está ouvindo.”',R10),(75.68,'Pense nisso.',None),
(77.06,'Deus passou pelo sacerdote,',None),(79.02,'passou pelos mais velhos,',None),
(80.24,'e foi chamar o menino que estava *perto*.',None),(83.24,'E aquela resposta mudou a história de Israel.',None),
(86.26,'“Enquanto Samuel crescia, o Senhor estava com ele',R19),(89.32,'e fazia com que todas as suas palavras se cumprissem.”',R19),
(93.52,'Aquele menino se tornou',None),(94.72,'um dos maiores homens da história de Israel.',None),
(96.96,'Está escrito em 1 Samuel 3:20:',None),(100.02,'“Todo o Israel, desde Dã até Berseba,',R20),
(103.14,'reconhecia que Samuel estava confirmado',R20),(105.36,'como *profeta do Senhor*.”',R20),
(107.92,'Samuel foi o último *juiz* de Israel.',None),(110.46,'Foi *sacerdote*. Foi *profeta*.',None),
(112.32,'Foi ele quem derramou o óleo',None),(113.56,'sobre a cabeça de *Saul*,',None),(115.44,'o primeiro rei de Israel.',None),
(116.80,'E foi ele quem foi até Belém,',None),(118.78,'passou por todos os filhos de Jessé',None),
(121.46,'e ungiu o caçula,',None),(122.94,'um menino que cuidava das ovelhas:',None),(125.12,'*Davi*.',None),
(126.42,'O homem que *ungiu reis*',None),(127.70,'começou como um menino',None),(128.92,'que aprendeu a *ouvir a voz de Deus*.',None),
(131.21,'Talvez hoje você esteja num tempo',None),(132.85,'em que parece que Deus está em *silêncio*.',None),
(135.49,'Ele *não está*.',None),(136.97,'Jesus disse em João 10:27:',None),
(139.73,'“As minhas ovelhas *ouvem a minha voz*;',RJ),(142.57,'eu as conheço, e elas me seguem.”',RJ),
(145.33,'E o Espírito Santo *mora em você*.',None),(148.11,'Ele fala com você TODOS os dias.',None),
(150.97,'Talvez você tenha confundido a voz dEle',None),(153.09,'com outras vozes,',None),(154.45,'como Samuel confundiu.',None),
(156.53,'Volte para perto.',None),(158.25,'Desligue o barulho.',None),(159.71,'Abra a Palavra.',None),
(160.63,'E diga com o coração:',None),(162.59,'“*Fala, Senhor*, que eu estou ouvindo.”',None),
(165.19,'Em Cristo,',None),(166.27,'eu *ouço a voz de Deus*!',None)]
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
