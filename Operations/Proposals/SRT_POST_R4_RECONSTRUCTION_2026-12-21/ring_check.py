"""Post-R4 diagnostic. Run with uv run python PATH/ring_check.py. No file I/O.

The trained network matches #1240 M-P2, but keeps its four-input mapping for
all probes, pairs initial conditions, and never refits on the evaluation data.
Rows are complete finite enumerations. Seeds describe optimization sensitivity.
"""
from itertools import combinations, product
from collections import Counter
import numpy as np

X = np.array(list(product((0., 1.), repeat=4)))
Y = (X[:, 0] != X[:, 1]).astype(float)
DISTRACTORS = (2 * X[:, 2] + X[:, 3]).astype(int)
CHAINS = np.array(list(product((0, 1), repeat=3)))
A, B, C = CHAINS.T
EDGE_IDS = np.stack([2*A+B, 2*B+C, 2*C+A], axis=1)
NONUNIFORM = np.ptp(CHAINS, axis=1) > 0
SEEDS = range(100, 120)
STEPS, RATE = 3000, .8


def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -30., 30.)))


def test_probe():
    def solutions(links):
        return {bits for bits in product((0, 1), repeat=4)
                if np.array_equal(np.max(np.array(bits)[EDGE_IDS[:, :links]], axis=1), NONUNIFORM)}
    assert solutions(3) == {(0, 1, 0, 0), (0, 0, 1, 0), (0, 1, 1, 0)}
    assert solutions(2) == {(0, 1, 1, 0)}
    print("edge truth tables accepted by ring / chain:", len(solutions(3)), len(solutions(2)))


def start(seed):
    rng = np.random.default_rng(seed)
    return rng.normal(0., .8, (4, 2)), rng.normal(0., .2, 2), rng.normal(0., .8, 2)


def learn_network(train, seed, labels):
    w, b, v = start(seed)
    c = 0.
    x = X[train]
    for _ in range(STEPS):
        h = sigmoid(x @ w + b)
        dz = (sigmoid(h @ v + c) - labels) / len(x)
        dh = np.outer(dz, v) * h * (1 - h)
        w -= RATE * (x.T @ dh)
        b -= RATE * dh.sum(axis=0)
        v -= RATE * (h.T @ dz)
        c -= RATE * dz.sum()
    return sigmoid(sigmoid(X @ w + b) @ v + c)


def fixed_features(train, seed, kind):
    w, b, v = start(seed)
    cols = [np.ones(len(X))]
    if kind != 'frozen':
        cols.extend(X.T)
    if kind in ('pairs', 'pairs+hidden'):
        cols.extend(X[:, i] * X[:, j] for i, j in combinations(range(4), 2))
    if kind != 'pairs':
        cols.extend(sigmoid(X @ w + b).T)
    features = np.column_stack(cols)
    coeff = np.zeros(len(cols))
    if kind != 'pairs':
        coeff[-2:] = v
    assert len(cols) == {'frozen': 3, 'skip': 7, 'pairs': 11, 'pairs+hidden': 13}[kind]
    f = features[train]
    for _ in range(STEPS):
        err = (sigmoid(f @ coeff) - Y[train]) / len(f)
        coeff -= RATE * (f.T @ err)
    return sigmoid(features @ coeff)


def probes(p, d):
    scores = p[DISTRACTORS == d]
    edge = (scores >= .5) == np.array([0, 1, 1, 0])
    results = [edge.mean(), float(edge.all())]
    for links in (3, 2):
        s = scores[EDGE_IDS[:, :links]].max(axis=1)
        hit = (s >= .5) == NONUNIFORM
        results += [.5 * (hit[NONUNIFORM].mean() + hit[~NONUNIFORM].mean()),
                    float(hit.all()), s[NONUNIFORM].min() - s[~NONUNIFORM].max()]
    return np.array(results)


def run():
    test_probe()
    for split in ('full', 'held'):
        rows = {}
        for seed in SEEDS:
            for d in ([0] if split == 'full' else range(4)):
                mask = np.ones(len(Y), dtype=bool) if split == 'full' else DISTRACTORS != d
                shuffled = np.random.default_rng([seed, d, 71]).permutation(Y[mask])
                models = {k: fixed_features(mask, seed, k)
                          for k in ('frozen', 'skip', 'pairs', 'pairs+hidden')}
                models['learned'] = learn_network(mask, seed, Y[mask])
                models['shuffled'] = learn_network(mask, seed, shuffled)
                for name, p in models.items():
                    rows.setdefault(name, []).append(np.r_[np.mean((p[mask] >= .5) == Y[mask]), probes(p, d)])
        print(split, 'n=', len(rows['learned']),
              'train edge edge_all ring_BA ring_all ring_gap chain_BA chain_all chain_gap')
        for name, values in rows.items():
            v = np.array(values)
            assert v.shape == (20 if split == 'full' else 80, 9)
            assert np.all(v[:, 2] == v[:, 7]) and np.all(v[:, 4] >= v[:, 7])
            print(name, ' '.join(f'{k:.5f}' for k in v.mean(axis=0)))
        learned = np.array(rows['learned'])
        print('learned ring pass but chain fail:', int(sum(learned[:, 4] - learned[:, 7])))
        for rival in ('frozen', 'skip', 'pairs+hidden'):
            print('paired chain, learned vs', rival, Counter((learned[:, 7]-np.array(rows[rival])[:, 7]).astype(int).tolist()))
        if split == 'full':
            np.testing.assert_allclose(learned.mean(axis=0)[[0, 3, 5]], [.825, .925, .7834], atol=5.01e-5)


if __name__ == '__main__':
    run()
