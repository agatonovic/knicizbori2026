import numpy as np, wave
SR=48000; O=0.30; TAG=121.90; DUR=128.77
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

for t in (10.6,27.75,39.1,48.1,65.85,84.75,101.5,108.95): swipe(t)
whoosh(0.0,0.6,0.25); pop(0.3,660); thud(1.6,0.45)
for i in range(25): pop(2.0+i*0.07,700+i*25,0.07)
whoosh(5.8,0.5,0.22); thud(6.4,0.4)
pop(10.9,700); thud(11.3,0.4); whoosh(15.1,0.6,0.2); pop(16.6,880); whoosh(17.5,0.9,0.18); pop(17.6,990); pop(19.0,1100)
pop(21.8,780); ticks(25.2,1.0,22,0.16); thud(26.2,0.45)
pop(28.0,660); pop(30.2,880); pop(31.0,990); pop(31.9,1100); pop(33.6,780); ticks(36.3,1.4,22,0.16); thud(37.7,0.4)
thud(39.3,0.4)
for n in range(25): pop(40.2+n*0.07,600+n*30,0.06)
for i in range(5): pop(45.0+i*0.25,1200,0.1)
pop(48.4,700); pop(51.9,880); thud(53.5,0.35)
for i in range(1,7): pop(54.0+i*0.15,900+i*60,0.1)
pop(55.8,780); pop(60.1,880)
for i in range(6): pop(61.0+i*0.25,1000+i*50,0.09)
whoosh(65.9,0.6,0.22)
for j in range(36): pop(67.0+j*0.11,700+j*15,0.05)
ticks(67.4,3.8,10,0.1); pop(72.7,880); ticks(78.8,2.4,22,0.15); thud(81.2,0.35)
thud(85.0,0.35)
for i,t in enumerate((85.3,85.7,86.0,86.3,86.6,86.9)): whoosh(t+0.1,0.5,0.1)
pop(88.5,1300,0.12); ticks(95.3,1.2,22,0.15); thud(96.5,0.35)
for i in range(6): pop(98.6+i*0.2,1320,0.1)
whoosh(101.7,0.6,0.22)
for i in range(25): pop(102.6+i*0.06,800,0.05)
thud(106.7,0.4)
whoosh(109.0,0.6,0.22); pop(111.3,880); pop(114.6,990); thud(118.0,0.45)
whoosh(TAG-0.3,0.6,0.25); shimmer(TAG+0.2,1.3); shimmer(TAG+1.95,1.8); hit(TAG+3.75,0.55)
out=out/max(1e-9,np.max(np.abs(out)))*0.7
w=wave.open('sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
