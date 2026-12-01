from ast import literal_eval
from base64 import b85decode
from zlib import decompress
from collections import Counter
from functools import lru_cache, partial
from math import comb, factorial
from random import Random

import replay as old
from all_compact_ranks_replay import WIDTHS
from compact_coordinate_order_replay import options, permuted_code
from compact_exact_state_replay import code, frame_count, span, verify_physical
from compact_multi_occurrence_replay import choices, compare as incumbent, fields, read_value
from compact_rank_frontier_replay import width_offer
from compact_single_occurrence_replay import encode_bins, make_bin as make_short_bin

def metadata(b,q,F,t):
    h=b+t
    size=1<<h
    limit=1<<b
    groups=1<<(q-h)
    removed=Counter(f>>h for f in F)
    counts=Counter(size-n for n in removed.values())
    counts[size]+=groups-len(removed)
    sizes=Counter()
    state=b*((1<<q)-len(F))
    for s,nb in counts.items():
        if not s:
            continue
        if s<limit:
            label=s.bit_length()
            state+=label*nb
            sizes[label]+=nb
        else:
            cmax=s//limit-int(s==size)
            k=cmax.bit_length()
            widths=[(comb(s,c)-1).bit_length() for c in range(cmax+1)]
            state+=(b+k+max(w-b*c for c,w in enumerate(widths)))*nb
            sizes[b+k+max(widths)]+=nb
    return h,groups,sizes,state

@lru_cache(maxsize=256)
def improved(b,q):
    earlier=choices(b,q)
    if q<b+2 or q>20:
        return earlier
    return add_height_options(b,q,earlier,range(2,min(4,q-b)+1))

def add_height_options(b,q,earlier,heights):
    more=[]
    for cost,mode in options(b,q):
        if mode is None:
            continue
        d=mode[0]
        columns,_,E,_,F=code(q,*mode) if len(mode)==2 else permuted_code(q,*mode)
        for t in heights:
            h,G,sizes,R=metadata(b,q,F,t)
            K=1<<(q-d)
            A=len(span(columns[:h])).bit_length()-1
            J=K>>(h-A)
            extra=0
            for width,nb in sorted(sizes.items(),reverse=True):
                used=min(J,nb)
                extra+=used*width
                J-=used
            common=b*(len(E)+G+K)
            more.append(((common+extra,common+frame_count(b,K),R),(*mode,t,'colex')))
    return earlier+tuple(more)

def position_bits(length,count):
    return (comb(length,count)-1).bit_length()

def rank_subset(positions):
    return sum(comb(p,index) for index,p in enumerate(positions,1))

def unrank_subset(length,count,rank):
    assert 0<=rank<comb(length,count)
    positions=[0]*count
    for index in range(count,0,-1):
        lower,upper=index-1,length
        while upper-lower>1:
            middle=(upper+lower)//2
            if comb(middle,index)<=rank:
                lower=middle
            else:
                upper=middle
        positions[index-1]=lower
        length=lower
        rank-=comb(lower,index)
    assert rank==0
    return tuple(positions)

