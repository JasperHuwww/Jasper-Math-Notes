// Worst designation under ordinary pair cuts. Test a common point law.
// Code for one letter is a+4f+16b+32s, where b selects the second matrix.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
constexpr int nmax=32;
int C[64][64][64],X[64][64][64],size,alphabet;
using Law=std::vector<int>;
void init(int mode){
    alphabet=mode==0?64:32;
    int change[4]={0,1,3,2};
    if(mode==1){change[1]=2;change[2]=3;change[3]=1;}
    for(int x=0;x<alphabet;++x)for(int y=0;y<alphabet;++y)for(int z=0;z<alphabet;++z){
        int a=x&3,b=y&3,c=z&3,r=x^y^z;
        int o=(r>>2)&3;
        if(r&16)o=change[o];
        auto weight=[&](int i){return (i==o?3:-1)*(((x^y)&32)&&i>=2?-1:1);};
        auto pair=[&](int i,int j){return i==j?(o==i?3:5):0;};
        C[x][y][z]=9+pair(a,b)+pair(a,c)+pair(b,c);
        X[x][y][z]=weight(a)+weight(b)+weight(c)+(a==b?weight(a):0);
    }
}
int exact(const Law& l){
    int sum=0;
    for(int i=0;i<size;++i)for(int j=0;j<=i;++j){
        int x=l[i],y=l[j],v[nmax],base=0;
        for(int k=0;k<size;++k){
            int z=l[k];
            base+=C[x][y][z];
            v[k]=X[x][y][z];
        }
        std::sort(v,v+size);
        for(int k=0;k<size/2;++k)base+=v[k]-v[size-1-k];
        sum+=(i==j?1:2)*base;
    }
    return sum;
}
void print(int mode,int run,int val,const Law& l){
    printf("%d %d %d %d %.12f",mode,size,run,val,1.*val/(324*size*size*size));
    for(int x:l)printf(" %d",x);
    printf("\n");
    fflush(stdout);
}
int main(int argc,char**argv){
    if(argc!=6)return 1;
    size=std::atoi(argv[1]);
    int mode=std::atoi(argv[2]),first=std::atoi(argv[3]),last=std::atoi(argv[4]),steps=std::atoi(argv[5]);
    assert(2<=size&&size<=nmax&&size%2==0&&(mode==0||mode==1)&&steps>0);
    init(mode);
    Law orig={0,9,34,47};
    if(mode==0&&size==4){
        assert(exact(orig)==584);
        int best=10000;
        Law w(4),bw;
        for(int x=0;x<64;x+=4)for(int y=1;y<64;y+=4)
        for(int z=2;z<64;z+=4)for(int t=3;t<64;t+=4){
            w={x,y,z,t};
            int v=exact(w);
            if(v<best){best=v;bw=w;}
        }
        print(mode,-1,best,bw);
    }
    for(int run=first;run<last;run++){
        std::seed_seq seq{11571303,mode,size,run,steps};
        std::mt19937 rng(seq);
        Law l(size);
        for(int i=0;i<size;i++)l[i]=(run%5||mode==1)?rng()%alphabet:orig[i%4];
        int v=exact(l),best=v;
        Law opt=l;
        for(int step=0;step<steps;++step){
            double temp=.56*size*size*std::exp(-5.*step/steps);
            int i=rng()%size,old=l[i];
            l[i]=rng()%alphabet;
            int value=exact(l);
            if(value<=v||std::generate_canonical<double,30>(rng)<std::exp((v-value)/temp)){
                v=value;
                if(v<best){best=v;opt=l;}
            }else l[i]=old;
        }
        print(mode,run,best,opt);
    }
}
