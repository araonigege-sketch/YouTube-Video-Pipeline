import subprocess,numpy as np
x=np.frombuffer(subprocess.run('ffmpeg -v error -i renders/belief-files-new-look-test.mp4 -vf scale=160:90,format=gray -f rawvideo -',shell=True,capture_output=True).stdout,'u1').reshape(-1,90,160).astype('f4')
d=abs(np.diff(x,axis=0)).mean((1,2));m=x.mean((1,2));print(len(x),'frames; biggest changes',[(round((i+1)/30,2),round(float(d[i]),1)) for i in np.argsort(d)[::-1][:10]]);print('frozen',int((d<.02).sum()),'dark<6',int((m<6).sum()))
dd=np.diff(m);print('flicker frames',[round(i/30,2) for i in range(1,len(dd)) if dd[i]*dd[i-1]<0 and min(abs(dd[i]),abs(dd[i-1]))>1.5])