def make_bin(values,b,t):
    length=len(values)
    limit=1<<b
    if length<limit:
        return make_short_bin(values,b)
    _,cap,k=fields(length,b,t)
    counts=Counter(values)
    label=next(x for x in range(limit) if counts[x]<=cap)
    positions=tuple(i for i,value in enumerate(values) if label==value)
    count=len(positions)
    out=old.bits(label,b)+old.bits(count,k)
    out.extend(old.bits(rank_subset(positions),position_bits(length,count)))
    for value in values:
        if value!=label:
            out.extend(old.bits(value-int(value>label),b))
    peak=min(cap,(length+1)//(limit+1))
    state=b*length+b+k+position_bits(length,peak)-b*peak
    assert len(out)<=state
    out.extend([0]*(state-len(out)))
    return out

def read_header(array,start,length,b,t):
    if length<(1<<b):
        width=length.bit_length()
        return old.integer(array,start,width),(),start+width,width
    _,cap,k=fields(length,b,t)
    label=old.integer(array,start,b)
    count=old.integer(array,start+b,k)
    assert count<=cap
    width=position_bits(length,count)
    order=old.integer(array,start+b+k,width)
    return label,unrank_subset(length,count,order),start+b+k+width,b+k+width

def new_encoder(spectrum,b,h,F,state_factory=list):
    t=h-b
    return encode_bins(spectrum,b,h,F,pack=partial(make_bin,t=t),
                       parse=partial(read_header,t=t),decode_field=read_value,
                       state_factory=state_factory)

# Fixed public rare spectra and early charts.
globals().update(literal_eval(decompress(b85decode(
    b'c-pmA%WfMn4Ez<}vJ3biKJ?1XP2C5O2kN#cdh&-9`S)^2?Rp)wXnIHviY<wp84e|Rnr_}5?hlW5$M@&c;dH#&?|w~8`(2xFc'
    b'a!~}de8eEQEE17O*YnA_dAxN7`x4LA$%^(HnwV?g{a$@)%Hsv%OfonjAXHzTAgRh4WJGn3!JDn<VwlMYVoYV7RMIxyp`G-No'
    b'fg{Tp5cMKwW!m;f)IIHf9$=ijli5lO&AYiF0#7$u@Equ}n#dOTlPbFc!$FB|$`PE6yr{6N7$3E=j-;?G>fSUJAiXQC=f2BDg'
    b'X@8v~+qn&)S1x;cFK@cHq$y2En2`_(K)EMe>1EJ!7%RBU%2^K4di%hRlEwatLBl>%Rr=_fBhE;V6^#*!q>l{iY2J7JBnCa}J'
    b'1gS67RrR?)F>={h51QU9}1SPA&<hD@Jqze--X14kub=6{JpPxhS=?J;+&v#Gv-ya^oLUIcejhUj9un(5NUjr~-O{v<q?3Thx'
    b'WJgEZydgmxdJtU-8!|c?G3bf4Y}pYozW@Mighp!z1X9>k;ejwRIdTprXip8Q4&b7Pglh!=0iPxEZyJEIXaGlO0t&AX^ww4KW'
    b'_Uw{Yya<`e#B)Y;}|3BghOPB9F9`J5QvO3FXJqN*c3johp30NL4eoYasI&kYWoIZSWD#+L$84tUe!w&J5+uJ6yhK(Vs&$ot&'
    b'w@NKVR+j0@T>6zA<R^4GOQjM*;F$+%=@XP?9e(UH}<}gp9l>X#+-wkPERW0GHQ=g{jdLUpSvX9-khL-%dZ58{s8mkMy?#R};'
    b'c=Xwc|Bu2CtDL#Ps+j2YRS$2R)aKKsRoPM6WIGR|A|eqGKrUwqNk&Z`#iD(qi>c=UhI4(^e8Iik946W!K#OA0z^kn+cx{=~{'
    b'JvVR=uoG-NeQoLq0927p^eL9@J;YOdPDYt+H9A3OO&VWDc)FPbVWkEOEDxO{fE`A8O$sV$JqTwT+YywkfhP%UiT!R{Z1)vkf'
    b'a&_EkO~CGQHE#+~ykkexWIUbFnQ{Q5Zz>Heh-pIzo?X-t{RQfhhM?vho<^Ia!V+~Yu)&^U`}+;U)VTZ'
)).decode()))

def medium_balanced_floor(n, b, q, old_quote):
    from compact_deep_long_replay import compare as deep_compare

    h=12
    t=h-b
    _,quote,mode=deep_compare(n)
    if quote!=old_quote or mode!=(b,((q,(5,True,t,'colex')),)):
        return 0
    N,S,B=1<<q,1<<h,1<<b
    columns,_,raw,z,omissions=code(q,5,True)
    base,rare=BALANCED_RARE[q,b]
    special=15
    value=base*(1+(1<<t)+len(rare))%(B+1)
    assert value not in (0,base)
    template=[base]*S
    for f in rare:
        template[f]=0
    template[special]=value
    inv=pow(S,-1,B+1)
    digits=tuple(v*inv%(B+1) for v in old.walsh(template,B+1))
    assert digits[0]==0 and all(v<B for v in digits)

    def image(part, offset):
        result=0
        for j,column in enumerate(part):
            if offset>>j&1:
                result^=column
        return result

    low_span=span(columns[:h])
    omitted=set(omissions)
    sizes=Counter(u>>h for u in omitted)
    groups=N>>h
    debits=0
    lost=0
    for g in range(groups):
        target=z^image(columns[h:],g)
        if target not in low_span:
            continue
        length=S-sizes[g]
        if length<B:
            debits+=length.bit_length()
            continue
        _,cap,width=fields(length,b,t)
        zeros=tuple(f for f in rare if ((g<<h)|f) not in omitted)
        has_special=((g<<h)|special) not in omitted
        counts={0:len(zeros),base:length-len(zeros)-has_special,value:int(has_special)}
        label=next(v for v in range(B) if counts.get(v,0)<=cap)
        debits+=b+width+position_bits(length,counts.get(label,0))
        zero_hits=sum(image(columns[:h],f)==target for f in zeros)
        special_hit=has_special and image(columns[:h],special)==target
        if label==0:
            lost+=zero_hits
        elif label==base:
            lost+=S//len(low_span)-zero_hits-special_hit
        elif label==value:
            lost+=special_hit
    projection=Counter(e&(S-1) for e in raw)
    overlap=min(projection[i] for i in range(S))
    return b*(len(raw)+groups+(N>>5)-overlap-lost)+debits

def check_subset_codes():
    from itertools import combinations

    checked=0
    for length in range(1,14):
        for count in range(length+1):
            ranks=set()
            for positions in combinations(range(length),count):
                rank=rank_subset(positions)
                assert unrank_subset(length,count,rank)==positions
                ranks.add(rank)
            assert len(ranks)==comb(length,count)
            checked+=len(ranks)
    rng=Random(41655)
    fields_checked=0
    for b in (6,8,10):
        limit=1<<b
        Q=limit+1
        for t in (2,3,4):
            copies=1<<t
            full=[j for j in range(limit) for _ in range(copies)]
            full[full.index(copies)]=0
            assert sum(full)%Q==0
            for vals in (full,[0]*len(full),[rng.randrange(Q) for _ in range(limit+11)]):
                state=make_bin(vals,b,t)
                h=read_header(state,0,len(vals),b,t)
                assert vals==[read_value(state,h,j,b)[0] for j in range(len(vals))]
                fields_checked+=len(vals)
    return checked,fields_checked


def affine_colex_floor(n,b,q,incumbent,geometry):
    from compact_peak_bins_replay import compare as peak_compare

    _,quote,mode=peak_compare(n)
    chart=(6,'joint-23') if q==23 else (6,False)
    if quote!=incumbent or not mode or mode[0]!=b or len(mode[1])!=1:
        return 0
    dimension,_,selected=mode[1][0]
    if dimension!=q or selected!=(*chart,11,'colex'):
        return 0
    floor=rare_affine_floor(b,q,geometry,AFFINE_RARE[q][b])
    return floor if floor<=quote[0] else 0

def rare_affine_floor(b,q,geometry,witness,scale=2,unstriped=False,canonical=False):
    from compact_exact_state_replay import parity

    h=b+11
    S,B=1<<h,1<<b
    groups=1<<(q-h)
    columns,rows,raw,z,omitted=geometry
    tag,pinned,varying=witness
    check=rows[tag]&varying
    fixed=pinned&~varying
    eligible=(w for a,w in enumerate(rows[1:],1) if parity(a,z))
    if (not check or max(pinned,varying)>=S
        or parity(rows[tag],pinned)==parity(tag,z)
        or not all(fixed&w for w in eligible)
        or len(span(columns[:h]))!=len(rows)):
        return 0
    count=1<<(varying.bit_count()-1)
    extra=scale*(count+(1<<11))%(B+1)
    value=(scale+extra)%(B+1)
    inv=pow(S,-1,B+1)
    bad=any(inv*(sign*scale*count+extra)%(B+1)==B for sign in (-1,0,1))
    if rows[tag]>>h:
        bad|=any(inv*sign*scale*count%(B+1)==B for sign in (-1,1))
    if value in (0,scale) or (scale*(S-count)+extra)%(B+1) or bad:
        return 0
    removed=Counter(u>>h for u in omitted)
    from compact_balanced_bin_codec import layout

    debit=0
    for group in range(groups):
        length=S-removed[group]
        _,cap,width=fields(length,b,11)
        if count>cap:
            return 0
        packed=layout(length,b,11) if canonical else None
        if packed is None:
            debit+=b+width+position_bits(length,count)
        else:
            assert packed[0]==cap
            debit+=packed[2] if count==cap else packed[1]+b*count
    floor=b*(len(raw)+(0 if unstriped else groups)+(1<<q)//len(rows))+debit
    return floor

def medium_colex_offer(n,old_quote):
    from compact_joint_generator_replay import frozen_chart
    from compact_span_large_coded_replay import medium_geometry,medium_group_offer

    if n>=8<<23:
        q=24 if n>=8<<24 else 23
        b=n>>q
        if b not in AFFINE_RARE[q]:
            return None
        geometry=frozen_chart() if q==23 else code(q,6,False)
        floor=affine_colex_floor(n,b,q,old_quote,geometry)
        if floor:
            return medium_group_offer(n,b,q,6,geometry[3],geometry,old_quote,floor)
        return None
    q=22 if n>=8<<22 else 21
    b=n>>q
    floor=medium_balanced_floor(n,b,q,old_quote)
    if floor:
        geometry=code(q,5,True) if q==22 else medium_geometry(n,b,q,5,6)
        return medium_group_offer(n,b,q,5,geometry[3],geometry,old_quote,floor)

def compare(n):
    assert n>=65536
    _,prior,_=incumbent(n)
    best=prior
    selected=None
    for b in WIDTHS:
        offer=width_offer(n,b,prior,improved)
        if offer is not None and offer[0]<best:
            best,selected=offer[0],(b,offer[1])
    return prior,best,selected

if __name__=='__main__':
    print('compact combinadic rank checks and physical fields',*check_subset_codes())



def refined_group_offer(n,prior,grouped):
    from compact_coordinate_order_replay import exact_group_debit,medium_group_offer
    from compact_joint_generator_replay import frozen_chart,generate
    from compact_peak_bins_replay import compare as peak_compare

    q=24 if n>=8<<24 else 23
    b=n>>q
    z,low=REFINED_LOW[q,b]
    old_geom=frozen_chart() if q==23 else code(q,6,False)
    _,rows,raw,old_z,omitted=old_geom
    body=b*(len(raw)+(1<<(q-6)))
    if grouped:
        _,before,old_plan=grouped
        old_low=old_plan[-1]
        high=tuple(j for j in range(q) if j not in old_low)
        debit,_=exact_group_debit(b,rows,old_z,old_low,high,omitted,upper=False)
        floor=body+debit
    else:
        if q!=24 or b not in (11,12):
            return None
        _,before,mode=peak_compare(n)
        selected=(24,(6,False,7,'colex'),(6,False,11,'colex'))
        if before!=prior or mode!=(b,(selected,)):
            return None
        floor=body
    columns=old_geom[0] if q==23 else REFINED_COLUMNS[b]
    geometry=generate(columns,6,z)
    offer=medium_group_offer(n,b,q,6,z,geometry,before,floor,preferred=low)
    if offer:
        past,quote,mode=offer
        return past,quote,('grouped-refined',*mode[1:])


def q25_group_offer(n,old):
    from compact_coordinate_order_replay import medium_group_offer
    from compact_joint_generator_replay import generate
    from compact_peak_bins_replay import compare as peak
    from compact_span_counts_replay import chart,compare as span_compare

    q=25
    b=n>>q
    if b==8:
        _,quote,mode=peak(n)
        plan=(24,(6,False,7,'colex'),(6,False,9,'colex'))
        if quote!=old or mode!=(15,(plan,)):
            return None
        raw=len(code(24,6,False)[2])
        floor=15*(raw+(1<<18))
    else:
        _,quote,mode=span_compare(n)
        if quote!=old or not mode or mode[:5]!=(b,q,6,True,11):
            return None
        raw=chart(q,6,True)[1]
        floor=b*(raw+(1<<19))
    z,low,columns=Q25_GEOMETRY[b]
    geometry=generate(columns,6,z)
    offer=medium_group_offer(n,b,q,6,z,geometry,old,floor,preferred=low)
    if offer:
        before,price,plan=offer
        return before,price,('grouped-q25',*plan[1:])

# Packed public low masks and small-head chart.
globals().update(literal_eval(decompress(b85decode(
    b'c-p<0%WfsP4TfLEyRiW;M2Qqd?*gO|400J{5@3>5KS+>w&qr11_*~2FPA4<t9#@sbpW^kW`uX{%-+uo6m#@G6?k|7*`nR9|@'
    b'%0a1e);p4zyJErpI)E-^<3@sN$lnA>AAMor|0te#Q%8buTSIkDfn3V;hiWyogcmkpM-B!_-QZfvpRR>qMjT0UD>2M<yF@6wz'
    b'0*0N^LyW{6V7DiPc%y5*!^Yf6q<1qrW7=RJ5m}8k?fB2}Quf?&nJ9XSq_|{!fagkxD9>!k=a8*KgI*4V^QwD&?_2d10~{Iu*'
    b'zT31{0u>!v_@YU<^iUJ0Hmr)zXqEXB9&G?v2NRjbq4S0=o6wC@fs>Evm*ZH>O`rRTbh-HcPe)IRk~J(hl{b4s<{*i-khIUyC'
    b'Sb<;3im<l#O*U(ND)VY*z(_?%!+XP78?4vUbX0+^P(q$&#Y;11qGDVNwSn?hbyU{d7$4RH%q5b60>wsIv^QBvw?{m6kTz{8t'
    b'n@8ni-L}lF<=lSlf2-ra6YHnH*75aEzx<XJC*Fvl8RO**h(2ay$QuznqR->JJw<KRrV6YUakJ@r7LD!_k=u>!#e9@8SN1m|w'
    b'YFZwWr4;SXcO&4eaDSN=sU8A4nEh|z{Ns5qdC!0aE!1G-3RL;Ht?z)fwE(Zjp0MI?bxlHV<V+U-NDU^q4&&K$;YTw$2z)HX_'
    b'3J*(VIwd+0Tv;v(nbtTcG9K27dFZB{1f~moxnLMB1Wb`D;c)rgy4!yl79mR5%yDSB>TVzN*Duk21*eJa;PfxD>t>nwRaw-@1'
    b'G$uAkeoj$xnQ#*e;i#{QnIS@Kpkw0iEGx*2ls3z-gc^(yQq|C|uF{N5sOrF1S{{yEjm`T5kRmlk&%w0nFNigT&*UaL1%9y%%'
    b'RNjUUTJi<J5Q5<O64n1_Z^TI)GchEEW7Z!!=O_PmYEqWTPmu5kcnw7IyXk;yPrTo<5+gtA~G;3yOXZo|rD81LQ^*UhmEDk~t'
    b'-c{1lX)=mo(H_IbQp%Q6T0Ody?CYwQHKC`Ml|q7ES)02Luhsi(){Y`h<%}trv#>SXQy&UXc$eJL24_QeTgvqXXSD{!P2H36Q'
    b'0aQ3SPuR1kbW|Ir6z|B?b(kI>y496$DM!CZulhn$UYTnRfS)By4rf{+C7q<_&`m{Y)N<FH%I&Mu~5eeRRw!H%8$v=yra6+NG'
    b'~3KtIb*)YMP7&pJ;8R%%iKc)(YRJ2-;IY^WkM-uNL)OhZv!g{cHBx^QYc}M$_sfeOK%7KL#n$a~&~5hqAswqo5Bfn(->ZQrv'
    b'*sc4%E4>KW69Hkup8!*X=hPS?|t4DaZhG@RffNg-qy{ZvcKdP5+n4aq)-gr0rbYm0~lEhme&j4i{bmSp7mQ7~7}EZQ)x7k@A'
    b'OD!<Q{D>K)+Msu4y;S&7%>vw~<yWr$jD^bFW$nE15_|@0X;p-{lT%&lUv`vP0@uaTgFpy9hyZ*?p*rwFrTNc(Z!a|8ja*Ri^'
    b'0!n7d@w62o#gou1_)`(Pl5z;~1MyE)O)^ucDHv$-82A(1&SwWde`v-NW$SuTjZQvO2-+mcmcFU5z|v=rq1<SJ5w1+vQ*A5Pd'
    b'k@6^SBT>b@p|>8tRDy(XQ1U6=UAr?p{!g&SwN*B#MHcG_CFR&&amiRo~c(U>wV~*7u3wKwhafKHQAA?BZs2%PeXXfe&JcWSu'
    b'-U6*A{5KJm4YBxvbA%=p_a#yXtV5$Q)N%LK*)y7jOMaAgz5+Xtbh~(2B=50NN!Wosk)i=EgiVZ&R+GYffW*knV5}-5U6ZD<r'
    b'6i{6T$Qu>H!GjCdqIe-_wTnaub`&Yd>|7*nLe{A$j^w=0ZZOtYmy*HiHL$JmU-wNxuPVwTDMZ{FOT`(}j%W{=t{++<;oOYCn'
    b'w`Zq1Qch;-?=W~TTK+3cx|JWj^SNIv+$R~TcdS-}+<B*Fznvl=+b_x7X1_T?qtl6P^xpP#Y2?UUnz~4O5H0Y~Y33{Cc{&>Lx'
    b'l3O6Fjh+kXr}&gS6f6zy32!ZRjsu@uu%PM<RA5Adcv88rkWYe~n=2E6Ld|lbxp_h9Fp}CWZ%FKB!9r^{XjxYYb!Z=DmC$Qt-'
    b'rhADFce=$=6QPP8x}1Py*&~mj0*V*QIC>jy*_v;BMLmHAQ{1&Lp2R%7$s}bDA!9CsNI5Q*5F%u0CU^y`cOT%L?lI@?EU%$JR'
    b'6-9yJxX0H!Buczh_29jzZ9ylCq;xSLfJ?2OuHMTza}wVsdv54sCPe1iUEs*DW-^ho%fUjHryRxY#>W*}Rw|7l-6bizL%KFVf'
    b'zcagQs@DK5r6h#6Kosx+L8Jz&H!&#5_;kf3CfO~c--T5{vA>P48QF##<I^Wyi}H}Afsg)?!Mib>`~0!?ffiWGqzQze&?yxc<'
    b'?IUYHkt@9th!JM<J@=uiX5bmP<F{@4m?!RX8<2ULBvnDCE`i;vYlU1g~N=W<Q43XEFz0SKI3Tv^P`X!kN4r_DXm8|I4k~#sR'
    b't!n4>0f3cYb&kR$MlFm2^Va_ETUZWwojH-}(3&sV_v=7jGdLa~f=N!N$<Ipm=)DlA#4R<)vnLVn^RoZ$>IJM14wZ}o8kJSw^'
    b'75cjHs_Ti!wnX!nfweymcwuUUCRCU3&kFwIE!-w<(_D*QN79JcThLr%{uc(i9C;v2d@`Ke}IvPq0mD#ZR9vZqO%c}lsD@zEC'
    b'Q_Lv@N5O^2zs>L_d%?;3NY<s(GCPFVGpBL=9AhuvJPT49zNz@Y5B5k0X&KZ|4b=k#;ZhK40=KjB!e_F6GE+!DA(}$75k&!Yl'
    b'Lgi^zj<mn>xd=>0Bml*a<eIB{wh{htXpxeArV=idiGPqMK#7!1Wm3o~F{2OjcRWO7k@Mqa7sESVE0(a9|2r``2%H_1tDf+=f'
    b'SxzTP%^i!E0?dUWRH);Ywfct3Cq|ChRkwGWRTP8YdpS8L#aeAl=)dK#Xv|Hwt9J4VTK2G;e!w$FOUCL9L0hQFNQ_6J(;^-eh'
    b';|O|U9mFy8Z1{V?4L{r(WFMBB!)F#|4nS+BZmjL&a61K+vH)YX?3zxyq}9+x{j@(0_v3NVykDg7Qr4~7su)o|(3?Ri=Zzj+1'
    b'_w68z#Esf<2dYSW<Gk>ds2a3WK)5*w2tGj)0PDUIE)qp3)Cd(q-+c_>E%Bjvn1X'
)).decode()))

def wider_rank_six_offer(n,old):
    from compact_coordinate_order_replay import medium_group_offer
    from compact_joint_generator_replay import generate
    from compact_span_joint_rows_replay import compare,frozen_rows

    q=27 if n>=8<<27 else 26 if n>=10<<26 else 25
    b=n>>q
    old_q,old_b=(26,16) if (q,b)==(27,8) else (q,b)
    _,quote,mode=compare(n)
    heights={(25,15):10,(25,16):9,(26,10):11,(26,12):11,
             (27,8):10,(27,10):11,(27,12):11}
    if quote!=old or not mode or mode[:5]!=(old_q,old_b,heights[q,b],0,0):
        return None
    columns,raw,z,_=frozen_rows()[old_q][0]
    floor=old_b*(raw+(1<<(old_q-6)))
    if (q,b)==(26,10):
        geometry=generate(columns,6,z)
        floor=rare_affine_floor(b,q,geometry,(31,1787052,310099))
    if q==27 and b in (10,12):
        witnesses={10:(30,1751573,345582),12:(59,2941747,5446860)}
        floor=rare_affine_floor(b,q,generate(columns,6,z),witnesses[b],3)
    if not 0<floor<=quote[0]:
        return None
    z,low,columns=WIDE_RANK_SIX_GEOMETRY[q,b]
    geometry=generate(columns,6,z)
    offer=medium_group_offer(n,b,q,6,z,geometry,old,floor,preferred=low)
    if offer:
        before,price,plan=offer
        return before,price,('grouped-wider-rank-six',*plan[1:])

Q27_EXTRA_LOW={9: 9135, 11: 336815, 13: 2846231, 14: 7040535, 15: 23817751, 16: 108378891}

Q28_COLUMNS=(44, 19, 55, 56, 31, 37, 4, 7, 25, 13, 32, 47, 26, 28, 16, 42, 61, 1, 8, 50, 11, 14, 62, 38, 2, 41, 59, 49)

Q29_COLUMNS=(1, 2, 4, 8, 44, 32, 60, 100, 15, 51, 85, 105, 27, 124, 71, 113, 58, 86, 29, 98, 38, 43, 65, 30, 10, 91, 120, 76, 110)

Q30_COLUMNS=(1, 2, 4, 8, 44, 70, 32, 80, 15, 51, 85, 105, 27, 56, 71, 113, 58, 86, 29, 98, 38, 43, 65, 30, 100, 91, 120, 76, 114, 12)

Q31_COLUMNS=(1, 2, 4, 8, 44, 70, 119, 80, 32, 51, 20, 47, 27, 60, 71, 113, 58, 86, 111, 98, 38, 43, 65, 30, 100, 91, 120, 76, 114, 12, 25)
Q31_RARE={11: (96, 3242403, 951932), 12: (118, 2941751, 5446860), 13: (109, 3700435, 13076780), 14: (17, 31993518, 1560913), 15: (45, 61777487, 5331384), 16: (58, 46044603, 88173140)}

Q32_RARE={12: (118, 2941751, 5446860), 13: (109, 3700435, 13076780), 14: (17, 31993518, 1560913), 15: (45, 61777479, 5331384), 16: (58, 46044603, 88173140)}

Q33_COLUMNS=(208, 72, 178, 42, 215, 53, 64, 128, 150, 15, 74, 116, 138, 232, 45, 224, 61, 180, 41, 240, 67, 1, 33, 86, 145, 59, 175, 140, 13, 230, 136, 206, 19)
Q35_COLUMNS=(21, 209, 178, 230, 169, 74, 220, 128, 75, 157, 208, 116, 138, 238, 246, 26, 61, 180, 13, 224, 67, 133, 212, 7, 145, 59, 25, 140, 240, 223, 72, 242, 19, 104, 53)
Q36_WIDTH9=(21, 9, 128, 169, 111, 91, 176, 157, 75, 71, 186, 108, 141, 142, 246, 190, 68, 180, 104, 101, 138, 133, 212, 37, 18, 20, 90, 65, 195, 221, 151, 87, 32, 61, 27, 156)
Q37_COLUMNS=(145, 96, 249, 131, 201, 15, 247, 244, 83, 242, 74, 95, 230, 58, 85, 225, 207, 78, 254, 91, 231, 36, 50, 147, 191, 23, 35, 128, 86, 157, 32, 38, 152, 26, 255, 107, 226)
Q38_COLUMNS=(90, 205, 240, 122, 69, 218, 194, 224, 97, 251, 225, 146, 198, 216, 140, 6, 195, 136, 178, 91, 3, 174, 52, 255, 156, 149, 76, 155, 191, 234, 46, 223, 75, 43, 189, 71, 169, 202)
Q39_COLUMNS=(178, 207, 231, 122, 69, 197, 194, 224, 97, 251, 1, 146, 131, 216, 140, 8, 202, 55, 51, 91, 3, 174, 64, 255, 156, 149, 76, 155, 151, 234, 46, 223, 75, 43, 189, 111, 169, 71, 214)

@lru_cache(maxsize=2)
def rank_ten_group_geometry(q):
    from compact_exact_state_replay import greedy_columns
    from replay import compressed_span_counter
    columns=greedy_columns(q,10,False)
    counts=[]
    for z in (0,511):
        count,drop=compressed_span_counter(columns,10,z)
        counts.append(count(0,0,10))
        drop()
    return columns,*counts
Q93_LOW=(0,)*7+(0xe28007427009010020244db,)

def medium_tail(q):
    return ((1,1,1),(1,1,2,2))[q-92] if q>=92 else ()

@lru_cache(maxsize=39)
def high_group_counts(q,d):
    from compact_span_large_coded_replay import target_span_geometry,paired_raw_cap,sized_omission_lower,STRUCTURAL_HEADS
    if q>=64:
        rank,z=((16,31052),(16,8528),(17,9176),(17,78051),(17,13611),(17,90573),(18,56095),(18,259838),(18,207827),(19,238241),(19,12775),(19,431096),(20,456752),(20,456752),(20,553120),(20,797306),(20,744410))[q-77] if q>=77 else STRUCTURAL_HEADS[q-60][2:]
        assert rank==d
        r=medium_tail(q)
        return paired_raw_cap(q,d,r),sized_omission_lower(q,d,z,r),z
    z=(596,2268,3098,79,3649,1419,7252,5730,7843)[q-55]
    t=(13,11,11,11,9,8,8,8,8)[q-55]
    H=target_span_geometry(q,q-18,z,d,t)
    return old.exact_raw_count(q,d),(1<<q)-sum(x*v for x,v in H.items()),z

def grouped_whole_offer(n,q,old):
    import compact_span_large_coded_replay as sized
    import replay as core
    from compact_coordinate_order_replay import medium_group_offer
    from compact_exact_state_replay import incumbent
    from compact_joint_generator_replay import generate
    from compact_span_counts_replay import chart,compare as span_compare
    from compact_span_joint_rows_replay import compare as joint_compare,frozen_rows

    b=n>>q
    if q>=47 and b==9 or q>=49 and q!=51 and b==10 or q in (58,60,61) and b==11:return None
    rank=6+int(q>=29)+int(q>=35 or q==34 and b>=14)
    if q>=62:floor=old[0]
    elif q>=41:
        _,quote,mode=sized.compare_through43(n)
        if (q,b) in ((45,13),(47,14),(49,15),(51,16)) and quote!=old:
            if q==45:
                _,quote,mode=sized.compare_through45(n)
                if mode is None:return None
                w,p,d,_,_,tail,M,*_=mode
            else:
                _,quote,mode={47:sized.compare_through47,49:sized.compare_through49,51:sized.compare_rank_eleven}[q](n)
                if mode is None:return None
                w,p,tail,d,_,_,M,*_=mode
            if quote!=old or (w,p,d,tail)!=(2*b,q-1,10+(q==51),0):return None
            floor=w*(M+(1<<(p-d)))
        elif quote==old and mode is not None:
            w,p,d,_,_,tail,M,_,_=mode
            if tail or (w<<p)!=n:return None
            floor=w*(M+(1<<(p-d)))
        elif incumbent(n)==old:
            w,M,_,d=core.cut_with_local_ranks(n)
            floor=w*(core.exact_raw_count(M.bit_length()-1,d)+(M>>d))
        else:
            return None
    elif q==40 and b==9:
        row=core.cut_with_local_ranks(n)
        width,_=core.best_suffix_width(row)
        if incumbent(n)!=old or not core.two_word_outer_price(row,width)[2]:
            return None
        w,M,_,d=row
        floor=w*(core.exact_raw_count(M.bit_length()-1,d)+(M>>d))
    elif q>=37:
        if b<=12:
            _,quote,mode=sized.compare_through39_taller(n)
            if quote!=old or mode is None:return None
            w,p,d,pre,_,tail,M,_,_=mode
            if (w,p,d,pre,tail)!=(2*b,q-1,8,False,0):return None
            heads=((w,p,d,pre,0,M,0,0),)
        else:
            _,quote,mode=sized.compare_two_through39(n)
            if quote!=old or mode is None or mode[2]:return None
            heads=mode[:2]
            if sum(row[0]<<row[1] for row in heads)!=n:return None
        floor=sum(w*(M+(1<<(p-d))) for w,p,d,_,_,M,_,_ in heads)
    elif q>=34 and 13<=b<q-20:
        row=core.cut_with_local_ranks(n)
        width,_=core.best_suffix_width(row)
        if incumbent(n)!=old or not core.two_word_outer_price(row,width)[2]:
            return None
        w,M,_,d=row
        floor=w*(core.exact_raw_count(M.bit_length()-1,d)+(M>>d))
    elif (q<31 and b in (9,11,13,14)) or (q==31 and b in (9,10)):
        row=core.cut_with_local_ranks(n)
        width,_=core.best_suffix_width(row)
        adjust,tail_q,suffix_width={27:(2,25,124),28:(1,25,124),29:(1,26,254),30:(1,27,254),31:(1,28,254)}[q]
        if (row!=(8*b-adjust,1<<(q-3),(1<<tail_q)-1,6) or width!=suffix_width
            or not core.two_word_outer_price(row,width)[2] or incumbent(n)!=old):
            return None
        floor=row[0]*(core.exact_raw_count(q-3,6)+(1<<(q-9)))
    elif q>=31:
        crossed=b<=(12 if q>=33 else 11) and q>=32
        p,w=(q-1,2*b) if crossed else (q,b)
        cols,raw,z,omitted=chart(p,rank,False)
        t=min(11,p-w)
        row=(w,p,rank,False,t,0)
        if q==36 and b==16:
            _,quote,mode=sized.compare_through39_taller(n)
            if mode is None:return None
            row=(*row[:4],mode[4],0)
        elif 11<=b<=14:
            _,quote,mode=sized.compare_widths(n)
        else:
            from compact_span_no_stripe_replay import compare
            _,quote,mode=compare(n)
            row+=(w<<(p-w-t),)
        if quote!=old or mode!=(*row,raw,z,omitted):
            return None
        if crossed or q>=33:
            floor=w*(raw+(1<<(p-rank)))
        else:
            witness=(Q31_RARE if q==31 else Q32_RARE)[b]
            floor=rare_affine_floor(b,q,generate(cols,rank,z),witness,3,True,11<=b<=14)
    elif q==27:
        _,quote,mode=joint_compare(n)
        _,raw,z,omitted=frozen_rows()[q][0]
        if quote!=old or mode!=(q,b,11,0,0,raw,z,omitted):
            return None
        floor=b*(raw+(1<<21))
    else:
        _,quote,mode=span_compare(n)
        cols,raw,z,omitted=chart(q,rank,False)
        if quote!=old or mode!=(b,q,rank,False,11,raw,z,omitted):
            return None
        floor=b*(raw+(1<<(q-rank)))
        if b==10:
            witness=(30,1751571,345582) if q==28 else (60,1751573,345582)
            floor=rare_affine_floor(b,q,generate(cols,rank,z),witness,3)
    if not 0<floor<=old[0]:
        return None
    if q>=31:
        if q>=33:
            from compact_span_counts_replay import distribution
            columns=Q33_COLUMNS+((212,) if q>=34 else ())
            order=Q33_LOW[b-9]
            if q==34:order=Q34_LOW.get(b,order)
            z=182
            if q>=35:columns,order=Q35_COLUMNS,Q35_LOW[b-9]
            if q==36:
                columns=Q36_WIDTH9 if b==9 else columns+((51 if b==10 else 182),)
                order=Q36_LOW[b-9]
            if q==37:columns,order=Q37_COLUMNS,Q37_LOW[b-9]
            if q==38:columns,order=Q38_COLUMNS,Q38_LOW[b-9]
            if q==39:columns,order=Q39_COLUMNS,Q39_LOW[b-9]
            rank=20 if q>=89 else 19 if q>=86 else 18 if q>=83 else 17 if q>=79 else 16 if q>=73 else 15 if q>=69 else 14 if q>=64 else 13 if q>=59 else 12 if q>=55 else 11 if q>=51 else 10 if q>=44 else 9 if q>=40 else 8
            if q>=51:
                from compact_exact_state_replay import greedy_columns
                r=medium_tail(q)
                columns=greedy_columns(q-len(r),rank,False)+r
                if q>=55:
                    M,F,z=high_group_counts(q,rank)
                else:
                    _,(_,z,_,M,F,_,_)=sized.fixed_rank_head(q-18,q,rank,1023)
                order=(Q51_LOW,Q52_LOW,Q52_LOW,Q54_LOW,Q55_LOW,Q56_LOW,Q57_LOW,Q58_LOW,Q59_LOW,Q60_LOW,Q61_LOW,Q62_LOW,Q63_LOW,Q64_LOW,Q65_LOW,Q66_LOW,Q67_LOW,Q68_LOW,Q69_LOW,Q70_LOW,Q71_LOW,Q72_LOW,Q73_LOW,Q74_LOW,Q75_LOW,Q76_LOW,Q77_LOW,Q78_LOW,Q79_LOW,Q80_LOW,Q81_LOW,Q82_LOW,Q83_LOW,Q84_LOW,Q85_LOW,Q86_LOW,Q87_LOW,Q88_LOW,Q89_LOW,Q90_LOW,Q91_LOW,Q92_LOW,Q93_LOW)[q-51][b-9]
            elif q>=44:
                columns,M,F=rank_ten_group_geometry(q)
                order,z=(Q44_LOW,Q45_LOW,Q46_LOW,Q47_LOW,Q48_LOW,Q49_LOW,Q50_LOW)[q-44][b-9],511
            else:
                if q>=40:
                    columns,_,z,_=chart(q,rank,False)
                    order=(Q40_LOW,Q41_LOW,Q42_LOW,Q43_LOW)[q-40][b-9]
                D=distribution(columns,rank)
                M=(1<<q)-D.get((1<<(1<<rank))-1,0)
                F=sum(m for V,m in D.items() if not V>>z&1)
            low=tuple(j for j in range(q) if order>>j&1)
        elif q==31:
            columns,z,low=Q31_COLUMNS,83,Q31_LOW[b]
        else:
            columns,z=Q32_CHARTS[int(b>=12)]
            low=Q32_LOW[b]
        if q<33:
            _,_,raw,_,omitted=generate(columns,rank,z)
            M,F=len(raw),len(omitted)
        K=1<<(q-rank)
        low_rank=len(span(columns[j] for j in low)).bit_length()-1
        h=len(low)
        if h!=b and q<=37:assert (q,b,h)==(37,9,11)
        reserve,debit=(17,44) if h>b else (b+1,b+1)
        if q>=38 and h>b:
            t=h-b
            sizes=tuple((c,(factorial(c).bit_length()-1)) for c in range(1<<t))
            reserve=b+t+max(t*c-v for c,v in sizes)
            debit=b+t+max(h*c-v for c,v in sizes)
        body=b*(M+K)
        quote=(body+debit*(K>>(h-low_rank)),body+frame_count(b,K)+2*q,
               b*((1<<q)-F)+reserve*(1<<(q-h)))
        if quote[0]<floor and quote[1]<=old[1] and quote[2]<=n:
            return (floor,*old[1:]),quote,('grouped',b,q,rank,z,low)
        return None
    if q==27:
        z,_,cols=WIDE_RANK_SIX_GEOMETRY[q,10 if b<=11 else 12]
        ordering=Q27_EXTRA_LOW[b]
    elif q==28:
        z,cols,ordering=21,Q28_COLUMNS,Q28_LOW[b]
    elif q==29:
        z,cols,ordering=83,Q29_COLUMNS,Q29_LOW[b]
    else:
        z,cols,ordering=83,Q30_COLUMNS,Q30_LOW[b]
    low=tuple(i for i in range(q) if ordering>>i&1)
    return medium_group_offer(n,b,q,rank,z,generate(cols,rank,z),old,floor,preferred=low)


LIFT150_ROW=0xc73214090e2fc0cb97fd090d9246ec0000000
LIFT150_Z=479103907
_LIFT150_MASKS=(0x30c000950518802900921090d31818124608,)*2+(0x300000850518802900921090d31818104608,0x4000950518802900921090d31818124608,0x300000850518802900921090d31818104608,0x4000950518802900921090d31818124608,0xc000950518802900921090d31818124608)

def lifted_150_chart():
    from compact_exact_state_replay import greedy_columns
    base=greedy_columns(149,30,False)
    pivot=base[30]
    return tuple((c^pivot)|(1<<30) if LIFT150_ROW>>j&1 else c
                 for j,c in enumerate(base))+(2147483647,)

def lifted_weight_sectors(columns,q,d,z):
    from compact_exact_state_replay import parity
    counts=Counter((parity(a,z),sum(parity(a,c) for c in columns)) for a in range(1,1<<d))
    cap=sum(min(comb(q,w),sum(n*comb(q-k,w) for (_,k),n in counts.items()))
            for w in range(q+1)) if z else None
    return tuple((sum(n<<(q-w) for (j,w),n in counts.items() if j==s),
                  sum((n*623488**w)<<(20*(q-w)) for (j,w),n in counts.items() if j==s))
                 for s in (0,1)),cap

def _lift_chart(columns,bit,row):
    pivot=columns[bit] | (1<<bit)
    return tuple(c^pivot if row>>j&1 else c for j,c in enumerate(columns))


def _lift_bounds(chart,q,d,z):
    ((_,even),(single,odd)),M=lifted_weight_sectors(chart,q,d,z)
    den=3<<(40*q)
    return M,max(0,single-(((odd*(odd+2*even))<<(q-1))+den-1)//den)


def _lift_floor(b,q,raw,rank):
    for_cut=lambda p,d,values: ((b<<(q-p))-5)*(
        (values[min(d-rank,len(values)-1)]*10**32 if d>=rank else 0)+(1<<(p-d)))
    return min(for_cut(p,d,values) for p,values in enumerate(raw,q-7)
               for d in range(old.base_dimension(p)-1,old.base_dimension(p)+4))


@lru_cache(maxsize=1)
def lifted_150_bounds():
    return _lift_bounds(lifted_150_chart(),150,31,LIFT150_Z)


def lifted_150_floor(b):
    return _lift_floor(b,150,((98, 140), (98, 140), (245, 450), (360, 720)),31)


def lifted_150_offer(n):
    q,d,z=150,31,LIFT150_Z
    b=n>>q
    return _lifted_offer(n,q,d,z,lifted_150_chart(),lifted_150_bounds(),
                         lifted_150_floor(b),_LIFT150_MASKS[b-29])


def _lifted_offer(n,q,d,z,cols,bounds,floor,mask):
    b=n>>q
    K=1<<(q-d)
    M,F=bounds
    low=tuple(j for j in range(q) if mask>>j&1)
    h=len(low)
    basis=[0]*d
    for j in low:
        value=old.span_reduce(cols[j],basis)
        if value:
            basis[value.bit_length()-1]=value
    A=sum(map(bool,basis))
    t=h-b
    reserve=debit=b+1
    if t:
        sizes=tuple((c,factorial(c).bit_length()-1) for c in range(1<<t))
        reserve=h+max(t*c-v for c,v in sizes)
        debit=h+max(h*c-v for c,v in sizes)
    body=b*(M+K)
    quote=(body+debit*(K>>(h-A)),body+frame_count(b,K)+2*q,
           b*((1<<q)-F)+reserve*(1<<(q-h)))
    if quote[0]<floor and quote[1]<=floor and quote[2]<=n:
        return (floor,floor,n),quote,('grouped',b,q,d,z,low)


LIFT153_ROW=0x177f5c7df2981ce8c96f5475a3f65b980000000
LIFT158_ROW=0x221941294f2a4a052c041c2c6c67048500000000
_w0,_w1,_w2=0x30c000950518802900921090d31818124608,0x4000950518802900921090d31818124608,0xc000950518802900921090d31818124608
_LIFT158_MASKS=(_w0,_w0,_w1,_w2,_w1,_w2)
del _w0,_w1,_w2


def lifted_158_chart():
    base=lifted_150_chart()+(678868081,1855224342,1068559183)
    expanded=_lift_chart(base,31,LIFT153_ROW)+(2147483647,1834389297,866571146,4294967295,3641128551)
    return _lift_chart(expanded,32,LIFT158_ROW)


@lru_cache(maxsize=1)
def lifted_158_bounds():
    return _lift_bounds(lifted_158_chart(),158,33,LIFT150_Z)


def lifted_158_floor(b):
    return _lift_floor(b,158,((5400, 11200, 11200), (8200, 18500, 18500), (12800, 26700, 52000), (18700, 41000, 77500)),32)



LIFT162_ROW=0x196c5463eab6282c17ac011054521246600000000
_w0,_w1,_w2,_w3=0x10c000970598a02900931090d31818124608,0x30c000950518802900921090d31818124608,0xc000950518802900921090d31818124608,0x10c000950518802900921090d31818124608
_LIFT162_MASKS=(_w0,_w1,_w2,_w2,_w3,_w2)
del _w0,_w1,_w2,_w3
LIFT162_Z=479104682


def lifted_162_chart():
    base=lifted_158_chart()+(7936930621,8360857854,3870581018,3748736858)
    return _lift_chart(base,33,LIFT162_ROW)


@lru_cache(maxsize=1)
def lifted_162_bounds():
    return _lift_bounds(lifted_162_chart(),162,34,LIFT162_Z)


def lifted_162_floor(b):
    return _lift_floor(b,162,((60000, 120000, 120000), (90000, 180000, 180000), (130000, 270000, 270000), (195000, 415000, 780000)),33)



LIFT166_ROW=0x2d7add4324cd28e8270f469840c30d280400000000
LIFT172_ROW=0x814a9d44635b168d8665e860f0c8a4c040800000000
LIFT172_Z=22500952066
_WIDE_MASK=0x30c000970598a02900931090d31818124608
_LIFT172_MASKS=(_WIDE_MASK|1,_WIDE_MASK)+(0x30c000950518802900921090d31818124608,)*2+(0x4000970598a02900931090d31818124608,)

def lifted_172_chart():
    base=lifted_162_chart()+(8589934591,12401533320,7887936570,971902889)
    expanded=_lift_chart(base,34,LIFT166_ROW)+(13778373953,10884705141,
        10901311575,13629772398,14957849075,17179869184)
    return _lift_chart(expanded,35,LIFT172_ROW)


@lru_cache(maxsize=1)
def lifted_172_bounds():
    return _lift_bounds(lifted_172_chart(),172,36,LIFT172_Z)


def lifted_172_floor(b):
    raw=((13200000,25000000,25000000),(19000000,40000000,40000000),
         (27500000,59000000,80000000),(44800000,95000000,150000000))
    return _lift_floor(b,172,raw,35)


LIFT176_ROW=0xb27a6cf4e34292010215d464e08440104f000000000
_LIFT180_MASKS=(_WIDE_MASK,_WIDE_MASK^(1<<141))

def lifted_180_chart():
    base=lifted_172_chart()+(22500952066,26463666687,5705783174)
    return _lift_chart(base,36,LIFT176_ROW)+(129749068566,)*2+(36543040401,93907566730,85363670683)

@lru_cache(maxsize=1)
def lifted_180_bounds():
    return _lift_bounds(lifted_180_chart(),180,37,LIFT162_Z)

def lifted_180_floor(b):
    return _lift_floor(b,180,((1450000000, 2500000000), (2150000000, 4100000000), (3220000000, 6300000000), (4730000000, 10000000000)),37)


LIFT182_ROW=0x2e289b5a54437f428e2271b14b424022200e000000000
LIFT186_ROW=0x61513eefae204c5681fa5b0073ef61213b4fc000000000
_LIFT186_MASKS=(_LIFT180_MASKS[0]|1,_LIFT180_MASKS[0])

def lifted_186_chart():
    pivot=_lift_chart(lifted_180_chart(),37,LIFT182_ROW)+(105707190705,50340589054,34652127808)
    return _lift_chart(pivot,38,LIFT186_ROW)+(97753203339,337651041395,16188879783)

@lru_cache(maxsize=1)
def lifted_186_bounds():
    return _lift_bounds(lifted_186_chart(),186,39,LIFT162_Z)

def lifted_186_floor(b):
    return _lift_floor(b,186,((28500000000, 53000000000), (42500000000, 71000000000, 90000000000), (64700000000, 121000000000, 150000000000), (96000000000, 196500000000, 254000000000)),38)


LIFT190_ROW=0x724be22c2783bf1368a502da9a1b23cb915818000000000
_LIFT190_MASKS=(0x10c000951518802900921090d31818934778,)
_LIFT191_MASKS=(0x10c000951518802900921090d31818934778,)

def lifted_190_chart():
    pivot=lifted_186_chart()+(80748336665,153961977524)
    return _lift_chart(pivot,39,LIFT190_ROW)+(148393243706,1085196806944)

def lifted_191_chart():
    return lifted_190_chart()+(810602712763,)

@lru_cache(maxsize=1)
def lifted_190_bounds():
    return _lift_bounds(lifted_190_chart(),190,40,LIFT162_Z)

@lru_cache(maxsize=1)
def lifted_191_bounds():
    return _lift_bounds(lifted_191_chart(),191,40,LIFT162_Z)

def lifted_190_floor(b):
    return _lift_floor(b,190,((295000000000, 415000000000), (440000000000, 670000000000, 790000000000), (675000000000, 1120000000000, 1350000000000), (1055000000000, 1950000000000, 2450000000000)),39)

def lifted_191_floor(b):
    return _lift_floor(b,191,((440000000000, 670000000000, 790000000000), (675000000000, 1120000000000, 1350000000000), (1055000000000, 1950000000000, 2450000000000), (1200000000000, 2970000000000, 3900000000000)),39)


def lifted_192_chart():
    return lifted_191_chart()+(1064236236894,)

def lifted_193_chart():
    return lifted_192_chart()+(873803779813,)

@lru_cache(maxsize=1)
def lifted_192_bounds():
    return _lift_bounds(lifted_192_chart(),192,40,LIFT162_Z)

@lru_cache(maxsize=1)
def lifted_193_bounds():
    return _lift_bounds(lifted_193_chart(),193,40,LIFT162_Z)

def lifted_192_floor(b):
    return _lift_floor(b,192,((675000000000, 1120000000000, 1350000000000), (1055000000000, 1950000000000, 2450000000000), (1200000000000, 2970000000000, 3900000000000), (1200000000000, 4450000000000, 6300000000000, 7200000000000)),39)

def lifted_193_floor(b):
    return _lift_floor(b,193,((1055000000000, 1950000000000, 2450000000000), (1200000000000, 2970000000000, 3900000000000), (1200000000000, 4450000000000, 6300000000000, 7200000000000), (1200000000000, 6950000000000, 10500000000000, 12600000000000)),39)


_EXTRA_CHART_COLUMNS=(744107043809, 1004254500234, 1067243502730, 1415955192293)
_EXTRA_RAW_ROWS=tuple(tuple(m*10**8 for m in row) for row in ((12000, 29700, 39000), (12000, 44500, 63000, 72000), (12000, 69500, 105000, 126000), (12000, 106000, 174500, 231000), (12000, 157000, 302000, 405500), (12000, 240000, 459000, 707500), (12000, 252000, 699000, 1166500, 1415000)))
_EXTRA_LOW_MASK=0x30c000950510802900921090c3003ad5cf7e
_EXTRA_LOW=((194,37,_EXTRA_LOW_MASK),(194,38,0x10c000951518802900921090d31818934778),(195,38,_EXTRA_LOW_MASK),(196,37,_EXTRA_LOW_MASK),(196,38,_EXTRA_LOW_MASK),(197,38,_EXTRA_LOW_MASK))

_LIFT196_ROW=0x1ebd043832c6ed258d8a4fec06e85c7942c7de10000000000

@lru_cache(maxsize=4)
def _extra_chart_and_bounds(q):
    columns=lifted_193_chart()+_EXTRA_CHART_COLUMNS[:min(q-193,2)]
    if q>=196:
        columns=_lift_chart(columns,40,_LIFT196_ROW)+_EXTRA_CHART_COLUMNS[2:q-193]
    return columns,_lift_bounds(columns,q,40+(q>=196),LIFT162_Z)


def isolated_offer(n):
    for q,d,z,start,masks,chart,bounds,floor in (
        (150,31,LIFT150_Z,29,_LIFT150_MASKS,lifted_150_chart,lifted_150_bounds,lifted_150_floor),
        (158,33,LIFT150_Z,30,_LIFT158_MASKS,lifted_158_chart,lifted_158_bounds,lifted_158_floor),
        (162,34,LIFT162_Z,30,_LIFT162_MASKS,lifted_162_chart,lifted_162_bounds,lifted_162_floor),
        (172,36,LIFT172_Z,32,_LIFT172_MASKS,lifted_172_chart,lifted_172_bounds,lifted_172_floor),
        (180,37,LIFT162_Z,35,_LIFT180_MASKS,lifted_180_chart,lifted_180_bounds,lifted_180_floor),
        (186,39,LIFT162_Z,35,_LIFT186_MASKS,lifted_186_chart,lifted_186_bounds,lifted_186_floor),
        (190,40,LIFT162_Z,36,_LIFT190_MASKS,lifted_190_chart,lifted_190_bounds,lifted_190_floor),
        (191,40,LIFT162_Z,36,_LIFT191_MASKS,lifted_191_chart,lifted_191_bounds,lifted_191_floor),
        (193,40,LIFT162_Z,37,_LIFT191_MASKS,lifted_193_chart,lifted_193_bounds,lifted_193_floor),
        (192,40,LIFT162_Z,37,_LIFT191_MASKS,lifted_192_chart,lifted_192_bounds,lifted_192_floor),
    ):
        b=n>>q
        if start<=b<start+len(masks) and n==b<<q:
            return _lifted_offer(n,q,d,z,chart(),bounds(),floor(b),masks[b-start])
    for q,b,mask in _EXTRA_LOW:
        if n==b<<q:
            chart,bounds=_extra_chart_and_bounds(q)
            floor=_lift_floor(b,q,_EXTRA_RAW_ROWS[q-194:q-190],39)
            return _lifted_offer(n,q,40+(q>=196),LIFT162_Z,chart,bounds,floor,mask)

