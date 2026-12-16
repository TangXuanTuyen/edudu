"""Tạo nhạc nền Noel không lời (hộp nhạc + đệm nhẹ) cho Eduedu.

Giai điệu là các bài Giáng sinh thuộc phạm vi công cộng (public domain):
  Silent Night (Franz Gruber, 1818), Jingle Bells (James Lord Pierpont, 1857),
  We Wish You a Merry Christmas (dân ca Anh, thế kỷ 16), Deck the Halls (dân ca xứ Wales).
Phần phối khí và âm thanh do chính script này tổng hợp (không dùng bản ghi âm nào).
Chạy: python3 tao-nhac.py out.wav  rồi  ffmpeg -i out.wav -ac 1 -b:a 64k noel-nhac-nen.mp3
"""
import sys, wave
import numpy as np

SR = 32000
NOTE = {'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}
def midi(n):
    if n is None: return None
    name, octv = n[:-1], int(n[-1])
    return 12*(octv+1)+NOTE[name]
def hz(m): return 440.0*2**((m-69)/12)

CH = {  # chord tones (pitch classes as note names), root first
 'C':['C','E','G'], 'F':['F','A','C'], 'G':['G','B','D'], 'G7':['G','B','D','F'],
 'D':['D','F#','A'], 'D7':['D','F#','A','C'], 'A':['A','C#','E'], 'A7':['A','C#','E','G'],
 'B7':['B','D#','F#','A'], 'Em':['E','G','B'], 'Am':['A','C','E'],
}

def parse(s):
    out=[]
    for tok in s.split():
        n,d=tok.split(':'); out.append((None if n=='-' else n, float(d)))
    return out

# ---- tunes: melody "note:beats", chords "name:beats" ----
silent = dict(beat=0.2, mel=parse("""
G4:3 A4:1 G4:2 E4:6  G4:3 A4:1 G4:2 E4:6  D5:4 D5:2 B4:6  C5:4 C5:2 G4:6
A4:4 A4:2 C5:3 B4:1 A4:2  G4:3 A4:1 G4:2 E4:6  A4:4 A4:2 C5:3 B4:1 A4:2  G4:3 A4:1 G4:2 E4:6
D5:4 D5:2 F5:3 D5:1 B4:2  C5:6 E5:6  C5:3 G4:1 E4:2 G4:3 F4:1 D4:2  C4:12"""),
 ch=parse("C:12 C:12 G7:12 C:12 F:12 C:12 F:12 C:12 G7:12 C:12 C:6 G7:6 C:12"), up=12)

jingle = dict(beat=0.56, mel=parse("""
E5:1 E5:1 E5:2  E5:1 E5:1 E5:2  E5:1 G5:1 C5:1.5 D5:0.5  E5:4
F5:1 F5:1 F5:1.5 F5:0.5  F5:1 E5:1 E5:1 E5:0.5 E5:0.5  E5:1 D5:1 D5:1 E5:1  D5:2 G5:2
E5:1 E5:1 E5:2  E5:1 E5:1 E5:2  E5:1 G5:1 C5:1.5 D5:0.5  E5:4
F5:1 F5:1 F5:1.5 F5:0.5  F5:1 E5:1 E5:1 E5:0.5 E5:0.5  G5:1 G5:1 F5:1 D5:1  C5:4"""),
 ch=parse("C:4 C:4 C:4 C:4 F:4 C:4 D7:4 G7:4 C:4 C:4 C:4 C:4 F:4 C:4 G7:4 C:4"), up=0)

wish = dict(beat=0.5, mel=parse("""
D4:1  G4:1 G4:0.5 A4:0.5 G4:0.5 F#4:0.5  E4:1 E4:1 E4:1  A4:1 A4:0.5 B4:0.5 A4:0.5 G4:0.5  F#4:1 D4:1 D4:1
B4:1 B4:0.5 C5:0.5 B4:0.5 A4:0.5  G4:1 E4:1 D4:0.5 D4:0.5  E4:1 A4:1 F#4:1  G4:3"""),
 ch=parse("-:1 G:3 C:3 A7:3 D:3 B7:3 Em:3 C:1 D:2 G:3"), up=12)

deck = dict(beat=0.5, mel=parse("""
D5:1.5 C5:0.5 B4:1 A4:1  G4:1 A4:1 B4:1 G4:1  A4:0.5 B4:0.5 C5:0.5 A4:0.5 B4:1.5 A4:0.5  G4:1 F#4:1 G4:2
D5:1.5 C5:0.5 B4:1 A4:1  G4:1 A4:1 B4:1 G4:1  A4:0.5 B4:0.5 C5:0.5 A4:0.5 B4:1.5 A4:0.5  G4:1 F#4:1 G4:2
A4:1.5 B4:0.5 C5:1 A4:1  B4:1.5 C5:0.5 D5:1 A4:1  B4:0.5 C#5:0.5 D5:1 E5:0.5 F#5:0.5 G5:1  F#5:1 E5:1 D5:2
D5:1.5 C5:0.5 B4:1 A4:1  G4:1 A4:1 B4:1 G4:1  E5:0.5 E5:0.5 E5:0.5 E5:0.5 D5:1.5 C5:0.5  B4:1 A4:1 G4:2"""),
 ch=parse("G:4 G:4 D7:4 G:2 D:1 G:1 G:4 G:4 D7:4 G:2 D:1 G:1 D:4 G:2 D:2 A:2 D:2 A7:2 D:2 G:4 G:4 C:2 G:2 G:1 D:1 G:2"), up=0)

def musicbox(f, dur, vel):
    n=int(SR*min(dur+1.6,3.2)); t=np.arange(n)/SR
    env=np.exp(-t/0.9)*np.minimum(1,t/0.004)
    s=np.sin(2*np.pi*f*t)+0.22*np.exp(-t/0.25)*np.sin(2*np.pi*2*f*t)+0.07*np.exp(-t/0.12)*np.sin(2*np.pi*3.01*f*t)
    return vel*env*s
def glock(f, dur, vel):
    n=int(SR*1.4); t=np.arange(n)/SR
    return vel*np.exp(-t/0.35)*np.minimum(1,t/0.002)*(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/0.1))
