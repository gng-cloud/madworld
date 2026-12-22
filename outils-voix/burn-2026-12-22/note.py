import sys,os,glob; os.chdir('/root/w')
import numpy as np,soundfile as sf,parselmouth as pm,sherpa_onnx as s
from scipy.signal import resample_poly
d='sherpa-onnx-whisper-base.en/base.en-'; r=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
def note(f):
    y,q=sf.read(f); y=y/(abs(y).max()+1e-9); t=r.create_stream(); z=np.concatenate([np.zeros(8000),resample_poly(y,2,3),np.zeros(8000)]).astype(np.float32); t.accept_waveform(16000,z); r.decode_stream(t)
    S=pm.Sound(y,q); P=S.to_pitch_ac(pitch_floor=90,pitch_ceiling=650,time_step=.005); f0=P.selected_array['frequency']; F=S.to_formant_burg(time_step=.005,max_number_of_formants=5,maximum_formant=5000 if np.median(f0[f0>0] if (f0>0).any() else [0])<330 else 5500); ts=P.xs()
    e=np.array([np.sqrt((y[max(0,int((u-.01)*q)):int((u+.01)*q)]**2).mean()) for u in ts]); k=(f0>0)&(e>e.max()*.4); f3=np.array([F.get_value_at_time(3,u) for u in ts[k]]); X=abs(np.fft.rfft(y))**2; H=np.fft.rfftfreq(len(y),1/q); b=lambda a,c:X[(H>=a)&(H<c)].sum()
    return t.result.text.strip(),len(y)/q,np.median(f0[k]) if k.any() else 0,f0[k].max() if k.any() else 0,np.nanpercentile(f3,25) if k.any() else 0,10*np.log10(b(1000,4000)/b(100,1000))
if __name__=='__main__':
    for f in sorted(sum([glob.glob(a) for a in sys.argv[1:]],[])): n=note(f); print(os.path.basename(f)[:-4],repr(n[0]),'%.2fs f0 %d max %d F3 %d clarte %.1f'%n[1:])
