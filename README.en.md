# When does quantum work become inaccessible?

[中文首页](README.md) · [Manuscript and proofs](paper/main.pdf) · [Reproduce](REPRODUCE.md)

A controller may lack the information to choose a discharge, or the physical reach to implement it. We use one objective for both questions: the maximum average bare energy decrease on one copy after storage ends. No fresh bath, ancillary system, reset or additional copy is supplied. This is not a guaranteed net battery yield.

![A small report can break an optimal-action tie. Fixed prefixes can lose work with unchanged occupations.](figures/evidence.png)

## Three results

1. **The value of a small report.** For any fixed finite record on a finite-dimensional system, allow stochastic classical reports and a unitary selected by the message. Charge system–message mutual information. The optimal gain over blind work is identically zero, linear to leading order, or proportional to the square root of the budget. The square root occurs exactly when a branch separates two actions tied for the blind optimum. In a three-level example at one millionth of a nat, a feasible axial report beats the transverse optimum by a factor of 210.6. [Theorem 1](paper/information.tex)
2. **Loss of fixed-region access.** In an autonomous, number-conserving qubit half-chain with invariant thermal product background, the entire initial perturbation lies in a finite core and commutes with its bare energy. Take the thermodynamic limit before long times. If the core relaxes pointwise, every fixed prefix loses its share of a positive, conserved global ergotropy. For any fixed target fraction the minimum prefix and the preprocessing depth for a fixed terminal readout both diverge. No transport law is assumed. [Theorem 2](paper/dynamics.tex)
3. **How fast?** Without a mixing rate, the range is at least of double-logarithmic order, and depth at least of order $\sqrt{\log t/\log\log t}$, in time density. A positive lower local spectral dimension gives a logarithmic bound. For any proposed divergent pointwise scale there is a fixed chain with bonds bounded away from zero that beats it along sparse late times. The chain depends on the scale. [Theorem 3](paper/bounds.tex) · [Theorem 4](paper/counterexample.tex)

The two panels are different experiments. The [uniform XX example](paper/chain.tex) in the second panel keeps the entire instantaneous occupation distribution unchanged. The half-work speed 1.9676364… is model-specific. The bounds above do **not** prescribe a universal velocity. [Corollary 1](paper/bounds.tex) explains which lower bounds survive an additional information budget.

AI-assisted research manuscript and numerical checks. Not independently peer reviewed; no experimental, publication or priority claim. [References](paper/references.bib) · [Relation to previous work](paper/context.tex)
