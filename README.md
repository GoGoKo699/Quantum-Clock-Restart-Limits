# Quantum Clock Restart Limits

How accurately can an autonomous clock keep time when hidden faults restart its entire clockwork?

A longer cycle can make ticks more regular, but it also gives a fault more time to erase the clock’s progress. **Optimal quantum precision grows quadratically with the number of internal levels until restarts set the limit.** Beyond that crossover, an arbitrarily large clock cannot improve the order of precision.

The quantum clock uses a wavepacket that travels to an absorber. In the absence of faults its timing spread stays bounded even as the travel distance grows. The clock needs no external switching or surviving memory.


**[How a fault law changes the precision exponent](science/renewal-faults.md)** — With independent Weibull fault times of shape s, optimal quantum and classical tick precisions grow respectively as R^(2s/(s+2)) and R^(s/(s+1)).

## Principal results

Let $`\Gamma`$ bound intrinsic dynamical strengths and let $`\gamma`$ be the rate of independent, unobserved faults. Every normal tick and every fault restores the same complete internal state. Faults produce no tick and retain no usable memory. Define
```math
R=\Gamma/\gamma,\qquad
P=\frac{(\mathbb E T)^2}{\mathrm{Var}T},
```
where $`T`$ is the actual interval between observed ticks, including all interrupted attempts.

| Result | Established statement | Account |
|---|---|---|
| Exact classical optimizer | At every $`R>0`$, a unidirectional Erlang ladder is optimal among all allowed finite classical Markov networks. | [Classical optimum](science/classical_optimum.md) |
| Weak-fault precision | $`P_{\rm C}^{*}(R)\sim\sqrt{3R}/2`$, while $`P_{\rm Q}^{*}(R)=\Theta(R^{2/3})`$. | [Classical proof](science/classical_optimum.md) · [Translating clock](science/weighted_clock.md) |
| Sharp variance envelope | A delayed-exponential intrinsic waiting law uniquely minimizes restarted variance at fixed actual mean in the relaxed bounded-hazard class. | [Restart and hazard bounds](science/restart_and_hazard.md) |
| Elapsed-time accuracy | For calibrated tick counting, $`\Gamma\mathcal D_{\rm Q}^{*}=\Theta(R^{-1/3})`$, while $`\Gamma\mathcal D_{\rm C}^{*}\to1`$. | [Timing diffusion](science/timing_diffusion.md) |

**How many levels are enough?** With at most $`d`$ dimensions and $`R\ge1`$, put $`m=\min\{d,R^{1/3}\}`$. One family attains both optimal orders

```math
\begin{aligned}
P_{\rm Q}^*(d,R)&=\Theta(m^2),\\
\Gamma\mathcal D_{\rm Q}^*(d,R)&=\Theta(1/m).
\end{aligned}
```

For example, reducing the fault rate eightfold at fixed strength doubles the dimension scale needed to exploit the improvement. The [dimension and strength bounds](science/weighted_clock.md) hold uniformly in both resources. The exact quantum prefactors remain open. A [bound on how fast the tick density can rise](science/onset_gap.md) shows a strict gap from both idealized hazard prefactors at weak noise.

The elapsed-time estimate uses the observed count only, with a calibrated mean period.
```math
\widehat t=\mu N(t),\qquad
\mathcal D=\lim_{t\to\infty}\frac{\mathbb E[(\widehat t-t)^2]}{t}
=\frac{\mathrm{Var}T}{\mu},
\quad\mu=\mathbb E T.
```
For each fixed finite clock, the long observation-time limit is taken first. Only then are clock designs and the weak-fault limit optimized. Startup and calibration can affect a jointly growing finite observation horizon.

## A finite numerical example

An explicit 32-level static phase clock at $`\Gamma=1`$ and $`R=2000`$ has tick precision approximately **64.44**, compared with the exact all-CTMC optimum **38.74**. Its calibrated timing diffusion is approximately **0.6493**, below the universal classical lower bound **0.9995** at the same strength and fault rate. Independent full-generator and Lyapunov calculations agree within $`4\times10^{-13}`$ in relative moment comparisons.

The [finite example](science/finite_example.md) gives its state, Hamiltonian, complete tick effect, reset map and sensitivity test. These are reproducible floating-point witnesses, rather than interval certificates or the proof of the asymptotic laws.

## Signed ticks with a reverse jump

