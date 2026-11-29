# Print the structure of RubyPlay .gem packs: gemshow.py <gem> [<gem> ...]
import sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpk


def show(x, depth=0, key='', maxd=4):
    pad = '  ' * depth
    if isinstance(x, dict):
        print(pad + str(key), '{%d}' % len(x), list(x)[:12])
        if depth < maxd:
            for k in list(x)[:6]:
                show(x[k], depth + 1, k, maxd)
    elif isinstance(x, list):
        print(pad + str(key), '[%d]' % len(x))
        if x and depth < maxd:
            show(x[0], depth + 1, '[0]', maxd)
    elif isinstance(x, bytes):
        print(pad + str(key), 'bytes', len(x), x[:12])
    else:
        print(pad + str(key), repr(x)[:160])


for p in sys.argv[1:]:
    v, used, size = mpk.load(p)
    print('==', os.path.basename(p)[:60], 'used', used, 'of', size)
    show(v)
