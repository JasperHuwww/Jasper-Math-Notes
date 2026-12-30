// Independent finite search of pointed bow-tie components of triple systems.
// Compile with a C++17 compiler. No external headers or data are required.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using Mask = unsigned;
constexpr int M = 15, V = M+3;
using Matrix = std::array<Mask,V>;
using EdgeArray = std::array<Mask,M>;

int size_of(Mask x) { return __builtin_popcount(x); }
int first(Mask x) { assert(x); return __builtin_ctz(x); }
Mask bit(int i) { return 1u << i; }

struct State {
    int m=0;
    EdgeArray e{};
    Matrix covered{}, blocked{};
    void insert(int x,int y,int z) {
        assert(!(covered[x]&bit(y)) && !(blocked[x]&bit(y)));
        assert(!(covered[x]&bit(z)) && !(covered[y]&bit(z)));
        Mask b=bit(x)|bit(y)|bit(z);
        e[m++]=b;
        covered[x]|=b;
        covered[y]|=b;
        covered[z]|=b;
    }
};

struct Row {
    long long count=0,ties=0,above=0;
    int a=1,j=0,excess=-999,coremax=-1,minextra=999,maxextra=-1;
    EdgeArray witness{};
    void add(const State &s,int A,int J,int extra) {
        count++;
        if (j*A < J*a) { j=J; a=A; witness=s.e; }
        excess=std::max(excess,J-2*A);
        ties+=(J==2*A); above+=(J>2*A);
        if (J>=2*A) {
            Mask used=0,core=0;
            for (int i=0;i<s.m;i++) {
                core|=used&s.e[i];
                used|=s.e[i];
            }
            int h=0;
            for (int i=0;i<s.m;i++) {
                assert(size_of(core&s.e[i])>=2);
                h+=!(s.e[i]&~core);
            }
            assert(size_of(core)==h+3);
            coremax=std::max(coremax,h);
            minextra=std::min(minextra,extra);
            maxextra=std::max(maxextra,extra);
        }
    }
};

int limit;
std::array<Row,M+1> results{};
std::vector<State> tasks;
constexpr int split=5;

void search(const State &s,bool prepare) {
    if (prepare && s.m==split) { tasks.push_back(s); return; }
    // Compute the whole connected component of the first angle afresh.
    // The pair of opposite vertices is selectable iff it is not blocked.
    Matrix active{},choices{};
    std::pair<int,int> queue[M*M];
    int A=0,J=0,total=0;
    auto visit=[&](int a,int b) {
        if (active[a]&bit(b)) return;
        active[a]|=bit(b); active[b]|=bit(a);
        queue[A++]={a,b};
    };
    visit(0,1);
    for (int l=0;l<A;l++) {
        auto [a,b]=queue[l];
        Mask left=s.e[a]&~s.e[b], right=s.e[b]&~s.e[a];
        for (int i=0;i<s.m;i++) if ((s.e[i]&left) && (s.e[i]&right)) {
            J++; visit(a,i); visit(b,i);
        }
        if (s.m<limit)
            for (Mask t=left;t;t&=t-1) choices[first(t)]|=right;
    }
    for (int i=0;i<s.m;i++) {
        assert(active[i]);
        for (int j=0;j<i;j++) total+=!!(s.e[i]&s.e[j]);
    }
    assert(J%3==0 && J<=3*(A-s.m+1));
    results[s.m].add(s,A,J,total-A);
    if (s.m==limit) return;
    State next=s;
    for (int x=0;x<s.m+3;x++) {
        for (Mask t=choices[x]&~s.covered[x]&~next.blocked[x];t;t&=t-1) {
            int y=first(t);
            State child=next;
            child.insert(x,y,s.m+3);
            search(child,prepare);
            next.blocked[x]|=bit(y);
            next.blocked[y]|=bit(x);
        }
    }
}

std::string prefix(const State &s) {
    std::string out;
    for (int i=0;i<s.m;i++) {
        if (i) out+=" ";
        for (Mask t=s.e[i];t;t&=t-1) out+=char('a'+first(t));
    }
    return out;
}

void report(std::ostream &o) {
    o<<"m count max_J/A max_J-2A ties above core_max extra_min extra_max witness\n";
    for (int m=3;m<=limit;m++) {
        auto &r=results[m];
        State w; w.m=m; w.e=r.witness;
        o<<m<<" "<<r.count<<" "<<r.j<<"/"<<r.a<<" "<<r.excess<<" "<<r.ties
         <<" "<<r.above<<" "<<r.coremax<<" "<<r.minextra<<" "<<r.maxextra
         <<" "<<prefix(w)<<"\n";
    }
    o.flush();
}

int main(int argc,char **argv) {
    if (argc!=2) {std::cerr<<"Usage: rooted max_m (5 to 15)\n"; return 2;}
    limit=std::atoi(argv[1]);
    if (limit<5 || limit>M) return 2;
    State start;
    start.insert(0,1,2);
    start.insert(0,3,4);
    start.insert(1,3,5);
    search(start,true);
    // Each search subtree at depth five is a deterministic restart point.
    std::string name="tmp/rooted_v1_"+std::to_string(limit)+".checkpoint";
    std::string tmp=name+".new";
    size_t index=0;
    if (std::FILE *f=std::fopen(name.c_str(),"rb")) {
        bool ok=std::fread(&index,sizeof(index),1,f)==1 &&
                std::fread(&results,sizeof(results),1,f)==1;
        std::fclose(f);
        if (!ok || index>tasks.size()) return 3;
    }
    while (index<tasks.size()) {
        search(tasks[index],false);
        index++;
        std::FILE *f=std::fopen(tmp.c_str(),"wb");
        if (!f || std::fwrite(&index,sizeof(index),1,f)!=1 ||
            std::fwrite(&results,sizeof(results),1,f)!=1 ||
            std::fclose(f)!=0 || std::rename(tmp.c_str(),name.c_str())!=0) return 4;
    }
    report(std::cout);
}
