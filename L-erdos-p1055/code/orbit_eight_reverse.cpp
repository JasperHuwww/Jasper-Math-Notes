// Independent upward search. A prime p>3 rejects seed residue C/D,
// where the current term is D*b-C. Update the forbidden seed residue
// by adding the reciprocal of the new product modulo the primorial.
#include <cstdint>
#include <array>
#include <bitset>
#include <iostream>
using U = std::uint64_t;
constexpr int length=220;
constexpr U primes[]={5,7,11,13,17,19,23,29,31,37,41,43};
constexpr U modulus=5ULL*7*11*13*17*19*23*29*31*37*41*43;
using Masks=std::array<U,12>;
U nodes=0,passed=0,all=0;
int up[length];
std::bitset<length> bits,allbits;

bool extended(){
    for(int p=47;p<=length+1;++p){
        bool prime=true;
        for(int k=2;k*k<=p;++k) if(p%k==0) prime=false;
        if(!prime)continue;
        bool hit[length+1]={}; hit[0]=true;
        int offset=1,n=1,mult=1;
        for(int i=length-1;i>=0;--i){
            if(!hit[offset]){hit[offset]=true;if(++n==p)return false;}
            mult=mult*up[i]%p;
            offset=(offset+mult)%p;
        }
    }
    return true;
}
template<U a> inline U inverse_step(U x){
    // For a=2,4,6,8 every unit is its own inverse.
    U k=((a-x%a)*(modulus%a))%a;
    return (x+k*modulus)/a;
}
void dfs(int i,int r,U inv,U y,const Masks &m);
template<U a,int next> void add(int i,U inv,U y,const Masks &m){
    inv=inverse_step<a>(inv);
    y+=inv;if(y>=modulus)y-=modulus;
    Masks t;
    for(int j=0;j<12;++j){
        U p=primes[j];
        t[j]=m[j]|(U(1)<<(y%p));
        if(t[j]+1==(U(1)<<p))return;
    }
    up[i]=a;
    dfs(i+1,next,inv,y,t);
}
void dfs(int i,int r,U inv,U y,const Masks &m){
    ++nodes;
    if(i==length){
        ++passed;
        for(int j=0;j<length;++j)if(up[j]!=2)bits.set(j);
        if(extended()){
            ++all;
            for(int j=0;j<length;++j)if(up[j]!=2)allbits.set(j);
        }
        return;
    }
    if(r==1){
        add<2,1>(i,inv,y,m);
        add<8,1>(i,inv,y,m);
    }else add<4,1>(i,inv,y,m);
    add<6,2>(i,inv,y,m);
}
int main(){
    Masks m;m.fill(1);
    for(int r:{1,2})dfs(0,r,1,0,m);
    // bitset prints highest index first, i.e. descending chain order.
    std::cout<<nodes<<"\n"<<passed<<" "<<bits<<"\n"<<all<<" "<<allbits<<"\n";
}
