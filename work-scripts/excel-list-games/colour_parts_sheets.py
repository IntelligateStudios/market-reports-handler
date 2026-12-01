#!/usr/bin/env python3
"""Contact sheets of the list's main screens with a 10% grid, to mark each game's reel window by eye.
Reads the handler's board.json and documents/excel-list-games/<key>.webp; writes col3/sheets/grid-NN.jpg and
col3/order.json. With boxes.json present, draws the marked boxes instead (col3/sheets/check-NN.jpg)."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path('/home/user/market-reports-handler'); H = Path(__file__).parent
board = json.loads((R/'boards/2026-12-01-excel-list-games/board.json').read_text())
keys, seen = [], set()
for g in board['games']:
    k = g['key']
    if (g.get('screen') or {}).get('kind') in ('our frame', 'web') and (R/f'documents/excel-list-games/{k}.webp').exists():
        src = g['screen'].get('original') or k
        if src in seen: continue
        seen.add(src); keys.append({'row': g['row'], 'key': k, 'game': g['game']})
(H/'order.json').write_text(json.dumps(keys, indent=1))
boxes = json.loads((H/'boxes.json').read_text()) if (H/'boxes.json').exists() and 'check' in sys.argv else None
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
W, PER = 800, 8
for s in range(0, len(keys), PER):
    cells = []
    for n, e in enumerate(keys[s:s+PER]):
        im = Image.open(R/f"documents/excel-list-games/{e['key']}.webp").convert('RGB')
        im = im.resize((W, round(im.height*W/im.width)))
        if im.height > 560: im = im.resize((round(W*560/im.height), 560))
        W0 = im.width
        d = ImageDraw.Draw(im, 'RGBA')
        if boxes is None:
            for i in range(1, 10):
                x, y = i*W0//10, i*im.height//10
                d.line([(x, 0), (x, im.height)], fill=(255, 255, 0, 150), width=1); d.line([(0, y), (W0, y)], fill=(0, 255, 255, 150), width=1)
                d.text((x+2, 2), str(i), fill=(255, 255, 0, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0, 255)); d.text((2, y+1), str(i), fill=(0, 255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0, 255))
        else:
            b = boxes.get(e['key'], {})
            def px(bx): return [bx[0]*W0, bx[1]*im.height, bx[2]*W0, bx[3]*im.height]
            [d.rectangle(px(r), outline=(0, 255, 0, 255), width=4) for r in b.get('reels', [])]
            for u in b.get('skip', []): d.rectangle(px(u), outline=(255, 0, 0, 255), fill=(255, 0, 0, 70), width=2)
        d.text((6, im.height-22), f"{s+n} r{e['row']} {e['key']}", fill=(255, 255, 255, 255), font=font, stroke_width=3, stroke_fill=(0, 0, 0, 255))
        cells.append(im)
    rows = [cells[i:i+2] for i in range(0, len(cells), 2)]
    hs = [max(c.height for c in r) for r in rows]
    sheet = Image.new('RGB', (2*W+6, sum(hs)+6*len(rows)), (40, 40, 40))
    y = 0
    for r, h in zip(rows, hs):
        for j, c in enumerate(r): sheet.paste(c, (j*(W+6), y))
        y += h+6
    sheet.save(H/'sheets'/f"{'check' if boxes is not None else 'grid'}-{s//PER:02d}.jpg", quality=82)
print(len(keys), 'screens')
