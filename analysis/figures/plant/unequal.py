"""Enumerate unweighted means of three replicate percentages in Figure 7C."""
from itertools import combinations_with_replacement
from math import lcm, sqrt

# mean in hundredths of a percentage point, digitized half-width in points
published = {'WT': (2083, 1.2), 'L24': (4514, 3.6),
             'L29': (4236, 8.1), 'L36': (4653, 6.2)}
results = {line: [] for line in published}
for ns in combinations_with_replacement(range(30, 37), 3):
    d = lcm(*ns)
    a, b, c = (d // n for n in ns)
    for line, (target, bar) in published.items():
        # 20000 times the scaled sum lies in [lo, hi), half-up rounding.
        lo, hi = ((2 * target + delta) * 3 * d for delta in (-1, 1))
        for i in range(ns[0] + 1):
            for j in range(ns[1] + 1):
                base = 20000 * (a * i + b * j)
                k = -((base - lo) // (20000 * c))
                # One additional survivor changes the mean by at least 100/108.
                if 0 <= k <= ns[2] and base + 20000 * c * k < hi:
                    xs = a*i, b*j, c*k
                    mean = 100 * sum(xs) / (3 * d)
                    sd = 100 * sqrt((3 * sum(x*x for x in xs) - sum(xs)**2) / 6) / d
                    results[line].append((abs(sd-bar), ns, (i,j,k), mean, sd))

for mode, minimum in [('all',1),('unequal',2),('distinct',3)]:
    options = []
    for line, rows in results.items():
        eligible = [r for r in rows if len(set(r[1])) >= minimum]
        print(mode, line, 'nearest', min(eligible))
        print('Nearest if bar is SEM', min((abs(r[-1]/sqrt(3)-published[line][1]),r[1],r[2],r[-1]/sqrt(3)) for r in eligible))
        print('N triples matching mean and SD within 0.1, 0.2, 0.3 points',
              [len({r[1] for r in eligible if r[0] <= tol+1e-10}) for tol in (.1,.2,.3)])
        options.append({r[1]: min(t[0] for t in eligible if t[1] == r[1])
                        for r in eligible})
    common = set.intersection(*(set(x) for x in options))
    print('Shared N triples matching four means:', len(common))
    if common:
        print('Minimum worst SD error, shared N:', min((max(x[n] for x in options), n) for n in common))
