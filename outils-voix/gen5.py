import sys; from cri import *; from kokoro_onnx import Kokoro; k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin'); os.makedirs('e',exist_ok=True)
import sherpa_onnx
exec(open('asr.py').read().split('for f in')[0])
F,E,M,P='am_fenrir','am_eric','am_michael','am_puck'
# nom : texte, vitesse, meneur, hauteur, fin étirée, choeur [(voix, hauteur, gain, retard)], drive
L={
'burn1':("Burn!!!",.8,F,350,3.4,[(P,300,.45,.03),(M,390,.35,.045)],3),
'burn2':("Burn!!!",.8,F,370,3.2,[(E,330,.35,.04)],2.8),
'burn3':("Burn!!!",.75,F,310,3.0,[(F,415,.6,.02),(P,350,.4,.05)],3.2),
'harpon1':("Hooked! Let's go!!!",1.0,F,340,2.4,[],2.6),
'harpon2':("Hooked! Let's go!!!",1.0,E,360,2.2,[(F,330,.25,.02)],2.6),
'harpon3':("Hooked him! Hold on tight!!!",1.12,E,360,2.2,[],2.6),
'harpon4':("Gotcha! Reel him in!!!",1.02,F,340,2.2,[],2.6),
'touche':("They got us! Break loose!!!",1.05,F,350,2.2,[],2.6),
'detruit1':("Boom! Scrap metal!!!",1.05,F,360,2.2,[],2.8),
'detruit2':("Boom! Who's next?!",1.05,E,370,2.4,[],2.8),
'depart':("Go! Go! Go!!!",1.05,F,370,2.6,[(E,330,.4,.03),(P,400,.3,.05)],2.8),
'dernier':("Final lap! Go! Go! Go!!!",1.05,F,350,2.2,[],2.6),
'victoire':("Yeah! We own this desert!!!",1.0,F,350,2.0,[(E,330,.25,.03)],2.6),
'epave':("Damn! We're done for!!!",1.05,F,340,2.4,[],2.6)}
only=sys.argv[1:]
for n,(t,s0,v,pk,fin,ch,dr) in L.items():
    if only and n not in only: continue
    y=cri(tts(k,t,v,s0),peak=pk,fin=fin,etire=1.35 if n[:4]=='burn' else 1.2); c=[(y,1,0)]
    for i,(v2,p2,g,d) in enumerate(ch): c.append((cri(tts(k,t,v2,s0),peak=p2,fin=fin,seed=i+3),g,d))
    f='e/'+n; sortie(c,f,drive=dr)
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); q=r.create_stream(); q.accept_waveform(16000,a); r.decode_stream(q)
    f0,tt=pw.harvest(y,SR,f0_floor=90,f0_ceil=600); o=f0[f0>0]; A=np.abs(np.fft.rfft(a)); fr=np.fft.rfftfreq(len(a),1/16000); ti=20*np.log10(np.sqrt((A[(fr>1000)&(fr<4000)]**2).mean())/np.sqrt((A[(fr>100)&(fr<1000)]**2).mean()))
    print(n,round(len(a)/16000,2),'s | f0 med',int(np.median(o)),'max',int(np.percentile(o,95)),'| aigus/graves %.0f dB'%ti,'| pic',round(float(abs(a).max()),2),'|',q.result.text,flush=True)
