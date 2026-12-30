// Independent finite check for P1055. C++17, no external libraries.
// One distinguished exponent is fixed at zero. No rotations are used
// in the enumeration. Other coordinates are treated as a multiset.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <unordered_map>
#include <utility>
#include <vector>

using namespace std;
using Z = int64_t;

constexpr int bound = 47521;

bool prime(int p) {
    for (int d=2; d*d<=p; ++d) if (p%d==0) return false;
    return p>=2;
}

int power(int a, Z e, int p) {
    Z b=a, v=1;
    while (e) {
        if (e%2) v=v*b%p;
        b=b*b%p;
        e/=2;
    }
    return int(v);
}

struct Probe {
    int p, r;
    vector<int> powers;
    vector<bool> bad;
    explicit Probe(int q): p(q), r(0), bad(q,false) {
        int a=1;
        do {
            powers.push_back(a);
            // 1 + a * w = 0 mod p, solved directly using Fermat.
            int w=p-power(a,p-2,p);
            assert((1+Z(a)*w)%p==0);
            bad[w]=true;
            a=2*a%p;
            ++r;
        } while (a!=1);
    }
    template<class Row>
    bool accepts(const Row& row, Z width) const {
        int sum=1;
        for (Z a:row) sum+=powers[a%r];
        Z scalar = powers[width%r]-1;
        return !bad[scalar*sum%p];
    }
};

template<int K, bool blocks = false>
struct Search {
    static constexpr Z final_modulus = blocks ? 10475665200LL : 15989173200LL;
    static constexpr int steps[] = {12,5,3,7,11,13,2,2,3,3,5,
                                    blocks ? 19 : 17, blocks ? 17 : 29};
    using Row=array<Z,K-1>;
    using State=set<pair<Row,Z>>;
    vector<Probe> probes;
    vector<int> tests;
    State next;
    Z m=1, width=1;
    int t=1;
    int cut;
    explicit Search(int limit): cut(limit) {
        for (int p=3; p<=bound; p+=2) {
            if (power(2,final_modulus,p)!=1 || !prime(p)) continue;
            Probe f(p);
            if (f.r<=cut) probes.push_back(f);
        }
    }

    void emit(Row row) {
        // For each full-order prime, an odd width cannot make the
        // scalar zero, since the order p-1 is even. This justifies
        // indexing the unscaled sum in extend even in block mode.
        Z stride=(m==1 ? 2 : m);
        Z stop=blocks ? m*t : 2;
        for (Z w=width; w<stop; w+=stride) {
            bool ok=true;
            for (int i:tests) {
                if (!probes[i].accepts(row,w)) {ok=false; break;}
            }
            if (ok) {
                auto sorted=row;
                sort(sorted.begin(),sorted.end());
                next.emplace(sorted,w);
            }
        }
    }
    void initial(Row& row,int i,int lo) {
        if (i==K-1) {emit(row);return;}
        for (int u=lo; u<12; ++u) {
            row[i]=u;
            initial(row,i+1,u);
        }
    }
    void direct(Row& row,int i) {
        if (i==K-1) {emit(row);return;}
        Z old=row[i];
        for (int u=0; u<t; ++u) {
            row[i]=old+u*m;
            direct(row,i+1);
        }
        row[i]=old;
    }
    // A full-order prime requires w=0 modulo p. Use up to three
    // such primes to index the first half, then run all new probes.
    void extend(Row row, Z D) {
        if (D==1 || t<=3) {direct(row,0);return;}
        constexpr int h=(K-1)/2;
        array<array<Z,29>,K-1> mass{};
        assert(t<=29 && D<=Z(bound)*bound*bound);
        for (int i=0; i<K-1; ++i) {
            for (int u=0;u<t;++u) {
                Z e=row[i]+u*m;
                Z v=0;
                // Construct a residue modulo D by ordinary CRT.
                for (int j:tests) {
                    const auto& f=probes[j];
                    if (D%f.p) continue;
                    Z q=D/f.p;
                    Z w=Z(f.powers[e%f.r])*power(int(q%f.p),f.p-2,f.p)%f.p;
                    v+=q*w;
                }
                mass[i][u]=v%D;
            }
        }
        unordered_multimap<Z,int> left;
        int n1=1,n2=1;
        for (int i=0; i<h; ++i) n1*=t;
        for (int i=h; i<K-1; ++i) n2*=t;
        left.reserve(n1*2);
        for (int k=0;k<n1;++k) {
            Z s=1;
            int code=k;
            for (int i=0;i<h;++i) {s+=mass[i][code%t];code/=t;}
            left.emplace((D-s%D)%D,k);
        }
        for (int k=0;k<n2;++k) {
            Z s=0;
            int code=k;
            for (int i=h;i<K-1;++i) {s+=mass[i][code%t];code/=t;}
            auto r=left.equal_range(s%D);
            for (auto it=r.first;it!=r.second;++it) {
                Row v=row;
                int a=it->second, b=k;
                for (int i=0;i<h;++i) {v[i]+=(a%t)*m;a/=t;}
                for (int i=h;i<K-1;++i) {v[i]+=(b%t)*m;b/=t;}
                emit(v);
            }
        }
    }
    void run() {
        State state;
        for (int scale:steps) {
            t=scale;
            tests.clear();
            Z D=1;
            int cnt=0;
            for (int j=int(probes.size())-1; j>=0; --j) {
                const auto& f=probes[j];
                if (m*t%f.r==0 && m%f.r!=0) {
                    tests.push_back(j);
                    if (f.r==f.p-1 && cnt<3) {D*=f.p;++cnt;}
                }
            }
            next.clear();
            if (m==1) {
                Row v{};
                initial(v,0,0);
            } else {
                for (const auto& entry:state) {
                    width=entry.second;
                    extend(entry.first,D);
                }
            }
            state.swap(next);
            m*=t;
            assert(final_modulus%m==0);
            // Count rotation orbits only for comparison with the Python
            // calculation. Never feed these representatives to extend.
            set<pair<array<Z,K>,Z>> representatives;
            for (const auto& [row,wid]:state) {
                array<Z,K> v{};
                copy(row.begin(),row.end(),v.begin()+1);
                auto best=v;
                for (Z b:v) {
                    auto w=v;
                    for (Z& a:w) a=(a+m-b)%m;
                    sort(w.begin(),w.end());
                    best=min(best,w);
                }
                representatives.emplace(best,wid);
            }
            cout<<(blocks?"blocks":"powers")<<" "<<cut<<" "<<K<<" "<<m
                <<" "<<state.size()<<" "<<representatives.size()<<endl;
            if (state.empty()) return;
        }
        throw runtime_error("survivors remain");
    }
};

int main() {
    cout<<"mode cutoff terms modulus distinguished rotated"<<endl;
    Search<6>(2640).run();
    Search<7>(4620).run();
    Search<8>(7280).run();
    Search<9>(9900).run();
    Search<9>(4620).run();
    Search<7,true>(4620).run();
}
