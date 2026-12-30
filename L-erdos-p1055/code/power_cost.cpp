#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>

// A potential on the units modulo 7*11*13*17*19*29.
// A block, read upward, has a 32 followed by 0 to 27 doublings.
int main(){
    constexpr int R=7*11*13*17*19*29;
    std::vector<unsigned char> ok(R);
    std::vector<int> F(R);
    for(int i=1;i<R;i++)ok[i]=std::gcd(i,R)==1;
    for(int round=0;round<=100;round++){
        int changed=0,edges=0;
        for(int x=1;x<R;++x)if(ok[x]){
            int y=(32*x-1)%R;
            for(int l=0;l<=27&&ok[y];l++) {
                ++edges;
                int v=F[x]+2*l-5;
                if(v>F[y]){
                    if(v>10000)return 2;
                    F[y]=v;++changed;
                }
                y=2*y-1;
                if(y>=R)y-=R;
            }
        }
        int hi=*std::max_element(F.begin(),F.end());
        if(!changed){
            printf("R=%d edges=%d rounds=%d maximum=%d\n",R,edges,round+1,hi);
            if(hi>70 || edges!=8216611)return 4;
            // Independent enumeration from the other endpoint.
            // Undo l twos with x -> (x+1)/2, then undo the 32.
            int back=0;
            // t+1 can equal R. Its half in the residue ring is zero.
            auto half=[](int v){return ((v+(v%2)*R)/2)%R;};
            if(half(R)!=0 || half(R-1)!=(R-1)/2)return 6;
            for(int y=1;y<R;++y)if(ok[y]){
                int t=y;
                for(int l=0;l<=27&&ok.at(t);++l){
                    int x=t+1;
                    for(int i=0;i<5;++i)x=half(x);
                    if(ok.at(x)){
                        ++back;
                        if(F.at(y)+5<F.at(x)+2*l)return 5;
                    }
                    t=half(t+1);
                }
            }
            printf("reverse=%d\n",back);
            return back!=edges;
        }
        if(round%10==0)printf("round=%d maximum=%d changes=%d\n",round+1,hi,changed);
        if(hi>120)break;
    }
    puts("incomplete");
    return 3;
}
