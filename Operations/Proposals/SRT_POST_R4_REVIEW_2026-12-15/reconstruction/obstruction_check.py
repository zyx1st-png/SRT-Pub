"""核对有限记录能区分的历史。E 提早，L 推迟，取两位可区分的申请者。"""
from itertools import product
from collections import defaultdict

histories = [h for size in range(3)
             for h in product(('AE','AL','BE','BL'), repeat=size)]

def record(h):
    return len(h), sum(1 if x[1]=='L' else -1 for x in h)

groups = defaultdict(list)
for h in histories:
    n, s = record(h)
    assert (n-s)//2 == sum(x[1]=='E' for x in h)
    assert (n+s)//2 == sum(x[1]=='L' for x in h)
    groups[n,s].append(h)
assert record(('AE','AE')) == record(('AE','BE'))
assert record(('AE','BL'))[1] == record(())[1]
print(len(histories), len(groups), {k: len(v) for k,v in groups.items()})

# 是否报名，顺序为原安排、仅增加接驳、仅改早、同时调整
cases = {
    '赶车': (0,1,1,1),
    '须早到家': (0,0,1,1),
    '两者缺一不可': (0,0,0,1),
    '四种安排下均未报名': (0,0,0,0),
}
for size in range(1,5):
    print(size,len({row[:size] for row in cases.values()}))
assert [len({row[:i] for row in cases.values()}) for i in range(1,5)] == [1,2,3,4]

def learn(seq, gap=False):
    u = None
    w = 0
    for x in seq:
        if x is None:
            if gap:
                u = None
            continue
        if u is not None:
            w += u*x
        u = x
    return w,u

def first(w,u):
    return 0 if not w or u is None else u*(1 if w>0 else -1)

a=(-1,-1,1,1)
b=(-1,1,-1,1)
assert learn(a)==(1,1) and learn(b)==(-3,1)
assert learn(a+(-1,1))==(-1,1)
assert learn(a+(None,1))==(2,1)
assert learn(a+(None,1),gap=True)==(1,1)
for n in range(1,5):
    by_summary = defaultdict(set)
    for h in product((-1,1),repeat=n):
        by_summary[sum(h),h[-1]].add(first(*learn(h)))
    opposed=[k for k,choices in by_summary.items() if {-1,1} <= choices]
    print("opposed", n, opposed)
    assert bool(opposed)==(n==4)
