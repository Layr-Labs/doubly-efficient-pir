#include <algorithm>
#include <array>
#include <bit>
#include <stdexcept>
#include <string>
#include <cstdint>
#include <iostream>
#include <vector>

unsigned mul(unsigned a,unsigned b) {
    unsigned out=0;
    for (;b;b>>=1) {
        if (b&1u) out^=a;
        a<<=1;
        if (a&32u) a^=37u;
    }
    return out;
}

unsigned power(unsigned x,unsigned k) {
    unsigned y=1;
    for (;k;k>>=1) {
        if (k&1u) y=mul(x,y);
        x=mul(x,x);
    }
    return y;
}

unsigned trace(unsigned x) {
    unsigned y=0;
    for (int i=0;i<5;++i) {
        y^=x;
        x=mul(x,x);
    }
    return y;
}

unsigned dot(unsigned a,unsigned b) {
    unsigned value=0;
    for (int j=0;j<4;++j) {
        value^=trace(mul(a&31u,b&31u));
        a>>=5;
        b>>=5;
    }
    return value;
}

unsigned quadratic(unsigned v) {
    return trace(mul(v&31u,(v>>10)&31u)^mul((v>>5)&31u,v>>15));
}

unsigned relative(unsigned v) { return (v>>10)|((v&1023u)<<10); }

template<class Value>
void walsh(std::vector<Value>& x) {
    for (unsigned bank=1;bank<x.size();bank*=2)
        for (unsigned start=0;start<x.size();start+=2*bank)
            for (unsigned k=start;k<start+bank;++k) {
                const Value a=x[k],b=x[k+bank];
                x[k]=a+b;
                x[k+bank]=a-b;
            }
}

using Word=std::uint64_t;
using Wide=__uint128_t;
constexpr unsigned N=1u<<20;
using LabelRow=std::array<unsigned,32>;
using Labels=std::array<LabelRow,32>;

struct Packet {
    std::array<Word,4> limbs{};

    void multiply_add(unsigned base,Word digit) {
        for (auto& limb:limbs) {
            const Wide next=Wide(limb)*base+digit;
            limb=Word(next);
            digit=Word(next>>64);
        }
        if (digit) throw std::overflow_error("packet overflow");
    }

    unsigned pop_digit(unsigned base) {
        Word remainder=0;
        for (unsigned i=limbs.size();i-->0;) {
            const Wide value=(Wide(remainder)<<64)|limbs[i];
            limbs[i]=Word(value/base);
            remainder=Word(value%base);
        }
        return unsigned(remainder);
    }

    unsigned width() const {
        for (unsigned i=limbs.size();i-->0;)
            if (limbs[i]) return 64*i+std::bit_width(limbs[i]);
        return 0;
    }
};

Word bitmask(unsigned n) { return n==64 ? ~Word(0) : (Word(1)<<n)-1; }

class PackedTable {
    const unsigned width;
    std::vector<Word> memory;

public:
    explicit PackedTable(unsigned width)
        :width(width),memory((Word(N)*width+63)/64) {}

    void store(unsigned address,const Packet& packet) {
        for (unsigned offset=0;offset<width;) {
            const Word index=Word(address)*width+offset;
            const unsigned field_bit=offset%64,state_bit=index%64;
            const unsigned len=std::min({64-field_bit,64-state_bit,width-offset});
            const Word fragment=(packet.limbs[offset/64]>>field_bit)&bitmask(len);
            memory[index/64]|=fragment<<state_bit;
            offset+=len;
        }
    }

    Packet load(unsigned address) const {
        Packet packet;
        for (unsigned offset=0;offset<width;) {
            const Word index=Word(address)*width+offset;
            const unsigned field_bit=offset%64,state_bit=index%64;
            const unsigned len=std::min({64-field_bit,64-state_bit,width-offset});
            const Word fragment=(memory[index/64]>>state_bit)&bitmask(len);
            packet.limbs[offset/64]|=fragment<<field_bit;
            offset+=len;
        }
        return packet;
    }

    Word bits() const { return Word(N)*width; }
};

unsigned cell(unsigned s,unsigned a,unsigned b,unsigned label) {
    return (s<<15)|(a<<10)|(b<<5)|label;
}

unsigned frequency(unsigned a,unsigned b,unsigned u,unsigned w) {
    return a|(b<<5)|(u<<10)|(w<<15);
}

unsigned width_of(unsigned ring) {
    Packet biggest;
    for (int i=0;i<32;++i) biggest.multiply_add(ring,ring-1);
    return biggest.width();
}

