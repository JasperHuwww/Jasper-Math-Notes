// Minimum deletion set for the six- or seven-point obstruction on small boards.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <vector>
#include <map>
#include <array>
#include <utility>
using namespace std;
using mask = __uint128_t;
using bits = uint64_t;
static mask cover[64];
static bits edge[128];
static int n, countEdges;
static unsigned long long nodes;
static bits answer;
static vector<bits> solutions;
static bool list_all=false;
int pc(mask x) {
    return __builtin_popcountll(bits(x)) + __builtin_popcountll(bits(x >> 64));
}
int low(mask x) {
    return bits(x) ? __builtin_ctzll(bits(x)) : 64+__builtin_ctzll(bits(x >> 64));
}
bool search(mask left, bits avail, int budget, bits chosen) {
    ++nodes;
    if (!left) {
        answer = chosen;
        if(list_all) solutions.push_back(chosen);
        return !list_all;
    }
    if (!budget || pc(left) > (n-1)*budget) return false;
    int gain[64] = {}, counts[8] = {};
    for(bits a = avail; a; a &= a-1) {
        int i = low(a);
        ++counts[gain[i] = pc(cover[i]&left)];
    }
    int room = budget, need = pc(left);
    for(int w=n-1; w>0; --w) {
        int take = min(counts[w], room);
        need -= w*take;
        room -= take;
    }
    if (need>0) return false;
    // Each cell sees at most gain[i] unpaid edges. Weight each edge by
    // the reciprocal of the largest such gain among its available cells.
    int best = 100000, weight = 0;
    bits candidates = 0;
    for(mask a=left; a; a &= a-1) {
        bits cells = edge[low(a)]&avail;
        if(!cells) return false;
        int g = 0;
        for(bits b=cells;b;b &= b-1) g=max(g,gain[low(b)]);
        weight += 420/g;
        if(weight > budget*420) return false;
        int score = 10*__builtin_popcountll(cells)+g;
        if(score < best) {best = score; candidates = cells;}
    }
    while(candidates) {
        int pick = low(candidates);
        for(bits a=candidates; a; a &= a-1)
            if(gain[low(a)]>gain[pick]) pick=low(a);
        bits bit = bits(1)<<pick;
        avail ^= bit;
        candidates ^= bit;
        if(search(left & ~cover[pick], avail, budget-1, chosen|bit)) return true;
    }
    return false;
}
// Intersect the two constraints from optimal quadrants. A matching on the
// remaining two quadrants gives a lower bound on their combined deletions.
using Quad = array<int,4>;
using Adj = array<bits,64>;
vector<Quad> cross_edges() {
    int a[8] = {0,1,7,2,5,6,3,4};
    auto col = [&](int x,int y) {
        if(x/8 == y/8) return ((x^y)%8)*((__builtin_parity(a[x%8]&(x^y))^(x/8))?-1:1);
        int w=a[x%8]^a[y%8];
        return (8+w)*((__builtin_parity(x&w)^((x/8)&&!w))?-1:1);
    };
    vector<Quad> out;
    for(int x=0;x<8;++x) for(int y=8;y<16;++y)
        for(int i=0;i<8;++i) for(int j=8;j<16;++j)
            if(col(x,i)==col(y,j) || col(x,j)==col(y,i))
                out.push_back({x*8+i,x*8+j-8,(y-8)*8+i,(y-8)*8+j-8});
    assert(out.size()==512);
    return out;
}

bits convert_mask(bits deleted, int q) {
    if(q==0 || q==3) return ~deleted;
    int a[8]={0,1,7,2,5,6,3,4}, p[8]={0,1,2,3,6,7,4,5};
    bits marked=0;
    for(int x=0;x<8;++x) for(int y=0;y<8;++y)
        if(!(deleted>>(p[a[x]]*8+p[a[y]])&1)) marked |= bits(1)<<(x*8+y);
    return marked;
}

