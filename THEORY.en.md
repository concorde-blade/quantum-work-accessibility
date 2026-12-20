# Information, relaxation and control depth: theorem guide

[Project overview](README.en.md) · [中文](THEORY.md) · [Manuscript (12 pages)](paper/main.pdf) · [LaTeX](paper/main.tex) · [Model comparisons](MODELS.en.md) · [Reproduction](REPRODUCE.md)

The manuscript treats two optimization problems. With a fixed region, which feedback operation should a report select? With fixed terminal access, how much of the chain must the controller reach? The same energy balance applies to both.

## Work extraction and relative entropy

After storage ends and interactions are switched off, the ergotropy of one copy is the largest mean decrease in bare energy achievable by a cyclic unitary:

```math
\mathcal W(\rho)=\operatorname{Tr}(H\rho)-\min_U\operatorname{Tr}(HU\rho U^\dagger).
```

Preparation, measurement, control, erasure and switching costs are accounted for separately. Suppose a message $`Y`$ induces conditional states with $`\sum_y p_y\rho_{R\mid y}=\rho_R`$. Let $`\rho'_{R\mid y}`$ denote the output of the unitary selected by message $`y`$. For $`\beta\gt 0`$ and $`\tau_R=e^{-\beta H_R}/Z_R`$, the mean work obeys

```math
\beta\overline W=D(\rho_R\Vert\tau_R)+I(R{:}Y)-\sum_y p_yD(\rho'_{R\mid y}\Vert\tau_R).
```

Here $`D`$ is quantum relative entropy and information is measured in nats. The last term is $`\beta`$ times the mean excess free energy remaining after control. Two messages with equal mutual information can therefore yield different amounts of work. The identity gives **total work**; the gain from a message is measured relative to the best operation without it. [Derivation](paper/main.tex)

<a id="response"></a>

## 1. Optimal response for a fixed environmental record

Fix a finite-dimensional system $`S`$, Hamiltonian $`H`$ and finite classical record $`X`$ with positive priors $`p_x`$ and mean state $`\sigma=\sum_x p_x\rho_x`$. We optimize only the stochastic classical encoding of $`X`$ into a finite message $`Y`$, keeping the measurement fixed. With $`\rho_y`$ the conditional state, define

```math
G_Y=\sum_y p_y\mathcal W(\rho_y)-\mathcal W(\sigma),\qquad
\mathcal V(B)=\sup_{X\to Y:\ I(S{:}Y)\le B}G_Y.
```

**Theorem 1.** Call a unitary that minimizes the final energy of $`\sigma`$ a blind optimum. Exactly one of the following cases holds:

| Criterion on the original branches | Optimal gain |
|---|---|
| All branches share an optimal unitary. | Zero at every budget |
| There is no common optimum, but on each branch all blind optima give the same final energy. | $`CB+o(B)`$ with $`0\lt C\lt \infty`$ |
| On some branch two blind optima give different final energies. | $`r_{\ast}\sqrt{2B}+O(B)`$ with $`r_{\ast}\gt 0`$ |

The last two rows describe $`B\downarrow0`$. In the square-root case, a small conditional displacement separates the final energies of otherwise equivalent operations at first order, while its information cost is second order. [Coefficients and proof](paper/information.tex)

<a id="coefficients"></a>

### Exact leading coefficients

Write $`K=U^\dagger H U`$ and $`P(M)=\min_K\operatorname{Tr}(KM)`$. Let $`\mathcal K(M)`$ be the set of final-energy observables attaining the minimum. In the linear case, choose any $`K_0\in\mathcal K(\sigma)`$. Then

```math
C=\sup_{M\in\operatorname{conv}\{\rho_x\},\ M\ne\sigma}
\frac{\operatorname{Tr}(K_0 M)-P(M)}{D(M\Vert\sigma)}.
```

The supremum runs over all attainable posterior states. A low-probability message can select a posterior far from the mean, so a local expansion alone need not give the linear coefficient.

In the square-root case let $`T`$ be the real span of all $`\rho_x-\sigma`$. On the support of the mean state, use the relative-entropy metric $`g(A,B)=\operatorname{Tr}(A\,\mathrm d\log_\sigma[B])`$. For each blind optimum, define $`b_K\in T`$ by $`g(b_K,A)=-\operatorname{Tr}(KA)`$. The leading term is determined by the radius of the smallest enclosing ball:

```math
r_{\ast}=\min_{b\in T}\max_{K\in\mathcal K(\sigma)}\|b_K-b\|_g.
```

This radius is positive exactly when some branch distinguishes two blind optima. The construction attaining the leading term preserves the original label prior. [Coefficients, upper bounds and attainability](paper/information.tex)

![Left: two readouts of one qutrit channel. Right: recoverable work on fixed prefixes of a uniform XX chain.](figures/evidence.png)

