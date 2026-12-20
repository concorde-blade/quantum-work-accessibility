# Access to quantum work: information, spatial range and circuit depth

[中文](README.md) · [Manuscript and proofs (12 pages)](paper/main.pdf) · [LaTeX](paper/main.tex) · [References](paper/references.bib) · [Reproduction](REPRODUCE.md)

**Why can the work available in a fixed region vanish while global ergotropy is conserved?** Conservation fixes the global energy and spectrum. Local extraction also depends on whether a controller can identify an appropriate operation and reach the degrees of freedom on which it acts. We quantify the gain from a compressed environmental record and the spatial and circuit resources needed to recover a fixed fraction of the global work.

| Question | Result | Proof |
|---|---|---|
| What is the value of a small information budget? | For a fixed finite record, the optimal gain is identically zero, linear or proportional to the square root of the budget. | [Theorem 1](paper/information.tex) |
| Where is work accessible after the initial core relaxes? | Under the autonomous dynamics below, every fixed prefix loses its recoverable fraction. The required range and depth both diverge. | [Theorem 2](paper/dynamics.tex) |
| How fast must control costs grow? | Quantitative bounds hold in time density. No divergent pointwise rate applies to the entire class of chains. | [Theorem 3](paper/bounds.tex) · [Theorem 4](paper/counterexample.tex) |

## Work extraction and relative entropy

After storage ends and interactions are switched off, the ergotropy of one copy is the largest mean decrease in bare energy achievable by a cyclic unitary:

$$
\mathcal W(\rho)=\operatorname{Tr}(H\rho)-\min_U\operatorname{Tr}(HU\rho U^\dagger).
$$

Preparation, measurement, control, erasure and switching costs are accounted for separately. Suppose a message $Y$ induces conditional states with $\sum_y p_y\rho_{R|y}=\rho_R$. Let $\rho'_{R|y}$ denote the output of the unitary selected by message $y$. For $\beta>0$ and $\tau_R=e^{-\beta H_R}/Z_R$, the mean work obeys

