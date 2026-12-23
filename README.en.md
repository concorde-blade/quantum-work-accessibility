# Conserved Global Ergotropy and Diverging Costs of Local Work Recovery

We study how local relaxation affects access to work under autonomous, number-conserving dynamics. The system is a half-chain of equal-gap qubits with a finite perturbation of a positive-temperature Gibbs product state. The initial state of the perturbed region commutes with its bare Hamiltonian. We prove that if the joint state of this region relaxes in trace norm to thermal equilibrium, **global ergotropy is conserved while the ergotropy of each fixed finite region vanishes identically beyond a finite, region-dependent time.**

For positive global ergotropy, the minimum range required to recover any fixed fraction strictly between zero and one diverges with storage time. The minimum depth of energy-preserving nearest-neighbor two-qubit gates also diverges when the final extraction unitary has fixed support at the boundary. These results characterize a form of thermodynamic irreversibility relative to spatially restricted control.

[Paper (PDF)](paper/main.pdf) · [Theorems and proofs](THEORY.en.md) · [Models and data](MODELS.en.md) · [Reproduction](REPRODUCE.md) · [中文](README.md)

[![Ergotropy of fixed prefixes and the minimum prefix length for half recovery in a uniform XX chain.](figures/recovery.png)](figures/recovery.pdf)

**Figure 1. Local ergotropy and recovery range in the uniform XX chain.** (a) Ergotropy of fixed prefixes without feedback, normalized by the global benchmark. (b) Minimum prefix length for a recovery fraction of $`1/2`$. Circles represent a 256-site open chain; the slope of the dashed line follows from the half-chain dispersion relation. For this preparation the joint occupation distribution at any single time remains thermal. The projections of two coherent modes onto the controlled region determine the change in local ergotropy. [Derivation](paper/chain.tex) · [Data](data/radii.csv) · [Plotting code](src/recovery.py)

## 1. Local relaxation and eventual passivity

Single-copy ergotropy is the maximum decrease in mean bare energy attainable by a cyclic unitary after the interactions have been switched off. A global energy-preserving unitary preserves the mean bare energy and the spectrum of the global state, hence also its ergotropy. The spectrum of a reduced state can change even at constant local mean energy.

**Theorem 1.** A finite core $`C`$ contains the entire initial perturbation, with initial state $`\rho_C\otimes\Omega_{C^c}`$ and Gibbs product background $`\Omega`$. We take the thermodynamic limit at fixed time before the long-time limit. Assume that the thermodynamic limit $`\mathcal W_*`$ of global ergotropy is positive. Relaxation of the joint core state implies eventual passivity of every fixed finite region $`A`$:

```math
\mathcal W_{\rm global}(t)=\mathcal W_*>0,\qquad
\forall A\ \text{finite},\quad \exists\,t_A<\infty:\quad
\mathcal W_A(t)=0\quad (t\ge t_A).
```

