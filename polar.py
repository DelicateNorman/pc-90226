"""Independent physical swaps vs resolved Schmidt terms, two orthogonalizations."""
from collections import Counter
from itertools import product
import numpy as np
if not __debug__:raise ValueError("assertions required")
rng=np.random.default_rng(9022603)
def mat(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
def unit(x):return x/np.linalg.norm(x)
def ns(x):return np.vdot(x,x).real

def trial(d,n,kind):
    N=d**n
    size=max(N,n*d*d)
    A,B=unit(mat(N)),unit(mat(N))
    if kind==0:
        # Correlated labs, disjoint local alphabets.
        A=np.zeros(N,complex);B=A.copy()
        h=(N-1)//(d-1)
        A[0],A[h]=unit(mat(2))
        B[-1],B[-1-h]=unit(mat(2))
    elif kind==1:
        A=np.eye(N,dtype=complex)[0];B=A.copy()
    elif kind==2 or kind==3:
        # High- and low-overlap branches at fixed dimension.
        A=np.eye(N)[0]+mat(N)*(.002 if kind==2 else .015)
        B=np.eye(N)[-1]+mat(N)*(.001 if kind==2 else .01)
        A,B=unit(A),unit(B)
    elif kind==4:
        h=(N-1)//(d-1)
        A=np.zeros(N,complex);B=A.copy()
        for i in range(d):
            A[h*i]=1/np.sqrt(d);B[h*i]=np.exp(1j*i)/np.sqrt(d)
    def axis(a,i):
        return np.moveaxis(a.reshape((d,)*n),i,0).reshape(d,-1)
    def back(x,y,i):
        a=np.outer(x,y).reshape((d,)*n)
        return np.moveaxis(a,0,i).reshape(-1)
    def pad(x):return np.pad(x,(0,size-N))
    def resolve(a,i):
        u,s,v=np.linalg.svd(axis(a,i),full_matrices=False)
        return [(u[:,j],v[j],s[j]) for j in range(d) if s[j]>1e-13]
    X=[];Y=[];w=[];sites=[];c=[]
    W=np.zeros((size,size),complex)
    for i in range(n):
        f=np.outer(A,B).reshape((d,)*(2*n)).swapaxes(i,n+i).reshape(N,N)
        W[:N,:N]+=f
        c.append(ns(axis(A,i).conj().T@axis(B,i)))
        for (a,x,u),(b,y,v) in product(resolve(A,i),resolve(B,i)):
            X.append(pad(back(b,x,i)))
            Y.append(pad(back(a,y,i)).conj())
            w.append(u*v)
            sites.append(i)
    X,Y=np.stack(X,1),np.stack(Y,1)
    w=np.array(w);sites=np.array(sites);s=sum(c);eps=3e-9
    assert ns(W-(X*w)@Y.conj().T)<1e-20
    G=X.conj().T@X
    J=Y.conj().T@Y
    for i in range(n):
        for j in range(n):
            if i==j:continue
            ix=np.ix_(sites==i,sites==j)
            assert np.sum(np.abs((G*J.conj()*np.outer(w,w))[ix]))<=d*d*c[i]+eps
            for Z in [G,J]:
                assert ns((Z*np.outer(w,w))[ix])<=d*c[i]*c[j]+eps
    # Full polar factor by SVD; second check uses the eigenvalue formula
    # for the positive square roots and compares traces instead.
    def polar(Z):
        U,S,V=np.linalg.svd(Z,full_matrices=True)
        return U[:,:len(S)]@V,U[:,len(S):],S
    def root(G):
        a,u=np.linalg.eigh(G)
        return (u*np.sqrt(np.maximum(0,a)))@u.conj().T
    h=w**2>=s
    m=len(w[h])
    a,b=X[:,h],Y[:,h]
    E=np.zeros_like(W)
    if m:
        L,Lp,l=polar(a)
        R,Rp,k=polar(b)
        assert ns(L.conj().T@L-np.eye(m))+ns(R.conj().T@R-np.eye(m))<eps
        E=(L*w[h])@R.conj().T
        old=(a*w[h])@b.conj().T
        value=np.trace((root(a.conj().T@a)*w[h])@(root(b.conj().T@b)*w[h]))
        assert abs(value-np.vdot(E,old))<eps
        assert ns(old-E)<=5*n*d*d*s+eps
    else:Lp=Rp=np.eye(size)
    m2=len(w[~h])
    E+=(Lp[:,:m2]*w[~h])@Rp[:,:m2].conj().T
    assert ns(E-W)<=24*n*d*d*s+eps
    assert np.allclose(np.linalg.svd(E,compute_uv=False),np.pad(np.sort(w)[::-1],(0,size-len(w))))
    return "none" if not m else "all" if not m2 else "split"

def singular():
    # Separate linear algebra probe with dependent columns, not required
    # to come from a physical swap. Compare polar completion with Gram route.
    for k in (2,3,6,12):
        a=unit(mat(k+3))
        Z=np.column_stack([a*np.exp(1j*j) for j in range(k)])
        U,s,V=np.linalg.svd(Z,full_matrices=False)
        Q=U@V
        G=Z.conj().T@Z
        H=G/np.sqrt(k)
        assert np.linalg.matrix_rank(Z)==1
        assert ns(Q.conj().T@Q-np.eye(k))<1e-22
        assert ns(Z-Q@H)<1e-22 and ns(H@H-G)<1e-22
        assert ns(Z-Q)<=ns(G-np.eye(k))+1e-12
        assert ns(Z.conj().T@Z-np.eye(k))>1
    print("4 rank-one Gram probes with singular isometric completions passed")

if __name__=="__main__":
    counts=Counter(trial(d,n,t%6) for d,n in ((4,2),(5,2),(4,3)) for t in range(36))
    assert min(counts[key] for key in ["all","none","split"])>0
    print(sum(counts.values()),"complex products, large terms retained:",dict(counts))
    singular()
