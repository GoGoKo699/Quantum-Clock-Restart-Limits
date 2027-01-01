"""How do clocks behave when early faults are strongly suppressed?"""
from math import exp, log, isclose

for R in (10., 100., 1.e4, 1.e8):
    y = 1/(2*log(R)**.5)
    assert isclose(-1/y**2, -4*log(R), rel_tol=1.e-12)
    print("Strength ratio", R, "fault probability", exp(-1/y**2))
    u = y**-2
    ratio = (exp(-4*u)-exp(-16*u))/(1-exp(-4*u))
    assert ratio >= .5*exp(-4*u)
print("OK")
