# scratch: adds the six Playson games of the Miro board to the Backgrounds section, after work-scripts/backgrounds/build_doc.py.
# Reads board_data.py, measured.json (measure_board.py) and the handler's documents/background-data.json and
# background-recommendations.md; writes those two files: `boardGames` and `boardPart` in the data, and the part
# "## Playson games from the Miro board" before "## Method and limits" (replaced if there), plus one line in the
# opening and one under Limits. Run again after build_doc.py, then tools/background_thumbs.py for its pictures table.
import json, os, sys
S = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, S)
from board_data import G, READ, BOARD
H = sys.argv[1] if len(sys.argv) > 1 else '/home/user/market-reports-handler/'
M = json.load(open(S + 'measured.json'))
DATA, DOC = H + 'documents/background-data.json', H + 'documents/background-recommendations.md'
PART = '## Playson games from the Miro board'
BOARD_HEADING = "### What the board games' backgrounds are (read)"
ASKED = "We have the part of miro board games - it's the playson"
f2 = lambda v: '%.2f' % v
link = lambda g: f"[{READ[g['id']]['short']}](#game-{g['id']})"
games = []
for g in G:
    r, m = READ[g['id']], M[g['id']]
    games.append({'id': g['id'], 'name': g['name'], 'provider': 'Playson', 'run': g['run'], 'source': {'board': BOARD, 'market': g['market'], 'marketSource': "the board's own note"},
                  'measured': m,
                  'read': {'gameBackground': {'type': r['bgType'], 'label': r['bgTypeLabel'], 'description': r['bg'], 'elements': r['elements'], 'elementCount': len(r['elements']),
                                              'layers': r['layered'], 'builtAs': r['builtAs'], 'motion': r['motion'], 'motionLabel': r['motionLabel'],
                                              'motionSource': "the run's own reading (analysis/*.json); not checked by this section, which looked at stills"},
                           'reelWindow': {'type': r['winType'], 'label': r['winLabel'], 'description': r['win']},
                           'featureMode': {'kinds': r['featureKind'], 'seen': r['seen'], 'description': r['feature']},
                           'caveat': r['caveat'], 'picturesOpened': ['runs/' + g['run'] + '/' + p for p in r['opened']]}})
# Checks against the recommendations' targets (as the document states them)
def checks(x):
    m, rd = x['measured'], x['read']
    w, bg, s = m['reelWindow'], m['gameBackground'], m['symbols']
    sw = m['between']['symbolsVsReelWindow']['ratio']
    darker = m['between']['reelWindowVsGameBackground']['darker'] == 'reel window'
    c1 = w['brightness'] <= 0.18 and w['contrast'] <= 0.17 and darker
    c2 = sw >= 4
    c3 = 0.10 <= bg['brightness'] <= 0.40 and bg['brightness'] < s['brightness']
    c4 = rd['gameBackground']['elementCount'] <= 5
    if rd['gameBackground']['type'] == 'scene':
        c5, p5 = 0.45 <= bg['saturation'] <= 0.75, 'several hues'
    else:
        c5, p5 = bg['saturation'] >= 0.9 and bg['brightness'] <= 0.30, 'one hue'
    return dict(c1=c1, c2=c2, c3=c3, c4=c4, c5=c5, p5=p5, sw=sw, darker=darker)
yn = lambda b: 'yes' if b else 'no'
md = [PART, '',
      f'Added 30 Nov 2026, asked in that day\'s session: "{ASKED}". The six Playson games of the Miro board of reference games (`boards/{BOARD}`), in the board\'s order, analysed in Games-AI-art on 29 Nov 2026. They are picks from the board, not ranked in a market report: they have no Theo rank, and the recommendations and figures above, which rest on the sixteen ranked leaders, do not count them. They are measured and read exactly as the leaders are (Method), on each game\'s base-game screenshot `02-base`, and checked against the recommendations\' targets below. "Market" is the board\'s own note.', '',
      BOARD_HEADING, '', '| Game | Market | Game background | Elements | Reel window |', '| --- | --- | --- | --- | --- |']
