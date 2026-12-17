"""Exact checks of explicit envelopes, constants, and the threshold algebra.
This certifies only scalar side conditions, not arbitrary input states.
"""
import sympy as s
from fractions import Fraction as Q
if not __debug__:raise ValueError("enable assertions")
L,r,n,d=s.symbols('L r n d',positive=True)
# exp(-L/4) <= 10^-27 L^-30 by monotonicity and e^x >= x^160/160!.
def upper(expr,M):
    out=Q(0)
    for term in s.Add.make_args(s.expand(expr)):
        a=term.as_powers_dict()
        i,j,k,h=[int(a[x]) for x in (L,r,n,d)]
        v=term/(L**i*r**j*n**k*d**h)
        assert v.is_Rational and v>=0 and min(j,k,h)>=0
        w=Q(int(v.p),int(v.q))*Q(1,M)**k
        if j:
            assert h<=2*j and i+k<=30
            w*=Q(1,10**27)*Q(M)**(i+k-30)
        else:
            assert h==0 and i+k<=0
            w*=Q(M)**(i+k)
        out+=w
    return out

def sides():
    B=25*n  # safely larger than the ball radius, except in the explicit Hessian line below
    return {
      "initial exponential bound":2592/L,
      "b above":2*r**2,
      "scaling sphere":2*r**2*B**2,
      "one-body overlap":108*n**3*d*r,
      "operator norm squared":432*n**6*r,
      "return in (8)":18*n**2*r,
      "binomial":4*n*r,
      "near scalar roots":20*(r+n*r**2),
      "Taylor at fixed P0":L**3*(10**5*L**2*r+20*r**2*B**2+4*r*L*n+32*L*r**2*B*n),
      "empty coefficient":L**3*2*L*n**2*r**2,
      "mixed remainder":L**3*(4*L*(n+1)*r**2*n+8*L*r**2*B**2*n+4*n*r*L),
      "complete square":762*n**2*d**2*r,
      "shifted Taylor":L**3*60*3*n*r,
      "Hessian on full ball":s.Rational(4+12*625,8000), # n>=1
      "Young mixed coefficient":(7/L**2+12544)/13000,
      "E coefficient":4*(4000*n+6/L**3)/L,
      "Delta coefficient":2*(52000*n/L+12/L**3),
      "c coefficient 1":12*n**4*d*r/L,
      "c coefficient 2":8*(117000*n**2/L+6/L**3)*d**2*r/L,
    }

def certify(M):
    if type(M)!=int or M<1 or M>10**8:raise ValueError
    if M<120 or 4**160*s.factorial(160)*10**27>=M**130:raise ValueError
    for name,x in sides().items():
        if upper(x,M)>=1:raise ValueError(name)

if __name__=="__main__":
    certify(10**6)
    for bad in [None,True,0,-1,12,500,10000,100000,10**10]:
        try:certify(bad)
        except ValueError:pass
        else:raise AssertionError(bad)
    print(len(sides()),"universal scalar budgets verified; 8 rejected inputs")
    j=s.symbols('j')
    t=L*r/(1-r**2)
    assert s.cancel(j*L-t*((n-j)*r+j/r)+n*t*r)==0
    assert s.cancel(L*r**2/(1+r**2)-2*t*r/(1+r**2)+t*r)==0
    assert s.cancel(L*r**2/(1+r**2)-2*t*r/(1+r**2)+t*r**2)!=0
    print("slope stationarity and value identity; wrong r factor detected")
