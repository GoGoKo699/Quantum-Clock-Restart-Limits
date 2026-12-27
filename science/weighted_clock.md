# A translating clock with bounded timing spread

[Scientific overview](README.md) · [Clock model](model.md) · [Why the leading constants differ](onset_gap.md)

A wavepacket travels around a circle before reaching an absorbing region. To double the delay, double the circumference and keep the packet width fixed. The difficulty is making that picture exact in a finite quantum system. Even rare passages through the absorber can spoil the variance if a missed tick costs another lap.

We choose the inner product so that the packet translates **exactly** between ticks. Its norm then decreases as it crosses the absorber. The absorber is strongest at the entrance and weakens with distance. This choice controls the probabilities of long delays while keeping the generator bounded.

## Two resource limits

Let $`d`$ cap the Hilbert-space dimension of all internal clockwork. Use the [complete-reset model](model.md), with intrinsic strength $`\Gamma`$ and independent hidden fault rate $`\gamma`$. Set $`R=\Gamma/\gamma`$. Let $`P_{\rm Q}^*(d,R)`$ be the supremum of the precision of actual tick intervals and $`\mathcal D_{\rm Q}^*(d,R)`$ the infimum of their [calibrated timing diffusion](timing_diffusion.md#calibrated-count-readout).

**Theorem.** Uniformly for integer dimensions $`d\ge1`$ and real ratios $`R\ge1`$, write $`m_*=\min\{d,R^{1/3}\}`$. Then

```math
\begin{aligned}
P_{\rm Q}^*(d,R)&=\Theta(m_*^2),\\
\Gamma\mathcal D_{\rm Q}^*(d,R)&=\Theta(1/m_*).
\end{aligned}
```

One choice of clock attains both orders simultaneously. With no cap, the optimal orders are $`R^{2/3}`$ and $`R^{-1/3}`$ respectively. As faults become rare, either order requires at least a constant times $`R^{1/3}`$ dimensions, and that many suffice up to a constant factor. With faults absent, the construction has clean precision of order $`d^2`$.

The constants implicit in these order statements are independent of both budgets. The [onset bound](onset_gap.md) rules out the sharp constants of the larger bounded-hazard class. The actual leading constants for quantum clocks remain open.

## A bound on every first-tick density

Let $`\Phi_t`$ be the completely positive, trace-nonincreasing evolution conditioned on **no observed tick**, including unobserved resets and any intrinsic uncounted jumps. It acts on the clockwork alone. The tick effect is $`K`$. Define $`E_t=\Phi_t^*(K)`$ with the trace adjoint and $`f(t)=\mathrm{tr}(E_t\rho_0)`$, the actual waiting-time density.

For $`0\le s\le t`$, time homogeneity gives

```math
\begin{aligned}
f(t)&=\mathrm{tr}\bigl[E_s\Phi_{t-s}(\rho_0)\bigr]\\
&\le\mathrm{tr}(E_s).
\end{aligned}
```

Indeed a subnormalized positive state is bounded above by the identity. The integral of the first-tick effect density is at most the identity, since each input state gives total probability at most one. More explicitly, the instantaneous loss of trace is the tick intensity. Thus

```math
t f(t)\le \mathrm{tr}\int_0^t E_s\,ds
=\mathrm{tr}\bigl[I-\Phi_t^*(I)\bigr]\le d.
```

This uses the same physical idea as the [dimension bound of Yang and Renner](../references/REFERENCES.md#yang2020). The states reached after different waits have to encode enough information about when the tick is due. The trace argument gives a direct pointwise estimate for the present semigroup.

To convert it to a variance bound, put $`g(t)=d/t`$ on $`[A,B]`$ and zero elsewhere. Choose $`B/A=e^{1/d}`$ and $`d(B-A)=\mu=\mathbb E T`$. Then $`g`$ is a probability density with the same mean as $`f`$. Inside the interval $`f\le g`$ and outside $`f\ge g`$. Therefore

```math
\int_0^\infty (t-A)(t-B)(f(t)-g(t))\,dt\ge0.
```

The constant and linear terms cancel. Using the second moment $`d(B^2-A^2)/2`$ of $`g`$ gives

```math
\begin{aligned}
\frac{1}{P}
&\ge\frac{1}{2d}\coth\!\left(\frac{1}{2d}\right)-1\\
&=\frac{1}{12d^2}+O(d^{-4}).
\end{aligned}
```

The right side of the inequality is positive for every finite $`d`$. This proves a uniform $`O(d^2)`$ ceiling. It also applies to clean clocks with a normalized waiting law and finite moments. Independently, the [hazard ceiling (R10)–(R11)](restart_and_hazard.md#unique-optimum-of-the-relaxed-precision-envelope) gives $`P=O(R^{2/3})`$ for $`R\ge1`$ by continuity and its weak-fault asymptotics. Finally [the variance floor (R12)](restart_and_hazard.md#the-inherited-accuracy-resolution-bound) implies

```math
\Gamma\mathcal D
=\frac{\Gamma\sqrt{\mathrm{Var}T}}{\sqrt P}
\ge\frac{1}{\sqrt P}.
```

These estimates prove the converse for both objectives.

## Exact translation in finite dimension

First work in auxiliary units of time. Fix an integer $`L\ge8`$. On the circle of length $`L`$ represented by $`[-L/2,L/2)`$, use the following periodic profile and weight.

```math
\begin{aligned}
h(x)&=\begin{cases}
4/(1+x),&0\le x\lt L/2,\\
0,&-L/2\le x\lt0,
\end{cases}\\
2a&=\frac{4\ln(1+L/2)}{L},\\
w(x)&=\exp\!\left(2ax-\int_0^x h(v)\,dv\right).
\end{aligned}
```

The average of $`h`$ is $`2a`$, so $`w`$ is continuous, positive and periodic. Use the space spanned by $`e^{2\pi i kx/L}`$ for integers $`-L\le k\le L`$, with inner product

```math
\langle f,g\rangle_w=\int_{-L/2}^{L/2}w(x)\overline{f(x)}g(x)\,dx.
```

The dimension is exactly $`2L+1`$. The circle is a convenient way to specify matrices. No device keeps a continuous phase variable or switches an interaction at a prescribed time.

Take $`B=-\partial_x-aI`$ on this space. Its adjoint uses the weighted inner product. Since the space is closed under differentiation,

```math
(e^{tB}\psi)(x)=e^{-at}\psi(x-t).
```

Integration by parts with periodic endpoints and $`w'=(2a-h)w`$ gives

```math
-\langle f,(B+B^\dagger)g\rangle_w
=\int_{-L/2}^{L/2}wh\,\overline f g\,dx.
```

Define the summed tick effect and Hamiltonian by

```math
K=-(B+B^\dagger),\qquad H=\frac{i}{2}(B-B^\dagger).
```

Thus $`0\le K\le4I`$ and $`B=-iH-K/2`$. For a normalized reset packet $`\psi`$ and any orthonormal basis, use the tick operators $`J_j=|\psi\rangle\langle j|\sqrt K`$. Their combined effect is $`K`$ and each tick resets the entire state. There are no other nominal jumps.

**Ordinary matrix coordinates.** Let $`G=C^\dagger C`$ be the positive Gram matrix of the Fourier basis in this inner product, with $`C`$ invertible. Multiply the packet's coefficient vector by $`C`$. In Euclidean coordinates use

```math
B_{\rm E}=C\,\mathrm{diag}_{k}(-a-2\pi i k/L)\,C^{-1}
```

and form the two physical matrices using the usual conjugate transpose. Omitting the similarity transform gives $`K=2aI`$ and an exponential waiting law of precision one. The choice of inner product determines the physical clock.

## Uniform strength

The eigenvalues of $`B`$ alone would give insufficient control because its eigenvectors need not be orthogonal. Instead bound the norm of translations. An arc of length $`s\le L/2`$ accumulates at most $`4\ln(1+s)`$ of the profile $`h`$, since the active half is decreasing. Also $`2as\le4\ln(1+s)`$ by concavity of the logarithm. Over the shorter arc between any two points the change of $`\ln w`$ is the difference of these two nonnegative contributions, up to orientation. Consequently

```math
\frac{w(x)}{w(y)}
\le (1+\mathrm{dist}(x,y))^4.
```

Changing variables in the norm yields $`\lVert f(\cdot-u)\rVert_w\le(1+|u|)^2\lVert f\rVert_w`$ for every real $`u`$.

To express the derivative as a superposition of translations, choose a smooth function of compact support equal to $`i\xi`$ on $`[-2\pi,2\pi]`$. Let $`q`$ be its inverse Fourier transform with forward kernel $`e^{-i\xi u}`$. It decays faster than every power, by repeated integration by parts. Every frequency in our space lies in that fixed interval. Testing each basis function therefore gives

```math
\begin{aligned}
f'(x)&=\int_{\mathbb R}q(u)f(x-u)\,du,\\
\lVert\partial_x\rVert_w
&\le\int_{\mathbb R}|q(u)|(1+|u|)^2\,du.
\end{aligned}
```

Let $`M`$ be the larger of four and this last integral. Since the real scalar $`-aI`$ cancels from $`H`$, we have $`\lVert H\rVert_w\le M`$. The same $`M`$ works at every size. Multiply both $`H`$ and $`K`$ by $`\Gamma/M`$, and the jumps by its square root. This meets both physical budgets. The clean times calculated below in auxiliary units are multiplied by $`M/\Gamma`$.

## The packet and the cost of a missed lap

Place the packet at $`x_*=-L/4`$. For $`m=\lfloor L/4\rfloor`$ take

```math
\begin{aligned}
F(x)&=\left(\frac{\sum_{k=-m}^m e^{2\pi i k(x-x_*)/L}}{2m+1}\right)^4,\\
\psi&=F/\lVert F\rVert_w.
\end{aligned}
```

Its degree is at most $`4m\le L`$. Write $`u`$ for the signed shortest displacement from $`x_*`$. The normalized sum has modulus at most one and equals a sine ratio. The bound $`|\sin(\pi u/L)|\ge2|u|/L`$ gives $`|F(x)|\le C_1(1+|u|)^{-4}`$. For $`|u|\le1/4`$ the real part of every summand is at least $`\cos(\pi/8)`$. Together with the two-sided weight comparison this gives $`\lVert F\rVert_w^2\ge C_2 w(x_*)`$ for a positive constant. Hence the probability density

```math
\pi_0(x)=w(x)|\psi(x)|^2\le C_3(1+|u|)^{-4}
```

has a uniformly bounded second moment of displacement. All three constants are independent of $`L`$.

Let $`Y`$ be the clean tick time in auxiliary units. The translation formula gives the exact survival

```math
\begin{aligned}
\Pr(Y\gt t)&=\lVert e^{tB}\psi\rVert_w^2\\
&=\int \pi_0(y)\exp\!\left(-\int_0^t h(y+s)\,ds\right)dy,
\end{aligned}
```

where the outer integral covers one period. This follows by substituting $`y=x-t`$ and using $`w(y+t)/w(y)`$. It permits computing moments as a mixture over starting points, without sampling or measuring a starting point in the experiment.

From every starting point a full lap has survival $`q_L=(1+L/2)^{-4}`$. After $`j`$ full laps it is $`q_L^j`$. The conditional second moment is thus bounded by $`L^2\sum_{j\ge0}(j+1)^2q_L^j=O(L^2)`$, uniformly over starting points.

For $`|u|\le L/8`$ the packet component travels exactly $`L/4-u`$ before entering the absorber. The survival for another $`s\le L/2`$ is $`(1+s)^{-4}`$. Its second moment of time beyond entry is bounded by

```math
\int_0^{L/2} 2s(1+s)^{-4}\,ds+O(q_L L^2)=O(1).
```

Indeed, the probability of reaching the end of this region is $`q_L`$. Conditional on reaching it, the additional time has second moment $`O(L^2)`$ by the full-lap bound. This also controls the square of that time plus $`L/2`$. For the remaining starting points $`|u|\gt L/8`$, the initial second moment gives probability $`O(L^{-2})`$, enough to pay for the uniform $`O(L^2)`$ bound. Averaging and including the entry-time displacement gives

```math
\mathbb E[(Y-L/4)^2]=O(1).
```

This step is essential. With a fixed positive probability of missing an entire lap, the number of complete laps missed from any starting point is geometric and independent of the subsequent time within the final lap, by periodicity. Its contribution to the variance alone would grow quadratically in $`L`$.

## Returning to physical time and adding faults

For the physical clean clock $`X=MY/\Gamma`$. With $`\mu_0=\mathbb E X`$ this yields

```math
\Gamma\mu_0=ML/4+O(1),\qquad
\Gamma^2\mathrm{Var}X=O(1).
```

The clean precision therefore grows at least quadratically in $`L`$ and the density bound above gives the matching upper order. Choose

```math
L=\left\lfloor\min\left\{\frac{d-1}{2},R^{1/3}\right\}\right\rfloor
```

when $`m_*`$ is sufficiently large. Then $`2L+1\le d`$, $`L=\Theta(m_*)`$ and $`L^3\le R`$. Add the independent faults, each resetting to $`\psi`$ with no tick. The clean relative variance $`c_0`$ and the exposure $`z`$ satisfy

```math
c_0=\frac{\mathrm{Var}X}{\mu_0^2}=O(L^{-2}),\qquad
z=\gamma\mu_0=O(L/R)=O(L^{-2}).
```

For large $`L`$, [Lemma R2](restart_and_hazard.md#stability-using-only-the-first-two-intrinsic-moments) applies. It gives $`\Gamma\mu=\Theta(L)`$ and $`1/P\le c_0+40z=O(L^{-2})`$. Therefore $`\Gamma\mathcal D=\Gamma\mu/P=O(1/L)`$. For bounded $`m_*`$, a one-state Poisson clock at rate $`\Gamma`$ attains both orders with uniform constants. This completes the proof.

The [finite checks](../verification/README.md#weighted-translation) compare the matrix calculation with the survival integral, including later laps. The [quasiideal construction](quantum_construction.md) gives a complementary route to the exponent through an earlier clean-clock theorem.
