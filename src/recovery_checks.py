"""Replay the XX front and construct a four-site decoder without using model.py.

The one-particle propagator uses a sparse exponential. Givens rotations are
applied explicitly; the final work is computed by sorting 16 eigenvalues.
Run with --write to regenerate data/decoder.csv. Otherwise no files change.
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binom

DATA = Path(__file__).resolve().parents[1] / 'data'
LENGTH, Q, S, WSTAR = 256, 1/4, 2/3, 1/24
HEADER = ('t', 'R50', 'lower_depth', 'R_two_thirds', 'prefix', 'serial_gates', 'decoded_fraction')


def close(left, right, name, tol=2e-10):
    if not np.allclose(left, right, rtol=0, atol=tol):
        raise AssertionError(f'{name}: {left} vs {right}')


def spectator_factors():
    # Split min[binom(n,j),binom(n,j+1)] at their crossing. For j above
    # the cut reindex j+1 and multiply its probability by (1-q)/q.
    n = np.arange(LENGTH - 1)
    cut = (n - 1) // 2
    return np.r_[0., binom.cdf(cut, n, Q) + (1-Q)/Q * binom.sf(cut + 1, n, Q)]


def decode(columns):
    """Sweep the truncated two-dimensional subspace into sites 1 and 2."""
    u = columns.copy()
    gates = 0
    for k in range(2):
        for j in range(len(u) - 1, k, -1):
            a, b = u[j-1:j+1, k]
            scale = np.hypot(abs(a), abs(b))
            if b == 0:
                continue
            gate = np.array([[a.conjugate(), b.conjugate()], [-b, a]]) / scale
            u[j-1:j+1] = gate @ u[j-1:j+1]
            gates += 1
    close(u[2:], 0., 'decoder leakage')
    close(u.conj().T @ u, columns.conj().T @ columns, 'Gram matrix')
    # A = uv* + vu* in the decoded basis. dΓ(A) on sites 1,2 has
    # blocks 0, A, Tr(A); the other two sites are thermal spectators.
    block = u[:2] @ np.array([[0, 1], [1, 0]]) @ u[:2].conj().T
    close(np.trace(block), 0., 'mode trace')
    pair = np.diag([(1-Q)**2, Q*(1-Q), Q*(1-Q), Q**2]).astype(complex)
    pair[1:3, 1:3] += Q*(1-Q)*S*block[::-1, ::-1]
    tau = np.diag([1-Q, Q])
    rho = np.kron(pair, np.kron(tau, tau))
    energies = np.array([j.bit_count() for j in range(16)])
    work = rho.diagonal().real @ energies - np.linalg.eigvalsh(rho)[::-1] @ np.sort(energies)
    return gates, work / WSTAR


def replay():
    table = np.genfromtxt(DATA/'radii.csv', delimiter=',', names=True)
    steps = np.linspace(0, 80, 321)
    close(table['t'], steps, 'time grid', 0)
    close(table['L'], LENGTH, 'chain length', 0)
    hopping = diags([1., 1.], [-1, 1], shape=(LENGTH, LENGTH), format='csr')
    columns = expm_multiply(-1j*hopping, np.eye(LENGTH, 2), start=0, stop=80, num=len(steps))
    factors = spectator_factors()
    rows = []
    for row, u in zip(table, columns, strict=True):
        gram = np.cumsum(u.conj()[:, :, None] * u[:, None, :], axis=0)
        close(gram[-1], np.eye(2), 'global orthonormality')
        area = np.sqrt(np.maximum(0, np.linalg.det(gram).real))
        fractions = factors * np.maximum(0., 4*area-3)
        close(fractions[-1], factors[-1], 'box invariance')
        for m in (3, 8, 16, 32):
            close(fractions[m-1], row[f'w{m}'], f'prefix {m}')
        for percent in (10, 50, 90):
            radius = 1 + np.flatnonzero(fractions >= percent/100)[0]
            close(radius, row[f'R{percent}'], f'threshold {percent}', 0)
        half = int(row['R50'])
        two_thirds = int(1 + np.flatnonzero(fractions >= 2/3)[0])
        r = max(4, two_thirds)
        gates, decoded = decode(u[:r])
        close(decoded, .75*max(0, 4*area[r-1]-3), 'terminal work')
        lower = max(0, half-4)
        if not (lower <= gates <= 2*r and decoded >= .5-2e-10):
            raise AssertionError('half-work certificate')
        rows.append((row['t'], half, lower, two_thirds, r, gates, decoded))
    return rows


def feedback():
    # Test the late-time bound with noncommuting binary posteriors. The
    # endpoints add coherence between opposite number sectors.
    for m in range(1, 7):
        energy = np.array([j.bit_count() for j in range(2**m)])
        tau = Q**energy * (1-Q)**(m-energy)
        sigma = np.diag(tau)
        if m >= 2:
            sigma[1, 2] = sigma[2, 1] = .24*tau[1]
        a = .5*(1-2*Q)*Q**(m-1)
        for k in range(m):
            lo = np.flatnonzero(energy == k)
            hi = np.flatnonzero(energy == k+1)
            gap = (np.linalg.eigvalsh(sigma[np.ix_(lo, lo)])[0]
                   - np.linalg.eigvalsh(sigma[np.ix_(hi, hi)])[-1])
            if gap < a-1e-14:
                raise AssertionError('strict population gap')
        def entropy(state):
            vals = np.linalg.eigvalsh(state)
            if min(vals) <= 0:
                raise AssertionError('posterior positivity')
            return -vals @ np.log(vals)
        for scale in (.02, .4, .95):
            change = np.zeros_like(sigma)
            change[0, -1] = change[-1, 0] = scale*np.sqrt(tau[0]*tau[-1])
            states = (sigma-change, sigma+change)
            information = entropy(sigma) - np.mean([entropy(z) for z in states])
            work = [v.diagonal()@energy - np.linalg.eigvalsh(v)[::-1]@np.sort(energy) for v in states]
            if not (0 < np.mean(work) <= information/(2*a) + 1e-12):
                raise AssertionError('late-time feedback bound')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write', action='store_true')
    args = cli.parse_args()
    results = replay()
    feedback()
    path = DATA/'decoder.csv'
    if args.write:
        with path.open('w', newline='') as stream:
            writer = csv.writer(stream, lineterminator='\n')
            writer.writerow(HEADER)
            writer.writerows([*row[:-1], f'{row[-1]:.11f}'] for row in results)
    saved = np.genfromtxt(path, names=True, delimiter=',')
    if saved.dtype.names != HEADER or len(saved) != len(results):
        raise AssertionError('decoder table shape')
    for key, series in zip(HEADER, zip(*results), strict=True):
        close(saved[key], series, key)
    print('XX: 321 times, 1,284 prefix fractions, 963 thresholds and 321 four-site decoders verified.')
    print('Feedback: 18 noncommuting binary ensembles on one to six sites verified.')
