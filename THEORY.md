# 信息响应、局域热化与恢复代价

[项目首页](README.md) · [English](THEORY.en.md) · [论文与证明（12 页）](paper/main.pdf) · [LaTeX](paper/main.tex) · [模型对照](MODELS.md) · [复算](REPRODUCE.md)

[三分定理](#response) · [单比特例子](#qubit) · [精确系数](#coefficients) · [热化定理](#relaxation) · [增长下界](#bounds) · [信息阈值](#joint) · [部分与精确恢复](#recovery)

<a id="balance"></a>

## 取功的操作定义与相对熵恒等式

存储结束并关闭相互作用后，单份态 $`\rho`$ 的可提取功（ergotropy）是循环幺正能实现的最大平均裸能量下降：

```math
\mathcal W(\rho)=\operatorname{Tr}(H\rho)-\min_U\operatorname{Tr}(HU\rho U^\dagger).
```

制备、测量、控制、擦除和开关成本另计。设消息 $`Y`$ 对应的条件态满足 $`\sum_y p_y\rho_{R\mid y}=\rho_R`$，按消息选择幺正后得到 $`\rho'_{R\mid y}`$。对于 $`\beta\gt 0`$ 和热态 $`\tau_R=e^{-\beta H_R}/Z_R`$，平均取功量满足

```math
\beta\overline W=D(\rho_R\Vert\tau_R)+I(R{:}Y)-\sum_y p_yD(\rho'_{R\mid y}\Vert\tau_R).
```

$`D`$ 为量子相对熵，互信息以 nat 计。末项是操作后剩余的平均非平衡自由能乘以 $`\beta`$。因此，即使两种读出的互信息相同，控制者能提取的功也可不同。这里的 $`\overline W`$ 是**总取功量**；评价消息的价值，还需减去无消息时的最优取功量。[恒等式推导](paper/main.tex)

Allahverdyan、Balian 与 Nieuwenhuizen（2004）研究了有限量子系统的最大可提取功；Francica 等（2017）研究了借助环境测量和反馈提高取功量。我们进一步固定环境记录，求解受互信息预算约束的最优反馈增益。[文献与出处](paper/references.bib)

<a id="response"></a>

## 1. 固定环境记录下的信息响应

固定有限维系统 $`S`$、哈密顿量 $`H`$ 和有限经典记录 $`X`$，各分支的先验 $`p_x\gt 0`$，平均态为 $`\sigma=\sum_x p_x\rho_x`$。只优化从 $`X`$ 到有限消息 $`Y`$ 的随机经典编码，量子测量保持不变。令 $`\rho_y`$ 为消息条件态，定义

```math
G_Y=\sum_y p_y\mathcal W(\rho_y)-\mathcal W(\sigma),\qquad
\mathcal V(B)=\sup_{X\to Y:\ I(S{:}Y)\le B}G_Y.
```

**定理 1.** 称使平均态 $`\sigma`$ 的末能量达到最小的幺正为无消息最优操作。以下三种情形互斥且穷尽：

| 原始分支上的判据 | 最优增益 |
|---|---|
| 全部分支共享一个最优操作 | 任意预算下均为零 |
| 无共同最优操作；对每个分支，所有无消息最优操作分别给出相同末能量 | $`CB+o(B)`$，其中 $`0\lt C\lt \infty`$ |
| 存在一个分支，使两个无消息最优操作给出不同末能量 | $`r_{\ast}\sqrt{2B}+O(B)`$，其中 $`r_{\ast}\gt 0`$ |

后两行取 $`B\downarrow0`$。平方根响应源于最优操作的简并：微弱的条件态偏移可使原本等价的操作产生一阶能量差，而互信息代价为二阶。[首项系数与证明](paper/information.tex)

**一份给定的报告什么时候有用？** 平均取功量严格提高，当且仅当所有正概率消息的条件态没有共同的最优操作。要保留原始记录的全部功价值，则要求每条消息合并的正概率分支共用一个最优操作，不同消息可以选择不同操作。这两个判断分别比较无消息和完整记录两个基准。[最优操作与剩余功损](paper/information.tex)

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

### 两个非零首项系数

令 $`K=U^\dagger H U`$，$`P(M)=\min_K\operatorname{Tr}(KM)`$，以 $`\mathcal K(M)`$ 表示达到最小值的全部末能量可观测量。在线性情形中，任选 $`K_0\in\mathcal K(\sigma)`$，则

```math
C=\sup_{M\in\operatorname{conv}\{\rho_x\},\ M\ne\sigma}
\frac{\operatorname{Tr}(K_0 M)-P(M)}{D(M\Vert\sigma)}.
```

上确界遍及所有可达后验态。最优编码可以低概率报告一个远离平均态的后验，因此只考察平均态附近的扰动不足以确定线性系数。

在平方根情形中，令 $`T`$ 为所有 $`\rho_x-\sigma`$ 张成的实线性空间。在平均态的支撑上，用相对熵的二阶型 $`g(A,B)=\operatorname{Tr}(A\,\mathrm d\log_\sigma[B])`$ 作为内积。对每个盲最优操作，令 $`b_K\in T`$ 满足 $`g(b_K,A)=-\operatorname{Tr}(KA)`$。首项由这些向量的最小包围球半径决定：

```math
r_{\ast}=\min_{b\in T}\max_{K\in\mathcal K(\sigma)}\|b_K-b\|_g.
```

若把平方根首项记为 $`A\sqrt B`$，则 $`A=\sqrt2\,r_{\ast}`$。半径大于零，恰好表示某个分支可以区分两个盲最优操作。证明给出达到首项的后验构造，并保持原始标签先验。[系数、上界与可达性](paper/information.tex)

![左：同一三能级信道的两种环境读出。右：均匀 XX 链中不同控制范围的可提取功。](figures/evidence.png)

**左图：同一信道的两种读出。** 三能级模型的两种环境测量给出相同的约化信道、分支谱和完整记录收益 $`2/17`$。在 $`10^{-6}`$ nat 下，轴向读出的一种可行编码（实线）获得的增益约为横向读出最优值（虚线）的 **210.6 倍**。两者的绝对增益均随预算趋零。[121 组预算与后验概率](data/reports.csv)

<a id="relaxation"></a>

## 2. 核心热化与局域取功范围

考虑等能隙比特半链，热背景为激发概率 $`0\lt q\lt 1/2`$ 的乘积态。初态为有限核心 $`C`$ 与其余热站的乘积；全部初始扰动位于 $`C`$，且 $`[\rho_C,H_C]=0`$。存储由固定的自主守裸能量动力学生成，保持热背景不变。先在固定时间和区域上取热力学极限，再取长时极限。

**定理 2.** 设全局初始可提取功的热力学极限 $`\mathcal W_{\ast}\gt 0`$。若整个初始核心的联合态随时间按迹范数趋于其热态，则每个固定前缀的联合态都趋于热态。对任意固定前缀长度 $`m`$、目标比例 $`0\lt \eta\lt 1`$ 和末端读出宽度 $`\ell\lt \infty`$，

```math
\frac{\mathcal W_m(t)}{\mathcal W_{\ast}}\longrightarrow0,\qquad
R_\eta(t)\longrightarrow\infty,\qquad D_\eta(t;\ell)\longrightarrow\infty.
```

$`R_\eta`$ 是取回 $`\eta\mathcal W_{\ast}`$ 所需的最短前缀长度。若最终幺正限于前 $`\ell`$ 站，$`D_\eta`$ 是此前所需的最少预处理层数。每层由互不重叠的最近邻守能双比特门组成，基准模型无反馈。由反向因果锥，$`D_\eta\ge\max(0,R_\eta-\ell)`$。[动力学假设与证明](paper/dynamics.tex)

**右图：均匀 XX 链。** 取 $`q=1/4`$、相干强度 $`s=2/3`$，任一时刻的整串占据分布均保持初值。局域功却随控制区对两个相干模式的覆盖程度而变。在这一制备下，$`R_{1/2}(t)/t\to1.9676364\ldots`$。图中为 256 站计算，极限速度由半链方程给出。[解析模型](paper/chain.tex) · [前缀功](data/prefix.csv) · [恢复范围](data/radii.csv) · [速度](data/speeds.csv)

<a id="bounds"></a>

## 3. 控制成本的增长下界与稀疏回返

**定理 3：时间密度下界。** 只假设定理 2 中的逐时热化，不指定其速率。存在正常数使下列界在时间密度意义下成立，即在 $`[T,2T]`$ 内违反下界的时长占比随 $`T\to\infty`$ 趋于零：

```math
R_\eta(t)\gtrsim\log\log t,\qquad D_\eta(t;\ell)\gtrsim\sqrt{\frac{\log t}{\log\log t}}.
```

另有独立的谱条件：若初始扰动的谱测度几乎处处具有至少为 $`\delta\gt 0`$ 的下局部维数，则对每个 $`0\lt v\lt \delta/[2h(q)]`$，两种成本在时间密度意义下均至少为 $`v\log t`$。这里 $`h(q)=-q\log q-(1-q)\log(1-q)`$。[定理 3 与证明](paper/bounds.tex)

**定理 4：逐时速率的限制。** 固定满足[读出容量条件](paper/chain.tex) $`C_{\ell-2}\gt \eta`$ 的有限宽度 $`\ell`$。对任意预先给定的发散函数 $`f(t)`$，可依该函数构造一条固定近邻链，使 $`\inf_j J_j\gt 0`$，每个固定前缀均逐时热化，而沿一列稀疏时刻 $`t_k\to\infty`$ 有

```math
\frac{R_\eta(t_k)+D_\eta(t_k;\ell)}{f(t_k)}\longrightarrow0.
```

因此，逐时发散与对所有链统一成立的逐时增长速率是两个不同的命题。[反例构造](paper/counterexample.tex)

<a id="joint"></a>

**推论 1：有限信息辅助控制。** 若有限消息保持可访问区的平均态不变，并满足 $`I(R{:}Y)\le B_0\lt \beta\eta\mathcal W_{\ast}`$，则即使预处理和最终幺正均可依消息选择，定理 2、3 的发散结论和下界仍成立。对电路，信息预算至少要覆盖完整反向因果锥。若要借助额外消息突破这些下界，预算至少须达到该阈值；达到阈值本身并不保证恢复成功。[推论与证明](paper/bounds.tex)

<a id="recovery"></a>

## 4. 补充结果：部分恢复与精确恢复的信息成本

**仅知道扰动是否发生，就可以恢复几乎全部损功。精确恢复还需要分辨扰动方向。** 这里研究一族随转角幅度 $`t`$ 改变的制备，区别于定理 1 中固定制备、只降低预算的极限。

### 恢复目标与尺度律

令 $`Z=0,+1,-1`$ 的概率依次为 $`1-p,p/2,p/2`$，固定 $`0\lt p\lt1`$。环境记录 $`Z`$，转角为 $`tZ`$。记 $`L(t)`$ 为忘记完整记录造成的功损，$`I_\eta(t)`$ 为取回至少 $`\eta L(t)`$ 所需的最小系统与消息互信息。对下述自旋 $`n/2`$ 模型，固定 $`n\ge4`$，令 $`t\downarrow0`$：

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

**部分恢复。** 令 $`x=\sin^2(t/2)`$，$`N=\binom{n}{2}`$。任一消息后验由 $`m=\mathbb E[Z\mid Y]`$ 和 $`r=\mathbb E[Z^2\mid Y]`$ 决定。条件态相对平均态的奇、偶两部分分别正比于 $`m`$、$`r-p`$，对应的矩阵方向大小分别为 $`\Theta(\sqrt{x})`$ 和 $`\Theta(x)`$。各态保持一致满秩，故相对熵的二次展开给出

```math
I(S{:}Y)\asymp x\,\mathbb E[m^2]+x^2\,\mathbb E[(r-p)^2].
```

取 $`Y=Z^2`$ 时，$`m=0`$，故成本为 $`\Theta(x^2)`$。对发生旋转的分支，取 $`\psi_t,\psi_{-t}`$ 张成的二维子空间，只留下 $`O(x^{n-1})`$ 的功损。相比之下，完整损功满足 $`L(t)\sim cNp(1-p)x^2`$，故该消息能达到任意固定的不足 100% 的目标比例。

**为什么不能再降一阶？** 若成本为 $`o(x^2)`$，则后验 $`(m,r)`$ 依概率趋于先验 $`(0,p)`$。在先验附近，把 $`\psi_{tZ}`$ 的前三个分量展开至 $`1-nxZ^2/2`$、$`\sqrt{nx}Z`$、$`\sqrt N x Z^2`$，最优二维子空间的投影损失在首阶等于

```math
cN x^2\min_{a,b}\mathbb E[(Z^2-a-bZ)^2\mid Y].
```

这是用前两个分量逼近第三个分量的最小均方误差；其余分量与 $`\phi_{tZ}`$ 的投影只贡献高阶项。先验处最小均方误差为 $`p(1-p)`$，并在其附近连续。因此这类消息无法消除固定正比例的功损。结合上界和 $`x\sim t^2/4`$ 即得两种尺度。

## 复算与研究材料

[复算步骤](REPRODUCE.md) · [独立计算脚本](src/checks.py) · [数值残差](data/checks.txt) · [相关工作](paper/context.tex) · [BibTeX](paper/references.bib)

本研究稿的推导、写作与复算代码使用了 AI 辅助，尚未经独立同行评审。
