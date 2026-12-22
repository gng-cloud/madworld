# meme voix (celle de « BURN! », prise B) pour tous les cris ; a lancer apres man.py
import sys,os,re,base64,subprocess; sys.path[:0]=['/root/w','/root/w/b']; os.chdir('/root/w')
import clair,numpy as np,soundfile as sf
ch={'moteurs':['moteurs_101'],'depart':['go_2'],'check':['check2_2','check2_401'],'harpon':['hook_305','hook_2','hook2_402'],'touche':['touche_101'],'detruit':['boom_2'],'dernier':['final_200'],'victoire':['win_300'],'epave':['epave_203']}
s=open('n.html').read(); m=re.search(r'const VOIX\s*=\s*\{.*?\};?\n',s,re.S); v=m.group(0); print(re.findall(r'''["']?(\w+)["']?\s*:\s*\[''',v)); os.makedirs('b/j',exist_ok=True)
for k,l in ch.items():
    u=[]
    for n in l:
        o=clair.trait(clair.M['net'](f'../m/1005_{n}'),.25,1.,0)[:-4500]; f=f'b/j/{n}'; sf.write(f+'.wav',o/abs(o).max()*.9,24000); subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-af','loudnorm=I=-9:TP=-1:LRA=3','-ar','24000','-ac','1','-b:a','64k',f+'.mp3'],check=True); u.append(base64.b64encode(open(f+'.mp3','rb').read()).decode())
    v,c=re.subn(r'''(\b%s["']?\s*:\s*\[).*?\]'''%k,lambda q:q.group(1)+','.join('"'+x+'"' for x in u)+']',v,flags=re.S); assert c==1,(k,c)
open('n.html','w').write(s[:m.start()]+v+s[m.end():]); print(len(s),os.path.getsize('n.html'))
