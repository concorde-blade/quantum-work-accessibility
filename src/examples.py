"""Reproduce the numerical examples in the two READMEs (Python 3.10+, no packages)."""
import argparse
import csv
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / 'data' / 'readout_optima.csv'
HEADER = ('B', 'G_axial_opt', 'G_transverse_opt', 'ratio', 'z_low', 'z_high', 'prob_low', 'r')


def check(condition, what):
    if not condition:
        raise ValueError(what)


def work(populations, energy):
    """Populations in an energy eigenbasis, allowing rotations within each shell."""
    norm = sum(populations)
    tol = D('1e-48') if isinstance(norm, D) else 0
    check(min(populations) >= 0 and abs(norm-1) <= tol, 'invalid populations')
    passive = sorted(populations, reverse=True)
    initial = sum(p * e for p, e in zip(populations, energy, strict=True))
    return initial - sum(q * e for q, e in zip(passive, sorted(energy)))


def five_qubits():
    tau = (Q(3, 4), Q(1, 4))
    a = tuple(Q(n, 40) for n in (3, 27, 1, 9))
    b = (a[0], a[2], a[1], a[3])
    mix = tuple(tau[0] * x + tau[1] * y for x, y in zip(a, b))

    def block(pair):
        return [prod(row) for row in product(pair, tau, tau)]

    def levels(n):
        return [i.bit_count() for i in range(2**n)]

    e4 = levels(4)
    initial = sum(p * e for p, e in zip(block(mix), e4))
    blind = work(block(mix), e4)
    feedback = sum(w * work(block(pair), e4) for w, pair in zip(tau, (a, b)))
    joint = [p * w for pair, w in zip((a, b), tau) for p in block(pair)]
    full = work(joint, levels(5))
    check((initial, blind, feedback, full) == (Q(33, 20), Q(47, 80), Q(4, 5), Q(4, 5)),
          'five-qubit energies')
    print(f'Five qubits: E4={initial}, blind={blind}, feedback={feedback}, joint={full}, '
          f'gain={feedback-blind}, fraction={(full-blind)/full}')


def f(z):
    return ((1 + z) * (1 + z).ln() + (1 - z) * (1 - z).ln()) / 2


def solve(residual, lo, hi):
    """Bisection for a continuous residual bracketed from negative to positive."""
    check(residual(lo) < 0 < residual(hi), 'root outside bracket')
    for _ in range(130):
        mid = (lo + hi) / 2
        if residual(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def optimum(budget):
    """Solve the two-contact dual certificate in MODELS.md for the five listed budgets."""
    p, m = D(10) / 17, D('0.4')
    target = f(m) + budget / p

    def contacts(s):
        h = s.exp()
        ch, sh = (h + 1/h) / 2, (h - 1/h) / 2
        low = ((m*s).exp() - ch) / sh
        high = (ch - (-m*s).exp()) / sh
        q = (high - m) / (high - low)
        return low, high, q

    def residual(s):
        low, high, q = contacts(s)
        return q * f(low) + (1 - q) * f(high) - target

    s = solve(residual, D('1e-7'), D('0.8'))
    low, high, q = contacts(s)
    check(0 < low < m < high < D('0.8') and 0 < q < 1, 'axial posteriors')
    check(abs(q * low + (1-q) * high - m) < D('1e-37'), 'axial prior')
    axial = p * q * (m - low) / 2
    t = ((1 + low) / (1 - low)).ln() / 2
    logcosh = (((t + s).exp() + (-t - s).exp()) / 2).ln()
    upper = p * ((logcosh - t*m + target) / s - m) / 2
    check(abs(upper - axial) < D('1e-35'), 'axial dual gap')
    r = solve(lambda z: f(z) - target, m, D('0.8'))
    transverse = p * (r - m) / 2
    return budget, axial, transverse, axial/transverse, low, high, q, r


def readouts(write):
    rows = [optimum(D(10) ** (-k)) for k in (2, 3, 4, 6, 8)]
    if write:
        with DATA.open('w', encoding='utf-8', newline='') as fh:
            writer = csv.writer(fh, lineterminator='\n')
            writer.writerow(HEADER)
            writer.writerows([format(v, '.19g') for v in row] for row in rows)
    with DATA.open(encoding='utf-8', newline='') as fh:
        header, *saved = csv.reader(fh)
    check(tuple(header) == HEADER and len(saved) == len(rows), 'optima table shape')
    for row, entry in zip(rows, saved):
        for v, text in zip(row, entry, strict=True):
            check(abs(D(text)/v - 1) <= D('5e-19'), f'optima: {text} vs {v}')
        print(f'B={row[0]:.0e} nat: optimal gain ratio = {row[3]:.9f}')


def matched_reports():
    prior = tuple(D(n)/8 for n in (1, 3, 3, 1))
    half = D('0.5')
    energy = (0, half, 1, 1 + half)

    def joint_info(u):
        return (f(u) + 3*f((D('0.4')-u)/3))/4

    root = solve(lambda u: joint_info(half) - joint_info(u), D('-0.31'), D('-0.30'))
    for name, u in [('C', half), ('D', root)]:
        v = (D('0.4') - u) / 3
        plus = tuple(p*(1+z) for p, z in zip(prior, (u, v, -v, -u)))
        rows = (plus, plus[::-1])
        marginals = [(a+b, c+d) for a, b, c, d in rows]
        check(all(abs(row[0]-p) < D('1e-48') for row, p in zip(marginals, (D('0.55'), D('0.45')))),
              'system posteriors')
        check(all(abs((x+y)/2-p) < D('1e-48') for x, y, p in zip(*rows, prior)), 'joint prior')
        info = sum(p * (p/q).ln() for row in rows for p, q in zip(row, prior)) / 2
        check(abs(info - joint_info(half)) < D('1e-37'), 'joint mutual information')
        single = sum(work(row, (0, 1)) for row in marginals)/2 - work((half, half), (0, 1))
        baseline = work(prior, energy)
        total = sum(work(row, energy) for row in rows)/2
        gain = total - baseline
        check(abs(single - D('0.05')) < D('1e-48') and baseline == D('0.25'), 'reference work')
        check(abs(gain - (3*abs(v) + abs(u))/16) < D('1e-45'), 'sorting formula')
        check((gain < single) if name == 'C' else (gain > single), 'gain direction')
        print(f'{name}: u={u:.12f}, I(SA:Y)={info:.12f}, G_S={single:.6f}, '
              f'G_SA={gain:.9f}, change={(gain/single-1)*100:+.5f}%, total={total:.9f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate data/readout_optima.csv')
    args = parser.parse_args()
    with localcontext() as context:
        context.prec = 55
        five_qubits()
        readouts(args.write)
        matched_reports()
