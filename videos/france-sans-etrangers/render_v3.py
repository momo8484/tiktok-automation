#!/usr/bin/env python3
import math, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

W,H=1080,1920
FPS=30
AUDIO="/home/hatch/workspace/your_files/france-sans-etrangers/que-devient-la-france-sans-les-etrangers-elevenlabs-bruitages.mp4"
OUT="/home/hatch/workspace/your_files/france-sans-etrangers/que-devient-la-france-sans-les-etrangers-v3-skills.mp4"
SPEED=1.0
TOTAL=91.463
ACCENT=(255,196,0)
RED=(235,80,80)
GREEN=(90,210,130)

FONT_B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(size,bold=True): return ImageFont.truetype(FONT_B if bold else FONT_R,size)

SCENES=[
 ("DEMAIN MATIN","QUE DEVIENT\nLA FRANCE\nSANS LES\nÉTRANGERS ?","france",
  ["Et si demain matin, la France se réveillait sans aucun étranger ?",
   "Pas avec moins d'immigration. Avec zéro étranger.",
   "Que resterait-il vraiment ?"]),
 ("LES CHIFFRES","6,0 MILLIONS\n8,8 %","people",
  ["D'abord, regardons les chiffres.",
   "En 2024, 6 millions d'étrangers vivaient en France, soit 8,8 % de la population.",
   "900 000 étaient même nés ici, surtout des mineurs."]),
 ("LE PREMIER CHOC","TRAVAILLER","work",
  ["Le premier choc serait au travail.",
   "Santé, aide à domicile, nettoyage, sécurité, bâtiment, restauration, logistique :",
   "des secteurs déjà en tension perdraient une partie de leurs équipes du jour au lendemain."]),
 ("MOINS DE MONDE","MOINS DE\nDEMANDE","shops",
  ["Mais il y aurait aussi moins de consommateurs, de locataires, de patients, d'élèves et d'entrepreneurs.",
   "Certains emplois se libéreraient.",
   "D'autres disparaîtraient avec les clients et les collègues qui les faisaient exister."]),
 ("ARGENT PUBLIC","NI JACKPOT\nNI EFFONDREMENT","money",
  ["Côté argent public, ce ne serait ni un jackpot, ni un effondrement automatique.",
   "Moins de dépenses, oui, dans certains domaines.",
   "Mais aussi moins de cotisations, d'impôts et de TVA."]),
 ("DEUX REGARDS","PRESSION\nOU PÉNURIE ?","views",
  ["Certains y verraient moins de pression sur le logement, l'école ou certains emplois.",
   "D'autres verraient une population qui vieillit plus vite,",
   "des services qui ferment et des métiers impossibles à pourvoir."]),
 ("S'ADAPTER","DES ANNÉES,\nPAS UN WEEK-END","adapt",
  ["La France ne disparaîtrait pas. Elle s'adapterait.",
   "Salaires plus élevés dans les métiers rares, formation, automatisation, horaires différents, prix différents.",
   "Mais cette transition prendrait des années, pas un week-end."]),
 ("OBSERVE","QUI PREND\nLE RELAIS ?","observe",
  ["Alors ne crois ni la promesse d'un paradis, ni celle d'un effondrement.",
   "Observe autour de toi : qui soigne, construit, livre, nettoie, cuisine et entreprend ?",
   "Puis demande qui prend le relais, à quel prix, et en combien de temps."]),
 ("APERÇU","L'AVENIR\nÀ CONSTRUIRE","future",
  ["La vraie question n'est donc pas seulement qui part.",
   "C'est ce que la France choisit de construire avec ceux qui restent.",
   "Un pays se révèle moins dans les gens qu'on retire que dans l'avenir qu'il prépare ensuite."]),
]

weights=[sum(len(c) for c in s[3])+18 for s in SCENES]
durations=[TOTAL*w/sum(weights) for w in weights]
starts=[]
t=0
for d in durations:
    starts.append(t); t+=d
print("durations",[round(d,2) for d in durations],"total",round(t,2))

def wrap(draw,text,f,maxw):
    words=text.split(); lines=[]; cur=""
    for wd in words:
        trial=(cur+" "+wd).strip()
        if draw.textlength(trial,font=f)<=maxw: cur=trial
        else:
            if cur: lines.append(cur)
            cur=wd
    if cur: lines.append(cur)
    return lines

def centered(draw,text,y,f,fill=(245,245,245),spacing=10,maxw=920):
    lines=[]
    for part in text.split("\n"):
        lines+=wrap(draw,part,f,maxw)
    lh=f.size+spacing
    for i,line in enumerate(lines):
        w=draw.textlength(line,font=f)
        draw.text(((W-w)/2,y+i*lh),line,font=f,fill=fill)
    return y+len(lines)*lh

