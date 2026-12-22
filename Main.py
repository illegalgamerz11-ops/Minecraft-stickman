from PIL import Image, ImageDraw
import subprocess, os

W, H = 1280, 720
DURATION = 60  # test 60 sec, baad me 1800 = 30 minute
FPS = 10

chapters = [
    "Noob spawn hua Minecraft me",
    "Lakdi kaati, ghar banaya",
    "Raat ko zombie aa gaye",
    "Cave me iron mila",
    "Diamond mila, lava se bacha",
    "Pro ban gaya",
]

os.makedirs("frames", exist_ok=True)
total = DURATION * FPS
per_chapter = total // len(chapters)

for frame in range(total):
    ch = min(frame // per_chapter, len(chapters) - 1)
    img = Image.new("RGB", (W, H), (135, 206, 235))
    d = ImageDraw.Draw(img)

    # Minecraft blocks wali zameen
    for bx in range(0, W, 80):
        for by in range(560, H, 80):
            d.rectangle([bx, by, bx+78, by+78], fill=(101, 67, 33), outline=(70, 45, 20))
        d.rectangle([bx, 520, bx+78, 598], fill=(90, 180, 70), outline=(60, 130, 45))

    # Ped
    d.rectangle([1050, 380, 1100, 520], fill=(101, 67, 33))
    d.rectangle([980, 260, 1170, 400], fill=(50, 140, 50))

    # Stickman chalta hua
    x = 150 + (frame * 3) % 800
    y = 520
    step = 30 if (frame // 5) % 2 == 0 else -30
    d.ellipse([x-35, y-190, x+35, y-120], outline="black", width=7)
    d.line([x, y-120, x, y-40], fill="black", width=7)
    d.line([x, y-100, x+60, y-60], fill="black", width=7)   # haath
    d.line([x+60, y-60, x+95, y-110], fill=(120, 80, 40), width=6)  # pickaxe
    d.line([x, y-40, x+step, y], fill="black", width=7)
    d.line([x, y-40, x-step, y], fill="black", width=7)

    # Upar chapter ka text
    d.rectangle([0, 0, W, 90], fill=(0, 0, 0))
    d.text((W//2, 45), chapters[ch], fill="white", anchor="mm")
    d.text((W//2, 680), "@StickmanMotivation", fill="white", anchor="mm")

    img.save(f"frames/{frame:05d}.png")

subprocess.run([
    "ffmpeg", "-y", "-framerate", str(FPS),
    "-i", "frames/%05d.png",
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "video.mp4"
], check=True)
print("Video ban gayi")
