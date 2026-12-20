# Quantum Work Accessibility and Thermodynamic Irreversibility

### Why can local ergotropy vanish when global ergotropy is conserved?

**We develop an operational theory of quantum work accessibility and show that global ergotropy can be conserved even as local ergotropy vanishes.**

The work value of environmental information depends on how it affects the choice of optimal work-extraction operation. For a fixed finite classical record of the environment, we prove that the optimal gain in work from feedback has exactly three possible behaviors at small information budgets: it vanishes identically, scales linearly with the budget or scales as its square root. The structure of optimal work-extraction operations determines which behavior occurs.

For a class of quantum many-body systems with autonomous, local, energy-conserving dynamics, we further prove that thermalization of the initially perturbed region suffices for ergotropy to vanish asymptotically in every fixed finite region, while global ergotropy remains constant. The minimum spatial range and the minimum local circuit depth needed to recover any fixed fraction of the global ergotropy both diverge with time.

**These results provide an operational explanation of local thermodynamic irreversibility under globally reversible dynamics in terms of information and control resources.**

[中文](README.md) · [Manuscript (PDF)](paper/main.pdf) · [Theorems and proofs](THEORY.en.md) · [Models and data](MODELS.en.md) · [Reproduction](REPRODUCE.md)

## Main results

**1. How much extra work can environmental information yield?** We prove a **trichotomy for the work value of information**. For a finite-dimensional system and a fixed finite classical record, the optimal gain as the information budget $`B\to0`$ is identically zero, linear in $`B`$, or proportional to $`\sqrt B`$ to leading order. The square-root response occurs exactly when the record distinguishes operations tied on the mean state.

[Criteria](THEORY.en.md#response) · [Exact coefficients](THEORY.en.md#coefficients) · [One-qubit example](THEORY.en.md#qubit) · [Proof](paper/information.tex)

**2. How far must control extend, and how deep must the circuit be?** For an autonomous energy-conserving half-chain, we prove that if the entire finite core containing the initial perturbation thermalizes, the fraction of work accessible in any fixed region vanishes. To recover a fixed positive fraction of global ergotropy, **both the control range and the circuit depth before a fixed-width readout must diverge**.

[Relaxation theorem](THEORY.en.md#relaxation) · [Lower bounds and sparse returns](THEORY.en.md#bounds) · [Information-assisted control](THEORY.en.md#joint)

**3. How much information does it take to recover 99% rather than 100%?** In a spin model with three possible rotation angles, we prove that as the rotation amplitude $`t`$ vanishes, recovering any fixed fraction strictly between zero and one costs $`\Theta(t^4)`$ in system–message mutual information. **Exact recovery costs $`\Theta(t^2)`$.**

[Model, scaling laws and proof sketch](THEORY.en.md#recovery)

## Quantitative results

| Research question | Our result | Derivation and data |
|---|---|---|
| Can lost work be recovered without an energy inflow? | The first four qubits retain a mean energy of 1.65. Reading the fifth qubit and applying feedback raises the work **from 0.5875 to 0.8000**, matching joint control of all five. | [Five qubits](MODELS.en.md#five) |
| How different can two readouts of one channel be? | With identical full-record information and gain, the optimal gains differ by a factor of **2,105.75** at 10⁻⁸ nat. Both vanish as the budget tends to zero, but their ratio diverges. | [Optima at five budgets](MODELS.en.md#optima) |
| Can access to more sites substitute for information? | Two reports match in system posteriors and both mutual informations. With a larger region, the gain from one report **falls by 25%** while the other **rises by 26.97%**. | [Two-qubit test](MODELS.en.md#joint-gain) |
| Do identical occupation histories imply the same recovery speed? | With the source controlled, a phase switch changes the range needed for half recovery from at most two sites per arm to linear growth at **1.91407 sites per arm per unit time**. | [Work front](MODELS.en.md#front) |
| Do equivalent records yield the same work? | Access to one independent thermal qubit reverses the ordering of two layouts. Their normalized work changes from **0 and 4/27** to **4/9 and 28/81**, respectively. | [Energy shells](MODELS.en.md#pairing) |

[![Left: readouts of one channel. Center: two-arm work front. Right: ordering reversal from energy-shell pairing.](figures/overview.png)](figures/overview.pdf)

**Panels a–c:** Environmental readout, work front and energy-shell pairing. The [feasible axial encoding in panel a](MODELS.en.md#readout) gives a lower bound on the ratio of optimal gains.

[Manuscript source](paper/main.tex) · [References](paper/references.bib) · [Vector figure](figures/overview.pdf) · [First boundary crossing](https://github.com/concorde-blade/quantum-information-thermodynamics)
