# Animation déterministe (fonction pure du temps), style « Un Instant de Foi »
# Usage: python3 animate.py <timings.json> <out.mp4>  — timings: [[start,end,scene,text],...]
import sys, json, math, random, subprocess, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W,H=1080,1920; FPS=30; GROUND=1380
CREAM=(243,238,225); GOLD=(232,197,120); DARK=(10,12,10); RED=(196,90,70)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANSB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def ease(t): return 1-(1-t)**3
def clamp(x,a=0,b=1): return max(a,min(b,x))
def lerp(a,b,t): return a+(b-a)*t

STARS=[]
random.seed(42)
for _ in range(150): STARS.append((random.randint(0,W),random.randint(0,GROUND+60),random.choice([1,1,2]),random.randint(60,170)))

def base_frame(t):
    img=Image.new("RGB",(W,H),DARK)
    px=img.load()
    for y in range(0,H,2):
        v=int(16+10*math.exp(-((y-500)/700)**2))
        for x in range(0,W,4): px[x,y]=(v,v+2,v-2)
    d=ImageDraw.Draw(img,"RGBA")
    for (x,y,r,a) in STARS:
        tw=0.75+0.25*math.sin(t*1.7+x*0.05)
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,250,235,int(a*tw)))
    d.line([(0,GROUND),(W,GROUND)],fill=(200,195,180,90),width=2)
    return img

def glow(img,cx,cy,r,alpha=70):
    ov=Image.new("RGBA",(W,H),(0,0,0,0))
    ImageDraw.Draw(ov).ellipse([cx-r,cy-r,cx+r,cy+r],fill=(240,210,140,alpha))
    ov=ov.filter(ImageFilter.GaussianBlur(90))
    return Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")

def figure(d,x,pose,color=CREAM,s=1.0,arm_raise=0.0,bob=0.0):
    gy=GROUND+bob; hr=int(34*s)
    if pose=="kneel":
        hip=(x,gy-int(150*s)); sh=(x,gy-int(270*s)); knee=(x+int(15*s),gy-int(12*s))
        d.line([hip,knee],fill=color,width=int(22*s)); d.line([knee,(x-int(85*s),gy-int(8*s))],fill=color,width=int(18*s))
        d.line([hip,sh],fill=color,width=int(26*s)); d.ellipse([x-hr,sh[1]-hr*2,x+hr,sh[1]],fill=color)
        ex=x+int(80*s); ey=sh[1]-int(40*s)-int(60*s*arm_raise)
        d.line([(x,sh[1]+int(20*s)),(ex,ey)],fill=color,width=int(18*s))
        d.line([(ex,ey),(ex+int(15*s),ey-int(55*s))],fill=color,width=int(16*s))
    elif pose=="bow":
        hip=(x,gy-int(200*s)); sh=(x+int(90*s),hip[1]-int(60*s))
        d.line([(x,gy),hip],fill=color,width=int(26*s)); d.line([hip,sh],fill=color,width=int(26*s))
        d.ellipse([sh[0]-hr,sh[1]-hr*2,sh[0]+hr,sh[1]],fill=color)
        d.line([(sh[0],sh[1]+10),(sh[0]+int(70*s),sh[1]+int(80*s))],fill=color,width=int(16*s))
    else:
        hip=(x,gy-int(190*s)); sh=(x,gy-int(310*s))
        d.line([(x,gy),hip],fill=color,width=int(26*s)); d.line([hip,sh],fill=color,width=int(26*s))
        d.ellipse([x-hr,sh[1]-hr*2,x+hr,sh[1]],fill=color)
        d.line([(x,sh[1]+int(25*s)),(x+int(50*s),sh[1]+int(95*s))],fill=color,width=int(16*s))

