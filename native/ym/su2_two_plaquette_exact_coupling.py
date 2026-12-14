#!/usr/bin/env python3
"""Exact coupling Gram Schur lower bound on two interacting SU(2) plaquettes."""
from math import lcm
from su2_two_plaquette_trace_tail import F,req,inner,action,inertia


def build():
    n=4
    basis=[(i,j,k) for k in range(n+1) for i in range(n-k+1) for j in range(n-k+1)]
    m=len(basis)
    req(m==55,"physical dimension")
    g=[[inner(u,v) for v in basis] for u in basis]
    h=[[sum((c*inner(u,w) for w,c in action(v).items()),F(0)) for v in basis] for u in basis]
    k=[[inner(u,(v[0]+1,v[1],v[2]))+inner(u,(v[0],v[1]+1,v[2])) for v in basis] for u in basis]
    l=[[inner(u,(v[0]+2,v[1],v[2]))+2*inner(u,(v[0]+1,v[1]+1,v[2]))+
         inner(u,(v[0],v[1]+2,v[2])) for v in basis] for u in basis]
    for a in (g,h,k,l):
        req(a==list(map(list,zip(*a))),"symmetric forms")
    d=lcm(*(x.denominator for a in (g,h,k,l) for row in a for x in row))
    mats=tuple([[int(x*d) for x in row] for row in a] for a in (g,h,k,l))
    g,h,k,l=mats
    zero=[[0]*m for _ in basis]
    req(inertia(g,zero,F(0))==0,"positive Gram")
    # On the 30-dimensional interior multiplication by W=x+y stays in P.
    # Verify exact Gram identities, not just a selection-rule assertion.
    interior=0
    for i,(a,b,c) in enumerate(basis):
        if a+c<4 and b+c<4:
            u=basis.index((a+1,b,c))
            v=basis.index((a,b+1,c))
            req(all(k[j][i]==g[j][u]+g[j][v] for j in range(m)),"interior projection")
            req(all(l[j][i]==k[j][u]+k[j][v] for j in range(m)),"interior coupling zero")
            interior+=1
    req(interior==30,"boundary dimension")
    print("SU2_TWO_GRAM|dimension=55|interior=30|boundary=25|exact_coupling=YES|PASS")
    return mats


def tail_floor():
    # If max exterior spin >=6, electric numerator >=144.
    # Otherwise one is 5. The other >=3 gives >=150.
    # For other exterior 0,1,2 use minimal shared spin |5-b|.
    vals=[3*5*7+3*b*(b+2)+(5-b)*(7-b) for b in range(3)]
    req(vals==[140,138,144] and 3*6*8>138 and 105+3*3*5>138,"tail floor")
    return F(69,2)


def lower(mats,e,mu):
    g,h,k,l=mats
    m=len(g)
    r=mu-e
    req(r.numerator>0,"positive tail")
    # Inertia of [-G K; K^T r(H-EG)-L], subtract dim(P).
    # Exact Schur = r(H-EG) - (L-K^T G^-1 K).
    d=lcm(r.denominator,(r*e).denominator)
    a=int(r*d)
    b=int(r*e*d)
    mat=[[-d*x for x in g[i]]+[d*x for x in k[i]] for i in range(m)]
    mat += [[d*k[j][i] for j in range(m)]+[a*h[i][j]-b*g[i][j]-d*l[i][j] for j in range(m)] for i in range(m)]
    zero=[[0]*(2*m) for _ in mat]
    return inertia(mat,zero,F(0))-m


def main():
    mats=build()
    g,h,_,_=mats
    mu=tail_floor()
    # All lower endpoints use the full tail correction; upper endpoints use Ritz.
    brackets=[(F(33722,10000),F(33723,10000)),(F(6726,1000),F(6727,1000))]
    for i,(lo,hi) in enumerate(brackets):
        req(lower(mats,lo,mu)==i,"full lower inertia")
        req(inertia(h,g,hi)==i+1,"Ritz upper inertia")
        req(lower(mats,hi,mu)==i+1,"lower threshold swap control")
        req(inertia(h,g,lo)==i,"upper threshold swap control")
        print("SU2_TWO_TIGHT_EIGEN|index=%d|lower=%s|upper=%s|PASS"%(i+1,lo,hi))
    gaplo=brackets[1][0]-brackets[0][1]
    gaphi=brackets[1][1]-brackets[0][0]
    req(gaplo==F(33537,10000) and gaphi==F(33548,10000),"gap enclosure")
    print("SU2_TWO_TIGHT|basis=55|augmented_dimension=110|tail_floor=69/2|gap_lower=33537/10000|gap_upper=33548/10000|PASS")


if __name__=="__main__":
    main()
