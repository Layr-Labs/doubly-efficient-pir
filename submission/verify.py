"""Exact two-block obstruction for the published six-to-eight protocol."""
import json,itertools,pathlib
P=json.load(pathlib.Path(__file__).with_name('protocol.json').open());M=P['matrix'];L=P['lines'];perms=P['permutations']
def basis(rows):
 B={}
 for row in rows:
  v=row[:]
  for j,b in B.items():
   c=v[j];v=[(x-c*y)%3 for x,y in zip(v,b)]
  if any(v):
   j=next(j for j,x in enumerate(v) if x);inv=pow(v[j],-1,3);B[j]=[x*inv%3 for x in v]
 return B
def contains(B,v):
 v=v[:]
 for j,b in B.items():
  c=v[j];v=[(x-c*y)%3 for x,y in zip(v,b)]
 return not any(v)
def tensor(a,b):return [x*y%3 for x in a for y in b]
base_checks=0;tensor_checks=0;private_failures=0
for t in range(6):
 for a in range(4):
  left=[M[i] for i in L[a]];right=[M[i] for i in L[perms[t][a]]];e=[int(i==t) for i in range(6)]
  assert len(basis(left))==len(basis(right))==2 and len(basis(left+right))==4
  assert contains(basis(left+right),e) and not contains(basis(left),e) and not contains(basis(right),e);base_checks+=1
  for u in range(6):
   for c in range(4):
    A=[M[i] for i in L[c]];B=[M[i] for i in L[perms[u][c]]];target=tensor(e,[int(i==u) for i in range(6)])
    diagonal=[tensor(x,y) for x in left for y in A]+[tensor(x,y) for x in right for y in B]
    assert not contains(basis(diagonal),target);tensor_checks+=1
# If a packet contains two different complete role rectangles, one coordinate exposes both line labels.
partitions=[]
for assignment in range(16):
 groups=[[r for r in range(4) if (assignment>>r&1)==side] for side in range(2)]
 exposed=[]
 for side,rs in enumerate(groups):
  for coordinate in range(2):
   if len({r>>coordinate&1 for r in rs})==2:exposed.append([side,coordinate])
 assert exposed;partitions.append(dict(assignment=assignment,exposed=exposed));private_failures+=1
# Explicit event: even-role packet projections disclose target line difference.
example=[]
for target in [0,1]:
 observed=set()
 for a in range(4):
  b=perms[target][a];observed.add(a^b)
 example.append(dict(target=target,observed_line_xors=sorted(observed)))
assert example[0]['observed_line_xors']!=example[1]['observed_line_xors']
print(json.dumps(dict(base_direct_sum_checks=base_checks,diagonal_two_block_failures=tensor_checks,full_rectangle_partitions_leak=private_failures,explicit_privacy_witness=example,partition_witnesses=partitions)))
