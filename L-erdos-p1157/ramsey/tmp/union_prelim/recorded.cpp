// Count tight union candidates by the sum of star deficits.
// This search does not identify isomorphic private completions.
#define RAMSEY_UNION_LIBRARY
#include "starcheck.cpp"
#include <cstdint>
#include <cstdlib>

struct UnionSearch : StarSearch<UnionSearch>{
    static constexpr int limitComponents=MAX*MAX/2;
    Row adj{};
    int pair[MAX][MAX]{};
    int owner[MAX][MAX]{};
    struct Component{
        int E=0;
        Mask blocks=0;
        int n=0;
    } component[limitComponents];
    int count=0;
    long long positives=0,selections=0;
    int worst=-999;
    void examine(int id,int other=-1){
        auto &src=component[id];
        int score=src.E+(other<0?0:component[other].E);
        bool used[limitComponents]{};
        for(int pass=0;pass<(other<0?1:2);pass++){
        int focus=pass?other:id;
        auto &source=component[focus];
        Mask inner=source.blocks&(bit(p)-1);
        int req=0;
        Mask touched=0;
        for(Mask a=inner;a;a&=a-1){
            int i=__builtin_ctz(a);
            for(Mask b=adj[i] & inner & (bit(i)-1);b;b&=b-1){
                int j=__builtin_ctz(b);
                if(owner[i][j]!=focus)continue;
                for(Mask c=adj[i]&adj[j]&inner&(bit(j)-1);c;c&=c-1){
                    int k=__builtin_ctz(c);
                    if(blocks[i]&blocks[j]&blocks[k])continue;
                    assert(owner[i][k]==focus && owner[j][k]==focus);
                    int x=__builtin_ctz(blocks[i]&~(blocks[j]|blocks[k]));
                    int y=__builtin_ctz(blocks[j]&~(blocks[k]|blocks[i]));
                    int z=__builtin_ctz(blocks[k]&~(blocks[i]|blocks[j]));
                    int arm[3]={pair[x][y],pair[y][z],pair[z][x]};
                    for(int t=0;t<3;t++){
                        int l=arm[t],r=arm[(t+1)%3];
                        if(l<0 || r<0 || !(source.blocks&bit(l)) || !(source.blocks&bit(r)))continue;
                        assert(l!=r);
                        int to=owner[l][r];
                        assert(0<=to && to<count && to!=focus);
                        req++;
                        touched|=bit(l)|bit(r);
                        if(to==id || to==other || used[to])continue;
                        used[to]=true;
                        if(component[to].E>=0)return;
                        score+=component[to].E;
                    }
                }
            }
        }
        assert(req>=source.E+2 && weight(touched)>=(source.E==0?3:4));
        }
        selections++;
        worst=std::max(worst,score);
        if(score>=0){
            std::cerr<<"nonnegative union candidate "<<m<<" "<<p<<" "<<score<<" "<<other<<"\n";
            for(int i=0;i<m;i++){
                for(int v:points[i])std::cerr<<char('a'+v);
                std::cerr<<" ";
            }
            std::cerr<<"\n";
            std::exit(1);
        }
    }
    void visit(int){
        // Inspect one positive member, or a pair with at least one positive.
        adj=Row{};
        for(int i=0;i<m+3;i++){
            std::fill(pair[i],pair[i]+m+3,-1);
            std::fill(owner[i],owner[i]+m,-1);
        }
        for(int i=0;i<m;i++){
            for(int x:points[i])for(int y:points[i])if(x!=y)pair[x][y]=i;
            for(int j=0;j<i;j++)if(blocks[i]&blocks[j]){
                adj[i]|=bit(j);adj[j]|=bit(i);
            }
        }
        count=0;
        std::pair<int,int> q[limitComponents];
        for(int i=0;i<m;i++)for(Mask a=adj[i]&(bit(i)-1);a;a&=a-1){
            int j=__builtin_ctz(a);
            if(owner[i][j]>=0)continue;
            auto &K=component[count];
            K=Component{};
            auto push=[&](int x,int y){
                if(owner[x][y]>=0){assert(owner[x][y]==count);return;}
                owner[x][y]=owner[y][x]=count;
                K.blocks|=bit(x)|bit(y);
                q[K.n++]={x,y};
            };
            push(i,j);
            for(int k=0;k<K.n;k++){
                auto [x,y]=q[k];
                K.E-=2;
                for(Mask t=adj[x]&adj[y];t;t&=t-1){
                    int z=__builtin_ctz(t);
                    if(blocks[x]&blocks[y]&blocks[z])continue;
                    K.E++;push(x,z);push(y,z);
                }
            }
            count++;
        }
        for(int id=0;id<count;id++)if(component[id].E>0){
            if(threshold==4){
                positives++;
                examine(id);
            }else{
                for(int j=0;j<count;j++){
                    if(component[j].E<0 || (component[j].E>0 && j<=id))continue;
                    positives++;
                    examine(id,j);
                }
            }
        }
    }
};

int main(int argc,char **argv){
    if(argc!=6)return 2;
    std::ifstream input(argv[2]);
    if(!input)return 3;
    int start=std::stoi(argv[3]),stop=std::stoi(argv[4]),m=std::stoi(argv[1]);
    std::string line;
    int index=0,worst=-999;
    long long visits=0,pos=0,checks=0;
    while(std::getline(input,line)&&index<stop){
        if(index++<start)continue;
        UnionSearch s{};
        s.threshold=std::stoi(argv[5]);
        assert(s.threshold==4 || s.threshold==7);
        s.run(line,m);
        visits+=s.visited;pos+=s.positives;checks+=s.selections;
        worst=std::max(worst,s.worst);
    }
    assert(index==stop);
    std::cout<<start<<" "<<stop<<" "<<visits<<" "<<pos<<" "<<checks<<" "<<worst<<"\n";
}
