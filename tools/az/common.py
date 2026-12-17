import re
CYR = re.compile(r'[А-Яа-яЁё]')
SEG = re.compile(r'[А-Яа-яЁё][^<>"\'`{}$\n]*')
MONEY = re.compile(r'(\d{1,3}(?:[   ]\d{3})+|\d+)([   ]?)₽')
K = 50

def money(s):
    def f(m):
        v = int(re.sub(r'\D', '', m.group(1)))
        r = round(v / K)
        t = f'{r:,}'.replace(',', ' ')
        return f'{t}{m.group(2) or " "}₼'
    return MONEY.sub(f, s)

def strip_comments(s):
    s = re.sub(r'/\*[^*]*?[А-Яа-яЁё][^*]*?\*/', '', s)
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    return s

def segments(s):
    out = []
    for m in SEG.finditer(s):
        t = m.group(0).rstrip()
        if t:
            out.append((m.start(), t))
    return out
