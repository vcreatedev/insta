import numpy as np, wave
SR=48000; END=25.4
out=np.zeros(int(SR*END))
def env(n,a=.002,d=.08):
    t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def add(t,s,g):
    i=int(t*SR); s=s[:len(out)-i]; out[i:i+len(s)]+=s*g
def tone(f,dur,d):
    n=int(SR*dur); t=np.arange(n)/SR; return np.sin(2*np.pi*f*t)*env(n,.002,d)
def click(): 
    n=int(SR*.05); return (np.random.randn(n)*.5+np.sin(2*np.pi*2400*np.arange(n)/SR))*env(n,.0005,.008)
def whoosh(dur=.45):
    n=int(SR*dur); x=np.random.randn(n); 
    # simple lowpass sweep via moving average of varying size
    y=np.convolve(x,np.ones(12)/12,'same'); t=np.arange(n)/n
    return y*np.sin(np.pi*t)**2
np.random.seed(3)
# website sections dropping: soft ticks
for i in range(6): add(.85+i*.14, tone(1400,.08,.02),.12)
add(1.7, tone(880,.4,.12)+tone(1320,.4,.1)*.5,.22)   # price slab
for i in range(10): add(5.73+i*.085, click(),.12)      # slots appear
for k,t in enumerate([8.77,8.92,9.07,9.22,9.37,9.52]):  # bookings
    add(t, click(),.28); add(t, tone(1046*(1+k*.06),.25,.07),.16)
add(10.45, tone(660,.7,.25)+tone(990,.7,.2)*.6,.3)       # 4 slots accent
add(10.45, click(),.3)
add(12.5-.2, whoosh(.4),.18)
add(16.2-.3, whoosh(.5),.2)                               # into phone card
add(16.2, tone(1318,.6,.2)+tone(1760,.6,.15)*.4,.18)
add(19.0-.2, whoosh(.4),.15)
add(22.25, tone(784,.9,.3)+tone(1175,.9,.25)*.5,.2)       # logo
out=np.clip(out,-1,1)
w=wave.open('sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