Strict ordering of populations across distinct energy sectors sets in after a finite time and suffices for exact passivity. The state itself may approach the Gibbs state only asymptotically. [Relaxation criterion](THEORY.en.md#relaxation) · [Intersector population gap](THEORY.en.md#passivity)

**Lemma 1.** If the dynamics also acts by number-covariant automorphisms of the quasi-local algebra, the ergotropy $`\mathcal W_m(t)`$ of the first $`m`$ sites approaches the global value as $`m`$ increases at each finite time. The spatial and long-time limits therefore do not commute:

```math
\lim_{t\to\infty}\lim_{m\to\infty}\mathcal W_m(t)=\mathcal W_* ,\qquad
\lim_{m\to\infty}\lim_{t\to\infty}\mathcal W_m(t)=0 .
```

[Quasi-locality and order of limits](THEORY.en.md#limits) · [Proof](paper/dynamics.tex)

## 2. Control range and circuit depth at fixed recovery fraction

For $`0\lt\eta\lt1`$, let $`R_\eta(t)`$ be the length of the shortest prefix on which a unitary extracts at least $`\eta\mathcal W_*`$. If final extraction is restricted to the first $`\ell`$ sites, let $`D_\eta(t;\ell)`$ be the minimum preprocessing depth for the same target. Each layer consists of disjoint energy-preserving nearest-neighbor two-qubit gates and extends the backward causal cone by at most one site. Theorem 1 implies

```math
R_\eta(t)\longrightarrow\infty,\qquad
D_\eta(t;\ell)\ge [R_\eta(t)-\ell]_+\longrightarrow\infty .
```

**General lower bounds.** Pointwise relaxation of the joint core state, without a prescribed rate, implies $`R_\eta(t)\gtrsim\log\log t`$ and $`D_\eta(t;\ell)\gtrsim\sqrt{\log t/\log\log t}`$ on a set of times of density one. A construction with sparse returns excludes a divergent pointwise lower bound common to the entire model class. [Causal cone](THEORY.en.md#costs) · [Theorem 2](THEORY.en.md#bounds) · [Theorem 3](THEORY.en.md#counterexample)

**Uniform XX chain.** For the two-site perturbation in Fig. 1, the thermal excitation probability is $`q=1/4`$, the perturbation amplitude is $`s=2/3`$ and the hopping amplitude is one. The half-chain has global ergotropy $`\mathcal W_*=1/24`$, and

```math
\lim_{t\to\infty}\frac{R_{1/2}(t)}{t}=1.967636407\ldots,\qquad D_{1/2}(t;4)=\Theta(t).
```

For the 256-site open chain, $`R_{1/2}(0)=3`$. At $`t=20`$, $`\mathcal W_{32}=0`$ and $`R_{1/2}=39`$. The causal lower bound for a four-site readout is 35 layers. A sequence of 77 gates on the first 40 sites recovers 57.94% of the global benchmark, placing the minimum depth for half recovery between 35 and 77 layers. [Model](MODELS.en.md#chain) · [Asymptotic velocities](data/speeds.csv) · [Circuit data](data/decoder.csv) · [Independent calculation](src/recovery_checks.py)

## 3. Classical information and work recovery

**Information requirement for a prescribed target.** Suppose a finite classical message $`Y`$ preserves the mean state of the accessible region $`R`$. If $`I(R{:}Y)\le B_0\lt\beta\eta\mathcal W_*`$, the divergence results and lower bounds on range and depth remain valid. Here $`\beta`$ is the inverse temperature. For a feedback circuit, $`R`$ must contain the backward causal cones of all message branches. [Corollary 1](THEORY.en.md#joint)

**Optimal feedback gain for a fixed record.** For a fixed finite-dimensional Hamiltonian and a fixed finite classical record, we optimize the stochastic encoder and conditional unitaries subject to a system–message mutual information budget $`B`$. The leading gain relative to optimal extraction without feedback depends on the degeneracy of the optimal operations at the mean state and on their action on the conditional states.

| Condition | Optimal gain as $`B\downarrow0`$ |
|---|---|
| All positive-probability branches admit a common optimal operation. | Zero at every budget |
| There is no common optimum, but all operations optimal at the mean state yield the same final energy on each branch separately. | $`CB+o(B)`$ |
| Two operations optimal at the mean state yield different final energies on at least one branch. | $`r_*\sqrt{2B}+O(B)`$ |

Both nonzero coefficients are strictly positive. At sufficiently late times on each fixed prefix in Theorem 1, the intersector population gap makes the minimizing energy observable unique. For any such fixed time and record, a square-root response is excluded. [Theorem 4](THEORY.en.md#response) · [Corollary 2](THEORY.en.md#late-records) · [Feedback figure](figures/feedback.pdf)

## 4. Additional models and quantitative comparisons

| Model and constraints | Analytical or numerical result | Source |
|---|---|---|
| Three-angle spin preparation | As the angular amplitude $`t\to0`$, the mutual information required to recover a fixed fraction $`0\lt\eta\lt1`$ of the lost work is $`\Theta(t^4)`$, versus $`\Theta(t^2)`$ for exact recovery. The preparation varies in this limit. | [Asymptotic analysis](THEORY.en.md#recovery) |
| Five-qubit phase record | An energy measurement on the fifth qubit followed by feedback on the first four increases mean extracted work from 0.5875 to 0.8, the joint five-qubit optimum. | [Spectral ordering](MODELS.en.md#five) |
| Two readouts of one channel | Both full records have equal mutual information and gain. At 10⁻⁸ nat, the ratio of optimal axial to transverse gain is approximately 2,105.75. Both gains vanish as the budget tends to zero, but their ratio diverges. | [Optima](MODELS.en.md#optima) |
| Joint two-qubit control | Two encodings have identical system posteriors and matched mutual information at both control widths. Enlarging the region reduces the feedback gain by 25% for one encoding and increases it by 26.97% for the other. | [Joint test](MODELS.en.md#joint-gain) |
| Two-arm phase propagation | The occupation measurement histories have identical distributions. With control of the source, half recovery requires at most two sites per arm without phase encoding. With encoding, the asymptotic velocity is 1.91407 sites per arm per unit time. | [Propagation model](MODELS.en.md#front) |
| Seven-qubit energy-shell pairing | Adding an independent qubit at the same temperature changes the normalized ergotropies of two informationally equivalent layouts from 0 and 4/27 to 4/9 and 28/81, reversing their order. | [Shell pairing](MODELS.en.md#pairing) |

[![Environmental readout, two-arm phase propagation and energy-shell pairing.](figures/overview.png)](figures/overview.pdf)

**Figure 2. Environmental readout, two-arm propagation and energy-shell pairing.** The [symmetric axial encoding](MODELS.en.md#readout) in panel (a) provides a lower bound on the ratio of optimal gains. Panel (b) and Fig. 1 use distinct preparations and spectral weights.

[LaTeX source](paper/main.tex) · [References](paper/references.bib) · [Vector figure](figures/overview.pdf) · [First boundary crossing](https://github.com/concorde-blade/quantum-information-thermodynamics)

All figures report model calculations. The analysis, writing and code were developed with AI assistance.
