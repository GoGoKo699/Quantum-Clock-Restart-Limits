# Why a bounded quantum clock cannot reach the relaxed constants

[Scientific overview](README.md) · [Hazard envelope](restart_and_hazard.md) · [Matching orders](weighted_clock.md)

The best waiting law under a tick-rate bound stays silent for a deterministic delay and then turns on at full rate. Its first-tick density jumps at the end of the delay. A bounded autonomous generator limits how fast this density can change. That limit costs a positive amount of variance **independent of dimension**, even when the delay is very long.

## The cost of a gradual onset

Use dimensionless time in units of $`1/\Gamma`$, so the intrinsic strength bound is one and the fault rate is $`r=1/R`$. Consider $`0\lt r\le1`$. Write $`S`$ for intrinsic survival and $`T`$ for the actual tick time including all restarts. Let $`S_*`$ be the intrinsic survival of the [optimal relaxed law at the same actual mean](restart_and_hazard.md#sharp-envelope-at-a-fixed-actual-mean), and $`T_*`$ its tick time with faults. In these units,

```math
\begin{aligned}
p&=(1+r\mu)^{-1},\qquad \mu=\mathbb E T,\\
\tau&=\frac1r\ln\!\left(\frac{1+r\mu}{1+r}\right),\\
S_*(t)&=\exp(-\max\{0,t-\tau\}).
\end{aligned}
```

**Proposition.** Put $`a=1/16`$ and $`c=a^3/48=1/196608`$. Whenever $`\tau\ge a`$, every quantum clock in the [model](model.md) satisfies

```math
\mathrm{Var}T\ge\mathrm{Var}T_*+c.
```

In physical time the additive term is $`c/\Gamma^2`$. At zero delay an exponential clock is feasible. The delay condition matters.

**Density slope.** Let $`A=K+\sum_j L_j^\dagger L_j\le I`$ and let $`\mathcal B`$ be the intrinsic no-tick generator, before the independent faults are added. The intrinsic tick density $`f_0=-S'`$ has derivative equal to the expectation of

```math
\mathcal B^*(K)
=i[H,K]+\sum_j L_j^\dagger K L_j-\tfrac12\{A,K\}
```

in the subnormalized no-tick state. After centering the Hamiltonian, the commutator has norm at most two. The positive sum lies between zero and $`I`$ since $`0\le K\le I`$ and all jump effects share one budget. The last term has norm at most one. Thus $`|f_0'|\le4`$ even with intrinsic uncounted jumps.

**Variance comparison.** Put $`\Delta=S-S_*`$. Equality of the Laplace transforms at $`r`$ gives $`\int_0^\infty e^{-rt}\Delta(t)\,dt=0`$. The density slope excludes identical survival functions when $`\tau\gt0`$. The single-crossing argument of [Theorem R1](restart_and_hazard.md#sharp-envelope-at-a-fixed-actual-mean) therefore gives a finite $`t_c\ge\tau`$ with $`(t-t_c)\Delta(t)\ge0`$ for all $`t`$. Write $`b`$ and $`b_*`$ for the corresponding expectations of $`Xe^{-rX}`$ before restart. Subtracting (R3) and integrating by parts gives

```math
\begin{aligned}
\mathrm{Var}T-\mathrm{Var}T_*
&=\frac{2(b_*-b)}{rp^2}\\
&=\frac{2}{p^2}\int_0^\infty e^{-rt}(t-t_c)\Delta(t)\,dt.
\end{aligned}
```

In the second line the equal-transform identity allows subtraction of $`t_c`$. The integrand is nonnegative, so a lower bound near onset suffices.

* If $`f_0(\tau)\ge1/2`$, then $`f_0\ge1/4`$ on $`[\tau-a,\tau]`$. On the last half of that interval the survival has already fallen by at least $`a/8`$ while $`S_*=1`$. Integrating $`(t_c-t)a/8`$ on that half gives an unweighted contribution of at least $`a^3/64`$.
* Otherwise $`f_0\le3/4`$ throughout $`[\tau,\tau+a]`$. On its interior $`\Delta'\ge e^{-a}-3/4\ge1/8`$. Put $`z=\min\{t_c,\tau+a\}`$. If the crossing is inside the interval, integrate this slope from $`z`$ to each endpoint, using $`\Delta(z)=0`$. If the crossing is later, use $`\Delta(z)\le0`$ and integrate backwards. In either case $`(t-t_c)\Delta(t)\ge(t-z)^2/8`$ throughout. The integral of that quadratic is smallest for a midpoint $`z`$, giving at least $`a^3/96`$.

In both cases $`e^{-rt}/p^2`$ on the chosen interval is at least

```math
e^{-r(\tau+a)}/p^2=(1+r)e^{-ra}/p\ge1
```

since $`\ln(1+r)\ge r/2`$ on $`[0,1]`$. Including the factor two proves the proposition.

## Consequences at weak noise

Continue in the same units. A sequence attaining either optimal order from [the translating clock theorem](weighted_clock.md#two-resource-limits), with dimension free to grow, must have $`\mu=\Theta(R^{1/3})`$. Indeed [bounds (R5) and (R12)](restart_and_hazard.md) imply

```math
\mathrm{Var}T\ge1,\qquad \frac1P\ge\frac{r\mu}{3(1+r\mu)}.
```

For $`P=\Omega(R^{2/3})`$ the first inequality gives the lower bound on the period and the second gives its upper bound. For $`\mathcal D=O(R^{-1/3})`$, use $`\mathcal D\ge1/\mu`$ and $`\mathcal D\ge r\mu^2/[3(1+r\mu)]`$. The latter first excludes $`r\mu\ge1`$ for large $`R`$ and then gives the same upper bound.

Thus $`\mu=sR^{1/3}`$ with $`s`$ in a compact subinterval of $`(0,\infty)`$, and $`\tau\sim\mu`$ eventually exceeds $`a`$. With $`x=r\mu`$, (R6) gives

```math
\begin{aligned}
\mathrm{Var}T_*
&=\frac{x^2+2x-2(1+x)\ln(1+x)}{r^2}\\
&\quad+\frac{2(1+x)}{r^2}\left(\ln(1+r)-\frac r{1+r}\right)\\
&=1+\frac{s^3}{3}+o(1).
\end{aligned}
```

The remainders are uniform because the numerator in the first line is $`x^3/3+O(x^4)`$ and the parentheses in the second are $`r^2/2+O(r^3)`$. By the proposition the physical class pays at least $`1+c+s^3/3+o(1)`$ in scaled variance. Optimize the resulting bounds on precision and diffusion separately. The former maximizes $`s^2/(1+c+s^3/3)`$ at $`s^3=6(1+c)`$. The latter minimizes $`(1+c+s^3/3)/s`$ at $`s^3=3(1+c)/2`$.

Taking sequences approaching the respective optima and restoring units yields

```math
\begin{aligned}
\limsup_{R\to\infty}\frac{P_{\rm Q}^*(R)}{R^{2/3}}
&\le\frac{6^{2/3}}{3(1+c)^{1/3}},\\
\liminf_{R\to\infty}R^{1/3}\Gamma\mathcal D_{\rm Q}^*(R)
&\ge\left(\frac{3(1+c)}{2}\right)^{2/3}.
\end{aligned}
```

Setting $`c=0`$ recovers the relaxed constants in [the precision bound (R11)](restart_and_hazard.md#unique-optimum-of-the-relaxed-precision-envelope) and [the timing bound (T8)](timing_diffusion.md#sharp-relaxed-timing-envelope). The positive correction rules out even asymptotic saturation of either one. Its size is a conservative bound. The exact quantum constants and the existence of corresponding normalized limits are open.
