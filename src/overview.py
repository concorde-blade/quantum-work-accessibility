"""Check the three overview panels; --write regenerates the two model tables and figure.

The default check uses Python's standard library only. See MODELS.en.md for the
model definitions. The derivations of the general bounds are in paper/.
"""
import argparse
import csv
from fractions import Fraction as F
from itertools import product
from math import asin, comb, fsum, isclose, log1p, pi, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def near(a, b):
    check(isclose(a, b, rel_tol=5e-12, abs_tol=5e-14), f'{a} != {b}')


def readouts():
    """Recover both gains from the posterior parameters, including the cost."""
    def entropy_offset(z):
        return ((1 + z)*log1p(z) + (1 - z)*log1p(-z)) / 2

    with (DATA / 'reports.csv').open(encoding='utf-8', newline='') as fh:
        rows = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(fh)]
    p, m = 10/17, 0.4
    f = entropy_offset
    for row in rows:
        u, r = row['u'], row['r']
        near(p*((f(m+u) + f(m-u))/2 - f(m)), row['B'])
        near(p*(f(r) - f(m)), row['B'])
        near(p*u/4, row['G_axial_witness'])
        near(p*(r-m)/2, row['G_transverse_opt'])
        near(row['G_axial_witness']/row['G_transverse_opt'], row['ratio'])
    point, = [r for r in rows if r['B'] == 1e-6]
    near(point['ratio'], 210.575834427744)
    return rows, point


def capture(v):
    """Fraction of the boundary orbital inside a ray of speed v, hopping = 1."""
    u = v/2
    return (2/pi)*(asin(u) - u*sqrt(1-u*u))


def front_work(p):
    """Thermal average over two splitter modes and one captured mode per arm."""
    d = 1/sqrt(2)
    q, s = 1-d, 0.5
    e = 1 - (d-q)/s
    arm = []
    for i, j, n in product((0, 1), repeat=3):
        weight = q**(i+j+n) * d**(3-i-j-n)
        z = (1-p)*q + p*n
        arm.append((1-(1-z)*i-z*j, weight))
    return fsum(a*b*max(0.0, 1-d*(1-abs(2*x*y-1))/e)
                for x, a in arm for y, b in arm)


def front():
    # Find half recovery by enumerating the full profile; check the analytic root.
    lo, hi = 0.0, 2.0
    for _ in range(55):
        mid = (lo+hi)/2
        if front_work(capture(mid)) < 0.5:
            lo = mid
        else:
            hi = mid
    speed = (lo+hi)/2
    near(capture(speed), 7-9/sqrt(2))
    near(front_work(0), (2+sqrt(2))/8)
    near(front_work(1), 1.0)
    d, q = 1/sqrt(2), 1-1/sqrt(2)
    off = sum(q**k*d**(4-k)*min(comb(4, k), comb(4, k+1)) for k in range(4))
    near(off, (2+sqrt(2))/4)
    rays = sorted([i/200 for i in range(401)] + [speed])
    rows = [(v, capture(v), front_work(capture(v)), 1.0) for v in rays]
    return rows, speed


def shell_result(layout, m):
    """Compare adjacent-shell counting with exact sorting of all 4*2**m levels."""
    q, d, s = F(1, 3), F(2, 3), F(2, 5)
    scale = q*(s-(d-q))
    counts = [0]*(m+1)
    levels, populations = [], []
    mean = mass = F(0)
    for bits in product((0, 1), repeat=m):
        a, b, u = bits[:3]  # Any fourth bath bit is independent of the record.
        parity = a+b+u if layout == 'P' else u+(1-a)*(1-b)
        k = sum(bits)
        gamma = q**k*d**(m-k)
        perfect = parity % 2 == 0
        x = F(1) if perfect else F(1, 3)
        if perfect:
            counts[k] += 1
            mass += gamma
        # Coherence splits the two degenerate one-excitation levels of the source.
        weights = [gamma*w for w in (d*d, q*d*(1+s*x), q*d*(1-s*x), q*q)]
        energies = [k, k+1, k+1, k+2]
        mean += sum(w*h for w, h in zip(weights, energies))
        populations.extend(weights)
        levels.extend(energies)
    check(sum(populations) == 1 and mass == F(14, 27), 'Thermal weights')
    minimum = sum(h*w for h, w in zip(sorted(levels), sorted(populations, reverse=True)))
    paired = sum(q**k*d**(m-k)*min(counts[k], counts[k+1]) for k in range(m))
    check((mean-minimum)/scale == paired, 'Shell count differs from spectral sorting')
    return layout, m, ' '.join(map(str, counts)), mass, mean-minimum, paired


def shells():
    rows = [shell_result(layout, m) for layout in 'PQ' for m in (3, 4)]
    check([row[-1] for row in rows] == [0, F(4, 9), F(4, 27), F(28, 81)], 'Ordering')
    return rows


def table(name, fields, rows, write):
    path = DATA / (name+'.csv')
    if write:
        with path.open('w', newline='', encoding='utf-8') as fh:
            out = csv.writer(fh, lineterminator='\n')
            out.writerow(fields)
            out.writerows([format(v, '.15g') if isinstance(v, float) else v for v in row]
                          for row in rows)
    with path.open(encoding='utf-8', newline='') as fh:
        header, *recorded = csv.reader(fh)
    check(header == fields and len(recorded) == len(rows), name+' shape')
    for saved, expected in zip(recorded, rows, strict=True):
        for text, value in zip(saved, expected, strict=True):
            if isinstance(value, float):
                near(float(text), value)
            else:
                check(text == str(value), f'{name}: {text} != {value}')


