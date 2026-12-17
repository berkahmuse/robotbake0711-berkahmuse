#!/usr/bin/env python3
"""Close-up: round orange robot hugging a giant lopsided loaf, teal kitchen.
Procedural PIL, supersampled 2x, deterministic."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter

S=2; W=1024*S
def C(h,a=255):
    h=h.lstrip('#'); return (int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),a)
def mix(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))+(255,)
def rr(d,box,r,**kw): d.rounded_rectangle([v*S for v in box],radius=r*S,**kw)
def ell(d,box,**kw): d.ellipse([v*S for v in box],**kw)
def line(d,pts,fill,w):
    d.line([(x*S,y*S) for x,y in pts],fill=fill,width=int(w*S),joint='curve')
    for x,y in pts: ell(d,[x-w/2,y-w/2,x+w/2,y+w/2],fill=fill)
def soft(img,draw_fn,blur):
    lay=Image.new('RGBA',img.size,(0,0,0,0)); draw_fn(ImageDraw.Draw(lay))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur*S/2)))
def dust(img,cx,cy,rx,ry,alpha,seed,n=10):
    r=random.Random(seed)
    def f(d):
        for _ in range(n):
            x=cx+r.gauss(0,rx*.45); y=cy+r.gauss(0,ry*.45); rad=r.uniform(.3,.65)*min(rx,ry)
            ell(d,[x-rad,y-rad*.7,x+rad,y+rad*.7],fill=(255,250,238,alpha))
    soft(img,f,9)
def specks(img,box,n,seed,amax=200):
    r=random.Random(seed); d=ImageDraw.Draw(img)
    for _ in range(n):
        x=r.uniform(box[0],box[2]); y=r.uniform(box[1],box[3]); rad=r.uniform(1.5,5.5)
        ell(d,[x-rad,y-rad*.75,x+rad,y+rad*.75],fill=(255,250,238,r.randint(60,amax)))

def big_loaf(img,cx,cy,w,h,tilt):
    """Upright-ish boule: one shoulder ballooned, other slumped; 3 slashes."""
    lay=Image.new('RGBA',(W,W),(0,0,0,0)); d=ImageDraw.Draw(lay); pts=[]
    for i in range(140):
        a=2*math.pi*i/140; ca,sa=math.cos(a),math.sin(a)
        x=cx+(w/2)*ca*(1+0.10*sa)          # belly wider low
        if sa<0: y=cy+(h/2)*sa*(1.05-0.38*ca)   # left shoulder high, right slumps
        else:    y=cy+(h/2)*sa*0.82
        x+= -sa*26 if sa<0 else 0
        pts.append((x,y))
    mask=Image.new('L',(W,W),0); ImageDraw.Draw(mask).polygon([(x*S,y*S) for x,y in pts],fill=255)
    grad=Image.new('RGBA',(W,W),(0,0,0,0)); gd=ImageDraw.Draw(grad)
    for yy in range(int((cy-h)*S),int((cy+h)*S)):
        t=max(0,min(1,(yy/S-(cy-h*0.75))/(h*1.5)))
        gd.line([(0,yy),(W,yy)],fill=mix(C('#eda855'),C('#7e4517'),t))
    lay.paste(grad,(0,0),mask); d=ImageDraw.Draw(lay)
    # side shading: dark slumped right, warm glow left shoulder
    def shade(dd):
        ell(dd,[cx+w*0.08,cy-h*0.55,cx+w*0.55,cy+h*0.42],fill=(90,45,12,95))
        ell(dd,[cx-w*0.48,cy-h*0.72,cx-w*0.02,cy-h*0.05],fill=(255,220,150,105))
    hl=Image.new('RGBA',(W,W),(0,0,0,0)); shade(ImageDraw.Draw(hl))
    hl=hl.filter(ImageFilter.GaussianBlur(16*S))
    # clip shading to loaf
    alpha=hl.split()[3].point(lambda v:v)
    from PIL import ImageChops
    hl.putalpha(ImageChops.multiply(alpha,mask))
    lay.alpha_composite(hl); d=ImageDraw.Draw(lay)
    # three scoring slashes fanning down the high shoulder
    for k in range(3):
        sx=cx-w*0.30+k*w*0.19; sy=cy-h*0.34+k*h*0.07
        slash=[(sx+w*0.13*t, sy+h*0.16*t-h*0.04*math.sin(math.pi*t)) for t in [i/20 for i in range(21)]]
        line(d,slash,C('#f6dfae'),h*0.055)
        line(d,[(x,y-h*0.018) for x,y in slash],C('#fff3d2'),h*0.026)
    r=random.Random(99)
    for _ in range(100):
        a=r.uniform(0,2*math.pi); rad=math.sqrt(r.random())*0.92
        x=cx+math.cos(a)*w/2*rad; y=cy+math.sin(a)*h/2*rad*0.9
        rr_=r.uniform(1.5,5)
        ell(d,[x-rr_,y-rr_,x+rr_,y+rr_],fill=C('#6e3c14',r.randint(45,120)) if r.random()<.55 else C('#ffe9bd',r.randint(55,140)))
    d.line([(x*S,y*S) for x,y in pts+[pts[0]]],fill=C('#5f3410'),width=6*S,joint='curve')
    lay=lay.rotate(tilt,resample=Image.BICUBIC,center=(cx*S,cy*S))
    img.alpha_composite(lay)

def main():
    img=Image.new('RGBA',(W,W),(255,255,255,255)); d=ImageDraw.Draw(img)
    for y in range(W):
        d.line([(0,y),(W,y)],fill=mix(C('#14555c'),C('#0b3238'),y/W))
    # big soft window glow behind, arch
    soft(img,lambda dd: dd.rounded_rectangle([90*S,60*S,934*S,900*S],radius=300*S,fill=(255,214,150,52)),40)
    d=ImageDraw.Draw(img)
    # hanging pans / utensils silhouettes, sparse
    line(d,[(120,0),(120,120)],C('#0a2c30'),8); ell(d,[62,118,178,234],fill=C('#1d6b72'),outline=C('#0a2c30'),width=6*S)
    ell(d,[86,142,154,210],fill=C('#2a858c'))
    line(d,[(905,0),(905,150)],C('#0a2c30'),8)
    rr(d,[872,148,938,300],30,fill=C('#1d6b72'),outline=C('#0a2c30'),width=6*S)  # mitt
    ell(d,[928,205,972,258],fill=C('#1d6b72'),outline=C('#0a2c30'),width=6*S)
    # counter
    for y in range(int(838*S),W):
        d.line([(0,y),(W,y)],fill=mix(C('#8a5a33'),C('#5f3c20'),(y/S-838)/186))
    line(d,[(0,838),(1024,838)],C('#3f2812'),8)
    dust(img,512,905,420,48,95,5,18); specks(img,[60,850,970,1000],110,6)
    soft(img,lambda dd: ell(dd,[90,880,940,985],fill=(20,10,5,80)),22)

    d=ImageDraw.Draw(img)
    # ---- robot body (left, big close-up) ----
    # far arm behind loaf first
    line(d,[(430,700),(620,760),(800,700)],C('#c65f2e'),52)
    # stubby legs + shoes peeking under body
    line(d,[(250,850),(240,925)],C('#8a4a26'),40); line(d,[(390,850),(405,925)],C('#8a4a26'),40)
    rr(d,[172,912,302,954],20,fill=C('#274b52'),outline=C('#122e33'),width=6*S)
    rr(d,[340,912,472,954],20,fill=C('#274b52'),outline=C('#122e33'),width=6*S)
    dust(img,238,930,52,15,150,7,7); dust(img,408,930,52,15,150,8,7)
    # round belly body orange/cream
    ell(d,[128,560,540,900],fill=C('#f08a3c'),outline=C('#9a4f1c'),width=8*S)
    soft(img,lambda dd: ell(dd,[160,590,330,850],fill=(255,205,150,110)),18)
    ell(d,[212,648,456,872],fill=C('#fff1da'),outline=C('#d8a86a'),width=6*S)  # cream belly panel
    # chest gauge + buttons
    ell(d,[292,676,376,760],fill=C('#fff8ea'),outline=C('#9a4f1c'),width=6*S)
    for a in range(-120,121,40):
        x=334+30*math.sin(math.radians(a)); y=718-30*math.cos(math.radians(a))
        ell(d,[x-4,y-4,x+4,y+4],fill=C('#9a4f1c'))
    line(d,[(334,718),(356,694)],C('#d64533'),8); ell(d,[324,708,344,728],fill=C('#9a4f1c'))
    for i,col in enumerate(['#2a9d8f','#e9c46a','#e76f51']):
        ell(d,[292+i*44,782,322+i*44,812],fill=C(col),outline=C('#9a4f1c'),width=4*S)
    dust(img,300,845,110,34,95,9,12); dust(img,470,650,52,80,75,10,10)
    # scarf / neckerchief teal
    d.polygon([(240*S,585*S),(430*S,585*S),(335*S,690*S)],fill=C('#2a9d8f'),outline=C('#17655c'),width=6*S)
    ell(d,[308,566,362,616],fill=C('#1d7a6e'),outline=C('#17655c'),width=5*S)
    # head: big round cream dome
    ell(d,[96,238,150,338],fill=C('#e9c46a'),outline=C('#9a4f1c'),width=6*S)   # ear dials
    ell(d,[520,238,574,338],fill=C('#e9c46a'),outline=C('#9a4f1c'),width=6*S)
    ell(d,[112,268,134,308],fill=C('#9a4f1c')); ell(d,[536,268,558,308],fill=C('#9a4f1c'))
    rr(d,[132,150,538,580],150,fill=C('#ffb25e'),outline=C('#9a4f1c'),width=8*S)
    soft(img,lambda dd: ell(dd,[160,175,320,470],fill=(255,225,175,120)),20)
    # antenna with whisk-ish bulb, bent
    d=ImageDraw.Draw(img)
    line(d,[(335,152),(335,92),(382,64)],C('#7a3f16'),13)
    ell(d,[356,36,420,100],fill=C('#ffd166'),outline=C('#b57a1e'),width=6*S)
    dust(img,388,60,26,18,150,11,6)
    # face screen
    rr(d,[178,238,492,500],96,fill=C('#17323a'),outline=C('#0c2027'),width=7*S)
    # eyes: big proud, looking right at loaf; star sparkle in pupils
    for cx in (272,398):
        ell(d,[cx-46,300,cx+46,402],fill=C('#ffffff'))
        ell(d,[cx-30,318,cx+38,398],fill=C('#17323a'))
        ell(d,[cx+2,330,cx+30,358],fill=C('#ffffff'))
        ell(d,[cx-18,366,cx+2,386],fill=C('#7df0d4'))
    # raised proud brows
    d.arc([222*S,268*S,322*S,330*S],195,345,fill=C('#ffd166'),width=12*S)
    d.arc([348*S,268*S,448*S,330*S],195,345,fill=C('#ffd166'),width=12*S)
    # cheeks + huge grin
    ell(d,[196,408,262,448],fill=C('#ff9d8a',225)); ell(d,[408,408,474,448],fill=C('#ff9d8a',225))
    d.pieslice([282*S,386*S,388*S,486*S],12,168,fill=C('#fff3d6'),outline=C('#7df0d4'),width=6*S)
    line(d,[(300,442),(370,442)],C('#e8b98a'),5)
    # FLOUR HANDPRINT on cheek/forehead
    def handprint(cx,cy,scale,ang):
        lay=Image.new('RGBA',(W,W),(0,0,0,0)); dd=ImageDraw.Draw(lay)
        ell(dd,[cx-34*scale,cy-6*scale,cx+34*scale,cy+52*scale],fill=(255,250,238,205))
        for dx,ln in [(-38,44),(-14,58),(12,56),(36,42)]:
            line(dd,[(cx+dx*scale,cy),(cx+dx*1.25*scale,cy-ln*scale)],(255,250,238,205),17*scale)
        line(dd,[(cx-32*scale,cy+22*scale),(cx-62*scale,cy-2*scale)],(255,250,238,205),16*scale)
        img.alpha_composite(lay.rotate(ang,resample=Image.BICUBIC,center=(cx*S,cy*S)).filter(ImageFilter.GaussianBlur(2*S)))
    handprint(452,300,0.82,-18)
    dust(img,220,215,80,34,110,12,10); dust(img,470,520,66,30,95,13,9)
    specks(img,[140,160,540,580],55,14)

    # ---- THE LOAF, hugged in front right ----
    soft(img,lambda dd: ell(dd,[520,760,980,900],fill=(20,10,5,70)),20)
    big_loaf(img,712,556,560,520,-8)
    # near arm wrapping over loaf + mitt hand gripping
    d=ImageDraw.Draw(img)
    line(d,[(470,720),(600,800),(742,806)],C('#f08a3c'),58)
    line(d,[(470,720),(600,800),(742,806)],C('#ffb25e'),26)
    ell(d,[700,752,806,852],fill=C('#f6a04d'),outline=C('#9a4f1c'),width=7*S)
    for fx in (724,754,784):
        line(d,[(fx,762),(fx-4,812)],C('#9a4f1c'),6)
    dust(img,752,800,52,36,130,15,9)
    # far hand peeking on right edge of loaf
    ell(d,[896,632,982,722],fill=C('#f6a04d'),outline=C('#9a4f1c'),width=7*S)
    for fy in (662,692):
        line(d,[(910,fy),(962,fy-4)],C('#9a4f1c'),6)
    dust(img,940,678,34,28,120,16,7)
    # flour cloud puffs + sparkles
    dust(img,600,250,90,44,80,17,10); dust(img,880,300,80,40,70,18,9)
    specks(img,[480,120,1000,760],70,19,150)
    d=ImageDraw.Draw(img)
    for x,y,r in [(596,170,26),(952,150,30),(540,420,18)]:
        d.polygon([(x*S,(y-r)*S),((x+r*.28)*S,(y-r*.28)*S),((x+r)*S,y*S),((x+r*.28)*S,(y+r*.28)*S),(x*S,(y+r)*S),((x-r*.28)*S,(y+r*.28)*S),((x-r)*S,y*S),((x-r*.28)*S,(y-r*.28)*S)],fill=C('#ffd166'))
    # vignette
    vig=Image.new('RGBA',(W,W),(0,0,0,0))
    ImageDraw.Draw(vig).ellipse([-280*S,-280*S,1304*S,1304*S],outline=(4,24,28,110),width=200*S)
    img.alpha_composite(vig.filter(ImageFilter.GaussianBlur(90*S)))

    out=os.environ.get('OUTPUT_DIR','/output'); os.makedirs(out,exist_ok=True)
    img.convert('RGB').resize((1024,1024),Image.LANCZOS).save(os.path.join(out,'entry.png'),optimize=True)

if __name__=='__main__': main()
