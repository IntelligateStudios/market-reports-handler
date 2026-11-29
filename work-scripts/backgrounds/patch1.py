import sys
p=sys.argv[1]+'build_doc.py';s=open(p).read()
s=s.replace("'layers':rd['layered'],'motion':rd['motion']},","'layers':rd['layered'],'builtAs':rd['builtAs'],'motion':rd['motion'],'motionLabel':rd['movesLabel'],'motionSource':'the run\\'s own reading (analysis/*.json); not checked by this section, which looked at stills'},")
s=s.replace("'picturesOpened':","'caveat':rd.get('caveat'),'picturesOpened':")
old=s[s.index("A('- **Read, from the runs\\' own readings"):s.index("A('### 5. One hue")]
new='''A('- **Read, from the runs\\' own readings of frames and files:** in the fourteen games with a background picture, the picture itself stays still; what moves sits over it (torch flames, sparks, light shafts, swaying leaves). The two light-only backdrops move all the time. This section looked at stills, so it did not check motion itself.')
A('')
'''
s=s.replace(old,new)
s=s.replace("Six of these were seen in play and four read from the files; the notes below say which.","Of the ten recolours, six were seen in play and four are read from the files; the notes below say which.")
s=s.replace("KW={'recolour':'Recolour','regrade':'Regrade','new scene':'New scene','not seen':'Not seen'}","KW={'recolour':'Recolour','regrade':'Regrade','new scene':'New scene','not seen':'Unknown'}")
s=s.replace("A('### Game background (measured)')","A('How each is built and what moves. The motion column repeats each run\\'s own reading of its frames and files; this section looked at stills.')\nA('')\nA(tab(['Game','Rank','Built as','Motion'],[[L(d['id']),rk(d),d['read']['gameBackground']['builtAs'],d['read']['gameBackground']['motionLabel']] for d in data]))\nA('')\nA('### Game background (measured)')")
old=s[s.index("    A(f\"- **{LF(d['id'])}**"):s.index("A('')\nA('## Method and limits')")]
new='''    cav=(' '+r['caveat']) if r.get('caveat') else ''
    A(f"- **{LF(d['id'])}** ({d['provider']}; {EDN[t['sortEdition']]} edition, rank {t['sortRank']}). {r['gameBackground']['description']} {len(el)} group{'s' if len(el)>1 else ''}: {', '.join(el)}. **Reel window:** {r['reelWindow']['description']} **Feature mode:** {r['featureMode']['description']} Measured on `{os.path.basename(d['measured']['screenshot']['file'])}`.{cav}")
'''
s=s.replace(old,new)
s=s.replace("A('In the same order. Descriptions are read from the pictures named in the data file; the screenshot each measure used is named at the end of each note.')","A('In the same order. Descriptions are read from the pictures named in the data file; the screenshot each measure used is named at the end of each note. How each background is built and what moves is in the table above.')")
open(p,'w').write(s)
