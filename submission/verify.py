from pathlib import Path
from fractions import Fraction
import json,itertools,collections
D=json.loads(Path(__file__).with_name('protocol.json').read_text());R=D['rows'];E=D['encoding'];V=list(itertools.combinations(range(6),3));S=list(itertools.combinations(range(6),2));N=5;p=7
assert len(R)==10 and len(E)==20
for e in E:assert any(e==[c*x%p for x in r] for r in R for c in range(1,p))
for j,index in enumerate(D['systematic_vertices']):assert E[index]==[int(i==j) for i in range(5)]
for s in S:
 for j in range(N):assert sum(e[j] for t,e in zip(V,E) if set(s)<=set(t))%p==0
for a,t in enumerate(V):
 for j in range(N):assert (3*E[a][j]+sum(E[b][j] for b,u in enumerate(V) if len(set(t)&set(u))==2))%p==0
ref=None;checks=0
assert sorted(i['target'] for i in D['sampling'])==list(range(N))
for item in D['sampling']:
 marg=[collections.defaultdict(Fraction),collections.defaultdict(Fraction)]
 for c in item['pairs']:
  assert Fraction(c['probability'])==Fraction(1,3)
  for side,key in enumerate(['left','right']):
   assert len(c[key])==2 and len(set(c[key]))==2
   marg[side][tuple(c[key])]+=Fraction(c['probability'])
  rows=[R[i] for i in c['left']+c['right']]
  for j in range(N):assert sum(w*r[j] for w,r in zip(c['coefficients'],rows))%p==int(j==item['target'])
 assert sum(marg[0].values())==sum(marg[1].values())==1
 if ref is None:ref=marg
 else:assert ref==marg
encodings=set()
for d in itertools.product(range(p),repeat=N):
 y=tuple(sum(x*z for x,z in zip(r,d))%p for r in R);encodings.add(y)
 for item in D['sampling']:
  for c in item['pairs']:
   assert sum(w*y[i] for w,i in zip(c['coefficients'],c['left']+c['right']))%p==d[item['target']];checks+=1
assert len(encodings)==p**N
print(json.dumps(dict(databases=p**N,transcript_checks=checks,decoder_coefficient_checks=75,inclusion_coefficient_checks=75,eigenfunction_coefficient_checks=100,stored_bits_per_server=30,total_bit_probes=12,communication_bits=16,exact_query_marginals=True,bounded_fair_bit_sampler_claimed=False)))
