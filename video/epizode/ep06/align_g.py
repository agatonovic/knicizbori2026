import numpy as np, json, re
from scipy.signal import butter, sosfiltfilt, find_peaks
x=np.fromfile('g.raw',np.int16).astype(np.float32)/32768; sr=16000
sos=butter(4,[300,2500],btype='band',fs=sr,output='sos'); y=sosfiltfilt(sos,x)
env=np.sqrt(np.convolve(y**2,np.ones(320)/320,'same')); hop=160; e=env[::hop]; t=np.arange(len(e))*hop/sr
edb=20*np.log10(e+1e-6)
pk,_=find_peaks(edb,distance=10,prominence=4,height=np.percentile(edb,35)); P=t[pk]; P=P[(P>0.6)&(P<99.5)]
# pauses: low-energy runs (50ms frames) below 30th pct, >=0.15s
w=800; n=len(x)//w; f=20*np.log10(np.sqrt((y[:n*w].reshape(n,w)**2).mean(1))+1e-9); thr=np.percentile(f,30)
runs=[];i=0
while i<n:
    if f[i]<thr:
        j=i
        while j<n and f[j]<thr: j+=1
        if (j-i)*0.05>=0.15: runs.append(((i)*0.05,j*0.05))
        i=j
    else: i+=1
runs=[r for r in runs if 1<r[0]<99]
L=[l.strip() for l in open('chunks.txt') if l.strip()]
syl=[len(re.findall(r'[аеиоуАЕИОУ]',l)) for l in L]; N=sum(syl); cum=np.concatenate([[0],np.cumsum(syl)])
def tk(k):
    fz=k*(len(P)-1)/N; i=int(np.floor(fz)); r=fz-i; return P[min(i,len(P)-1)]*(1-r)+P[min(i+1,len(P)-1)]*r
exp=[(tk(cum[i]-0.5)+tk(cum[i]))/2 for i in range(1,len(L))]
ends=[L[i-1].rstrip()[-1] in '.?!' for i in range(1,len(L))]
C=[((a+b)/2,b-a,a,b) for a,b in runs]
nb=len(exp)
# DP over boundaries; options: pause j or free(-1). monotone times.
best={(-1,0.75):(0,[])}
states=[(0.75,0,[])]
import itertools
for i in range(nb):
    new=[]
    opts=[(c[0],c[1],c[2],c[3]) for c in C if abs(c[0]-exp[i])<3.0]+[(exp[i],0,exp[i]-0.05,exp[i]+0.05)]
    for (pt,pc,path) in states:
        for (m,d,a,b) in opts:
            if a<=pt+0.8: continue
            rate=syl[i]/(a-pt)
            rp=0 if 3.0<=rate<=6.8 else 25*min(abs(rate-3.0),abs(rate-6.8))
            cost=rp+pc+(m-exp[i])**2/1.0 - (4*d if ends[i] else 2*d) + (1.5 if d==0 else 0)
            new.append((b,cost,path+[(a,b,d)]))
    new.sort(key=lambda s:s[1]); 
    # prune: keep best per end time bucket
    seen={};states=[]
    for s in new:
        k=round(s[0],1)
        if k not in seen: seen[k]=1; states.append(s)
        if len(states)>60: break
s=min(states,key=lambda s:s[1]); path=s[2]
st=[0.75]+[p[1] for p in path]; en=[p[0] for p in path]+[99.35]
out=[]
for i in range(len(L)):
    out.append([round(st[i],2),round(en[i],2),L[i]])
    print(f"{st[i]:6.2f}-{en[i]:6.2f} {syl[i]/(en[i]-st[i]):4.1f} pause{path[i-1][2]:.2f} exp{exp[i-1]:6.2f} {L[i][:48]}" if i else f"{st[i]:6.2f}-{en[i]:6.2f} {L[i][:48]}")
json.dump(out,open('goca_subs.json','w'),ensure_ascii=False)
