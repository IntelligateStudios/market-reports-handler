#!/usr/bin/env python3
"""The Miro frames for "Colours three more times": writes col3/miro/parts-1.svg (the four counts side by side and
the background table) and parts-2.svg (reels and bonus), Canvas Composer SVG, and one per-game chart PNG per part.
Reads the handler's documents/excel-list-games.json (`colours`, `colourParts`)."""
import json, math
from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).parent / 'miro'
d = json.loads(Path('/home/user/market-reports-handler/documents/excel-list-games.json').read_text())
co, cp = d['colours'], d['colourParts']
ORDER = [f['family'] for f in sorted(co['families'], key=lambda x: -x['share'])]
pct = lambda v: '%.1f%%' % (v * 100)
T = lambda x, y, s, size=26, bold=False, fill='#1a1a1a': f'<text x="{x}" y="{y}" font-size="{size}"' + (' font-weight="bold"' if bold else '') + f' fill="{fill}" font-family="noto_sans">{escape(str(s))}</text>'
TA = lambda x, y, w, s, size=20, fill='#595959': f'<textArea x="{x}" y="{y}" width="{w}" font-size="{size}" fill="{fill}" font-family="noto_sans">{s}</textArea>'
def R(x, y, w, h, c):
    return f'<rect x="{x}" y="{y}" width="{max(w, 4)}" height="{h}" fill="{c}" stroke="{"#b0b0b0" if c > "#e0e0e0" else c}" />'
def frame(fid, y, w, h, title, body):
    t = escape(title, {'"': '&quot;'})
    return f'<g id="{fid}" transform="translate(2560,{y})" data-frame="{t}">\n<rect data-type="frame" x="0" y="0" width="{w}" height="{h}" fill="#ffffff" data-title="{t}" />\n' + '\n'.join(body) + '\n</g>'
W = 3240
# frame A: side by side
fam = {'whole': {f['family']: f for f in co['families']}, **{n: {f['family']: f for f in cp[n]['families']} for n in cp}}
cols = [('whole', f"Whole screen ({co['games']} games)", 420), ('background', f"Background only ({cp['background']['games']})", 1120), ('reels', f"Reels only ({cp['reels']['games']})", 1820), ('bonus', f"Bonus only ({cp['bonus']['games']})", 2520)]
a = [TA(64, 40, 3112, 'The colour count of &quot;Colours in numbers&quot; made three more times, each on one part of the screen. Reels: the reel window, symbols included. Background: the scene round the reels, without interface, logo, prize meters and the collectors fixed to the reel frame. Bonus: one whole frame of the bonus round. Each bar is drawn in the measured mean colour of that family in that part; its length is the share of the measured pixels. The largest figure of each row is in bold.'),
     TA(1580, 190, 1500, '<b>How the parts were cut.</b> Three of the screens: the reels outlined in green, the background at full colour, everything else dimmed. The reel window and the interface were marked by eye on every main screen and checked by drawing them back.<br/><br/><b>What it shows.</b> Backgrounds are blue first (22.8%), reels are orange first (19.5%), bonus rounds turn orange and red (25.1% and 23.4%). Yellow lives on the reels, not behind them.', 22, '#1a1a1a'),
     T(64, 520, 'Colour', 22, True)] + [T(x, 520, t, 22, True) for _, t, x in cols]
for i, k in enumerate(ORDER):
    y = 550 + i * 84
    vals = {n: fam[n][k]['share'] for n, _, _ in cols}
    a.append(T(64, y + 36, k, 28, True))
    for n, _, x in cols:
        w = round(vals[n] * 2000)
        a += [R(x, y, w, 48, fam[n][k]['meanColour']), T(x + max(w, 4) + 14, y + 35, pct(vals[n]), 26, vals[n] == max(vals.values()))]
A = frame('fparts', 19300, W, 1540, 'Colours by part: whole screen, background, reels, bonus (measured)', a)
def part_frame(fid, y, h, name, title, intro, extra_head, extra_cells, note=None):
    t = cp[name]
    b = [TA(64, 40, 3112, intro), T(64, 206, 'Colour', 22, True), T(560, 206, 'Share of measured pixels', 22, True), T(1800, 206, 'Largest colour in (games)', 22, True), T(2120, 206, '10%+ of the part (games)', 22, True)]
    b += [T(x, 206, s, 22, True) for x, s in extra_head]
    for i, f in enumerate(sorted(t['families'], key=lambda x: -x['share'])):
        yy = 230 + i * 84
        w = round(f['share'] * 4400)
        chrom = f['family'] not in ('black', 'grey', 'white')
        b += [R(64, yy, 64, 64, f['meanColour']), T(150, yy + 42, f['family'], 28, True), R(560, yy + 8, w, 48, f['meanColour']), T(560 + max(w, 4) + 16, yy + 42, pct(f['share']), 26, True),
              T(1800, yy + 42, f['dominantIn'] if chrom else '-'), T(2120, yy + 42, f['atLeast10'])]
        b += [T(x, yy + 42, s) for x, s in extra_cells(f)]
    if note:
        b.append(TA(64, 1170, 3112, note))
    return frame(fid, y, W, h, title, b)
