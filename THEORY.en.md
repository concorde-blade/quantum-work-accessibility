# Conserved global single-copy ergotropy and diverging costs of local work recovery

[Project overview](README.en.md) · [中文](THEORY.md) · [Models and data](MODELS.en.md) · [Reproduction](REPRODUCE.md)

Manuscript: [Conserved Global Ergotropy and Diverging Costs of Local Work Recovery](paper/main.pdf) · [LaTeX](paper/main.tex)

[Core relaxation](#relaxation) · [Eventual passivity](#passivity) · [Order of limits](#limits) · [Range and depth](#costs) · [Growth bounds](#bounds) · [Uniform chain](#chain) · [Sparse returns](#counterexample)

[Control under an information constraint](#joint) · [Response trichotomy](#response) · [Qubit example](#qubit) · [Leading coefficients](#coefficients) · [Late-time feedback](#late-records) · [Near-full and exact recovery](#recovery)

**Research problem.** Autonomous unitary storage that conserves bare energy preserves global single-copy ergotropy. We study the conditions for eventual passivity of every fixed finite region and the growth of the control range and circuit depth required to recover a prescribed fraction of the global ergotropy. With classical feedback, we distinguish the information budget required to attain an absolute work target from the gain relative to optimal extraction without feedback.

**Model and observables.** In a 256-site [uniform XX chain](MODELS.en.md#chain), the initial single-copy ergotropy of the first three sites is 75% of the global benchmark. At $`t=20`$, the first 32 sites have zero ergotropy, and the shortest prefix attaining 50% of the benchmark has 39 sites. The instantaneous distribution of occupation configurations remains thermal throughout the evolution. For a given prefix length, the area spanned by the restrictions of two coherent modes to the prefix determines its ergotropy. [Time series](data/radii.csv)

<a id="global"></a>

## Single-copy ergotropy and global conservation

**Extraction protocol.** Following [Section 1](paper/main.tex), we terminate storage and switch off the interactions before applying a cyclic unitary to one copy of a state $`M`$. For a bare Hamiltonian $`H`$, the passive energy $`P`$ is the minimum final mean energy over these operations. The single-copy ergotropy is the maximum decrease in mean bare energy:

```math
P(M)=\min_{K=V^\dagger H V}\operatorname{Tr}(KM),\qquad
\mathcal W(M)=\operatorname{Tr}(HM)-P(M).
```

Pairing the eigenvalues of the state in descending order with the energies in ascending order gives $`P(M)`$. A state is passive if $`\mathcal W(M)=0`$. Extraction uses only the sites present at readout, without resets, additional copies or further storage time. The energy costs of preparation, measurement, erasure, switching and control are accounted for separately. Logarithms are natural, and the qubit gap in the chain and $`\hbar`$ are set to one.

**Global benchmark.** Let $`\mathcal W^{[L]}(t)`$ denote the single-copy ergotropy of an entire finite box of $`L`$ sites and $`\mathcal W_m(t)`$ that of the first $`m`$ sites of the half-chain. In each box containing the entire initial perturbation, storage preserves the mean bare energy and the spectrum of the global state. Hence $`\mathcal W^{[L]}(t)=\mathcal W^{[L]}(0)`$ at every time. This conservation law follows from unitarity and bare-energy conservation alone.

On the thermal product background specified below, an initial extraction operation extends by the identity on additional sites. The initial ergotropy is therefore nondecreasing in the box length. The relative-entropy bound gives a length-independent upper bound $`D(\rho_C\Vert\Omega_C)/\beta`$, where $`C`$ is the initially perturbed core and $`\beta`$ the inverse temperature. Consequently,

```math
\mathcal W_{\rm global}(t)=\lim_{L\to\infty}\mathcal W^{[L]}(t)
=\sup_m\mathcal W_m(0)=:\mathcal W_{\ast}.
```

We assume $`\mathcal W_{\ast}\gt0`$; the isolated initial core may itself be passive. For local states, we take the thermodynamic limit at fixed time and fixed region. The subsequent long-time limits refer to the resulting half-chain.

<a id="relaxation"></a>

## Theorem 1: Core relaxation, eventual local passivity and diverging recovery costs

**Assumptions.** [Section 2](paper/dynamics.tex) considers a qubit half-chain with bare Hamiltonian $`H_0=\sum_j n_j`$, where $`n_j`$ is the excitation-number operator at site $`j`$. The restriction of the thermal product state $`\omega`$ to the first $`m`$ sites is $`\Omega_m=\operatorname{diag}(1-q,q)^{\otimes m}`$, with $`0\lt q\lt1/2`$ and $`\beta=\log[(1-q)/q]`$. The initial state is $`\rho_C\otimes\Omega_{C^c}`$, where the fixed finite prefix $`C`$ contains the entire initial perturbation, including all initial correlations, and $`[\rho_C,H_C]=0`$. Storage is a fixed autonomous, energy-preserving unitary evolution. The limiting dynamics $`\alpha_t`$ is assumed to be a group of automorphisms preserving the thermal product state and covariant under number rotations. It induces a strongly continuous unitary group $`U_t`$ on the thermal Hilbert space.

**Perturbation representation.** Let $`E_m`$ denote the conditional expectation obtained by averaging the exterior of the prefix in its thermal state. In the thermal inner product $`\langle A,B\rangle_\omega=\omega(A^\dagger B)`$, $`E_m`$ is the finite-rank orthogonal projection onto the prefix operator space. Stationarity of the thermal background and $`U_t x=\alpha_t(x)`$ give

```math
x=\Omega_C^{-1}\rho_C-I,\qquad X_m(t)=E_m U_t x,\qquad
\rho_m(t)=\Omega_m(I+X_m(t)).
```

**Equivalent conditions.** Positivity of the global benchmark ensures $`x\ne0`$. The following three conditions for pointwise relaxation are equivalent as $`t\to\infty`$:

1. The joint state $`\rho_C(t)`$ of the initial core converges to $`\Omega_C`$ in trace norm.
2. The normalized return amplitude $`g(t)=\langle x,U_t x\rangle_\omega/\lVert x\rVert_{2,\omega}^2`$ tends to zero.
3. For every fixed prefix, the joint state $`\rho_m(t)`$ converges to $`\Omega_m`$ in trace norm.

**Proof.** The numerator of the return amplitude measures the deviation of the core observable $`x`$ from its thermal mean, so condition 1 implies condition 2. By the group property and unitarity, $`\langle U_s x,U_t x\rangle_\omega`$ depends only on $`t-s`$. Under condition 2, the inner product of $`U_t x`$ with any finite linear combination of time translates of $`x`$ tends to zero. Boundedness of the orbit extends the result to the cyclic subspace generated by these translates. On its orthogonal complement the inner product vanishes identically. Hence $`U_t x`$ converges weakly to zero. Finite-rank projection converts weak convergence into norm convergence, so $`X_m(t)\to0`$ and the perturbation representation gives condition 3. Taking the prefix to be $`C`$ gives condition 1 from condition 3.

**Scope.** The criterion concerns the joint state of the core containing the entire initial perturbation. Thermal populations at a single site generally do not determine this joint state. The proof uses time-translation invariance of the autonomous evolution and keeps the region fixed in the long-time limit.

<a id="passivity"></a>

### Eventual passivity of a fixed prefix

For each prefix the quantum relative entropy $`D`$ gives the bounds

```math
0\le\beta\mathcal W_m(t)\le D(\rho_m(t)\Vert\Omega_m)
\le\log\!\left(1+\lVert X_m(t)\rVert_{2,\omega}^2\right).
```

The first upper bound follows from the relative-entropy balance for extraction without feedback. The second follows from commutation of $`\rho_m(t)`$ with $`\Omega_m`$ and Jensen's inequality for the logarithm.

**Statement.** Under the pointwise relaxation hypothesis of Theorem 1, for each fixed $`m`$ there is a finite time $`t_m`$ such that for all $`t\ge t_m`$ the single-copy ergotropy without feedback satisfies $`\mathcal W_m(t)=0`$. The vanishing of ergotropy is exact on this interval, whereas the reduced state need only converge asymptotically to the thermal state.

**Proof.** Let $`H_m`$ denote the bare Hamiltonian of the prefix. Number covariance and neutrality of the initial perturbation imply $`[X_m(t),H_m]=0`$. Set $`\varepsilon=\lVert X_m(t)\rVert_\infty`$. The eigenvalues of $`\rho_m(t)`$ in energy shell $`k`$ lie in the interval $`q^k(1-q)^{m-k}[1-\varepsilon,1+\varepsilon]`$. Equivalence of norms in fixed dimension gives $`\varepsilon\to0`$. Thus at all sufficiently late times,

```math
\varepsilon\lt1-2q\quad\Longrightarrow\quad
(1-q)(1-\varepsilon)\gt q(1+\varepsilon).
```

The smallest population in shell $`k`$ exceeds the largest in shell $`k+1`$ by at least

```math
q^k(1-q)^{m-k-1}(1-2q-\varepsilon)>0,\qquad 0\le k<m.
```

Populations are therefore strictly ordered across distinct energy shells, and rearrangements within a shell preserve energy. For any fixed finite region $`A\subseteq[1,m]`$, each unitary on the region extends by the identity on the remaining sites. Hence $`0\le\mathcal W_A(t)\le\mathcal W_m(t)=0`$. The onset time of passivity may depend on the region.

**Time-density version.** Convergence in time density means that for each fixed positive tolerance, the relative length of the exceptional set in $`[0,T]`$ tends to zero as $`T\to\infty`$. Replacing pointwise convergence by convergence in time density preserves the equivalence of the three conditions. For the perturbation $`x`$, these conditions are then equivalent to the absence of atoms in its spectral probability measure $`\mu`$. Indeed, $`g`$ is the Fourier transform of this measure, and the time average of $`\lvert g\rvert^2`$ converges to the sum of the squared atomic masses. Since $`\lvert g\rvert\le1`$, convergence to zero in mean square is equivalent to convergence to zero in time density. Fixed time shifts preserve the latter, so the preceding proof applies. Each fixed prefix is then exactly passive on a set of times of density one, with a possibly unbounded exceptional set.

<a id="limits"></a>

### Lemma 1: Order of the spatial and long-time limits

**Additional assumption and statement.** [Lemma 1](paper/dynamics.tex) further assumes that $`\alpha_t`$ acts by number-covariant automorphisms of the quasi-local spin algebra, the operator-norm closure of the local observables. For each fixed $`t`$ one has $`\sup_m\mathcal W_m(t)=\mathcal W_{\ast}`$. Under the additional pointwise relaxation hypothesis of Theorem 1,

```math
\lim_{t\to\infty}\lim_{m\to\infty}\mathcal W_m(t)=\mathcal W_{\ast},\qquad
\lim_{m\to\infty}\lim_{t\to\infty}\mathcal W_m(t)=0.
```

**Proof sketch.** Every operation on a fixed prefix is available in sufficiently large finite boxes, so its work is bounded above by the global benchmark. Conversely, take an initial local unitary $`V=e^{iK}`$ with $`K`$ self-adjoint. The generator $`\partial`$ of bare number rotations satisfies $`\partial A=i[H_0,A]`$ on local observables. By quasi-locality and covariance, $`E_m\alpha_t(K)`$ and its derivative converge in operator norm to $`\alpha_t(K)`$ and $`\alpha_t(\partial K)`$, respectively. Denote the state at time $`t`$ by $`\varphi_t`$. Since $`\varphi_t\circ\alpha_t=\varphi_0`$, the work of the associated local unitaries converges to the initial work of $`V`$. Taking the supremum over initial operations and using monotonicity in prefix length and eventual passivity gives the two limits.

Thus, at each finite time, every prescribed fraction strictly between zero and one is attainable on some finite prefix. This statement allows arbitrary prefix unitaries. Implementation with a restricted gate set depends on the control constraints.

<a id="costs"></a>

## Control range and circuit depth at a fixed recovery fraction

**Control tasks.** Fix $`0\lt\eta\lt1`$ and the absolute target $`\eta\mathcal W_{\ast}`$. In protocols without feedback, controls may depend on the exactly known storage time and model parameters but use no measurement outcomes or classical messages. Each cost is infinite when its feasible set is empty.

- **Control range** $`R_\eta(t)=\min\{m:\mathcal W_m(t)\ge\eta\mathcal W_{\ast}\}`$ is the shortest prefix length attaining the target under arbitrary prefix unitaries.
- **Circuit depth** $`D_\eta(t;\ell)`$ is the minimum number of preprocessing layers required to attain the target. An arbitrary final extraction unitary acts only on the first $`\ell`$ sites, with readout width $`\ell`$ fixed. Each preprocessing layer consists of disjoint nearest-neighbor two-qubit gates, each conserving the bare energy of its pair.

**Divergence of the costs.** Under pointwise relaxation, [Theorem 1](paper/dynamics.tex) gives

```math
R_\eta(t)\longrightarrow\infty,\qquad
D_\eta(t;\ell)\ge [R_\eta(t)-\ell]_+\longrightarrow\infty,
\qquad [a]_+=\max(0,a).
```

**Proof.** Eventual passivity of every fixed prefix and monotonicity of ergotropy in prefix length imply divergence of the range. For a depth-$`d`$ protocol, let $`U`$ denote the preprocessing circuit and $`V`$ the final unitary. Since the inverse preprocessing preserves energy, $`VU`$ and $`U^\dagger VU`$ extract the same work. The latter is supported in the backward causal cone, which extends by at most one site to the right per layer. Attainment of the target thus requires $`R_\eta(t)\le\ell+d`$, giving a lower bound on depth. Under relaxation in time density, both costs diverge in time density.

**Finite-chain calculation.** In the 256-site chain at $`t=20`$, recovery of 50% of the global benchmark with a four-site readout requires at least $`39-4=35`$ layers. The shortest prefix attaining the two-thirds target has 40 sites. After [77 serial gates](data/decoder.csv) on this prefix, the four-site readout yields 57.94% of the global benchmark. The minimum depth for the same half-recovery task thus lies between 35 and 77 layers.

<a id="bounds"></a>

## Theorem 2: Lower bounds on control range and circuit depth in time density

**Assumptions and statement.** [Section 3](paper/bounds.tex) measures time in a fixed unit and sets $`h(q)=-q\log q-(1-q)\log(1-q)`$. Fix the recovery fraction $`\eta`$ and a finite readout width. Assume pointwise core relaxation as in Theorem 1, with no prescribed relaxation rate. There exists a constant $`c_{\ast}\gt0`$ such that, for every $`0\lt v\lt1/[2h(q)]`$, the following bounds hold in time density:

```math
R_\eta(t)\ge v\log\log t,\qquad
D_\eta(t;\ell)\ge c_{\ast}\sqrt{\frac{\log t}{\log\log t}}.
```

**Exceptional sets.** In $`[T,2T]`$, the set of times with $`R_\eta(t)\le v\log\log T`$ has length at most $`T^{o(1)}`$. If $`d_T^2\log(2+d_T)=o(\log T)`$, the same bound holds for the set of times with $`D_\eta(t;\ell)\le d_T`$. For $`d_T=c\sqrt{\log T/\log\log T}`$ and sufficiently small $`c\gt0`$, the latter exceptional set has length $`O(T^{1/2})`$.

**Proof sketch.** The inner product of normalized perturbations at two times equals the return amplitude at their time difference. Pointwise decay permits a fixed time separation beyond which these vectors are nearly orthogonal. For any unit vector, the number of such separated times at which the real part of its overlap exceeds a prescribed positive threshold is uniformly bounded. A finite covering of the admissible test directions then bounds the length of the set of times at which the target is attainable.

- **Range.** By the relative-entropy bound, attaining the target requires the local projection norm to exceed a fixed positive threshold. The contribution of atypical shells vanishes uniformly as the prefix grows. The neutral operator space on typical thermal shells has dimension at most $`(m+1)\exp[2m(h(q)+e_a)]`$, where, as the shell width $`a\downarrow0`$, the correction satisfies $`e_a\to0`$. For $`m=\lfloor v\log\log T\rfloor`$ and sufficiently small shell width, the covering number of its unit ball at fixed accuracy is at most $`T^{o(1)}`$.
- **Depth.** The backward causal cone of a depth-$`d`$ circuit has $`O_\ell((1+d)^2)`$ possible gate positions. At fixed accuracy in extracted work, the covering number of admissible circuits is at most $`\exp[C(1+d)^2\log(2+d)]`$. Summing the separated-time estimate over the covering centers gives a stronger depth bound than the causal cone alone.

**Independent spectral condition.** If for $`\mu`$-almost every $`E`$ the lower local dimension of the spectral measure of the perturbation satisfies

```math
\liminf_{a\downarrow0}\frac{\log\mu([E-a,E+a])}{\log a}\ge\delta\gt0,
```

then for every $`0\lt v\lt\delta/[2h(q)]`$, both costs are at least $`v\log t`$ in time density. This estimate uses bounds on the spectral mass of small intervals to control the time-averaged squared projection norm, independently of the pointwise decay hypothesis.

<a id="chain"></a>

### Proposition 1: Prefix ergotropy and recovery velocity in the uniform XX half-chain

**Preparation and prefix ergotropy.** [Section 4, Proposition 1](paper/chain.tex) takes $`q=1/4`$, coherence strength $`s=2/3`$ and initial perturbation $`x=s(\lvert01\rangle\langle10\rvert+\lvert10\rangle\langle01\rvert)`$. Let $`u_m,v_m`$ be the restrictions to the prefix of the two one-particle modes initially localized on the first two sites. Set $`n=m-2\ge0`$ and $`a=1-2q`$. The area $`\xi_m`$ spanned by the modes, the capacity factor $`C_n`$ and the prefix ergotropy satisfy

```math
\begin{aligned}
\xi_m&=\sqrt{\lVert u_m\rVert^2\lVert v_m\rVert^2-\lvert\langle u_m,v_m\rangle\rvert^2},\\
C_n&=\sum_{j=0}^{n-1}q^j(1-q)^{n-j}\min\!\left\{\binom nj,\binom n{j+1}\right\},\\
\mathcal W_m(t)&=q C_n[s\xi_m-a]_+,\qquad \mathcal W_{\ast}=q(s-a)=1/24.
\end{aligned}
```

The one-site ergotropy vanishes. Since $`C_0=0`$ and $`C_1=3/4`$, the isolated two-site core is initially passive, whereas the first three sites yield 75% of the global benchmark $`1/24`$. The formula follows by spectral sorting across adjacent energy shells. In the presence of a population inversion, the smaller of the two branch multiplicities determines the number of pairs that can be exchanged. For $`m\ge3`$, the prefix ergotropy is strictly positive if and only if $`\xi_m\gt3/4`$, while the mean bare energy of the prefix remains $`mq`$.

**Uniform chain and four-site readout.** With unit hopping, the core relaxes pointwise. The half-chain propagation equation gives $`R_{1/2}(t)/t\to1.9676364\ldots`$. For a four-site readout, set $`r=\max\{4,R_{2/3}(t)\}`$. The prefix formula implies $`\xi_r\ge11/12`$. Two sweeps of nearest-neighbor energy-preserving rotations map the two eigenmodes of the restricted one-particle matrix with nonzero eigenvalues to the first two sites. Since $`C_2=3/4`$, this construction and the backward causal cone bound give

```math
[R_{1/2}(t)-4]_+\le D_{1/2}(t;4)\le 2\max\{4,R_{2/3}(t)\}.
```

The depth for half recovery is finite at each finite time. Both ranges grow linearly in time, so $`D_{1/2}(t;4)=\Theta(t)`$. The bounds determine the growth order of the depth but do not specify an asymptotic slope. The finite-chain data in the figure describe evolution before boundary reflections, whereas the slope is derived for the half-chain. [Single-chain derivation and speeds](MODELS.en.md#chain) · [Four-site construction](MODELS.en.md#depth) · [Recovery velocity in the two-arm model](MODELS.en.md#front)

[![Left: single-copy ergotropy on fixed prefixes as a fraction of the global benchmark. Right: the half-recovery range in the 256-site chain and the theoretical half-chain slope.](figures/recovery.png)](figures/recovery.pdf)

<a id="counterexample"></a>

### Theorem 3: Sparse returns exclude a universal divergent pointwise lower bound

**Conditions and statement.** For the preparation in Proposition 1, fix a recovery fraction $`0\lt\eta\lt1`$ and a finite readout width $`\ell`$ satisfying the strict [readout capacity](MODELS.en.md#chain) condition $`C_{\ell-2}\gt\eta`$. For each prescribed $`f(t)\to\infty`$, [Section 5](paper/counterexample.tex) constructs a single nearest-neighbor XX chain, chosen for that function and then held fixed. Its hopping amplitudes satisfy $`0\lt J_j\le1`$ and $`\inf_j J_j\gt0`$. Every fixed prefix relaxes pointwise, and there is a sparse sequence $`t_k\to\infty`$ such that

```math
\frac{R_\eta(t_k)+D_\eta(t_k;\ell)}{f(t_k)}\longrightarrow0.
```

The same chain can have both $`\log R_\eta/\log t`$ and $`\log D_\eta/\log t`$ converge to 1 in time density. Thus no common divergent lower rate holds at all sufficiently late times throughout this class of models.

**Construction.** The Fourier transform of the one-particle spectral measure vanishes at infinity, ensuring relaxation on fixed prefixes. At selected times the propagation phase is close in the mean-square norm of this measure to a cubic phase. Polynomial approximation of the latter confines both modes, up to a controlled error, to a shorter prefix. Nearest-neighbor energy-preserving rotations then map the modes to the readout region. The strict capacity margin accommodates the approximation error. Comparison of weighted polynomial norms gives a uniform positive lower bound on the hopping amplitudes.

<a id="joint"></a>

## Corollary 1: Control costs under an information constraint

A classical message may select both the preprocessing circuit and the final extraction unitary. If the information budget remains below the threshold for the absolute work target by a fixed positive amount, the divergence in Theorem 1 and the growth bounds in Theorem 2 also hold for protocols with feedback.

<a id="balance"></a>

### Relative-entropy balance for total work

On a region $`R`$, let a finite classical message $`Y`$ take value $`y`$ with probability $`p_y`$. Denote the conditional states by $`M_y`$ and their mean by $`\rho_R`$. Let $`M'_y`$ be the outputs of the message-dependent unitaries. Set $`\tau_R=e^{-\beta H_R}/Z_R`$ with $`\beta\gt0`$. The identity $`D(M\Vert\tau_R)=\beta\operatorname{Tr}(H_R M)-S(M)+\log Z_R`$ and unitary invariance of entropy give the balance for the mean extracted work in [Section 1](paper/main.tex):

```math
\beta\overline W=D(\rho_R\Vert\tau_R)+I(R{:}Y)-\sum_y p_y D(M'_y\Vert\tau_R).
```

The weighted sum in the last term is the mean excess free energy remaining after extraction, multiplied by $`\beta`$. If the message is obtained solely by measuring the exterior $`F`$, data processing gives $`I(R{:}Y)\le I(R{:}F)`$. A separately retained preparation record can contain more information. Mutual information is measured in nats.

### Information threshold for an absolute work target

**Assumptions.** [Section 3, Corollary 1](paper/bounds.tex) requires that the message preserve the mean state on the accessible region and satisfy $`I(R{:}Y)\le B_0\lt\beta\eta\mathcal W_{\ast}`$. For a protocol of depth $`d`$, the budget is evaluated on a common region containing the backward causal cones of all message branches, for example the first $`\ell+d`$ sites.

**Proof.** By nonnegativity of relative entropy, a necessary condition for attaining the target is

```math
D(\rho_R\Vert\Omega_R)\ge\beta\eta\mathcal W_{\ast}-B_0\gt0.
```

The right-hand side is strictly positive and independent of time. The divergence argument of Theorem 1 and the range estimates of Theorem 2 therefore apply. For the stronger depth bound, let $`s_y,b_y`$ be the readout states obtained by applying the same preprocessing selected by the message to the conditional and mean inputs, respectively. Data processing on each branch gives $`\sum_y p_y D(s_y\Vert b_y)\le B_0`$. If all $`b_y`$ are sufficiently close to the full-rank thermal state $`\Omega_\ell`$, continuity of the matrix logarithm gives

```math
\beta\overline W\le\sum_y p_y D(s_y\Vert\Omega_\ell)
\le B_0+\max_y\lVert\log b_y-\log\Omega_\ell\rVert_\infty
<\beta\eta\mathcal W_{\ast}.
```

Thus, if the protocol attains the target, some preprocessing circuit applied to the mean input produces a readout state whose trace distance from the thermal state is bounded below by a fixed positive constant. Covering the corresponding test observables and circuits at fixed accuracy gives the depth estimate of Theorem 2.

**Scope.** Reaching the information threshold is necessary to avoid the divergence of control costs. Attainability also depends on the available conditional states and controls. The balance constrains total work. An optimal operation without feedback may leave residual excess free energy, so the additional gain over that baseline can exceed $`I(R{:}Y)/\beta`$. [Two-qubit comparison](MODELS.en.md#joint-gain)

<a id="response"></a>

## Theorem 4: Small-budget response trichotomy for a fixed record

**Optimization problem.** [Section 6](paper/information.tex) fixes a finite-dimensional system $`S`$, Hamiltonian $`H`$, finite classical record $`X`$, strictly positive prior probabilities $`p_x`$ and branch states $`\rho_x`$. Their mean is $`\sigma=\sum_x p_x\rho_x`$. The branch states may be noncommuting and may differ in mean energy. The preparation may also change the mean energy. The original measurement remains fixed. The optimization is over finite classical stochastic encodings $`X\to Y`$ and the extraction unitaries conditional on each message.

Write $`q_y=\Pr(Y=y)`$, $`\pi_x^y=\Pr(X=x\mid Y=y)`$ and $`M_y=\sum_x\pi_x^y\rho_x`$. Feasible posteriors satisfy $`\sum_y q_y\pi^y=p`$, with corresponding encoder $`\Pr(Y=y\mid X=x)=q_y\pi_x^y/p_x`$. Preserving the mean state alone is generally weaker than preserving the label prior. The budget constrains system–message mutual information, as distinct from message length or label information $`I(X{:}Y)`$. The information cost and the gain over optimal extraction without feedback are

```math
I_Y=I(S{:}Y)=\sum_y q_yD(M_y\Vert\sigma),\qquad
G_Y=\sum_y q_y\mathcal W(M_y)-\mathcal W(\sigma).
```

**Degeneracy of optimal work-extraction operations.** Define $`\mathcal V(B)=\sup_{I_Y\le B}G_Y`$ and let $`\mathcal K(M)`$ denote the set of minimizers in $`P(M)`$, each a final-energy observable $`K=V^\dagger HV`$. The set $`\mathcal K(\sigma)`$ corresponds to the operations that are optimal on the mean state without feedback. Distinct unitaries that induce the same observable give the same final energy on every input state. The response depends on whether the branch states distinguish among the optimal operations on the mean state.

**Trichotomy.** The following cases are mutually exclusive and exhaustive. The last two asymptotic expressions hold as $`B\downarrow0`$ with the record, preparation and Hamiltonian fixed.

| Criterion on the original branches | Optimal gain $`\mathcal V(B)`$ |
|---|---|
| All branches admit a common optimal extraction operation. | Zero at every budget |
| No common optimum exists, and on each branch all operations optimal without feedback yield the same final energy. | $`CB+o(B)`$, $`0\lt C\lt\infty`$ |
| On at least one branch, two operations optimal without feedback yield different final energies. | $`r_{\ast}\sqrt{2B}+O(B)`$, $`r_{\ast}\gt0`$ |

**Strict gain and lossless encoding.** A given encoding has strictly positive gain if and only if there is no common optimal extraction operation for all positive-probability message states. The gain lost relative to the full record is

```math
G_X-G_Y=\sum_y q_y\min_{K=V^\dagger HV}\sum_x\pi_x^y
\left[\operatorname{Tr}(K\rho_x)-P(\rho_x)\right].
```

Each term in brackets is nonnegative. Pooling is therefore lossless if and only if, for each positive-probability message, all branches with positive posterior weight share an optimal operation. Pairwise intersections of the sets of optima generally do not ensure a nonempty common intersection. Different messages may use different optimal operations. Applying the same argument to the merger of all messages gives the strict-gain criterion. [Five-qubit feedback](MODELS.en.md#five)

<a id="qubit"></a>

### Qubit example: Degeneracy of optimal work-extraction operations and square-root response

A qubit of gap $`\varepsilon`$ is prepared in its ground or excited state with equal probability, and the environment retains the preparation label. The mean state is maximally mixed. The identity and the flip are both optimal without feedback and both yield zero work. Let two equiprobable messages give conditional excitation probabilities $`1/2+\delta`$ and $`1/2-\delta`$, where $`0\lt\delta\lt1/2`$.

| Message | Conditional excitation probability (δ = 0.01) | Optimal extraction operation | Conditional mean work (gap units) |
|---|---:|---|---:|
| Positive | 51% | Flip | 0.02 |
| Negative | 49% | Identity | 0 |

For the parameters in the table, applying the flip only for the positive message yields a mean work of 0.01 gap units. With $`h`$ denoting the binary entropy in nats,

```math
G=\varepsilon\delta,\qquad B=\log 2-h(1/2+\delta)=2\delta^2+O(\delta^4).
```

Thus $`G\sim\varepsilon\sqrt{B/2}`$. The messages distinguish operations that are degenerate at the optimum for the mean state. The work gain is first order in the posterior displacement, whereas the information cost is second order.

<a id="coefficients"></a>

### Proof sketch of Theorem 4 and leading coefficients

**Decomposition of the gain.** Fix $`K_0\in\mathcal K(\sigma)`$. The feedback gain is the posterior average of $`\operatorname{Tr}(K_0 M)-P(M)`$. For each posterior state, first minimize the final energy among the operations optimal without feedback, then extend the minimization to all unitaries. The second improvement $`\min_{K\in\mathcal K(\sigma)}\operatorname{Tr}(KM)-P(M)`$ is bounded above by a constant times $`D(M\Vert\sigma)`$ throughout the posterior hull. On the support of the mean state, sorting within each eigenspace leaves only a second-order correction from mixing distinct eigenspaces. Pinsker's inequality and compactness away from the mean state give a uniform bound.

**Linear response.** The first step gives zero gain. The absence of a common optimum guarantees a strictly positive gain on at least one branch. The exact slope is

```math
C=\sup_{M\in\operatorname{conv}\{\rho_x\},\ M\ne\sigma}
\frac{\operatorname{Tr}(K_0 M)-P(M)}{D(M\Vert\sigma)}.
```

The supremum of this ratio gives a pointwise upper bound. Conversely, for any attainable posterior state $`M`$, let a label posterior $`\pi`$ realizing it occur with small probability $`a`$ and use $`(p-a\pi)/(1-a)`$ for the other posterior. This encoding preserves the prior, costs $`aD(M\Vert\sigma)+O(a^2)`$ and gives a gain of at least $`a[\operatorname{Tr}(K_0 M)-P(M)]`$. Taking the small-budget limit before the supremum over the entire attainable hull gives the stated slope. Rare messages with posteriors far from the mean can therefore affect the leading coefficient.

**Square-root response.** Let $`T`$ be the real linear span of $`\rho_x-\sigma`$. On the support of the mean state, use the relative-entropy metric $`g(A,B)=\operatorname{Tr}(A\,\mathrm d\log_\sigma[B])`$. For each minimizing observable without feedback, define $`b_K\in T`$ by $`g(b_K,A)=-\operatorname{Tr}(KA)`$. The radius of the smallest enclosing ball of these vectors is

```math
r_{\ast}=\min_{b\in T}\max_{K\in\mathcal K(\sigma)}\lVert b_K-b\rVert_g.
```

Since the posterior displacements have zero mean, the expected gain from the first step is bounded by this radius times the expected metric norm of the displacement. The local expansion of relative entropy, compactness and Jensen's inequality, together with the uniform bound on the second improvement, give an upper bound of $`r_{\ast}\sqrt{2B}+O(B)`$.

For attainability, express the center as a convex combination of finitely many contact points. With these weights, displace $`\sigma`$ a distance $`u`$ along each unit direction from the center to a contact point. The displacements average to zero, the selection gain is $`u r_{\ast}`$ and the information cost is $`u^2/2+O(u^3)`$. The linear map from zero-sum changes in label probabilities to state displacements admits a right inverse on its image. Strict positivity of the prior thus ensures feasibility for sufficiently small displacements. The coefficient of $`\sqrt B`$ is therefore $`\sqrt2\,r_{\ast}`$. [Coefficients, bounds and attainability](paper/information.tex)

[![Left: the optimal extraction operation changes as the axial polarization crosses its mean. Right: gains for two readouts of the same qutrit channel.](figures/feedback.png)](figures/feedback.pdf)

**Qutrit example.** The two readouts in the [qutrit model](MODELS.en.md#readout) implement the same channel and both give a full-record gain of $`2/17`$. At a budget of $`10^{-6}`$ nat, the equiprobable axial encoding in the figure yields about 210.6 times the optimal transverse gain. The ratio from the [feasible encodings at 121 budgets](data/reports.csv) is 210.575834…, a lower bound on the ratio of the two optimal gains. The [separately optimized readouts at five budgets](MODELS.en.md#optima) give a ratio of 210.575864… at the same budget. Both ratios use the optimal transverse gain as the denominator.

<a id="late-records"></a>

### Corollary 2: Late-time feedback gain on a fixed prefix

**Conditions and statement.** Under pointwise relaxation in Theorem 1, fix the length $`m`$ of a prefix $`S`$. At all sufficiently late times, $`\lVert X_m(t)\rVert_\infty\le(1-2q)/2`$, so the [minimum population gap between adjacent shells](#passivity) is at least $`a_m`$. Unitaries optimal without feedback can rotate only within energy shells. The unique minimizing final-energy observable is $`H_m`$, i.e., $`\mathcal K(\rho_m(t))=\{H_m\}`$. For every finite classical message preserving the mean $`\sigma=\rho_m(t)`$, [Section 6, Corollary 2](paper/information.tex) gives

```math
0\le G_Y\le\frac{I(S{:}Y)}{2a_m},\qquad a_m=\frac{(1-2q)q^{m-1}}{2}.
```

**Proof.** The positive operator $`\sigma+a_m H_m`$ remains passively ordered. For each $`K=V^\dagger H_m V`$, spectral sorting gives

```math
\operatorname{Tr}[(K-H_m)\sigma]\ge\tfrac12 a_m\lVert K-H_m\rVert_{\rm HS}^2.
```

For each posterior state $`M`$, Cauchy–Schwarz and completion of the square give $`\mathcal W(M)\le\lVert M-\sigma\rVert_{\rm HS}^2/(2a_m)`$. The positive and negative parts of a traceless Hermitian difference have equal trace norm. Together with Pinsker's inequality, this yields $`\lVert M-\sigma\rVert_{\rm HS}^2\le\lVert M-\sigma\rVert_1^2/2\le D(M\Vert\sigma)`$. Averaging over the posteriors and using passivity of the mean state gives the claim.

**Uniformity and order of limits.** At fixed $`m`$, the bound is uniform over all sufficiently late times and all records. The coefficient $`1/(2a_m)`$ grows with prefix length. The leading-order classification instead fixes such a time $`t`$ and a finite record before taking $`B\downarrow0`$. By Theorem 4 the optimal gain is either identically zero at all budgets or linear to leading order. The remainder in this fixed-record expansion need not be uniform in time. A joint limit in time and budget requires separate analysis.

<a id="recovery"></a>

## Supplementary result: Information costs of near-full and exact recovery in a three-angle spin model

**Problem and limit.** In this section $`t`$ denotes the angular amplitude, and the preparation varies with it. The objective is to determine the minimum mutual information required to recover a prescribed fraction of the work lost by discarding a record in the small-angle limit. Theorem 4 instead concerns a small-budget limit at fixed preparation.

Let $`Z=0,+1,-1`$ have probabilities $`1-p,p/2,p/2`$, respectively, with $`0\lt p\lt1`$ fixed. The environment retains the label $`Z`$, and the rotation angle is $`tZ`$. Let $`L(t)`$ denote the work lost by discarding the complete record, equal to $`G_Z`$. Define $`I_\eta(t)`$ as the minimum system–message mutual information over finite classical encodings $`Z\to Y`$ that recover at least $`\eta L(t)`$. For the spin-$`n/2`$ model below, fix $`n\ge4`$ and take $`t\downarrow0`$. Then

| Recovery target | Minimum mutual information |
|---|---|
| Any fixed $`0\lt\eta\lt1`$, including 50%, 90%, 99% and 99.999% | $`I_\eta(t)=\Theta(t^4)`$ |
| Exactly 100% | $`I_1(t)=I(S{:}Z)=\Theta(t^2)`$ |

Thus $`I_1(t)/I_{0.99}(t)=\Theta(t^{-2})`$. If the message records only whether a rotation occurred, the recovered fraction tends to one as the angular amplitude vanishes. Exact recovery also requires distinguishing the direction of rotation. A target fraction tending to one as the angular amplitude vanishes requires specifying the relative rates of the two limits.

### Preparation and proof sketch

**Conditional states.** The ground space is two-dimensional. The excited shell has unit gap and carries spin $`n/2`$. Let $`f_j`$ be the normalized symmetric basis vector with $`j`$ excitations and $`R_\theta`$ a real planar rotation through $`\theta/2`$. Set $`\psi_\theta=R_\theta^{\otimes n}f_0`$, $`\phi_\theta=R_\theta^{\otimes n}f_n`$ and $`c=1/(2n+3)`$. The conditional state is

```math
\rho_\theta=\tfrac{c}{2} I_2\oplus c\left(2I_{n+1}+\psi_\theta\psi_\theta^\dagger-\phi_\theta\phi_\theta^\dagger\right).
```

**Exact recovery.** Spectral sorting maps a two-dimensional subspace of the excited shell to the ground space. For angle $`\theta`$, an optimal subspace must contain $`\psi_\theta`$ and be orthogonal to $`\phi_\theta`$. For any two distinct small angles, $`\lvert\langle\psi_\theta,\phi_{\theta'}\rangle\rvert=\lvert\sin((\theta-\theta')/2)\rvert^n\gt0`$. Hence no two branches admit a common optimal operation. By the lossless-encoding criterion, exact recovery requires the message to determine the label uniquely and costs $`I(S{:}Z)`$.

**Mutual information estimate.** Set $`x=\sin^2(t/2)`$ and $`N=\binom{n}{2}`$. Each posterior on the labels is determined by $`m=\mathbb E[Z\mid Y]`$ and $`r=\mathbb E[Z^2\mid Y]`$. The odd and even components of the posterior state relative to the mean have coefficients $`m`$ and $`r-p`$ in matrix directions of norms $`\Theta(\sqrt{x})`$ and $`\Theta(x)`$, respectively. These directions are orthogonal in the Hilbert–Schmidt inner product, and the smallest eigenvalues of all states have a uniform positive lower bound. The quadratic expansion of relative entropy gives

```math
I(S{:}Y)\asymp x\,\mathbb E[m^2]+x^2\,\mathbb E[(r-p)^2].
```

The full record $`Y=Z`$ costs $`\Theta(x)`$ in mutual information. Recording only whether a rotation occurred, i.e., taking $`Y=Z^2`$, gives $`m=0`$ and costs $`\Theta(x^2)`$.

**Upper bound for near-full recovery.** For the nonzero rotations, the plane spanned by $`\psi_t,\psi_{-t}`$ leaves a residual work loss of $`O(x^{n-1})`$. The projection estimate below gives $`L(t)\sim cNp(1-p)x^2`$ for the loss from discarding the entire record. Since $`n\ge4`$, the ratio of the residual to the full loss tends to zero. This encoding therefore attains the target for any fixed $`0\lt\eta\lt1`$ at sufficiently small angles.

**Lower bound for near-full recovery.** If the information cost is $`o(x^2)`$ along a sequence of angular amplitudes tending to zero, then the posterior $`(m,r)`$ converges in probability to the prior $`(0,p)`$. Conditional on a message, the residual work loss is the following minimum over rank-two orthogonal projections $`Q`$ in the excited shell:

```math
c\min_Q\mathbb E\!\left[\lVert(I-Q)\psi_{tZ}\rVert^2+\lVert Q\phi_{tZ}\rVert^2\mid Y\right].
```

Near the prior, the first three coordinates of $`\psi_{tZ}`$ are $`1-nxZ^2/2`$, $`\sqrt{nx}Z`$ and $`\sqrt N x Z^2`$ to their first nontrivial orders. The leading term in the projection loss for the optimal plane is

```math
cN x^2\min_{a,b}\mathbb E[(Z^2-a-bZ)^2\mid Y].
```

The minimum mean squared error results from approximating the third coordinate by a linear combination of the first two. In a neighborhood of the prior, all three branch weights are bounded away from zero. Projection onto the first two basis vectors already gives a loss of $`O(x^2)`$. The distances of $`f_0`$ and $`f_1`$ from an optimal plane are therefore $`O(x)`$ and $`O(\sqrt{x})`$, respectively, the latter estimate following from the difference of the two nonzero-angle branches. Hence the leading approximation to the third coordinate on the optimal plane has the form $`\sqrt N x(a+bZ)`$. Conversely, the plane spanned by $`f_0+\sqrt N x a f_2`$ and $`f_1+\sqrt{N x/n}\,b f_2`$ realizes this approximation. Higher coordinates and the projection of $`\phi_{tZ}`$ contribute only at higher orders.

At the prior, the minimum mean squared error is $`p(1-p)`$, giving the stated asymptotic loss from discarding the full record. The error is continuous near the prior, the remainder is uniformly $`o(x^2)`$ in that neighborhood, and the loss is nonnegative on the remaining posteriors. The recovered fraction along any such low-cost sequence therefore tends to zero. Together with the upper bound and $`x\sim t^2/4`$, this gives the two asymptotic information costs.

## Discussion and reproduction

[Section 7](paper/context.tex) characterizes local irreversibility in terms of single-copy unitary work extraction. Under the pointwise relaxation hypothesis of Theorem 1, global single-copy ergotropy is conserved, whereas the single-copy ergotropy without feedback eventually vanishes on each fixed finite region. Open problems include the dependence of recovery velocity on transport in interacting chains and the conditions under which local circuits can attain the depth lower bound from the control range up to a constant factor.

For single-copy ergotropy and measurement-based feedback, see [Allahverdyan et al. (2004) and Francica et al. (2017)](paper/references.bib). [Reproduction](REPRODUCE.md) · [Independent calculation](src/checks.py) · [Numerical residuals](data/checks.txt)
