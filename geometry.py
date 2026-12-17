"""Independent continuous diagnostics for both product axes and full matrix perturbations.
Moderate radii in this file are not covered by the small-r theorem.
"""
import numpy as np
from itertools import combinations
from math import log
if not __debug__:raise ValueError("enable assertions")
R=np.random.default_rng(6226)
def normal(x):return x/np.linalg.norm(x)
def rand(shape):return normal(R.normal(size=shape)+1j*R.normal(size=shape))
def join(vs):
    a=vs[0]
    for v in vs[1:]:a=np.kron(a,v)
    return a
def align(x,y):
    a=np.vdot(x,y)
    return x*a/abs(a) if a else x
def ip(X,Y):return np.vdot(X,Y).real
def ns(X):return ip(X,X)
def H(x):
    v=np.linalg.svd(x,compute_uv=False)**2
    return -v[v>0]@np.log(v[v>0])
def examine(d,n,kind):
    m=d**n
    def flip(X,i):
        return X.reshape((d,)*(2*n)).swapaxes(i,i+n).reshape(m,m)
    def T(X):return sum(flip(X,i) for i in range(n))
    def red(x,i):
        u=np.moveaxis(x.reshape((d,)*n),i,0).reshape(d,-1)
        return u@u.conj().T
    A,B=rand(m),rand(m)
    if kind==0:
        A=np.zeros(m,complex)
        B=np.zeros(m,complex)
        for i in range(d):
            j=i*((m-1)//(d-1))
            A[j]=np.exp(1j*i)/np.sqrt(d)
            B[j]=np.exp(-1j*i)/np.sqrt(d)
    elif kind==1:
        A=np.eye(m)[0]+A*1e-5;B=np.eye(m)[-1]+B*1e-5
        A,B=normal(A),normal(B)
    elif kind==2 and d>=4:
        A=np.zeros(m,complex);B=np.zeros(m,complex)
        A[0],A[(m-1)//(d-1)]=rand(2)
        B[-1],B[-1-(m-1)//(d-1)]=rand(2)
    c=delta=0.
    av=[];bv=[]
    for i in range(n):
        a,b=red(A,i),red(B,i)
        c+=ip(a,b)
        delta+=1-ns(a)*ns(b)
        x=np.linalg.eigh(a)[1][:,-1]
        y=np.linalg.eigh(b)[1][:,-1]
        if abs(np.vdot(x,y))>1-1e-10:y=rand(d)
        av.append(x);bv.append(normal(y-np.vdot(x,y)*x))
    P=np.outer(A,B)
    ref=np.outer(align(join(av),A),align(join(bv),B))
    D=ns(P-ref)
    W=T(P)
    e=1e-10
    assert abs(ip(P,W)-c)<e
    assert D<=4*delta+2*d*d*c+e
    Q=P-ref
    v=T(Q)
    assert abs(ip(v,Q))<=7*d*d*c+e
    assert ns(v)<=n*D+7*n*d*d*c+e
    assert ip(v,T(v))>=-6*n*n*d*d*c-e
    assert ns(T(v))<=3*n*n*D+7*n**3*d**3*c+e
    assert ns(W@W.conj().T)<=n-delta+n**4*d*c+e
    assert np.linalg.norm(W,2)**2<=1+2*n*n*np.sqrt(max(0,c))+e

    r=.05
    a0=(1+r*r)**(-n/2)
    Z0=np.zeros_like(P)
    for k in range(1,n+1):
        for I in combinations(range(n),k):
            f=ref
            for i in I:f=flip(f,i)
            for i in I:assert abs(np.vdot(f,P))<=3*d*d*ip(red(A,i),red(B,i))+e
            Z0+=a0*((-r)**k/r)*f
    L=-2*log(r)
    b=L/(1-r*r);t=b*r
    X=a0*ref+r*Z0
    assert abs(H(X)+t*ip(X,T(X))-n*(np.log1p(r*r)-b*r*r))<e
    def trial(Z):
        a2=1-r*r*ns(Z)
        return ((-a2*np.log1p(-r*r*ns(Z))+H(r*Z))/r**2+t*ip(Z,T(Z))
                +2*b*np.sqrt(a2)*ip(T(ref),Z))
    direction=normal(ref+rand(P.shape)*.5)
    h=1e-6
    slope=(trial(Z0+h*direction)-trial(Z0-h*direction))/(2*h)
    assert abs(slope)>.1
    return abs(slope+2*n*t*a0*ip(ref,direction))

if __name__=="__main__":
    residual=[examine(d,n,k%5) for d,n in [(3,2),(3,3),(4,2),(4,3)] for k in range(20)]
    assert max(residual)<1e-6
    print(len(residual),"trials, max corrected stationarity error %.3g"%max(residual))
    print("uncorrected derivative absolute value above 0.1 in all probes")
