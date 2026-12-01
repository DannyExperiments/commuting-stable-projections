from fractions import Fraction as F
from itertools import product
from collections import defaultdict

def check(n):
    basis = list(product(range(2*n), repeat=2))
    def swap(t):
        return t[::-1]
    def a(t):
        x,y=t
        if x%2 == y%2:
            return 0
        i,j = (x//2,y//2) if x%2==0 else (y//2,x//2)
        return int(i<j)
    def op(t,sign):
        v=defaultdict(F)
        v[t]+=F(1,2)
        v[swap(t)]+=F(sign(t),2)
        return {k:c for k,c in v.items() if c}
    P=lambda t: op(t,lambda _:1)
    Q=lambda t: op(t,lambda s:2*a(s)-1)
    def comp(L,R,t):
        v=defaultdict(F)
        for u,c in R(t).items():
            for k,d in L(u).items():
                v[k]+=c*d
        return {k:c for k,c in v.items() if c}
    for t in basis:
        assert comp(P,P,t)==P(t) and comp(Q,Q,t)==Q(t)
        assert comp(P,Q,t)==comp(Q,P,t)==(P(t) if a(t) else {})
    for i,j in product(range(n),repeat=2):
        t=(2*i,2*j+1)
        assert comp(P,Q,t).get(t,0)==F(int(i<j),2)
    print(f"n={n}: {len(basis)} tensor basis vectors, {n*n} product-state tests passed")
for n in (2,3,5,10):
    check(n)
