#!/usr/bin/env python3
"""G1e: computational probes for cyclic, affine rank-one, and monomial
sparse/large-orbit partial-self-section templates.
Computes B8, root P-conjugacy class + depth-3 cycle-type lower bound.
Output: output/g1e_sparse_families_check.json
"""
import json,math,os,sys,time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'results','searches','cloud_selection'))
import automata_c

def comp(a,b): return tuple(a[b[i]] for i in range(len(a)))
def invp(p):
 q=[0]*len(p)
 for i,j in enumerate(p): q[j]=i
 return tuple(q)
def raw_perm(outs,s,A):
 # outs[s] mapping a->image as list
 return tuple(outs[s])

def cycle_type(p):
 n=len(p); seen=bytearray(n); lens=[]
 for i in range(n):
  if not seen[i]:
   j=i;l=0
   while not seen[j]: seen[j]=1;j=int(p[j]);l+=1
   lens.append(l)
 lens.sort(); return tuple(lens)

def root_pclass_setup(root_outs,A):
 perms=[tuple(r) for r in root_outs]
 ident=tuple(range(A)); seen={ident}; elems=[ident]; fr=[ident]
 while fr:
  nxt=[]
  for x in fr:
   for s in perms:
    y=comp(s,x)
    if y not in seen: seen.add(y);elems.append(y);nxt.append(y)
  fr=nxt
 gens=perms+[invp(p) for p in perms]
 # union-find conjugacy classes
 idx={p:i for i,p in enumerate(elems)}; par=list(range(len(elems)))
 def find(x):
  while par[x]!=x: par[x]=par[par[x]]; x=par[x]
  return x
 def union(a,b):
  ra,rb=find(a),find(b)
  if ra!=rb: par[rb]=ra
 for i,g in enumerate(elems):
  for s in gens:
   h=comp(s,comp(g,invp(s)))
   if h in idx: union(i,idx[h])
 cls={p:find(i) for i,p in enumerate(elems)}
 return len(elems),cls

def run(A,trans,outs,label,cap=4000):
 t0=time.time(); m3=A**3
 ordP,cls=root_pclass_setup(outs,A)
 pl=automata_c.level_perms(A,3,trans,outs,len(trans))
 perms=[tuple(int(x) for x in p) for p in pl]
 ident=tuple(range(m3)); ball={ident}; elems=[ident]; fr=[ident]; sizes={0:1}; capped=False
 gens=[]
 for p in perms:
  if p!=ident:
   gens.append(p); gens.append(invp(p))
 gens=list(dict.fromkeys(gens))
 for r in range(1,9):
  nxt=[]
  for x in fr:
   for gp in gens:
    y=comp(gp,x)
    if y not in ball:
     ball.add(y); elems.append(y); nxt.append(y)
     if len(elems)>cap: capped=True; break
   if capped: break
  fr=nxt; sizes[r]=len(elems)
  if capped: break
 if capped: return {'label':label,'A':A,'P_order':ordP,'capped':True,'ball_sizes':sizes,'elapsed':time.time()-t0}
 pairs=set(); pcs=set()
 for p in elems:
  rp=tuple(p[a*m3//A**0] for a in []) # placeholder
  # root perm: first digit image
  m2=A*A
  rp=tuple(p[a*m2]//m2 for a in range(A))
  pc=cls.get(rp)
  pcs.add(pc); pairs.add((pc,cycle_type(p)))
 b8=len(elems); b7=sizes.get(7,b8)
 return {'label':label,'A':A,'P_order':ordP,'capped':False,'B8':b8,'ball_sizes':sizes,
         'beta':math.log(b8)/8,'ratio':b8/b7 if b7 else 0,'P_classes':len(pcs),
         'LB':len(pairs),'elapsed':time.time()-t0}

def cyclic_cases():
 out=[]
 for m in [5,7,11]:
  idp=list(range(m)); r=[(i+1)%m for i in range(m)]; ri=[(i-1)%m for i in range(m)]
  for name,T in [('singleton0',{0}),('half',set(range(m//2+1))),('cosingle_miss0',set(range(1,m)))]:
   trans=[[0]*m,[1 if i in T else 0 for i in range(m)],[0]*m]
   outs=[idp,r,ri]
   out.append(run(m,trans,outs,f'cyclic_m{m}_{name}'))
 return out

def affine_cases():
 out=[]
 for p in [5,7]:
  # primitive root
  a=2 if p!=7 else 3
  # ensure primitive
  def order(x):
   k=1;y=x
   while y!=1: y=y*x%p;k+=1
   return k
  for cand in range(2,p):
   if order(cand)==p-1: a=cand; break
  idp=list(range(p)); mult=[(a*i)%p for i in range(p)]; add1=[(i+1)%p for i in range(p)]
  for name,T in [('singleton0',{0}),('half',set(range(p//2+1))),('cosingle_miss0',set(range(1,p)))]:
   trans=[[0]*p,[1 if i in T else 0 for i in range(p)],[0]*p]
   outs=[idp,mult,add1]
   out.append(run(p,trans,outs,f'affine_p{p}_a{a}_{name}'))
 return out

def monomial_cases():
 out=[]
 for d in [3,4,5]:
  A=2*d; idp=list(range(A)); rot=[2*((a//2+1)%d)+(a%2) for a in range(A)]
  flip=[a^1 if a//2==0 else a for a in range(A)]
  for name,pset in [('singleton_pair0',{0}),('half_pairs',set(range((d+1)//2))),('all_but0',set(range(1,d)))]:
   Tletters={2*i+b for i in pset for b in (0,1)}
   trans=[[0]*A,[1 if a in Tletters else 0 for a in range(A)],[0]*A]
   outs=[idp,rot,flip]
   out.append(run(A,trans,outs,f'monomial_d{d}_{name}'))
 return out

def main():
 out=[]
 for fn in (cyclic_cases,affine_cases,monomial_cases):
  try:
   r=fn(); out.extend(r)
   for rec in r: print(rec.get('label'),rec.get('B8'),rec.get('P_order'),rec.get('LB'),rec.get('capped'),flush=True)
  except Exception as e: print('ERR',fn.__name__,e,flush=True)
 with open(os.path.join(ROOT,'output','g1e_sparse_families_check.json'),'w') as f: json.dump(out,f,indent=1)
 print('wrote',len(out))
if __name__=='__main__': main()
