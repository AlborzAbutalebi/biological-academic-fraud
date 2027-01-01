"""Welch one-way ANOVA for Figure 7C from means and digitized error bars."""
import csv
import inspect
from pathlib import Path

import numpy as np
from scipy.stats import f, f_oneway


def welch(means, sd, n):
    """Common replicate count n, group-specific sample standard deviations."""
    k = len(means)
    weights = n / sd**2
    shares = weights / weights.sum()
    weighted_mean = shares @ means
    scatter = weights @ (means - weighted_mean)**2 / (k - 1)
    term = np.sum((1 - shares)**2) / ((n - 1) * (k**2 - 1))
    stat = scatter / (1 + 2 * (k - 2) * term)
    df2 = 1 / (3 * term)
    return stat, df2, f.sf(stat, k - 1, df2), shares[0]


def main():
    with Path(__file__).with_name('bars.csv').open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    print('n bars F df1 df2 p WT_weight')
    for n in (3, 4):
        for metric in ('SD', 'SEM'):
            subset = [row for row in rows if int(row['experiments']) == n
                      and row['metric'] == metric]
            assert [row['line'] for row in subset] == ['WT', 'L24', 'L29', 'L36']
            means = np.array([float(row['rate']) for row in subset])
            widths = np.array([float(row['graphic']) for row in subset])
            sd = widths * (np.sqrt(n) if metric == 'SEM' else 1)
            stat, df2, p, wt = welch(means, sd, n)
            # Cross-check against SciPy with artificial vectors having identical
            # sample means and SDs. These are algebraic checks, not observations.
            if 'equal_var' in inspect.signature(f_oneway).parameters:
                z = np.arange(n) - (n - 1) / 2
                z /= z.std(ddof=1)
                samples = means[:, None] + sd[:, None] * z
                result = f_oneway(*samples, equal_var=False)
                np.testing.assert_allclose([stat, p], result, rtol=1e-10, atol=0)
            print(f'{n} {metric} {stat:.6f} 3 {df2:.6f} {p:.8g} {wt:.6f}')


if __name__ == '__main__':
    main()
