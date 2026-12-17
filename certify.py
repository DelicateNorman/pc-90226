"""Rational envelope checks for the stated theorem, not an all-state verifier."""
from fractions import Fraction as Q
from math import factorial
import sympy as s
if not __debug__:raise ValueError("enable assertions")
L,r,n,d=s.symbols('L r n d',positive=True)

def upper(polynomial,M,w):
    # Nonnegative Laurent terms in L, polynomial in n, d, r.
    # Use n>=1, d>=1, n*d^2*r*L<=w; remaining exp(-L/2) beats powers of L.
    total=Q(0)
    for term in s.Add.make_args(s.expand(polynomial)):
        e=term.as_powers_dict()
        a,b,c,h=[int(e[x]) for x in (L,r,n,d)]
        coeff=term/(L**a*r**b*n**c*d**h)
        assert coeff.is_Rational and coeff>=0 and min(b,c,h)>=0
        j=max(c,(h+1)//2)
        assert b>=j and 2*(a-j)<=M*(b-j)
        total+=Q(int(coeff.p),int(coeff.q))*w**j*Q(M)**(a-j)*Q(1,2)**((M//2)*(b-j))
    return total

def budgets():
    # Each positive expression must be at most one. b<=2L and t<=2Lr.
    return {
      "b upper":2*r*r,
      "initial sphere":4*n*L*r,
      "slope loss in (8)":24*n*L*r*(1+2*d)/L,
      "comparison sphere":2*r**2*625*n,
      "near scalar roots":20*r,
      "small tangent":(400*L*r+20*(2*L+4))/(10**4*L),
      "large tangent":(2000*r+200)/(10**4*L),
      "Hessian cost":(10**4*L*r+20*r**2*625*n+32*L*r**2*25*n)/(50000*L*r),
      "symmetric sum":4*n*r,
      "cross variation":(4*L*(n+1)*r**2+8*L*r**2*625*n)/(6000*L*r),
      "singular shift":n*r,
      "sum of errors (12), E":20*(2*n*r+s.Rational(1,40)+200000*r),
      "sum of errors (12), Delta":100*(4000000*L*n*r+5120*L*n**2*r**2),
      "sum of errors (12), c":20*((4000000*L*n*r+5120*L*n**2*r**2)*d**2*r/L
                       +127*n*d**2*r+2240*(n*r*d)**3+40*n**2*d**2*r**2),
      "translated Taylor":(24+11520*r/L)/40,
      "Young, Delta":s.Rational(100,9)*(80/L+2800*r*n),
      "Young, c":20*(2800*r*n*d**2*r/L+77*n*d**2*r),
      "curvature":(24+7+L/2)*100/(54*L),
    }

def certify(M,w):
    if type(M)!=int or not 1<=M<=10**6 or type(w)!=Q or not 0<w<=1:raise ValueError
    # Side estimates: log(625)<7, L/6>=log(16L^2) at L=M and beyond.
    if M<120 or 2**(M//6)<=16*M*M:raise ValueError
    assert sum(Q(7**j,factorial(j)) for j in range(25))>625
    if 2*w>Q(1,8):raise ValueError
    for name,x in budgets().items():
        if upper(x,M,w)>=1:raise ValueError(name)
    assert Q(64,100)*Q(5,4)<=Q(85,100)
    assert Q(64,100)*5*24<=77
    assert Q(99,100)-Q(9,100)==Q(9,10)

def check():
    certify(1024,Q(1,10**14))
    bad=[(True,Q(1,1000)),(0,Q(1,100)),(128,Q(1,10**15)),(700,Q(1,10**14)),
         (1024,Q(0)),(1024,Q(1,10**6)),(1024,1e-14),(1024,Q(-1,100))]
    for a in bad:
        try:certify(*a)
        except ValueError:pass
        else:raise AssertionError(a)
    print(len(budgets()),"scalar envelopes verified and",len(bad),"controls rejected")
    j=s.symbols("j")
    t=L*r/(1-r**2)
    assert s.cancel(j*L-t*((n-j)*r+j/r)+n*t*r)==0
    assert s.cancel(L*r**2/(1+r**2)-2*t*r/(1+r**2)+t*r)==0
    assert s.cancel(L*r**2/(1+r**2)-2*t*r/(1+r**2)+t*r**2)!=0
    print("slope stationarity and value identity; wrong r factor detected")

if __name__=="__main__":check()
