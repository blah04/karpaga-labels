"""Turn Kling PNGs into web JPEGs: assets/labels/<name>.jpg (1600w) and <name>-800.jpg, all 4:3."""
import os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]  # site assets dir
D = os.path.join(OUT, 'labels')
os.makedirs(D, exist_ok=True)

# optional tighter crops (left, top, width) on the 2336x1760 originals; height follows 4:3
CROPS = {
    'metallic-textile-rolls': (235, 180, 1800),
    'hero-group': (217, 335, 1900),
}
WIDE = {'printer-band'}
SKIP = {'clear-gold-oval-roll', 'oval-gold-roll'}

def save(im, name):
    im = im.convert('RGB')
    a = im.resize((1600, 1200), Image.LANCZOS); a.save(os.path.join(D, name + '.jpg'), quality=82, optimize=True, progressive=True)
    b = im.resize((800, 600), Image.LANCZOS); b.save(os.path.join(D, name + '-800.jpg'), quality=80, optimize=True, progressive=True)
    print(name, os.path.getsize(os.path.join(D, name + '.jpg')) // 1024, 'KB')

for f in sorted(os.listdir(os.path.join(HERE, 'out'))):
    if not f.endswith('.png'):
        continue
    n = f[:-4]
    if n in SKIP or n.startswith('_'):
        continue
    im = Image.open(os.path.join(HERE, 'out', f))
    if n in WIDE:
        im = im.convert('RGB'); w, h = im.size; hh = round(w * 9 / 16); t = (h - hh) // 2
        im = im.crop((0, t, w, t + hh))
        for W_, q, suf in ((1920, 82, ''), (960, 80, '-800')):
            im.resize((W_, round(W_ * 9 / 16)), Image.LANCZOS).save(os.path.join(D, n + suf + '.jpg'), quality=q, optimize=True, progressive=True)
        print(n, 'wide'); continue
    if n in CROPS:
        l, t, w = CROPS[n]; h = round(w * 3 / 4)
        im = im.crop((l, t, l + w, t + h))
    save(im, n)

# the owner's own example shot (16:9) -> 4:3 around the roll
ex = Image.open(os.path.join(HERE, 'example.png'))
save(ex.crop((203, 0, 1227, 768)), 'jewellery-green-roll')

# social preview 1200x630 from the hero group
hg = Image.open(os.path.join(HERE, 'out', 'hero-group.png')).convert('RGB')
w = 2336; h = round(w * 630 / 1200); t = 1055 - h // 2
og = hg.crop((0, max(0, t), w, max(0, t) + h)).resize((1200, 630), Image.LANCZOS)
og.save(os.path.join(OUT, 'og-image.jpg'), quality=84, optimize=True)
print('og-image ok')
