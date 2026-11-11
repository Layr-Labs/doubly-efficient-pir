"""Exact Fourier reconstruction and full coset-query marginals for saved examples."""
import json,collections
from pathlib import Path
out=[]
for line in open(Path(__file__).with_name('protocols.jsonl')):
 data=json.loads(line);ex=data['example']
 if ex is None:continue
 s=data['m']-1;U=ex['points'];bs=ex['frequencies'];p=3;checks=0;reference=None
 for target in bs:
  v=ex['separators'][str(target)];marg=[collections.Counter(),collections.Counter()]
  for x in range(1<<s):
   marg[0][tuple(sorted(x^u for u in U))]+=1
   marg[1][tuple(sorted(x^v^u for u in U))]+=1
   denom=(2*len(U)*((-1)**((target&x).bit_count()%2)))%p
   inv=pow(denom,-1,p)
   for b in bs:
    total=0
    for u in U:
     sign=(-1)**((target&u).bit_count()%2)
     total+=sign*((-1)**((b&(x^u)).bit_count()%2))
     total+=sign*((-1)**((target&v).bit_count()%2))*((-1)**((b&(x^v^u)).bit_count()%2))
    assert total*inv%p==int(b==target);checks+=1
  if reference is None:reference=marg
  else:assert reference==marg
 out.append(dict(m=data['m'],D=data['D'],k=data['k'],coefficient_checks=checks,queries_per_server=len(reference[0]),uniform_multiplicity=len(U),stored_bits=2*(1<<s),total_bit_reads=4*len(U)))
print(json.dumps(out))
