import numpy as np, wave
SR=48000; O=0.30; TAG=85.30; DUR=92.17
out=np.zeros(int(SR*(DUR+1)))
rng=np.random.default_rng(7)
def add(sig,t,g=1.0):
    i=int((t+O)*SR); n=min(len(sig),len(out)-i)
    if n>0: out[i:i+n]+=sig[:n]*g
def lp(x,a):  # one-pole lowpass, a in (0,1)
    y=np.zeros_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
def env(n,att,dec):
    t=np.arange(n)/SR; return np.minimum(1,t/max(att,1e-4))*np.exp(-t/dec)
def click(f=2400,d=0.012):
    n=int(SR*d); t=np.arange(n)/SR; return np.sin(2*np.pi*f*t)*env(n,0.0005,0.003)
def ticks(t0,dur,rate=22,g=0.18):
    k=int(dur*rate)
    for j in range(k): add(click(2600+rng.uniform(-150,150)),t0+j/rate,g*(0.6+0.4*(1-j/k)))
def whoosh(t,d=0.55,g=0.32,up=True):
    n=int(SR*d); x=rng.standard_normal(n)
    a=np.linspace(0.04,0.25,n) if up else np.linspace(0.25,0.04,n)
    y=np.zeros(n); s=0
    for i in range(n): s+=a[i]*(x[i]-s); y[i]=s
    e=np.sin(np.pi*np.linspace(0,1,n))**2
    add(y*e/np.max(np.abs(y))*g,t)
def thud(t,g=0.55):
    n=int(SR*0.7); tt=np.arange(n)/SR; f=70*np.exp(-tt*3)+42
    ph=2*np.pi*np.cumsum(f)/SR; y=np.sin(ph)*env(n,0.002,0.18)
    nz=lp(rng.standard_normal(n),0.08)*env(n,0.001,0.02)*0.6
    add((y+nz)*g,t)
def pop(t,f=880,g=0.16):
    n=int(SR*0.09); tt=np.arange(n)/SR; y=np.sin(2*np.pi*(f*tt+ 300*tt*tt))*env(n,0.002,0.025); add(y*g,t)
def swipe(t,g=0.12):
    n=int(SR*0.26); x=rng.standard_normal(n); y=x-lp(x,0.3); e=np.sin(np.pi*np.linspace(0,1,n))**3; add(y*e*g,t)
def shimmer(t,d,g=0.10):
    n=int(SR*d); tt=np.arange(n)/SR; y=np.zeros(n)
    for f in (1318.5,1975.5,2637.0): y+=np.sin(2*np.pi*f*tt+rng.uniform(0,6))
    y*= (np.sin(np.pi*np.linspace(0,1,n))**2)*(0.5+0.5*np.sin(2*np.pi*7*tt)); add(y/3*g,t)
def hit(t,g=0.5):
    n=int(SR*2.2); tt=np.arange(n)/SR
    y=sum(np.sin(2*np.pi*f*tt)*a for f,a in ((98,1),(196,.5),(294,.25),(392,.12)))*env(n,0.004,0.7)
    add(y*g/1.9,t)

# scenes
for t in (8.35,20.95,33.2,54.2,72.75,79.25): swipe(t)
# s1
whoosh(0.1,0.6,0.25); ticks(0.3,3.2,22,0.16); thud(3.7,0.5); whoosh(5.4,0.5,0.28); thud(5.6,0.45)
# s2
pop(8.6,660); pop(12.4,880); pop(13.3,990); pop(14.3,1100); whoosh(16.8,0.5,0.22); pop(17.3,1320); thud(18.6,0.35)
# s3
thud(21.2,0.45)
for i,a in enumerate((24.27,25.84,27.34,28.78)): pop(a,780+i*110)
pop(30.6,1250,0.14)
# s4
whoosh(33.2,0.7,0.25); pop(33.5,880); pop(35.5,990); whoosh(38.1,0.6,0.2); pop(38.3,1100)
pop(41.6,780); ticks(43.2,2.1,22,0.15); pop(48.3,880); ticks(50.0,2.3,22,0.15); thud(52.4,0.4)
# s5
for t in (54.5,55.9,57.3,59.5,60.5,61.3,62.5,63.0,63.5): pop(t,700+ (t*37)%500,0.14)
thud(65.95,0.4); pop(68.37,880); pop(69.65,990); thud(71.09,0.45)
# s6
for i in range(15): pop(73.0+i*0.08,600+i*45,0.08)
for t in (74.6,75.5,76.4,77.6): pop(t,1320,0.12)
# s7
whoosh(79.3,0.6,0.25); pop(81.3,880); thud(82.8,0.35)
# OUTRO
whoosh(TAG-0.3,0.6,0.25); shimmer(TAG+0.2,1.3); shimmer(TAG+1.95,1.8); hit(TAG+3.75,0.55)
out=out/max(1e-9,np.max(np.abs(out)))*0.7
w=wave.open('sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
