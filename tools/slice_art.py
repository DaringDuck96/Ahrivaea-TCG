"""Cut a ChatGPT art image into card art, using tools/art-batches.json.

  python3 tools/slice_art.py <batch number> <image file>

2x2 grids become four 960x640 card images in public/art/<card id>.webp.
Hero images become portraits in public/art/heroes/<faction>.webp.
The black divider lines are found automatically, so slightly off-centre grids still split cleanly.
"""
import json, sys, os
from PIL import Image, ImageStat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def divider(img, axis):
    """Position of the darkest line near the middle (between 38% and 62%)."""
    g = img.convert('L')
    w, h = g.size
    n = w if axis == 'x' else h
    best, pos = None, n // 2
    for p in range(int(n * .38), int(n * .62)):
        box = (p, int(h * .05), p + 1, int(h * .95)) if axis == 'x' else (int(w * .05), p, int(w * .95), p + 1)
        v = ImageStat.Stat(g.crop(box)).mean[0]
        if best is None or v < best: best, pos = v, p
    return pos

def trim(img, frac=0.012):
    """Shave a thin edge off a panel so no divider line is left at its border."""
    w, h = img.size; dx, dy = int(w * frac), int(h * frac)
    return img.crop((dx, dy, w - dx, h - dy))

def fit(img, ratio):
    """Centre-crop to a width:height ratio."""
    w, h = img.size
    if w / h > ratio: nw = int(h * ratio); return img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    nh = int(w / ratio); return img.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))

def main(batch_no, path):
    batches = json.load(open(os.path.join(ROOT, 'tools', 'art-batches.json')))
    b = next(x for x in batches if x['batch'] == int(batch_no))
    img = Image.open(path).convert('RGB')
    w, h = img.size
    out = []
    if b['kind'] == 'grid':
        x, y = divider(img, 'x'), divider(img, 'y')
        panels = [(0, 0, x, y), (x, 0, w, y), (0, y, x, h), (x, y, w, h)]
        for cid, box in zip(b['cells'], panels):
            p = fit(trim(img.crop(box)), 1.5).resize((960, 640), Image.LANCZOS)
            dest = os.path.join(ROOT, 'public', 'art', cid + '.webp'); p.save(dest, quality=84, method=6); out.append(dest)
    else:
        if len(b['cells']) == 2:
            x = divider(img, 'x'); panels = [(0, 0, x, h), (x, 0, w, h)]
        else:
            panels = [(0, 0, w, h)]
        for cid, box in zip(b['cells'], panels):
            p = trim(img.crop(box)) if len(panels) > 1 else img.crop(box)
            p = p.resize((640, int(640 * p.size[1] / p.size[0])), Image.LANCZOS)
            dest = os.path.join(ROOT, 'public', 'art', 'heroes', cid.split(':')[1] + '.webp'); p.save(dest, quality=84, method=6); out.append(dest)
    for d in out: print('saved', os.path.relpath(d, ROOT))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
