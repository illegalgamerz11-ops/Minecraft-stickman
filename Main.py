from PIL import Image, ImageDraw, ImageFont
import subprocess, os, math

W, H, FPS, DURATION = 1280, 720, 12, 60
try:
    BIG = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
    SMALL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
except:
    BIG = SMALL = ImageFont.load_default()

scenes = [
    ("NOOB SPAWN HUA", (135,206,235), "day"),
    ("LAKDI KAATI, GHAR BANAYA", (255,180,90), "house"),
    ("RAAT KO ZOMBIE AA GAYE!", (15,15,45), "zombie"),
    ("CAVE ME IRON MILA", (35,30,30), "cave"),
    ("DIAMOND MILA! LAVA SE BACHA", (60,25,20), "lava"),
    ("PRO BAN GAYA", (135,206,235), "pro"),
]

def stick(d, x, y, color="black", swing=0, sword=False):
    d.ellipse([x-38,y-200,x+38,y-124], outline=color, width=9)
    d.line([x,y-124,x,y-45], fill=color, width=9)
    d.line([x,y-105,x+65,y-65+swing], fill=color, width=9)
    d.line([x,y-105,x-55,y-60-swing], fill=color, width=9)
    s = 34 if swing > 0 else -34
    d.line([x,y-45,x+s,y], fill=color, width=9)
    d.line([x,y-45,x-s,y], fill=color, width=9)
    if sword:
        d.line([x+65,y-65+swing,x+125,y-130+swing], fill=(80,220,255), width=10)
    else:
        d.line([x+65,y-65+swing,x+105,y-115+swing], fill=(130,85,40), width=8)

os.makedirs("frames", exist_ok=True)
total = DURATION * FPS
per = total // len(scenes)

for frame in range(total):
    idx = min(frame // per, len(scenes)-1)
    title, sky, kind = scenes[idx]
    img = Image.new("RGB", (W,H), sky)
    d = ImageDraw.Draw(img)

    if kind in ("day","house","pro"):
        d.ellipse([1080,110,1180,210], fill=(255,220,60))
    if kind == "zombie":
        d.ellipse([1080,110,1160,190], fill=(240,240,220))

    # zameen
    ground = (70,70,70) if kind in ("cave","lava") else (90,180,70)
    dirt = (45,45,45) if kind in ("cave","lava") else (101,67,33)
    for bx in range(0,W,80):
        d.rectangle([bx,520,bx+78,598], fill=ground, outline=(0,0,0))
        for by in (600,680):
            d.rectangle([bx,by,bx+78,by+78], fill=dirt, outline=(0,0,0))

    x = 220 + (frame*4) % 650
    swing = int(28*math.sin(frame/3))

    if kind == "house":
        d.rectangle([850,340,1150,520], fill=(160,110,60), outline="black", width=5)
        d.polygon([(820,340),(985,240),(1180,340)], fill=(120,60,30))
        d.rectangle([950,420,1020,520], fill=(80,50,25))
    if kind == "zombie":
        for zx in (850, 1000):
            stick(d, zx, 520, color=(60,200,80), swing=-swing)
            d.text((zx,300), "ZOMBIE", fill=(60,255,80), font=SMALL, anchor="mm")
    if kind == "cave":
        for ox,oy in [(850,430),(1000,470),(720,480)]:
            d.rectangle([ox,oy,ox+70,oy+70], fill=(90,90,90), outline="white")
            d.ellipse([ox+18,oy+18,ox+52,oy+52], fill=(220,180,160))
    if kind == "lava":
        d.rectangle([760,500,1240,620], fill=(255,90,0))
        d.polygon([(950,300),(1010,380),(950,460),(890,380)], fill=(80,230,255), outline="white")
        d.text((950,250), "DIAMOND", fill=(80,230,255), font=SMALL, anchor="mm")
    if kind == "pro":
        d.rectangle([x-42,318,x+42,355], fill=(80,220,255))
        d.rectangle([x-45,420,x+45,480], fill=(80,220,255))

    stick(d, x, 520, swing=swing, sword=(kind in ("zombie","pro")))

    # hearts
    for i in range(5):
        d.text((40+i*45,125), "♥", fill=(255,40,60), font=BIG)

    d.rectangle([0,0,W,100], fill=(0,0,0))
    d.text((W//2,50), title, fill="white", font=BIG, anchor="mm")
    d.text((W//2,685), "@StickmanMotivation", fill="white", font=SMALL, anchor="mm")
    img.save(f"frames/{frame:05d}.png")

subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i","frames/%05d.png",
                "-c:v","libx264","-pix_fmt","yuv420p","video.mp4"], check=True)
print("V2 video ban gayi")
