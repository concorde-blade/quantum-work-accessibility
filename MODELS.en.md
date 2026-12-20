# Three controlled comparisons: from model parameters to work

[Project overview](README.en.md) · [中文](MODELS.md) · [General theorems](THEORY.en.md) · [Calculation](src/overview.py) · [Vector figure](figures/overview.pdf)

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

## Reproduction

Run `python3 -B src/overview.py` from the repository root. With only the Python 3.10+ standard library, it checks three tables, locates the half-work threshold by enumerating 64 configurations and verifies shell counts by full-spectrum sorting with rational arithmetic. Add `--write` to regenerate the figure and both model tables; plotting requires Matplotlib. [Full instructions](REPRODUCE.md)