$$
\beta\overline W=D(\rho_R\Vert\tau_R)+I(R{:}Y)-\sum_y p_yD(\rho'_{R|y}\Vert\tau_R).
$$

Here $D$ is quantum relative entropy and information is measured in nats. The last term is $\beta$ times the mean excess free energy remaining after control. Two messages with equal mutual information can therefore yield different amounts of work. The identity gives **total work**; the gain from a message is measured relative to the best operation without it. [Derivation](paper/main.tex)

## 1. Optimal response for a fixed environmental record

Fix a finite-dimensional system $S$, Hamiltonian $H$ and finite classical record $X$ with positive priors $p_x$ and mean state $\sigma=\sum_x p_x\rho_x$. We optimize only the stochastic classical encoding of $X$ into a finite message $Y$, keeping the measurement fixed. With $\rho_y$ the conditional state, define

$$
G_Y=\sum_y p_y\mathcal W(\rho_y)-\mathcal W(\sigma),\qquad
\mathcal V(B)=\sup_{X\to Y:\ I(S{:}Y)\le B}G_Y.
$$

**Theorem 1.** Call a unitary that minimizes the final energy of $\sigma$ a blind optimum. Exactly one of the following cases holds:

| Criterion on the original branches | Optimal gain |
|---|---|
| All branches share an optimal unitary. | Zero at every budget |
| There is no common optimum, but on each branch all blind optima give the same final energy. | $CB+o(B)$ with $0<C<\infty$ |
| On some branch two blind optima give different final energies. | $r_*\sqrt{2B}+O(B)$ with $r_*>0$ |

The last two rows describe $B\downarrow0$. In the square-root case, a small conditional displacement separates the final energies of otherwise equivalent operations at first order, while its information cost is second order. [Coefficients and proof](paper/information.tex)

![Left: two readouts of one qutrit channel. Right: recoverable work on fixed prefixes of a uniform XX chain.](figures/evidence.png)

**Left panel: two readouts of one channel.** In the qutrit example, the reduced channel, branch spectra and full-record gain $2/17$ coincide. At $10^{-6}$ nat, a feasible axial encoding (solid) yields about **210.6 times** the optimal transverse gain (dashed). Both gains tend to zero with the budget. [Posteriors at 121 budgets](data/reports.csv)

## 2. Core relaxation and spatial access

Consider a half-chain of equal-gap qubits with a thermal product background of excitation probability $0<q<1/2$. Initially a finite core $C$ contains the entire perturbation, $[\rho_C,H_C]=0$, and the exterior is thermal and independent of the core. Storage is autonomous, conserves bare energy and preserves the background. Take the thermodynamic limit at fixed time and fixed region before the long-time limit.

**Theorem 2.** Suppose the thermodynamic limit of the initial global ergotropy is $\mathcal W_*>0$. If the joint state of the entire initial core converges in trace norm to its thermal state as $t\to\infty$, every fixed prefix does too. For any fixed prefix length $m$, target fraction $0<\eta<1$ and terminal readout width $\ell<\infty$,

$$
\frac{\mathcal W_m(t)}{\mathcal W_*}\longrightarrow0,\qquad
R_\eta(t)\longrightarrow\infty,\qquad D_\eta(t;\ell)\longrightarrow\infty.
$$

$R_\eta$ is the shortest prefix that yields $\eta\mathcal W_*$. When the final unitary acts only on the first $\ell$ sites, $D_\eta$ is the minimum preprocessing depth. Each layer consists of disjoint nearest-neighbor two-qubit gates conserving the pair’s bare energy. The baseline allows no feedback. The backward cone gives $D_\eta\ge\max(0,R_\eta-\ell)$. [Dynamics and proof](paper/dynamics.tex)

**Right panel: uniform XX chain.** At $q=1/4$ and coherence strength $s=2/3$, the full instantaneous occupation distribution stays unchanged. Local work depends on how much of two coherent modes lies in the controlled region. For this preparation, $R_{1/2}(t)/t\to1.9676364\ldots$. The plot uses 256 sites; the limiting speed follows from the half-chain equation. [Model](paper/chain.tex) · [Prefix work](data/prefix.csv) · [Ranges](data/radii.csv) · [Speeds](data/speeds.csv)

## 3. Lower bounds on control costs and sparse returns

**Theorem 3: bounds in time density.** Under the pointwise relaxation assumption in Theorem 2, with no prescribed decay rate,

$$
R_\eta(t)\gtrsim\log\log t,\qquad D_\eta(t;\ell)\gtrsim\sqrt{\frac{\log t}{\log\log t}}.
$$

For suitable positive constants, the fraction of each window $[T,2T]$ violating either bound tends to zero. An independent spectral condition gives a stronger result: if the spectral measure of the initial perturbation has lower local dimension at least $\delta>0$ almost everywhere, both costs exceed $v\log t$ in time density for every $0<v<\delta/[2h(q)]$, where $h(q)=-q\log q-(1-q)\log(1-q)$. [Bounds and proof](paper/bounds.tex)

**Theorem 4: limits of pointwise rates.** Fix a finite readout width satisfying the [capacity condition](paper/chain.tex) $C_{\ell-2}>\eta$. For any prescribed $f(t)\to\infty$, one can choose a single nearest-neighbor chain, depending on $f$, with $\inf_j J_j>0$ and pointwise relaxation of every fixed prefix, such that along sparse times $t_k\to\infty$,

$$
\frac{R_\eta(t_k)+D_\eta(t_k;\ell)}{f(t_k)}\longrightarrow0.
$$

Thus pointwise divergence for each chain is compatible with the absence of a common pointwise growth rate. [Construction](paper/counterexample.tex)

**Corollary 1: information-assisted control.** Suppose a finite message preserves the mean state on the accessible region and satisfies $I(R{:}Y)\le B_0<\beta\eta\mathcal W_*$. The divergence and lower bounds in Theorems 2 and 3 persist even when the message selects both the preprocessing and the final unitary. For circuits, the information budget must cover at least the entire backward cone. The threshold is a necessary condition for evading these bounds. [Proof](paper/bounds.tex)

## Reproduction and research materials

[Instructions](REPRODUCE.md) · [Independent calculation](src/checks.py) · [Numerical residuals](data/checks.txt) · [Related work](paper/context.tex) · [BibTeX](paper/references.bib)

The derivations, writing and verification code were prepared with AI assistance. The manuscript has not undergone independent peer review.