def draw(reports, point, rays, speed, pairs):
    import matplotlib
    matplotlib.use('Agg')
    from matplotlib import pyplot as plt
    from matplotlib.ticker import NullLocator

    plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'pdf.fonttype': 42,
                         'axes.spines.right': False, 'axes.spines.top': False,
                         'axes.labelsize': 10, 'axes.titlesize': 11.5, 'axes.titleweight': 'bold',
                         'axes.titlepad': 13, 'legend.fontsize': 9, 'lines.linewidth': 1.8})
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(12.6, 3.85), width_ratios=[1.1, 1.1, 0.96])
    fig.subplots_adjust(left=.064, right=.985, top=.84, bottom=.18, wspace=.39)
    for ax in (a, b, c):
        ax.tick_params(labelsize=9, length=3)
        ax.set_axisbelow(True)
        ax.grid(axis='y', color='.9', lw=.65)

    x = [r['B'] for r in reports]
    a.loglog(x, [r['G_axial_witness'] for r in reports], 'k-', label='Axial (feasible)')
    a.loglog(x, [r['G_transverse_opt'] for r in reports], 'k--', label='Transverse (optimal)')
    a.set(xlim=(7e-8, 1.4e-2), ylim=(6e-8, .06), xlabel='Information budget (nat)',
          ylabel='Extra work (gap units)')
    a.set_title('(a)  Environmental readout', loc='left')
    a.set_xticks([10.**i for i in range(-7, -1)])
    a.set_yticks([10.**i for i in range(-7, -1)])
    a.xaxis.set_minor_locator(NullLocator())
    a.yaxis.set_minor_locator(NullLocator())
    low, high = point['G_transverse_opt'], point['G_axial_witness']
    a.annotate('', xy=(point['B'], high), xytext=(point['B'], low),
               arrowprops={'arrowstyle': '<->', 'shrinkA': 1, 'shrinkB': 1, 'lw': 1})
    a.text(1.3e-6, 1.5*sqrt(high*low), f"{point['ratio']:.1f}×", va='center', size=10)
    a.legend(frameon=False, loc='lower right', borderaxespad=.05, handlelength=1.9)

    v, _, on, off = zip(*rays)
    b.plot(v, off, 'k--')
    b.plot(v, on, 'k-')
    b.set(xlim=(1.5, 2.01), ylim=(.37, 1.05), xlabel=r'Ray speed $v$ (sites per arm / time)',
          ylabel=r'Limiting work $W_K/W_*$')
    b.set_title('(b)  Phase propagation', loc='left')
    b.set_xticks([1.5, 1.6, 1.7, 1.8, 1.9, 2])
    b.set_yticks([.4, .5, .6, .7, .8, .9, 1])
    b.text(1.52, .94, 'Phase off')
    b.text(1.52, .46, 'Phase on')
    b.plot([speed, speed], [.37, .5], ':', color='.3', lw=1)
    b.plot(speed, .5, 'ko', ms=5)
    b.annotate(f'Half recovery\n$v_*={speed:.5f}$', (speed, .5), (1.63, .68),
               ha='center', va='center', arrowprops={'arrowstyle': '-', 'lw': .9, 'shrinkB': 4})

    c.set(xlim=(2.44, 4.44), ylim=(-.035, .51), xticks=[3, 4], yticks=[0, .1, .2, .3, .4, .5],
          xlabel='Visible bath qubits', ylabel=r'Normalized work $W_m/W_*$')
    c.set_title('(c)  Energy-shell pairing', loc='left')
    for layout, style, fill in [('P', 'o-', 'k'), ('Q', 's--', 'white')]:
        values = [r[-1] for r in pairs if r[0] == layout]
        c.plot([3, 4], list(map(float, values)), style, color='k', markerfacecolor=fill,
               markersize=6, markeredgewidth=1.2)
        c.text(2.92, float(values[0]), f'{layout}  {values[0]}', va='center', ha='right')
        c.text(4.055, float(values[1]), str(values[1]), va='center', ha='left')
    for ext in ('png', 'pdf'):
        metadata = {'CreationDate': None, 'ModDate': None} if ext == 'pdf' else {}
        fig.savefig(ROOT / 'figures' / ('overview.'+ext), dpi=190, bbox_inches='tight',
                    pad_inches=.12, metadata=metadata, facecolor='white')
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='refresh only the overview files')
    args = parser.parse_args()
    reports, point = readouts()
    rays, speed = front()
    pairs = shells()
    table('front', ['v', 'capture', 'work_on', 'work_off'], rays, args.write)
    table('shells', ['layout', 'm', 'perfect_counts', 'perfect_mass', 'work', 'normalized'],
          pairs, args.write)
    if args.write:
        draw(reports, point, rays, speed, pairs)
    print(f"Readout: {len(reports)} budgets; gain ratio at 1e-6 nat = {point['ratio']:.9f}")
    print(f'Front: {len(rays)} rays; half-recovery speed = {speed:.12f}')
    print('Pairing: counts agree with full spectral sorting for both layouts and both regions.')


if __name__ == '__main__':
    main()
