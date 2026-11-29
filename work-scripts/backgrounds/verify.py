# scratch: checks that every number in the document is in the data file, that tables are in the sort order, and the markdown is within the site reader's subset
import json,re,sys
H='/home/user/market-reports-handler/documents/'
md=open(H+'background-recommendations.md').read(); J=json.load(open(H+'background-data.json'))
nums=set(); strs=[]
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items(): strs.append(str(k)); walk(v)
    elif isinstance(o,list):
        nums.add(float(len(o)))
        for v in o: walk(v)
    elif isinstance(o,bool) or o is None: pass
    elif isinstance(o,(int,float)): nums.add(float(o))
    elif isinstance(o,str): strs.append(o)
walk(J)
blob='\n'.join(strs)
r2={round(x,2) for x in nums}
text=re.sub(r'\]\(#game-[a-z0-9-]+\)',']',md)   # drop link targets
text=re.sub(r'`[^`]+`',lambda m:m.group(0) if m.group(0).strip('`') in blob or True else '',text)
missing=[]
for m in re.finditer(r'(?<![\w#.-])(\d+(?:\.\d+)?)(x)?',text):
    tok=m.group(0); v=float(m.group(1))
    if tok in blob or m.group(1) in blob.split() : continue
    if v in nums or round(v,2) in r2: continue
    if re.search(r'(?<![\d.])'+re.escape(m.group(1))+r'(?![\d])',blob): continue
    missing.append((tok,md[max(0,m.start()-0):m.start()+0], text[max(0,m.start()-40):m.end()+25].replace('\n',' ')))
print('numbers not found in data:',len(missing))
for x in missing: print('  ',x[0],'|',x[2])
# sort order in every table and in the notes
order=[g['id'] for g in J['games']]
blocks=re.split(r'\n\n',md)
ok=True
for b in blocks:
    ids=re.findall(r'^\| \[[^\]]+\]\(#game-([a-z0-9-]+)\)',b,flags=re.M)
    if ids and ids!=order: ok=False; print('table out of order',ids[:3])
    ids=re.findall(r'^- \*\*\[[^\]]+\]\(#game-([a-z0-9-]+)\)\*\*',b,flags=re.M)
    if len(ids)>3 and ids!=order: ok=False; print('notes out of order')
print('tables and notes in sort order:',ok, '| tables:',len(re.findall(r'^\| Game',md,flags=re.M)))
# subset
print('html tags:',re.findall(r'<[a-zA-Z/][^>]*>',md)[:5],'| images:',md.count('!['),'| nested lists:',len(re.findall(r'^\s+[-*] ',md,flags=re.M)),'| h1:',len(re.findall(r'^# ',md,flags=re.M)),'| em dashes:',md.count('—'))
ids=set(re.findall(r'#game-([a-z0-9-]+)\)',md)); print('link ids all in ledger set:',ids<=set(order),len(ids))
print('chars',len(md),'words',len(md.split()))
