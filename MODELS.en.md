# Access to quantum work: models, analytical results, and numerical verification

[Project overview](README.en.md) · [中文](MODELS.md) · [Theory](THEORY.en.md) · [Manuscript](paper/main.pdf) · [Model comparison](#overview) · [Reproduction index](#checks)

**Ergotropy and feedback gain.** Once storage ends and the interactions are switched off, the single-copy ergotropy of a region is the largest decrease in mean bare energy attainable by a unitary acting only on that region. Feedback gain is the difference between the mean work obtained by optimizing the unitary separately for each message and the no-message optimum on the same region. Both quantities exclude the costs of preparation, measurement, record erasure, and control.

**Recovery range and speed.** Without feedback, the recovery range is the minimum prefix length for which some unitary on the accessible region extracts at least a prescribed fraction of the global ergotropy. For a target of one half, the long-time limit of this length divided by storage time defines the half-work speed. The single-chain prefix starts at the boundary. In the two-arm model the source is always accessible, and the length counts sites per arm. Each model has its own global benchmark.

| Comparison | Model and control region | Main result |
|---|---|---|
| Thermal occupation distribution at every observation time | [Uniform XX half-chain](#chain), full prefix from the boundary | [Half-work speed](#speeds): 1.9676364… sites per unit time; minimum preprocessing depth is bounded above and below by linear functions of time for a [fixed four-site readout](#depth) |
| Identical distributions of occupation-measurement histories | [Two-arm phase switch](#front), source and equal prefixes of both arms | Off: two sites per arm suffice for half recovery. On: the half-work speed is 1.91407099… sites per arm per unit time |
| Informationally equivalent phase records | [Seven-qubit shell pairing](#pairing), with one additional independent thermal qubit under control | The ordering of the two layouts by ergotropy reverses |
| Conditional versus joint unitaries | [Five-qubit feedback](#five), energy measurement on the fifth qubit and control of the first four | Mean work on the first four rises from 0.5875 to 0.8000, equal to the five-qubit ergotropy |
| Same channel and system–message mutual information budget | [Qutrit readouts](#readout), message encoding optimized for each fixed readout | At 10⁻⁸ nat, the axial-to-transverse gain ratio is 2,105.75 [after separate optimization](#optima) |
| Matched system posteriors and mutual information for both regions | [Two-qubit joint control](#joint-gain), with the auxiliary qubit added to the control region | Feedback gains change by −25.00% and +26.97% for encoders C and D, respectively |

<a id="chain"></a>

## Uniform XX half-chain: eventual passivity of fixed regions and growth of the recovery range

**Model and initial state.** The uniform XX half-chain in [Section 4, Proposition 1](paper/chain.tex) has unit qubit gap and unit nearest-neighbor hopping amplitude, with $`\hbar`$ set to 1. The thermal excitation probability is $`q=1/4`$ and the coherence strength is $`s=2/3`$. Write $`d=1-q`$ and $`a=1-2q`$. The initial perturbation is confined to the first two sites, which form the core. Let $`\Omega_C`$ denote their thermal product state. The exterior starts in a product state at the same temperature, uncorrelated with the core. The perturbation couples only the two degenerate one-excitation configurations of the core:

```math
\rho_C=\Omega_C(I+x),\qquad
x=s\big(\lvert01\rangle\langle10\rvert+\lvert10\rangle\langle01\rvert\big).
```

**Single-time occupation statistics.** The one-particle hopping matrix $`A`$ has entries equal to 1 immediately above and below the diagonal and zero elsewhere. The orbitals initially localized at the first two sites evolve as $`u_j=e^{-itA}e_j`$ for $`j=1,2`$. Because the chain is bipartite, at each site one amplitude is real and the other purely imaginary. Every diagonal entry of $`u_1u_2^\dagger+u_2u_1^\dagger`$ therefore vanishes.

In the Jordan–Wigner representation, the perturbation relative to the thermal background is the second quantization of this matrix multiplied by the coherence strength. Its diagonal therefore vanishes in the many-body occupation basis. At any separately sampled time, the joint distribution of occupations on every finite interval is the original thermal product distribution. The mean bare energy of a prefix remains $`mq`$, the number of sites times the thermal excitation probability. These single-time statistics do not determine the off-diagonal entries of the reduced state.

### Reduced spectrum and ergotropy of a prefix

For each of the two orbitals, let $`u_{j,m}`$ denote its restriction to the first $`m`$ sites. Thermal averaging eliminates terms with an unpaired exterior creation or annihilation operator, and the exterior diagonal terms vanish. The reduced perturbation is therefore determined by the one-particle matrix restricted to the prefix. This matrix has zero trace and rank at most two. Its nonzero eigenvalues, when present, are $`\pm\xi_m`$, where $`\xi_m`$ is the square root of the Gram determinant of the two restricted orbitals:

```math
\xi_m=\sqrt{\lVert u_{1,m}\rVert^2\lVert u_{2,m}\rVert^2
-\lvert\langle u_{1,m},u_{2,m}\rangle\rvert^2}.
```

A number-preserving change of modes reduces the coherence term to the difference of two mode occupations multiplied by $`s\xi_m`$. The remaining $`n=m-2`$ modes retain their thermal populations. When exactly one of the two modes is occupied, the two signs of the occupation difference define two branches within a shell. At the stated parameters, a strict population inversion can occur only between the minus branch of one shell and the plus branch of the next higher shell. The smaller multiplicity sets the number of exchangeable pairs. The exchanges at distinct shell boundaries involve disjoint eigenstates and can all be optimized simultaneously. This gives the capacity factor $`C_n`$, the prefix ergotropy, and the infinite-volume global benchmark:

```math
C_n=\sum_{j=0}^{n-1}q^jd^{n-j}\min\!\left\{\binom{n}{j},\binom{n}{j+1}\right\},
\qquad C_n\longrightarrow1.
```

```math
\mathcal W_m=qC_{m-2}[s\xi_m-a]_+\quad(m\ge2),\qquad
\mathcal W_{\ast}=q(s-a)=1/24.
```

Here $`[z]_+=\max(0,z)`$ and $`\mathcal W_1=0`$. For $`m\ge3`$ the prefix has positive ergotropy if and only if $`\xi_m\gt3/4`$. Initially $`\xi_m=1`$ for $`m\ge2`$, but $`C_0=0`$, so the isolated two-site core is passive. Including the third site gives $`C_1=3/4`$ and makes three quarters of the global benchmark accessible at the initial time.

**Eventual passivity.** On the uniform half-chain, the amplitudes of both orbitals tend to zero on each fixed prefix. After a finite time that may depend on the prefix, the square root of the Gram determinant remains below the extraction threshold and the prefix ergotropy stays exactly zero. Every fixed finite region lies in a fixed prefix, and any unitary on the region extends by the identity to that prefix. The region is therefore eventually passive as well.

**Eventual passivity does not imply exact thermalization at finite time.** In this model the reduced state of each fixed region converges in trace norm to the thermal state. Since the reduced state commutes with the regional bare Hamiltonian, the absence of population inversions across shells suffices for exactly zero ergotropy. Coherence may still be present within a shell.

[General passivity criterion](THEORY.en.md#passivity) · [Two-mode area, capacity, and ergotropy by prefix](data/prefix.csv)

<a id="speeds"></a>

### Recovery ranges on a finite open chain and asymptotic speeds on the half-chain

**Finite-chain calculation.** [radii.csv](data/radii.csv) contains 321 samples of a 256-site open chain at intervals of 0.25 from time 0 to 80. Columns `w3` through `w32` give the ergotropy of each indicated prefix divided by the initial infinite-volume global ergotropy $`1/24`$, not by the ergotropy of the finite chain. At each time, `R10`, `R50`, and `R90` give the shortest prefix lengths attaining the respective target fractions. The table lists five samples, with nonzero work fractions rounded to four decimal places.

| $`t`$ | `w3` | `w8` | `w16` | `w32` | `R10` | `R50` | `R90` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.7500 | 0.9434 | 0.9927 | 0.9997 | 3 | 3 | 7 |
| 4 | 0 | 0.4129 | 0.9927 | 0.9997 | 8 | 9 | 10 |
| 8 | 0 | 0 | 0.6263 | 0.9997 | 15 | 16 | 18 |
| 20 | 0 | 0 | 0 | 0 | 38 | 39 | 42 |
| 80 | 0 | 0 | 0 | 0 | 153 | 156 | 161 |

**Half-chain limit.** The speeds in [speeds.csv](data/speeds.csv) are roots of the analytical equation for the half-chain. The infinite-chain limit is taken at fixed time, before the long-time limit. The sine transform gives the dispersion relation $`2\cos k`$. Along a ray $`m=\lfloor vt\rfloor`$ with positive speed no greater than the maximum group velocity, the squared norms of the restricted orbitals converge to $`F_1(v),F_2(v)`$, respectively. Their inner product tends to zero, and $`C_{m-2}\to1`$. With $`\gamma=\arcsin(v/2)`$, the limiting distribution functions and the equation for the recovery speed are

```math
F_j(v)=\frac{2\gamma-\sin(2j\gamma)/j}{\pi},\qquad
\sqrt{F_1(v_\eta)F_2(v_\eta)}=\frac{a+\eta(s-a)}{s}=\frac{3+\eta}{4}.
```

The product of the two distribution functions increases continuously and strictly from zero to one. Thus for each target fraction strictly between zero and one, the equation has a unique root in $`0\lt v_\eta\lt2`$. Since prefix ergotropy is nondecreasing in the prefix length, the recovery range satisfies $`R_\eta(t)/t\to v_\eta`$. The slope of the dashed line in the [recovery plot](figures/recovery.pdf) is the half-work root, not a fit to the finite-chain samples.

| Target fraction | 10% | 50% | 90% |
|---|---:|---:|---:|
| Asymptotic single-chain prefix speed (sites per unit time) | 1.90988462 | **1.96763641** | 1.99850057 |

<a id="depth"></a>

### Minimum preprocessing depth for a fixed four-site readout

**Control constraints and lower bound.** The final extraction unitary is restricted to the first four sites at every storage time. Each preprocessing layer consists of energy-preserving two-qubit gates on disjoint nearest-neighbor pairs. Depth counts only the preprocessing layers, not the final unitary.

Appending the inverse preprocessing circuit after extraction leaves the work unchanged because this inverse preserves energy. The resulting unitary is supported within the backward causal cone of the four-site readout. The cone extends by at most one site to the right per layer. The number of sites in the minimum half-work prefix outside the readout region is therefore a lower bound on preprocessing depth.

**Constructive upper bound.** At any finite storage time the prefix ergotropy approaches the global benchmark as the prefix grows, so $`r=\max\{4,R_{2/3}(t)\}`$ is finite. Since $`C_{r-2}\le1`$, the prefix formula gives $`\xi_r\ge11/12`$. Two sweeps of adjacent Givens rotations map the two eigenmodes of the restricted matrix to the first and second sites in succession, using at most $`2r`$ energy-preserving layers. The first four sites then have capacity factor $`C_2=3/4`$, and the terminal ergotropy satisfies $`qC_2(s\xi_r-a)\ge\mathcal W_{\ast}/2`$. Together with the [backward causal cone bound](THEORY.en.md#costs), this yields

```math
[R_{1/2}(t)-4]_+\le D_{1/2}(t;4)\le 2\max\{4,R_{2/3}(t)\}.
```

Both bounds grow linearly in time on the uniform half-chain, so $`D_{1/2}(t;4)=\Theta(t)`$. This determines the growth order of the minimum depth for a four-site readout. It does not establish that depth and range have the same asymptotic slope.

**Dependence on readout width.** For $`\ell=1`$, number symmetry makes the single-site output diagonal. Energy-preserving preprocessing leaves the thermal product state invariant, so the initial operator bound relative to that state continues to hold. The excitation probability is at most $`(1+s)q=5/12`$, so the single-site output is passive at every preprocessing depth.

**Finite-chain verification.** On the 256-site open chain at $`t=20`$, the ergotropy of the first 32 sites is zero, $`R_{1/2}=39`$, and $`R_{2/3}=40`$. The causal cone gives a lower bound of 35 layers, and the general construction gives an upper bound of 80. The circuit in [decoder.csv](data/decoder.csv) applies 77 gates in series on the first 40 sites to map the span of the two orbitals into the first two sites. Extraction on the first four sites then yields **57.94%** of the global benchmark. The column `lower_depth` gives the causal lower bound. The column `serial_gates` counts gates in the constructed circuit. Scheduling one gate per layer gives a tighter upper bound on depth. Thus the minimum preprocessing depth lies **between 35 and 77 layers**; these calculations do not determine its exact value.

[Independent decoding and sorting of the 16 eigenvalues of the four-site state](src/recovery_checks.py)

<a id="front"></a>

## Two-arm phase switch: statistical equivalence of occupation histories and half-work speed

**Control region.** The accessible region consists of the two-qubit source and the first $`K`$ sites of each arm, for a total of $`2+2K`$ sites. The recovery range is the prefix length per arm. The two switch settings are compared through the joint distribution of a sequence of projective occupation measurements, rather than the single-time distributions considered for the uniform chain.

**Preparation and dynamics.** The source and the two thermal half-chains have qubit gaps equal to 1 and thermal excitation probability $`q=1-1/\sqrt 2`$. Write $`d=1-q`$ and let $`s=1/2`$ be the coherence strength in the one-excitation subspace of the source. The initial state is a thermal product state modified by adding the off-diagonal entry $`qds`$ and its conjugate between the two one-excitation states of the source. The occupation of one source qubit controls the phase $`2(1-n_{1,L})(1-n_{1,R})-1`$ on the first sites of the two arms. The thermal mean of this phase factor vanishes at the specified excitation probability, so the source marginal is exactly thermal.

On each arm a balanced transformation first mixes the modes at sites 1 and 2. The switch applies the conditional phase $`(-1)^{n_2 n_3}`$ in the on setting and omits it in the off setting. The first two sites of each arm then remain stationary. The lead, consisting of site 3 and all subsequent sites, evolves under nearest-neighbor XX hopping of strength 1.

**Equivalence of measurement histories.** The initial lead state is diagonal in the occupation basis. Conditional on the initial lead occupation strings, the switch acts as a diagonal phase on the stationary sites alone. This phase commutes with subsequent propagation and all occupation projectors, so it cancels from the joint probability of every occupation-measurement sequence. Averaging over the initial strings preserves equality of the history distributions. Extraction unitaries need not commute with these phases, so equality of the measurement statistics does not imply equal recovery ranges.

**Half-work target and order of limits.** With $`K`$ accessible sites per arm, propagation time $`t`$ is measured from the end of preparation. Work is normalized by the global ergotropy $`W_{\ast}=q[s-(d-q)]`$ of this model. The infinite-arm limit precedes the long-time limit. With the switch off, a fixed $`K=2`$ yields a fraction $`(2+\sqrt 2)/4`$ of the benchmark, exceeding the half-work target. With the switch on, along sequences with $`K\to\infty`$ and $`(K-2)/t\to v`$, the probability that the orbital initially localized at site 3 lies in the accessible prefix of its arm converges to

```math
P(v)=\frac{2}{\pi}\left[\arcsin(v/2)-\frac v2\sqrt{1-v^2/4}\right],\qquad 0\le v\le2.
```

**Limiting ergotropy.** On each arm, the two stationary modes and the normalized projection of the propagating mode onto the prefix have thermal occupation variables $`i,j,n`$. In the thermal average below, all six variables are independent and each equals 1 with probability $`q`$. Set $`p=P(v)`$, $`z=(1-p)q+pn`$, and $`V=1-(1-z)i-zj`$. The effective phase amplitude for the two arms is $`X=\lvert 2V_LV_R-1\rvert`$. With $`e=1-(d-q)/s`$, passive rearrangement across energy shells gives the ray limit of the normalized ergotropy:

```math
w(v)=\mathbb E\!\left[\max\!\left(0,1-\frac{d(1-X)}{e}\right)\right].
```

Summing over the 64 configurations with their thermal weights gives, for $`0.62\le p\le0.65`$, the expression $`w=(2+\sqrt 2)p/4-3/4+\sqrt 2/2`$. This interval contains the half-work crossing. The condition $`w=1/2`$ reduces to $`P(v_{\ast})=7-9/\sqrt 2`$, giving a half-work speed of **1.91407099… sites per arm per unit time**.

**Numerical verification.** [front.csv](data/front.csv) lists 401 equally spaced speeds and the half-work crossing obtained by bisection. With the switch off, fixed $`K=2`$ yields approximately 85.36% of the benchmark, whereas `work_off` records the limiting value 1 for $`K\to\infty`$. With the switch on, the ray limit at vanishing capture probability is $`(2+\sqrt2)/8`$, approximately 42.68%. This limit still requires the controlled length on each arm to diverge.

[Panel b](#overview) shows the limiting two-arm profiles near the half-work crossing. The value 1.9676364… in the [single-chain speed table](data/speeds.csv) refers to a different preparation, site count, and global benchmark. Rescaling by the number of arms does not convert one speed into the other.

<a id="pairing"></a>

## Seven-qubit shell pairing: reversal of the ergotropy ordering by an independent thermal qubit

**Model and record.** The system consists of two source qubits and five bath qubits. The thermal excitation and ground-state probabilities are $`q=1/3`$ and $`d=2/3`$, and the source coherence strength is $`s=2/5`$. Layouts P and Q describe the same phase record before and after mirror transfer. Initially the accessible region contains the source and three bath qubits with occupations $`a,b,u`$. The local phase reliability is the magnitude of the source coherence conditional on the accessible bath string, divided by its initial magnitude. The reliability is $`x=1`$ for even parity and $`x=1/3`$ for odd parity of the following integers:

```math
P:\ a+b+u,\qquad Q:\ u+(1-a)(1-b).
```

In both layouts, the total thermal weight of $`x=1`$ is $`14/27`$ and that of $`x=1/3`$ is $`13/27`$. Without energy constraints on postprocessing, the known label determines a phase correction. Resampling the label from the target layout conditional on the same reliability then simulates either record from the other. Work extraction, by contrast, is restricted to unitaries on the accessible region. Ergotropy therefore also depends on how the reliability classes are distributed over bare energy shells.

**Adjacent-shell pairing.** Let $`m`$ be the number of accessible bath qubits. In bath excitation shell $`k`$, let $`N_k`$ count the strings with reliability 1. Each string has thermal weight $`\gamma_k=q^k d^{m-k}`$. At the given parameters an inversion is possible only between branches in adjacent shells that both have reliability 1. Including one more bath qubit at the same temperature, independent of the phase record, gives $`N'_k=N_k+N_{k-1}`$ by summing over its two occupations. Counts outside the original range are zero. The normalized ergotropy is therefore

```math
\frac{W_m}{W_{\ast}}=\sum_{k=0}^{m-1}\gamma_k\min(N_k,N_{k+1}),\qquad W_{\ast}=q[s-(1-2q)]=1/45.
```

| Layout | Shell counts, three accessible bath qubits | Normalized work | Shell counts, four accessible bath qubits | Normalized work |
|---|---|---:|---|---:|
| P | (1, 0, 3, 0) | 0 | (1, 1, 3, 3, 0) | 4/9 |
| Q | (0, 3, 1, 0) | 4/27 | (0, 3, 4, 1, 0) | 28/81 |

**Ordering reversal and spectral verification.** With three accessible bath qubits, the nonzero counts in P occur in nonadjacent shells, so no pairs contribute and Q has higher ergotropy. The fourth qubit permits pairing across several adjacent shells in P, which then has higher ergotropy than Q. An independent check assigns the following four eigenvalues to each bath string and sorts the full spectra of 32 and 64 eigenvalues for the two regions, respectively:

```math
\gamma_k\big(d^2,\ qd(1+sx),\ qd(1-sx),\ q^2\big).
```

Full spectral sorting agrees exactly with the pairing formula for both layouts and both regions. The denominator in the table is the global ergotropy in the thermodynamic limit. The global ergotropy of the finite seven-qubit system is $`214/243`$ times this benchmark. Fractions relative to the finite system are therefore obtained by dividing both normalized work columns by this factor.

[Exact fractions and unnormalized work](data/shells.csv)

<a id="five"></a>

## Five-qubit model: work from energy-measurement feedback and joint control

**Preparation and control conditions.** After complete transfer of the phase record to the fifth qubit, the mean bare energy of the first four remains 1.65 in units of the common qubit gap. Three protocols act on the same pre-extraction state: a unitary on the first four qubits alone, a unitary on those qubits conditioned on an energy measurement of the fifth, and a joint unitary on all five.

**Conditional states.** Let $`\tau=(3/4,1/4)`$. The energy label $`j=0,1`$ of the fifth qubit occurs with probability $`\tau_j`$. Two of the first four qubits are independent thermal qubits. The one-excitation subspace of the remaining pair is spanned by two orthogonal phase states. In the common energy eigenbasis defined by these phase states, the conditional populations of the pair at energies $`(0,1,1,2)`$ are

```math
v_0=(3,27,1,9)/40,\qquad v_1=(3,1,27,9)/40.
```

**Passive rearrangement.** Without a message, averaging over the label gives $`\sum_j\tau_j v_j`$. The tensor product of this vector with the two thermal distributions is then sorted. With feedback, the populations of $`v_j\otimes\tau^{\otimes2}`$ are sorted separately for each label, and the minimum final energies are averaged with weights $`\tau_j`$. Joint control instead sorts the combined list of 32 weighted populations. Each calculation pairs eigenvalues in descending order with bare energies in ascending order. The initial and final energies in the table refer to the region on which work is extracted in each protocol.

| Control protocol | Initial mean energy of the extraction region | Minimum mean final energy | Mean work extracted |
|---|---:|---:|---:|
| First four qubits only | 1.6500 | 1.0625 | 0.5875 |
| First four qubits conditioned on the energy of the fifth | 1.6500 | 0.8500 | **0.8000** |
| Joint control of all five qubits | 1.9000 | 1.1000 | **0.8000** |

**Exact results.** Relative to extraction without a message, reading the fifth qubit lowers the minimum mean final energy of the first four by $`17/80`$. This feedback gain is **26.5625%** of the joint five-qubit ergotropy. The fifth qubit supplies only the label selecting the unitary; no work is extracted from it in the feedback protocol. For this preparation, feedback yields the joint ergotropy. This equality does not establish equivalence of the protocols for arbitrary initial states. A separate [boundary study with an 80-site control region](https://github.com/concorde-blade/quantum-information-thermodynamics/tree/main/fixed-parameters) reports the same work difference at a regional mean energy of 20.65.

[Exact rational calculation for the five-qubit model](src/examples.py)

<a id="readout"></a>

## Qutrit model: feedback gains from two environmental readouts of one channel

**System and readouts.** The qutrit has energies $`(0,1,1)`$. Its initial state is diagonal in the energy eigenbasis with populations $`(7,9,1)/17`$. Let $`J`$ exchange the two excited basis states and leave the ground state invariant. The axial readout has branch probabilities $`3/4,1/4`$ and corresponding unitaries $`I,J`$. The transverse readout has two equiprobable branches with unitaries $`\sqrt3 I/2\pm iJ/2`$. For every input $`M`$, discarding the branch label gives the same channel $`(3M+JMJ)/4`$ for both readouts. For the specified preparation, the full branch record yields a feedback gain of $`2/17`$ in either case.

**No-message benchmark.** The mean state has populations $`(7,7,3)/17`$. The ground state and the first excited basis state have equal populations, so both the identity and their exchange minimize the final energy of the mean state. These operations yield different final energies on each axial branch but equal final energies on each transverse branch. The transverse gain arises from changes in the eigenvectors within the excited subspace. The excited block has weight $`p=10/17`$ and, after normalization, mean polarization $`m=0.4`$. With natural logarithms, define

```math
f(r)=\tfrac12[(1+r)\log(1+r)+(1-r)\log(1-r)].
```

**Information constraint and feasible encoding.** The raw branch record is fixed for each readout. The optimization is over classical stochastic encodings of the branch label into a message and extraction unitaries conditional on that message. The budget constrains system–message mutual information, not message length or label–message mutual information.

Over the budget range studied, a feasible binary axial encoding gives equiprobable nonnegative posterior polarizations $`m\pm u`$. The transverse optimum is attained by two equiprobable posteriors whose polarization vectors have the same length $`r`$ and opposite transverse components. At a common budget $`B`$, the feasible axial gain and optimal transverse gain are determined, respectively, by

```math
B=p\left[\tfrac12(f(m+u)+f(m-u))-f(m)\right],\qquad G_{\parallel}=pu/4.
```

```math
B=p[f(r)-f(m)],\qquad \mathcal V_{\perp}=p(r-m)/2.
```

**Numerical comparison and small-budget limit.** [Panel a](#overview) compares the feasible gain of the equiprobable axial encoding with the optimal transverse gain. At $`10^{-6}`$ nat the respective gains are 0.000248525 and 0.00000118022. Their ratio, computed before rounding, is **210.575834…**. Only the denominator is fully optimized in this comparison, so the ratio is a **lower bound on the ratio of the axial and transverse optima**.

The axial record distinguishes operations that are tied at the mean state, whereas the transverse record does not. By [Theorem 4](THEORY.en.md#response), both optimal gains vanish as the budget tends to zero: the axial gain scales as the square root of the budget and the transverse gain scales linearly. Their ratio therefore diverges as $`B^{-1/2}`$.

[Readout construction and proof of transverse optimality](paper/information.tex) · [Gains and ratios at 121 budgets](data/reports.csv) · [Independent matrix calculation](src/checks.py)

<a id="optima"></a>

### Ratio of gains after independent optimization of both readouts

All branch states are isospectral to the input, and both readouts have the same mean state. The mutual information between the system and the full branch record is therefore $`p[f(0.8)-f(m)]`$ in both cases. The table gives the optima over message probabilities and posterior distributions for each readout at each budget, without requiring equiprobable axial messages. At $`10^{-6}`$ nat the ratio of optima is **210.575864…**. All ratios are computed from the unrounded gains.

| Information budget (nat) | Optimal axial gain | Optimal transverse gain | Axial-to-transverse ratio of optima |
|---:|---:|---:|---:|
| 10⁻² | 2.47638 × 10⁻² | 1.11959 × 10⁻² | 2.21 |
| 10⁻³ | 7.85626 × 10⁻³ | 1.17363 × 10⁻³ | 6.69 |
| 10⁻⁴ | 2.48516 × 10⁻³ | 1.17956 × 10⁻⁴ | 21.07 |
| 10⁻⁶ | 2.48525 × 10⁻⁴ | 1.18022 × 10⁻⁶ | **210.58** |
| 10⁻⁸ | 2.48525 × 10⁻⁵ | 1.18022 × 10⁻⁸ | **2,105.75** |

**Transverse optimality.** The axial component of the polarization vector is invariant under transverse encoding. Each posterior radius is therefore at least $`m`$, and the gain is affine in the mean radius. Convexity of $`f`$ and its monotonicity on the nonnegative part of its domain bound the mean radius at fixed mutual information. Two equiprobable posteriors of equal radius with opposite transverse components preserve the prior and attain this bound. The transverse optimum in the table and the transverse curve in panel a thus satisfy the same equation.

**Dual bound for the axial optimum.** Let $`z\in[-0.8,0.8]`$ be the signed posterior polarization and define $`L(z)=\max(m,\lvert z\rvert)`$. Spectral sorting gives the gain $`p[\mathbb E L(z)-m]/2`$. Consistency with the prior and the mutual information constraint require $`\mathbb E z=m`$ and $`\mathbb E f(z)\le f(m)+B/p`$, respectively. For each tabulated budget, introduce dual parameters $`s\gt0`$ and $`a\ge0`$ satisfying

```math
\log\cosh(a+s)-\log\cosh a=ms.
```

Applying $`xz-f(z)\le\log\cosh x`$ at $`x=a,a+s,a-s`$ bounds the constant, positive-slope, and negative-slope branches of the maximum, respectively. The preceding identity and the fact that the hyperbolic cosine is even and increasing on the nonnegative half-line give the following bound for every admissible $`z`$:

```math
sL(z)+az-f(z)\le\log\cosh(a+s).
```

**Attainment and numerical verification.** Taking the expectation of the pointwise inequality and applying the two constraints gives an upper bound on the gain of every axial encoder. The two contact points are $`z_-=\tanh a`$ and $`z_+=\tanh(a+s)`$. The probability $`q=(z_+-m)/(z_+-z_-)`$ of the lower point enforces the prior mean. The remaining parameter is determined by the budget equation $`q f(z_-)+(1-q)f(z_+)=f(m)+B/p`$.

All five solutions satisfy $`0\lt z_-\lt m\lt z_+\lt0.8`$. Since the raw axial record is binary and the two branch polarizations differ, preserving the mean polarization also preserves the label prior. The two-point distribution is therefore realizable by a stochastic encoder. It saturates the budget and attains the dual bound, so $`p q(m-z_-)/2`$ is the optimal gain over all feasible axial encoders. The numerical check solves for the contact parameters by bisection and compares the attained gain with the dual upper bound.

[Posterior parameters and high-precision ratios for the five budgets](data/readout_optima.csv) · [Bisection and dual-bound verification](src/examples.py)

<a id="joint-gain"></a>

## Two-qubit joint control: opposite changes in feedback gain at matched mutual information

**Control regions and benchmarks.** The control region is enlarged from the system qubit $`S`$ to include the auxiliary qubit $`A`$. Let $`G_R`$ denote the mean work obtained by optimizing the unitary for each message on region $`R`$, minus the no-message optimum on that region. Encoders C and D have the same message probabilities and system posteriors. For each of the two regions they also give the same mutual information between the region and the message. The table reports the gains and their changes relative to system-only control. The last column gives the total mean work with feedback under joint control, before subtraction of the no-message benchmark.

| Encoder | $`G_S`$ | $`G_{SA}`$ | Relative change in gain | Total work with feedback on SA |
|---|---:|---:|---:|---:|
| C | 0.050000 | 0.037500 | **−25.00%** | 0.287500 |
| D | 0.050000 | 0.063484 | **+26.97%** | 0.313484 |

**Preparation and encoding.** In the computational basis ordered as $`00,01,10,11`$, the bare energies are $`(0,1/2,1,3/2)`$ and the preparation probabilities are $`(1,3,3,1)/8`$. Conditional on these preparation labels, the probabilities of a positive message under the binary encoder are, in the same order,

```math
\tfrac12(1+u,1+v,1-v,1-u),\qquad v=(2/5-u)/3.
```

The two signs are equiprobable. The conditional ground-state probabilities of the system are 0.55 for the positive message and 0.45 for the negative message. With $`f`$ as defined in the [qutrit model](#readout), the mutual information of the message with the system qubit and with the joint two-qubit system is given, respectively, by

```math
I(S{:}Y)=f(1/10),\qquad I(SA{:}Y)=J(u)=\frac{f(u)+3f(v)}4.
```

**Matching mutual information.** Encoder C uses $`u=1/2`$. Encoder D uses the unique root of $`J(u)=J(1/2)`$ in $`(-0.31,-0.30)`$, approximately −0.3078743030. The residual changes sign between the endpoints and $`J`$ is strictly decreasing on this interval, establishing existence and uniqueness. For both encoders the system–message mutual information is approximately 0.00500837 nat and the joint system–message mutual information is approximately 0.03311975 nat. The equation specifies the exact match; the displayed decimals are approximations.

**Spectral sorting and change in gain.** Under system-only control the gain depends on $`u+3v`$, which is the same for both encoders. Under joint control the conditional populations for either encoder form two pairs grouped by prior weight. The smaller population in the higher-weight pair still exceeds the larger population in the lower-weight pair. Sorting within each pair therefore suffices and gives $`G_{SA}=(\lvert u\rvert+3\lvert v\rvert)/16`$.

Enlarging the region raises the no-message optimum from 0 to 0.25 and increases the total work with feedback above its original value of 0.05 for both encoders. For C the increase in total work is smaller than the increase in the no-message optimum; for D it is larger. Feedback gain thus decreases for C and increases for D, even though total work with feedback increases for both.

[Numerical root, mutual information matching, and spectral sorting](src/examples.py)

<a id="overview"></a>

## Model comparison and normalization conventions

[![Three comparisons: readout, phase propagation and energy-shell pairing](figures/overview.png)](figures/overview.pdf)

[Panel a](#readout) shows the feedback gain above the no-message optimum in units of the energy gap, for a feasible axial encoding and the optimal transverse encoding. [Panel b](#front) gives the normalized work in the two-arm model as a function of the ray speed per arm. [Panel c](#pairing) compares two control regions in the seven-qubit model. Lines connect discrete settings and do not represent a continuous interpolation. Panels b and c each normalize work by the global ergotropy of the corresponding model in the thermodynamic limit. The uniform XX half-chain is shown separately in the [plot of fixed-prefix ergotropy and half-work recovery range](figures/recovery.pdf).

<a id="checks"></a>

## Numerical verification and reproduction index

The following commands run in read-only mode from the repository root. The first two require NumPy and SciPy; the last two use only the standard library of Python 3.10 or later. These finite calculations test consistency among formulas, implementations, and tabulated data. Reported residuals are observed discrepancies or inequality violations, not certified error bounds. Numerical checks do not replace proofs of long-time limits or optimality.

| Read-only command | Quantities and methods verified |
|---|---|
| `python3 -B src/recovery_checks.py` | [Independent sparse propagation and decoding](src/recovery_checks.py): 1,284 prefix work fractions, 963 threshold lengths, and 321 four-site readout circuits at 321 times. A further 18 binary ensembles test the upper bound in [Corollary 2](THEORY.en.md#late-records). |
| `python3 -B src/checks.py` | [Independent matrix calculations](src/checks.py): work from 21 reduced prefix spectra on 6–8 sites, 520 comparisons of the image kernel with the sine transform, three speed roots, and 242 message encodings. The single-factor test in the [residual table](data/checks.txt) covers only one step of the [sparse-return construction](THEORY.en.md#counterexample). |
| `python3 -B src/examples.py` | [Exact fractions and high-precision root finding](src/examples.py): five-qubit feedback, ratios of optimal gains at five budgets, and the two-qubit mutual information match. |
| `python3 -B src/overview.py` | [Numerical checks for the comparison figure](src/overview.py): 121 budgets, 402 two-arm ray speeds, and seven-qubit shell counts checked against full spectral sorting. |

[Full reproduction instructions](REPRODUCE.md) · [Single-chain calculation](src/model.py) · [Table generation](src/tables.py) · [Near-full and exact recovery in the three-angle model](THEORY.en.md#recovery)
