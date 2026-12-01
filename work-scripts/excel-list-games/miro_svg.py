# scratch: writes the Canvas Composer SVG of the Miro board "Excel list games: backgrounds" from the handler's
# boards/2026-12-01-excel-list-games/board.json, documents/excel-list-games.json and registry/games.json.
# Writes <scratch>/miro.svg and <scratch>/gallery.json (where each screenshot goes inside the gallery frame).
import json, sys
from xml.sax.saxutils import escape as x
S, H = sys.argv[1], sys.argv[2]
b = json.load(open(H + '/boards/2026-12-01-excel-list-games/board.json'))['games']
d = json.load(open(H + '/documents/excel-list-games.json'))
L = {g['id']: g for g in json.load(open(H + '/registry/games.json'))['games']}
q = lambda s: x(str(s), {'"': '&quot;'})
F = 'font-family="noto_sans"'
out = ['<svg>']
out.append(f'<text x="0" y="90" font-size="90" font-weight="bold" fill="#1a1a1a" {F}>Excel list games: what the backgrounds are</text>')
out.append(f'<textArea x="0" y="130" width="3000" font-size="33" fill="#595959" {F}>The 103 games of game_list_top_performer_.xlsx (1 Dec 2026). 76 rows have a screenshot of the base game: our own frames from Games AI art runs for analysed games, public screenshots for the rest (source per row in the summary report). Readings are written from one screenshot each; measures come from pixels. Competitors\' art, for study inside the studio only.</textArea>')
# Summary frame
sm = [s for s in d['summary'] if s.startswith('- ')]
out.append('<g id="fsum" transform="translate(0,400)" data-frame="What the list shows">')
out.append('<rect data-type="frame" x="0" y="0" width="2400" height="1500" fill="#ffffff" data-title="What the list shows" />')
stats = [('75', 'games read from a screenshot'), ('31', 'backgrounds are scenes'), ('3', 'background element groups (median)'), ('70 of 75', 'reel windows are opaque'), ('0.28', 'edge brightness (median, measured)'), ('0.67', 'edge saturation (median, measured)')]
for i, (n, t) in enumerate(stats):
    cx, cy = 64 + (i % 3) * 768, 64 + (i // 3) * 300
    out.append(f'<rect id="st{i}" x="{cx}" y="{cy}" width="720" height="260" fill="#f0f5fd" stroke="#659df2" data-content="&lt;b&gt;{q(n)}&lt;/b&gt;&lt;br/&gt;{q(t)}" font-size="48" {F} />')
body = '<br/><br/>'.join(q(s[2:].replace('**', '')) for s in sm)
out.append(f'<textArea x="64" y="700" width="2272" font-size="24" fill="#595959" {F}>{body}</textArea>')
out.append('</g>')
# Proposals frame
out.append('<g id="fprop" transform="translate(2560,400)" data-frame="Ten proposed backgrounds">')
out.append('<rect data-type="frame" x="0" y="0" width="3460" height="1500" fill="#ffffff" data-title="Ten proposed backgrounds" />')
for i, p in enumerate(d['proposals']):
    cx, cy = 64 + (i % 5) * 672, 64 + (i // 5) * 700
    txt = f'&lt;b&gt;{i + 1}. {q(p["title"])}&lt;/b&gt;&lt;br/&gt;&lt;br/&gt;{q(p["background"])}&lt;br/&gt;&lt;br/&gt;&lt;b&gt;Reel window:&lt;/b&gt; {q(p["reelWindow"])}&lt;br/&gt;&lt;b&gt;Targets:&lt;/b&gt; {q(p["targets"])}&lt;br/&gt;&lt;b&gt;Rests on:&lt;/b&gt; {q(p["restsOn"])}'
    out.append(f'<rect id="pr{i}" x="{cx}" y="{cy}" width="640" height="640" fill="#fff5ed" stroke="#fe9f4d" data-content="{txt}" font-size="18" text-align="left" {F} />')
out.append('</g>')
# Table
cols = ['Row', 'Game', 'Provider', 'Art analysis', 'Screenshot', 'Game background', 'Elements', 'Reel window', 'Mood and colours']
rows = []
for e in b:
    g = L.get(e.get('id') or '') or {}
    r = (d['games'].get(e['key']) or {}).get('read') or {}
    sc = e['screen']
    st = (g.get('analysis', {}).get('art', {}).get('status')) or 'none'
    rows.append([e['row'], g.get('name') or e['game'], g.get('provider') or e.get('provider') or '', st, {'our frame': 'Our frame', 'web': 'Web'}.get(sc['kind'], 'None found'), r.get('background', ''), r.get('elements', ''), r.get('reelWindow', ''), r.get('mood', '')])
th = ''.join([
    '<th data-type="number">Row</th>', '<th data-role="title">Game</th>', '<th>Provider</th>',
    '<th data-type="select" data-options="complete:green, running:yellow, blocked:red, none:gray">Art analysis</th>',
    '<th data-type="select" data-options="Our frame:blue, Web:cyan, None found:light_gray">Screenshot</th>',
    '<th>Game background</th>', '<th data-type="number">Elements</th>', '<th>Reel window</th>', '<th>Mood and colours</th>'])
trs = ''.join('<tr>' + ''.join(f'<td>{q(c)}</td>' for c in r) + '</tr>' for r in rows)
out.append(f'<foreignObject id="tbl" x="0" y="2100" width="3000" height="4200" data-type="table" data-title="What the backgrounds are (read)"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></foreignObject>')
# Gallery frame with captions; images placed later
shots = [(e, (d['games'].get(e['key']) or {}).get('read') or {}) for e in b if e['screen']['kind'] != 'none']
C, CW, CH, PAD = 8, 520, 400, 64
rowsN = (len(shots) + C - 1) // C
GW, GH = C * CW + PAD * 2 - 40, rowsN * CH + PAD * 2
GX, GY = 6400, 400
out.append(f'<g id="fgal" transform="translate({GX},{GY})" data-frame="Main screens">')
out.append(f'<rect data-type="frame" x="0" y="0" width="{GW}" height="{GH}" fill="#ffffff" data-title="Main screens" />')
gal = []
for i, (e, r) in enumerate(shots):
    cx, cy = PAD + (i % C) * CW, PAD + (i // C) * CH
    g = L.get(e.get('id') or '') or {}
    name = g.get('name') or e['game']
    out.append(f'<textArea x="{cx}" y="{cy + 292}" width="480" font-size="18" fill="#1a1a1a" {F}><b>{e["row"]}. {q(name)}</b><br/>{q(r.get("background", ""))}</textArea>')
    gal.append({'key': e['key'], 'title': f'{e["row"]}. {name}', 'x': cx, 'y': cy, 'w': 480})
out.append('</g>')
out.append('</svg>')
open(S + '/miro.svg', 'w').write('\n'.join(out))
json.dump(gal, open(S + '/gallery.json', 'w'), indent=1)
print(len(''.join(out)), 'chars;', len(rows), 'rows;', len(gal), 'pictures; gallery', GW, 'x', GH)
