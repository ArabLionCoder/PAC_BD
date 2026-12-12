import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
for i in range(1, 22):
    im = Image.open(f"{src}/p-{i:02d}.png").convert("RGB")
    if i == 1:  # paint out supplier logo, top-left on black
        ImageDraw.Draw(im).rectangle([0, 0, 520, 560], fill=(0, 0, 0))
    im.save(f"{out}/bg-{i:02d}.jpg", quality=86, optimize=True)
lg = Image.open("logo_1_3.png").convert("RGBA")
r, g, b, a = lg.split()
green = Image.new("RGBA", lg.size, (0x07, 0x3E, 0x30, 255)); green.putalpha(a)
green.save(f"{out}/logo_green.png"); lg.save(f"{out}/logo_white.png")
