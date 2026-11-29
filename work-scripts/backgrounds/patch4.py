import sys
p=sys.argv[1]+'build_doc.py';s=open(p).read()
a="A dash means the game is not among that edition's 50 ranks.')"
assert a in s; s=s.replace(a,"A dash means the game is not among the 50 ranks of that edition.')")
open(p,'w').write(s)
