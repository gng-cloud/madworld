# remplace les cris du boost par les prises choisies par Gilbert : B (BURN!) et G (BURN OUT!)
import re,base64,subprocess
s=open('avant-bg.html').read(); m=re.search(r'const VOIX\s*=\s*\{.*?\};?\n',s,re.S); v=m.group(0)
u=[]
for k in 'BG':
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'b/f/{k}.wav','-af','loudnorm=I=-9:TP=-1:LRA=3','-ar','24000','-ac','1','-b:a','64k',f'b/f/jeu_{k}.mp3'],check=True); u.append(base64.b64encode(open(f'b/f/jeu_{k}.mp3','rb').read()).decode())
b=re.search(r'''(["']?burn["']?\s*:\s*)\[(.*?)\]''',v,re.S); old=re.findall(r'''["'](.*?)["']''',b.group(2)); print('anciennes prises',len(old),[len(x) for x in old],old[0][:30])
pre=old[0][:old[0].index(',')+1] if old[0].startswith('data:') else ''
n=v[:b.start()]+b.group(1)+'['+','.join('"'+pre+x+'"' for x in u)+']'+v[b.end():]
open('n.html','w').write(s[:m.start()]+n+s[m.end():]); print(len(s),len(n)-len(v))
