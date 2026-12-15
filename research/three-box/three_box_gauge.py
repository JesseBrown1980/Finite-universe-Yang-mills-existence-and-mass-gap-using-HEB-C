from itertools import product
from math import gcd
from pathlib import Path
from hashlib import sha256

# Open strip: 3 squares, oriented right/up. Electric flux basis of Z3.
vertices=list(product(range(4),range(2)))
edges=[((x,y),(x+1,y)) for x in range(3) for y in range(2)]+[((x,0),(x,1)) for x in range(4)]
cycles=[]
for x in range(3):
    path=[((x,0),(x+1,0)),((x+1,0),(x+1,1)),((x,1),(x+1,1)),((x,0),(x,1))]
    cycles.append([int(e==path[0] or e==path[1])-int(e==path[2] or e==path[3]) for e in edges])
B=list(product(range(3),repeat=3)); I={s:i for i,s in enumerate(B)}
def flux(s): return tuple(sum(s[j]*cycles[j][i] for j in range(3))%3 for i in range(10))
def physical(f): return all(sum((int(a==v)-int(b==v))*q for (a,b),q in zip(edges,f))%3==0 for v in vertices)
F=[flux(s) for s in B]
assert len(set(F))==27 and set(F)=={f for f in product(range(3),repeat=10) if physical(f)}
print('GAUSS|links=10|vertices=8|ambient=59049|physical=27|PASS')
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,k): return (a[0]*k,a[1]*k)
def conj(a): return (a[0],-a[1])
def sm(xs):
    v=(0,0)
    for x in xs: v=add(v,x)
    return v
def norm(a): return a[0]*a[0]+a[1]*a[1]
def norm2(v): return sum(norm(a) for a in v)
def dot(v,w): return sm(mul(conj(a),b) for a,b in zip(v,w))
def frame(v):
    # Electric gates: phase (3-4i)/5 per occupied link, identity otherwise.
    out=[]
    for a,f in zip(v,F):
        for q in f: a=mul(a,(3,-4) if q else (5,0))
        out.append(a)
    # Magnetic gates: I+((3+4i)/5-1)*J/3 on each plaquette flux.
    for j in range(3):
        nxt=[]
        for s,a in zip(B,out):
            orbit=[out[I[s[:j]+(t,)+s[j+1:]]] for t in range(3)]
            nxt.append(add(scale(a,15),mul((-2,4),sm(orbit))))
        out=nxt
    return out
D=5**10*15**3
cols=[frame([(int(i==j),0) for i in range(27)]) for j in range(27)]
assert all(dot(a,b)==(D*D*int(i==j),0) for i,a in enumerate(cols) for j,b in enumerate(cols))
print('UNITARY|729|PASS')
def reduce(v,j):
    return [sm(mul(v[I[s[:j]+(a,)+s[j+1:]]],conj(v[I[s[:j]+(b,)+s[j+1:]]])) for s in B if s[j]==0) for a in range(3) for b in range(3)]
def swap(v): return [v[I[(s[0],s[2],s[1])]] for s in B]
def rat(n,d):
    g=gcd(n,d); return str(n//g)+'/'+str(d//g)
def fid(v,j,k):
    l=3-j-k
    n=0
    for t in range(3): n+=norm(sm(a for a,s in zip(v,B) if s[j]==s[k] and s[l]==t))
    return rat(n,3*norm2(v))
def cov(v,j,k):
    w=[norm(a) for a in v]; d=sum(w); x=sum(a*int(s[j]!=0) for a,s in zip(w,B)); y=sum(a*int(s[k]!=0) for a,s in zip(w,B)); xy=sum(a*int(s[j]!=0 and s[k]!=0) for a,s in zip(w,B)); return rat(xy*d-x*y,d*d)
rows=[]; amps=[]
def run(name,v):
    for n in range(5):
        d=norm2(v)
        rows.append('|'.join([name,str(n),fid(v,0,1),fid(v,0,2),fid(v,1,2),cov(v,0,2),rat(sum(norm(a) for a,s in zip(v,B) if s[2]!=0),d)]))
        for s,a in zip(B,v): amps.append(f'{name}|{n}|{s}|{a[0]}|{a[1]}|{d}')
        w=frame(v); assert norm2(w)==d*D*D; v=w
v=[(int(a==b and c==0),0) for a,b,c in B]
f=frame(frame(v)); g=swap(f)
assert reduce(f,0)==reduce(g,0) and f!=g and swap(g)==f
print('FREEZE|remote_complete_marginal=PASS|swap_inverse=PASS')
run('control',f);run('swap_BC',g)
run('localized_A',[(int(s==(1,0,0)),0) for s in B]);run('vacuum_flux',[(int(s==(0,0,0)),0) for s in B])
print('branch|frame|F_AB|F_AC|F_BC|cov_AC_nonzero|P_C_nonzero')
for row in rows: print(row)
path=Path(__file__).with_name('three_box_gauge_amplitudes.txt');path.write_text('\n'.join(amps)+'\n')
print('ROWS_SHA256|'+sha256(('\n'.join(rows)+'\n').encode()).hexdigest())
print('AMPLITUDES_SHA256|'+sha256(path.read_bytes()).hexdigest())
