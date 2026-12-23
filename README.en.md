# Quantum Work Accessibility and Thermodynamic Irreversibility

**How can every fixed region lose its capacity to deliver work while global ergotropy stays constant?**

We show that in a class of autonomous, energy-conserving quantum chains, relaxation of the entire initially perturbed core makes **every fixed finite region passive after a region-dependent time**. From then on, a unitary confined to that region extracts exactly zero work. Global ergotropy remains constant. Even a 1% recovery target eventually requires an unbounded control range and, with a fixed terminal readout, an unbounded depth of local control.

[Paper (PDF)](paper/main.pdf) · [Theorems and proofs](THEORY.en.md) · [Models and data](MODELS.en.md) · [Reproduction](REPRODUCE.md) · [中文](README.md)

[![Uniform XX chain: work on fixed prefixes falls to zero while the minimum range for half recovery grows.](figures/recovery.png)](figures/recovery.pdf)

**From 3 to 39 sites.** In the 256-site uniform XX calculation, the first three sites initially suffice to extract half the global benchmark. At $`t=20`$, the first 32 sites yield zero work and half recovery requires at least 39. The full distribution of instantaneous occupations remains thermal. What changes is how much of a pair of coherent modes lies within reach. [Model and data](MODELS.en.md#chain) · [Derivation](paper/chain.tex) · [Plot](src/recovery.py)

## 1. What disappears when a region thermalizes?

**Local access to work disappears.** Single-copy ergotropy is the maximum reduction in mean bare energy by a cyclic unitary after storage ends and interactions are switched off. Energy-preserving unitaries conserve the global mean energy and spectrum. The local spectrum can still change until no population inversion remains across energy levels.

Consider an equal-gap qubit half-chain with a positive-temperature product background. A finite core contains the entire initial perturbation and its state commutes with its bare Hamiltonian. We take the thermodynamic limit first and assume the joint core state relaxes pointwise under autonomous number-conserving storage. Let $`\mathcal W_*>0`$ denote global ergotropy and $`\mathcal W_m(t)`$ the work on the first $`m`$ sites without feedback. For number-covariant quasi-local automorphisms the order of limits matters:

```math
\lim_{t\to\infty}\lim_{m\to\infty}\mathcal W_m(t)=\mathcal W_* ,\qquad
\lim_{m\to\infty}\lim_{t\to\infty}\mathcal W_m(t)=0 .
```

At each finite time some finite prefix can recover any specified fraction below one. Fix that prefix first, however, and it eventually becomes passive. [Theorem 1](THEORY.en.md#relaxation) · [Exact passivity](THEORY.en.md#passivity) · [Lemma 1](THEORY.en.md#limits)

## 2. How far must control extend, and how deep must the circuit be?

For a fixed target $`0\lt\eta\lt1`$, $`R_\eta`$ is the shortest prefix that suffices. With final extraction restricted to the first $`\ell`$ sites, $`D_\eta`$ is the least number of layers of nearest-neighbor energy-preserving two-qubit gates before readout. Each layer extends the backward cone by at most one site, so

```math
R_\eta(t)\to\infty,\qquad D_\eta(t;\ell)\ge [R_\eta(t)-\ell]_+\to\infty .
```

For half recovery at $`t=20`$ in the figure, a four-site readout needs **at least 35 layers**. A serial sweep of **77 gates** on the first 40 sites recovers **57.94%** of the benchmark. These are lower and upper bounds on the minimum depth for the same target. [Causal cone](THEORY.en.md#costs) · [Decoder table](data/decoder.csv) · [Independent replay](src/recovery_checks.py)

## 3. How fast do the costs grow?

- **General bounds.** Without specifying a relaxation rate, we obtain lower bounds of order $`\log\log t`$ on range and $`\sqrt{\log t/\log\log t}`$ on depth outside a set of times of vanishing relative length. Sparse returns rule out a common divergent lower rate at every sufficiently late time across the model class. [Theorem 2](THEORY.en.md#bounds) · [Theorem 3](THEORY.en.md#counterexample)
- **Uniform XX chain.** Here $`R_{1/2}(t)/t\to1.9676364\ldots`$. For a four-site readout the minimum depth for half recovery is finite at every finite time and grows as $`\Theta(t)`$. The dashed ray in the figure comes from the half-line dispersion. [Model and proof](paper/chain.tex) · [Speeds for three targets](data/speeds.csv)

## 4. Can environmental information replace physical access?

In a five-qubit example, reading the fifth qubit and selecting an operation on the first four raises work **from 0.5875 to 0.8**, matching joint control. In the relaxing chain, however, range and depth still diverge when the information budget stays a fixed positive amount below $`\beta\eta\mathcal W_*`$, with $`\beta`$ the inverse temperature. The message preserves the mean state and the budget covers a common region containing every branch’s backward cone. [Five-qubit example](MODELS.en.md#five) · [Corollary 1](THEORY.en.md#joint)

## 5. Which information increases extractable work?

For a fixed finite classical record, Hamiltonian and finite-dimensional system, optimize the message encoding and feedback operation. At small system–message mutual information budgets $`B`$, the optimal gain over blind extraction is **identically zero, linear or square-root** to leading order. A square-root gain requires the record to distinguish operations tied on the mean state. Strict ordering of the populations across energy shells rules this out on each sufficiently relaxed fixed prefix. [Theorem 4](THEORY.en.md#response) · [Corollary 2](THEORY.en.md#late-records) · [Action selection](figures/feedback.pdf)

## 6. Does recovering 99% cost as much information as recovering 100%?

In a separate three-angle spin model, as the angular amplitude $`t`$ tends to zero, recovering a fixed fraction $`0\lt\eta\lt1`$ of lost work costs $`\Theta(t^4)`$ in mutual information. Exact recovery costs $`\Theta(t^2)`$. Here the preparation itself changes and $`t`$ denotes an angle, not storage time. [Model and derivation](THEORY.en.md#recovery)

## Quantitative comparisons in other models

| Research question | Our result | Derivation and data |
|---|---|---|
| How different can two readouts of one channel be? | With identical full-record information and gain, the optimal gains differ by a factor of **2,105.75** at 10⁻⁸ nat. Both vanish as the budget tends to zero, but their ratio diverges. | [Optima at five budgets](MODELS.en.md#optima) |
| Can access to more sites substitute for information? | Two reports match in system posteriors and both mutual informations. With a larger region, the gain from one report **falls by 25%** while the other **rises by 26.97%**. | [Two-qubit test](MODELS.en.md#joint-gain) |
| Do identical occupation histories imply the same recovery speed? | With the source controlled, a phase switch changes the range needed for half recovery from at most two sites per arm to linear growth at **1.91407 sites per arm per unit time**. | [Work front](MODELS.en.md#front) |
| Do equivalent records yield the same work? | Access to one independent thermal qubit reverses the ordering of two layouts. Their normalized work changes from **0 and 4/27** to **4/9 and 28/81**, respectively. | [Energy shells](MODELS.en.md#pairing) |

[![Left: readouts of one channel. Center: two-arm work front. Right: ordering reversal from energy-shell pairing.](figures/overview.png)](figures/overview.pdf)

**Panels a–c:** Environmental readout, work front and energy-shell pairing. The [feasible axial encoding in panel a](MODELS.en.md#readout) gives a lower bound on the ratio of optimal gains.

[Manuscript source](paper/main.tex) · [References](paper/references.bib) · [Vector figure](figures/overview.pdf) · [First boundary crossing](https://github.com/concorde-blade/quantum-information-thermodynamics)

The analysis, writing and code used AI assistance. All figures report model calculations.