def badge(d,text,cx,y,alpha=255,scale=1.0):
    f=ImageFont.truetype(SANSB,int(34*scale))
    w=d.textlength("✓ "+text,font=f)+56*scale
    hh=max(20,int(62*scale)); rr=min(int(31*scale),hh//2)
    d.rounded_rectangle([cx-w/2,y,cx+w/2,y+hh],radius=rr,outline=GOLD+(alpha,),width=3,fill=(20,20,16,int(alpha*0.8)))
    d.text((cx,y+31*scale),"✓ "+text,font=f,fill=GOLD+(alpha,),anchor="mm")

def top_text(d,text,alpha=255):
    f=ImageFont.truetype(SERIF,46)
    import textwrap
    lines=textwrap.wrap(text,width=30)
    y=190
    for ln in lines:
        d.text((W/2,y),ln,font=f,fill=CREAM+(alpha,),anchor="ma"); y+=56

def heart(d,cx,cy,r,fill):
    # cœur simple: deux cercles + triangle
    d.ellipse([cx-r,cy-r*0.9,cx,cy],fill=fill); d.ellipse([cx,cy-r*0.9,cx+r,cy],fill=fill)
    d.polygon([(cx-r*0.92,cy-r*0.25),(cx+r*0.92,cy-r*0.25),(cx,cy+r*1.05)],fill=fill)

def scene_frame(scene,p,t,text):
    img=base_frame(t); d=ImageDraw.Draw(img,"RGBA")
    if scene==1:  # hook: figure + taches flottantes
        figure(d,540,"stand",bob=math.sin(t*1.2)*3)
        for i in range(6):
            fx=540+math.cos(i*1.05+t*0.4)*190; fy=1050+math.sin(i*1.7+t*0.6)*90
            d.ellipse([fx-9,fy-9,fx+9,fy+9],fill=(60,58,55,200))
        badge(d,"C'est quoi l'Istighfar ?",540,900)
    elif scene==2:  # définition: agenouillé, mot doré, taches s'effacent
        img=glow(img,540,1180,330,int(70*ease(p))); d=ImageDraw.Draw(img,"RGBA")
        figure(d,540,"kneel",arm_raise=ease(clamp(p*1.6)))
        f=ImageFont.truetype(SERIFB,64)
        a=int(255*ease(clamp(p*2)))
        d.text((540,880),"Astaghfirullah",font=f,fill=GOLD+(a,),anchor="mm")
        for i in range(6):
            fx=540+math.cos(i*1.05+t*0.4)*190; fy=1050+math.sin(i*1.7+t*0.6)*90-i*40*p
            al=int(200*(1-p)); d.ellipse([fx-9,fy-9,fx+9,fy+9],fill=(60,58,55,al))
    elif scene==3:  # Prophète: compteur 0→70+
        img=glow(img,540,1180,330); d=ImageDraw.Draw(img,"RGBA")
        figure(d,540,"kneel",arm_raise=1.0,bob=math.sin(t*0.9)*2)
        n=int(70*ease(clamp(p*1.15)))
        f=ImageFont.truetype(SERIFB,120)
        d.text((540,830),f"{n}×",font=f,fill=GOLD+(255,),anchor="mm")
        badge(d,"Al-Bukhari 6307",540,960)
    elif scene==4:  # cœur: taches puis lumière
        cx,cy=540,1080
        spots=[(-60,-30,26),(40,-50,20),(70,20,30),(-30,40,18),(10,0,22)]
        # cœur terne → lumineux
        glow_a=int(90*ease(clamp((p-0.35)/0.6)))
        if glow_a>0: img=glow(img,cx,cy,320,glow_a); d=ImageDraw.Draw(img,"RGBA")
        base_c=(120,110,100) if p<0.4 else (200,120,100)
        heart(d,cx,cy,120,base_c+(255,))
        for (dx,dy,r) in spots:
            a=int(230*(1-ease(clamp((p-0.35)/0.55))))
            if a>0: d.ellipse([cx+dx-r,cy+dy-r,cx+dx+r,cy+dy+r],fill=(25,25,25,a))
        figure(d,250,"stand",s=0.8)
        badge(d,"Le cœur se voile… puis se purifie",540,900)
    elif scene==5:  # bienfaits: pluie + pousse
        img=glow(img,540,1200,300,int(50+40*p)); d=ImageDraw.Draw(img,"RGBA")
        figure(d,540,"kneel",arm_raise=1.0)
        random.seed(7)
        for i in range(40):
            rx=random.randint(80,1000); speed=260+ (i%5)*40
            ry=700+((t*speed+i*97)%560)
            d.line([(rx,ry),(rx-4,ry+26)],fill=(170,200,230,150),width=3)
        # pousse
        gh=int(120*ease(clamp((p-0.3)/0.6)))
        if gh>0:
            d.line([(760,GROUND),(760,GROUND-gh)],fill=(140,200,130,255),width=7)
            d.ellipse([760-38,GROUND-gh-16,760,GROUND-gh+14],fill=(140,200,130,255))
            d.ellipse([760,GROUND-gh-16,760+38,GROUND-gh+14],fill=(160,215,145,255))
        badge(d,"Pluie · Subsistance · Issue",540,900)
    elif scene==6:  # comment: 3 pastilles en séquence
        img=glow(img,540,1180,330); d=ImageDraw.Draw(img,"RGBA")
        figure(d,540,"kneel",arm_raise=ease(clamp(p*2)))
        items=["Cœur présent","Vrai regret","Ne pas recommencer"]
        for i,it in enumerate(items):
            lp=clamp((p-i*0.22)/0.25)
            if lp>0: badge(d,it,540,830+i*80,alpha=int(255*ease(lp)),scale=0.8+0.2*ease(lp))
    elif scene==7:  # CTA: soleil/lune, compteur 100
        img=glow(img,540,1120,400,int(60+50*p)); d=ImageDraw.Draw(img,"RGBA")
        figure(d,540,"kneel",arm_raise=1.0,bob=math.sin(t*0.8)*2)
        # soleil levant à gauche, lune à droite
        sy=GROUND-int(320*ease(clamp(p*1.4)))
        d.ellipse([180-42,sy-42,180+42,sy+42],fill=(245,200,110,255))
        d.ellipse([900-36,GROUND-320-36,900+36,GROUND-320+36],fill=(230,228,215,255))
        d.ellipse([900-14,GROUND-320-44,900+52,GROUND-320+22],fill=DARK+(255,))
        badge(d,"100× le matin · 100× le soir",540,900)
    top_text(d,text)
    return img

def main():
    timings=json.load(open(sys.argv[1])); out=sys.argv[2]
    total=timings[-1][1]
    proc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","18",out],stdin=subprocess.PIPE)
    n=int(total*FPS)
    for fr in range(n):
        t=fr/FPS
        cur=timings[-1]
        for (s,e,sc,tx) in timings:
            if s<=t<e: cur=(s,e,sc,tx); break
        s,e,sc,tx=cur; p=clamp((t-s)/max(e-s,0.01))
        img=scene_frame(sc,p,t,tx)
        # fondu entre scènes
        fade=1.0
        if p<0.04: fade=p/0.04
        elif p>0.96: fade=(1-p)/0.04
        if fade<1:
            img=Image.blend(Image.new("RGB",(W,H),DARK),img,0.25+0.75*fade)
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    print("rendered",out,total,"s")

if __name__=="__main__": main()
