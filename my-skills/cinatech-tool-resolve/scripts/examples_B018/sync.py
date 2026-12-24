# where does the approved speech sit in the finished file? cross-correlation, plus correlation with the rejected model voice
import subprocess,sys,numpy as np
def a(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
R='G:/Movie/E001_tools_lab_1540/v26_READY_B018/'; x=a(sys.argv[1])
for n,f in (('approved',R+'Audio1_dialogue.wav'),('model',R+'take_720p_flash_T04/B018_720p_flash_T04.mp4')):
    y=a(f); m=min(len(x),len(y)); X,Y=x[:m]-x[:m].mean(),y[:m]-y[:m].mean(); c=np.fft.irfft(np.fft.rfft(X,2*m)*np.conj(np.fft.rfft(Y,2*m))); i=int(np.abs(c).argmax()); l=i if i<m else i-2*m
    print(n,'lag ms',round(l/16,1),'corr',round(float(abs(c[i])/np.sqrt((X**2).sum()*(Y**2).sum())),3))
