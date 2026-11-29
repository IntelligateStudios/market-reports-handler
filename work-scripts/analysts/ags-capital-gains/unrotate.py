# Reads each TexturePacker atlas in <run>/raw that holds rotated frames; writes the page again with every rotated
# sprite also laid upright in a strip added under the page, and the JSON pointing at the upright copy (rotated false).
# The first copy of each file is kept beside it as *.orig. Why: extract.py turns a TexturePacker-rotated sprite the
# wrong way (180 degrees off); this leaves tools untouched.
import json, os, sys, glob, shutil
from PIL import Image
d = sys.argv[1]
for jf in sorted(glob.glob(os.path.join(d, '*.json'))):
    if os.path.exists(jf + '.orig'):
        shutil.copyfile(jf + '.orig', jf); shutil.copyfile(jf[:-5] + '.png.orig', jf[:-5] + '.png')
    pack = json.load(open(jf))
    rot = [(k, v) for k, v in pack['frames'].items() if v.get('rotated')]
    if not rot: continue
    pf = jf[:-5] + '.png'
    shutil.copyfile(jf, jf + '.orig'); shutil.copyfile(pf, pf + '.orig')
    im = Image.open(pf).convert('RGBA')
    W = max(im.width, max(v['frame']['w'] for k, v in rot) + 4)
    x = y = 0; rowh = 0; places = []
    for k, v in rot:
        w, h = v['frame']['w'], v['frame']['h']
        if x + w + 2 > W: x = 0; y += rowh + 2; rowh = 0
        places.append((k, x, y)); x += w + 2; rowh = max(rowh, h)
    H = im.height + 2 + y + rowh
    new = Image.new('RGBA', (W, H), (0, 0, 0, 0)); new.paste(im, (0, 0))
    for (k, px, py), (_, v) in zip(places, rot):
        f = v['frame']
        piece = im.crop((f['x'], f['y'], f['x'] + f['h'], f['y'] + f['w'])).transpose(Image.Transpose.ROTATE_90)
        assert piece.size == (f['w'], f['h'])
        new.paste(piece, (px, im.height + 2 + py))
        f['x'], f['y'] = px, im.height + 2 + py
        v['rotated'] = False
    new.save(pf)
    pack.setdefault('meta', {})['size'] = {'w': W, 'h': H}
    json.dump(pack, open(jf, 'w'))
    print(os.path.basename(jf), len(rot), 'rotated sprites laid upright;', im.size, '->', new.size)
