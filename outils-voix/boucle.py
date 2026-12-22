import sys,subprocess,numpy as np
SR=22050; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
h=256; W=np.hanning(1024).astype(np.float32); S=np.log1p(20*np.abs(np.array([np.fft.rfft(a[i:i+1024]*W)[:200] for i in range(0,len(a)-1024,h)])))
S/=np.linalg.norm(S,axis=1,keepdims=True)+1e-6; fps=SR/h; L=int(4*fps); best=[]
for te in np.arange(int(108*fps),int(122*fps),8):
    A=S[te-L//2:te+L//2]
    for ts in range(int(4*fps),int(50*fps)):
        pass
    M=S[int(4*fps)-L//2:int(50*fps)+L//2]; sc=np.zeros(int(46*fps))
    D=M@A.T
    for k in range(len(sc)): sc[k]=np.trace(D[k:k+L]) / L
    k=int(sc.argmax()); best.append((sc[k],te,k+int(4*fps)))
best.sort(reverse=True)
for s,te,ts in best[:6]:
    # recalage à l'échantillon près
    i,j=te*h,ts*h; n=SR; x=a[i-n:i+n]; c=[float(np.dot(x,a[j+d-n:j+d+n])/np.linalg.norm(x)/np.linalg.norm(a[j+d-n:j+d+n])) for d in range(-300,301)]; d=int(np.argmax(c))-300
    print(f'{s:.3f} fin {i/SR:.4f} debut {(j+d)/SR:.5f} boucle {(i-j-d)/SR:.4f}s corr {max(c):.3f}')
