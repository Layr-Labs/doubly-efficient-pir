from compact_deeper_bins_replay import deeper
from compact_exact_state_replay import verify_physical
from compact_rank_frontier_replay import width_offer
from compact_small_lengths_replay import compare as incumbent


WIDTH = 19


def compare(n):
    _,prior,_=incumbent(n)
    new=width_offer(n,WIDTH,prior,deeper)
    if new is None or new[0]>=prior:
        return prior,prior,None
    return prior,new[0],new[1]


if __name__=='__main__':
    verify_physical(((19,9,2,False),(19,12,4,True)),mask_trials=8)
    samples=set(range(65536,800000,31999))
    samples.update(b*(1<<q)+d for b in (3,4,5,16,17,18,19,20)
                   for q in range(13,20) for d in (0,1) if b*(1<<q)+d>=65536)
    samples.update({2,512,4096,65535,1048577,8388608})
    counts=[0,0,0]
    for n in sorted(samples):
        prior,new,choice=compare(n)
        assert all(a<=b for a,b in zip(new,prior,strict=True))
        for i in range(3):
            counts[i]+=new[i]<prior[i]
    assert all(counts)
    print('width nineteen exact compact sample and strict T/C/S',len(samples),*counts)
    for n in (2,65535,4980736,4980737):
        print('width nineteen exact compact actual witness',n,*compare(n))
