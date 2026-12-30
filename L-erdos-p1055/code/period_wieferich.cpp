// Finite prime test for the order obstruction. No probable-prime test.
#include <cstdint>
#include <cstdio>
#include <vector>
using U = std::uint64_t;
U power(U a, U n, U m) {
    U v=1;
    while (n) {
        if (n&1) v=(__uint128_t(v)*a)%m;
        a=(__uint128_t(a)*a)%m;
        n>>=1;
    }
    return v;
}
int main() {
    constexpr U N=100000000;
    std::vector<bool> composite(N+1);
    U tested=0, found=0;
    for (U p=3; p<=N; p+=2) {
        if (composite[p]) continue;
        ++tested;
        for (U i=p*p;i<=N;i+=2*p) composite[i]=true;
        if (power(2,p-1,p*p)!=1) continue;
        ++found;
        std::printf("p=%llu\n",(unsigned long long)p);
        if (p!=1093 && p!=3511) return 1;
        if (power(2,p-1,p*p*p)==1) return 2;
    }
    std::printf("odd primes tested=%llu hits=%llu\n",(unsigned long long)tested,(unsigned long long)found);
    return found==2?0:3;
}
