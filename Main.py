from PIL import Image, ImageDraw, ImageFont
import subprocess, os, math, random, time
random.seed(time.time())
kahani=random.choice(["Laal vs Hara Bedwars","Peela Gir Gaya","Neela Dar Gaya","Bedwa Tut Gaya","Noob Se Pro","Raat Ko Zombie Aaya","Aalu Paratha Ladai"])
style=random.choice(["din","raat","barish","lava"])
W,H,FPS,DUR=1280,720,15,45
BIG=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",42)
NAME=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",30)
themes={"din":((110,190,255),(95,180,70)),"raat":((18,18,55),(45,110,60)),
"barish":((80,95,120),(60,140,70)),"lava":((70,25,20),(90,90,90))}
sky,grass=themes[style]
RED,BLUE,GREEN,YELLOW=(255,45,45),(40,180,255),(60,220,80),(255,210,30)
roasts=["Abe tu noob bada, ghar ja!","Tohar bedwa aaj tuti!","Aalu paratha kha ke aa!","Humse ladba? Sapna dekha!","Arey maiya, gir gaili!","Tu hi humar asli dost bada...","Rona band kar, ladai kar!"]
random.shuffle(roasts)
names=[("LAAL",RED),("HARA",GREEN),("LAAL",RED),("NEELA",BLUE),("PEELA",YELLOW),("NEELA",BLUE),("LAAL",RED)]
dialogues=[(i*6,(i+1)*6,f"{n}: {r}",c) for i,((n,c),r) in enumerate(zip(names,roasts))]
dialogues.append((42,45,kahani.upper(),(255,255,255)))
clouds=[(random.randint(0,1200),random.randint(40,160)) for _ in range(6)]

def block(d,x,y):
    d.rectangle([x,y,x+40,y+40],fill=(120,82,45),outline=(70,45,25))
    d.rectangle([x,y,x+40,y+12],fill=grass)
def island(d,x,y,n):
    for i in range(n): block(d,x+i*40,y)
    for i in range(1,n-1): block(d,x+i*40,y+40)
def stick(d,x,y,color,swing):
    d.ellipse([x-34,y-190,x+34,y-122],fill=color)
    d.line([x,y-122,x,y-48],fill=color,width=20)
    d.line([x,y-100,x+58,y-62+swing],fill=color,width=16)
    d.line([x,y-100,x-50,y-58-swing],fill=color,width=16)
    s=30 if swing>0 else -30
    d.line([x,y-48,x+s,y],fill=color,width=16); d.line([x,y-48,x-s,y],fill=color,width=16)
    d.line([x+58,y-62+swing,x+118,y-128+swing],fill=(220,220,220),width=9)

os.makedirs("frames",exist_ok=True)
for frame in range(DUR*FPS):
    t=frame/FPS; img=Image.new("RGB",(W,H),sky); d=ImageDraw.Draw(img)
    if style=="raat":
        d.ellipse([1120,35,1200,115],fill=(240,240,220))
        for i in range(60): d.ellipse([(i*197)%W,(i*89)%300,(i*197)%W+4,(i*89)%300+4],fill="white")
    elif style=="lava":
        d.rectangle([0,640,W,720],fill=(255,90,0))
    else:
        d.ellipse([1120,35,1210,125],fill=(255,230,80))
    for cx,cy in clouds:
        x=(cx-frame*2)%1400-100; d.rounded_rectangle([x,cy,x+170,cy+36],radius=18,fill=(255,255,255) if style!="raat" else (60,60,90))
    if style=="barish":
        for i in range(90):
            x=(i*137+frame*18)%W; y=(i*91+frame*28)%620; d.line([x,y,x-8,y+28],fill=(170,210,255),width=3)
    island(d,60,470,8); island(d,900,470,8); island(d,500,545,6)
    for i in range(9):
        if t>18+i*0.7: block(d,380+i*40,470)
    d.rectangle([120,422,250,450],fill=BLUE,outline="white",width=3)
    d.rectangle([1010,422,1140,450],fill=GREEN,outline="white",width=3)
    swing=int(26*math.sin(frame/2.5))
    red=300+max(0,min(430,(t-30)*45)); green=960-max(0,min(330,(t-12)*35))
    stick(d,205,470,BLUE,-swing); stick(d,red,470,RED,swing); stick(d,green,470,GREEN,-swing)
    yel_y=545 if t<24 else 470+(int((t-31)*190) if 31<t<34 else 0)
    if t<34: stick(d,430+max(0,min(270,(t-24)*42)),yel_y,YELLOW,swing)
    for a,b,text,color in dialogues:
        if a<=t<b:
            d.rectangle([0,612,W,720],fill=(0,0,0)); d.text((W//2,666),text,fill=color,font=BIG,anchor="mm")
    d.text((W//2,34),kahani.upper(),fill="white",font=NAME,anchor="mm",stroke_width=3,stroke_fill="black")
    img.save(f"frames/{frame:05d}.png")
subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i","frames/%05d.png","-c:v","libx264","-pix_fmt","yuv420p","video.mp4"],check=True)
print("Ban gayi:",kahani,style)
