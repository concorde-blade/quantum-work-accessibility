# Models and quantitative tests of access to quantum work

[Project overview](README.en.md) · [中文](MODELS.md) · [General theorems](THEORY.en.md) · [Headline results](src/examples.py) · [Figure calculation](src/overview.py) · [Vector figure](figures/overview.pdf)

[Five qubits](#five) · [Optimal readout gains](#optima) · [Two-arm front](#front) · [Shell pairing](#pairing) · [Region and feedback gain](#joint-gain)

![Three comparisons: readout, phase propagation and energy-shell pairing](figures/overview.png)

Panel a shows extra work relative to the best operation without a message, in gap units. Panels b and c use the large-system global ergotropy $`W_{\ast}`$ of their respective preparations. The three panels describe distinct models. All inputs needed to reproduce the figure are included here.

<a id="readout"></a>

## a. Same reduced channel, different environmental readouts

The qutrit energies are $`(0,1,1)`$ and the initial populations are $`(7,9,1)/17`$. Let $`J`$ exchange the excited states. For every input $`M`$, two choices of measurement basis induce the same channel $`(3M+JMJ)/4`$. Either full record yields an extra $`2/17`$ units of work.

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

At one millionth of a nat, the gains are 0.000248525 and 0.00000118022. Their ratio before rounding is **210.575834…**. The numerator is an attainable axial gain and the denominator is the transverse optimum. This also lower-bounds the ratio of the two optimal gains.

[Construction and transverse optimality](paper/information.tex) · [121 budgets](data/reports.csv) · [Independent matrix calculation](src/checks.py)

<a id="optima"></a>

### One channel: optimizing each readout separately

**Even when the reduced channel and the full-record gain agree, the ratio of partial-information gains can grow without bound.** Both measurements preserve the input spectrum on each branch and have the same mean state. Their full-record mutual information is therefore the same, $`p[f(0.8)-f(m)]`$. The equal-probability axial encoding in panel a attains the leading square-root term. Here we also optimize the message probabilities.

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

Apply $`xz-f(z)\le\log\cosh x`$ with $`x=a,a+s,a-s`$ to bound all three branches of the maximum simultaneously:

```math
sL(z)+az-f(z)\le\log\cosh(a+s).
```

Equality holds at $`z_-=\tanh a`$ and $`z_+=\tanh(a+s)`$. Assign probability $`q=(z_+-m)/(z_+-z_-)`$ to the lower point and solve $`q f(z_-)+(1-q)f(z_+)=f(m)+B/p`$. All five solutions satisfy $`0\lt z_-\lt m\lt z_+\lt0.8`$. The two-point distribution preserves the prior, spends the budget and attains the upper bound. Thus $`p q(m-z_-)/2`$ is optimal over all encoders.

[Five sets of posteriors and high-precision ratios](data/readout_optima.csv) · [Bisection and upper-bound check](src/examples.py)

<a id="front"></a>

## b. Same occupation histories, different recovery speeds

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

Summing over all 64 configurations gives $`w=(2+\sqrt 2)p/4-3/4+\sqrt 2/2`$ on $`0.62\le p\le0.65`$. Setting $`w=1/2`$ gives $`P(v_{\ast})=7-9/\sqrt 2`$ and a **half-recovery speed of 1.91407099… sites per arm per time unit**. Panel b zooms in on the threshold. The uniform XX half-chain in the main manuscript has a different initial state and geometry and gives 1.9676364… instead.

[Two-arm limiting profile](data/front.csv) · [Single-chain model and proof](paper/chain.tex) · [Single-chain speeds](data/speeds.csv)

<a id="pairing"></a>

## c. Equivalent phase information, different energy-shell pairings

The seven-qubit model has two source qubits and five bath qubits, with $`q=1/3`$, $`d=2/3`$ and $`s=2/5`$. Layouts P and Q represent the same phase record before and after mirror transfer. Initially three bath qubits are accessible, with occupations $`a,b,u`$. Local phase reliability $`x`$ is 1 for an even value of the indicated expression and $`1/3`$ for an odd value:

```math
P:\ a+b+u,\qquad Q:\ u+(1-a)(1-b).
```

In both layouts, the thermal mass of $`x=1`$ is $`14/27`$ and that of $`x=1/3`$ is $`13/27`$. With unrestricted postprocessing one can correct the known label-dependent phase and resample the label at fixed reliability. Each readout can thus simulate the other. Extracting work also depends on the bare spectrum.

Let $`m`$ count visible bath qubits. Write $`N_k`$ for the number of perfectly reliable directions in excitation shell $`k`$ and $`\gamma_k=q^k d^{m-k}`$ for each string’s weight. At these parameters, an inversion requires two perfectly reliable directions in adjacent shells. Adding an independent thermal qubit changes the counts to $`N'_k=N_k+N_{k-1}`$ with zero counts outside the original range. Thus

```math
\frac{W_m}{W_{\ast}}=\sum_{k=0}^{m-1}\gamma_k\min(N_k,N_{k+1}),\qquad W_{\ast}=q[s-(1-2q)]=1/45.
```

| Layout | Counts at three bath qubits | Normalized work | Counts at four bath qubits | Normalized work |
|---|---|---:|---|---:|
| P | (1, 0, 3, 0) | 0 | (1, 1, 3, 3, 0) | 4/9 |
| Q | (0, 3, 1, 0) | 4/27 | (0, 3, 4, 1, 0) | 28/81 |

P initially has no adjacent pairs. It gains more from the independent qubit, reversing the ordering from Q above P to P above Q. The lines in panel c connect two discrete control settings. As a separate check, the script sorts all 32 or 64 eigenvalues, using four probabilities per bath string:

```math
\gamma_k\big(d^2,\ qd(1+sx),\ qd(1-sx),\ q^2\big).
```

The denominator is the large-system reference. Divide the table entries by $`214/243`$ to obtain fractions of the global ergotropy of the finite seven-qubit system. [Exact fractions and unnormalized work](data/shells.csv)

<a id="five"></a>

## Five qubits: reading a record matches joint control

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

Reading the label lowers the minimum mean final energy on the first four sites by $`17/80`$, restoring **26.5625%** of the joint ergotropy. The record selects the operation without supplying energy. A distinct [80-site boundary-crossing model](https://github.com/concorde-blade/quantum-information-thermodynamics/tree/main/fixed-parameters) gives the same work difference at regional mean energy 20.65.

[Exact rational calculation](src/examples.py)

<a id="joint-gain"></a>

## Two qubits: a larger region can raise or lower the value of a report

**Two reports agree in message probabilities, system posteriors and both mutual informations, yet expanding the region changes their gains in opposite directions.** Define $`G_R`$ as the work with feedback on region $`R`$ minus the optimum without a message on that same region.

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

**Why opposite signs?** For the system alone, the gain depends on $`u+3v`$. Joint control allows the controller to sort two pairs of probabilities separately, giving $`G_{SA}=(\lvert u\rvert+3\lvert v\rvert)/16`$. The optimum without a message rises from 0 to 0.25 and both totals with feedback rise from 0.05. Only the gain relative to the corresponding no-message optimum changes in opposite directions.

[Root, mutual information and spectral sorting](src/examples.py)

## Reproduction

From the repository root run `python3 -B src/examples.py` for the five-qubit feedback test, optimal readout ratios and two-qubit comparison. Run `python3 -B src/overview.py` for the figure. With only the Python 3.10+ standard library, it checks three tables, locates the half-work threshold by enumerating 64 configurations and verifies shell counts by full-spectrum sorting with rational arithmetic. Add `--write` to regenerate the figure and both model tables; plotting requires Matplotlib. [Full instructions](REPRODUCE.md)
