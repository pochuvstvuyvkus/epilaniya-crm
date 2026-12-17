"""Собирает азербайджанскую версию az/index.html из русской index.html.
Запуск из папки landing: python3 tools/az/build.py"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__))
from common import CYR, SEG, money, strip_comments

HERE = os.path.dirname(__file__)
src = open('index.html', encoding='utf-8').read()

PRE = [
    ('<html lang="ru"', '<html lang="az"'),
    ('<title>CRM для салонов красоты</title>', '<title>Gözəllik salonları üçün CRM</title>'),
    ('CRM для салонов красоты и сетей студий', 'Gözəllik salonları və studiya şəbəkələri üçün CRM'),
    ('CRM для индустрии красоты', 'Gözəllik sənayesi üçün CRM'),
    ("const rub=n=>fmt(n)+' ₽'", "const rub=n=>fmt(n/50)+' ₼'"),
    ('+7 900 000-00-00', '+994 50 000 00 00'),
    ('+7 900 000-00-01', '+994 50 000 00 01'),
    ('<div class="lang" role="group" aria-label="Язык"><a href="index.html" lang="ru" aria-current="page">RU</a><a href="az/index.html" lang="az" hreflang="az">AZ</a></div>',
     '<div class="lang" role="group" aria-label="Dil"><a href="../index.html" lang="ru" hreflang="ru">RU</a><a href="index.html" lang="az" aria-current="page">AZ</a></div>'),
]
tr = json.load(open(os.path.join(HERE, 'az.json'), encoding='utf-8'))
# длинные фразы, внутри которых есть «CRM для …», переводятся целиком до замен ниже
for k in [k for k in tr if 'CRM для' in k]:
    PRE.insert(0, (k, tr[k]))
s = src
for a, b in PRE:
    n = s.count(a)
    assert n >= 1, ('нет в исходнике', a[:60])
    s = s.replace(a, b)

s = strip_comments(money(s))

missing = []
def f(m):
    t = m.group(0)
    core = t.rstrip()
    tail = t[len(core):]
    if core in tr:
        return tr[core] + tail
    missing.append(core)
    return t
s = SEG.sub(f, s)
if missing:
    print('НЕТ ПЕРЕВОДА:', len(set(missing)))
    for x in dict.fromkeys(missing):
        print('  ', x)
    sys.exit(1)
left = sorted(set(m.group(0) for m in re.finditer(r'[А-Яа-яЁё]+', s)))
if left:
    print('ОСТАЛАСЬ КИРИЛЛИЦА:', left[:30]); sys.exit(1)
assert '₽' not in s
os.makedirs('az', exist_ok=True)
open('az/index.html', 'w', encoding='utf-8').write(s)
print('az/index.html', len(s.encode()))
