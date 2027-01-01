# How do clocks behave when early faults are strongly suppressed?

**If the restart distribution satisfies Pr(F≤t)=exp(−(γt)^(−s)), optimal quantum precision has order R²/(ln R)^(2/s) and classical precision has order R/(ln R)^(1/s).**

Use the [autonomous clock and strength bounds](model.md) with growing dimension, fixed s > 0 and R = Γ/γ tending to infinity. After every tick or hidden fault independently redraw a fault time F with this inverse Weibull distribution. Every interrupted attempt costs its full elapsed time and resets all internal registers. No controller observes the age or the interruption. Precision means squared mean tick interval divided by its variance.

The early probability is smaller than every power of time. For s ≤ 1 the mean fault time is even infinite. A large or infinite mean does not remove the penalty. Both optimal nominal cycle scales shorten from 1/γ by a factor of (ln R)^(1/s). The [ordinary Weibull law](renewal-faults.md) instead gives power-law changes in R.

## What a high-precision clock must do

Let X be the nominal tick time, possibly infinite, Y = min(X,F), I the indicator of X < F, p its probability and μ the actual mean. With v the relative variance of the actual interval, the [renewal identity](renewal-faults.md) reads

> E Y = pμ, E(Y−μI)² = pμ²v.

Only finite actual moments and p > 0 can compete. Assume v ≤ 1/16. Then at least half the successes occur with X ≥ μ/2. With S the survival function of F this implies Pr(X ≥ μ/2) ≥ p/(2S(μ/2)). On those nominal attempts every independent fault in [μ/4,μ/2) costs at least μ/4. Put u = (γμ)^(−s). It follows that

> 32v ≥ [exp(−2^s u) − exp(−4^s u)] / [1−exp(−2^s u)].

As u goes to zero the right side tends to 2^s−1. On any bounded positive interval including that limit it is bounded away from zero. Thus for sufficiently small v the parameter u must be large. The right side is then at least half exp(−2^s u).

For such u, S(μ) is bounded below. Also Pr(X ≤ μ) ≤ p/S(μ) and Pr(X > μ) ≤ E Y/(μ S(μ)) = p/S(μ). Consequently p is bounded below. Conditional on success, X lies within 2μ√v of μ with probability at least three quarters. The quantum density is bounded by Γ. The uniformized classical density is at most C√(Γ/μ) on this interval, since a Poisson point probability at Γt is O(1/√(Γt)). Divide by p to upper bound the conditional densities. Therefore v ≥ c(Γμ)^(−q) with q = 2 for quantum clocks and q = 1 for classical clocks.

If v ≥ R^(−q/2), the desired precision upper bound already holds. Otherwise the exponential inequality forces u ≥ cₛ ln R. Substituting Γμ = R/u^(1/s) into the density bound proves the converse.

## A cycle that fits

Choose an Erlang ladder or the [translating packet](weighted_clock.md) with actual nominal mean a of order 1/(γ(ln R)^(1/s)). Choose the fixed prefactor small enough that (2γa)^(−s) ≥ 3 ln R. The two constructions have nominal relative variance w = O((Γa)^(−q)). The chance of interruption before X is at most R^(−3)+w, splitting at X = 2a. In particular p tends to one.

On successes E(Y−aI)² contributes at most a²w. On failures at X ≤ 2a the contribution is at most 4a² times the interruption probability. At X > 2a use X² ≤ 4(X−a)². Hence E(Y−aI)² is O(a²(w+R^(−3))). Since E(Y−aI)=p(μ−a), Cauchy–Schwarz gives μ/a → 1. Changing the center to μ in the second moment costs at most the same order. The renewal identity yields the claimed precision, even for the infinite-mean fault laws. The construction uses no knowledge of an individual realization of F.

## A reproducible check

At shape two the chance of interruption by a cycle of length 1/(2γ√ln R) is exactly R to the power −4. Compare the probabilities on the interval used by the converse. Run `python3 verification/check_protected_start.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_protected_start.py)
