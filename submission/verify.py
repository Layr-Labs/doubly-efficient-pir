"""Exhaustive small tests of asymmetric diagonal-sign coset recovery."""
import itertools,json

def rank(rows):
 piv={}
 for x in rows:
  while x:
   j=x.bit_length()-1
   if j in piv:x^=piv[j]
   else:piv[j]=x;break
 return len(piv)
checks=0;bydim=[]
for ell in range(1,4):
 L=1<<ell;cases=good=0;maxn=0
 for subset in range(1,1<<L):
  points=[b for b in range(L) if subset>>b&1];N=len(points)
  C={sum((((b&v).bit_count()%2)^c)<<j for j,b in enumerate(points)) for v in range(L) for c in range(2)}
  ar=rank([(1<<ell)|b for b in points])
  for signs in range(1<<N):
   actual=all((signs^(1<<t)) in C for t in range(N))
   predicted=ar==N or (N%2==0 and ar==N-1 and __import__('functools').reduce(int.__xor__,points,0)==0 and signs.bit_count()%2==1)
   assert actual==predicted;cases+=1;checks+=1
   if actual:good+=1;maxn=max(maxn,N)
 bydim.append(dict(quotient_dimension=ell,cases=cases,working=good,maximum_fiber_size=maxn))
# Explicit full-frequency construction: s=5, U varies high3 coordinates,
# sign twist is b0*b1. All32 coefficients can be retrieved from16 trit reads.
s=5;F=list(range(1<<s));U=[u for u in F if u&3==0];lam={b:(-1)**((b&1)*((b>>1)&1)) for b in F};p=3;identities=0
for t in F:
 fiber=[b for b in F if b&~3==t&~3]
 v=next(v for v in range(4) if len({lam[b]*((-1)**((b&v).bit_count()%2)) for b in fiber if b!=t})==1 and lam[t]*((-1)**((t&v).bit_count()%2)) not in {lam[b]*((-1)**((b&v).bit_count()%2)) for b in fiber if b!=t})
 c=next(lam[b]*((-1)**((b&v).bit_count()%2)) for b in fiber if b!=t)
 den=(lam[t]*((-1)**((t&v).bit_count()%2))-c)*len(U)%p
 for b in F:
  value=sum(((-1)**((t&u).bit_count()%2))*(lam[b]*((-1)**((b&(u^v)).bit_count()%2))-c*((-1)**((b&u).bit_count()%2))) for u in U)*pow(den,-1,p)%p
  assert value==int(t==b);identities+=1
print(json.dumps(dict(exhaustive_cases=checks,cases=bydim,full_frequency_example=dict(data_trits=32,stored_trits_per_server=32,total_read_trits=16,coefficient_checks=identities))))
