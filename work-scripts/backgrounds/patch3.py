import sys,re
p=sys.argv[1]+'build_doc.py';s=open(p).read()
def rep(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b)
rep("'ranksTaken':[sl['entries'][0]['rank'],sl['entries'][-1]['rank']],'entries':sl['entries']}","'ranksTaken':[sl['entries'][0]['rank'],sl['entries'][-1]['rank']],'notes':d.get('notes'),'entries':sl['entries']}")
rep("        led=g['ranks'].get(k)\n","")
a=s[s.index("            e=hit[0]; assert led"):s.index("    last=[k for k,_ in ED if theo[k]][-1]")]
b='''            e=hit[0]
            if 'page' in e: pg,pn=e['page'],'as rankings.json gives it for the entry'
            elif e['rank']<=25 or k in('Jul','Aug'): pg,pn=r['page'],'the list\\'s page in rankings.json'
            else: pg,pn=r['page']+1,'inference: rankings.json gives no page per entry; its notes place the list on pages %d and %d, the second holding ranks 26 to 50'%(r['page'],r['page']+1)
            theo[k]={'rank':e['rank'],'theoWinIndex':e['value'].replace('Theo Win Index ',''),'asStated':e['value'],'report':r['report'],'list':'slots','page':pg,'pageSource':pn}
        else:
            theo[k]=None
'''
s=s.replace(a,b)
i=s.index(" 'sortRule':"); j=s.index("\n",i)
s=s[:i]+''' 'sortRule':'Ours: each game stands at its rank in the most recent edition of the report that ranks it in "Top Game Ranks - Slots" (by Theo Win Index). Games ranked in a newer edition come before games last ranked in an older one; inside an edition, by that rank. Ranks and indices are copied as the reports state them, re-read from the five rankings.json files on 27 Nov 2026 after ranks 26 to 50 of the September, October and November editions were added. Every edition lists ranks 1 to 50 (reports.<edition>.ranksTaken); a game outside them is not ranked in that edition.',''' + s[j:]
a="Six games are in the November 2026 edition; the other ten are not, and stand at their last ranked edition (September, August or July). One limit: the handler took ranks 1 to 50 of the July and August editions but only ranks 1 to 25 of September, October and November, so a game missing from a later edition is outside its first 25, not necessarily off the list."
b="Each edition lists ranks 1 to 50; a game outside them is not ranked in that edition. Six games are ranked in the November 2026 edition; the other ten are not, and stand at their last ranked edition (October, September, August or July)."
rep(a,b)
a="A dash means the game is not among the ranks taken from that edition: 1 to 50 for July and August, 1 to 25 for September to November."
rep(a,"A dash means the game is not among that edition's 50 ranks.")
a="A('- **Ranks.** For September to November only ranks 1 to 25 were taken from the reports, so ten games are sorted on an older edition. The report\\'s publisher says its data is a sample. A rank is not a measure of the art.')"
rep(a,"A('- **Ranks.** Ten of the sixteen games are not among the 50 ranks of the November edition and are sorted on an older one, so the order mixes editions. The report\\'s publisher says its data is a sample. A rank is not a measure of the art.')")
rep("for x in('report','title','period','list','metric','page','ranksTaken')}","for x in('report','title','period','list','metric','page','ranksTaken','notes')}")
open(p,'w').write(s)