for x, g in zip(games, G):
    rd = x['read']; md.append(f"| {link(g)} | {g['market']} | {rd['gameBackground']['label']} | {rd['gameBackground']['elementCount']} | {rd['reelWindow']['label']} |")
md += ['', '### How the board games\' backgrounds are built', '', 'The motion column repeats each run\'s own reading of its frames and files; this section looked at stills.', '', '| Game | Built as | Motion |', '| --- | --- | --- |']
for x, g in zip(games, G):
    md.append(f"| {link(g)} | {x['read']['gameBackground']['builtAs']} | {x['read']['gameBackground']['motionLabel']} |")
md += ['', '### Board games: game background (measured)', '', 'The last column is the base background art file\'s own brightness, contrast and saturation from the run\'s `art.json`.', '', '| Game | Brightness | Contrast | Saturation | Art file |', '| --- | --- | --- | --- | --- |']
for x, g in zip(games, G):
    b = x['measured']['gameBackground']; af = x['measured']['artFiles']['baseBackground']
    art = ' · '.join(f2(a[k]) for a in af[:1] for k in ('brightness', 'contrast', 'saturation')) if af else 'no single file'
    md.append(f"| {link(g)} | {f2(b['brightness'])} | {f2(b['contrast'])} | {f2(b['saturation'])} | {art} |")
md += ['', '### Board games: reel window and symbols (measured)', '', '| Game | Window brightness | Window contrast | Window saturation | Symbols brightness | Symbols saturation |', '| --- | --- | --- | --- | --- | --- |']
for x, g in zip(games, G):
    w, s = x['measured']['reelWindow'], x['measured']['symbols']
    md.append(f"| {link(g)} | {f2(w['brightness'])} | {f2(w['contrast'])} | {f2(w['saturation'])} | {f2(s['brightness'])} | {f2(s['saturation'])} |")
md += ['', '### Board games: contrast between regions (measured)', '', 'Luminance ratio of the brighter region to the darker one; 1.00 is no difference.', '', '| Game | Symbols to window | Window to game background | Darker of the two |', '| --- | --- | --- | --- |']
for x, g in zip(games, G):
    b = x['measured']['between']
    md.append(f"| {link(g)} | {f2(b['symbolsVsReelWindow']['ratio'])} | {f2(b['reelWindowVsGameBackground']['ratio'])} | {'window' if b['reelWindowVsGameBackground']['darker'] == 'reel window' else 'background'} |")
md += ['', '### Board games: feature mode (read, with the art files\' measured brightness)', '', '| Game | Change | Seen | Base file brightness | Feature file brightness |', '| --- | --- | --- | --- | --- |']
for x, g in zip(games, G):
    af = x['measured']['artFiles']; fm = x['read']['featureMode']
    base = '; '.join(f2(a['brightness']) for a in af['baseBackground']) or '–'
    feat = '; '.join(f"{k} {f2(v['brightness'])}" for k, v in af['featureBackground'].items()) or '–'
    md.append(f"| {link(g)} | {', '.join(k.capitalize() if i == 0 else k for i, k in enumerate(fm['kinds']))} | {fm['seen']} | {base} | {feat} |")
md += ['', '### Board games against the recommendations (measured and read)', '',
       'Each column is one recommendation\'s target as stated above: 1, window brightness 0.18 or less, contrast 0.17 or less and darker than the game background; 2, symbols to window 4:1 or more; 3, game background brightness 0.10 to 0.40 and darker than the symbols; 4, five groups of elements at most; 5, one hue saturated 0.9 or more at brightness 0.30 or less, or several hues at 0.45 to 0.75. The pattern applied in 5 follows the background type read above (a scene counts as several hues).', '',
       '| Game | 1. Window | 2. Symbols to window | 3. Game background | 4. Elements | 5. Saturation |', '| --- | --- | --- | --- | --- | --- |']
C = {}
for x, g in zip(games, G):
    c = C[g['id']] = checks(x)
    m = x['measured']; w, bg = m['reelWindow'], m['gameBackground']
    md.append(f"| {link(g)} | {yn(c['c1'])} ({f2(w['brightness'])}, {f2(w['contrast'])}, {'darker' if c['darker'] else 'lighter'}) | {yn(c['c2'])} ({f2(c['sw'])}) | {yn(c['c3'])} ({f2(bg['brightness'])}{'' if bg['brightness'] < m['symbols']['brightness'] else ', symbols ' + f2(m['symbols']['brightness'])}) | {yn(c['c4'])} ({x['read']['gameBackground']['elementCount']}) | {yn(c['c5'])} ({c['p5']}, {f2(bg['saturation'])}) |")