thirds = lambda t: ([(2440, 'Top third by Theo'), (2720, 'Bottom third')], lambda f: [(2440, pct(f['shareTopThird'])), (2720, pct(f['shareBottomThird']))])
bg, rl, bn = cp['background'], cp['reels'], cp['bonus']
left = '; '.join(f"{x['game']} ({x['why']})" for x in sorted(bg['leftOut'], key=lambda x: x['row']))
B = part_frame('fbg', 20960, 2400, 'background', f"Colours of the background only ({bg['games']} games, measured)",
    f"What is left of each main screen after the reel window, its frame, the interface, the logo, the prize meters and the collectors fixed to the reel frame. Characters and scenery beside the reels stay in. Top and bottom third: the {bg['thirdSize']} games with the highest and the {bg['thirdSize']} with the lowest Theo Win Index ({bg['theoGames']} games have a figure), a hint, not a finding. Under the table: every game's background as a bar of its colour shares.",
    *thirds(bg), note=escape('Left out, no background to measure: ' + left + '.'))
C = part_frame('frl', 23480, 2440, 'reels', f"Colours of the reels only ({rl['games']} games, measured)",
    f"The reel window of each main screen with the symbols that were on it in the screenshot. Top and bottom third: {rl['thirdSize']} games each by Theo Win Index ({rl['theoGames']} games have a figure), a hint, not a finding. Three screens are photos of cabinets. Under the table: every game's reels as a bar of its colour shares.", *thirds(rl))
main = {p['key']: p for p in co['perGame']}
both = [g for g in bn['perGame'] if g['key'] in main and 'list screenshot' not in g.get('source', '')]
def same(f):
    k = f['family']; m = sum(main[g['key']]['shares'][k] for g in both) / len(both); bb = sum(g['shares'][k] for g in both) / len(both)
    return [(2440, pct(m)), (2720, pct(bb)), (2960, '%+.1f pts' % ((bb - m) * 100))]
own = sum('list screenshot' not in g.get('source', '') for g in bn['perGame'])
D = part_frame('fbn', 26040, 1740, 'bonus', f"Colours of the bonus only ({bn['games']} games, measured)",
    f"One whole frame of the bonus round per game, interface included: {own} from our own captures, {bn['games'] - own} list screenshots that show a bonus round. The other games of the list have no bonus frame yet. The last three columns compare the same {len(both)} games: their main screen, their bonus frame (mean of each game's share) and the change. Under the table: every bonus frame as a bar of its colour shares.",
    [(2440, f'Same {len(both)}: main'), (2720, 'Bonus'), (2960, 'Change')], same)
(H / 'parts-1.svg').write_text('<svg>\n' + A + '\n' + B + '\n</svg>')
(H / 'parts-2.svg').write_text('<svg>\n' + C + '\n' + D + '\n</svg>')
# per-game charts
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22); bold = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
for name in cp:
    t = cp[name]; mean = {f['family']: f['meanColour'] for f in t['families']}
    games = sorted(t['perGame'], key=lambda g: g['row']); rows = math.ceil(len(games) / 3)
    im = Image.new('RGB', (3040, 70 + rows * 44 + 16), 'white'); dr = ImageDraw.Draw(im)
    x = 10
    for k in ORDER:
        dr.rectangle([x, 14, x + 30, 44], fill=mean[k], outline='#b0b0b0'); dr.text((x + 38, 16), k, fill='#1a1a1a', font=bold); x += 60 + dr.textlength(k, font=bold) + 30
    for i, g in enumerate(games):
        cx, cy = (i // rows) * 1015 + 10, 70 + (i % rows) * 44
        label = f"{g['row']}  {g['game']}"
        while dr.textlength(label, font=font) > 420: label = label[:-2].rstrip() + '…'
        dr.text((cx, cy + 6), label, fill='#1a1a1a', font=font)
        bx = cx + 432
        for k in ORDER:
            w = g['shares'][k] * 560
            if w >= 0.5: dr.rectangle([bx, cy + 4, bx + w, cy + 36], fill=mean[k])
            bx += w
        dr.rectangle([cx + 432, cy + 4, cx + 992, cy + 36], outline='#b0b0b0')
    im.save(H / f'per-game-{name}.png')
    print(name, im.size)
how = Image.open('/home/user/market-reports-handler/documents/excel-list-games/colour-parts-how.webp').convert('RGB'); how.save(H / 'how.jpg', quality=88); print('how', how.size)
for f in ('parts-1.svg', 'parts-2.svg'): print(f, len((H / f).read_text()))
