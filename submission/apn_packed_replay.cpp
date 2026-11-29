#include <algorithm>
#include <array>
#include <bit>
#include <stdexcept>
#include <string>
#include <string_view>
#include <cstdint>
#include <iostream>
#include <vector>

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

struct Packet {
    std::array<Word,5> limbs{};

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
    const unsigned width,count;
    std::vector<Word> memory;

public:
    PackedTable(unsigned width,unsigned count,unsigned suffix=0)
        :width(width),count(count),memory((Word(count)*width+suffix+63)/64) {}

    void check_suffix(const std::vector<Word>& raw) {
        if (bits()%64 || memory.size()!=bits()/64+raw.size())
            throw std::runtime_error("incorrect suffix boundary");
        const auto start=memory.begin()+bits()/64;
        std::copy(raw.begin(),raw.end(),start);
        if (!std::equal(raw.begin(),raw.end(),start))
            throw std::runtime_error("suffix layout mismatch");
    }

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

    Word bits() const { return Word(count)*width; }
};

template<unsigned Bits>
struct GoldReplay {
    static_assert(Bits==3 || Bits==5);
    static constexpr unsigned G=1u<<Bits, digit_mask=G-1;
    static constexpr unsigned cube_bits=4*Bits, N=1u<<cube_bits;
    static constexpr unsigned selector_size=1u<<(3*Bits);
    static constexpr unsigned polynomial=Bits==5 ? 37 : 11;
    static constexpr unsigned center_degree=Bits==5 ? 10 : 2;
    using Labels=std::array<std::array<unsigned,G>,G>;

    static unsigned mul(unsigned a,unsigned b) {
        unsigned out=0;
        for (;b;b>>=1) {
            if (b&1u) out^=a;
            a<<=1;
            if (a&G) a^=polynomial;
        }
        return out;
    }
    
    static unsigned power(unsigned x,unsigned k) {
        unsigned y=1;
        for (;k;k>>=1) {
            if (k&1u) y=mul(x,y);
            x=mul(x,x);
        }
        return y;
    }
    
    static unsigned trace(unsigned x) {
        unsigned y=0;
        for (unsigned i=0;i<Bits;++i) {
            y^=x;
            x=mul(x,x);
        }
        return y;
    }
    
    static unsigned dot(unsigned a,unsigned b) {
        unsigned value=0;
        for (int j=0;j<4;++j) {
            value^=trace(mul(a&digit_mask,b&digit_mask));
            a>>=Bits;
            b>>=Bits;
        }
        return value;
    }
    
    static unsigned quadratic(unsigned v) {
        return trace(mul(v&digit_mask,(v>>(2*Bits))&digit_mask)^
                     mul((v>>Bits)&digit_mask,v>>(3*Bits)));
    }
    
    static unsigned relative(unsigned v) { return (v>>(2*Bits))|((v&((1u<<(2*Bits))-1))<<(2*Bits)); }
    
    static unsigned cell(unsigned s,unsigned a,unsigned b,unsigned label) {
        return (s<<(3*Bits))|(a<<(2*Bits))|(b<<Bits)|label;
    }
    
    static unsigned frequency(unsigned a,unsigned b,unsigned u,unsigned w) {
        return a|(b<<Bits)|(u<<(2*Bits))|(w<<(3*Bits));
    }
    
    static unsigned width_of(unsigned ring) {
        Packet biggest;
        for (unsigned i=0;i<G;++i) biggest.multiply_add(ring,ring-1);
        return biggest.width();
    }
    
    static void build(PackedTable& table,const std::vector<std::int64_t>& spectrum,
               const Labels& slopes,unsigned ring) {
        for (unsigned s=0;s<G;++s)
            for (unsigned a=0;a<G;++a)
                for (unsigned b=0;b<G;++b)
                    for (unsigned label=0;label<G;++label) {
                        Packet packet;
                        for (unsigned w=G;w-->0;)
                            packet.multiply_add(ring,spectrum[frequency(a,b,label^slopes[a^s][w],w)]);
                        table.store(cell(s,a,b,label),packet);
                    }
    }
    