def person(draw,cx,cy,s=1.0,fill=(240,240,240)):
    r=int(34*s)
    draw.ellipse([cx-r,cy-r,cx+r,cy+r],fill=fill)
    draw.rounded_rectangle([cx-int(52*s),cy+int(48*s),cx+int(52*s),cy+int(190*s)],radius=int(48*s),fill=fill)

def icon(draw,kind,p,tt):
    cx,cy=540,1010
    white=(242,242,242); gray=(150,150,150); dark=(70,70,70)
    pulse=0.5+0.5*math.sin(tt*2.2)
    if kind=="france":
        pts=[(430,790),(650,760),(790,900),(740,1130),(560,1250),(390,1120),(330,930)]
        draw.polygon(pts,outline=white,width=10)
        for i in range(28):
            x=400+(i*67)%340; y=830+(i*97)%330
            a=int(255*(1-p*0.75)) if i%4==0 else 210
            r=13 if i%4==0 else 10
            draw.ellipse([x-r,y-r,x+r,y+r],fill=(a,a,a))
        draw.line([330,1300,750,1300],fill=gray,width=4)
    elif kind=="people":
        for row in range(6):
            for col in range(10):
                idx=row*10+col; x=240+col*67; y=830+row*72
                if idx<9:
                    a=int(255*(1-p)); fill=(a,a,a); r=20
                else:
                    fill=white; r=15
                draw.ellipse([x-r,y-r,x+r,y+r],fill=fill)
        centered(draw,"9 personnes sur 100 environ",1330,font(38,False),fill=gray)
    elif kind=="work":
        for x,h in [(250,330),(420,450),(600,380),(760,500)]:
            draw.rectangle([x,1240-h,x+130,1240],outline=white,width=8)
            for wy in range(1240-h+45,1200,70):
                for wx in range(x+28,x+105,42):
                    draw.rectangle([wx,wy,wx+20,wy+28],fill=gray if (wx+wy)%3 else white)
        draw.rectangle([505,820,575,1010],fill=white); draw.rectangle([445,880,635,950],fill=white)
    elif kind=="shops":
        for i,x in enumerate([190,430,670]):
            draw.rectangle([x,950,x+210,1240],outline=white,width=8)
            draw.polygon([(x-15,950),(x+225,950),(x+185,875),(x+25,875)],outline=white,width=8)
            draw.rectangle([x+65,1080,x+145,1240],outline=gray,width=6)
            if i==1:
                a=int(120+100*pulse); draw.line([x+25,990,x+185,1200],fill=(a,a,a),width=10); draw.line([x+185,990,x+25,1200],fill=(a,a,a),width=10)
    elif kind=="money":
        draw.ellipse([390,800,690,1100],outline=white,width=12)
        centered(draw,"€",865,font(190),fill=white)
        draw.line([540,1130,540,1300],fill=white,width=10)
        draw.line([320,1180,760,1180],fill=white,width=8)
        for x in (320,760):
            draw.line([x,1180,x-80,1290],fill=gray,width=6); draw.line([x,1180,x+80,1290],fill=gray,width=6)
            draw.arc([x-90,1240,x+90,1360],0,180,fill=white,width=8)
    elif kind=="views":
        draw.line([540,790,540,1300],fill=dark,width=6)
        person(draw,350,900,0.85,white); person(draw,730,900,0.85,gray)
        centered(draw,"MOINS DE\nPRESSION",1180,font(40),fill=white,maxw=380)
        # right label manually
        for i,line in enumerate(["PLUS DE","PÉNURIES"]):
            w=draw.textlength(line,font=font(40)); draw.text((730-w/2,1180+i*52),line,font=font(40),fill=gray)
    elif kind=="adapt":
        pts=[(230,1240),(410,1240),(410,1120),(590,1120),(590,1000),(770,1000),(770,880),(900,880)]
        draw.line(pts,fill=white,width=14,joint="curve")
        person(draw,300+int(480*p),1010-int(300*p),0.72,white)
        draw.polygon([(900,880),(845,860),(860,925)],fill=white)
    elif kind=="observe":
        for i,x in enumerate([250,430,610,790]):
            person(draw,x,930,0.62,white if i%2==0 else gray)
        mx=430+int(220*p); my=1050
        draw.ellipse([mx-170,my-170,mx+170,my+170],outline=white,width=16)
        draw.line([mx+125,my+125,mx+270,my+270],fill=white,width=28)
    elif kind=="future":
        draw.arc([340,820,740,1220],180,360,fill=white,width=12)
        for ang in range(180,361,30):
            rad=math.radians(ang); x1=540+240*math.cos(rad); y1=1020+240*math.sin(rad)
            x2=540+300*math.cos(rad); y2=1020+300*math.sin(rad)
            draw.line([x1,y1,x2,y2],fill=gray,width=8)
        draw.line([190,1240,890,1240],fill=white,width=10)
        person(draw,540,1060,0.8,white)