names = lambda key, val=True: [link(g) for g in G if C[g['id']][key] == val]
def say(lst): return lst[0] if len(lst) == 1 else ', '.join(lst[:-1]) + ' and ' + lst[-1]
md += ['', '**Read across the six** (counts from the table above):', '']
md.append(f"- **Window (1):** {len(names('c1'))} of 6 meet it in full ({say(names('c1')) if names('c1') else 'none'}). Coin Strike and Coin Strike 2 keep the window dark (0.08) but lighter than their near-black sky, with a light-to-dark gradient inside each column, so their window contrast is high. [4 Pots Riches](#game-playson-4-pots-riches) does the opposite of the recommendation: a cream window (0.86), brighter than its symbols (0.60) and its scene (0.39).")
md.append(f"- **Symbols to window (2):** {len(names('c2'))} of 6 reach 4:1 ({say(names('c2'))}).")
md.append(f"- **Game background (3):** {len(names('c3'))} of 6 sit in 0.10 to 0.40 and darker than the symbols ({say(names('c3'))}); Coin Strike and Coin Strike 2 are darker still (0.03 and 0.07).")
md.append('- **Elements (4):** every one of the six holds two to four groups.')
md.append(f"- **Saturation (5):** {len(names('c5'))} of 6 follow one of the two patterns ({say(names('c5'))}).")
md.append('- **Family look.** The three Coin Strike games share one dark blue field and one blue glass reel window; what changes from game to game is the light on the field (a violet burst, a blue burst with gold sparks, a cyan burst) and the board size. That this is one template re-lit per sequel is inference from the files and the screens.')
md += ['', '### The board games, one by one', '', 'Descriptions are read from the pictures named in the data file (`boardGames`); the screenshot each measure used is named at the end of each note.', '']
for x, g in zip(games, G):
    rd = x['read']; gb = rd['gameBackground']; n = gb['elementCount']
    cav = (' ' + rd['caveat']) if rd['caveat'] else ''
    md.append(f"- **{link(g)}** (Playson; Miro board, market {g['market']} as the board notes). {gb['description']} {n} group{'s' if n != 1 else ''}: {', '.join(gb['elements'])}. **Reel window:** {rd['reelWindow']['description']} **Feature mode:** {rd['featureMode']['description']}{cav} Measured on `02-base.webp`.")
part = '\n'.join(md) + '\n\n'
s = open(DOC).read()
if PART in s:
    s = s[:s.index(PART)] + s[s.index('## Method and limits'):]
s = s.replace('## Method and limits', part + '## Method and limits', 1)
OPEN = 'So this says what the leaders we could open do, not what the market does.'
ADD = ' The six Playson games of the Miro board are measured the same way in their own part, [Playson games from the Miro board](#backgrounds), and are not counted here.'
if ADD not in s:
    assert s.count(OPEN) == 1; s = s.replace(OPEN, OPEN + ADD)
LIM = '- **One frame.**'
LADD = '- **The board games.** The six Playson games have one base-game screenshot each and no feature seen in play; their feature modes are read from the files.\n'
if LADD not in s:
    assert s.count(LIM) == 1; s = s.replace(LIM, LADD + LIM)
open(DOC, 'w').write(s)
d = json.load(open(DATA))
d['boardGames'] = games
d['boardPart'] = {'asked': ASKED, 'added': '2026-11-30', 'board': BOARD, 'note': 'Picks from the Miro board, not ranked in a market report: no Theo rank, not counted in the recommendations or the summary of the sixteen leaders. Measured and read by the same method; screenshot 02-base of each run.',
                  'againstRecommendations': {g['id']: {k: v for k, v in C[g['id']].items()} for g in G}}
json.dump(d, open(DATA, 'w'), indent=1, ensure_ascii=False)
print('part', len(part), 'chars;', len(games), 'board games')
