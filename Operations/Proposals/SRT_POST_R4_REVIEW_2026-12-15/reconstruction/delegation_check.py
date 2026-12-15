"""四声部例，运行 python3 delegation_check.py。"""
from itertools import product, combinations
from collections import defaultdict
from functools import lru_cache
V = tuple(range(4))
xs = list(product(range(3),repeat=4))
def report(x):
    return tuple(int(i==2) for i in x)
def old(x):
    return sum(report(x)) <= 1
def new(x):
    return old(x) and not (x[0]==x[2]==1)
by_report=defaultdict(list)
for x in xs:
    by_report[report(x)].append(x)
assert all(len({old(x) for x in g})==1 for g in by_report.values())
lost=sum(new(x) for g in by_report.values() if not all(map(new,g)) for x in g)
results=len(xs), sum(map(old,xs)), sum(old(x) and 1 not in x for x in xs),sum(map(new,xs)),lost
print('候选、旧可行、限唱、现可行、保守错拒',results)
assert results==(81,48,5,40,24)
for x in xs:
    r=report(x)
    extra=not (r[0] or r[2])
    ok=sum(r)<=1 and not(extra and x[0]==x[2]==1)
    assert ok==new(x)
matches=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
assert all(sorted(a+b)==list(V) for a,b in matches)
assert {e for row in matches for e in row}==set(combinations(V,2))

# 既知至多一对同时轻唱会卡住。一个单项测试只能令某个子集合轻唱。
hyp=((),)+tuple(combinations(V,2))
tests=tuple(t for k in range(2,5) for t in combinations(V,k))
@lru_cache(None)
def plan(H):
    if len(H)==1:
        return (0,H[0])
    possible=[]
    for t in tests:
        yes=tuple(p for p in H if p and set(p)<=set(t))
        no=tuple(p for p in H if p not in yes)
        if yes and no:
            a,b=plan(yes),plan(no)
            possible.append((1+max(a[0],b[0]),(t,a[1],b[1])))
    return min(possible, key=lambda x:x[0])
print('完整未知时最坏次数、树',plan(hyp))
print('已知有一对时最坏次数',plan(hyp[1:])[0])
assert plan(hyp)[0]==plan(hyp[1:])[0]==3

# 给每位声部一个累计试唱上限，检验有无满足全部约束的决策树。
@lru_cache(None)
def possible(H, left, slots, cap):
    if len(H)==1:
        return True
    if len(H)>2**left:
        return False
    for t in tests:
        if len(t)>slots or min(cap[i] for i in t)==0:
            continue
        branches = [tuple(p for p in H if bool(p and set(p)<=set(t))==b)
                    for b in (True, False)]
        if not all(branches):
            continue
        after=tuple(c-int(i in t) for i,c in enumerate(cap))
        if all(possible(branch,left-1,slots-len(t),after) for branch in branches):
            return True
    return False
for steps in (3,4,5,6):
    caps=[k for k in range(1,steps+1) if possible(hyp,steps,24,(k,)*4)]
    costs=[j for j in range(1,25) if possible(hyp,steps,j,(steps,)*4)]
    print('次数上限、最小个人最坏负担、最小总最坏负担',steps,min(caps),min(costs))
for k in (2,3):
    print('三次内保护第一声部，最多试',k,possible(hyp,3,8,(k,3,3,3)))
for k in range(1,5):
    print("几部上限二",k,possible(hyp,3,8,(2,)*k+(3,)*(4-k)))
assert not possible(hyp,6,24,(2,)*4)
assert possible(hyp,3,8,(2,3,3,3))
assert possible(hyp,3,8,(3,)*4) and not possible(hyp,6,7,(6,)*4)
assert possible(hyp,3,8,(3,2,2,2))
def manual(pair):
    calls=[]
    def jam(t):
        calls.append(t)
        return bool(pair and set(pair)<=set(t))
    if jam((0,1,2)):
        found=(0,1) if jam((0,1)) else ((0,2) if jam((0,2)) else (1,2))
    elif jam((0,1,3)):
        found=(0,3) if jam((0,3)) else (1,3)
    else:
        found=(2,3) if jam((2,3)) else ()
    assert found==pair and len(calls)<=3 and sum(map(len,calls))<=8
    assert all(sum(i in t for t in calls)<=2 for i in (1,2,3))
for pair in hyp:
    manual(pair)
print("全部七种历史核对通过")
