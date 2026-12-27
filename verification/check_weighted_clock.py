"""Independent finite checks of the weighted translation clock.

Compare the exact piecewise survival calculation with the ordinary matrix
description. The quadratures and linear solves are floating-point diagnostics.
"""

import numpy as np
import scipy.linalg as la
from scipy.special import roots_legendre


def quadrature(length, order):
    """One Gauss rule per unit interval, with a boundary at the onset."""
    assert length % 2 == 0
    nodes, weights = roots_legendre(order)
    left = np.arange(-length // 2, length // 2)
    x = (left[:, None] + 0.5 + 0.5 * nodes).ravel()
    return x, np.tile(0.5 * weights, length)


def clock(length):
    """Build H and K separately before checking the no-tick identity."""
    x, dx = quadrature(length, 24)
    half = length // 2
    a = 2 * np.log1p(half) / length
    w = np.exp(2 * a * x) / (1 + np.maximum(0, x)) ** 4
    h = 4 * (x > 0) / (1 + np.maximum(0, x))
    k = np.arange(-length, length + 1)
    basis = np.exp(2j * np.pi / length * np.outer(x, k))
    gram = basis.conj().T @ ((w * dx)[:, None] * basis)
    tick_form = basis.conj().T @ ((w * dx * h)[:, None] * basis)
    C = la.cholesky(gram)
    inv = la.inv(C)
    diagonal = -a - 2j * np.pi * k / length
    B = (C * diagonal[None, :]) @ inv
    K = inv.conj().T @ tick_form @ inv
    H = 0.5j * (B - B.conj().T)
    defect = la.norm(B + B.conj().T + K, 2)
    assert defect < 2e-8
    eig = la.eigvalsh(K)
    assert eig.min() > -2e-9 and eig.max() < 4

    # Fourth power in the coordinate representation by Fourier convolution.
    m = length // 4
    coeff = np.ones(2 * m + 1) / (2 * m + 1)
    coeff = np.convolve(coeff, coeff)
    coeff = np.convolve(coeff, coeff)
    coeff = np.pad(coeff, length - 4 * m) * np.exp(2j * np.pi * k / 4)
    psi = C @ coeff
    psi /= la.norm(psi)
    return -1j * H - K / 2, psi, la.norm(H, 2), la.norm(K, 2), defect


def scalar_moments(length):
    """Integrate the piecewise survival analytically in time for each phase."""
    half = length // 2
    q = (1 + half) ** -4
    x, dx = quadrature(length, 17)
    m = length // 4
    r = (x + length / 4) / length
    packet = (np.sinc((2 * m + 1) * r) / np.sinc(r)) ** 4
    w = np.exp(4 * np.log1p(half) * x / length) / (1 + np.maximum(0, x)) ** 4
    prob = w * packet ** 2 * dx
    prob /= prob.sum()

    # The first active interval is [start, end]. The other one, if present,
    # begins at reentry and ends at length. Survival is flat between them.
    start = np.maximum(0, -x)
    y = 1 + np.maximum(0, x)
    end = half - x
    reentry = length - np.maximum(0, x)
    plateau = q * y ** 4
    p0 = (y ** -3 - (1 + half) ** -3) / 3
    p1 = (y ** -2 - (1 + half) ** -2) / 2
    r0 = (1 - y ** -3) / 3
    r1 = (1 - y ** -2) / 2

    # Integral of S and of t*S over the first lap.
    A = start + y ** 4 * p0 + plateau * (reentry - end + r0)
    B = (start ** 2 / 2 + y ** 4 * (p1 - (1 + x) * p0)
         + plateau * ((reentry ** 2 - end ** 2) / 2 + r1 + (length - x - 1) * r0))
    # S(t+length) = q*S(t) sums all later laps, including their time shift.
    mean = prob @ A / (1 - q)
    second = 2 * (prob @ B + length * q * mean) / (1 - q)
    return np.array([mean, second - mean ** 2])


def renewal(B, psi, gamma=0):
    """Clean survival integrated against exp(-gamma*t) and t*exp(-gamma*t)."""
    A = B - gamma * np.eye(len(B)) / 2
    rho = np.outer(psi, psi.conj())
    Z = la.solve_continuous_lyapunov(A, -rho)
    u = Z.trace().real
    w = la.solve_continuous_lyapunov(A, -Z).trace().real
    p = 1 - gamma * u
    return np.array([u / p, (2 * w - u * u) / (p * p)])


def noisy_direct(B, psi, gamma):
    """Full density-matrix generator with the hidden reset term retained."""
    d = len(B)
    rho = np.outer(psi, psi.conj()).ravel()
    identity = np.eye(d)
    trace = identity.ravel()
    A = (np.kron(B, identity) + np.kron(identity, B.conj())
         + gamma * (np.outer(rho, trace) - np.eye(d * d)))
    z = la.solve(A, -rho)
    u = (trace @ z).real
    v = 2 * (trace @ la.solve(A, -z)).real - u * u
    return np.array([u, v])


def check_bounds(mean, var, d, rate):
    """Check the finite dimension and onset propositions in strength-one units."""
    y = 1 / (2 * d)
    assert var / mean ** 2 >= y / np.tanh(y) - 1
    delay = (np.log1p(rate * mean) - np.log1p(rate)) / rate
    assert delay >= 1 / 16 and rate <= 1
    # Evaluate the actual variance of a delayed exponential at this mean.
    # Accumulate in extended precision to limit cancellation at small rates.
    r = np.longdouble(rate)
    m = np.longdouble(mean)
    p = 1 / (1 + r * m)
    tau = (np.log1p(r * m) - np.log1p(r)) / r
    b = p * (tau + 1 / (1 + r))
    relaxed = (1 - p ** 2 - 2 * r * b) / (r * p) ** 2
    assert var >= relaxed + 1 / 196608


def main():
    for length in (8, 12, 16, 24, 32, 64, 128):
        B, psi, h, k, err = clock(length)
        mean, var = renewal(B, psi)
        ref = scalar_moments(length)
        np.testing.assert_allclose([mean, var], ref, rtol=1e-7, atol=1e-8)
        assert abs(mean - length / 4) < 1 and 0 < var < 1

        # Negative control. Treating the Fourier basis as orthonormal gives
        # constant hazard 2a. Its predicted mean misses the survival integral.
        flat = length / (4 * np.log1p(length // 2))
        assert abs(flat - ref[0]) > 0.1

        # This finite test scale is checked on each instance. The proof uses
        # its own size-independent bound, with no assumed numerical value.
        assert max(h, k) < 8
        ratio = (2 * length) ** 3
        noisy_mean, noisy_var = renewal(B / 8, psi, 1 / ratio)
        check_bounds(noisy_mean, noisy_var, len(B), 1 / ratio)
        if length <= 12:
            full = noisy_direct(B / 8, psi, 1 / ratio)
            print("noisy Liouville errors", length, abs(full - [noisy_mean, noisy_var]))
            np.testing.assert_allclose(full, [noisy_mean, noisy_var], rtol=1e-8, atol=1e-8)
        print(f"L={length:3} d={len(B):3} H={h:.6f} K={k:.6f} "
              f"clean={mean:.8f},{var:.8f} scalar err={np.max(abs([mean,var]-ref)):.3g} "
              f"K defect={err:.3g} scaled P={noisy_mean**2/noisy_var/ratio**(2/3):.8f} "
              f"scaled D={noisy_var/noisy_mean*ratio**(1/3):.8f} flat={flat:.6f}")


if __name__ == "__main__":
    main()
