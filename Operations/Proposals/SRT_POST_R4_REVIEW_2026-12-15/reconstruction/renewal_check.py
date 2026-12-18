"""运行 python3 renewal_check.py。校验思想实验的各项条件，不模拟真实群体。"""
from itertools import product

def series(mode, change=''):
    b = template = 0
    out = []
    for t in range(1, 5):
        if change == 'template' and t == 3:
            template = 1
        if change == 'bias' and t == 2:
            b ^= 1
        selected = {'external': 0, 'template': template, 'write': b, 'copy': b}[mode]
        y = selected ^ int(change == 'output' and t == 2)
        out.append(str(y))
        if mode == 'write':
            b = y
    return ''.join(out)

modes = ('external', 'template', 'write', 'copy')
for change, expected in zip(('', 'output', 'template', 'bias'),
        ('0000 0000 0000 0000', '0100 0100 0111 0100',
         '0000 0011 0000 0000', '0000 0000 0111 0111')):
    obs = [series(m, change) for m in modes]
    assert obs == expected.split()
    print(change or 'baseline', obs)

# 短作用总在场。长作用可以缺席。优先者缺席时由在场者通过。
def compare(arrivals, mechanical=False):
    b, last, count = 0, None, 0
    out = []
    for i, present in enumerate(arrivals):
        priority = (i//2)%2 if mechanical else (last if count==2 else b)
        y = priority if present else 0
        out.append(str(y))
        b = y
        missed = 1-y if present else None
        count = 0 if missed is None else (count+1 if missed == last else 1)
        last = missed
    return ''.join(out)

assert compare([1]*8) == compare([1]*8, True) == '00110011'
assert compare([0]*8) == '00000000'
for n in range(1, 9):
    patterns = list(product((0,1), repeat=n))
    different = [p for p in patterns if compare(p)!=compare(p, True)]
    print(n, len(different), len(patterns))
    assert bool(different) == (n>=3)
    if n==3:
        print(different)
assert compare([0,1,1,1])=='0001' and compare([0,1,1,1], True)=='0011'

from fractions import Fraction

def aperture(durations):
    z = Fraction(0)
    rows = []
    for duration in durations:
        width = 1 + int(z >= Fraction(3, 2))
        clipped = int(duration > width)
        rows.append((z, width, clipped))
        z = z/2 + clipped
    return rows

for history in product(range(1,4), repeat=8):
    prev, last = 0, 0
    for z, width, clipped in aperture(history):
        assert 0 <= z < 2
        assert (width == 2) == bool(prev and last)
        prev, last = last, clipped
print("window histories", 3**8)
for h in ((2,2,2,2),(2,2,1,2),(3,3,3,3)):
    print(h, aperture(h))

def rebuild(widths, shared):
    # 一单位的主路，余下部分经过临时接触。完整到达后才沿接触处返回。
    trace = 0
    link = False
    log = []
    for d in widths:
        if shared and trace and d > 1:
            link = True
        supplied = d > 1 and link and d <= 2
        log.append((int(link), int(d <= 1 or supplied)))
        trace = int(d > 1 and not supplied)
        link = supplied
    return log

assert rebuild([2]*5,True) == [(0,0)]+[(1,1)]*4
assert rebuild([2]*5,False) == [(0,0)]*5
assert rebuild([2,2,1,2,2],True) == [(0,0),(1,1),(1,1),(0,0),(1,1)]
assert rebuild([3]*5,True) == [(0,0)]+[(1,0)]*4
print('contact renewal checks passed')