    static std::int64_t evaluate(const PackedTable& table,const std::vector<std::int64_t>& spectrum,
                 const Labels& slopes,const Labels& centers,unsigned ring,
                 unsigned mask,unsigned target_dual) {
        const unsigned s=mask&digit_mask,t=(mask>>Bits)&digit_mask;
        const unsigned U=(mask>>(2*Bits))&digit_mask,W=mask>>(3*Bits);
        std::int64_t sum=0;
        for (unsigned a=0;a<G;++a)
            for (unsigned b=0;b<G;++b) {
                const unsigned label=U^centers[a^s][b^t]^slopes[a^s][W];
                Packet packet=table.load(cell(s,a,b,label));
                for (unsigned w=0;w<G;++w) {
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
    
    struct Suffix {
        unsigned lead=0;
        std::array<unsigned,2> length{};
        std::array<std::vector<Word>,2> words;
    };

    static void test_width(unsigned b,const std::vector<unsigned>& dual,
                    const Labels& slopes,const Labels& centers,const Suffix* suffix=nullptr) {
        const unsigned ring=(1u<<b)+1,width=width_of(ring);
        std::vector<std::int64_t> data(N),original(N),phased(N);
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
            for (auto& value:*array) value=(value%int(ring)+int(ring))%int(ring);
        PackedTable left(width,N,suffix ? suffix->length[0] : 0);
        PackedTable right(width,N,suffix ? suffix->length[1] : 0);
        build(left,original,slopes,ring);
        build(right,phased,slopes,ring);
        if (suffix) {
            left.check_suffix(suffix->words[0]);
            right.check_suffix(suffix->words[1]);
        }
        for (unsigned s=0;s<G;++s) {
            const unsigned i=suffix ? suffix->lead
                : frequency((17*s+5)%G,(9*s+1)%G,13%G,(21*s+7)%G);
            const unsigned r=(suffix && s==0) ? 0 : frequency(s,(19*s+3)%G,(3*s+8)%G,(11*s+15)%G);
            const auto one=evaluate(left,original,slopes,centers,ring,r,dual[i]);
            const auto two=evaluate(right,phased,slopes,centers,ring,r^relative(i),dual[i]);
            const auto total=one+(quadratic(i) ? -two : two);
            const std::int64_t expected=(dot(r,i) ? -1 : 1)*std::int64_t(2*selector_size)*data[i];
            if ((total-expected)%int(ring)) throw std::runtime_error("recovery failed");
            if (suffix)
                std::cout<<"joint masks "<<r<<' '<<(r^relative(i))<<' '<<i<<'\n';
        }
        std::cout<<"width "<<b<<" packet "<<width<<" addressed recoveries "<<G<<" state "
                 <<left.bits()<<" probes "<<(2*G*G)*width<<" wire "<<(2*G*G)*width+2*cube_bits<<std::endl;
    }
    
    static int run(int argc,char** argv,unsigned first,unsigned minimum,unsigned maximum,bool projected=false) {
        Labels slopes{},centers{};
        for (unsigned a=0;a<G;++a)
            for (unsigned x=0;x<G;++x) {
                slopes[a][x]=power(mul(x,a),G/2)^mul(x,power(a,2));
                centers[a][x]=power(x^power(a,3),center_degree);
            }
        std::vector<unsigned> dual(N);
        std::vector<int> kernel(N);
        for (unsigned a=0;a<G;++a)
            for (unsigned b=0;b<G;++b)
                for (unsigned w=0;w<G;++w) {
                    const unsigned point=frequency(a,b,centers[a][b]^slopes[a][w],w);
                    if (kernel[point]++) return 1;
                }
        walsh(kernel);
        for (unsigned p=0;p<N;++p) {
            unsigned mask=0;
            for (unsigned j=0;j<cube_bits;++j) mask|=dot(p,1u<<j)<<j;
            dual[p]=mask;
            if (!quadratic(p) && kernel[mask]!=(p==0 ? int(selector_size) : 0)) return 2;
        }
        std::cout<<"exact cone masks "<<N<<" offsets "<<selector_size<<std::endl;
        for (unsigned j=first;j<unsigned(argc);++j) {
            const unsigned b=std::stoul(argv[j]);
            if (b<minimum || b>maximum) return 3;
            Suffix suffix;
            if (projected) {
                if (!(std::cin>>suffix.lead) || suffix.lead>=N) return 4;
                for (unsigned role=0;role<2;++role) {
                    auto& length=suffix.length[role];
                    if (!(std::cin>>length) || length>(90u<<20)) return 4;
                    auto& words=suffix.words[role];
                    words.resize((length+63)/64);
                    for (auto& word:words)
                        if (!(std::cin>>word)) return 4;
                    if (length%64 && (words.back()>> (length%64))) return 4;
                }
            }
            test_width(b,dual,slopes,centers,projected ? &suffix : nullptr);
        }
        return 0;
    }

};

int main(int argc,char** argv) {
    if (argc>=2 && std::string_view(argv[1])=="--small")
        return GoldReplay<3>::run(argc,argv,2,1,13);
    if (argc>=2 && std::string_view(argv[1])=="--width8")
        return GoldReplay<5>::run(argc,argv,2,8,8,true);
    if (argc>=2 && std::string_view(argv[1])=="--projected")
        return GoldReplay<5>::run(argc,argv,2,2,7,true);
    return GoldReplay<5>::run(argc,argv,1,2,7);
}
