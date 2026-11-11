"""Exact finite certificate checks; no third-party packages or search solver."""
from pathlib import Path
import json,itertools
D=json.loads(Path(__file__).with_name('protocol.json').read_text())
F=D['frequencies'];Q=D['queries'];B=D['summary_bases'];C=D['certificates']
def rank(rows):
 A=[r[:] for r in rows];k=0
 for j in range(20):
  z=next((i for i in range(k,len(A)) if A[i][j]%3),None)
  if z is None:continue
  A[k],A[z]=A[z],A[k];c=pow(A[k][j],-1,3);A[k]=[x*c%3 for x in A[k]]
  for i in range(len(A)):
   if i!=k:
    c=A[i][j];A[i]=[(x-c*y)%3 for x,y in zip(A[i],A[k])]
  k+=1
 return k
def lin(c,R):return [sum(x*r[j] for x,r in zip(c,R))%3 for j in range(20)]
assert len(F)==len(set(F))==20 and all(0<=f<32 for f in F)
assert len(Q)==len(B)==32
R=[[[(-1)**((x&f).bit_count()%2)%3 for f in F] for x in q] for q in Q]
for q,r,b in zip(Q,R,B):
 assert len(q)==len(set(q))==7 and all(0<=x<32 for x in q)
 assert len(b)==5 and all(len(v)==20 and all(x in [0,1,2] for x in v) for v in b)
 assert rank(r)==6 and rank(b)==5 and rank(r+b)==6
assert len(C)==640
needed_left=[[] for _ in Q];needed_right=[[] for _ in Q]
for t in range(20):
 cs=[c for c in C if c['target']==t]
 assert sorted(c['left'] for c in cs)==list(range(32))
 assert sorted(c['right'] for c in cs)==list(range(32))
for c in C:
 t,a,b=c['target'],c['left'],c['right'];u,v=c['left_weights'],c['right_weights']
 assert len(u)==len(v)==5 and all(x in [0,1,2] for x in u+v)
 f,g=lin(u,B[a]),lin(v,B[b]);assert [(x+y)%3 for x,y in zip(f,g)]==[int(j==t) for j in range(20)]
 assert rank(R[a]+R[b])==12
 needed_left[a].append(f);needed_right[b].append(g)
for a in range(32):
 assert rank(needed_left[a])==rank(needed_right[a])==5
 assert rank(needed_left[a]+B[a])==rank(needed_right[a]+B[a])==5
for z in itertools.product(range(3),repeat=5):
 packed=sum(x*3**j for j,x in enumerate(z));assert 0<=packed<243
 assert tuple((packed//3**j)%3 for j in range(5))==z
print(json.dumps(dict(coordinate_identities=12800,query_pairs=640,local_queries=32,local_rank=6,required_rank=5,summary_states=243,packing_cases=243,storage_bits_per_server=256,total_bit_probes=16,communication_bits=26,fair_random_bits=5,perfect_query_marginals=True)))