def chips(draw,items,p,y=1360):
    # sequential chips, CMG-style cards appearing one by one
    f=font(34)
    widths=[draw.textlength(x,font=f)+44 for x in items]
    rows=[]; row=[]; rw=0
    for x,w in zip(items,widths):
        if rw+w>940 and row:
            rows.append(row); row=[]; rw=0
        row.append((x,w)); rw+=w+16
    if row: rows.append(row)
    total=len(items); shown=p*total
    n=0
    for r,row in enumerate(rows):
        tw=sum(w for _,w in row)+16*(len(row)-1); x=(W-tw)/2
        for label,w in row:
            a=1.0 if shown>=n+0.6 else max(0.0,(shown-n)/0.6)
            if a>0:
                fill=(255,255,255,int(235*a)); txt=(10,10,12,int(255*a))
                draw.rounded_rectangle([x,y+r*72,x+w,y+r*72+56],radius=28,fill=fill)
                draw.text((x+22,y+r*72+10),label,font=f,fill=txt)
            x+=w+16; n+=1

def frame(tt):
    # find scene
    idx=0
    for i,s in enumerate(starts):
        if tt>=s: idx=i
    local=tt-starts[idx]; dur=durations[idx]; p=min(1,local/dur)
    label,title,kind,chunks=SCENES[idx]
    img=Image.new("RGB",(W,H),(5,5,7)); draw=ImageDraw.Draw(img,"RGBA")
    for x in range(60,W,60):
        for y in range(60,H,60):
            draw.ellipse([x-2,y-2,x+2,y+2],fill=(38,38,44))
    # tricolore line
    draw.rectangle([0,0,W//3,10],fill=(70,95,170)); draw.rectangle([W//3,0,2*W//3,10],fill=(235,235,235)); draw.rectangle([2*W//3,0,W,10],fill=(190,70,70))
    fade=min(1,local/0.45)
    slide=int((1-fade)*36)
    # segmented progress, one segment per scene (CMG conditions style)
    seg_w=(W-120-8*12)/9
    for i in range(9):
        x=60+i*(seg_w+12)
        col=ACCENT if i<idx else ((255,255,255) if i==idx else (60,60,70))
        draw.rounded_rectangle([x,34,x+seg_w,46],radius=6,fill=col)
        if i==idx:
            draw.rectangle([x,34,x+max(2,seg_w*p),46],fill=ACCENT)
    # label pill
    lf=font(36); lw=draw.textlength(label,font=lf)+64
    draw.rounded_rectangle([(W-lw)/2,78+slide,(W+lw)/2,140+slide],radius=31,fill=ACCENT)
    draw.text(((W-draw.textlength(label,font=lf))/2,90+slide),label,font=lf,fill=(10,10,12))
    tsize=104 if max(len(x) for x in title.split("\n"))<=11 else 88
    centered(draw,title,175+slide,font(tsize),fill=(250,250,250),spacing=8)
    # card behind the visual
    draw.rounded_rectangle([70,700,1010,1425],radius=44,fill=(18,18,24,255),outline=(70,70,84),width=3)
    icon(draw,kind,p,tt)
    # skill-driven overlays per scene
    if idx==0:
        bf=font(44); txt="6,0 MILLIONS DU JOUR AU LENDEMAIN"
        bw=draw.textlength(txt,font=bf)+56
        a=min(1,max(0,(local-0.8)/0.4))
        if a>0:
            draw.rounded_rectangle([(W-bw)/2,1285,(W+bw)/2,1365],radius=40,fill=(235,80,80,int(255*a)))
            draw.text(((W-draw.textlength(txt,font=bf))/2,1302),txt,font=bf,fill=(255,255,255,int(255*a)))
    elif idx==1:
        val=6.0*min(1,p*1.6); pct=8.8*min(1,p*1.6)
        centered(draw,f"{val:.1f}".replace(".",",")+" MILLIONS  ·  "+f"{pct:.1f}".replace(".",",")+" %",1290,font(52),fill=ACCENT)
    elif idx==2:
        chips(draw,["SANTÉ","BÂTIMENT","RESTAURATION","AIDE À DOMICILE","NETTOYAGE","LOGISTIQUE"],p,y=1275)
    elif idx==3:
        chips(draw,["CLIENTS","LOCATAIRES","PATIENTS","ÉLÈVES","ENTREPRENEURS"],p,y=1300)
    elif idx==4:
        chips(draw,["− DÉPENSES","− COTISATIONS","− IMPÔTS","− TVA"],p,y=1300)
    elif idx==5:
        chips(draw,["LOGEMENT","ÉCOLE","EMPLOIS","VIEILLISSEMENT","PÉNURIES"],p,y=1300)
    elif idx==6:
        chips(draw,["SALAIRES","FORMATION","AUTOMATISATION","HORAIRES","PRIX"],p,y=1300)
    elif idx==7:
        chips(draw,["SOIGNE","CONSTRUIT","LIVRE","NETTOIE","CUISINE","ENTREPREND"],p,y=1275)
    elif idx==8 and local>dur-3.4:
        a=min(1,(local-(dur-3.4))/0.4)
        draw.rounded_rectangle([110,1180,970,1405],radius=40,fill=(255,196,0,int(255*a)))
        centered(draw,"ENVOIE-LA À QUELQU'UN",1215,font(52),fill=(10,10,12,int(255*a)))
        centered(draw,"QUI PREND LE RELAIS ?",1295,font(52),fill=(10,10,12,int(255*a)))
    # duo miroir overlays: clock of the fictional day, two camps, source proof
    mins=int(390 + (tt/TOTAL)*990)  # 06:30 -> 23:00
    clock=f"{mins//60:02d}:{mins%60:02d}"
    cf=font(40); cw2=draw.textlength(clock,font=cf)+48
    cy=800 if idx>=5 else 722
    draw.rounded_rectangle([W-95-cw2,cy,W-95,cy+64],radius=32,fill=(255,255,255))
    draw.text((W-95-cw2+24,cy+12),clock,font=cf,fill=(10,10,12))
    bf2=font(30)
    for txt,col,x0 in [("SANS ÉTRANGERS",(90,150,235),95),("CEUX QUI RESTENT",(235,140,60),None)]:
        bw2=draw.textlength(txt,font=bf2)+44
        xx=x0 if x0 is not None else W-95-bw2
        if idx>=5:
            draw.rounded_rectangle([xx,722,xx+bw2,780],radius=29,fill=col)
            draw.text((xx+22,735),txt,font=bf2,fill=(255,255,255))
    if idx==1:
        sf=font(32); st="SOURCE : INSEE, 2024"
        sw=draw.textlength(st,font=sf)+48
        draw.rounded_rectangle([95,722,95+sw,784],radius=31,fill=(255,255,255))
        draw.text((119,736),st,font=sf,fill=(10,10,12))
    if idx==5:
        # fatigue-style gauges for the two readings
        for gy,lab,val,col in [(1215,"PRESSION",0.35,(90,150,235)),(1285,"PÉNURIE",0.8,(235,140,60))]:
            draw.text((150,gy),lab,font=font(32),fill=(255,255,255))
            draw.rounded_rectangle([390,gy+2,930,gy+34],radius=16,outline=(120,120,135),width=3)
            draw.rectangle([394,gy+6,394+max(2,532*val*min(1,p*1.8)),gy+30],fill=col)
    # keyword flash at scene start
    KEYWORDS=["ZÉRO","8,8 %","TENSION","DEMANDE","PIVOT","DEUX REGARDS","DES ANNÉES","OBSERVE","À CONSTRUIRE"]
    if local<0.9:
        a=int(255*(1-local/0.9)); kf=font(76); kw=KEYWORDS[idx]
        draw.text(((W-draw.textlength(kw,font=kf))/2,760),kw,font=kf,fill=(255,196,0,a))
    # subtitle chunk
    cw=[len(c) for c in chunks]; acc=0; chunk=chunks[-1]; chunk_p=1.0
    for c,w in zip(chunks,cw):
        if p <= (acc+w)/sum(cw):
            chunk=c; chunk_p=max(0.0,min(1.0,(p*sum(cw)-acc)/w)); break
        acc+=w
    draw.rounded_rectangle([55,1460,1025,1800],radius=34,fill=(0,0,0,215),outline=ACCENT,width=3)
    f=font(47,True)
    lines=wrap(draw,chunk,f,880)
    if len(lines)>4:
        f=font(40,True); lines=wrap(draw,chunk,f,880)
    words=chunk.split(); current=int(chunk_p*len(words))
    y=1630-(len(lines)*(f.size+12))//2
    wi=0
    for i,line in enumerate(lines):
        lw=line.split(); total_w=draw.textlength(line,font=f); x=(W-total_w)/2
        for wd in lw:
            col=ACCENT if wi==current else (255,255,255)
            draw.text((x,y+i*(f.size+12)),wd,font=f,fill=col)
            x+=draw.textlength(wd+" ",font=f); wi+=1
    return img

cmd=["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
     "-i",AUDIO,
     "-map","0:v","-map","1:a","-c:v","libx264","-pix_fmt","yuv420p","-r",str(FPS),
     "-c:a","copy","-shortest","-movflags","+faststart",OUT]
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
n=int(TOTAL*FPS)
for i in range(n):
    proc.stdin.write(frame(i/FPS).tobytes())
    if i%300==0: print(i,"/",n,flush=True)
proc.stdin.close()
out=proc.stdout.read().decode(errors="ignore")
print(out[-3000:])
print("return",proc.wait())
