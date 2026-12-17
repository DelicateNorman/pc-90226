"""Alternative endgame: a rational three-variable bound without choosing Young weights."""
import sympy as s
from flint import arb,ctx
if not __debug__:raise ValueError("enable assertions")
x,y,z=s.symbols("x y z",real=True)
# x = sqrt(L)||E||, y = sqrt(Delta), z = sqrt(L c/r).
# sqrt(H) <= y+z; V and Vhat bounded by 4 and 9 times sqrt(n)(y+z).
# w bounds n*d^2*L*r; h=sqrt(w).  Keep all cross terms in (11).
def slack(h,curve=s.Rational(54,100)):
    w=h*h
    a=y+z
    b=x+5*h*z   # sqrt(L) ||J_1||; L K <= 24 n*d^2*r z^2
    gain=x*x+y*y+z*z/2
    # E term, V term, normalization, reference-axis overlap
    cost=10**5*w*((x+4*a)**2+16*a**2)+8*w*a**2+127*w*z*z
    # Signed swap terms: diagonal, mixed, constant
    cost+=2*w*x*x+4*w*x*(6*a+4*h*z)+40*w*w*z*z
    # Shift of the quartic segment, gradient difference, large singular values
    cost+=24*81*w*a*a+(y/8+48*9*h*a)*b+curve*b*b
    desired=(x*x+9*y*y+4*z*z)/10
    poly=s.expand(gain-cost-desired)
    M=s.hessian(poly,(x,y,z))/2
    assert s.expand((s.Matrix([x,y,z]).T*M*s.Matrix([x,y,z]))[0]-poly)==0
    return [M[:j,:j].det() for j in range(1,4)]
if __name__=="__main__":
    h=s.Rational(1,10**7)
    minors=slack(h)
    assert all(i>0 for i in minors)
    assert not all(i>0 for i in slack(h,1))
    assert not all(i>0 for i in slack(s.Rational(1,100)))
    print("alternative endgame: leading minors >",[int(i*10**6)-1 for i in minors],"millionths")
    print("excess curvature and excess error controls rejected")
    ctx.prec=220
    cap=arb(512).exp()/(9*1024*10**14)
    assert 10**204<cap<10**205
    print("d=3 L=1024 continuous cap",cap.str(18))
    # Piecewise join for the scalar continuation.
    f=2*x*x-x**4
    g=-8-24*(x-2)-(24+z)*(x-2)**2
    assert f.subs(x,2)==g.subs(x,2)
    assert f.diff(x).subs(x,2)==g.diff(x).subs(x,2)
    assert f.diff(x,2).subs(x,2)==-44
    print("value, slope and inner curvature at the join verified")
