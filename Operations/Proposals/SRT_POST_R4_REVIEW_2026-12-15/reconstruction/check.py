"""有限读出检验。运行 python3 check.py。仅检查文中指定的四种输入。"""
from itertools import product

states = list(product(range(2), repeat=2))

def readable(records):
    assert len(records) == len(states)
    table = {}
    for output, (_, q) in zip(records, states):
        if table.setdefault(output, q) != q:
            return False
    return True

cases = {
    "起音": [p for p,q in states],
    "走法": [q for p,q in states],
    "单独的混合信号": [p^q for p,q in states],
    "两份同次信号": [(p,p^q) for p,q in states],
}
for label, records in cases.items():
    print(label, records, readable(records))
assert list(map(readable, cases.values())) == [False, True, False, True]

# 四种输入，每次传递的两种值，共 16 种确定编码。再接一个二值转换。
total = kept = 0
for f in product(range(2), repeat=4):
    for g in product(range(2), repeat=2):
        total += 1
        end = [g[t] for t in f]
        assert readable(end) == (readable(f) and g[0] != g[1])
        kept += readable(end)
assert (total, kept) == (64,4)
print("两次编码组合", total, "保留走法", kept)
