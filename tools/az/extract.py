import sys, json, collections
sys.path.insert(0, 'tools/az')
from common import *
s = open('index.html', encoding='utf-8').read()
s = strip_comments(money(s))
segs = segments(s)
cnt = collections.Counter(t for _, t in segs)
first = {}
for p, t in segs:
    first.setdefault(t, p)
order = sorted(cnt, key=lambda t: first[t])
json.dump(order, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(order), sum(len(t) for t in order))