**Left panel: two readouts of one channel.** In the qutrit example, the reduced channel, branch spectra and full-record gain $`2/17`$ coincide. At $`10^{-6}`$ nat, a feasible axial encoding (solid) yields about **210.6 times** the optimal transverse gain (dashed). Both gains tend to zero with the budget. [Posteriors at 121 budgets](data/reports.csv)

<a id="relaxation"></a>

## 2. Core relaxation and spatial access

Consider a half-chain of equal-gap qubits with a thermal product background of excitation probability $`0\lt q\lt 1/2`$. Initially a finite core $`C`$ contains the entire perturbation, $`[\rho_C,H_C]=0`$, and the exterior is thermal and independent of the core. Storage is autonomous, conserves bare energy and preserves the background. Take the thermodynamic limit at fixed time and fixed region before the long-time limit.

**Theorem 2.** Suppose the thermodynamic limit of the initial global ergotropy is $`\mathcal W_{\ast}\gt 0`$. If the joint state of the entire initial core converges in trace norm to its thermal state as $`t\to\infty`$, every fixed prefix does too. For any fixed prefix length $`m`$, target fraction $`0\lt \eta\lt 1`$ and terminal readout width $`\ell\lt \infty`$,

```math
\frac{\mathcal W_m(t)}{\mathcal W_{\ast}}\longrightarrow0,\qquad
R_\eta(t)\longrightarrow\infty,\qquad D_\eta(t;\ell)\longrightarrow\infty.
```

$`R_\eta`$ is the shortest prefix that yields $`\eta\mathcal W_{\ast}`$. When the final unitary acts only on the first $`\ell`$ sites, $`D_\eta`$ is the minimum preprocessing depth. Each layer consists of disjoint nearest-neighbor two-qubit gates conserving the pair’s bare energy. The baseline allows no feedback. The backward cone gives $`D_\eta\ge\max(0,R_\eta-\ell)`$. [Dynamics and proof](paper/dynamics.tex)

**Right panel: uniform XX chain.** At $`q=1/4`$ and coherence strength $`s=2/3`$, the full instantaneous occupation distribution stays unchanged. Local work depends on how much of two coherent modes lies in the controlled region. For this preparation, $`R_{1/2}(t)/t\to1.9676364\ldots`$. The plot uses 256 sites; the limiting speed follows from the half-chain equation. [Model](paper/chain.tex) · [Prefix work](data/prefix.csv) · [Ranges](data/radii.csv) · [Speeds](data/speeds.csv)

<a id="bounds"></a>

## 3. Lower bounds on control costs and sparse returns

**Theorem 3: bounds in time density.** Under the pointwise relaxation assumption in Theorem 2, with no prescribed decay rate,

```math
R_\eta(t)\gtrsim\log\log t,\qquad D_\eta(t;\ell)\gtrsim\sqrt{\frac{\log t}{\log\log t}}.
```

For suitable positive constants, the fraction of each window $`[T,2T]`$ violating either bound tends to zero. An independent spectral condition gives a stronger result: if the spectral measure of the initial perturbation has lower local dimension at least $`\delta\gt 0`$ almost everywhere, both costs exceed $`v\log t`$ in time density for every $`0\lt v\lt \delta/[2h(q)]`$, where $`h(q)=-q\log q-(1-q)\log(1-q)`$. [Bounds and proof](paper/bounds.tex)

**Theorem 4: limits of pointwise rates.** Fix a finite readout width satisfying the [capacity condition](paper/chain.tex) $`C_{\ell-2}\gt \eta`$. For any prescribed $`f(t)\to\infty`$, one can choose a single nearest-neighbor chain, depending on $`f`$, with $`\inf_j J_j\gt 0`$ and pointwise relaxation of every fixed prefix, such that along sparse times $`t_k\to\infty`$,

```math
\frac{R_\eta(t_k)+D_\eta(t_k;\ell)}{f(t_k)}\longrightarrow0.
```

Thus pointwise divergence for each chain is compatible with the absence of a common pointwise growth rate. [Construction](paper/counterexample.tex)

<a id="joint"></a>

**Corollary 1: information-assisted control.** Suppose a finite message preserves the mean state on the accessible region and satisfies $`I(R{:}Y)\le B_0\lt \beta\eta\mathcal W_{\ast}`$. The divergence and lower bounds in Theorems 2 and 3 persist even when the message selects both the preprocessing and the final unitary. For circuits, the information budget must cover at least the entire backward cone. The threshold is a necessary condition for evading these bounds. [Proof](paper/bounds.tex)

## Reproduction and research materials

[Instructions](REPRODUCE.md) · [Independent calculation](src/checks.py) · [Numerical residuals](data/checks.txt) · [Related work](paper/context.tex) · [BibTeX](paper/references.bib)

The derivations, writing and verification code were prepared with AI assistance. The manuscript has not undergone independent peer review.