With a counted reverse jump, the passive counter keeps reverse ticks that occurred before each hidden restart. The [signed restart transform](science/signed_restart_accounting.md) records both the elapsed time and the reverse count. This gives an independent renewal calculation of the matched-rate qutrit gain proved in [Quantum-Clock-Entropy-Limits](https://github.com/GoGoKo699/Quantum-Clock-Entropy-Limits), where the affinity, restart-rate and loop-phase dependence are worked out.

## What the comparison charges

The classical comparison includes arbitrary finite, time-homogeneous Markov clock networks, with the sum of every state's internal-transition and tick rates at most $`\Gamma`$. Quantum clocks obey a centered Hamiltonian norm bound and a total intrinsic jump-effect bound at the same scale. Fault reset opportunities at rate $`\gamma`$ are additional in both classes.

All internal clockwork registers, ancillas and autonomous controllers are reset. A passive output counter may retain ticks but cannot control the device. No observed fault flags, postselection, protected timing reference or external switching schedule are supplied. The [model](science/model.md) states the precise common resource contract.

This is a theorem about specified effective autonomous generators. Microscopic coherent-reset synthesis, bath preparation, fabrication, geometric locality and thermodynamic cost are outside its strength accounting. An unrestricted continuous-phase classical oscillator is outside the finite Markov comparison.

## How the argument works

The imposed Poisson restart process has an exact waiting-time transform. At fixed noisy mean, optimizing its variance becomes a scalar weighted-moment problem. Bounded hazard gives a sharp single-crossing envelope.

For a classical Markov clock, uniformization adds a stronger restriction: its intrinsic waiting time is a mixture of Erlang laws with a common bounded rate. The exact convex envelope selects adjacent ladder lengths at fixed mean, and optimizing the mean selects one pure ladder globally.

The quantum construction represents a translating packet in a finite Fourier basis with a weighted inner product. The weight makes its norm decrease at a controlled rate as it crosses the absorber. The probability of missing a full lap falls fast enough to keep the second moment bounded. A separate argument uses the finite dimension to bound the density of the next tick at every time.

The earlier [quasiideal construction](science/quantum_construction.md) of Woods et al. gives the logarithmic exponent after strength rescaling. [Related work](references/RELATED_WORK.md) explains the extra steps behind the uniform bounds.

## How do clocks behave when early faults are strongly suppressed?

If the restart distribution satisfies Pr(F≤t)=exp(−(γt)^(−s)), optimal quantum precision has order R²/(ln R)^(2/s) and classical precision has order R/(ln R)^(1/s).

[Derivation](science/protected-start.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_protected_start.py)

## Reading routes

| Goal | Start here |
|---|---|
| Learn the event model and its consequences | [Learning route](learning/README.md) · [Anchor bridge](learning/BRIDGE.md) · [Thirty milestones](learning/MILESTONES.md) |
| Follow the connected scientific story | [Scientific overview](science/README.md) |
| Check assumptions, observations and charged resources | [Model](science/model.md) |
| Reconstruct the universal restart constraint | [Restart and hazard bounds](science/restart_and_hazard.md) |
| Inspect the unrestricted classical benchmark | [Exact classical optimum](science/classical_optimum.md) |
| Build the finite clock and see when more levels help | [Translating clock](science/weighted_clock.md) |
| Compare the sharp relaxed constants with physical clocks | [Density onset](science/onset_gap.md) |
| Check the earlier quasiideal construction | [Strength rescaling](science/quantum_construction.md) |
| Assess actual elapsed-time performance | [Timing diffusion](science/timing_diffusion.md) |
| Locate primary sources and closest comparisons | [Related work](references/RELATED_WORK.md) · [References](references/REFERENCES.md) |
| Inspect an explicit finite quantum clock | [Finite example](science/finite_example.md) |
| Reproduce finite checks | [Verification guide](verification/README.md) |

## Reproduction

From the repository root, with Python 3.10 or later:

```bash
python -m pip install -r verification/requirements.txt
python verification/check_classical.py --output verification/classical_validation.json
python verification/check_hazard_independent.py
python verification/check_quantum_example.py --output verification/quantum_example_validation.json
python verification/check_weighted_clock.py
```

The finite suites compare independent generator and renewal calculations, test exact envelope saturation and optimizer formulas, and sample admissible classical and hazard models. They support implementation and counterexample checks; the topic pages supply the universal proofs. See the [verification guide](verification/README.md) for scope and limitations.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
