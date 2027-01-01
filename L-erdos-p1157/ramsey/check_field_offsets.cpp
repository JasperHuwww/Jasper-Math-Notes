// Finite certificate for field-offsets.md. C++17, with assertions enabled.
// Represent F4 by two bits with u^2=u+1. A point is a binary mask.
#include <algorithm>
#include <array>
#include <cassert>
#include <climits>
#include <cstdio>
#include <vector>
#ifdef NDEBUG
#error Run the checker with assertions enabled.
#endif

using Values = std::array<int,16>;
using Chart = std::array<int,4>;
int Q(int i) {
    return (i&1)*((i>>1)&1) ^ ((i>>2)&1)*((i>>3)&1);
}
int polar(int i,int j) { return Q(i)^Q(j)^Q(i^j); }
int mul(int a,int b) {
    int w=((a&1)?b:0)^((a&2)?(2*b):0);
    return w^((w&4)?7:0);
}
Chart decode(int x) { return {x&3,(x>>2)&3,(x>>4)&3,(x>>6)&3}; }
int encode(Chart a) { return a[0]+4*a[1]+16*a[2]+64*a[3]; }

// The values of the affine normal function at 0,1,2,4.
int normal(int u,Chart a) {
    int y=a[0];
    for(int t=0;t<3;t++) if((u>>t)&1) y^=a[0]^a[t+1];
    return y;
}
int chart(const std::vector<int>& U,const Values& f) {
    Chart C{};
    for(int k=0;k<4;k++) {
        int u=k?(1<<(k-1)):0;
        for(int i=1;i<8;i++) if(!__builtin_parity(i&u)) C[k]^=f[U[i]];
    }
    return encode(C);
}

struct Score { int cost=0,price=0; bool joint=false; };
Score assess(int a,int b) {
    auto f=decode(a),g=decode(b);
    Score s;
    for(int c=0;c<4;c++) {
        Chart u{};
        for(int i=0;i<4;i++) u[i]=f[i]^mul(c,g[i]);
        int k=0,z=0;
        for(int i=1;i<8;i++) {
            int v=normal(i,u);
            k+=v==0;z+=v==u[0];
        }
        s.joint|=k==7;
        if(z==7) {assert(k==0||k==7);s.cost+=k?0:15;}
        else if(z==3) {assert(k==0||k==3||k==4);s.cost+=k==0?11:(k==3?8:6);}
        else {assert(z==1&&(k==1||k==2));s.cost+=k==1?9:8;}
    }
    s.cost-=33;
    if(!s.joint) s.price=s.cost==0?3:(s.cost==7?7:4);
    return s;
}

// Normalize a scalar function on the four standard generators.
Values scalar(int r) {
    Values a{};
    for(int i=1;i<16;i++) if(i&(i-1)) {a[i]=r&1;r>>=1;}
    assert(!r);
    return a;
}
int psi[16384],idx[2048][15],delta[2048];
std::array<std::vector<int>,15> planes;
void prepare() {
    std::fill(psi,psi+16384,INT_MAX);
    for(int j=0;j<15;j++) {
        auto& u=planes[j];u.push_back(0);
        for(int t=1;t<16;t++)
            if(!__builtin_parity(t&(j+1)) && std::find(u.begin(),u.end(),t)==u.end()) {
                int n=u.size();
                for(int i=0;i<n;i++)u.push_back(u[i]^t);
            }
        assert(u.size()==8);
    }
    for(int s=0;s<2048;s++) {
        Values v=scalar(s);
        for(int i=1;i<8;i++)delta[s]|=(v[i]^v[8+i]^v[8])<<(2*i-2);
        for(int j=0;j<15;j++)idx[s][j]=chart(planes[j],v);
    }
}

// Use the first r bits as projection, r=2,3,4. The normal j+1
// has no kernel coordinate exactly when the plane image has rank r-1.
void test(int r,int isotropic=0) {
    Values g{};
    for(int i=1;i<16;i++) {
        int x=i&((1<<r)-1);
        g[i]=!x?2:(1+2*(isotropic?0:Q(x)));
    }
    Score tbl[15][256];
    for(int j=0;j<15;j++) for(int k=0;k<256;k++)
        tbl[j][k]=assess(k,chart(planes[j],g));
    int best=INT_MAX,zeros=0,allJoint=0;
    for(int s=0;s<2048;s++)for(int t=0;t<2048;t++) {
        int loss=0,cost2=0,cost3=0,price=0,joint=0;
        for(int j=0;j<15;j++) {
            Score v=tbl[j][idx[s][j]+2*idx[t][j]];
            int k=r-((j+1)<(1<<r));
            joint+=v.joint;
            if(k==1) {
                assert(v.cost==0||v.cost==3||v.cost==12);
                loss+=12-v.cost;
            } else if(k==2) {
                assert(v.cost==0||v.cost==1||v.cost==2||v.cost==7);
                cost2+=v.cost;
                price+=v.price;
            } else {
                assert(k==3);
                cost3+=v.cost;
            }
        }
        if(r==2) {
            assert(loss<=price);
            best=std::min(best,price-loss);
            zeros+=!cost2 && loss==36;
        } else {
            if(cost2+cost3==0) {assert(joint==15);zeros++;}
            if(joint==15)allJoint++;
            if(r==3) {
                int w=delta[s]+2*delta[t];
                int residual=5*(2*cost2+3*cost3)-3*price;
                psi[w]=std::min(psi[w],residual);
                best=std::min(best,residual);
            }
        }
    }
    if(r>2)assert(zeros==4 && allJoint==4);
    std::printf("rank %d isotropic %d cases 4194304 zero tests %d minimum %d\n",
                r,isotropic,zeros,r==4?0:best);
}

// An arbitrary labeling of the 15 nonzero points. If any restriction
// has negative price balance, move it symplectically to <1,2,4>.
void section(int expectedNeg=192,int expectedBest=52) {
    int embed[16][8]={};
    for(int h=1;h<=15;h++) {
        int i=1,j=1;
        while(i<16 && (h==i||polar(h,i)))i++;
        while(j<16 && (polar(h,j)||!polar(i,j)))j++;
        assert(i<16&&j<16);
        for(int k=1;k<8;k++)embed[h][k]=((k&1)?i:0)^((k&2)?j:0)^((k&4)?h:0);
    }
    for(int k=1;k<8;k++)assert(embed[4][k]==k);
    int neg=0,all=0,best=INT_MAX;
    for(int p:psi) {assert(p!=INT_MAX);neg+=p<0;}
    for(int b=0;b<16384;b++)if(psi[b]<0) {
        Values v{};
        for(int i=1;i<8;i++) v[i]=(b>>(2*i-2))&3;
        for(int z=0;z<65536;z++) {
            for(int i=8;i<16;i++) v[i]=(z>>(2*i-16))&3;
            int sum=0;
            for(int h=1;h<=15;h++) {
                int w=0;
                for(int k=1;k<=7;k++)w|=v[embed[h][k]]<<(2*k-2);
                sum+=psi[w];
            }
            all++;
            best=std::min(best,sum);
            assert(sum>0);
        }
    }
    std::printf("negative Fano assignments %d tested sections %d minimum %d\n",neg,all,best);
    assert(neg==expectedNeg && all==65536*neg && best==expectedBest);
}
#ifndef PALETTE_OFFSET_UTILITIES
int main() {
    prepare();
    test(2);test(2,1);test(3);test(4);
    section();
}
#endif
