"""Integer cross-checks by physical basis permutations; no floating input or entropy estimates."""
from itertools import product
from math import prod
import numpy as np
if not __debug__:raise ValueError("assertions required")
rng=np.random.default_rng(90226)

# Gaussian integers in two signed integer arrays.
def mm(a,b):
    x,y=a;u,v=b
    return x@u-y@v,x@v+y@u
def dag(a):return a[0].T,-a[1].T
def word(*args):
    a=args[0]
    for b in args[1:]:a=mm(a,b)
    return tuple(int(z.trace()) for z in a)
def square(a):return sum(int(z)**2 for z in a)
def norm(a):return sum(int(v)**2 for x in a for v in x.ravel())
def red(a,I,n,d):
    perm=list(I)+[j for j in range(n) if j not in I]
    x=tuple(z.reshape((d,)*n).transpose(perm).reshape(d**len(I),-1) for z in a)
    return mm(x,dag(x))
def swap(P,j,n,d):
    return tuple(z.reshape((d,)*(2*n)).swapaxes(j,n+j).reshape(z.shape) for z in P)
def lift(x,d):
    return tuple(np.kron(z,np.eye(d,dtype=np.int64)) for z in x)

def run(n,d,kind):
    # Absolute-product sums in a four-factor trace are bounded by
    # (d^n)^4 * 16^4 * 8, below 2^63, also for reduced-density traces
    # (expand the contracted indices). Larger final products are Python ints.
    m=d**n
    assert 8*m**4*16**4<2**63
    def ket(k):
        y=rng.integers(-2,3,(2,m),dtype=np.int64)
        if kind==1:
            y[:]=0
            y[0,0 if k==0 else -1]=1
        if kind==2 and d>=4:
            y[:]=0
            y[0,sum((2*k)*d**j for j in range(n))]=1
            y[1,sum((2*k+1)*d**j for j in range(n))]=1
        if kind==3:y[1,:]=0
        return tuple(z.reshape(-1,1) for z in y)
    A,B=ket(0),ket(1)
    P=mm(A,tuple(z.T for z in B))
    N=norm(A)*norm(B)
    assert norm(P)==N>0
    U=[swap(P,j,n,d) for j in range(n)]
    a=[red(A,[i],n,d) for i in range(n)]
    b=[red(B,[i],n,d) for i in range(n)]
    c=[word(i,j)[0] for i,j in zip(a,b)]
    miss=0
    for i,j in product(range(n),repeat=2):
        w=word(dag(U[j]),U[i],dag(U[i]),U[i])
        if i==j:
            assert w==(word(a[i],a[i])[0]*word(b[i],b[i])[0],0)
            continue
        Aij=red(A,[i,j],n,d);Bij=red(B,[i,j],n,d)
        assert word(dag(U[i]),U[j])==word(Aij,Bij)
        assert word(Aij,Bij)[0]<=d*c[i]
        assert norm(mm(dag(U[i]),U[j]))<=d*c[i]*c[j]
        assert norm(mm(U[i],dag(U[j])))<=d*c[i]*c[j]
        assert w==word(Aij,lift(b[i],d),Bij,lift(a[i],d))
        bad=word(Aij,lift(a[i],d),Bij,lift(b[i],d))
        miss+=int(bad!=w)
        assert square(w)<=(d*c[i]*N)**2
    for i,j,k,l in product(range(n),repeat=4):
        if i==j==k==l:continue
        v=word(U[i],dag(U[j]),U[k],dag(U[l]))
        # Two opposite changes give the product bound. For the three-one
        # case only the weaker bound from the first version is used.
        if (i!=j and k!=l) or (i!=l and k!=j):
            assert square(v)<=d*d*c[i]*c[j]*c[k]*c[l]
        else:assert square(v)<=(d*N*sum(c))**2
    return n**4-n,miss

if __name__=="__main__":
    pairs=[(2,3),(2,4),(3,3),(3,4),(4,2)]
    data=[run(n,d,i%5) for n,d in pairs for i in range(10)]
    count,wrong=map(sum,zip(*data))
    assert wrong>0
    print(len(data),"products;",count,"words using improved overlap test;",wrong,"incorrect filter orders detected")
