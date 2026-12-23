"""music.py <plan.json> <out.wav>  Makes the soundtrack in code at 120 beats a minute, from the film's own plan. No samples, so nothing to license."""
import numpy as np, sys, json
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
from scipy.io import wavfile
PLAN=json.load(open(sys.argv[1]));SR=48000;D=float(PLAN['duration']);N=int(SR*D);rng=np.random.default_rng(7)
def bus(): return np.zeros((N,2))
def put(b,x,t,g=1,pan=0):
    i=int(t*SR); 
    if i>=N: return
    x=x[:N-i]; b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.414; b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.414
def T(d): return np.arange(int(d*SR))/SR
def filt(x,f,k='low',o=2): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
f=lambda m:440*2**((m-69)/12)
def saw(fr,t):
    y=0
    for d in(-.006,0,.007):
        p=rng.random(); y=y+2*((fr*(1+d)*t+p)%1)-1
    return y/3
def pluck(m,d=.5,br=2600):
    t=T(d);x=saw(f(m),t);a=filt(x,br)*np.exp(-t*16);b=filt(x,700)*np.exp(-t*6);return (a+b*.8)*np.minimum(1,t/.003)
def bell(m,d=1.6):
    t=T(d);return (np.sin(2*np.pi*f(m)*t+1.2*np.exp(-t*7)*np.sin(2*np.pi*f(m)*3.01*t))*np.exp(-t*3.4))*np.minimum(1,t/.002)
def kick():
    t=T(.34);return np.sin(2*np.pi*(47*t+ 95*(1-np.exp(-t*34))/34))*np.exp(-t*9)*np.minimum(1,t/.001)
def noise(d,lo,hi,dec): 
    t=T(d);return filt(filt(rng.standard_normal(len(t)),lo,'high'),hi)*np.exp(-t*dec)
def clap(): 
    x=noise(.22,900,7000,20)
    for o in(.011,.022): i=int(o*SR); x[i:]+=noise(.22,900,7000,24)[:len(x)-i]*.7
    return x
def click():
    t=T(.05);return noise(.05,1500,9000,220)*1.2+np.sin(2*np.pi*1900*t)*np.exp(-t*190)*.35
dr,mu,bs,fx=bus(),bus(),bus(),bus()
S=PLAN['scenes']
# each scene is quiet, soft (tune, no drums), beat or end. A scene can say so itself with music:'...'
kinds=[];started=False
for i,s in enumerate(S):
    k=s.get('music') or ('end' if s['type']=='end' else 'quiet' if s['type'] in('words','sheet') and not started else 'soft' if s['type']=='words' else 'beat')
    started=started or k in('beat','soft');kinds.append(k)
beat0=next((s['at'] for s,k in zip(S,kinds) if k in('beat','soft')),D)
end0=next((s['at'] for s,k in zip(S,kinds) if k=='end'),D)
def kind(t):
    return next((k for s,k in zip(S,kinds) if s['at']-1e-6<=t<s['at']+s['for']-1e-6),'end')
# opening: a few bells and slow ticks, then a build that ends exactly on the first beat. No gap: silence there sounds like a fault
build=min(2.5,beat0)
for t,m_ in((0,57),(.3,62),(.44,64),(.58,66),(.72,69)):
    if t<beat0-.5: put(mu,bell(m_,1.6),t,.13)
if beat0>.5:
    t=T(beat0)
    for m_ in(50,57,62): put(mu,filt(saw(f(m_),t),650)*np.minimum(1,t/.3)*np.minimum(1,(beat0-t)/.25),0,.045)
    n=int(build/.125)
    for k in range(n):
        p=k/max(1,n-1);put(mu,pluck([57,61,64,69,64,61][k%6]+(12 if p>.6 else 0),.4,500+2300*p**1.5),beat0-build+k*.125,.05+.14*p**1.3,.4*np.sin(k*1.7))
    r=min(1.5,build);x=rng.standard_normal(int(r*SR));put(fx,filt(filt(x,1800,'high'),10000)*np.linspace(0,1,len(x))**2.5,beat0-r,.085)
