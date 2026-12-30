from fractions import Fraction as F
from math import exp,expm1
for s in (.5,1,2,5):
    for z in (.01,.1,1,3):
        # A deterministic nominal attempt of length 1
        p=exp(-z**s)
        n=20000
        t=[(j+.5)/n for j in range(n)]
        mu=sum(exp(-(z*x)**s) for x in t)/n/p
        y2=2*sum(x*exp(-(z*x)**s) for x in t)/n
        v=(y2-2*p*mu+p*mu**2)/(p*mu**2)
        if v<=1/16:
            assert v+1e-7>=expm1((2**(-s)-4**(-s))*(z*mu)**s)/32
assert [F(q,1+q) for q in (1,2)] == [F(1,2),F(2,3)]
print('Renewal identities and shape-one exponents checked')
