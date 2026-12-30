// Search for separately injective positions with a face cover in a Latin chart.
// Candidate charts only. The order and semantic decoding must be certified separately.
#include <cstdint>
#include <algorithm>
#include <iostream>
#include <sstream>
#include <string>
#include <set>
#include <vector>
#include <map>
using namespace std;
using mask_t=uint64_t;
const string letters="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
mask_t bit(char x){return 1ULL<<letters.find(x);}
mask_t mask(string s){ mask_t a=0; for(char c:s)a|=bit(c); return a; }
string name(mask_t a){string s;for(char c:letters)if(a&bit(c))s.push_back(c);return s;}
vector<string> words(string s){ istringstream f(s);vector<string> v;while(f>>s)v.push_back(s);return v;}
vector<mask_t> cells,marks,extra;
vector<string> checks;
vector<map<int,string>> results;
mask_t verts;
int bases=0;
mask_t closeLatin(mask_t b){
    for(;;){
        mask_t old=b;
        for(mask_t t:cells){
            mask_t q=t&~b;
            if((q&(q-1))==0)b|=q;
        }
        if(b==old)return b;
    }
}
void analyze(mask_t b){
    if(closeLatin(b)!=verts)return;
    ++bases;
    mask_t faces[52]={};
    for(mask_t q=b;q;q&=q-1){
        int i=__builtin_ctzll(q);
        faces[i]=closeLatin(b^(1ULL<<i));
    }
    for(int k=0;k<int(checks.size());k++){
        auto v=extra[k];
        if(__builtin_popcountll(b&v)!=1)continue;
        auto test=b&v,out=v^test,pos=b^test;
        auto region=faces[__builtin_ctzll(test)];
        if(!(region&out))continue;
        mask_t certs[7]={region};int n=1;
        mask_t active=0;
        for(mask_t q=pos;q;q&=q-1){
            auto a=q&-q;
            if((closeLatin((pos^a)|out)&a)){
                certs[n++]=faces[__builtin_ctzll(a)];active|=a;
            }
        }
        if(n==1)continue;
        auto covered=[&](mask_t m){
            for(int j=0;j<n;++j)if(!(m&~certs[j]))return true;
            return false;
        };
        bool ok=true;
        for(auto m:marks)if(!covered(m)){ok=false;break;}
        if(!ok)continue;
        int valid=0;
        for(int j=0;j<int(extra.size());j++)if(covered(extra[j]))valid|=1<<j;
        if(!results[k].count(valid)){
            results[k][valid]=name(test)+" "+name(out)+" "+name(pos^active)+" "+name(active);
        }
    }
}
void enumerate(mask_t b,mask_t other,int left){
    if(!left){analyze(b);return;}
    for(;__builtin_popcountll(other)>=left;other&=other-1){
        auto one=other&-other;
        enumerate(b|one,other^one,left-1);
    }
}
int main(int argc,char** argv){
    string body="xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV Jjv KkV Yjw aiV cku rlQ ciP IjQ";
    string required="xo ot dt et jU Ri ow ao lw Rd dU ye eu ak";
    string optional="re ev Je Jl lv Io oQ Ik kQ cl lP co oP yk kz Kd dV Yd dZ";
    if(argc==4){body=argv[1];required=argv[2];optional=argv[3];}
    verts=0;
    for(string c:words(body)){
        cells.push_back(mask(c));marks.push_back(mask(c));verts|=mask(c);
    }
    if(__builtin_popcountll(verts)!=int(cells.size())+7)return 3;
    for(string s:words(required)){
        if(mask(s)&~verts)return 4;
        marks.push_back(mask(s));
    }
    checks=words(optional);
    if(checks.size()>30)return 5;
    for(string s:checks){
        if(mask(s)&~verts)return 6;
        extra.push_back(mask(s));
    }
    results.resize(checks.size());
    enumerate(0,verts,7);
    cout<<"bases "<<bases<<'\n';
    for(int k=0;k<int(checks.size());k++){
        if(results[k].empty())cout<<checks[k]<<" none\n";
        for(auto& d:results[k]){
            bool maximal=true;
            for(auto& f:results[k])if(f.first!=d.first&&(f.first&d.first)==d.first)maximal=false;
            if(maximal)cout<<checks[k]<<" "<<d.first<<" "<<d.second<<'\n';
        }
    }
}
