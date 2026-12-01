# scratch: assembles the Excel list's board.json and documents/excel-list-games.json for the market reports handler.
# Reads the scratchpad's games.json (Excel rows matched to the ledger), own.json (our frames), shots/*.json (web
# screenshots), read-own.json, read-web1.json, read-web2.json and background-data.json's readings; copies each
# screenshot to orig/<key>.<ext>; writes boards/2026-12-01-excel-list-games/board.json and the `read` part of
# documents/excel-list-games.json in the handler.
import json, os, re, shutil, sys
S = sys.argv[1]
H = sys.argv[2]
rows = json.load(open(S + '/games.json'))
own = {x['id']: x for x in json.load(open(S + '/own.json'))}
reads = {}
for f in ('read-own.json', 'read-web1.json', 'read-web2.json'):
    reads.update(json.load(open(f'{S}/{f}')))
bd = json.load(open(H + '/documents/background-data.json'))
page = {x['id']: x['read'] for x in bd.get('games', []) + bd.get('boardGames', [])}
SKIP = {'aristocrat-buffalo-triple-power': 'Only a promo slide was found (a cabinet in a marketing picture), not the base game.',
        'gamesglobal-12-loaded-pots-drum-frenzy': 'The only picture found is of 12 Pots of Gold: Drum Frenzy, a sister game, so it is not used.'}
NEW = {'Voltage Blitz® Rapid - RubyPlay': ('Voltage Blitz Rapid', 'RubyPlay'),
       'Voltage Blitz® Rapid Boost - Koala Games': ('Voltage Blitz Rapid Boost', 'Koala Games'),
       'Thunder Coins XXXL: Hold and Win': ('Thunder Coins XXXL: Hold and Win', 'Playson'),
       'Pink Joker: Hold and Win': ('Pink Joker: Hold and Win', 'Playson'),
       '3 Luxor Pots: Hold and Win': ('3 Luxor Pots: Hold and Win', 'Playson'),
       'X1500 Sugar Teddy 2': ('X1500 Sugar Teddy 2', None),
       'Multidiamond XXL: Spins+': ('Multidiamond XXL: Spins+', 'Playson'),
       'Golden Penny x1000: Super Wheel': ('Golden Penny x1000: Super Wheel', 'Playson')}
os.makedirs(S + '/orig', exist_ok=True)
games, data = [], {}
for r in rows:
    e = {'row': r['row'], 'game': r['excel']}
    if r['excel'] == 'Coin Strike XXL: Hold and Win':
        gid, key = 'playson-coin-strike-xxl', 'playson-coin-strike-xxl-hold-and-win'
        e['is'] = gid
        e['note'] = 'Written in the file as "Coin Strike XXL: Hold and Win", the title the game\'s own client shows; the same game as row 94.'
    elif r['id']:
        gid, key = r['id'], r['id']
        e['is'] = gid
    else:
        name, prov = NEW[r['excel']]
        gid, key = None, 'new-' + re.sub(r'[^a-z0-9]+', '-', r['excel'].lower().replace('®', '')).strip('-')
        e.update({'game': name, 'provider': prov, 'new': True})
        if name != r['excel']:
            e['note'] = f'Written in the file as "{r["excel"]}".'
    e['key'] = key
    if gid:
        e['id'] = gid
    src = gid if gid in own else None
    sc = None
    if src:
        o = own[src]
        ext = os.path.splitext(o['src'])[1]
        shutil.copy(o['src'], f'{S}/orig/{key}{ext}')
        sc = {'original': key + ext, 'kind': 'our frame', 'source': o['source'], 'shows': o.get('caption') or 'Base game at rest'}
    else:
        j = f'{S}/shots/{key}.json'
        if os.path.exists(j) and key not in SKIP:
            d = json.load(open(j))
            if d.get('image') and os.path.exists(f'{S}/shots/{d["image"]}'):
                ext = os.path.splitext(d['image'])[1]
                if not os.path.exists(f'{S}/orig/{key}{ext}'):  # a crop made by hand stays
                    shutil.copy(f'{S}/shots/{d["image"]}', f'{S}/orig/{key}{ext}')
                sc = {'original': key + ext, 'kind': 'web', 'source': d.get('source'), 'page': d.get('page_url'), 'image': d.get('image_url'), 'shows': d.get('shows'), 'verified': d.get('verified')}
                if d.get('note'):
                    sc['note'] = d['note']
        if key in SKIP:
            sc = {'kind': 'none', 'shows': SKIP[key]}
    if sc:
        e['screen'] = {k: v for k, v in sc.items() if v not in (None, '')}
    else:
        e['screen'] = {'kind': 'none', 'shows': 'No public screenshot of the base game was found.'}
    games.append(e)
    rd = dict(reads.get(gid) or reads.get(key) or {}) if e['screen']['kind'] != 'none' else {}
    p = page.get(gid)
    if p and rd:
        rd.update({'background': p['gameBackground']['label'], 'elements': p['gameBackground']['elementCount'], 'elementList': p['gameBackground']['elements'], 'reelWindow': p['reelWindow']['label'], 'from': 'the Backgrounds page'})
    if rd:
        data[key] = {'read': rd}
board = {
    'id': '2026-12-01-excel-list-games',
    'kind': 'excel',
    'title': 'Excel list of top performers',
    'url': None,
    'read': '2026-12-01',
    'about': 'The file game_list_top_performer_.xlsx Roei sent on 1 Dec 2026: one column, Game, 103 names in rows 2 to 169 with empty rows between, in the file\'s order. It gives no provider, rank or figure; providers are the ledger\'s, or for the eight new games as found on public pages.',
    'games': games,
}
os.makedirs(H + '/boards/2026-12-01-excel-list-games', exist_ok=True)
json.dump(board, open(H + '/boards/2026-12-01-excel-list-games/board.json', 'w'), indent=1, ensure_ascii=False)
out = H + '/documents/excel-list-games.json'
old = json.load(open(out)) if os.path.exists(out) else {'games': {}, 'proposals': []}
for k, v in data.items():
    old['games'].setdefault(k, {})['read'] = v['read']
json.dump(old, open(out, 'w'), indent=1, ensure_ascii=False)
print(len(games), 'rows;', sum(1 for g in games if g['screen']['kind'] != 'none'), 'with a screenshot;', len(data), 'read')
