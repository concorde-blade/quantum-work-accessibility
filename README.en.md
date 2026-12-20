# Access to quantum work: information, spatial range and circuit depth

[中文](README.md) · [Main manuscript (PDF)](paper/main.pdf) · [Theorems and coefficients](THEORY.en.md) · [Models and data](MODELS.en.md) · [Reproduction](REPRODUCE.md) · [First boundary crossing](https://github.com/concorde-blade/quantum-information-thermodynamics)

**Why can locally accessible work decrease while global ergotropy is conserved?** Local ergotropy is the difference between a region’s mean energy and the lowest final energy attainable there. A phase record leaving the region can raise that minimum without changing the mean. In a [boundary-crossing model with zero net energy flow](https://github.com/concorde-blade/quantum-information-thermodynamics/tree/main/fixed-parameters), the regional mean energy stays at 20.65 while accessible work falls **from 0.8 to 0.5875**. Controlling the first exterior site restores the difference.

We study two ways to recover work: read an environmental record to select a better operation, or extend control to the degrees of freedom carrying that record. Both use single-copy ergotropy, the largest mean decrease in bare energy attainable by a cyclic unitary. Preparation, measurement, control and erasure costs are accounted for separately.

[![Three comparisons: readouts of one channel, the half-work front and an ordering reversal with an independent thermal qubit](figures/overview.png)](figures/overview.pdf)

**Figure 1. Three separate models.** Left: extra work at a common information budget. Center: the long-time profile near half recovery in the two-arm model. Right: two discrete choices of accessible region. The center and right panels use the large-system global ergotropy of their respective preparations. [Vector figure](figures/overview.pdf) · [Model definitions](MODELS.en.md) · [Calculation](src/overview.py)

## 1. Which environmental information increases accessible work?

**A message has value when it changes the optimal action.** If all conditional states of positive-probability messages share an optimal unitary, the gain is zero. Otherwise, conditioning the unitary on the message strictly increases mean work.

Fix a finite-dimensional system, Hamiltonian and finite classical record with positive priors. Optimize only the stochastic encoding of the record into a message. As the system–message mutual information budget B (in nats) tends to zero, the optimal gain has exactly three possible responses:

| Criterion on the original branches | Optimal feedback gain |
|---|---|
| All branches share an optimum. | Zero at every budget |
| No common optimum exists, but on each branch all optima for the mean state give the same final energy. | Linear, with leading term C × B |
| On some branch two optima for the mean state give different final energies. | Square root, with leading term r<sub>∗</sub> × √(2B) |

Both nonzero coefficients are determined by the record and the Hamiltonian. [Theorem 1 and exact coefficients](THEORY.en.md#coefficients) · [Proof and encoders](paper/information.tex)

## 2. How different can two readouts of one channel be?

**The gain ratio is about 210.6 at 10⁻⁶ nat.** The two measurements in Fig. 1a have identical reduced channels, branch spectra and full-record gains. A feasible axial encoding yields about 0.000248525 gap units of extra work, compared with the optimal transverse gain of 0.00000118022. The former attains the square-root leading term; the latter is linear. The ratio diverges as the budget falls, even as both gains vanish.

[Qutrit model and equations](MODELS.en.md#readout) · [Posteriors at 121 budgets](data/reports.csv)

## 3. Do identical occupation histories imply the same recovery speed?

**A phase switch changes the range for half recovery from bounded to linear in time.** Every history of projective occupation measurements has the same probability in both settings of the two-arm model. With the switch off, control of the source and the first two sites per arm suffices. With it on, the minimum number of sites per arm divided by flight time tends to **1.91407099…** (Fig. 1b).

The uniform XX half-chain in the main manuscript has a half-recovery speed of **1.9676364…** and preserves the full instantaneous occupation distribution. The two speeds correspond to different preparations and geometries.

[Two-arm threshold](MODELS.en.md#front) · [Limiting profile](data/front.csv) · [Single-chain analysis](paper/chain.tex) · [Single-chain data](data/radii.csv)

## 4. Do equivalent records yield the same work?

**Two readouts can simulate each other but yield different work because their phase information occupies different energy shells.** In the seven-qubit model, both layouts have the same distribution of phase reliability. An independent thermal qubit creates more exchange partners in adjacent shells for layout P than for Q, reversing their ordering (Fig. 1c).

| Accessible region | Normalized work, P | Normalized work, Q | Ordering |
|---|---:|---:|---|
| Source and three bath qubits | 0 | 4/27 | Q above P |
| One additional independent thermal qubit | 4/9 | 28/81 | P above Q |

[Shell pairing and full-spectrum sorting](MODELS.en.md#pairing) · [Exact fractions and unnormalized work](data/shells.csv)

## 5. Can a limited message replace spatial access and circuit depth?

**Below a target-dependent information threshold, the required range and depth still diverge.** The link is a relative-entropy balance. If a message preserves the mean state of the region, selecting a unitary by message gives mean work

```math
\beta\overline W=D(\rho_R\Vert\tau_R)+I(R{:}Y)-\sum_y p_y D(\rho'_{R\mid y}\Vert\tau_R).
```

Here β is the positive inverse temperature, τ the corresponding Gibbs state and D quantum relative entropy. The first and last terms are the initial and residual excess free energies multiplied by β. The residual depends on the available controls, so equal information can yield different amounts of work.

Consider autonomous, bare-energy-conserving dynamics on an equal-gap qubit half-chain. Initially the entire perturbation lies in a finite core whose state commutes with its bare Hamiltonian. The exterior is an independent, positive-temperature thermal product. If the joint core state relaxes pointwise after the thermodynamic limit, the fraction of global work accessible on any fixed prefix vanishes. At a fixed positive target fraction, both the minimum range and the nearest-neighbor energy-conserving circuit depth for fixed-width readout diverge. Quantitative growth bounds hold in time density.

For a target fraction η of the global work, the same conclusions hold when a finite message preserves the mean accessible state and obeys the budget below. Both preprocessing and extraction may depend on the message. For circuits the information charge must cover at least the entire backward cone.

```math
I(R{:}Y)\le B_0\lt\beta\eta\mathcal W_{\ast},\qquad 0\lt\eta\lt 1.
```

[Relaxation theorem](THEORY.en.md#relaxation) · [Growth bounds and sparse returns](THEORY.en.md#bounds) · [Information threshold and control assumptions](THEORY.en.md#joint)

## Research materials and reproduction

- **General theory:** [12-page manuscript](paper/main.pdf) · [LaTeX](paper/main.tex) · [Related work](paper/context.tex) · [BibTeX](paper/references.bib)
- **Model studies:** [Parameters and calculations for all three panels](MODELS.en.md) · [First-crossing classification and proofs](https://github.com/concorde-blade/quantum-information-thermodynamics/tree/main/first-crossing)
- **Reproduction:** Run `python3 -B src/overview.py` at the repository root to check the data in Fig. 1 with only the Python 3.10+ standard library. [Rebuild the manuscript and run numerical checks](REPRODUCE.md) · [Residuals](data/checks.txt)

The derivations, writing and verification code were prepared with AI assistance. The research manuscript has not undergone independent peer review.