def pad(freqs, dur, vel):
    n=int(SR*(dur+0.8)); t=np.arange(n)/SR
    env=np.minimum(1,t/0.45)*np.where(t<dur,1,np.exp(-(t-dur)/0.3))
    s=np.zeros(n)
    for f in freqs:
        for d in (0.997,1.003):
            s+=np.sin(2*np.pi*f*d*t)+0.15*np.sin(2*np.pi*2*f*d*t)
    return vel*env*s/len(freqs)
def bass(f, dur, vel):
    n=int(SR*(dur+0.5)); t=np.arange(n)/SR
    env=np.minimum(1,t/0.02)*np.exp(-t/max(0.6,dur*0.6))
    return vel*env*(np.sin(2*np.pi*f*t)+0.2*np.sin(2*np.pi*2*f*t))

def render(tune, track, start, tempo_scale=1.0, sparkle=True):
    b=tune['beat']*tempo_scale; pos=start
    for i,(n,d) in enumerate(tune['mel']):
        if n:
            m=midi(n)+tune['up']; f=hz(m); k=int(pos*SR)
            v=musicbox(f,d*b,0.32); track[k:k+len(v)]+=v[:len(track)-k]
            if sparkle and d>=2*(1 if tune['beat']>0.4 else 3):
                g=glock(hz(m+12),d*b,0.05); track[k:k+len(g)]+=g[:len(track)-k]
        pos+=d*b
    end=pos; pos=start
    for name,d in tune['ch']:
        if name:
            tones=CH[name]; root=tones[0]
            fr=[hz(48+((NOTE[x]-0)%12)+ (12 if NOTE[x]<5 else 0)) for x in tones[:3]]
            k=int(pos*SR); v=pad(fr,d*b,0.11); track[k:k+len(v)]+=v[:len(track)-k]
            bf=hz(36+NOTE[root]); v=bass(bf,d*b,0.16); track[k:k+len(v)]+=v[:len(track)-k]
        pos+=d*b
    return end

def reverb(x):
    n=int(SR*2.2); t=np.arange(n)/SR
    rng=np.random.default_rng(7); ir=rng.standard_normal(n)*np.exp(-t/0.55); ir[:int(SR*0.02)]=0; ir/=np.sqrt((ir**2).sum())
    L=len(x)+n; N=1<<(L-1).bit_length()
    w=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N)[:len(x)]
    return x*0.8+w*0.35

order=[(silent,1.0),(jingle,1.0),(wish,1.05),(wish,1.05),(deck,1.0),(silent,1.12)]
total=4+sum(sum(d for _,d in t['mel'])*t['beat']*s+2.0 for t,s in order)
track=np.zeros(int(SR*total)); pos=0.6
for t,s in order: pos=render(t,track,pos,s)+2.0
track=track[:int(SR*(pos+1.0))]
track=reverb(track)
fade=int(SR*1.0); track[-fade:]*=np.linspace(1,0,fade)
track=track/np.max(np.abs(track))*0.7
pcm=(track*32767).astype(np.int16)
with wave.open(sys.argv[1] if len(sys.argv)>1 else 'out.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('seconds', len(pcm)/SR)
