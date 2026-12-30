// Descending small-ratio sieve. Preimage condition mod 3 and exact
// exclusion of residues modulo 5,...,43 via the affine prefix offsets.
// Output is authoritative only when the program exits successfully.
#include <array>
#include <bitset>
#include <iostream>
#include <string>
#include <cstdint>
using U = std::uint64_t;
constexpr int MAX=384;
constexpr U ps[]={5,7,11,13,17,19,23,29,31,37,41,43};
constexpr int N=sizeof(ps)/sizeof(*ps);
using Masks=std::array<U,N>;
using Word=std::bitset<MAX>;
U counts[MAX+1], nodes=0, cap;
Word non2[MAX+1];
int depth, width;
U period=1;
int letters[MAX];
U complete=0;
Word fullbits;

// For the last layer, check remaining primes by directly propagating all
// possible terminal residues upward. This does not use prefix offsets.
bool check_extra() {
    for (int p=int(ps[width-1])+1;p<=depth+1;++p) {
        bool prime=true;
        for(int k=2;k*k<=p;++k) if(p%k==0) prime=false;
        if(!prime) continue;
        bool found=false;
        for(int b=1;b<p && !found;++b){
            int x=b;
            for(int j=depth-1;j>=0 && x!=0;--j) x=(letters[j]*x-1)%p;
            found=(x!=0);
        }
        if(!found) return false;
    }
    return true;
}

void visit(int i,int r,U d,U c,const Masks& mask,Word bits) {
    if (++nodes>cap) {std::cerr<<"incomplete search\n"; std::exit(2);}
    ++counts[i];
    non2[i]|=bits;
    if (i==depth) {
        if(check_extra()){
            ++complete;
            fullbits|=bits;
            if(depth==220)std::cerr<<letters[0]<<letters[1]<<" .. "
                <<letters[218]<<letters[219]<<" terminal mod 3 = "<<r<<"\n";
        }
        return;
    }
    c+=d;
    if(c>=period)c-=period;
    Masks m{};
    for(int k=0;k<width;++k){
        U p=ps[k];
        m[k]=mask[k]|(U(1)<<(c%p));
        if(m[k]==(U(1)<<p)-1)return;
    }
    if(r==1){
        letters[i]=2;
        visit(i+1,1,d*2%period,c,m,bits);
        bits.set(i);
        letters[i]=4;
        visit(i+1,2,d*4%period,c,m,bits);
        letters[i]=8;
        visit(i+1,1,d*8%period,c,m,bits);
    }else{
        bits.set(i);
        letters[i]=6;
        visit(i+1,1,d*6%period,c,m,bits);
        visit(i+1,2,d*6%period,c,m,bits);
    }
}
int main(int argc,char** argv){
    if(argc!=4)return 1;
    depth=std::stoi(argv[1]); width=std::stoi(argv[2]); cap=std::stoull(argv[3]);
    if(depth>MAX||depth<1||width<1||width>N)return 1;
    for(int k=0;k<width;++k) period*=ps[k];
    Masks mask;mask.fill(1);
    for(int r:{1,2}) visit(0,r,1,0,mask,{});
    std::cout<<"visited "<<nodes<<" states, primes through "<<ps[width-1]<<"\n";
    for(int i=1;i<=depth;++i){
        std::string v=non2[i].to_string().substr(MAX-i);
        std::cout<<i<<" "<<counts[i]<<" "<<std::string(v.rbegin(),v.rend())<<"\n";
    }
    std::string v=fullbits.to_string().substr(MAX-depth);
    std::cout<<"extra "<<complete<<" "<<std::string(v.rbegin(),v.rend())<<"\n";
}
