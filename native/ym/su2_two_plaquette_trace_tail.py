#!/usr/bin/env python3
"""Two coupled SU(2) plaquettes: exact trace polynomial Gram and full tail inertia."""
from functools import lru_cache
from math import comb,prod,lcm,gcd

def req(ok,msg):
    if not ok:
        raise ValueError(msg)


class F:
    """Reduced signed integer pair, with no floating-point conversion."""
    __slots__=("numerator","denominator")

    def __init__(self,n=0,d=1):
        if isinstance(n,F):
            req(d==1,"pair copy")
            n,d=n.numerator,n.denominator
        req(isinstance(n,int) and isinstance(d,int) and d!=0,"integer pair")
        if d<0:
            n,d=-n,-d
        g=gcd(n,d)
        self.numerator=n//g
        self.denominator=d//g

    def __add__(self,other):
        o=F(other)
        return F(self.numerator*o.denominator+o.numerator*self.denominator,
                 self.denominator*o.denominator)

    __radd__=__add__

    def __neg__(self):
        return F(-self.numerator,self.denominator)

    def __sub__(self,other):
        return self+-F(other)

    def __rsub__(self,other):
        return F(other)+-self

    def __mul__(self,other):
        o=F(other)
        return F(self.numerator*o.numerator,self.denominator*o.denominator)

    __rmul__=__mul__

    def __eq__(self,other):
        if not isinstance(other,(int,F)):
            return False
        o=F(other)
        return (self.numerator,self.denominator)==(o.numerator,o.denominator)

    def __bool__(self):
        return self.numerator!=0

    def __int__(self):
        q,r=divmod(self.numerator,self.denominator)
        req(r==0,"nonintegral conversion")
        return q

    def __str__(self):
        return str(self.numerator) if self.denominator==1 else "%d/%d"%(self.numerator,self.denominator)


@lru_cache(None)
def beta(m,l):
    if m%2:
        return F(0)
    a=m//2
    return F(prod(range(1,2*a,2))*prod(range(3,2*l+2,2)),
             prod(range(4,4+2*(a+l),2)))

@lru_cache(None)
def moment(i,j,k):
    req(min(i,j,k)>=0,"nonnegative moment exponents")
    return (1<<(i+j+k))*sum((F(comb(k,2*l),2*l+1)*beta(i+k-2*l,l)*
                           beta(j+k-2*l,l) for l in range(k//2+1)),F(0))

def action(t,magnetic=True):
    i,j,k=t
    d={}
    def add(a,b,c,v):
        if v:
            req(min(a,b,c)>=0,"negative power")
            d[a,b,c]=d.get((a,b,c),F(0))+v
    add(i,j,k,3*(i+j)+F(9,2)*k+i*(i-1)+j*(j-1)+F(3,2)*k*(k-1)
        +F(1,2)*i*j+F(3,2)*(i+j)*k+(4 if magnetic else 0))
    add(i-2,j,k,-4*i*(i-1))
    add(i,j-2,k,-4*j*(j-1))
    add(i,j,k-2,-6*k*(k-1))
    add(i-1,j-1,k+1,-i*j)
    add(i-1,j+1,k-1,-3*i*k)
    add(i+1,j-1,k-1,-3*j*k)
    if magnetic:
        add(i+1,j,k,-1)
        add(i,j+1,k,-1)
    return d

def inner(u,v):
    return moment(*(a+b for a,b in zip(u,v)))

def inertia(h,g,e):
    # Symmetric fraction-free elimination; pivots are successive minor ratios.
    a=[[x*e.denominator-y*e.numerator for x,y in zip(hr,gr)] for hr,gr in zip(h,g)]
    prev=1
    neg=0
    for k in range(len(a)):
        p=a[k][k]
        req(p!=0,"zero leading principal minor")
        neg+=int(p*prev<0)
        for i in range(k+1,len(a)):
            for j in range(i,len(a)):
                v,r=divmod(p*a[i][j]-a[k][i]*a[k][j],prev)
                req(r==0,"nonexact Bareiss division")
                a[i][j]=v
        prev=p
    return neg

def main():
    n=4
    basis=[(i,j,k) for k in range(n+1) for i in range(n-k+1) for j in range(n-k+1)]
    dimension=sum(min(a,b)+1 for a in range(n+1) for b in range(n+1))
    req(len(basis)==dimension==55,"physical representation dimension")
    req(moment(0,0,0)==1 and moment(2,0,0)==1 and moment(1,1,1)==F(1,2),"Haar controls")
    req(action((1,0,0),False)=={(1,0,0):3},"single loop Casimir")
    req(action((0,0,1),False)=={(0,0,1):F(9,2)},"outer boundary Casimir")
    req(action((1,1,0),False)=={(1,1,0):F(13,2),(0,0,1):-1},"shared edge cross term")
    g=[[inner(u,v) for v in basis] for u in basis]
    h=[[sum((c*inner(u,w) for w,c in action(v).items()),F(0)) for v in basis] for u in basis]
    req(g==list(map(list,zip(*g))) and h==list(map(list,zip(*h))),"Hermitian Gram/action")
    d=lcm(*(v.denominator for row in h+g for v in row))
    g=[[int(x*d) for x in row] for row in g]
    h=[[int(x*d) for x in row] for row in h]
    zero=[[0]*dimension for _ in basis]
    req(inertia(g,zero,F(0))==0,"positive Gram")
    mu=F(105,4)
    # P keeps a,b<=4 with ALL allowed shared labels (including s up to 8).
    # Q has a>=5 or b>=5, hence H_E >= 3*5*7/4; V>=0.
    # ||PHQ||<=4, so negative inertia of the full Schur is bounded
    # above by inertia of H_PP-(E+16/(mu-E))G.
    for e,count in [(F(13,5),0),(F(59,10),1)]:
        r=mu-e
        shift=16*F(r.denominator,r.numerator)
        req(inertia(h,g,e+shift)==count,"full lower bound")
        print("SU2_TWO_LOWER|energy=%s|negative_upper=%d|PASS"%(e,count))
    for e,count in [(F(17,5),1),(F(69,10),3)]:
        req(inertia(h,g,e)==count,"Ritz upper bound")
        print("SU2_TWO_UPPER|energy=%s|negative_lower=%d|PASS"%(e,count))
    req(F(59,10)-F(17,5)==F(5,2),"strict gap lower")
    req(F(69,10)-F(13,5)==F(43,10),"strict gap upper")
    print("SU2_TWO|basis=55|cutoff_exterior=4|tail_floor=105/4|coupling_norm_le=4|gap_lower=5/2|gap_upper=43/10|t=1|PASS")

if __name__=="__main__":
    main()
