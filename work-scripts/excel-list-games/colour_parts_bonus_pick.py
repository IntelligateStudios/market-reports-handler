#!/usr/bin/env python3
"""The bonus-round frame chosen for each list game we captured ourselves: copies a 640 px WebP of each into
<out>/<key>.webp and writes <out>/bonus.json (key, source run, frame, what it shows). Reads Games-AI-art
runs/<run>/game-screens and Intelligate HQ's competitor media. A contact sheet goes to col3/sheets/bonus.jpg."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
G = Path('/home/user/Games-AI-art/runs'); HQ = Path('/home/user/intelligate-ai')
PICK = [
 ('igt-cash-eruption', G/'2026-11-25-1658-igt-cash-eruption/game-screens/bonus-02-early.webp', 'Fireball bonus (hold and respin) under way'),
 ('octoplay-fire-rail-express-hold-and-win', G/'2026-11-26-1556-octoplay-fire-rail-express-hold-win/game-screens/15-hold-05-bonus-collect.webp', 'Hold and Win bonus board'),
 ('whitehat-frankensteins-fortune', G/'2026-11-27-1019-whitehat-frankensteins-fort*/game-screens/15-cash-trail.webp', 'Cash Trail bonus'),
 ('whitehat-frankensteins-fortune#2', G/'2026-11-27-1019-whitehat-frankensteins-fort*/game-screens/25-frankie-spins.webp', 'Frankie Spins'),
 ('atlanticdigital-jewel-boom-xxx', G/'2026-11-27-1509-atlanticdigital-jewel-boom-*/game-screens/07-jackpot-round.webp', 'Jackpot round'),
 ('igt-triple-cash-eruption', G/'2026-11-26-1019-igt-triple-cash-eruption/game-screens/bonus-07-later.webp', 'Fireball bonus on the crater, later'),
 ('inspired-bigger-piggy-bank-superwheel', G/'2026-11-27-0438-inspired-bigger-piggy-bank-*/game-screens/13-freespins-coins.webp', 'Free spins in the gold vault'),
 ('octoplay-break-the-diamond-piggy', G/'2026-11-27-0958-octoplay-break-the-diamond-*/game-screens/13-unlock-02-mr-piggy.webp', 'Feature unlocked: Mr. Piggy'),
 ('lnw-dancing-drums-tower', G/'2026-11-27-1549-lnw-dancing-drums-tower/game-screens/25-free-spins-start.webp', 'Single-drum free spins'),
 ('ags-capital-gains', G/'2026-11-26-1037-ags-capital-gains/game-screens/08-bonus-nine.webp', 'Money Charge bonus'),
 ('kendoo-4-gold-cards', G/'2026-11-27-2126-kendoo-4-gold-carts/game-screens/bonus-03.webp', 'Bonus Game, board grown to five rows'),
 ('kendoo-locomoto', G/'2026-11-28-1826-kendoo-locomotoro/game-screens/bonus-03.webp', 'Toro Bonus board'),
 ('unknown-lucky-penny-2', G/'2026-11-28-2047-3oaks-lucky-penny-2/game-screens/fs-02.webp', 'Free spins on the moonlit forest'),
 ('3oaks-more-magic-apples', G/'2026-11-29-0808-3oaks-more-magic-apple/game-screens/bonus-02.webp', 'Bonus Game in the night forest'),
 ('koala-voltage-blitz', G/'2026-11-29-1039-koala-voltage-blitz-vortex/game-screens/hw-04.webp', 'Hold and Win board'),
 ('kendoo-zeus-power', G/'2026-11-28-1954-kendoo-zeus-power/game-screens/bonus-04.webp', 'Bonus board on the blue backdrop'),
 ('pragmatic-zeus-vs-hades-pop', G/'2026-11-24-1733-pragmatic-zeus-vs-hades-pop/game-screens/fs1-03-free-spin-counter.webp', 'Free spins'),
 ('pragmatic-gates-of-olympus', HQ/'records/competitor-media/2026-11-22-1215-pragmatic-gates-of-olympus/fs1-06-first-free-spin.webp', 'Free spins, first spin'),
 ('bigbart-wild-wagon', HQ/'records/competitor-media/2026-11-24-1056-bigbart-wild-wagon/heist-respins.webp', 'Heist (hold and respin), mid-round'),
 ('pragmatic-sweet-bonanza', HQ/'dist/assets/competitor-gdds/2026-11-20-1143-pragmatic-sweet-bonanza/fs1-05-first-free-spin.webp', 'Free spins, first spin'),
]
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 14)
cells, meta = [], []
for key, pat, shows in PICK:
    hits = sorted(pat.parent.parent.parent.glob(str(pat.relative_to(pat.parent.parent.parent)))) if '*' in str(pat) else [pat]
    p = hits[0]
    im = Image.open(p).convert('RGB')
    w = im.resize((640, round(im.height*640/im.width)), Image.LANCZOS) if im.width > 640 else im
    w.save(out/f"{key.replace('#2','-alt')}.webp", 'WEBP', quality=74, method=6)
    root = 'Games-AI-art run ' + p.parts[p.parts.index('runs')+1] if 'runs' in p.parts else 'Intelligate HQ competitor GDD run ' + p.parent.name
    meta.append({'key': key, 'source': root, 'frame': p.name, 'shows': shows})
    c = w.resize((400, round(w.height*400/w.width))); ImageDraw.Draw(c).text((4, 4), key[:44], fill='white', font=font, stroke_width=3, stroke_fill='black'); cells.append(c)
(out/'bonus.json').write_text(json.dumps(meta, indent=1))
h = max(c.height for c in cells); sheet = Image.new('RGB', (4*404, ((len(cells)+3)//4)*(h+4)), (40, 40, 40))
for i, c in enumerate(cells): sheet.paste(c, ((i % 4)*404, (i//4)*(h+4)))
sheet.save(Path(__file__).parent/'sheets/bonus.jpg', quality=82)
print(len(cells))
