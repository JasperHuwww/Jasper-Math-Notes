// Short fixed-seed search for finite quotient examples. Check witnesses separately.
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <random>
using Data=std::array<int,128>;
int n;
Data f,a;
int score(int x,int y) {
    if(a[x]!=a[y])return 0;
    int b=f[x]^f[y]^f[x^y];
    int c=a[x];
    int desired=(b&4)?(c==0?0:1+c%3):c;
    return (b&3)==desired ? 3:5;
}
int price() {
    int w=0;
    for(int x=0;x<n;x++)for(int y=0;y<n;y++)w+=score(x,y);
    return w;
}
int affected(int i) {
    int v=0;
    for(int j=0;j<n;j++){
        v+=2*score(i,j);
        if(i && j && i!=j)v+=score(j,i^j);
    }
    return v-score(i,i);
}
int main(){
    std::mt19937 rng(1157);
    for(int N:{16,32,64}){
        n=N;
        for(int symbols:{4,8}) {
            Data bestf{},besta{};
            int best=5*n*n+1;
            for(int run=0;run<32;run++) {
                for(int x=0;x<n;x++) {
                    a[x]=rng()%4;
                    f[x]=x?rng()%symbols:0;
                }
                int w=price();
                for(int step=0;step<500*n;step++){
                    int i=rng()%n,opt=rng()%5;
                    int old=affected(i),u=a[i],v=f[i];
                    if(opt!=0)a[i]=rng()%4;
                    if(i && opt!=1)f[i]=rng()%symbols;
                    int delta=affected(i)-old;
                    double temp=n*.3*std::exp(-7.0*step/(500*n));
                    if(delta<=0||std::generate_canonical<double,32>(rng)<std::exp(-delta/temp)){
                        w+=delta;
                        if(w<best) {
                            best=w;bestf=f;besta=a;
                        }
                    } else {a[i]=u;f[i]=v;}
                }
                assert(w==price());
            }
            f=bestf;a=besta;
            assert(best==price());
            std::printf("n %d symbols %d price %d/%d = %.8f\n",n,symbols,best,n*n,double(best)/(n*n));
            for(auto u:{a,f}){
                for(int j=0;j<n;j++)std::printf("%d",u[j]);
                std::puts("");
            }
        }
    }
}
