"""Outward ball diagnostics at scales inside the theorem, using disjoint local alphabets."""
from flint import arb as A,ctx
from math import comb
if not __debug__:raise ValueError("enable assertions")

def binary(x):
    if x==0:return A(0)
    return -x*x.log()-(1-x)*(-x).log1p()

def examine(bits,L):
    ctx.prec=bits
    r=(-A(L)/2).exp()
    z=r*r
    b=L/(1-z)
    target=z.log1p()/z-b
    assert z.log1p()/z>A('0.9999') and z.log1p()/z<A('1.0001')
    assert not (1+z).log()/z>A('0.9999')  # direct addition loses this scale
    # Independent binomial spectrum and adjacent-subset matrix elements.
    for n in (1,2,3,5,8):
        assert L>=1024 and n*16*r*L<=A('1e-14')
        rest=sum(comb(n,k)*z**(k-1)*k*L for k in range(1,n+1))
        entropy=n*z.log1p()/z+rest/(1+z)**n
        edges=sum(comb(n,k)*(n-k)*z**k for k in range(n))
        value=entropy-2*b*edges/(1+z)**n
        assert value.overlaps(n*target)
        assert abs(value-n*target)<A('1e-38')
        assert entropy+2*b*edges/(1+z)**n>n*target  # wrong sign
    # n=2, A on local {0,1}, B on {2,3}, both lab vectors internally paired.
    # X=aP-k*r*(F1+F2)P has three mutually row- and column-orthogonal terms.
    # Each F_i P has Schmidt probabilities the product of the two binary laws.
    best=A(100)
    count=0
    for u in [A(0),A(1)/2,A(1)/7,A('1e-25')]:
        for v in [A(0),A(1)/2,A(1)/5,A('1e-25')]:
            for k in [A(1),1+A('1e-15'),A('0.99'),A('1.01')]:
                if u==0 and v==0 and k==1:continue
                a2=1-2*k*k*z
                H=-a2*(-2*k*k*z).log1p()/z+2*k*k*(L-2*k.log()+binary(u)+binary(v))
                gap=H-4*a2.sqrt()*b*k-2*target
                assert gap>0
                if gap<best:best=gap
                count+=1
    print(bits,"bits, L =",L,"five tensor seeds enclosed, five sign controls,",count,
          "strict gaps, sample minimum",best.str(8))

if __name__=="__main__":
    examine(252,1024)
    examine(368,2048)
