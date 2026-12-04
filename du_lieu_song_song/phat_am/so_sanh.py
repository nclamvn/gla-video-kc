import librosa, numpy as np, json
y,sr=librosa.load('take1.mp3',sr=16000)
P=[('3,5 m',(0.0,1.04),(1.6,2.5)),('12 500 đồng',(3.08,4.96),(5.0,6.2)),('2/3',(7.04,8.24),(8.32,9.4)),
('5 cm²',(9.68,11.2),(11.36,12.6)),('60 km/giờ',(13.12,15.12),(15.16,16.9)),('8 giờ 15 phút',(17.28,18.96),(19.0,20.64)),
('105',(20.72,22.08),(22.12,23.3)),('74%',(23.64,25.2),(25.24,26.6)),('1 008',(26.88,28.72),(28.76,30.3))]
def seg(a,b):
    s=y[int(a*sr):int(b*sr)]; s,_=librosa.effects.trim(s,top_db=30); return s
def feat(s):
    m=librosa.feature.mfcc(y=s,sr=sr,n_mfcc=20); m=(m-m.mean(1,keepdims=True))/(m.std(1,keepdims=True)+1e-6); return m
def dist(a,b):
    D,wp=librosa.sequence.dtw(feat(a),feat(b),metric='euclidean'); return D[-1,-1]/len(wp)
W=[seg(*p[1]) for p in P]; N=[seg(*p[2]) for p in P]
res=[]
for i,p in enumerate(P):
    same=dist(W[i],N[i]); others=[dist(W[i],N[j]) for j in range(len(P)) if j!=i]
    res.append((p[0],round(len(W[i])/sr,2),round(len(N[i])/sr,2),round(same,2),round(min(others),2),round(np.median(others),2)))
for r in res: print(r)
