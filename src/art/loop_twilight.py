import numpy as np, random, math, subprocess, os
from PIL import Image, ImageDraw, ImageFilter
W,H=1920,1080; FPS=25; LOOP=24; N=FPS*LOOP
R=random.Random(42); rng=np.random.default_rng(42)
# ---------- nebo: sumrak kao na fotografiji
t=np.linspace(0,1,H)[:,None]
stops=[(0.00,(5,8,26)),(0.35,(14,24,66)),(0.60,(40,44,108)),(0.72,(68,52,112)),(0.78,(130,72,96)),(0.82,(205,110,62)),(0.86,(150,70,50)),(1.0,(30,18,22))]
sky=np.zeros((H,W,3),np.float32)
for (t0,c0),(t1,c1) in zip(stops,stops[1:]):
    m=((t>=t0)&(t<=t1)).astype(np.float32); f=np.clip((t-t0)/(t1-t0),0,1)
    sky+=m[...,None]*(np.array(c0)+(np.array(c1)-np.array(c0))*f[...,None])
# blagi šum (zrnasto nebo kao na fotografiji)
sky+=rng.normal(0,1.6,(H,W,1))
base=Image.fromarray(np.clip(sky,0,255).astype(np.uint8))
d=ImageDraw.Draw(base)
def star_col():
    return R.choice([(255,255,255)]*5+[(200,215,255)]*3+[(255,235,200)]*2+[(255,200,160)])
# slabe zvijezde (statične)
for i in range(5000):
    x,y=R.random()*W,(R.random()**1.15)*H*0.8
    fade=1-max(0,(y/H-0.55)/0.3)          # bliže horizontu slabije
    b=R.uniform(0.15,0.55)*fade
    c=tuple(int(v*b) for v in star_col()); d.point((x,y),fill=c)
# sjajne zvijezde koje trepere (crtamo po kadru)
bright=[]
for i in range(320):
    x,y=R.random()*W,(R.random()**1.3)*H*0.75
    m=R.random()**4; bright.append([x,y,0.8+m*2.2,0.45+0.55*m,star_col(),R.random()*6.28,R.choice([1,2,3])])
# Orion (stvarne relativne pozicije zvijezda, bez linija i natpisa)
ox,oy,sc=820,330,2.1
orion=[(0,0,4.2,(255,160,100)),(118,-20,3.2,(220,230,255)),(30,92,2.8,(230,235,255)),(52,100,3.0,(230,235,255)),(74,108,2.9,(230,235,255)),
       (8,190,3.0,(230,235,255)),(140,175,4.3,(190,210,255)),(62,140,2.0,(255,190,215))]
for dx,dy,s,c in orion:
    bright.append([ox+dx*sc,oy+dy*sc,s,1.0,c,R.random()*6.28,1])
# ---------- planine + svjetla sela (prednji plan, statično)
fg=Image.new('RGBA',(W,H),(0,0,0,0)); fd=ImageDraw.Draw(fg)
def ridge(base_y,amp,seed,col,blur=0):
    rr=random.Random(seed); ph=[rr.random()*6.28 for _ in range(5)]
    pts=[]
    for i in range(401):
        x=i/400
        v=sum(math.sin(x*f*6.28+ph[k])/(k+1)**1.0 for k,f in enumerate([1.3,2.7,5.9,11.3,23])) + 0.25*sum(abs(math.sin(x*f*6.28+ph[k%5]*1.7)) for k,f in enumerate([47,89,151]))
        pts.append((x*W, base_y-amp*(0.5+0.35*v)))
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(lay).polygon(pts+[(W,H),(0,H)],fill=col)
    if blur: lay=lay.filter(ImageFilter.GaussianBlur(blur))
    fg.alpha_composite(lay)
ridge(H-165,120,7,(34,24,44,255),3)
ridge(H-95,120,11,(12,10,18,255),1)
ridge(H-40,90,13,(4,4,7,255))
lights=[(R.uniform(150,1800),R.uniform(H-45,H-12),R.random()*6.28) for _ in range(9)]
# ---------- kadrovi
os.makedirs('frames',exist_ok=True)
for f in range(N):
    ph=2*math.pi*f/N
    img=base.copy(); dd=ImageDraw.Draw(img,'RGBA')
    for x,y,s,b,c,p,k in bright:
        tw=0.75+0.25*math.sin(k*ph+p)          # periodično treperenje -> savršen loop
        bb=b*tw; r=s*(0.9+0.1*tw)
        cc=tuple(int(v*bb) for v in c)
        dd.ellipse([x-r*2.6,y-r*2.6,x+r*2.6,y+r*2.6],fill=(*cc,int(30+40*(s>2.5))))
        dd.ellipse([x-r,y-r,x+r,y+r],fill=(*cc,255))
    # zvijezda padalica (jednom po loopu, od 8. do 9. sekunde)
    tt=f/FPS
    if 8.0<=tt<=8.9:
        q=(tt-8.0)/0.9; x0,y0=1350,120; x1,y1=1650,300
        hx,hy=x0+(x1-x0)*q,y0+(y1-y0)*q; tx,ty=x0+(x1-x0)*max(0,q-0.25),y0+(y1-y0)*max(0,q-0.25)
        al=int(255*math.sin(math.pi*q)); dd.line([(tx,ty),(hx,hy)],fill=(255,255,240,al),width=3)
    img=img.convert('RGBA'); img.alpha_composite(fg)
    ld=ImageDraw.Draw(img,'RGBA')
    for x,y,p in lights:
        a=int(150+60*math.sin(3*ph+p)); ld.ellipse([x-1.2,y-1.2,x+1.2,y+1.2],fill=(255,200,120,a)); ld.ellipse([x-4,y-4,x+4,y+4],fill=(255,170,90,a//8))
    img.convert('RGB').save(f'frames/{f:04d}.jpg',quality=94)
subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i','frames/%04d.jpg','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','loop_sumrak.mp4'],check=True)
print('ok')
