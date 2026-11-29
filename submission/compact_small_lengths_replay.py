from collections import Counter
from functools import lru_cache, partial

from all_compact_ranks_replay import WIDTHS
from compact_combinadic_replay import metadata, new_encoder
from compact_coordinate_order_replay import permuted_code
from compact_deeper_bins_replay import deeper
from compact_exact_state_replay import code, verify_physical
from compact_projected_header_replay import compare as large
from compact_rank_frontier_replay import width_offer
import replay as old


def local_price(n):
    width = old.best_local_width(n)
    words = (n-1)//width
    T,C,R = old.two_word_prices(n,width)
    return T,C+2*max(0,words.bit_length()-1),R


@lru_cache(maxsize=64)
def compare(n):
    assert n>=2
    if n>=65536:
        _,prior,_=large(n)
        return prior,prior,None
    prior=local_price(n)
    best=prior
    chosen=None
    for width in WIDTHS:
        offer=width_offer(n,width,prior,deeper)
        if offer is not None and offer[0]<best:
            best,chosen=offer[0],(width,offer[1])
    assert best[2]<=prior[2]<=n
    return prior,best,chosen


def check_actual_modes():
    verified=0
    for n in (10000,32768,65407,65535):
        _,_,choice=compare(n)
        assert choice is not None
        b,parts=choice
        for q,mode in reversed(parts):
            if mode is None or mode[-1]!='colex':
                continue
            t=mode[-2]
            selected=mode[:-2]
            build=code if len(selected)==2 else permuted_code
            verify_physical(((b,q,*selected),),build=build,mask_trials=4,
                            geometry=partial(metadata,t=t),encoder=new_encoder)
            verified+=1
            break
    assert verified>=2
    return verified


if __name__=='__main__':
    print('small compact selected physical modes',check_actual_modes())
    samples={*range(2,65536,127),2,3,32,48,128,512,4096,10000,32768,65535}
    widths=Counter()
    counts=[0,0,0]
    for n in sorted(samples):
        prior,new,selected=compare(n)
        assert all(a<=b for a,b in zip(new,prior,strict=True))
        if selected:
            widths[selected[0]]+=1
        for i in range(3):
            counts[i]+=new[i]<prior[i]
    assert all(counts)
    print('small compact sample and strict T/C/S',len(samples),*counts)
    print('small compact selected widths',tuple(sorted(widths.items())))
    for n in (2,3,512,4096,10000,32768,65535,65536):
        print('small compact actual witness',n,*compare(n))
