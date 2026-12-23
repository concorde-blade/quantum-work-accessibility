# Access to quantum work: models and quantitative evidence

[Project overview](README.en.md) · [中文](MODELS.md) · [Theory guide](THEORY.en.md) · [Manuscript](paper/main.pdf) · [Comparison figure](#overview) · [Reproduction index](#checks)

Start with what the controller can change. **Regional ergotropy** is the maximum mean work available on a given region. **Feedback gain** subtracts the best no-message result on that same region. Both speeds below target half recovery, but they count different sites and use different global benchmarks.

| Physical question | Model and control | Result to check |
|---|---|---|
| How can work leave a fixed region at constant occupations? | [Uniform XX half-chain](#chain), counting the whole prefix from site one | [Half-work speed](#speeds) **1.9676364… sites per time unit**; [four-site readout](#depth) requires depth of linear order |
| Do occupation histories determine the range? | [Two-arm phase switch](#front), controlling the source and a prefix on each arm | Off: two sites per arm suffice. On: **1.91407099… sites per arm per time unit** |
| At equal information, which layout yields more work? | [Seven-qubit shell pairing](#pairing), adding an independent thermal qubit | The work ranking reverses |
| Can readout replace joint control? | [Five-qubit feedback](#five), measuring the fifth qubit | Work on the first four rises from 0.5875 to 0.8000 |
| How far apart can two readouts of one channel be? | [Qutrit readouts](#readout), limiting system–message mutual information | [Optimizing both](#optima) gives a ratio of 2,105.75 at 10⁻⁸ nat |
| How does a larger region change the value of a report? | [Two-qubit joint control](#joint-gain), matching both mutual informations | Gains change by −25.00% and +26.97%, respectively |

<a id="chain"></a>

## Uniform XX half-chain: Why can a prefix lose all work at fixed occupations?

[Section 4, Proposition 1](paper/chain.tex) starts at the first two sites of a single half-chain. The gap, nearest-neighbor XX hopping and $`\hbar`$ are one. The thermal excitation probability is $`q=1/4`$ and the coherence strength is $`s=2/3`$. Write $`d=1-q`$ and $`a=1-2q`$. Let $`\Omega_C`$ denote the two-site thermal state. The exterior starts in the thermal product state. The perturbation inside the core connects only two configurations of equal energy:

```math
\rho_C=\Omega_C(I+x),\qquad
x=s\big(\lvert01\rangle\langle10\rvert+\lvert10\rangle\langle01\rvert\big).
```

Let $`A`$ be the one-particle hopping matrix, with ones immediately above and below the diagonal and zeros elsewhere. The two orbitals evolve as $`u_j=e^{-itA}e_j`$, $`j=1,2`$. By bipartiteness, at each site one amplitude is real and the other purely imaginary. Thus $`u_1u_2^\dagger+u_2u_1^\dagger`$ has zero diagonal. **At each separately sampled time**, the entire occupation string has the original thermal distribution and the prefix mean energy stays at $`mq`$.

### From two modes to the work on a prefix

Write $`u_{j,m}`$ for the restriction to the first $`m`$ sites. After thermal averaging over the exterior, the nonzero eigenvalues of the restricted one-particle matrix, when present, are $`\pm\xi_m`$. Here $`\xi_m`$ is the area spanned by the two columns:

```math
\xi_m=\sqrt{\lVert u_{1,m}\rVert^2\lVert u_{2,m}\rVert^2
-\lvert\langle u_{1,m},u_{2,m}\rangle\rvert^2}.
```

A number-preserving change of modes reduces the coherence term to an occupation difference multiplied by $`s\xi_m`$. The remaining $`n=m-2`$ modes are thermal spectators. An inversion can occur only between the minus branch in one shell and the plus branch one energy higher. The smaller multiplicity counts the possible swaps. This gives the capacity factor $`C_n`$ and exact work:

```math
C_n=\sum_{j=0}^{n-1}q^jd^{n-j}\min\!\left\{\binom{n}{j},\binom{n}{j+1}\right\},
\qquad C_n\longrightarrow1.
```

```math
\mathcal W_m=qC_{m-2}[s\xi_m-a]_+\quad(m\ge2),\qquad
\mathcal W_{\ast}=q(s-a)=1/24.
```

Here $`[z]_+=\max(0,z)`$ and $`\mathcal W_1=0`$. For $`m\ge3`$, positive work is possible exactly when $`\xi_m\gt3/4`$. Spectators determine how many swaps are possible. Initially $`\xi_m=1`$ for $`m\ge2`$, yet $`C_0=0`$ makes the isolated core passive. One more site gives $`C_1=3/4`$. The area on a fixed prefix tends to zero, but work is already exactly zero once the area is below threshold. [General passivity test](THEORY.en.md#passivity) · [Area, capacity and work per prefix](data/prefix.csv)

<a id="speeds"></a>

### First successful prefixes in a finite chain and limiting speeds on the half-line

[radii.csv](data/radii.csv) samples a 256-site open chain every 0.25 time units from 0 to 80, for 321 times. Columns `w3` through `w32` divide by the infinite-volume initial work $`1/24`$. `R10`, `R50` and `R90` are the **shortest prefix lengths** reaching the respective fractions. Five rows are shown, with work fractions rounded to four decimals.

| $`t`$ | `w3` | `w8` | `w16` | `w32` | `R10` | `R50` | `R90` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.7500 | 0.9434 | 0.9927 | 0.9997 | 3 | 3 | 7 |
| 4 | 0 | 0.4129 | 0.9927 | 0.9997 | 8 | 9 | 10 |
| 8 | 0 | 0 | 0.6263 | 0.9997 | 15 | 16 | 18 |
| 20 | 0 | 0 | 0 | 0 | 38 | 39 | 42 |
| 80 | 0 | 0 | 0 | 0 | 153 | 156 | 161 |

The speeds in [speeds.csv](data/speeds.csv) come from the **half-line equation**. The sine transform gives dispersion $`2\cos k`$. Along $`m=\lfloor vt\rfloor`$, the two captured probabilities approach $`F_1(v),F_2(v)`$, the cross term vanishes and $`C_{m-2}\to1`$. Write $`\gamma=\arcsin(v/2)`$. Then

```math
F_j(v)=\frac{2\gamma-\sin(2j\gamma)/j}{\pi},\qquad
\sqrt{F_1(v_\eta)F_2(v_\eta)}=\frac{a+\eta(s-a)}{s}=\frac{3+\eta}{4}.
```

For each target the unique root $`0\lt v_\eta\lt2`$ gives $`R_\eta(t)/t\to v_\eta`$. The dashed line in the [recovery plot](figures/recovery.pdf) uses the half-work root, independently of the finite-chain samples.

| Target fraction | 10% | 50% | 90% |
|---|---:|---:|---:|
| Single-chain prefix speed (sites per time unit) | 1.90988462 | **1.96763641** | 1.99850057 |

<a id="depth"></a>

### Can four terminal sites still yield half the work?

**Yes, at every finite time.** Set $`r=\max\{4,R_{2/3}(t)\}`$. Since $`C_{r-2}\le1`$, the work formula implies $`\xi_r\ge11/12`$. Two sweeps of adjacent Givens rotations send the two eigenmodes of the restricted matrix to sites one and two using at most $`2r`$ energy-preserving layers. The first four sites have $`C_2=3/4`$, so the terminal work satisfies $`qC_2(s\xi_r-a)\ge\mathcal W_{\ast}/2`$. Together with the [backward cone](THEORY.en.md#costs), this gives

```math
[R_{1/2}(t)-4]_+\le D_{1/2}(t;4)\le 2\max\{4,R_{2/3}(t)\}.
```

Both bounds grow linearly on the half-chain, so $`D_{1/2}(t;4)=\Theta(t)`$. Range and depth have the same growth order; the bounds do not imply equal slopes. Width matters: for $`\ell=1`$, the single-site output after any allowed preprocessing is diagonal with excitation probability at most $`(1+s)q=5/12`$, so it always yields zero work.

**Finite-chain check.** At $`t=20`$ the first 32 sites yield zero, $`R_{1/2}=39`$ and $`R_{2/3}=40`$. The cone requires at least 35 layers and the general construction gives an upper bound of 80. The circuit in [decoder.csv](data/decoder.csv) uses 77 serial gates on the first 40 sites and recovers **57.94%** at the four-site readout. This brackets the minimum depth in this example between **35 and 77 layers**. `serial_gates` counts gates in the construction; `lower_depth` is a necessary depth. [Independent decoding and sorting of 16 eigenvalues](src/recovery_checks.py)

<a id="front"></a>

## Two-arm phase switch: Do identical occupation histories imply equal range?

Here the controller always has the two-qubit source and the first $`K`$ sites of each arm, for $`2+2K`$ sites in total. The comparison concerns **joint probabilities of arbitrary occupation-measurement histories** in the two switch settings. The single-chain statement above concerns distributions at separately sampled times.

A two-qubit source and two thermal half-chains have unit gaps and occupation $`q=1-1/\sqrt 2`$. Let $`d=1-q`$ and $`s=1/2`$. Starting from the thermal product, add an off-diagonal element $`qds`$ and its conjugate between the two one-excitation states of the source. A source occupation controls the phase $`2(1-n_{1,L})(1-n_{1,R})-1`$ on the first sites of the two arms. The source marginal becomes exactly thermal.

In each arm, mix sites 1 and 2 with a balanced splitter and either apply or omit the phase $`(-1)^{n_2 n_3}`$. Freeze the first two sites. Sites 3 onward evolve under nearest-neighbor XX hopping of strength one. For each initial occupation string of the lead, the switch adds only a phase on the frozen sites. These phases commute with the subsequent lead dynamics and occupation projectors and cancel from every occupation-history probability. An extracting unitary can still use the phase information.

Let $`K`$ count accessible sites per arm and $`t`$ the flight time after the switch. Normalize by $`W_{\ast}=q[s-(d-q)]`$. Take the infinite-arm limit before the long-time limit. With the switch off, $`K=2`$ already yields $`(2+\sqrt 2)/4`$ of this reference work. With the switch on, take $`K\to\infty`$ and $`(K-2)/t\to v`$. The captured probability of the orbital initially at site 3 approaches

```math
P(v)=\frac{2}{\pi}\left[\arcsin(v/2)-\frac v2\sqrt{1-v^2/4}\right],\qquad 0\le v\le2.
```

Independently sample three thermal occupations $`i,j,n`$ per arm, each equal to one with probability $`q`$. Set $`p=P(v)`$, $`z=(1-p)q+pn`$, and $`V=1-(1-z)i-zj`$. The visible phase amplitude is $`X=\lvert 2V_LV_R-1\rvert`$. With $`e=1-(d-q)/s`$, sorting the populations across energy shells yields the limiting work profile

```math
w(v)=\mathbb E\!\left[\max\!\left(0,1-\frac{d(1-X)}{e}\right)\right].
```

For $`0.62\le p\le0.65`$, summing over all 64 configurations gives $`w=(2+\sqrt 2)p/4-3/4+\sqrt 2/2`$. Setting $`w=1/2`$ gives $`P(v_{\ast})=7-9/\sqrt 2`$ and a **switch-on half-work speed of 1.91407099… sites per arm per time unit**.

[front.csv](data/front.csv) gives the large-region ray limit at 401 equally spaced speeds plus the half-work crossing. With the switch off, fixed $`K=2`$ already recovers about 85.36%, whereas `work_off` is the $`K\to\infty`$ value of 1. With the switch on, the zero-capture limit is $`(2+\sqrt2)/8`$, about 42.68%. [Overview panel b](#overview) shows the crossing. The 1.9676364… in the [single-chain speed table](data/speeds.csv) counts one prefix and cannot be converted into the two-arm speed.

<a id="pairing"></a>

## Seven-qubit shell pairing: Why does an uninformative thermal qubit reverse the ranking?

The seven-qubit model has two source qubits and five bath qubits, with $`q=1/3`$, $`d=2/3`$ and $`s=2/5`$. Layouts P and Q represent the same phase record before and after mirror transfer. Initially three bath qubits are accessible, with occupations $`a,b,u`$. The local phase reliability is $`x=1`$ if the corresponding integer below is even and $`x=1/3`$ if it is odd:

```math
P:\ a+b+u,\qquad Q:\ u+(1-a)(1-b).
```

In both layouts, the thermal mass of $`x=1`$ is $`14/27`$ and that of $`x=1/3`$ is $`13/27`$. With unrestricted postprocessing one can correct the known label-dependent phase and resample the label at fixed reliability. Each readout can thus simulate the other. Extracting work also depends on the bare spectrum.

Let $`m`$ count visible bath qubits. In excitation shell $`k`$, let $`N_k`$ count perfectly reliable directions and $`\gamma_k=q^k d^{m-k}`$ be the weight of each string. At these parameters, an inversion requires two perfectly reliable directions in adjacent shells. Adding an independent thermal qubit changes the counts to $`N'_k=N_k+N_{k-1}`$ with zero counts outside the original range. Thus

```math
\frac{W_m}{W_{\ast}}=\sum_{k=0}^{m-1}\gamma_k\min(N_k,N_{k+1}),\qquad W_{\ast}=q[s-(1-2q)]=1/45.
```

| Layout | Counts at three bath qubits | Normalized work | Counts at four bath qubits | Normalized work |
|---|---|---:|---|---:|
| P | (1, 0, 3, 0) | 0 | (1, 1, 3, 3, 0) | 4/9 |
| Q | (0, 3, 1, 0) | 4/27 | (0, 3, 4, 1, 0) | 28/81 |

P initially has no adjacent pairs. It gains more from the independent qubit, reversing the ordering from Q above P to P above Q. As a separate check, the script sorts all 32 or 64 eigenvalues, using four probabilities per bath string:

```math
\gamma_k\big(d^2,\ qd(1+sx),\ qd(1-sx),\ q^2\big).
```

The denominator is the large-system reference. Divide the table entries by $`214/243`$ to obtain fractions of the global ergotropy of the finite seven-qubit system. [Exact fractions and unnormalized work](data/shells.csv)

<a id="five"></a>

## Five-qubit feedback: Can reading the fifth qubit replace joint control?

**The first four qubits retain the same mean energy.** When the phase record has been fully transferred to the fifth qubit, that energy remains 1.65. In units of the common gap, the same final state gives the following results:

| Operation | Initial mean energy in the extraction region | Minimum mean final energy | Ergotropy with the stated access |
|---|---:|---:|---:|
| Control the first four only | 1.6500 | 1.0625 | 0.5875 |
| Measure the fifth qubit's energy, then act on the first four | 1.6500 | 0.8500 | **0.8000** |
| Control all five jointly | 1.9000 | 1.1000 | **0.8000** |

**Final state for reproduction.** Write $`\tau=(3/4,1/4)`$. The energy label $`j=0,1`$ on the fifth qubit has probability $`\tau_j`$. Of the first four qubits, two are independent thermal qubits. The remaining pair has two orthogonal phase states in its one-excitation shell. In a common basis using these phase states, the populations on energies $`(0,1,1,2)`$ are

```math
v_0=(3,27,1,9)/40,\qquad v_1=(3,1,27,9)/40.
```

Without access to the label, average $`\sum_j\tau_j v_j`$ before taking the tensor product with the two thermal qubits. For feedback, sort the populations of $`v_j\otimes\tau^{\otimes2}`$ separately for each label, then average the minimum energies with weights $`\tau_j`$. For joint control, sort all 32 weighted entries together. In each case assign the largest populations to the lowest energies.

Reading the label lowers the minimum mean final energy on the first four sites by $`17/80`$, restoring **26.5625%** of the joint ergotropy. The record selects the operation without supplying energy. A separate [boundary study with an 80-site control region](https://github.com/concorde-blade/quantum-information-thermodynamics/tree/main/fixed-parameters) gives the same work difference at regional mean energy 20.65.

[Exact rational calculation](src/examples.py)

<a id="readout"></a>

## Qutrit: How much work are two readouts of the same channel worth?

The qutrit energies are $`(0,1,1)`$ and initial populations $`(7,9,1)/17`$. Let $`J`$ exchange the excited states and fix the ground state. The axial readout assigns probabilities $`3/4,1/4`$ to $`I,J`$, respectively. The transverse readout gives $`\sqrt3 I/2\pm iJ/2`$ with equal weights. For every input $`M`$ both give the channel $`(3M+JMJ)/4`$ and for this preparation both full records yield a gain of $`2/17`$.

The mean populations are $`(7,7,3)/17`$. Doing nothing and exchanging the first two levels are equally good on the mean state. An axial report can select between these two actions. The transverse report requires a change of optimal direction. Write $`p=10/17`$ for the excited-block weight, $`m=0.4`$ for its mean polarization, and define

```math
f(r)=\tfrac12[(1+r)\log(1+r)+(1-r)\log(1-r)].
```

The feasible axial encoder reports polarizations $`m\pm u`$ with equal probabilities. Both posterior polarization vectors of the optimal transverse encoder have length $`r`$. At a common information budget $`B`$, solve

```math
B=p\left[\tfrac12(f(m+u)+f(m-u))-f(m)\right],\qquad G_{\parallel}=pu/4.
```

```math
B=p[f(r)-f(m)],\qquad \mathcal V_{\perp}=p(r-m)/2.
```

[Overview panel a](#overview) compares a **feasible axial encoding with the transverse optimum**. At $`10^{-6}`$ nat the gains are 0.000248525 and 0.00000118022, a ratio of **210.575834…** before rounding. This lower-bounds the ratio of optima. The axial record can resolve tied operations and the transverse one cannot. By [Theorem 4](THEORY.en.md#response) the optimal gains tend to zero as a square root and linearly, respectively, so their ratio diverges on the scale $`B^{-1/2}`$.

[Construction and transverse optimality](paper/information.tex) · [121 budgets](data/reports.csv) · [Independent matrix calculation](src/checks.py)

<a id="optima"></a>

### One channel: optimizing each readout separately

The branch states under both readouts are isospectral to the input and have the same mean state. The full-record system mutual information is $`p[f(0.8)-f(m)]`$ for both. Keep the transverse optimum and optimize the axial message probabilities and posteriors as well. At $`10^{-6}`$ nat the ratio of optima is then **210.575864…**.

| Budget (nat) | Optimal axial gain | Optimal transverse gain | Ratio of optima |
|---:|---:|---:|---:|
| 10⁻² | 2.47638 × 10⁻² | 1.11959 × 10⁻² | 2.21 |
| 10⁻³ | 7.85626 × 10⁻³ | 1.17363 × 10⁻³ | 6.69 |
| 10⁻⁴ | 2.48516 × 10⁻³ | 1.17956 × 10⁻⁴ | 21.07 |
| 10⁻⁶ | 2.48525 × 10⁻⁴ | 1.18022 × 10⁻⁶ | **210.58** |
| 10⁻⁸ | 2.48525 × 10⁻⁵ | 1.18022 × 10⁻⁸ | **2,105.75** |

**Transverse optimum.** Every posterior radius is at least $`m`$. Convexity of $`f`$ bounds the mean radius. Two posteriors of the same radius with opposite transverse displacements attain the bound, giving the transverse curve of panel a.

**Axial optimum.** Write $`z\in[-0.8,0.8]`$ for the signed posterior polarization and set $`L(z)=\max(m,\lvert z\rvert)`$. Spectral sorting gives gain $`p[\mathbb E L(z)-m]/2`$, subject to $`\mathbb E z=m`$ and $`\mathbb E f(z)\le f(m)+B/p`$. At each tabulated budget choose $`s\gt0`$ and $`a\ge0`$ such that

```math
\log\cosh(a+s)-\log\cosh a=ms.
```

Apply $`xz-f(z)\le\log\cosh x`$ with $`x=a,a+s,a-s`$ to bound all three branches of the maximum simultaneously for every admissible $`z`$:

```math
sL(z)+az-f(z)\le\log\cosh(a+s).
```

Equality holds at $`z_-=\tanh a`$ and $`z_+=\tanh(a+s)`$. Assign probability $`q=(z_+-m)/(z_+-z_-)`$ to the lower point and solve $`q f(z_-)+(1-q)f(z_+)=f(m)+B/p`$. All five solutions satisfy $`0\lt z_-\lt m\lt z_+\lt0.8`$. The two-point distribution preserves the prior, spends the budget and attains the upper bound. Thus $`p q(m-z_-)/2`$ is optimal over all encoders.

[Five sets of posteriors and high-precision ratios](data/readout_optima.csv) · [Bisection and upper-bound check](src/examples.py)

<a id="joint-gain"></a>

## Two qubits: Does a larger region raise or lower the gain from a report?

Expand control from the system qubit $`S`$ to include the auxiliary qubit $`A`$. Reports C and D match in message probabilities, system posteriors and both mutual informations, yet their feedback gains change in opposite directions. Define $`G_R`$ as the work with feedback on region $`R`$ minus the optimum without a message on that same region.

| Report | $`G_S`$ | $`G_{SA}`$ | Relative change | Total work with feedback on SA |
|---|---:|---:|---:|---:|
| C | 0.050000 | 0.037500 | **−25.00%** | 0.287500 |
| D | 0.050000 | 0.063484 | **+26.97%** | 0.313484 |

**Matching the information exactly.** In the order $`00,01,10,11`$, the energies are $`(0,1/2,1,3/2)`$ and the preparation probabilities are $`(1,3,3,1)/8`$. The probabilities of sending a plus sign given each preparation label are

```math
\tfrac12(1+u,1+v,1-v,1-u),\qquad v=(2/5-u)/3.
```

The two signs are equiprobable. The conditional ground-state probabilities on the system are 0.55 and 0.45. Using [the function above](#readout) $`f`$, the two mutual informations are

```math
I(S{:}Y)=f(1/10),\qquad I(SA{:}Y)=J(u)=\frac{f(u)+3f(v)}4.
```

Report C uses $`u=1/2`$. Report D uses the unique root of $`J(u)=J(1/2)`$ in $`(-0.31,-0.30)`$, approximately −0.3078743030. The residual changes sign across the interval and $`J`$ is strictly decreasing there. The system and joint mutual informations are approximately 0.00500837 and 0.03311975 nat, respectively, for either report.

**Why opposite signs?** For the system alone, the gain depends on $`u+3v`$. For these two reports, joint control allows separate sorting of two probability pairs, giving $`G_{SA}=(\lvert u\rvert+3\lvert v\rvert)/16`$. The optimum without a message rises from 0 to 0.25 and both totals with feedback rise from 0.05. Only the gain relative to the corresponding no-message optimum changes in opposite directions.

[Root, mutual information and spectral sorting](src/examples.py)

<a id="overview"></a>

## Reading the comparison figure

[![Three comparisons: readout, phase propagation and energy-shell pairing](figures/overview.png)](figures/overview.pdf)

[Panel a](#readout) gives extra work above blind extraction in gap units. [Panel b](#front) is the two-arm model only. The lines in [panel c](#pairing) connect two discrete control settings. Panels b and c each normalize by their own large-system global ergotropy. The uniform XX half-chain has a separate [fixed-prefix and half-work plot](figures/recovery.pdf).

<a id="checks"></a>

## Reproduction index

Run these read-only commands from the repository root. The first two require NumPy and SciPy. The last two use only the Python 3.10+ standard library.

| Command | What it checks |
|---|---|
| `python3 -B src/recovery_checks.py` | [Independent sparse propagation and decoding](src/recovery_checks.py): 321 times, 1,284 prefix fractions, 963 range thresholds and 321 four-site decoders. A further 18 binary ensembles test the bound in [Corollary 2](THEORY.en.md#late-records). |
| `python3 -B src/checks.py` | [Independent matrix checks](src/checks.py): 21 reduced spectra on 6–8 sites, 520 image-kernel comparisons, three speed roots and 242 reports. The single spectral factor in the [residuals](data/checks.txt) tests one step of the [sparse-return construction](THEORY.en.md#counterexample). |
| `python3 -B src/examples.py` | [Exact fractions and high-precision roots](src/examples.py): five-qubit feedback, five optimal gain ratios and the two-qubit information match. |
| `python3 -B src/overview.py` | [Comparison panels](src/overview.py): 121 budgets, 402 two-arm rays and the seven-qubit counts versus full spectral sorting. |

[Full instructions](REPRODUCE.md) · [Single-chain calculation](src/model.py) · [Tables](src/tables.py) · [Near-full and exact recovery in the three-angle model](THEORY.en.md#recovery)
