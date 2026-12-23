# 全局可提取功守恒，局域取功为何消失？

[项目首页](README.md) · [English](THEORY.en.md) · [模型与数据](MODELS.md) · [复算](REPRODUCE.md)

综合论文：[Conserved Global Ergotropy and Diverging Costs of Local Work Recovery](paper/main.pdf) · [LaTeX](paper/main.tex)

[核心热化](#relaxation) · [最终被动](#passivity) · [极限次序](#limits) · [范围与深度](#costs) · [增长下界](#bounds) · [均匀链](#chain) · [稀疏回返](#counterexample)

[信息辅助界](#joint) · [信息响应三分](#response) · [单比特例子](#qubit) · [精确系数](#coefficients) · [晚时记录](#late-records) · [近全与全恢复](#recovery)

在[均匀 XX 链](MODELS.md#chain)的 256 站计算中，最初只控制前三站就能取出全局基准的 75%。到 $`t=20`$，前 32 站已取不出功，取回一半至少要控制 39 站。每条占据串在各时刻的概率却始终相同。对固定前缀，决定取功量的是两个相干模式在其中张成的面积。[逐时数据](data/radii.csv)

<a id="global"></a>

## 全局守恒的是哪一个量？

[论文 §1](paper/main.tex) 先结束存储、关闭相互作用，再对单份态 $`M`$ 施加循环幺正。以 $`H`$ 为裸哈密顿量，最低末能量 $`P`$ 与可提取功（ergotropy）分别为

```math
P(M)=\min_{K=V^\dagger H V}\operatorname{Tr}(KM),\qquad
\mathcal W(M)=\operatorname{Tr}(HM)-P(M).
```

把态的本征值从大到小配给从低到高的能级，就得到 $`P(M)`$。若 $`\mathcal W(M)=0`$，称该态被动。这里计量平均裸能量下降，制备、测量、擦除、开关和控制成本另计；取功时只用已有站点，不重置、不添副本、不再等待。下文取自然对数，比特能隙与 $`\hbar`$ 均为 1。

**有限盒与半链前缀。** 记 $`\mathcal W^{[L]}(t)`$ 为整个 $`L`$ 站盒的功，$`\mathcal W_m(t)`$ 为半无限链前 $`m`$ 站的功。守裸能量的幺正存储保持整盒的平均能量和谱，因而对每个包含初始扰动的盒子、每个时刻都有 $`\mathcal W^{[L]}(t)=\mathcal W^{[L]}(0)`$。这一步无需热化或额外的局域性假设。在下述热背景上，增加可控热站不会降低初始功，而初始功不超过核心相对熵除以逆温度。因此极限存在：

```math
\mathcal W_{\rm global}(t)=\lim_{L\to\infty}\mathcal W^{[L]}(t)
=\sup_m\mathcal W_m(0)=:\mathcal W_{\ast}.
```

假设 $`\mathcal W_{\ast}\gt0`$。孤立的初始核心本身仍可被动。计算局域态时，先在固定时间、固定区域上取热力学极限；以下长时结论针对所得半链。

<a id="relaxation"></a>

## 定理 1：为什么只检验初始核心就能判断任意固定区域？

[论文 §2](paper/dynamics.tex) 考虑裸哈密顿量 $`H_0=\sum_j n_j`$ 的比特半链，$`n_j`$ 是激发数。热乘积态 $`\omega`$ 在前 $`m`$ 站的限制为 $`\Omega_m=\operatorname{diag}(1-q,q)^{\otimes m}`$，其中 $`0\lt q\lt1/2`$、$`\beta=\log[(1-q)/q]`$。初态为 $`\rho_C\otimes\Omega_{C^c}`$，有限前缀 $`C`$ 包含**全部初始扰动**，且 $`[\rho_C,H_C]=0`$。存储动力学固定、自主且守能。假设极限演化 $`\alpha_t`$ 是保持热背景的粒子数协变自同构群，在热态希尔伯特空间上诱导强连续幺正群 $`U_t`$。

用 $`E_m`$ 对前缀外取热平均。这是热内积 $`\langle A,B\rangle_\omega=\omega(A^\dagger B)`$ 下到有限维局域算符空间的正交投影。写成相对热背景的扰动：

```math
x=\Omega_C^{-1}\rho_C-I,\qquad X_m(t)=E_m U_t x,\qquad
\rho_m(t)=\Omega_m(I+X_m(t)).
```

下列三个条件在 $`t\to\infty`$ 时等价：

1. 初始核心的**联合态**按迹范数趋于 $`\Omega_C`$。
2. 单个归一化回返振幅 $`g(t)=\langle x,U_t x\rangle_\omega/\lVert x\rVert_{2,\omega}^2`$ 趋于零。
3. 每个固定前缀的联合态 $`\rho_m(t)`$ 按迹范数趋于 $`\Omega_m`$。

**证明关键。** 回返振幅的分子是核心观测量 $`x`$ 相对热均值的偏差。自主群使 $`\langle U_s x,U_t x\rangle_\omega`$ 只依赖 $`t-s`$。若回返衰减，对 $`x`$ 的任意有限个时间平移的线性组合，重叠也趋零。取闭包，正交补又无贡献，故 $`U_t x`$ 弱趋零。有限秩投影把弱收敛变为范数收敛，因而 $`X_m(t)\to0`$。只测某个单站的温度通常不足以检验整个核心。

<a id="passivity"></a>

### 固定前缀最终精确被动

对每个前缀，相对熵 $`D`$ 给出连续上界，后面还将用它估计增长速度：

```math
0\le\beta\mathcal W_m(t)\le D(\rho_m(t)\Vert\Omega_m)
\le\log\!\left(1+\lVert X_m(t)\rVert_{2,\omega}^2\right).
```

逐时热化给出更强的结论：对每个固定的 $`m`$，存在有限的 $`t_m`$，使所有 $`t\ge t_m`$ 的**无反馈单份可提取功精确为零**。 扰动中性，即 $`[X_m(t),H_m]=0`$。令 $`\varepsilon=\lVert X_m(t)\rVert_\infty`$，第 $`k`$ 个能壳中各本征值落在 $`q^k(1-q)^{m-k}[1-\varepsilon,1+\varepsilon]`$ 内。固定维数下 $`\varepsilon\to0`$，最终

```math
\varepsilon\lt1-2q\quad\Longrightarrow\quad
(1-q)(1-\varepsilon)\gt q(1+\varepsilon).
```

于是低一壳的最小本征值严格大于高一壳的最大本征值。跨壳已按被动态排序，壳内如何排列都不改变能量。任何固定有限区域都包含在某个固定前缀中，其操作可以在其余站点上补恒等，所以也最终被动；各区域的起始时刻可不同。

**时间密度版本。** 若只要求每个固定误差容限下的例外时长占 $`[0,T]`$ 的比例趋零，三个条件仍等价，且等价于 $`x`$ 的谱概率测度 $`\mu`$ 无原子：$`g`$ 是其傅里叶变换，$`\lvert g\rvert^2`$ 的时间均值趋于原子质量的平方和。此时对每个固定前缀，精确被动只保证在密度一的时刻集合上成立，仍可有任意晚的例外。

<a id="limits"></a>

### 引理 1：扩大范围和等待长时的次序

与整盒守恒不同，[引理 1](paper/dynamics.tex) 另假设 $`\alpha_t`$ 是准局域自旋代数（局域算符的算子范数闭包）上的粒子数协变自同构，此时每个固定 $`t`$ 都有 $`\sup_m\mathcal W_m(t)=\mathcal W_{\ast}`$；再加上逐时热化，先扩大前缀和先等到长时分别给出

```math
\lim_{t\to\infty}\lim_{m\to\infty}\mathcal W_m(t)=\mathcal W_{\ast},\qquad
\lim_{m\to\infty}\lim_{t\to\infty}\mathcal W_m(t)=0.
```

<a id="costs"></a>

## 取回固定比例的功，需要多大范围和多深的电路？

固定 $`0\lt\eta\lt1`$，目标为 $`\eta\mathcal W_{\ast}`$。两种任务都先考察无反馈控制，若目标不可达则代价记为无穷。

- **范围** $`R_\eta(t)=\min\{m:\mathcal W_m(t)\ge\eta\mathcal W_{\ast}\}`$。允许在前缀上施加任意幺正。
- **深度** $`D_\eta(t;\ell)`$。末次任意幺正只作用于前 $`\ell`$ 站，$`\ell`$ 固定。此前所需的最少层数就是深度，每层由互不重叠的最近邻守能双比特门组成。

设预处理为 $`U`$、末次操作为 $`V`$。把 $`VU`$ 换成 $`U^\dagger VU`$ 不改变取功量，因为追加的逆操作守能。所得操作支撑在反向因果锥内，每层至多向右扩一站。于是[定理 1](paper/dynamics.tex) 给出

```math
R_\eta(t)\longrightarrow\infty,\qquad
D_\eta(t;\ell)\ge [R_\eta(t)-\ell]_+\longrightarrow\infty,
\qquad [a]_+=\max(0,a).
```

每个固定前缀最终都低于目标，故最短成功前缀必须越过它。因果锥只给深度下界；在时间密度热化下，两种发散也按时间密度理解。以开头的有限链为例，$`t=20`$ 时若只在前 4 站读出，恢复一半至少需 $`39-4=35`$ 层；[77 个串行门](data/decoder.csv)已能取回 57.94%。

<a id="bounds"></a>

## 定理 2：没有热化速率，仍能给出哪些增长下界？

[论文 §3](paper/bounds.tex) 以固定单位计时，令 $`h(q)=-q\log q-(1-q)\log(1-q)`$。仅假设定理 1 的**逐时**核心热化，以下不等式在时间密度意义下成立：对每个 $`0\lt v\lt1/[2h(q)]`$ 和某个 $`c_{\ast}\gt0`$，

```math
R_\eta(t)\ge v\log\log t,\qquad
D_\eta(t;\ell)\ge c_{\ast}\sqrt{\frac{\log t}{\log\log t}}.
```

更精确地，在 $`[T,2T]`$ 内，$`R_\eta(t)\le v\log\log T`$ 的总时长至多为 $`T^{o(1)}`$。若 $`d_T^2\log(2+d_T)=o(\log T)`$，则 $`D_\eta(t;\ell)\le d_T`$ 的总时长也满足同一上界。取更大的 $`d_T=c\sqrt{\log T/\log\log T}`$、$`c\gt0`$ 充分小时，例外时长至多为 $`O(T^{1/2})`$。

**两种计数方法。** 相隔足够久的归一化扰动几乎正交。因此，在一组间隔足够大的时刻中，一个固定检测方向能与扰动显著重叠的次数有统一上界。

- 对范围，典型热能壳中的中性算符空间维数至多为 $`(m+1)\exp[2m(h(q)+e_a)]`$，其中壳宽参数 $`a\downarrow0`$ 时 $`e_a\to0`$。用固定精度的网覆盖其单位球，即可限制成功时长。
- 对深度，直接数反向锥内能以固定精度区分的电路：可放门的位置只有 $`O_\ell((1+d)^2)`$ 个，覆盖数至多为 $`\exp[C(1+d)^2\log(2+d)]`$。这给出比单用因果锥更强的下界。

**独立的谱条件。** 若 $`\mu`$ 几乎处处的下局部维数满足

```math
\liminf_{a\downarrow0}\frac{\log\mu([E-a,E+a])}{\log a}\ge\delta\gt0,
```

则对每个 $`0\lt v\lt\delta/[2h(q)]`$，两种代价在时间密度意义下均至少为 $`v\log t`$。这一结论直接利用谱测度对小区间的质量控制，无需另设逐时衰减。

<a id="chain"></a>

### 均匀 XX 半链：取功范围可以线性增长

[论文 §4，命题 1](paper/chain.tex) 取 $`q=1/4`$、相干强度 $`s=2/3`$ 和单位跃迁。全局基准为 $`1/24`$。给定前缀长度，两个相干模式在前缀内张成的面积决定可提取功。半链方程给出 $`R_{1/2}(t)/t\to1.9676364\ldots`$。对四站读出，反向因果锥给下界，两次近邻旋转序列把前缀内的模式送回前两站，给出构造性上界：

```math
[R_{1/2}(t)-4]_+\le D_{1/2}(t;4)\le 2\max\{4,R_{2/3}(t)\}.
```

每个有限时刻都能以有限深度取回一半。由于两个范围都随时间线性增长，$`D_{1/2}(t;4)=\Theta(t)`$；这确定了增长阶，未确定深度的斜率。[单链推导与速度表](MODELS.md#chain) · [四站读出构造](MODELS.md#depth) · [双臂模型的另一种速度](MODELS.md#front)

[![左：固定前缀可取出的功占比。右：256 站半功范围与半链理论斜率。](figures/recovery.png)](figures/recovery.pdf)

<a id="counterexample"></a>

### 定理 3：稀疏回返排除跨模型的统一逐时速率

固定目标份额 $`\eta`$ 和有限读出宽度 $`\ell`$，要求[读出容量](MODELS.md#chain)严格超过目标：$`C_{\ell-2}\gt\eta`$。[论文 §5](paper/counterexample.tex) 对**每个预先指定**的 $`f(t)\to\infty`$ 构造**一条固定**的近邻 XX 链，满足 $`\inf_j J_j\gt0`$。每个固定前缀均逐时热化，却有一列稀疏时刻 $`t_k\to\infty`$ 使

```math
\frac{R_\eta(t_k)+D_\eta(t_k;\ell)}{f(t_k)}\longrightarrow0.
```

构造保留谱测度的傅里叶衰减，同时让传播相位在选定时刻接近复杂度较低的三次相位。此时两个模式可近似限制在较短前缀内，再用近邻守能旋转送回读出端。加权多项式范数比较保证跃迁强度有统一正下界。同一条链还可使 $`\log R_\eta/\log t`$ 和 $`\log D_\eta/\log t`$ 在时间密度意义下都趋于 1。逐时发散、绝大多数时刻的下界与稀疏时刻的慢增长因此可以并存。

<a id="joint"></a>

## 推论 1：有限信息能替代更大的控制区吗？

若信息预算始终比阈值低一个固定正量，即使消息能决定整套操作，恢复范围和最小深度仍要发散。

<a id="balance"></a>

### 总取功量的相对熵恒等式

在区域 $`R`$ 上，设有限消息 $`Y`$ 对应的条件态 $`M_y`$ 平均为 $`\rho_R`$，按消息施加幺正后为 $`M'_y`$。令 $`\tau_R=e^{-\beta H_R}/Z_R`$，$`\beta\gt0`$。由 $`D(M\Vert\tau_R)=\beta\operatorname{Tr}(H_R M)-S(M)+\log Z_R`$ 及幺正保熵，[论文 §1](paper/main.tex) 得到

```math
\beta\overline W=D(\rho_R\Vert\tau_R)+I(R{:}Y)-\sum_y p_y D(M'_y\Vert\tau_R).
```

末项是操作后剩余的平均非平衡自由能乘以 $`\beta`$。若消息只来自对外部 $`F`$ 的测量，数据处理给出 $`I(R{:}Y)\le I(R{:}F)`$；另存的制备记录可以携带更多信息。互信息以 nat 计。

### 绝对目标要求多大的信息预算？

[论文 §3，推论 1](paper/bounds.tex) 允许预处理和末次幺正都依消息选择。消息保持区域平均态不变，且 $`I(R{:}Y)\le B_0\lt\beta\eta\mathcal W_{\ast}`$。深度为 $`d`$ 时，预算必须在覆盖**所有消息分支反向锥的同一块区域**上计算，例如前 $`\ell+d`$ 站。成功必须满足

```math
D(\rho_R\Vert\Omega_R)\ge\beta\eta\mathcal W_{\ast}-B_0\gt0.
```

因此定理 1 的代价发散和定理 2 的范围下界仍成立。对更强的深度界，比较同一预处理作用在条件输入和平均输入上的读出态 $`s_y,b_y`$。数据处理给出 $`\sum_y p_y D(s_y\Vert b_y)\le B_0`$。若所有 $`b_y`$ 都足够接近满秩热态，就无法达到目标；故必有一种无消息预处理留下可检测的偏差，仍可用电路覆盖计数。达到阈值只是绕开这些下界的必要条件。

恒等式约束的是**总取功量**。无消息最优操作后也可能剩余自由能，因此相对它的**额外增益**一般不受 $`I(R{:}Y)/\beta`$ 限制。[两比特对照](MODELS.md#joint-gain)

<a id="response"></a>

## 定理 4：固定记录的小预算信息响应三分（A 线）

[论文 §6](paper/information.tex) 固定有限维系统 $`S`$、哈密顿量 $`H`$、有限记录 $`X`$、正先验 $`p_x`$ 和分支态 $`\rho_x`$。平均态为 $`\sigma=\sum_x p_x\rho_x`$。只优化经典随机编码 $`X\to Y`$，不改变原测量。记 $`q_y=\Pr(Y=y)`$、$`\pi_x^y=\Pr(X=x\mid Y=y)`$、$`M_y=\sum_x\pi_x^y\rho_x`$。后验必须还原标签先验 $`\sum_y q_y\pi^y=p`$，这样才能取 $`\Pr(Y=y\mid X=x)=q_y\pi_x^y/p_x`$。只还原平均态未必足够。预算计量系统与消息的互信息，而非消息长度或 $`I(X{:}Y)`$。

```math
I_Y=I(S{:}Y)=\sum_y q_yD(M_y\Vert\sigma),\qquad
G_Y=\sum_y q_y\mathcal W(M_y)-\mathcal W(\sigma).
```

令 $`\mathcal V(B)=\sup_{I_Y\le B}G_Y`$，$`\mathcal K(M)`$ 为达到 $`P(M)`$ 的全部末能量可观测量 $`K=V^\dagger HV`$。称 $`\mathcal K(\sigma)`$ 中的元素为盲最优可观测量。下表三种情形互斥且穷尽，后两行取 $`B\downarrow0`$。

| 原始分支上的判据 | 最优增益 |
|---|---|
| 全部分支共享一个最优操作 | 对所有预算恒为零 |
| 无共同最优操作，但在每个分支上所有盲最优操作给出相同末能量 | $`CB+o(B)`$，$`0\lt C\lt\infty`$ |
| 在某个分支上，两个盲最优操作给出不同末能量 | $`r_{\ast}\sqrt{2B}+O(B)`$，$`r_{\ast}\gt0`$ |

**一份具体的报告能保留多少价值？** 相对无消息，严格增益等价于全部正概率消息态没有共同最优操作。相对完整记录，损失为

```math
G_X-G_Y=\sum_y q_y\min_{K=V^\dagger HV}\sum_x\pi_x^y
\left[\operatorname{Tr}(K\rho_x)-P(\rho_x)\right].
```

方括号非负。要无损地合并分支，每条消息下所有正权重分支必须共享**同一个**最优操作；两两有交集不够，不同消息则可用不同操作。[五比特反馈](MODELS.md#five)

<a id="qubit"></a>

### 为什么一个微弱信号就能产生平方根收益？

一个能隙为 $`\varepsilon`$ 的比特等概率制备在基态或激发态。环境记录制备标签。没有消息时，保持不动与翻转都只能取出零功。让两条等概率消息把激发概率更新为 $`1/2+\delta`$ 和 $`1/2-\delta`$，其中 $`0\lt\delta\lt1/2`$。

| 消息 | 条件激发概率（取 δ = 0.01） | 最优操作 | 条件平均功（能隙单位） |
|---|---:|---|---:|
| 正 | 51% | 翻转 | 0.02 |
| 负 | 49% | 保持不动 | 0 |

只在第一种情形翻转，平均即可取出 **0.01 个能隙**。记 $`h`$ 为以自然对数定义的二元熵，则

```math
G=\varepsilon\delta,\qquad B=\log 2-h(1/2+\delta)=2\delta^2+O(\delta^4).
```

所以 $`G\sim\varepsilon\sqrt{B/2}`$。微弱信息能区分原本并列最优的两个操作，使收益对后验偏移呈一阶变化，而信息成本是二阶的。

<a id="coefficients"></a>

### 两个非零首项系数从何而来？

任选 $`K_0\in\mathcal K(\sigma)`$。把后验上的收益分为两步：先在盲最优操作中重新选择，再允许任意操作。第二步的改进 $`\min_{K\in\mathcal K(\sigma)}\operatorname{Tr}(KM)-P(M)`$ 至多为常数乘 $`D(M\Vert\sigma)`$。原因是在平均态的等本征值块内可先排序，块间的混合只产生二阶修正。

**线性情形。** 第一步没有收益。精确斜率为

```math
C=\sup_{M\in\operatorname{conv}\{\rho_x\},\ M\ne\sigma}
\frac{\operatorname{Tr}(K_0 M)-P(M)}{D(M\Vert\sigma)}.
```

上确界遍及整个可达后验凸包。让实现 $`M`$ 的后验 $`\pi`$ 以小概率 $`a`$ 出现，另一后验取 $`(p-a\pi)/(1-a)`$，即可保持先验。代价为 $`aD(M\Vert\sigma)+O(a^2)`$，所以罕见而远离平均态的消息也参与决定斜率。

**平方根情形。** 令 $`T`$ 为 $`\rho_x-\sigma`$ 的实线性张成空间。在平均态的支撑上使用相对熵的二阶型 $`g(A,B)=\operatorname{Tr}(A\,\mathrm d\log_\sigma[B])`$。令 $`b_K\in T`$ 满足 $`g(b_K,A)=-\operatorname{Tr}(KA)`$。首项由最小包围球的半径决定：

```math
r_{\ast}=\min_{b\in T}\max_{K\in\mathcal K(\sigma)}\lVert b_K-b\rVert_g.
```

球心是若干接触点的凸组合。按这些权重，从平均态 $`\sigma`$ 出发，沿球心指向各接触点的方向分别偏移 $`u`$，平均偏移为零，选择收益为 $`u r_{\ast}`$，成本为 $`u^2/2+O(u^3)`$。正先验允许把这些偏移还原为可行的标签后验。故 $`\sqrt B`$ 的系数为 $`\sqrt2\,r_{\ast}`$。[系数、上界与可达性](paper/information.tex)

[![左：轴向极化在平均态处出现最优操作切换。右：同一三能级信道的两种读出。](figures/feedback.png)](figures/feedback.pdf)

[三能级模型](MODELS.md#readout)中，两种读出的完整记录增益都是 $`2/17`$。在 $`10^{-6}`$ nat，图中轴向等概率方案的增益约为横向最优值的 **210.6 倍**。[121 档预算的可行方案](data/reports.csv)与[两侧分别优化的五档结果](MODELS.md#optima)对应不同的分子。

<a id="late-records"></a>

### 推论 2：晚时的固定前缀只剩两种响应

在定理 1 的逐时热化下，固定前缀 $`S`$ 的长度 $`m`$。充分晚时 $`\lVert X_m(t)\rVert_\infty\le(1-2q)/2`$，[相邻能壳间的最小布居差](#passivity)至少为 $`a_m`$。盲最优幺正只能在各壳内旋转，所以唯一的盲最优**可观测量**是 $`H_m`$，即 $`\mathcal K(\rho_m(t))=\{H_m\}`$。对所有保持平均态 $`\sigma=\rho_m(t)`$ 不变的有限经典报告，[论文 §6，推论 2](paper/information.tex) 给出

```math
0\le G_Y\le\frac{I(S{:}Y)}{2a_m},\qquad a_m=\frac{(1-2q)q^{m-1}}{2}.
```

由于 $`\sigma+a_m H_m`$ 仍按被动态排序，对每个后验 $`M`$ 用柯西–施瓦茨不等式再配方，得到 $`\mathcal W(M)\le\lVert M-\sigma\rVert_{\rm HS}^2/(2a_m)`$。差矩阵无迹，其正负部分迹范数相等，结合 Pinsker 不等式有 $`\lVert M-\sigma\rVert_{\rm HS}^2\le\lVert M-\sigma\rVert_1^2/2\le D(M\Vert\sigma)`$。对后验取平均即得上界。

**上界**在固定 $`m`$ 时对所有充分晚的时刻和记录一致，系数 $`1/(2a_m)`$ 随前缀长度增长。**首项分类**则先固定这样的 $`t`$ 和有限记录，再令 $`B\downarrow0`$：由定理 4，增益只能恒零或有线性首项。该展开不保证对时间一致，也不是联合极限。

<a id="recovery"></a>

## 补充结果：近全恢复和精确恢复为什么差两个幂次？

**只报是否发生旋转就能取回几乎全部损功；精确恢复还须分辨方向。** 这里 $`t`$ 改指转角幅度，随之改变的是制备。定理 4 则固定制备，只令信息预算趋零。

令 $`Z=0,+1,-1`$ 的概率依次为 $`1-p,p/2,p/2`$，固定 $`0\lt p\lt1`$。环境记录 $`Z`$，转角为 $`tZ`$。记 $`L(t)`$ 为忘记完整记录造成的功损 $`G_Z`$，$`I_\eta(t)`$ 为取回至少 $`\eta L(t)`$ 所需的最小系统与消息互信息。对下述自旋 $`n/2`$ 模型，固定 $`n\ge4`$，令 $`t\downarrow0`$：

| 恢复目标 | 最小互信息 |
|---|---|
| 任意预先固定的 $`0\lt\eta\lt1`$，包括 50%、90%、99% 和 99.999% | $`I_\eta(t)=\Theta(t^4)`$ |
| 精确恢复 100% | $`I_1(t)=I(S{:}Z)=\Theta(t^2)`$ |

因此 $`I_1(t)/I_{0.99}(t)=\Theta(t^{-2})`$。第一行要求目标比例固定；若目标随扰动减弱而趋于 100%，还须指定两者的相对速率。

### 制备与证明思路

基态二重简并，单位能隙的激发壳承载自旋 $`n/2`$。记 $`f_j`$ 为具有 $`j`$ 个激发的归一化对称基矢，$`R_\theta`$ 为实平面转角 $`\theta/2`$ 的旋转矩阵。置 $`\psi_\theta=R_\theta^{\otimes n}f_0`$、$`\phi_\theta=R_\theta^{\otimes n}f_n`$、$`c=1/(2n+3)`$。条件态为

```math
\rho_\theta=\tfrac{c}{2} I_2\oplus c\left(2I_{n+1}+\psi_\theta\psi_\theta^\dagger-\phi_\theta\phi_\theta^\dagger\right).
```

**精确恢复。** 谱排序把激发壳中的一个二维子空间送到基态。对角度 $`\theta`$ 最优的子空间必须包含 $`\psi_\theta`$ 且与 $`\phi_\theta`$ 正交。对两个不同的小角度，$`\lvert\langle\psi_\theta,\phi_{\theta'}\rangle\rvert=\lvert\sin((\theta-\theta')/2)\rvert^n\gt0`$，因此任意两个分支都不能合并。精确恢复必须保留完整标签，代价为 $`I(S{:}Z)`$。

**近全恢复。** 令 $`x=\sin^2(t/2)`$，$`N=\binom{n}{2}`$。任一消息后验由 $`m=\mathbb E[Z\mid Y]`$ 和 $`r=\mathbb E[Z^2\mid Y]`$ 决定。条件态相对平均态的奇、偶两部分分别正比于 $`m`$、$`r-p`$，对应的矩阵方向大小分别为 $`\Theta(\sqrt{x})`$ 和 $`\Theta(x)`$。各态保持一致满秩，故相对熵的二次展开给出

```math
I(S{:}Y)\asymp x\,\mathbb E[m^2]+x^2\,\mathbb E[(r-p)^2].
```

取 $`Y=Z^2`$ 时，$`m=0`$，故成本为 $`\Theta(x^2)`$。对发生旋转的分支，取 $`\psi_t,\psi_{-t}`$ 张成的二维子空间，只留下 $`O(x^{n-1})`$ 的功损。相比之下，完整损功满足 $`L(t)\sim cNp(1-p)x^2`$，故该消息能达到任意固定的不足 100% 的目标比例。

**为什么不能再降一阶？** 若成本为 $`o(x^2)`$，则后验 $`(m,r)`$ 依概率趋于先验 $`(0,p)`$。在先验附近，把 $`\psi_{tZ}`$ 的前三个分量展开至 $`1-nxZ^2/2`$、$`\sqrt{nx}Z`$、$`\sqrt N x Z^2`$，最优二维子空间的投影损失在首阶等于

```math
cN x^2\min_{a,b}\mathbb E[(Z^2-a-bZ)^2\mid Y].
```

这是用前两个分量逼近第三个分量的最小均方误差；其余分量与 $`\phi_{tZ}`$ 的投影只贡献高阶项。先验处最小均方误差为 $`p(1-p)`$，并在其附近连续。其余后验上的损失非负，因此这类消息无法消除固定正比例的功损。结合上界和 $`x\sim t^2/4`$ 即得两种尺度。

## 讨论与复算

[论文 §7](paper/context.tex) 把局域不可逆性落实为一个控制问题：全局资源仍在，而任何固定范围的控制者最终都无法单靠区内幺正取功。开放问题包括控制范围与输运的关系，以及局域电路何时能达到范围下界。关于单份可提取功与测量反馈，参见 [Allahverdyan 等（2004）与 Francica 等（2017）](paper/references.bib)。[复算步骤](REPRODUCE.md) · [独立计算脚本](src/checks.py) · [数值残差](data/checks.txt)
