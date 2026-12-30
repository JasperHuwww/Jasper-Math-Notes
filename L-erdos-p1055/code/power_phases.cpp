// Necessary local continuation tests at an internal run of 2's.
// Mode 1 extends to the left using all odd exponents through 7.
// Mode 0 extends to the right, excluding the last edge of the path.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
using U=std::uint64_t;
constexpr int primes[]={7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};
constexpr int N=sizeof(primes)/sizeof(int);
struct Frame {U mask[N];int c[N],d[N];};
U nodes=0,cap;
int mode,best=0;
int shift[N][8];
std::string word,witness;
bool extend(Frame &out,const Frame &s,int k){
    for(int j=0;j<N;++j){
        int p=primes[j];
        out.d[j]=(shift[j][k]*s.d[j])%p;
        // right extension adds the old prefix product, left extension
        // subtracts the reciprocal of the new product.
        out.c[j]=(s.c[j]+(mode==0?s.d[j]:p-out.d[j]))%p;
        out.mask[j]=s.mask[j]|(U(1)<<out.c[j]);
        if(out.mask[j]+1==(U(1)<<p))return false;
    }
    return true;
}
void visit(const Frame &s,int i,int y){
    if(++nodes>cap || i>512) {std::printf("incomplete %llu %d %s\n",(unsigned long long)nodes,best,witness.c_str());std::exit(2);}
    if(i>best) {best=i;witness=word;}
    for(int k:{1,3,5,7}) {
        if(i==0 && k==1)continue;
        if(!mode && k%4!=1)continue;
        int x=(y*(1<<k)-1)%15;
        if(x!=1 && x!=7 && x!=13)continue;
        Frame t;
        if(!extend(t,s,k))continue;
        word+=char('0'+k);visit(t,i+1,x);word.pop_back();
    }
}
int main(int argc,char**argv){
    if(argc!=4)return 1;
    mode=std::stoi(argv[1]);int L=std::stoi(argv[2]);cap=std::stoull(argv[3]);
    if((mode!=0 && mode!=1) || L<28 || L>512 || cap==0)return 1;
    Frame s{};
    for(int j=0;j<N;++j){
        int p=primes[j],q=mode?(p+1)/2:2;
        shift[j][0]=1;
        for(int k=1;k<=7;++k)shift[j][k]=(shift[j][k-1]*q)%p;
        s.d[j]=1;s.mask[j]=1;
    }
    for(int i=0;i<L;++i){Frame t;if(!extend(t,s,1))return 1;s=t;}
    visit(s,0,1);
    std::printf("mode=%d L=%d nodes=%llu max=%d %s\n",mode,L,(unsigned long long)nodes,best,witness.c_str());
}
