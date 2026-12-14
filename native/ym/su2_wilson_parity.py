#!/usr/bin/env python3
"""Exact exchange parity of the first two spectral levels; weak-coupling cluster bounds."""
from su2_two_plaquette_exact_coupling import build, lower, tail_floor
from su2_two_plaquette_trace_tail import F, req, inertia

def restrict(a, cols):
    return [[sum(si*sj*a[i][j] for i,si in u for j,sj in v) for v in cols] for u in cols]

def main():
    basis=[(i,j,k) for k in range(5) for i in range(5-k) for j in range(5-k)]
    swap=[basis.index((j,i,k)) for i,j,k in basis]
    mats=build()
    for a in mats:
        req(all(a[i][j]==a[swap[i]][swap[j]] for i in range(55) for j in range(55)),"exchange invariance")
    even=[[(i,1)] if i==j else [(i,1),(j,1)] for i,j in enumerate(swap) if i<=j]
    odd=[[(i,1),(j,-1)] for i,j in enumerate(swap) if i<j]
    req(len(even)+len(odd)==55,"parity completeness")
    req(all(sum(si*sj*a[i][j] for i,si in u for j,sj in v)==0 for a in mats for u in even for v in odd),"cross parity zero")
    sectors=[tuple(restrict(a,cols) for a in mats) for cols in (even,odd)]
    mu=tail_floor()
    counts=[]
    for e,total in ((F(33723,10000),1),(F(6727,1000),2)):
        up=[inertia(s[1],s[0],e) for s in sectors]
        lo=[lower(s,e,mu) for s in sectors]
        req(up==lo and sum(up)==total,"sector counts not certified")
        counts.append(up)
        print("SU2_PARITY_COUNT|energy=%s|even=%d|odd=%d|PASS"%(e,*up))
    req(counts[0]==[1,0],"even ground state")
    excitation="EVEN" if counts[1]==[2,0] else "ODD"
    req(counts[1] in ([2,0],[1,1]),"isolated first excited parity")
    print("SU2_WILSON_PARITY|ground=EVEN|first_excited=%s|symmetric_weight=%s|antisymmetric_weight=%s|PASS"%
          (excitation,"ZERO" if excitation=="ODD" else "OPEN","ZERO" if excitation=="EVEN" else "OPEN"))
    # Open square strips: any nontrivial gauge-invariant spin network has
    # a cycle of length >=4 and every occupied edge has Casimir >=3/4.
    # V=t sum(2-tr U_p) >=0, vacuum trial energy =2 n t by Haar.
    # This gives an elementary gap >=3-2nt, not a t=1 bound.
    for n in (3,4):
        t=F(1,4)
        gap=3-2*n*t
        req(gap.numerator>0,"weak-coupling bound")
        print("SU2_STRIP_WEAK|plaquettes=%d|t=%s|gap_ge=%s|t1=OPEN|PASS"%(n,t,gap))

if __name__=="__main__":
    main()