int matching(const Adj& g, int target) {
    int owner[64], size=0;
    bits used=0, failed=0;
    for(int i=0;i<64;++i) {
        bits opt=g[i] & ~used;
        if(!opt) {failed|=bits(1)<<i; continue;}
        int v=low(opt);
        owner[v]=i; used|=bits(1)<<v;
        if(++size>=target) break;
    }
    auto certificate=[&]() {
        bits left=0;
        for(bits right=used;right;right &= right-1) {
            int v=low(right);
            bits bit=bits(1)<<owner[v];
            assert(!(left&bit) && ((g[owner[v]]>>v)&1));
            left|=bit;
        }
        assert(__builtin_popcountll(left)==size);
        return size;
    };
    if(size>=target) return certificate();
    bits seen=0;
    auto aug=[&](auto&& self,int u)->bool {
        for(bits opts=g[u] & ~seen; opts; opts &= opts-1) {
            int v=low(opts);
            bits bit=bits(1)<<v;
            if(seen&bit) continue;
            seen|=bit;
            if(!(used&bit) || self(self,owner[v])) {
                owner[v]=u;
                used|=bit;
                return true;
            }
        }
        return false;
    };
    for(;failed;failed &= failed-1) {
        seen=0;
        if(aug(aug,low(failed)) && ++size>=target) break;
    }
    return certificate();
}

void pair_tests() {
    auto quads=cross_edges();
    assert(solutions.size()==1024);
    for(int i=0;i<4;++i) for(int j=i+1;j<4;++j) {
        int l=0,r=3;
        while(l==i||l==j)++l;
        while(r==i||r==j)--r;
        assert(l<r);
        Adj all{};
        for(auto q:quads) {
            bits mask0=bits(1)<<q[r];
            assert(!(all[q[l]]&mask0));
            all[q[l]]|=mask0;
        }
        auto pool=[&](int side) {
            vector<Adj> out;
            for(bits b:solutions) {
                bits keep=convert_mask(b,side);
                Adj g{};
                for(auto q:quads) if((keep>>q[side])&1) g[q[l]]|=bits(1)<<q[r];
                out.push_back(g);
            }
            return out;
        };
        auto first=pool(i), second=pool(j);
        int floor=64;
        for(const auto& a:first) for(const auto& b:second) {
            Adj g;
            for(int t=0;t<64;++t) g[t]=a[t]&b[t];
            floor=min(floor,matching(g,floor));
        }
        printf("optimal quadrants %d,%d force >=%d deletions elsewhere\n",i,j,floor);
        fflush(stdout);
    }
}

int main(int argc, char**) {
    list_all=argc>1;
    bool transpose_signs=argc>2;
    int a[8] = {0,1,7,2,5,6,3,4};
    for(n=4;n<=8;n*=2) {
        countEdges = 0;
        fill(cover,cover+64,mask(0));
        auto col = [&](int x,int y) {
            int d=x^y;
            return d*(__builtin_parity(transpose_signs ? (a[d]&x) : (a[x]&d))?-1:1);
        };
        for(int x=0;x<n;++x) for(int y=x+1;y<n;++y)
            for(int i=0;i<n;++i) for(int j=i+1;j<n;++j) {
                bool u=col(x,i)==col(y,j), v=col(x,j)==col(y,i);
                assert(!u || !v);
                if(u || v) {
                    bits cells=0;
                    for(int t: {x*n+i,x*n+j,y*n+i,y*n+j}) {
                        cells |= bits(1)<<t;
                        cover[t] |= mask(1)<<countEdges;
                    }
                    edge[countEdges++]=cells;
                }
            }
        assert(countEdges == n*n*(n-1)/4);
        for(int i=0;i<n*n;++i) assert(pc(cover[i])==n-1);
        for(int limit=n*n/4; ;++limit) {
            nodes=0;
            solutions.clear();
            bool ok = search((mask(1)<<countEdges)-1, bits((mask(1)<<(n*n))-1),limit,0);
            if(list_all && !solutions.empty()) {
                ok=true;
                map<vector<int>,int> counts;
                for (auto mask0:solutions) {
                    vector<int> p;
                    for(int i=0;i<n;++i) p.push_back(n-__builtin_popcountll((mask0>>(i*n))&((1<<n)-1)));
                    sort(p.begin(),p.end());
                    ++counts[p];
                }
                if(n==8 && !transpose_signs) pair_tests();
                printf("total %zu\n",solutions.size());
                for(const auto& item:counts) {
                    for(int t:item.first)printf("%d",t);
                    printf(" %d\n",item.second);
                }
            }
            printf("n=%d delete=%d possible=%d nodes=%llu\n",n,limit,ok,nodes);
            fflush(stdout);
            if(ok) {
                for(int i=0;i<countEdges;++i) assert(answer&edge[i]);
                for(int i=0;i<n;++i) {
                    for(int j=0;j<n;++j) putchar((answer>>(i*n+j))&1?'0':'1');
                    putchar('\n');
                }
                break;
            }
        }
    }
}
