import sys; from cb import *; import pyworld as pw, sherpa_onnx, subprocess
exec(open('asr.py').read().split('for f in')[0]); from scipy.signal import resample_poly
def mes(y):
    y=y/abs(y).max(); a=np.pad(resample_poly(y,2,3),(3000,8000)).astype(np.float32); q=r.create_stream(); q.accept_waveform(16000,a); r.decode_stream(q)
    f0,_=pw.harvest(y,24000,f0_floor=80,f0_ceil=650); o=f0[f0>0]; A=abs(np.fft.rfft(y)); fr=np.fft.rfftfreq(len(y),1/24000); ti=20*np.log10(np.sqrt((A[(fr>1000)&(fr<4000)]**2).mean())/np.sqrt((A[(fr>100)&(fr<1000)]**2).mean()))
    return f'{len(y)/24000:.2f}s f0 {np.median(o) if len(o) else 0:.0f}/{np.percentile(o,95) if len(o) else 0:.0f} clair {ti:.0f}dB | {q.result.text.strip()}'
if __name__=='__main__':
    for p in sys.argv[1:]:
        a,_=sf.read(p); P=prompt(a); b=p.split('/')[-1][:-4]; print(b,'REF',mes(a),flush=True)
        for n,t in (('h',"Hooked! Let's GO!!!"),('b','BURN!!!'),('b2','Buuurn!!!')):
            for ex in (1.0,1.8):
                y=dire(P,t,ex,.8,.4,1,70); f=f'h/{b}_{n}_{ex}.wav'; sf.write(f,y,24000); print(f,mes(y) if len(y)>4000 else 'vide',flush=True)
