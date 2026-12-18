"""复核分段模型的有限采样、记录和干预顺序，不代替连续情形的证明。"""
from itertools import product

def regions(h, strength):
    spans = []
    for x in sorted(h):
        if h[x] > strength:
            continue
        if not spans or x != spans[-1][1] + 1:
            spans.append([x, x])
        else:
            spans[-1][1] = x
    return spans

for scale in (5, 10, 100, 1000):
    h = {i: scale - abs(i) for i in range(-scale, scale+1)}
    for s in range(scale+1):
        expected = [[-scale, s-scale], [scale-s, scale]] if s < scale else [[-scale, scale]]
        assert regions(h, s) == expected
    print("scale", scale, "tested", scale+1)

# W 返回按原段保留的两个值。S 读出两段是否至少一处亮，再把两处重写为亮。
def run(bits, order):
    log = []
    for op in order:
        if op == 'W':
            log.append(bits)
        else:
            log.append(max(bits))
            bits = (1, 1)
    return tuple(log)

for order in ('W', 'S', 'WS', 'SW'):
    all_logs = {run(v,order) for v in product((0,1), repeat=2)}
    print(order, len(all_logs))
    assert len(all_logs) == (4 if order.startswith("W") else 2)

# 不给两端指定可持续追踪的名字时，只计弱读出中的亮点数。
for order in ("WS", "SW"):
    logs = {(tuple(sum(x) if isinstance(x, tuple) else x
                   for x in run(v, order))) for v in product((0,1), repeat=2)}
    print("unlabelled", order, len(logs))
    assert len(logs) == (3 if order == 'WS' else 2)

# 四环 p,m1,q,m2。左移或右移一步。
def reach(i):
    return {i,(i+1)%4,(i-1)%4}

assert 1 in reach(0) and 2 in reach(1) and 2 not in reach(0)
assert set.union(*(reach(i) for i in reach(0))) == set(range(4))
for f in product((0,1), repeat=2):
    for g in product((0,1), repeat=2):
        assert (g[f[0]] != g[f[1]]) == (f[0]!=f[1] and g[0]!=g[1])
print("ring and 16 relay combinations passed")
