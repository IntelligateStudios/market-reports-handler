# Reads <run>/raw/**/spine/default/main/main.json (Octoplay's bundle: a list of {name, path, skeleton}) and writes
# each skeleton, unchanged, as <same folder>/split/<name>.json so tools/extract.py (generic reader) keeps it.
import glob, json, os, sys
run = sys.argv[1]
src = glob.glob(os.path.join(run, 'raw/*/games/*/main/assets/spine/default/main/main.json'))[0]
out = os.path.join(os.path.dirname(src), 'split'); os.makedirs(out, exist_ok=True)
for e in json.load(open(src)):
    json.dump(e['skeleton'], open(os.path.join(out, e['name'] + '.json'), 'w'), separators=(',', ':'))
    print(e['name'])
