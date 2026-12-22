import sys,os,subprocess,base64,json; sys.path[:0]=['/root/w','/root/w/b']; os.chdir('/root/w')
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=24000
def net(n):
    y,_=sf.read(f'b/k/{n}.wav'); y=sosfilt(butter(2,120,'high',fs=SR,output='sos'),y); e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same')); i=np.where(e>e.max()*.06)[0]; y=y[max(0,i[0]-500):i[-1]+1500]; y=y/abs(y).max(); y[:200]*=np.linspace(0,1,200); y[-1000:]*=np.linspace(1,0,1000); return y
def fin(y,f):
    y=y+.25*sosfilt(butter(2,[1200,4500],'band',fs=SR,output='sos'),y); y=np.tanh(1.0*y/abs(y).max()); o=np.concatenate([y,np.zeros(1500)])
    sf.write(f'b/f/{f}.wav',o/abs(o).max()*.9,SR); subprocess.run(['ffmpeg','-v','error','-y','-i',f'b/f/{f}.wav','-af','loudnorm=I=-11:TP=-1:LRA=3','-ar','24000','-ac','1','-b:a','80k',f'b/f/{f}.mp3'],check=True)
def groupe(ns,de=(0,.018,.035)):
    Y=[net(n) for n in ns]; L=max(map(len,Y))+1500; o=np.zeros(L)
    for y,g,d in zip(Y,((1,.6,.6) if de[1]>.03 else (1,.75,.6)),de): i=int(d*SR); o[i:i+len(y)]+=g*y[:L-i]
    return o
C=[('BURN!',[('A','Homme, voix claire et tendue',['1005_burn_4']),('B','Même homme, plus grave',['1005_caps_6']),('C','Autre homme, cri court et sec',['1035_caps_3']),('D','Femme, cri aigu',['1009_caps_2']),('E','Toute une équipe',['1005_burn_4','1035_caps_3','1009_caps_2'])]),
('BURN OUT!',[('F','Homme, voix tendue',['1035_out_1']),('G','Même homme, plus grave',['1035_out_6']),('H','Même homme, très aigu, à fond',['1035_out_4']),('I','Femme, cri aigu',['1009_out_3']),('J','Toute une équipe',['1035_out_4','1009_out_3','1035_out_6'])])]
D={}
for _,l in C:
    for k,_,n in l: fin(net(n[0]) if len(n)==1 else groupe(n,(0,.056,.038)) if k=='J' else groupe(n),k); D[k]=base64.b64encode(open(f'b/f/{k}.mp3','rb').read()).decode()
subprocess.run('ffmpeg -v error -y -ss 40 -t 12 -i musique.mp3 -ac 1 -ar 32000 -b:a 64k b/f/fond.mp3',shell=True,check=True); D['fond']=base64.b64encode(open('b/f/fond.mp3','rb').read()).decode()
h=''.join(f'<section><h2>{t}</h2>'+''.join(f'<button class="p" data-k="{k}"><b>{k}</b><span>{x}</span></button>' for k,x,_ in l)+'</section>' for t,l in C)
open('/home/user/pub2/index.html','w').write('''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Mad World : choisir les cris</title><style>
:root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;background:#1d130d;color:#f0dcb4;font:17px/1.45 system-ui,sans-serif}main{max-width:900px;margin:auto;padding:28px 18px 48px}h1{font-size:30px;line-height:1.1;margin:0 0 10px}p{margin:0 0 18px;max-width:60ch;color:#d9c39b}label{display:flex;gap:12px;align-items:center;min-height:44px;margin-bottom:12px}input{width:22px;height:22px;accent-color:#e2562a}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:28px}h2{font-size:22px;margin:0 0 10px;color:#ffb45e}.p{display:flex;width:100%;align-items:center;gap:16px;min-height:60px;margin:0 0 8px;padding:8px 16px;border:2px solid transparent;border-radius:6px;background:#33231a;color:inherit;font:inherit;text-align:left;cursor:pointer}.p b{font-size:24px;width:1.1em;color:#ffb45e}.p:hover{background:#412d21}.p:focus-visible{outline:3px solid #f0dcb4;outline-offset:2px}.p.on{border-color:#e2562a;background:#54301f}#e{color:#ff9a7a}
</style></head><body><main><h1>Choisir les cris du boost</h1><p>Touche une ligne pour écouter. Donne-moi ensuite dans le fil la lettre que tu gardes pour chaque cri, par exemple « A et H », ou « aucun ».</p><label><input type="checkbox" id="m">Écouter avec la musique du jeu</label><div class="g">'''+h+'''</div><p id="e" role="status"></p></main><script>
const S='''+json.dumps(D)+''';let ac,buf={},cours=[];
const lire=async k=>buf[k]||(buf[k]=await new Promise((ok,ko)=>{const b=Uint8Array.from(atob(S[k]),c=>c.charCodeAt(0));ac.decodeAudioData(b.buffer,ok,ko)}));
document.querySelectorAll('.p').forEach(b=>b.addEventListener('click',async()=>{try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();if(ac.state!=='running')await ac.resume();
const zik=document.getElementById('m').checked,[v,f]=await Promise.all([lire(b.dataset.k),lire('fond')]);cours.forEach(s=>{try{s.stop()}catch(e){}});cours=[];document.querySelectorAll('.on').forEach(x=>x.classList.remove('on'));b.classList.add('on');
const t=ac.currentTime+.03,d=zik?.9:0,j=(x,g,q,fin)=>{const s=ac.createBufferSource(),n=ac.createGain();s.buffer=x;n.gain.value=g;s.connect(n).connect(ac.destination);s.start(q);if(fin)s.stop(fin);cours.push(s);return s};
if(zik)j(f,.3,t,t+d+v.duration+.9);j(v,.9,t+d).onended=()=>{if(cours.length&&cours[cours.length-1].buffer===v)b.classList.remove('on')};window.__joue=b.dataset.k}catch(e){document.getElementById('e').textContent='Le son ne démarre pas : '+e.message}}));
</script></body></html>''')
