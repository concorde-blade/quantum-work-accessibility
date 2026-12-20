# Reproduction / 复算说明

## 首页定量结果 / Numerical results in the README

```sh
python3 -B src/examples.py          # read-only; Python 3.10+ standard library
python3 -B src/examples.py --write  # regenerate data/readout_optima.csv only
```

[复算程序](src/examples.py)以有理数核对[五比特模型](MODELS.md#five)的三个功值，分别求解[五档预算下的两侧最优增益](MODELS.md#optima)，并对[两比特报告](MODELS.md#joint-gain)重新求根、匹配互信息和排序。三转角模型的[渐近阶推导](THEORY.md#recovery)与这些有限数值检验分列。

Run from the repository root. The script uses exact fractions for the [five-qubit spectra](MODELS.en.md#five) and 55-digit decimal arithmetic for the [optimal readout gains](MODELS.en.md#optima) and [matched reports](MODELS.en.md#joint-gain). In [readout_optima.csv](data/readout_optima.csv), `z_low`, `z_high` and `prob_low` give the two axial posterior polarizations and the probability of the first. `r` is the transverse posterior radius. The script compares the realized axial gain with a dual upper bound. These five **ratios of optima** differ from the **lower bounds** in panel a and `reports.csv` below. The [three-angle scaling argument](THEORY.en.md#recovery) is analytical.

## 项目总览图 / Project overview figure

[中文模型说明](MODELS.md) · [Model definitions](MODELS.en.md) · [Overview PDF](figures/overview.pdf) · [Source](src/overview.py)

```sh
python3 -B src/overview.py          # read-only; Python 3.10+ standard library
python3 -B src/overview.py --write  # regenerate the two model tables and overview; needs Matplotlib
```

从仓库根目录运行。默认模式核对读出增益、双臂半功阈值和七比特配对。`--write` 只更新 `data/front.csv`、`data/shells.csv` 与 `figures/overview.{png,pdf}`，其余计算和综合论文使用下面的流程。

Run from the repository root. The overview is a separate calculation from the manuscript build. The read-only command checks the axial witness and transverse optimum in [reports.csv](data/reports.csv), compares the two-arm half-work threshold against the analytic capture probability in [front.csv](data/front.csv), and checks the adjacent-shell counts in [shells.csv](data/shells.csv) by exact sorting of the full spectra. The front table contains 401 equally spaced ray speeds from 0 to 2 plus the half-work crossing. The two arms and the uniform single chain in the paper have different preparations and normalizations.

## 综合论文 / Main manuscript

现成的 [PDF](paper/main.pdf) 和 [数据](data/) 可直接阅读。复算会刷新生成物，建议在新克隆中进行。脚本不需要私有文件或网络。Use a clean copy. No private sources or online services are required to run the calculations.

```sh
# Python 3.10+; use an environment of your choice
python3 -m pip install -r requirements.txt
python3 -B src/checks.py       # test the included tables without replacing them
sh reproduce.sh               # regenerate tables, checks, plots and paper
sh paper/build.sh             # alternatively rebuild the paper alone
```

Run from the repository root. The paper uses pdfLaTeX and BibTeX with standard TeX Live packages. Reference run: Python 3.13, NumPy 2.4.2, SciPy 1.18.0, Matplotlib 3.10.8, TeX Live 2025. Last-place differences and PDF metadata can vary. No random seeds are required.

| File | What to check |
|---|---|
| [reports.csv](data/reports.csv) | Budget in nats, two posteriors of the first raw label per readout, equal message weights. Recover the encoder by Bayes' rule. Axial is a feasible witness; transverse is exact. |
| [prefix.csv](data/prefix.csv) | Open chains. `L` length, `t` storage time, `m` controlled sites, `xi` two-mode area, `capacity` spectator factor, `W` bare work. Gap and hopping 1; q=1/4, s=2/3. |
| [radii.csv](data/radii.csv) | L=256, times 0 to 80 spaced by 0.25. `w` columns divide by the infinite-volume initial work 1/24. R10, R50, R90 are first successful prefixes for 10%, 50%, 90%. |
| [speeds.csv](data/speeds.csv) | Roots of the uniform-chain equation, not finite-time fits. |
| [checks.txt](data/checks.txt) | Maximum absolute residuals or positive violations, not certified error bounds. `n` counts tests, not independent experiments. |

[model.py](src/model.py) uses scalar entropy inversion, a sine transform and energy-shell counting. [checks.py](src/checks.py) does not import that module: it replays the encoders, tests the channel on nine matrix units, exponentiates the full spin Hamiltonian for 6–8 sites, traces out the exterior, and sorts all reduced eigenvalues. The Bessel image kernel is for a half-line, compared at times before reflection in two large boxes. Neither it nor the quadrature check proves a time limit.

The last diagnostic samples one positive Fejér factor (131072 nodes, order 48, floor 0.005, cubic coefficient 12, time 420). The resulting weight is not a normalized infinite measure. Only the pointwise product bound, weighted error and finite Jacobi recurrence are tested. **No finite simulation verifies the infinite sequence in Theorem 4.** For that result audit (i) the uniform frequency bound before choosing the large linear phase, (ii) comparison of weighted polynomial norms, and (iii) the fixed readout's strict capacity margin.

重点复核：A 线的极少见消息是否满足原始标签先验；B 线的热化是否覆盖全部初始资源；时间密度与逐时量词是否分开；慢回返证明是否排除了隐藏弱键。所有数值都是理论复算，并非外部独立评审或实验测量。
