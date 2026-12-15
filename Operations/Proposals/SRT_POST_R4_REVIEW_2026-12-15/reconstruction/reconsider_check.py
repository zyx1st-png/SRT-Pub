"""复核 Reconsider 与 Audit 两稿的有限例子，兼容 Python 3.9。"""
from itertools import combinations, product
from collections import Counter, defaultdict

# 已知四位有资格的参与者。任取两位参加每场，场次有先后。
pairs = list(map(set,combinations(range(4),2)))
plans = list(product(pairs,repeat=2))
assert Counter(len(a|b) for a,b in plans)=={2:6,3:24,4:6}
print('两次各两人的覆盖人数',Counter(len(a|b) for a,b in plans))

# 第一列为领谱，第二列为肯定报名。四个已知位置都可能出现四种组合。
groups = defaultdict(set)
for history in product(((0,0),(0,1),(1,0),(1,1)),repeat=4):
    counts = tuple(map(sum,zip(*history)))
    groups[counts].add(history.count((1,0)))
for (l,r), possible in groups.items():
    assert possible == set(range(max(0,l-r),min(l,4-r)+1))
print('两表人数均为2时，领谱而未肯定的人数',sorted(groups[2,2]))

# 早、晚两种可能，对两个位置各试一次。只看总人数时会发生抵消。
types = ((0,0),(1,0),(0,1),(1,1))
by_totals = defaultdict(set)
for hist in product(types,repeat=2):
    totals = tuple(map(sum,zip(*hist)))
    by_totals[totals].add(sum(x!=y for x,y in hist))
assert by_totals[1,1]=={0,2}
print('早晚各有1人时，随时段改答的人数',sorted(by_totals[1,1]))
