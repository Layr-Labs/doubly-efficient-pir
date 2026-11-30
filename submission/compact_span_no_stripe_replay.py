from compact_balanced_bin_codec import verify
from compact_span_larger_pure_replay import WIDTHS, compare as incumbent
from compact_span_counts_replay import chart, quote
import replay as core


def compare(n):
    _,before,_=incumbent(n)
    best=before
    selected=None
    for b in WIDTHS:
        q=(n//b).bit_length()-1
        if not (31<=q<=35 and 0<=q-b-11<=9):
            continue
        tail=n-(b<<q)
        begin=core.base_dimension(q)
        for d in range(begin,min(begin+3,9)):
            for prefix in (False,True):
                row=chart(q,d,prefix)
                if row is None:
                    continue
                for t in range(max(2,q-b-9),12):
                    T,C,R=quote(b,q,d,row,t)
                    stripe=b<<(q-b-t)
                    price=T+tail-stripe,C+tail-stripe,R
                    if price<best and all(x<=y for x,y in zip(price,before,strict=True)):
                        best,selected=price,(b,q,d,prefix,t,tail,stripe,*row[1:])
    return before,best,selected


if __name__=='__main__':
    print(verify())
    for b,q in ((15,31),):
        print(compare(b<<q))
