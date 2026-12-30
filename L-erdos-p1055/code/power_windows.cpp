// Exhaustive tests of binary alphabets of multipliers, by exponent.
#include <cstdint>
#include <iostream>
#include <vector>
#include <cstdlib>
using U=std::uint64_t;
constexpr U ps[]={7,11,13,17,19,23,29,31,37,41,43,47,53};
constexpr int N=sizeof(ps)/sizeof(*ps);
constexpr U R=1086305282573001491ULL;
constexpr int MAX=512;
constexpr int k1=3,k2=7,len=172;
std::vector<U> ds;
U nodes,full,passed;
int word[MAX];
U masks[MAX+1][N];
template<int i> bool update(int j,U c) {
    constexpr U p=ps[i];
    U m=masks[j][i]|(U(1)<<(c%p));
    if (m+1==(U(1)<<p)) return false;
    masks[j+1][i]=m;
    if constexpr(i==N-1) return true;
    else return update<i+1>(j,c);
}
std::vector<int> extra;
bool finish() {
    // At a prime q larger than the mask primes, test every starting
    // residue at the small end by the reverse recurrence.
    for (int q:extra) {
        bool any=false;
        for(int b=1;b<q&&!any;++b){
            int x=b;
            for(int i=len-1;i>=0&&x;--i) x=((x<<word[i])-1)%q;
            any=(x!=0);
        }
        if(!any) return false;
    }
    return true;
}
void visit(int i,int e,U c){
    ++nodes;
    if(i==len) {
        ++full;
        if(finish()) {
            ++passed;
            if(passed>10000) {std::cerr<<"too many survivors\n";std::exit(2);}
            for(int j=0;j<len;++j)std::cout<<word[j];
            std::cout<<"\n";
        }
        return;
    }
    c+=ds[e];if(c>=R)c-=R;
    if(!update<0>(i,c)) return;
    word[i]=k1;
    visit(i+1,e+k1,c);
    word[i]=k2;
    visit(i+1,e+k2,c);
}
int main(){
    U prod=1;
    for(int i=0;i<N;++i){prod*=ps[i];masks[0][i]=1;}
    if(prod!=R)return 1;
    ds.push_back(1);
    for(int j=1;j<=len*k2;++j)ds.push_back((2*ds.back())%R);
    for(int q=54;q<=len+1;++q) {
        bool good=true;
        for(int d=2;d*d<=q;++d)if(q%d==0)good=false;
        if(good)extra.push_back(q);
    }
    visit(0,0,0);
    std::cout<<"# "<<nodes<<" "<<full<<" "<<passed<<"\n";
}
