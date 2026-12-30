# How a fault law changes the precision exponent

With independent Weibull fault times of shape s, optimal quantum and classical tick precisions grow respectively as R^(2s/(s+2)) and R^(s/(s+1)).

Keep the [nominal resource bounds](model.md) and allow dimension to grow. After every tick or fault draw a fresh independent F with survival exp(−(γt)^s), for fixed s > 0. The device has no access to fault age. This independent renewal model need not itself be Markovian. Precision is squared mean divided by variance for the actual tick time T. Constants may depend on s. Put R = Γ/γ → ∞.

## Universal cost of interrupted attempts

Let X be a nominal tick time, possibly infinite. Set Y = min(X,F), I = 1 if X < F and zero otherwise, p = E I > 0 and μ = E T. The recursion T = Y + (1−I) T′ with an independent copy gives

    E Y = p μ,    p Var T = E (Y−μ I)².

Write v = Var T / μ². For v ≤ 1/16, P(I = 1, X ≥ μ/2) ≥ p/2 by the second identity. Hence P(X ≥ μ/2) ≥ p exp((γμ/2)^s)/2. Each such X with μ/4 ≤ F < μ/2 incurs cost at least μ²/16. Independence gives

    v ≥ [exp((2^(−s)−4^(−s))(γμ)^s) − 1] / 32.

In particular γμ is bounded. Also E Y² ≤ 2pμ²(1+v). To see that p cannot vanish, P(X ≤ μ) ≤ p exp((γμ)^s), while P(X > μ) ≤ pμ / E min(F,μ) ≤ p exp((γμ)^s). Thus p ≥ c_s. The successful X conditioned on success has second moment around μ at most v μ². Its interval of radius 2μ√v about μ carries at least 3/4 of that conditional mass.

## What can fit in the interval?

For quantum devices the nominal tick density is bounded by Γ by the total event effect. For classical devices uniformize the nominal chain at rate Γ, inserting null moves. X is a mixture of Erlang laws of integer orders, possibly with missing mass. Their densities at t are Γ times Poisson point probabilities at Γt. Stirling bounds these by C√(Γ/t). The conditional densities are at most 1/p times those bounds. On the preceding interval this forces v ≥ c_s (Γμ)^(−q) with q = 2 quantum and q = 1 classical. Balance this with (γμ)^s. The minimum order is R^(−sq/(s+q)). Larger constant v cannot beat it.

## Constructions

Choose a nominal mean a of order R^(s/(s+q))/Γ. An Erlang ladder with order near Γa realizes q = 1, and the [bounded-strength translating packet](weighted_clock.md) realizes q = 2 with comparable mean by choosing circumference of order Γa. In either case write a for the actual nominal mean and u for its relative variance, O((Γa)^(−q)). Failure probability is at most (2γa)^s + u by splitting at X = 2a. Thus p tends to one. The numerator E(Y−aI)² is bounded by a²u on successes, plus 4a² times failure probability for X ≤ 2a and 4a²u for the remaining failures since X ≤ 2|X−a| there. Cauchy applied to E(Y−aI) = p(μ−a) shows μ/a → 1 and bounds the same second moment centered at μ by a constant times the preceding bound. The renewal identity proves attainment. No reset-time observation, free retries or age-dependent controls enter.

[Overview](../README.md) · [Study route](../learning/MILESTONES.md) · [Finite check](../verification/check_renewal_faults.py)

Run `python3 -B verification/check_renewal_faults.py` from the root.
