from itertools import product
from math import gcd
from hashlib import sha256

B=list(product(range(3),repeat=3)); IDX={s:i for i,s in enumerate(B)}; N=27

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def scale(x,n): return (x[0]*n,x[1]*n)
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x): return (x[0],-x[1])
def norm(x): return x[0]*x[0]+x[1]*x[1]
def isum(xs):
    a=b=0
    for x,y in xs: a+=x;b+=y
    return a,b

def ratio(n,d):
    assert d>0
    g=gcd(n,d);return (n//g,d//g)
def swap_index(s,a,b):
    s=list(s);s[a],s[b]=s[b],s[a];return IDX[tuple(s)]
SW={ (a,b):[swap_index(s,a,b) for s in B] for a,b in [(0,1),(1,2),(0,2)]}
def swap(v,a,b): return [v[j] for j in SW[a,b]]
def H(v): return [add(v[a],v[b]) for a,b in zip(SW[0,1],SW[1,2])]
def frame(v):
    h=H(v);hh=H(h);hhh=H(hh)
    return [add(add(x,scale(y,-1)),mul((0,1),add(z,scale(w,-6)))) for x,y,z,w in zip(v,hh,hhh,h)]
def basis(s):return [(int(t==s),0) for t in B]
def ket(states):return [(int(s in states),0) for s in B]
def norm2(v):return sum(map(norm,v))
def energy(v):
    return ratio(isum(mul(conj(a),b) for a,b in zip(v,H(v)))[0],norm2(v))
def dot(v,w):return isum(mul(conj(a),b) for a,b in zip(v,w))
def reduced(v,keep):
    other=[i for i in range(3) if i not in keep]; rows=list(product(range(3),repeat=len(keep))); cols=list(product(range(3),repeat=len(other)))
    def ix(a,b):
        s=[0]*3
        for i,x in zip(keep,a):s[i]=x
        for i,x in zip(other,b):s[i]=x
        return IDX[tuple(s)]
    return [[isum(mul(v[ix(a,c)],conj(v[ix(b,c)])) for c in cols) for b in rows] for a in rows]
def purity(v,keep):
    r=reduced(v,keep);return ratio(sum(norm(x) for row in r for x in row),norm2(v)**2)
def fidelity(v,a,b):
    r=reduced(v,[a,b]); x=isum(r[i][j] for i in (0,4,8) for j in (0,4,8));assert x[1]==0
    return ratio(x[0],3*norm2(v))
def cov(v,a,b):
    w=list(map(norm,v));d=sum(w); A=sum(p*(s[a]-1) for p,s in zip(w,B)); C=sum(p*(s[b]-1) for p,s in zip(w,B)); AC=sum(p*(s[a]-1)*(s[b]-1) for p,s in zip(w,B));return ratio(AC*d-A*C,d*d)
def target(v,s):return ratio(norm(v[IDX[s]]),norm2(v))
def local_frame(v):
    # independent local 0/1 rotation, |2> unchanged. Common denominator 5 per site.
    for a in range(3):
        out=[]
        for s in B:
            if s[a]==2:out.append(scale(v[IDX[s]],5));continue
            t=list(s);t[a]=1-s[a];out.append(add(scale(v[IDX[s]],3),scale(v[IDX[tuple(t)]],-4 if s[a]==0 else 4)))
        v=out
    return v

def copy_basis_A_to_C(v):
    # reversible controlled addition C <- C+A mod 3, not universal cloning.
    out=[(0,0)]*N
    for s,x in zip(B,v):out[IDX[(s[0],s[1],(s[2]+s[0])%3)]]=x
    return out

def fmt(q):return f'{q[0]}/{q[1]}'
def row(name,n,v,with_energy=True):
    return '|'.join([name,str(n),fmt(energy(v)) if with_energy else 'NA',*(fmt(purity(v,[a])) for a in range(3)),*(fmt(fidelity(v,a,b)) for a,b in [(0,1),(0,2),(1,2)]),*(fmt(cov(v,a,b)) for a,b in [(0,1),(0,2),(1,2)]),fmt(target(v,(2,1,0)))])

# Full integer matrix tests: unitarity and commute with H, characteristic polynomial.
cols=[frame(basis(s)) for s in B]
for i,j in product(range(N),repeat=2):assert dot(cols[i],cols[j])==(25*int(i==j),0)
for s,c in zip(B,cols):
    v=basis(s); h=H(v);hh=H(h);hhhh=H(H(hh));assert [add(add(x,scale(y,-5)),scale(z,4)) for x,y,z in zip(hhhh,hh,v)]==[(0,0)]*N
    assert H(c)==frame(h)
# exact traces of H^k determine multiplicities for +/-1,+/-2
tr=[]
for k in range(4):
    vlist=[basis(s) for s in B]
    for _ in range(k):vlist=[H(v) for v in vlist]
    tr.append(sum(v[i][0] for i,v in enumerate(vlist)))
assert tr==[27,18,60,72]
assert [sum(m*e**k for e,m in [(-2,1),(-1,8),(1,8),(2,10)]) for k in range(4)]==tr
print('UNITARITY|729|COMMUTATOR|27|SPECTRAL_POLYNOMIAL|27|PASS')
print('SPECTRUM|-2:1|-1:8|1:8|2:10')
print('branch|frame|energy|purity_A|purity_B|purity_C|F_AB|F_AC|F_BC|cov_AB|cov_AC|cov_BC|P210')
lines=[]
amplitudes=[]
def run(name,v,fn,nframes,has_energy=True):
    e=energy(v)
    for n in range(nframes+1):
        lines.append(row(name,n,v,has_energy))
        d=norm2(v)
        for s,(re,im) in zip(B,v):
            if re or im:amplitudes.append(f"{name}|{n}|{s[0]-1},{s[1]-1},{s[2]-1}|{re}|{im}|{d}")
        if n==nframes:break
        w=fn(v); assert norm2(w)==norm2(v)*(25 if fn==frame else 15625)
        if has_energy:assert energy(w)==e
        v=w
    return v
run('independent_local',basis((0,1,2)),local_frame,8,False)
run('exchange_product',basis((0,1,2)),frame,8)
v=ket([(0,0,0),(1,1,0),(2,2,0)])
run('entangled_control',v,frame,8)
run('entangled_swap_BC',swap(v,1,2),frame,8)
run('controlled_copy_GHZ',copy_basis_A_to_C(v),frame,8)
run('independent_identical',basis((1,1,1)),frame,8)
# Freeze after three actual frames and swap; compare unchanged replay.
f=v
for _ in range(3):f=frame(f)
run('freeze3_control',f,frame,8)
run('freeze3_swap_BC',swap(f,1,2),frame,8)
run('freeze3_swap_AB',swap(f,0,1),frame,8)
g=frame(frame(v))
run('freeze2_control',g,frame,8)
run('freeze2_swap_BC',swap(g,1,2),frame,8)
assert reduced(g,[0])==reduced(swap(g,1,2),[0])
assert g!=swap(g,1,2)
# GHZ coherence observable: simultaneous cyclic shifts on all three boxes.
def cyclic(v):return [v[IDX[tuple((x+2)%3 for x in s)]] for s in B]
ghz=copy_basis_A_to_C(v)
assert dot(ghz,cyclic(ghz))==(norm2(ghz),0)
assert dot(basis((1,1,1)),cyclic(basis((1,1,1))))==(0,0)
print('GHZ_COHERENCE|1|IDENTICAL_PRODUCT_COHERENCE|0|PASS')
# Pure metadata relabel is not a physical change, SWAP applied twice is identity.
assert swap(swap(f,1,2),1,2)==f
# No-signalling control: remote unitary SWAP B,C preserves A's complete reduced matrix.
assert reduced(f,[0])==reduced(swap(f,1,2),[0])
for line in lines:print(line)
print('FREEZE_REMOTE_MARGINAL|PASS')
print('ROWS_SHA256|'+sha256(('\n'.join(lines)+'\n').encode()).hexdigest())

from pathlib import Path
Path(__file__).with_name("three_boxes_amplitudes.txt").write_text("branch|frame|ternary_basis|real_integer|imag_integer|norm_squared\n"+"\n".join(amplitudes)+"\n")
