// Deterministically seeded quotient search. One independent restart per output row.
// A trial run and its range can be repeated from the integer arguments alone.
// The objective is on ordered pairs including the diagonal.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <array>
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
#include <string>
constexpr int limit=256;
using State=std::array<int,limit>;
int n,bits,change[4];
int owner(int z){return (z&4) ? change[z&3] : (z&3);}
int exact(const State& a,const State& f){
    int cost=0;
    for(int x=0;x<n;x++)for(int y=0;y<n;y++)if(a[x]==a[y])
        cost+=owner(f[x]^f[y]^f[x^y])==a[x]?3:5;
    return cost;
}
int main(int argc,char**argv){
    if(argc!=6)return 1;
    n=std::atoi(argv[1]);int mode=std::atoi(argv[2]);
    int first=std::atoi(argv[3]),last=std::atoi(argv[4]),sweeps=std::atoi(argv[5]);
    assert(16<=n&&n<=limit&&!(n&(n-1))&&0<=mode&&mode<=2&&sweeps>0);
    // mode 1 uses the cycle taking output 1 to 2, etc.
    bits=mode?8:4;
    for(int i=0;i<4;i++)change[i]=mode==1?(i?1+i%3:0):(i==0||i==3?i:3-i);
    const std::string initA="03023020211213211233213201031030";
    const std::string initF="01112223200131232302011313030302";
    for(int run=first;run<last;run++){
        std::seed_seq seq{11571277,n,mode,run,sweeps};
        std::mt19937 rng(seq);
        State a{},f{},ord{},ba{},bf{};
        int counts[4]={};
        bool seed=run%4==0&&n>=32;
        for(int i=0;i<n;i++){
            a[i]=seed?initA[i%32]-'0':rng()%4;
            f[i]=i?(seed?initF[i%32]-'0':rng()%bits):0;
            ord[i]=i;
            counts[a[i]]++;
        }
        int val=exact(a,f),best=val;
        ba=a;bf=f;
        for(int step=0;step<sweeps+4;step++){
            double temp=n*(seed?.035:.14)*std::exp(-5.3*step/sweeps);
            if(step>=sweeps)temp=.0001;
            std::shuffle(ord.begin(),ord.begin()+n,rng);
            for(int j=0;j<n;j++){
                int x=ord[j];
                int local[32],incident[4][8]{},opposite[8]{};
                counts[a[x]]--;
                if(x)for(int y=1;y<n;y++){
                    if(x==y)continue;
                    int z=y^x,w=f[y]^f[z];
                    incident[a[y]][w]++;
                    if(a[y]==a[z]){
                        opposite[w^a[y]]++;
                        for(int h=1;h<4;h++)if(change[h]==a[y])opposite[w^4^h]++;
                        if(a[y]==0)opposite[w^4]++;
                    }
                }
                int len=x?4*bits:4,mn=100*n;
                for(int q=0;q<len;q++){
                    int c=q%4,u=q/4,hit=0;
                    if(x) {
                        hit=2*incident[c][u^c]+opposite[u]+(c==0)*(1+2*(a[0]==0));
                        if(bits==8)for(int h=0;h<4;h++)if(change[h]==c)
                            hit+=2*incident[c][u^4^h];
                    }else hit=(c==0)*(1+2*counts[c]);
                    local[q]=10*counts[c]+5-2*hit;
                    mn=std::min(mn,local[q]);
                }
                double weight[32],total=0;
                for(int q=0;q<len;q++) {
                    weight[q]=(local[q]-mn>40*temp)?0:std::exp((mn-local[q])/temp);
                    total+=weight[q];
                }
                double toss=std::generate_canonical<double,53>(rng)*total;
                int q=0;
                while(q+1<len && toss>=weight[q]){toss-=weight[q];q++;}
                val+=local[q]-local[a[x]+4*f[x]];
                a[x]=q%4;f[x]=q/4;
                counts[a[x]]++;
                if(val<best){best=val;ba=a;bf=f;}
            }
            if(step==0||step==sweeps)assert(val==exact(a,f));
        }
        assert(val==exact(a,f)&&best==exact(ba,bf));
        std::printf("%d %d %d %d %d ",n,mode,run,sweeps,best);
        for(int i=0;i<n;i++)std::putchar('0'+ba[i]);
        std::putchar(' ');
        for(int i=0;i<n;i++)std::putchar('0'+bf[i]);
        std::puts("");std::fflush(stdout);
    }
}
