import sys, os; S=sys.argv[1]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import retext, specs
only = sys.argv[2:] or list(specs.SPECS)
for k in only:
    sz = specs.SIZES.get(k, '320x240')
    it = retext.process(f'{S}/tex/{k}__{sz}.png', f'{S}/newtex/{k}.png', specs.SPECS[k], preview=f'{S}/out/cmp_{k}.png', transparent=k in specs.TRANSPARENT)
    print(k, [(s['en'], tuple(int(v) for v in s['_bbox']), s['fg']) for s in it])
