import sys,os,glob,re; sys.path[:0]=['/root/w','/root/w/b']; os.chdir('/root/w')
import clair,note,soundfile as sf
nz=lambda t:re.sub('[^a-z]','',t.lower())
A={'moteurs':'startyourengine','go':'go','gogo':'gogogo','check':'checkpoint','check2':'checkpoint','hook':'hookedletsgo','hook2':'hookedhimholdontight','boom':'boomwhosnext','final':'finallapgogogo','win':'weownthisdesert','epave':'weredonefor','touche':'theygotusbreakloose'}
full=lambda y:clair.ouie(y)
# texte complet : ouie coupe a 14 lettres, on la refait sans coupe
import inspect; exec(inspect.getsource(clair.ouie).replace('[:14]','').replace('def ouie','def entier'),clair.__dict__)
for f in sys.argv[1:]:
    a,k,s=os.path.basename(f)[:-4].split('_')[:3]; y=clair.trait(clair.M['net'].__globals__['net'](f'../m/{a}_{k}_{s}'),.25,1.,0); t=clair.entier(y); g=sum(A[k] in nz(x) for x in t); n=note.note(f); print(k,a,s,f'{g}/6 f0 %d-%d %.2fs clarte %.1f'%(n[2],n[3],n[1],n[5]),t[1] if g<6 else '',flush=True)