void build(PackedTable& table,const std::vector<int>& spectrum,
           const Labels& slopes,unsigned ring) {
    for (unsigned s=0;s<32;++s)
        for (unsigned a=0;a<32;++a)
            for (unsigned b=0;b<32;++b)
                for (unsigned label=0;label<32;++label) {
                    Packet packet;
                    for (unsigned w=32;w-->0;)
                        packet.multiply_add(ring,spectrum[frequency(a,b,label^slopes[a^s][w],w)]);
                    table.store(cell(s,a,b,label),packet);
                }
}

int evaluate(const PackedTable& table,const std::vector<int>& spectrum,
             const Labels& slopes,const Labels& centers,unsigned ring,
             unsigned mask,unsigned target_dual) {
    const unsigned s=mask&31u,t=(mask>>5)&31u,U=(mask>>10)&31u,W=mask>>15;
    int sum=0;
    for (unsigned a=0;a<32;++a)
        for (unsigned b=0;b<32;++b) {
            const unsigned label=U^centers[a^s][b^t]^slopes[a^s][W];
            Packet packet=table.load(cell(s,a,b,label));
            for (unsigned w=0;w<32;++w) {
                const unsigned u=label^slopes[a^s][w];
                const unsigned digit=packet.pop_digit(ring);
                const unsigned point=frequency(a,b,u,w);
                if (digit!=unsigned(spectrum[point])) throw std::runtime_error("wrong packed address");
                sum+=std::popcount((point^mask)&target_dual)&1 ? -int(digit) : int(digit);
            }
            if (packet.width()) throw std::runtime_error("noncanonical packed cell");
        }
    return sum;
}

void test_width(unsigned b,const std::vector<unsigned>& dual,
                const Labels& slopes,const Labels& centers) {
    const unsigned ring=(1u<<b)+1,width=width_of(ring);
    std::vector<int> data(N),original(N),phased(N);
    Word rng=3812793411;
    for (unsigned p=0;p<N;++p) {
        rng^=rng<<13;
        rng^=rng>>7;
        rng^=rng<<17;
        const int value=int(rng&((1u<<b)-1));
        data[p]=value;
        original[dual[p]]=value;
        phased[dual[p]]=quadratic(p) ? -value : value;
    }
    walsh(original);
    walsh(phased);
    for (auto* array:{&original,&phased})
        for (auto& value:*array) value=(value%int(ring)+ring)%ring;
    PackedTable left(width),right(width);
    build(left,original,slopes,ring);
    build(right,phased,slopes,ring);
    for (unsigned s=0;s<32;++s) {
        const unsigned i=frequency((17*s+5)%32,(9*s+1)%32,13,(21*s+7)%32);
        const unsigned r=frequency(s,(19*s+3)%32,(3*s+8)%32,(11*s+15)%32);
        const int one=evaluate(left,original,slopes,centers,ring,r,dual[i]);
        const int two=evaluate(right,phased,slopes,centers,ring,r^relative(i),dual[i]);
        const int total=one+(quadratic(i) ? -two : two);
        const int expected=(dot(r,i) ? -1 : 1)*65536*data[i];
        if ((total-expected)%int(ring)) throw std::runtime_error("recovery failed");
    }
    std::cout<<"width "<<b<<" packet "<<width<<" addressed recoveries 32 state "
             <<left.bits()<<" probes "<<2048*width<<" wire "<<2048*width+40<<std::endl;
}

int main(int argc,char** argv) {
    Labels slopes{},centers{};
    for (unsigned a=0;a<32;++a)
        for (unsigned x=0;x<32;++x) {
            slopes[a][x]=power(mul(x,a),16)^mul(x,power(a,2));
            centers[a][x]=power(x^power(a,3),10);
        }
    std::vector<unsigned> dual(N);
    std::vector<int> kernel(N);
    for (unsigned a=0;a<32;++a)
        for (unsigned b=0;b<32;++b)
            for (unsigned w=0;w<32;++w) {
                const unsigned point=frequency(a,b,centers[a][b]^slopes[a][w],w);
                if (kernel[point]++) return 1;
            }
    walsh(kernel);
    for (unsigned p=0;p<N;++p) {
        unsigned mask=0;
        for (unsigned j=0;j<20;++j) mask|=dot(p,1u<<j)<<j;
        dual[p]=mask;
        if (!quadratic(p) && kernel[mask]!=(p==0 ? 32768 : 0)) return 2;
    }
    std::cout<<"exact cone masks "<<N<<" offsets 32768"<<std::endl;
    for (int j=1;j<argc;++j) {
        const unsigned b=std::stoul(argv[j]);
        if (b<2 || b>7) return 3;
        test_width(b,dual,slopes,centers);
    }
}
