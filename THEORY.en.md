# Why can local work vanish while global ergotropy is conserved?

[Project overview](README.en.md) · [中文](THEORY.md) · [Models and data](MODELS.en.md) · [Reproduction](REPRODUCE.md)

Manuscript: [Conserved Global Ergotropy and Diverging Costs of Local Work Recovery](paper/main.pdf) · [LaTeX](paper/main.tex)

[Core relaxation](#relaxation) · [Eventual passivity](#passivity) · [Order of limits](#limits) · [Range and depth](#costs) · [Lower bounds](#bounds) · [Uniform chain](#chain) · [Sparse returns](#counterexample)

[Information bound](#joint) · [Trichotomy](#response) · [One qubit](#qubit) · [Exact coefficients](#coefficients) · [Late-time records](#late-records) · [Near-full and exact recovery](#recovery)

In the 256-site [uniform XX chain](MODELS.en.md#chain), the first three sites initially yield 75% of the global benchmark. At $`t=20`$, the first 32 sites yield no work and recovering half takes at least 39 sites. Yet every occupation string has the same probability at every sampling time. For a fixed prefix, the work depends on the area spanned by two coherent modes inside it. [Time series](data/radii.csv)

<a id="global"></a>

## What is conserved globally?

In [§1](paper/main.tex), storage ends and interactions are switched off before a cyclic unitary acts on one copy of a state $`M`$. For the bare Hamiltonian $`H`$, the minimum final energy $`P`$ and the ergotropy are

```math
P(M)=\min_{K=V^\dagger H V}\operatorname{Tr}(KM),\qquad
\mathcal W(M)=\operatorname{Tr}(HM)-P(M).
```

Pair the eigenvalues of the state in descending order with energies in ascending order to obtain $`P(M)`$. A state with $`\mathcal W(M)=0`$ is passive. Work here is a mean decrease in bare energy. Preparation, measurement, erasure, switching and control costs are accounted for separately. Extraction uses only the sites present at readout, without a reset, an extra copy or additional waiting. Logarithms are natural; the qubit gap and $`\hbar`$ are one.

**Whole box versus prefix.** Write $`\mathcal W^{[L]}(t)`$ for the ergotropy of an entire box of $`L`$ sites and $`\mathcal W_m(t)`$ for that of the first $`m`$ sites of the half-chain. Bare-energy-preserving unitary storage preserves the mean energy and the spectrum of the whole box. Thus $`\mathcal W^{[L]}(t)=\mathcal W^{[L]}(0)`$ at every time in every box containing the initial perturbation. This requires neither relaxation nor any extra locality assumption. On the thermal background below, one can ignore added sites, while the initial work is bounded by the core relative entropy divided by the inverse temperature. Hence

```math
\mathcal W_{\rm global}(t)=\lim_{L\to\infty}\mathcal W^{[L]}(t)
=\sup_m\mathcal W_m(0)=:\mathcal W_{\ast}.
```

Assume $`\mathcal W_{\ast}\gt0`$. The isolated core itself may still be passive. For local states, take the thermodynamic limit at fixed time and fixed region first. All long-time statements below refer to the resulting half-chain.

<a id="relaxation"></a>

## Theorem 1: Why does testing the initial core suffice for every fixed region?

[Section 2](paper/dynamics.tex) considers a qubit half-chain with bare Hamiltonian $`H_0=\sum_j n_j`$, where $`n_j`$ counts excitations. The thermal product state $`\omega`$ on the first $`m`$ sites is $`\Omega_m=\operatorname{diag}(1-q,q)^{\otimes m}`$, with $`0\lt q\lt1/2`$ and $`\beta=\log[(1-q)/q]`$. Initially the state is $`\rho_C\otimes\Omega_{C^c}`$, where the finite prefix $`C`$ contains the **entire initial perturbation** and $`[\rho_C,H_C]=0`$. Storage is fixed, autonomous and energy preserving. Assume the limiting dynamics $`\alpha_t`$ is a number-covariant group of automorphisms that preserves the thermal background and induces a strongly continuous unitary group $`U_t`$ on the thermal Hilbert space.

Let $`E_m`$ average the exterior in its thermal state. In the thermal inner product $`\langle A,B\rangle_\omega=\omega(A^\dagger B)`$, this is the orthogonal projection onto the finite-dimensional space of local operators. Write the perturbation relative to the background as

```math
x=\Omega_C^{-1}\rho_C-I,\qquad X_m(t)=E_m U_t x,\qquad
\rho_m(t)=\Omega_m(I+X_m(t)).
```

The following three conditions are equivalent as $`t\to\infty`$:

1. The **joint state** of the initial core converges to $`\Omega_C`$ in trace norm.
2. The single normalized return amplitude $`g(t)=\langle x,U_t x\rangle_\omega/\lVert x\rVert_{2,\omega}^2`$ tends to zero.
3. The joint state $`\rho_m(t)`$ of every fixed prefix converges to $`\Omega_m`$ in trace norm.

**Key step.** The numerator of the return amplitude is the deviation of the core observable $`x`$ from its thermal mean. Autonomy makes $`\langle U_s x,U_t x\rangle_\omega`$ depend only on $`t-s`$. If the return decays, so does the overlap with every finite linear combination of time translates of $`x`$. Pass to their closed span; its orthogonal complement contributes zero. Thus $`U_t x`$ converges weakly to zero. A finite-rank projection turns this into norm convergence, giving $`X_m(t)\to0`$. A single site's temperature generally does not test the whole core.

<a id="passivity"></a>

### Every fixed prefix eventually becomes exactly passive

Relative entropy $`D`$ gives a continuous bound on each prefix. It will also enter the growth estimates:

```math
0\le\beta\mathcal W_m(t)\le D(\rho_m(t)\Vert\Omega_m)
\le\log\!\left(1+\lVert X_m(t)\rVert_{2,\omega}^2\right).
```

Pointwise relaxation gives more: for each fixed $`m`$ there is a finite $`t_m`$ such that **single-copy ergotropy without feedback is exactly zero** for all $`t\ge t_m`$. The perturbation is neutral, $`[X_m(t),H_m]=0`$. Put $`\varepsilon=\lVert X_m(t)\rVert_\infty`$. The eigenvalues in energy shell $`k`$ lie in $`q^k(1-q)^{m-k}[1-\varepsilon,1+\varepsilon]`$. In fixed dimension $`\varepsilon\to0`$, so eventually

```math
\varepsilon\lt1-2q\quad\Longrightarrow\quad
(1-q)(1-\varepsilon)\gt q(1+\varepsilon).
```

The smallest population in each lower shell then strictly exceeds the largest in the next shell. The shells are already passively ordered, and rearranging populations within a shell cannot change the energy. Any fixed finite region lies in a fixed prefix: extend its operations by the identity elsewhere. It too becomes passive, with an onset time that can depend on the region.

**Time-density version.** Require only that, for each fixed tolerance, the fraction of exceptional times in $`[0,T]`$ tend to zero. The three conditions remain equivalent and now hold precisely when the source $`x`$ has an atomless spectral probability measure $`\mu`$: $`g`$ is its Fourier transform, and the time average of $`\lvert g\rvert^2`$ tends to the sum of squared atomic masses. For each fixed prefix, exact passivity is then guaranteed on a set of times of density one. Arbitrarily late exceptions are possible.

<a id="limits"></a>

### Lemma 1: Which limit comes first?

[Lemma 1](paper/dynamics.tex) adds an assumption not needed for whole-box conservation: $`\alpha_t`$ acts by number-covariant automorphisms of the quasi-local spin algebra (the operator-norm closure of local observables). At each fixed $`t`$ this gives $`\sup_m\mathcal W_m(t)=\mathcal W_{\ast}`$; with pointwise relaxation, expanding the prefix first and taking the long-time limit first give, respectively,

```math
\lim_{t\to\infty}\lim_{m\to\infty}\mathcal W_m(t)=\mathcal W_{\ast},\qquad
\lim_{m\to\infty}\lim_{t\to\infty}\mathcal W_m(t)=0.
```

<a id="costs"></a>

## How much range and circuit depth does a fixed fraction require?

Fix $`0\lt\eta\lt1`$ and target $`\eta\mathcal W_{\ast}`$. Both tasks initially exclude feedback. An unattainable target has infinite cost.

- **Range** $`R_\eta(t)=\min\{m:\mathcal W_m(t)\ge\eta\mathcal W_{\ast}\}`$. Any unitary on the prefix is allowed.
- **Depth** $`D_\eta(t;\ell)`$. An arbitrary final unitary acts only on the first $`\ell`$ sites, with $`\ell`$ fixed. Depth counts the minimum number of preceding layers of disjoint nearest-neighbor two-qubit gates, each conserving the pair's energy.

Let $`U`$ be the preprocessing and $`V`$ the last operation. Replacing $`VU`$ by $`U^\dagger VU`$ leaves the work unchanged because the appended inverse preserves energy. The resulting operation is supported in the backward cone, which grows by at most one site to the right per layer. Thus [Theorem 1](paper/dynamics.tex) gives

```math
R_\eta(t)\longrightarrow\infty,\qquad
D_\eta(t;\ell)\ge [R_\eta(t)-\ell]_+\longrightarrow\infty,
\qquad [a]_+=\max(0,a).
```

Every fixed prefix eventually falls below target, so the shortest successful prefix must grow past it. The cone gives a lower bound on depth only. Under relaxation in time density both costs diverge in time density. In the finite chain above, at $`t=20`$ a four-site readout needs at least $`39-4=35`$ layers to recover half; [77 serial gates](data/decoder.csv) recover 57.94%.

<a id="bounds"></a>

## Theorem 2: What growth follows without a relaxation rate?

[Section 3](paper/bounds.tex) measures time in a fixed unit. Let $`h(q)=-q\log q-(1-q)\log(1-q)`$. Assuming only **pointwise** core relaxation as in Theorem 1, the following bounds hold in time density for every $`0\lt v\lt1/[2h(q)]`$ and some $`c_{\ast}\gt0`$:

```math
R_\eta(t)\ge v\log\log t,\qquad
D_\eta(t;\ell)\ge c_{\ast}\sqrt{\frac{\log t}{\log\log t}}.
```

More precisely, in $`[T,2T]`$ the total length of times with $`R_\eta(t)\le v\log\log T`$ is at most $`T^{o(1)}`$. If $`d_T^2\log(2+d_T)=o(\log T)`$, the same length bound holds for $`D_\eta(t;\ell)\le d_T`$. At the larger scale $`d_T=c\sqrt{\log T/\log\log T}`$ with sufficiently small $`c\gt0`$, the exceptional length is $`O(T^{1/2})`$.

**Two counting arguments.** Normalized perturbations at well-separated times are nearly orthogonal, so one fixed test direction can have a large overlap at only a bounded number of such times.

- For range, the neutral operator space on typical thermal shells has dimension at most $`(m+1)\exp[2m(h(q)+e_a)]`$, where shrinking the shell width $`a\downarrow0`$ makes $`e_a\to0`$. Covering the unit ball at fixed accuracy bounds the duration of success.
- For depth, count circuits distinguishable at fixed accuracy in the backward cone. There are $`O_\ell((1+d)^2)`$ gate positions and the covering number is at most $`\exp[C(1+d)^2\log(2+d)]`$. This yields a stronger depth bound than the cone alone.

**Independent spectral hypothesis.** Suppose the lower local dimension satisfies, $`\mu`$-almost everywhere,

```math
\liminf_{a\downarrow0}\frac{\log\mu([E-a,E+a])}{\log a}\ge\delta\gt0,
```

Then for each $`0\lt v\lt\delta/[2h(q)]`$, both costs are at least $`v\log t`$ in time density. This follows from control of the spectral mass of short intervals without assuming pointwise decay.

<a id="chain"></a>

### Uniform XX half-chain: the range can grow linearly

[Section 4, Proposition 1](paper/chain.tex) uses $`q=1/4`$, coherence strength $`s=2/3`$ and unit hopping. The benchmark is $`1/24`$. At fixed prefix length, the area spanned by the two restricted modes determines the work. The half-line equation gives $`R_{1/2}(t)/t\to1.9676364\ldots`$. For a four-site readout, the backward cone gives the lower bound. Two sweeps of nearest-neighbor rotations bring the modes back to the first two sites, giving the constructive upper bound:

```math
[R_{1/2}(t)-4]_+\le D_{1/2}(t;4)\le 2\max\{4,R_{2/3}(t)\}.
```

Half recovery has finite depth at every finite time. Both ranges grow linearly, so $`D_{1/2}(t;4)=\Theta(t)`$. This determines the growth order, not the slope of the depth. [Single-chain derivation and speeds](MODELS.en.md#chain) · [Four-site construction](MODELS.en.md#depth) · [A different speed for two arms](MODELS.en.md#front)

[![Left: work fractions on fixed prefixes. Right: the 256-site half-work range and the theoretical half-line slope.](figures/recovery.png)](figures/recovery.pdf)

<a id="counterexample"></a>

### Theorem 3: Sparse returns rule out a common pointwise rate

Fix $`\eta`$ and a finite $`\ell`$ with a strict [readout capacity margin](MODELS.en.md#chain) $`C_{\ell-2}\gt\eta`$. For **each prescribed** $`f(t)\to\infty`$, [§5](paper/counterexample.tex) constructs **one fixed** nearest-neighbor XX chain with $`\inf_j J_j\gt0`$. Every fixed prefix relaxes pointwise, yet along a sparse sequence $`t_k\to\infty`$,

```math
\frac{R_\eta(t_k)+D_\eta(t_k;\ell)}{f(t_k)}\longrightarrow0.
```

The construction preserves Fourier decay of the spectral measure while making the propagation phase close to a simpler cubic phase at selected times. Both modes can then be approximated on a shorter prefix and returned to the readout by nearest-neighbor energy-preserving rotations. A comparison of weighted polynomial norms keeps every hopping amplitude bounded away from zero. In the same chain, $`\log R_\eta/\log t`$ and $`\log D_\eta/\log t`$ can both tend to 1 in time density. Pointwise divergence, bounds at most times and slow growth at sparse times are compatible.

<a id="joint"></a>

## Corollary 1: Can information replace a larger control region?

If the information budget stays a fixed positive amount below threshold, range and depth still diverge even when the message selects the entire protocol.

<a id="balance"></a>

### Relative-entropy balance for total work

On a region $`R`$, a finite message $`Y`$ gives conditional states $`M_y`$ with mean $`\rho_R`$. The message-dependent unitary outputs are $`M'_y`$. Set $`\tau_R=e^{-\beta H_R}/Z_R`$ with $`\beta\gt0`$. Using $`D(M\Vert\tau_R)=\beta\operatorname{Tr}(H_R M)-S(M)+\log Z_R`$ and unitary entropy preservation, [§1](paper/main.tex) gives

```math
\beta\overline W=D(\rho_R\Vert\tau_R)+I(R{:}Y)-\sum_y p_y D(M'_y\Vert\tau_R).
```

The last term is the mean remaining excess free energy times $`\beta`$. If the message comes solely from measuring the exterior $`F`$, data processing gives $`I(R{:}Y)\le I(R{:}F)`$. A separately retained preparation record can carry more information. Mutual information is in nats.

### How much information does an absolute target require?

[Section 3, Corollary 1](paper/bounds.tex) allows the message to select both the preprocessing and the final unitary. It leaves the mean state unchanged and satisfies $`I(R{:}Y)\le B_0\lt\beta\eta\mathcal W_{\ast}`$. For depth $`d`$, charge the budget on **one common region covering the backward cones of all message branches**, for instance the first $`\ell+d`$ sites. Success requires

```math
D(\rho_R\Vert\Omega_R)\ge\beta\eta\mathcal W_{\ast}-B_0\gt0.
```

The cost divergence in Theorem 1 and range bounds in Theorem 2 therefore persist. For the stronger depth bound, compare the readout states $`s_y,b_y`$ from the same preprocessing applied to the conditional and mean inputs. Data processing gives $`\sum_y p_y D(s_y\Vert b_y)\le B_0`$. If all $`b_y`$ were sufficiently close to the full-rank thermal state, the target would be out of reach. At least one blind preprocessing must leave a detectable deviation, so the circuit covering argument still applies. Reaching the information threshold is necessary, but by itself does not ensure success.

The balance concerns **total work**. Even the optimal blind output may retain free energy, so the **gain over that optimum** is not generally bounded by $`I(R{:}Y)/\beta`$. [Two-qubit comparison](MODELS.en.md#joint-gain)

<a id="response"></a>

## Theorem 4: Three small-budget responses for a fixed record (track A)

[Section 6](paper/information.tex) fixes a finite-dimensional system $`S`$, Hamiltonian $`H`$, finite record $`X`$, positive prior $`p_x`$ and branch states $`\rho_x`$. Their mean is $`\sigma=\sum_x p_x\rho_x`$. Optimize only the classical stochastic encoding $`X\to Y`$, keeping the measurement fixed. Write $`q_y=\Pr(Y=y)`$, $`\pi_x^y=\Pr(X=x\mid Y=y)`$ and $`M_y=\sum_x\pi_x^y\rho_x`$. Posteriors must reproduce the label prior $`\sum_y q_y\pi^y=p`$, giving the encoder $`\Pr(Y=y\mid X=x)=q_y\pi_x^y/p_x`$. Matching only the mean state need not suffice. The budget measures system–message mutual information, not message length or $`I(X{:}Y)`$.

```math
I_Y=I(S{:}Y)=\sum_y q_yD(M_y\Vert\sigma),\qquad
G_Y=\sum_y q_y\mathcal W(M_y)-\mathcal W(\sigma).
```

Let $`\mathcal V(B)=\sup_{I_Y\le B}G_Y`$ and let $`\mathcal K(M)`$ be the set of minimizers in $`P(M)`$, each a final-energy observable $`K=V^\dagger HV`$. Call the elements of $`\mathcal K(\sigma)`$ blind optima. Exactly one row applies; the last two describe $`B\downarrow0`$.

| Criterion on the original branches | Optimal gain |
|---|---|
| All branches share an optimal operation. | Zero at every budget |
| No common optimum exists, but on each branch all blind optima give the same final energy. | $`CB+o(B)`$, $`0\lt C\lt\infty`$ |
| On some branch two blind optima give different final energies. | $`r_{\ast}\sqrt{2B}+O(B)`$, $`r_{\ast}\gt0`$ |

**How much value does a given report retain?** Its gain over blind extraction is positive precisely when no single operation is optimal for all positive-probability message states. The loss relative to the full record is

```math
G_X-G_Y=\sum_y q_y\min_{K=V^\dagger HV}\sum_x\pi_x^y
\left[\operatorname{Tr}(K\rho_x)-P(\rho_x)\right].
```

The bracket is nonnegative. A message pools branches losslessly precisely when **one and the same** operation is optimal for all its positive-weight branches. Pairwise intersections do not suffice. Different messages may use different operations. [Five-qubit feedback](MODELS.en.md#five)

<a id="qubit"></a>

### Why does a weak signal yield a square-root gain?

A qubit of gap $`\varepsilon`$ starts in its ground or excited state with equal probability. The environment stores the preparation label. Without a message, both a flip and the identity give zero work. Two equiprobable messages update the excitation probability to $`1/2+\delta`$ and $`1/2-\delta`$, with $`0\lt\delta\lt1/2`$.

| Message | Conditional excitation probability (δ = 0.01) | Optimal action | Conditional mean work (gap units) |
|---|---:|---|---:|
| Plus | 51% | Flip | 0.02 |
| Minus | 49% | Do nothing | 0 |

Flipping only in the first case yields **0.01 gap units** on average. With $`h`$ the binary entropy in nats,

```math
G=\varepsilon\delta,\qquad B=\log 2-h(1/2+\delta)=2\delta^2+O(\delta^4).
```

Hence $`G\sim\varepsilon\sqrt{B/2}`$. The weak signal distinguishes two operations tied on the mean state. Work changes at first order in the posterior displacement, while information costs enter at second order.

<a id="coefficients"></a>

### Where do the two nonzero coefficients come from?

Choose any $`K_0\in\mathcal K(\sigma)`$. For each posterior, first select among the blind optima, then allow arbitrary operations. The second improvement $`\min_{K\in\mathcal K(\sigma)}\operatorname{Tr}(KM)-P(M)`$ is bounded by a constant times $`D(M\Vert\sigma)`$. One can first sort within tied eigenvalue blocks of the mean state; mixing distinct blocks contributes only a second-order correction.

**Linear case.** Selection gives no gain. The exact slope is

```math
C=\sup_{M\in\operatorname{conv}\{\rho_x\},\ M\ne\sigma}
\frac{\operatorname{Tr}(K_0 M)-P(M)}{D(M\Vert\sigma)}.
```

The supremum runs over the entire attainable posterior hull. For any such $`M`$, give a posterior $`\pi`$ realizing it a small probability $`a`$ and use $`(p-a\pi)/(1-a)`$ for the other posterior. This preserves the prior and costs $`aD(M\Vert\sigma)+O(a^2)`$. Rare reports far from the mean can therefore determine the slope.

**Square-root case.** Let $`T`$ be the real span of $`\rho_x-\sigma`$. On the support of the mean state, use the relative-entropy metric $`g(A,B)=\operatorname{Tr}(A\,\mathrm d\log_\sigma[B])`$. Define $`b_K\in T`$ by $`g(b_K,A)=-\operatorname{Tr}(KA)`$. The leading term is determined by the radius of the smallest enclosing ball:

```math
r_{\ast}=\min_{b\in T}\max_{K\in\mathcal K(\sigma)}\lVert b_K-b\rVert_g.
```

The center is a convex combination of contact points. Use these weights for posteriors obtained by displacing $`\sigma`$ a distance $`u`$ along the directions from the center to the contact points. The displacements have zero mean, the selection gain is $`u r_{\ast}`$ and the cost is $`u^2/2+O(u^3)`$. Positive priors allow the displacements to be lifted to feasible label posteriors. The coefficient of $`\sqrt B`$ is therefore $`\sqrt2\,r_{\ast}`$. [Coefficients, bounds and attainability](paper/information.tex)

[![Left: the optimal operation changes at the mean axial polarization. Right: two readouts of the same qutrit channel.](figures/feedback.png)](figures/feedback.pdf)

In the [qutrit model](MODELS.en.md#readout) both full records yield a gain of $`2/17`$. At $`10^{-6}`$ nat the equiprobable axial encoding in the figure yields about **210.6 times** the optimum transverse gain. The [feasible reports at 121 budgets](data/reports.csv) and [separately optimized readouts at five budgets](MODELS.en.md#optima) use different numerators.

<a id="late-records"></a>

### Corollary 2: Only two responses remain on a fixed prefix at late times

Under pointwise relaxation in Theorem 1, fix a prefix $`S`$ of length $`m`$. At sufficiently late times $`\lVert X_m(t)\rVert_\infty\le(1-2q)/2`$ and the [minimum population gap between adjacent shells](#passivity) is at least $`a_m`$. Blind optimal unitaries can rotate only within shells. Thus the unique minimizing **observable** is $`H_m`$: $`\mathcal K(\rho_m(t))=\{H_m\}`$. For every finite classical report preserving the mean $`\sigma=\rho_m(t)`$, [§6, Corollary 2](paper/information.tex) gives

```math
0\le G_Y\le\frac{I(S{:}Y)}{2a_m},\qquad a_m=\frac{(1-2q)q^{m-1}}{2}.
```

Since $`\sigma+a_m H_m`$ remains passively ordered, applying Cauchy–Schwarz and completing the square for each posterior $`M`$ gives $`\mathcal W(M)\le\lVert M-\sigma\rVert_{\rm HS}^2/(2a_m)`$. The difference is traceless, so its positive and negative parts have equal trace norm. Together with Pinsker's inequality this yields $`\lVert M-\sigma\rVert_{\rm HS}^2\le\lVert M-\sigma\rVert_1^2/2\le D(M\Vert\sigma)`$. Average over the posteriors to obtain the bound.

The **bound** holds uniformly over all sufficiently late times and all records at fixed $`m`$. The coefficient $`1/(2a_m)`$ grows with prefix length. The **leading-order classification** fixes such a time $`t`$ and a finite record before taking $`B\downarrow0`$. Theorem 4 then permits only zero gain at all budgets or a linear leading term. The expansion need not be uniform in time and is not a joint limit.

<a id="recovery"></a>

## Additional result: Why do near-full and exact recovery differ by two powers?

**Learning whether a rotation occurred recovers almost all the lost work. Exact recovery also requires its direction.** Here $`t`$ denotes a rotation amplitude and the preparation varies with it. Theorem 4 instead fixes the preparation and sends only the information budget to zero.

Let $`Z=0,+1,-1`$ with probabilities $`1-p,p/2,p/2`$, where $`0\lt p\lt1`$ is fixed. The environment records $`Z`$ and the rotation angle is $`tZ`$. Write $`L(t)`$ for the work $`G_Z`$ lost by forgetting the full record and $`I_\eta(t)`$ for the least system–message mutual information that recovers at least $`\eta L(t)`$. For the spin-$`n/2`$ model below, fix $`n\ge4`$ and take $`t\downarrow0`$:

| Recovery target | Minimum mutual information |
|---|---|
| Any fixed $`0\lt\eta\lt1`$, including 50%, 90%, 99% and 99.999% | $`I_\eta(t)=\Theta(t^4)`$ |
| Exactly 100% | $`I_1(t)=I(S{:}Z)=\Theta(t^2)`$ |

Thus $`I_1(t)/I_{0.99}(t)=\Theta(t^{-2})`$. The first row holds for a fixed fraction. If the target approaches 100% with the perturbation, its rate of approach also matters.

### Preparation and proof sketch

The ground space has dimension two. The excited shell has unit gap and carries spin $`n/2`$. Let $`f_j`$ be the normalized symmetric basis vector with $`j`$ excitations, and let $`R_\theta`$ be a real planar rotation through $`\theta/2`$. Set $`\psi_\theta=R_\theta^{\otimes n}f_0`$, $`\phi_\theta=R_\theta^{\otimes n}f_n`$ and $`c=1/(2n+3)`$. The conditional state is

```math
\rho_\theta=\tfrac{c}{2} I_2\oplus c\left(2I_{n+1}+\psi_\theta\psi_\theta^\dagger-\phi_\theta\phi_\theta^\dagger\right).
```

**Exact recovery.** Spectral sorting sends a two-dimensional subspace of the excited shell to the ground space. An optimal plane for angle $`\theta`$ must contain $`\psi_\theta`$ and be orthogonal to $`\phi_\theta`$. For distinct small angles, $`\lvert\langle\psi_\theta,\phi_{\theta'}\rangle\rvert=\lvert\sin((\theta-\theta')/2)\rvert^n\gt0`$. No two branches can share a message. Exact recovery therefore requires the full label and costs $`I(S{:}Z)`$.

**Near-full recovery.** Put $`x=\sin^2(t/2)`$ and $`N=\binom{n}{2}`$. Each posterior is determined by $`m=\mathbb E[Z\mid Y]`$ and $`r=\mathbb E[Z^2\mid Y]`$. The odd and even components of the posterior state relative to the mean carry coefficients $`m`$ and $`r-p`$, in matrix directions of sizes $`\Theta(\sqrt{x})`$ and $`\Theta(x)`$, respectively. The states stay uniformly full rank. The quadratic expansion of relative entropy gives

```math
I(S{:}Y)\asymp x\,\mathbb E[m^2]+x^2\,\mathbb E[(r-p)^2].
```

The report $`Y=Z^2`$ has $`m=0`$ and costs $`\Theta(x^2)`$. For the nonzero rotations the plane spanned by $`\psi_t,\psi_{-t}`$ leaves only $`O(x^{n-1})`$ residual loss. In comparison, $`L(t)\sim cNp(1-p)x^2`$, so this report attains every fixed fraction below one for sufficiently small angles.

**Lower bound.** A cost of $`o(x^2)`$ forces the posterior $`(m,r)`$ to converge in probability to the prior $`(0,p)`$. Near this prior, the first three coordinates of $`\psi_{tZ}`$ expand to leading orders as $`1-nxZ^2/2`$, $`\sqrt{nx}Z`$ and $`\sqrt N x Z^2`$. The leading projection loss on the optimal plane is

```math
cN x^2\min_{a,b}\mathbb E[(Z^2-a-bZ)^2\mid Y].
```

This is the least squared error in predicting the third coordinate from the first two, with the corresponding scale factor. Higher coordinates and the projection of $`\phi_{tZ}`$ contribute at higher orders. The minimum mean squared error equals $`p(1-p)`$ at the prior and varies continuously nearby. The loss is nonnegative on the remaining posteriors. Such a report cannot remove a fixed positive fraction of the loss. Together with the upper bound and $`x\sim t^2/4`$, this gives the two scales.

## Discussion and reproduction

[Section 7](paper/context.tex) gives local irreversibility an operational meaning: the global resource persists, yet unitary control within any fixed region eventually yields no work. Open questions include how transport sets the range and when local circuits can match the range bound. For background on ergotropy and measurement-based feedback see [Allahverdyan et al. (2004) and Francica et al. (2017)](paper/references.bib). [Reproduction](REPRODUCE.md) · [Independent calculation](src/checks.py) · [Numerical residuals](data/checks.txt)
