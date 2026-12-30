// Enumerate primitive ratio periods whose product D is at most 8^t.
// Output candidates to be checked by the separate finite-field test.
// Usage: period_scan t first_j last_j, inclusive, D = j * 2^t.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using U = unsigned long long;
using std::gcd;

U inverse2power(U p2, int t) {
    U n = 1;
    for (int i=0; i<t; ++i) n = (n + (n%2)*p2)/2;
    return n;
}
void cycles(int t, U D, U e) {
    // At a minimum numerator c, walk down the chain. Each coefficient
    // must absorb the entire part of c+e supported on primes dividing D.
    U a[16];
    for (U c=1; c<e; c+=2) {
        if (gcd(c,e)!=1 || gcd(c,D)!=1) continue;
        U x=c, left=D;
        int i=0;
        for (; i<t; ++i) {
            U y=x+e, g;
            while ((g=gcd(y,D))>1) y/=g;
            if (y<c || (y==c && i+1<t)) break;
            a[i]=(x+e)/y;
            if (left%a[i]) break;
            left/=a[i];
            x=y;
        }
        if (i==t && x==c && left==1) {
            std::cout << D << ' ' << e << ' ' << c;
            for (int k=0; k<t; ++k) std::cout << ' ' << a[k];
            std::cout << '\n';
        }
    }
}
int main(int argc, char **argv) {
    if (argc!=4) return 2;
    int t=std::atoi(argv[1]);
    U lo=std::strtoull(argv[2],nullptr,10), hi=std::strtoull(argv[3],nullptr,10);
    if (t<2 || t>15 || lo<1 || hi<lo || hi>(1ULL<<(2*t)) || hi-lo>=1048576) return 2;
    const U q=1ULL<<t;
    std::vector<U> emax(hi-lo+1,1);
    // e must divide (D-1) / rad(D-1). Sieve by odd prime squares.
    std::vector<bool> composite((1ULL<<((3*t+1)/2))+1,false);
    for (U p=3; p*p<=q*hi; p+=2) {
        if (composite[p]) continue;
        for (U j=p*p;j<composite.size();j+=2*p) composite[j]=true;
        U p2=p*p, j=inverse2power(p2,t);
        if (j<lo) j+=((lo-j+p2-1)/p2)*p2;
        for (; j<=hi;j+=p2) {
            U k=(q*j-1)/p2;
            emax[j-lo]*=p;
            while (k%p==0) {emax[j-lo]*=p;k/=p;}
        }
    }
    for (U j=lo; j<=hi; ++j) {
        U b=emax[j-lo];
        if (b==1) continue;
        for (U d=1;d*d<=b;d+=2) if (b%d==0) {
            if (d>1) cycles(t,q*j,d);
            if (b/d!=d) cycles(t,q*j,b/d);
        }
    }
    return 0;
}
