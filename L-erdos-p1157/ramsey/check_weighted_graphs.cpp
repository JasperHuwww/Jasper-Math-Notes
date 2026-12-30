// Exact small Cayley-graph test of the weighted two-pivot conjecture.
// Usage: check_weighted_graphs [upper cyclic order, 4..30].
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using Mask = std::uint64_t;
struct Term {int a,b,c; Mask x,t;};
int n,blocks,den;
Mask forbidden[32],fibre[32];
std::vector<Term> choices;
long long visits=0, graphs=0, systems=0, violations=0, partial=0;
int maxa, size;
long long ties=0, inter=0;
double closest=0;
void enumerate(Mask x,Mask available,Mask t) {
    ++visits;
    int a=0,b=0,c=0;
    for(int i=0;i<blocks;++i) {
        int u=__builtin_popcountll(x & fibre[i]),v=__builtin_popcountll(t & fibre[i]);
        a+=u*u; b+=u*v; c+=v*v;
    }
    maxa=std::max(maxa,a);
    size=std::max(size,__builtin_popcountll(x));
    if(b) choices.push_back({a,b,c,x,t});
    while(available) {
        int j=__builtin_ctzll(available);
        Mask w=Mask(1)<<j;
        available^=w;
        enumerate(x|w,available & ~forbidden[j],t & ~forbidden[j]);
    }
}
void test(Mask steps) {
    ++systems;
    den=n*(n/blocks);
    for(int i=0;i<blocks;++i) {
        fibre[i]=0;
        for(int j=i;j<n;j+=blocks) fibre[i]|=Mask(1)<<j;
    }
    choices.clear(); maxa=size=0;
    Mask start=((Mask(1)<<n)-1) & ~forbidden[0];
    enumerate(1,start,start);
    for(auto r:choices) {
        ++partial;
        long long rem=(long long)maxa*(den-r.c)-(long long)den*r.a;
        long long lhs=4LL*r.b*r.b*maxa*den;
        double z=std::sqrt((double)maxa/den);
        double value=(r.a+2*z*r.b+z*z*r.c)/maxa;
        closest=std::max(closest,value);
        if(rem>=0 && rem*rem==lhs) {
            ++ties;
            if(size*size*den < maxa*n*n && maxa*n < size*den && inter++ < 3)
                std::cout<<"interior tie "<<n<<" "<<blocks<<" "<<steps<<" "<<r.x<<" "<<r.t
                         <<" "<<size<<" "<<maxa<<" "<<den<<"\n";
        }
        if(rem<0 || rem*rem<lhs) {
            if(violations++ < 10)
                std::cout<<"violation n="<<n<<" classes="<<blocks<<" steps="<<steps
                         <<" X="<<r.x<<" T="<<r.t<<" L="<<maxa<<"/"<<den
                         <<" alpha="<<size<<" A,B,C="<<r.a<<","<<r.b<<","<<r.c
                         <<" ratio="<<value<<"\n";
        }
    }
}
int main(int argc,char**argv){
    int limit=argc>=2 ? std::atoi(argv[1]):22;
    assert(4<=limit && limit<=30);
    for(n=4;n<=limit;++n) {
        std::vector<int> divisors;
        for(int d=2;d<n;d++) if(n%d==0) divisors.push_back(d);
        if(divisors.empty()) continue;
        for(Mask code=1;code<(Mask(1)<<(n/2));code++) {
            ++graphs;
            Mask steps=0;
            for(int j=1;j<=n/2;j++) if(code & (Mask(1)<<(j-1)))
                steps|=(Mask(1)<<j)|(Mask(1)<<(n-j));
            for(int i=0;i<n;++i)
                forbidden[i]=(((steps|1)<<i)|((steps|1)>>(n-i)))&((Mask(1)<<n)-1);
            for(int d:divisors) {blocks=d;test(steps);}
        }
    }
    std::cout<<"orders up to "<<limit<<", graphs "<<graphs<<", fibre systems "<<systems
             <<", rooted independent sets "<<visits<<", mixed cases "<<partial
             <<", ties "<<ties<<", interior ties "<<inter<<", violations "<<violations<<", largest mixed ratio "<<closest<<"\n";
}
