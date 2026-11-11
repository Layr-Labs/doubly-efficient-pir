"""Six-bit finite parity-summary PIR with the published query permutations."""
import itertools,json,collections
pairs=[(0,5),(2,3),(1,4)];target_label=[1,3,2,2,3,1];target_component=[0,0,0,1,1,1]
def setup(db):
 w=[tuple(db[i] for i in pair) for pair in pairs]
 def xor(*ws):return tuple(sum(v)%2 for v in zip(*ws))
 # Server0's label0 is a public zero, not stored.
 left=[(0,0),xor(w[1],w[2]),xor(w[0],w[2]),xor(w[0],w[1])]
 right=[xor(*w),*w]
 return left,right
checks=0;probe_counts=collections.Counter();all_views=[{} for _ in range(2)]
for db in itertools.product(range(2),repeat=6):
 left,right=setup(db);reference=None
 for t in range(6):
  views=[collections.Counter(),collections.Counter()]
  for a in range(4):
   b=a^target_label[t]
   # Each reply contains both word bits, hiding which component is requested.
   response0=left[a];response1=right[b]
   answer=response0[target_component[t]]^response1[target_component[t]]
   assert answer==db[t];checks+=1
   addr0=() if a==0 else (2*(a-1),2*(a-1)+1);addr1=(2*b,2*b+1)
   views[0][(a,addr0,response0)]+=1;views[1][(b,addr1,response1)]+=1
   probe_counts[len(addr0)+len(addr1)]+=1
  if reference is None:reference=views
  else:assert views==reference
# Explicit database-coordinate linear identities, independent of testing all DBs.
identity_checks=0
for t in range(6):
 for a in range(4):
  for j in range(6):
   db=tuple(int(i==j) for i in range(6));left,right=setup(db);b=a^target_label[t]
   assert left[a][target_component[t]]^right[b][target_component[t]]==int(j==t);identity_checks+=1
print(json.dumps(dict(databases=64,target_query_checks=checks,coefficient_identity_checks=identity_checks,stored_bits=[6,8],worst_total_bit_probes=max(probe_counts),probe_histogram=dict(probe_counts),communication_bits=8,random_bits=2,whole_server_view_privacy=True,pairs=pairs,target_labels=target_label,target_components=target_component)))
