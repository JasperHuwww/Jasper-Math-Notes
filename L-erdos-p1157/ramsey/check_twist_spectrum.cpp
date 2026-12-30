// Check the constructions in balanced-twists.md at n=1024.
// Counts on the initial signs use the line identity and the quotient parity.
// The count change on flipping a cell is obtained directly from its squares.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>

constexpr int n=1024, h=n/8, l=h/8, Q=3*n/16, top=h*l*l/4;
using Gauge=std::array<int,n>;
using Places=std::array<int,8>;
static int L[8][8], table[n][n];
static std::set<int> hits;
static long long boards, changed_squares, direct;
static int sign(int f) {return 1-2*(f&1);}

void construct(int goal, bool full_at_eight=false) {
    Places a{},c{};
    bool large=goal>=4*h;
    if (large) {
        int K=goal/h-2;
        a[0]=1;
        bool found=false;
        for(int i=0;i<=l && !found;++i)for(int j=0;j<=l && !found;++j)
        for(int k=0;k<=l && !found;++k)for(int m=0;m<=l && !found;++m)
            if (i*i+j*j+k*k+m*m==K-1) {
                a[2]=i; a[3]=j; a[4]=k; a[5]=m;
                found=true;
            }
        assert(found);
    } else if (full_at_eight) {
        assert(goal==8);
        a[0]=1;
    } else if (goal>=12) {
        a[0]=1;
    }
    int rest=goal;
    for(int z:a) rest-=8*z+int(large)*h*z*z;
    assert(rest>=0 && rest%4==0);
    for(int i=0;i<8;i++){
        c[i]=std::min(l-a[i],rest/4);
        rest-=4*c[i];
    }
    assert(rest==0);
    Gauge A{},B{},C{}, row{},col{},lab{};
    for(int x=0;x<n;x++){
        int v=x/h, s=x%h, p=s&1, q=(s>>1)&1, r=(s>>2)&1, t=s>>3;
        A[x]=sign(p+q+r);
        B[x]=sign(p);
        if(t<a[v]) B[x]=sign(q*r);
        else if(t<a[v]+c[v] && !q) B[x]=1;
        C[x]=sign(p+r);
        if(v==0 && t==0) C[x]=sign(q*r);
        if(v==1 && large) C[x]=sign(r);
    }
    for(int x=0;x<n;++x)for(int y=0;y<n;++y){
        int f=L[x/h][y/h]*A[x]*B[y]*C[x^y];
        table[x][y]=f;
        row[x]+=f; col[y]+=f; lab[x^y]+=f;
    }
    int energy=0;
    for(int x=0;x<n;++x) {
        assert(col[x]==0 && lab[x]==0);
        energy+=row[x]*row[x];
    }
    assert(energy==16*goal);
    hits.insert(energy/16);
    ++boards;
    // At a few boards compute the raw monochromatic count independently.
    if(goal==0 || goal==4*h+4 || goal==top) {
        long long count=0;
        for(int d=1;d<n;d++)for(int x=0;x<n;x++) if(x<(x^d))
        for(int y=0;y<n;y++) if(y<(y^d)) {
            int z=table[x][y];
            count+=int(z==table[x^d][y] && z==table[x][y^d] && z==table[x^d][y^d]);
            ++direct;
        }
        assert(count==1LL*n*n*(n-32)/128+goal);
    }
    for(int w : {0,4,8}) {
        int x=0;
        while(x<n && std::abs(row[x])!=w) ++x;
        if(x==n) continue;
        for(int wanted : {-1,1}){
            int y=0;
            while(y<n && table[x][y]!=wanted) ++y;
            assert(y<n);
            int gain=0;
            for(int d=1;d<n;++d){
                int f=table[x^d][y];
                if(f==table[x][y^d] && f==table[x^d][y^d])
                    gain+=(f==table[x][y] ? -1 : 1);
                ++changed_squares;
            }
            assert(gain==Q+1-table[x][y]*row[x]/4);
            hits.insert(goal+gain);
        }
    }
}

int main(){
    for(int x=0;x<8;x++)for(int y=0;y<8;y++){
        int t=0;
        for(int i=0;i<3;i++)if(x>>i&1){
            for(int j=i;j<3;j++) t+=y>>j&1;
            t+=((y>>((i+1)%3))&1)*((y>>((i+2)%3))&1);
        }
        L[x][y]=sign(t);
    }
    for(int x=0;x<8;x++)for(int y=0;y<8;y++)for(int d=0;d<8;d++)
        assert(L[x][y]*L[x^d][y]*L[x][y^d]*L[x^d][y^d]==(d?-1:1));
    for(int d=0;d<=top;d+=4)construct(d);
    construct(8,true);
    int covered=0;
    for(int d=0;d<=top;d++){
        bool pred=(d<=Q && d%4==0) || d==Q+1 || d>=Q+4;
        assert(pred==bool(hits.count(d)));
        covered+=pred;
    }
    std::cout<<"n="<<n<<" Q="<<Q<<" upper="<<top<<" covered="<<covered
             <<" boards="<<boards<<" cells="<<boards*n*n
             <<" incident squares="<<changed_squares<<" raw squares="<<direct<<"\n";
}