# the tune: D, Bm, G, A in two-second bars that start on the first beat
CH={'D':[50,57,61,64,66],'B':[47,54,57,62,64],'G':[43,55,59,62,66],'A':[45,57,59,61,64]};pumps=[]
for b in range(int(np.ceil(max(0,end0-beat0)/2))):
    s=beat0+2*b;n=CH['DBGA'[b%4]];d=min(2.3,end0-s+.1);t=T(d);e=np.minimum(1,t/.15)*np.minimum(1,(d-t)/.3)
    for m_ in n[1:]: put(mu,filt(saw(f(m_),t),900)*e,s,.05,.6*(-1)**m_)
    for k in range(16):
        t=s+k*.125
        if t>=end0-.01: break
        q=kind(t)!='beat';up=n[1:]+[n[1]+12,n[2]+12]
        if k%2==0 or (not q and b>=4 and k%4==3): put(mu,pluck(up[(k*3//2)%len(up)]+12,.5,1500 if q else 3000),t,.17 if k%4 else .21,.45*np.sin(k*1.7))
        if k in(0,6,11):
            for m_ in n[1:]: put(mu,pluck(m_,.7,1100 if q else 2200),t,.085,.3*(m_%3-1))
        if q: continue
        if k%4==0: put(dr,kick(),t,.72);pumps.append(t)
        if k%4==2: put(dr,noise(.09,7000,15000,55),t,.17,.15)
        if k%2==1: put(dr,noise(.04,8000,15000,120),t,.06,-.2)
        if k in(4,12) and b: put(dr,clap(),t,.17)
        if k in(0,3,6,10,14):
            tt=T(.23);put(bs,(np.sin(2*np.pi*f(n[0]-12)*tt)+.35*np.sin(2*np.pi*f(n[0])*tt))*np.minimum(1,tt/.006)*np.minimum(1,(.23-tt)/.05),t,.30)
# a rise and a bright hit each time the beat comes back
for i,(s,k) in enumerate(zip(S,kinds)):
    if k=='beat' and (i==0 or kinds[i-1]!='beat'):
        put(fx,noise(1.4,5000,14000,4),s['at'],.09)
        if i and kinds[i-1]=='soft': x=rng.standard_normal(int(.45*SR));put(fx,filt(filt(x,2500,'high'),11000)*np.linspace(0,1,len(x))**3,s['at']-.45,.06)
    if s.get('typing'):
        a,b=s['typing']
        for j in range(int((b-a)/.032)): put(fx,noise(.02,1800,6000,260),a+j*.032+.006*rng.random(),.15*(.7+.6*rng.random()),.15*rng.standard_normal())
    for t in s.get('clicks') or []: put(fx,click(),t,.55)
# the logo lands on one open chord that rings out
if end0<D:
    d=min(2.8,D-end0);t=T(d)
    for m_,o in((38,0),(50,0),(57,.02),(62,.04),(66,.06),(69,.08),(74,.1)): put(mu,bell(m_,3),end0+o,.17)
    for m_ in(50,57,62,66): put(mu,filt(saw(f(m_),t),1000)*np.exp(-t*1.4)*np.minimum(1,t/.02),end0,.07)
    put(dr,kick(),end0,.6)
# dip the music a little under each kick
g=np.ones(N)
for t in pumps: i=int(t*SR);w=min(int(.3*SR),N-i);g[i:i+w]=np.minimum(g[i:i+w],(.42+.58*np.linspace(0,1,int(.3*SR))**.7)[:w])
mu*=g[:,None];bs*=(.35+.65*g)[:,None]
ir=np.stack([filt(rng.standard_normal(int(1.7*SR)),5500)*np.exp(-T(1.7)*4.2) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(mu[:,c]*1+dr[:,c]*.06,ir[:,c])[:N] for c in(0,1)],1)
wet=filt(wet,250,'high')
m=mu+bs+dr+fx+wet*.32
fade=np.ones(len(m));w=int(.9*SR);fade[-w:]=np.cos(np.linspace(0,np.pi/2,w))**2;m*=fade[:,None]
def lufs(x):
    b,a=[1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585]
    y=lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],lfilter(b,a,x,axis=0),axis=0)
    w,h=int(.4*SR),int(.1*SR);p=np.array([(y[i:i+w]**2).mean(0).sum() for i in range(0,len(y)-w,h)]);L=-.691+10*np.log10(p+1e-12)
    p1=p[L>-70];r=-.691+10*np.log10(p1.mean())-10;return -.691+10*np.log10(p[(L>-70)&(L>r)].mean())
for _ in range(4):
    m*=10**((-15.5-lufs(m))/20); m=np.tanh(m/.84*1.0)*.84
print('loudness %.1f LUFS, peak %.1f dB'%(lufs(m),20*np.log10(abs(m).max())))
w=int(.5*SR);lv=[10*np.log10((m[i:i+w]**2).mean()+1e-12) for i in range(0,len(m)-w,w)]
print('sections:',' '.join('%s@%.1f'%(k,s['at']) for s,k in zip(S,kinds)))
last=S[-1]['at'];gaps=[i/2 for i,x in enumerate(lv) if x<-42 and i/2<last]
print('QUIET GAPS at (s):' if gaps else 'no silent gaps',*gaps)
wavfile.write(sys.argv[2],SR,(m*32767).astype(np.int16))
