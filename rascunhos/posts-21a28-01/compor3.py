import sys
sys.path.insert(0,'/home/claude/work/alegria')
import compor as C
T={
 'cond':(['EM CRISTO,','NENHUMA CONDENAÇÃO','PESA SOBRE MIM!'],'ROMANOS 8:1'),
 'luz':(['EM CRISTO,','SOU LUZ','DO MUNDO!'],'MATEUS 5:14'),
 'conf':(['EM CRISTO,','ENTRO COM CONFIANÇA','NA PRESENÇA DE DEUS!'],'HEBREUS 4:16'),
 'obra':(['EM CRISTO,','DEUS COMPLETA A OBRA','QUE COMEÇOU EM MIM!'],'FILIPENSES 1:6'),
 'venc':(['EM CRISTO,','SOU MAIS','QUE VENCEDOR!'],'ROMANOS 8:37'),
 'filho':(['EM CRISTO,','SOU FILHO,','NÃO SERVO!'],'GÁLATAS 4:7'),
}
def fit(lines,size,maxw=900):
    while True:
        f=C.font('PlayfairDisplay.ttf',size,800)
        if max(f.getlength(l) for l in lines)<=maxw: return size
        size-=2
k,feed,story=sys.argv[1:4]
L,R=T[k]
C.compor(feed,f'/home/claude/work/lote3/out/{k}_FEED.jpg',1080,1350,L,R,60,fit(L,92),700)
C.compor(story,f'/home/claude/work/lote3/out/{k}_STORY.jpg',1080,1920,L,R,200,fit(L,86),900)
print('ok',k)
