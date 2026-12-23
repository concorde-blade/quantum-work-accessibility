"""Rebuild figures/recovery.{pdf,png} with python3 -B src/recovery.py.

Uniform XX chain, paper/chain.tex (exact, speed) and paper/dynamics.tex
(costs, cone). The w columns already use the infinite-volume reference
W_* = q [s - (1 - 2q)] = 1/24. They are not divided by the box work.
"""
import os
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PREFIXES = (3, 8, 16, 32)


def read_data():
    data = ROOT / 'data'
    rows = np.genfromtxt(data / 'radii.csv', delimiter=',', names=True)
    speeds = np.genfromtxt(data / 'speeds.csv', delimiter=',', names=True)
    speed, = speeds['v_uniform_XX'][speeds['fraction'] == .5]
    if not (np.all(rows['L'] == 256) and np.array_equal(rows['t'], np.arange(321) / 4)):
        raise ValueError('Expected the 256-site run, t = 0, 0.25, ..., 80.')
    for m in PREFIXES:
        if not np.array_equal(rows[f'w{m}'] >= .5, rows['R50'] <= m):
            raise ValueError(f'Inconsistent half-work threshold for m = {m}.')
    # Check the half-line velocity equation for q=1/4, s=2/3 and eta=1/2.
    gamma = np.arcsin(speed / 2)
    j = np.array([1, 2])
    F = (2 * gamma - np.sin(2 * j * gamma) / j) / np.pi
    if not np.isclose(np.sqrt(F.prod()), 7 / 8, rtol=0, atol=1e-12):
        raise ValueError('The tabulated half-work speed fails Eq. (speed).')
    return rows, speed


def fractions(ax, rows):
    # Show every sample through t=20; all four tails are zero thereafter.
    early = rows[rows['t'] <= 20]
    t = early['t']
    ax.set(xlim=(0, 20), ylim=(0, 1.12), xticks=range(0, 21, 4),
           ylabel=r'Work fraction  $\mathcal{W}_m/\mathcal{W}_*$')
    ax.set_yticks([0, .25, .5, .75, 1], ['0', '0.25', '0.50', '0.75', '1'])
    ax.spines['left'].set_bounds(0, 1)
    ax.axhline(.5, color='.62', lw=.7, ls=(0, (1.5, 2.4)))
    for m, symbol in zip(PREFIXES, 'os^D'):
        w = early[f'w{m}']
        # The first missed target is exactly the first sample with R50 > m.
        miss = np.flatnonzero(w < .5)[0]
        zero = np.flatnonzero(w == 0)[0]
        ax.plot(t, w, color='.22', lw=1.05, solid_capstyle='butt', clip_on=False)
        ax.plot(t[miss], w[miss], symbol, ms=4.1, mfc='white', color='black', mew=.95)
        ax.plot(t[zero], 0, symbol, ms=3.9, color='black', mew=0, clip_on=False)
        ax.text(t[zero] + .16, .25, rf'$m\!=\!{m}$', fontsize=8.7, va='center')
    ax.axhline(1, color='black', lw=1.15, ls=(0, (5.35, 2.85)), zorder=4)
    ax.text(19.95, 1.07, r'Global ergotropy  $\mathcal{W}_*=1/24$  $(L\to\infty)$',
            ha='right', va='center', fontsize=8.1)


def half_work(ax, rows, speed):
    ax.set(xlim=(0, 80), ylim=(0, 164), xticks=range(0, 81, 20),
           yticks=range(0, 161, 40), ylabel=r'Minimum prefix  $R_{1/2}$ (sites)')
    ax.spines['left'].set_bounds(0, 160)
    # The comparison ray uses the tabulated half-line root, not a fit.
    t = rows['t']
    ray, = ax.plot(t, speed * t, color='.25', lw=1, ls=(1.6, (3.2, 2.1)),
                   label=rf'Half-line, $v_{{1/2}}\simeq {speed:.5f}$')
    samples = rows[::16]  # every four time units, including both endpoints
    points, = ax.plot(samples['t'], samples['R50'], 'o', ms=4.1, clip_on=False,
                      color='black', mfc='white', mew=1, label=r'Finite chain, $L=256$')
    ax.legend(handles=[points, ray], loc='upper left', frameon=False, fontsize=8,
              handlelength=2, handletextpad=.55, borderaxespad=.18, labelspacing=.55)
    # A consequence of the backward cone, not a second measured series.
    ax.text(59, 48, r'Depth bound  $(\ell=4)$', ha='center', fontsize=8.1)
    ax.text(59, 31, r'$D_{1/2}\,\geq\,[R_{1/2}-4]_+$', ha='center', fontsize=9.4)


def draw(rows, speed):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        'font.family': 'DejaVu Sans', 'font.size': 8, 'mathtext.fontset': 'stix',
        'pdf.fonttype': 42, 'path.simplify': False, 'axes.labelsize': 9,
        'axes.spines.right': False, 'axes.spines.top': False, 'axes.linewidth': .7,
        'axes.labelpad': 4, 'xtick.labelsize': 7.6, 'ytick.labelsize': 7.6,
    })
    fig, (a, b) = plt.subplots(1, 2, figsize=(16 / 2.54, 6.7 / 2.54))
    fig.subplots_adjust(left=.102, right=.977, bottom=.215, top=.868, wspace=.26)
    for ax, title in [(a, '(a)  Ergotropy of fixed prefixes'), (b, r'(b)  Recovery range for $\eta=1/2$')]:
        ax.spines['left'].set_position(('outward', 4.5))
        ax.spines['bottom'].set_position(('outward', 5.5))
        ax.set_title(title, x=-.026, loc='left', fontsize=9.2, weight='bold', pad=7)
        ax.set_xlabel(r'Storage time  $t$')
        ax.tick_params(length=3, width=.7, pad=2.9, direction='out')
    fractions(a, rows)
    half_work(b, rows, speed)

    # Do not crop to the artists: the PDF media box is exactly 16 cm wide.
    dest = ROOT / 'figures'
    title = 'Work recovery in a uniform XX chain'
    epoch = datetime.fromtimestamp(0, timezone.utc)
    fig.savefig(dest / 'recovery.pdf', metadata={
        'Title': title, 'Creator': 'src/recovery.py', 'Producer': 'Matplotlib',
        'CreationDate': epoch, 'ModDate': epoch,
    })
    fig.savefig(dest / 'recovery.png', dpi=120 * 2.54,
                metadata={'Title': title, 'Software': 'src/recovery.py'})
    plt.close(fig)


if __name__ == '__main__':
    work = ROOT / 'work'
    work.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=work, prefix='recovery-') as tmp:
        os.environ.update(TMPDIR=tmp, MPLCONFIGDIR=tmp, XDG_CACHE_HOME=tmp)
        draw(*read_data())
