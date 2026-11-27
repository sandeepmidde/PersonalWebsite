"""Crop a generated image to 1200x627, add the cream nameplate, save cover.png and cover.webp.
Usage: python scripts/compose_cover.py <in.png> <out_dir> "<PLATE TEXT>" [crop_top_fraction]"""
import sys
from PIL import Image, ImageDraw, ImageFont

src, out_dir, text = sys.argv[1:4]
frac = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
INK, CREAM = (59, 42, 32), (253, 233, 169)

im = Image.open(src).convert('RGB')
im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
top = round((im.height - 627) * frac)
im = im.crop((0, top, 1200, top + 627)).convert('RGBA')

font = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 30)
sp = 1.5
w = sum(font.getlength(c) + sp for c in text) - sp
pw, ph = int(w + 64), 70
plate = Image.new('RGBA', (pw + 12, ph + 12), (0, 0, 0, 0))
d = ImageDraw.Draw(plate)
d.rounded_rectangle((6, 6, 6 + pw, 6 + ph), 10, fill=CREAM + (255,), outline=INK + (255,), width=4)
x = 6 + 32
for c in text:
    d.text((x, 6 + ph / 2), c, font=font, fill=INK + (255,), anchor='lm')
    x += font.getlength(c) + sp
plate = plate.rotate(2, expand=True, resample=Image.BICUBIC)
im.alpha_composite(plate, ((1200 - plate.width) // 2, 14))
im = im.convert('RGB')
im.save(f'{out_dir}/cover.png')
im.resize((800, 418), Image.LANCZOS).save(f'{out_dir}/cover.webp', quality=85)
print('cover saved in', out_dir)
