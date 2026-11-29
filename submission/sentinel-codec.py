"""Bounded exact sentinel packing for the left chirp spectrum."""
from itertools import combinations
from pathlib import Path

GRAPH=(0,1,3,6,7,4,5,2)
def group(f):
    return ((2&f).bit_count()%2)+2*((9&f).bit_count()%2)

def selected(mask):
    return tuple(sorted((u+8*z)^mask for z,u in enumerate(GRAPH)))

layouts={}
for line in (Path(__file__).resolve().parent/'sentinel-layouts.txt').read_text().splitlines():
    h,size,meta,positions=line.split()
    h,size,meta=map(int,(h,size,meta))
    positions=tuple(int(p,16) for p in positions)
    assert h not in layouts and size==328-h and len(positions)==64
    for g in range(4):
        assert {positions[f] for f in range(64) if group(f)==g}==set(range(16))
    bills=[]
    for mask in range(64):
        buckets=[[positions[f] for f in selected(mask) if group(f)==g] for g in range(4)]
        bills.append(sum(max(14,4+max(v)) if g<h else max(10,2+max(v))
                         for g,v in enumerate(buckets) if v))
    assert max(bills)==meta
    layouts[h]=size,meta,positions
assert set(layouts)==set(range(5))

SUPPORTS={k: tuple(combinations(range(16),k)) for k in (1,2,3)}
SPARSE_BITS={0:0,1:4,2:7,3:10}
PREFIXES={81:{'0':0,'10':1,'1100':2,'1101':3,'111':None},
          82:{'00':0,'010':1,'011':2,'1':None}}

def pack_group(values, width):
    absent=tuple(i for i,v in enumerate(values) if v==32)
    k=len(absent)
    cutoff=3 if width==82 else 4
    dense=k>=cutoff
    mode=None if dense else k
    prefix=next(bits for bits,count in PREFIXES[width].items() if count==mode)
    bitmap=''.join(str(int(i in absent)) for i in range(16))
    if dense:
        header=prefix+bitmap
    elif k==0:
        header=prefix
    else:
        rank=SUPPORTS[k].index(absent)
        header=prefix+format(rank,f'0{SPARSE_BITS[k]}b')
    packed=header+''.join(format(v,'05b') for v in values if v!=32)
    assert len(packed)<=width
    return packed.ljust(width,'0')

def read_group(bits, answers):
    if not answers:
        return {},0
    width=len(bits)
    modes=PREFIXES[width]
    prefix=''
    used=0
    while prefix not in modes:
        prefix+=bits[used]
        used+=1
    k=modes[prefix]
    if k is None:
        end=max(answers)+1
        support=[i for i,bit in enumerate(bits[used:used+end]) if bit=='1']
        payload=used+16
        used+=end
    else:
        count=SPARSE_BITS[k]
        if k:
            support=SUPPORTS[k][int(bits[used:used+count],2)]
        else:
            support=()
        used+=count
        payload=used
    out={}
    for j in answers:
        if j in support:
            out[j]=32
        else:
            pointer=payload+5*(j-sum(i<j for i in support))
            out[j]=int(bits[pointer:pointer+5],2)
            used+=5
    return out,used

def store(spectrum,h):
    size,_,order=layouts[h]
    groups=[[None]*16 for _ in range(4)]
    for f,value in enumerate(spectrum):
        groups[group(f)][order[f]]=value
    packed=tuple(pack_group(v,81 if g<h else 82) for g,v in enumerate(groups))
    assert sum(map(len,packed))==size
    return packed

def answer(packed,h,mask):
    _,meta,order=layouts[h]
    frequencies=selected(mask)
    reply={}
    probes=0
    for g,bits in enumerate(packed):
        request=[f for f in frequencies if group(f)==g]
        decoded,reads=read_group(bits,[order[f] for f in request])
        reply.update((f,decoded[order[f]]) for f in request)
        probes+=reads
    assert probes<=40+meta
    return tuple(reply[f] for f in frequencies),probes

if __name__=='__main__':
    print('five sentinel layouts, all 320 mask metadata bills checked')
