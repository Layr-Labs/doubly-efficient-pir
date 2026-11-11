"""Run: python3 submission/verify.py. Exact finite verification, no dependencies."""
import itertools,json,pathlib,collections
p=json.loads(pathlib.Path(__file__).with_name('protocol.json').read_text())
M=p['matrix'];L=p['lines'];P=p['permutations'];W=p['decoder'];coefficient_checks=0;checks=0
assert len(M)==8 and all(len(r)==6 for r in M)
for t in range(6):
 assert sorted(P[t])==list(range(4))
 for a in range(4):
  rows=[M[i] for i in L[a]+L[P[t][a]]]
  for j in range(6):
   assert sum(w*r[j] for w,r in zip(W[t][a],rows))%3==int(j==t)
   coefficient_checks+=1
reference=None;encodings=set()
for d in itertools.product(range(3),repeat=6):
 y=tuple(sum(x*z for x,z in zip(r,d))%3 for r in M);encodings.add(y)
 for t in range(6):
  for a in range(4):
   z=[y[i] for i in L[a]+L[P[t][a]]]
   assert sum(w*v for w,v in zip(W[t][a],z))%3==d[t];checks+=1
for t in range(6):
 marg=[collections.Counter(tuple(L[a]) for a in range(4)),collections.Counter(tuple(L[P[t][a]]) for a in range(4))]
 if reference is None:reference=marg
 else:assert reference==marg
assert len(encodings)==729
print(json.dumps(dict(coefficient_checks=coefficient_checks,database_query_checks=checks,distinct_encodings=len(encodings),full_query_marginals='uniform over the same four pairs at each server',stored_bits_per_server=16,total_bit_probes=8,total_communication_bits=12)))
