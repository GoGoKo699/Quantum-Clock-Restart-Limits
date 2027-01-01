# Scientific account

[Repository overview](../README.md)

An autonomous clock can improve tick regularity by slowing and spreading over more internal states. Hidden restart faults impose a competing cost: a longer traversal is more likely to be interrupted and repeated. The central question is how this competition changes the best achievable classical and quantum clock, at fixed dynamical strength.

The proof separates the resource constraints from the two timekeeping objectives.

| Part | Question | Authoritative page |
|---|---|---|
| Model | Which events, registers, rates and observations count? | [Clock class and resources](model.md) |
| Universal constraint | How do faults transform waiting times, and what variance is unavoidable? | [Restart and hazard bounds](restart_and_hazard.md) |
| Classical benchmark | Can any finite classical Markov network beat a ladder? | [Exact classical optimum](classical_optimum.md) |
| Dimension and construction | How many levels suffice, and what keeps the timing spread bounded? | [Translating clock](weighted_clock.md) |
| Leading constants | Can a bounded generator approach the relaxed optimum? | [Density onset](onset_gap.md) |
| Earlier construction | What follows by rescaling the quasiideal clock? | [Quasiideal clock](quantum_construction.md) |
| Timekeeping | Does the advantage remain when every elapsed interval is counted? | [Timing diffusion](timing_diffusion.md) |
| Finite illustration | Can a specified bounded-strength device exceed the all-classical benchmark? | [Finite example](finite_example.md) |

For $`R=\Gamma/\gamma\to\infty`$, tick precision obeys
```math
P_{\rm C}^{*}(R)\sim\frac{\sqrt{3R}}2,\qquad
P_{\rm Q}^{*}(R)=\Theta(R^{2/3}).
```
The classical optimizer is exact at every positive rate ratio. For quantum clocks with dimension capped at $`d`$ and $`R\ge1`$, replace $`R^{1/3}`$ by $`\min\{d,R^{1/3}\}`$ in the quantum orders here and below. Both orders are attained by one family. The exact quantum prefactors remain open, with a strict separation from the relaxed constants at weak noise.

For the calibrated tick-count estimator, the long-time limit is taken at each fixed finite device before weak-fault optimization. Under that order,
```math
\mathcal D_{\rm C}^{*}=\Theta(\Gamma^{-1}),\qquad
\Gamma\mathcal D_{\rm Q}^{*}=\Theta(R^{-1/3}).
```
The quantum advantage therefore persists in an elapsed-time metric as well as in tick regularity. This is a statement about autonomous finite-state Markov classical clocks versus the specified finite quantum clock class, with complete unobserved resets; it is not a bound on arbitrary classical oscillators or generic decoherence.

The [signed restart extension](signed_restart_accounting.md) combines hidden faults with counted jumps of opposite signs. It tracks net output and all elapsed waiting time, then tests a qutrit against the optimal qubit at a matched net rate.

Use [source comparisons](../references/RELATED_WORK.md) to separate inherited ingredients from the added result. The [verification guide](../verification/README.md) maps the finite checks to the analytical claims they support.


**[How a fault law changes the precision exponent](../science/renewal-faults.md)** — With independent Weibull fault times of shape s, optimal quantum and classical tick precisions grow respectively as R^(2s/(s+2)) and R^(s/(s+1)).

## [How do clocks behave when early faults are strongly suppressed?](protected-start.md)

If the restart distribution satisfies Pr(F≤t)=exp(−(γt)^(−s)), optimal quantum precision has order R²/(ln R)^(2/s) and classical precision has order R/(ln R)^(1/s).
