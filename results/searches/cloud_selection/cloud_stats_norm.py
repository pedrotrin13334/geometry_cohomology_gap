import re, math
path="/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/tower_base12_fisher.out"
text=open(path,errors="replace").read()
def parse(s): return [(int(a),int(b)) for a,b in re.findall(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]",s)]
def ndecomp(spec,n):
    # distribution over fractions c/n
    return {c/n: m/n for c,m in spec}
def H(P): return -sum(p*math.log(p) for p in P.values() if p>0)
def bc(P,Q): return sum(math.sqrt(P[k]*Q[k]) for k in set(P)&set(Q))
def jsd(P,Q):
    ks=set(P)|set(Q); M={k:0.5*(P.get(k,0)+Q.get(k,0)) for k in ks}
    return H(M)-0.5*(H(P)+H(Q))
def tv(P,Q):
    ks=set(P)|set(Q); return 0.5*sum(abs(P.get(k,0)-Q.get(k,0)) for k in ks)
def w1(P,Q):
    ks=sorted(set(P)|set(Q)); cp=cq=0.0; w=0.0
    for i,k in enumerate(ks):
        cp+=P.get(k,0); cq+=Q.get(k,0)
        if i+1<len(ks): w+=abs(cp-cq)*(ks[i+1]-k)
    return w
lev=re.findall(r"LEVEL s (\d+) order (\d+) k (\d+)",text)
par=re.findall(r"PARENTCLOUD (\[.*?\])\s*\n",text)
chi=re.findall(r"CHILDCLOUD (\[.*?\])\s*\nBC ",text)
print(f"{'s':>3} {'k':>8} {'H_norm_P':>9} {'H_norm_C':>9} {'BC':>8} {'JSD':>9} {'TV':>8} {'W1':>9}")
for (s,order,k),ps,cs in zip(lev,par,chi):
    n=int(order); P=ndecomp(parse(ps),n); C=ndecomp(parse(cs),3*n)
    b=bc(P,C); d=2*math.acos(b)
    print(f"{s:>3} {k:>8} {H(P):>9.4f} {H(C):>9.4f} {b:>8.5f} {jsd(P,C):>9.5f} {tv(P,C):>8.4f} {w1(P,C):>9.2e}")
