// Explore the label-correlation restrictions on the two paths.
// A chart here tests necessary syntactic conditions only.
#include <cstdint>
#include <algorithm>
#include <iostream>
#include <sstream>
#include <vector>
#include <string>
#include <map>
#include <array>
using namespace std;
using U=uint64_t;
const string alphabet="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
U bit(char p){return U(1)<<alphabet.find(p);}
U id(string s){U k=0; for(char p:s)k|=bit(p);return k;}
string show(U m){string r; for(char p:alphabet)if(m&bit(p))r+=p;return r.empty()?"_":r;}
vector<string> parse(string s){vector<string> v; istringstream f(s); while(f>>s)v.push_back(s);return v;}
vector<U> cells,marks,questions;
vector<map<U,string>> res;
vector<string> names;
U vertices=0;
long long countbases=0;
int ncut;
U low(U x){return x&-x;}
int idx(U b){return __builtin_ctzll(b);}
U cl(U b){
    for(;;){
        U a=b;
        for(U e:cells)if(__builtin_popcountll(e&b)==2)b|=e;
        if(a==b)return b;
    }
}
void chart(U b){
    if(cl(b)!=vertices)return;
    ++countbases;
    U regions[52]={};
    for(U q=b;q;q-=low(q)) regions[idx(q)]=cl(b^low(q));
    for(unsigned z=0;z<questions.size();z++){
        U pair=questions[z];
        if((vertices&pair)!=pair)continue;
        U hit=pair&b;
        U cert[7]={};
        U a=0,test=low(hit);
        int m=0;
        if(int(z)<ncut){
            if(hit!=pair)continue;
            cert[m++]=regions[idx(hit)];
            cert[m++]=regions[idx(hit^test)];
        }else{
            if(test!=hit||!hit)continue;
            U out=pair^test;
            if(!(regions[idx(test)]&out))continue;
            cert[m++]=regions[idx(test)];
            for(U q=b^test;q;q-=low(q)){
                U r=low(q);
                if(r&cl((b^r^test)|out)){
                    cert[m++]=regions[idx(r)];
                    a|=r;
                }
            }
            if(m<=1)continue;
        }
        auto ok=[&](U h){
            for(int j=0;j<m;j++)if((cert[j]&h)==h)return true;
            return false;
        };
        bool pass=true;
        for(U e:marks)if(!ok(e)){pass=false;break;}
        if(!pass)continue;
        U allow=0;
        for(unsigned j=0;j<questions.size();++j)
            if(ok(questions[j]))allow|=U(1)<<j;
        auto& store=res[z];
        if(!store.count(allow))store[allow]=show(b)+" "+show(test)+" "+show(a);
    }
}
void visit(U choices,U b,int r){
    if(!r)return chart(b);
    while(__builtin_popcountll(choices)>=r){
        U q=low(choices);
        choices^=q;
        visit(choices,b|q,r-1);
    }
}
int main(int argc,char**argv){
    if(argc!=5)return 1;
    for(string s:parse(argv[1])){
        U e=id(s); cells.push_back(e);marks.push_back(e);vertices|=e;
    }
    for(string s:parse(argv[2]))marks.push_back(id(s));
    names=parse(argv[3]); ncut=int(names.size());
    for(string s:parse(argv[4]))names.push_back(s);
    if(__builtin_popcountll(vertices)!=7+int(cells.size())||names.size()>62)return 2;
    for(string s:names)questions.push_back(id(s));
    res.resize(names.size());
    visit(vertices,0,7);
    cout<<"bases "<<countbases<<"\n";
    for(unsigned j=0;j<names.size();++j){
        for(const auto& it:res[j]){
            bool mx=true;
            for(const auto& jt:res[j])
                if(it.first!=jt.first&&(it.first&jt.first)==it.first)mx=false;
            if(mx)cout<<names[j]<<" "<<it.first<<" "<<it.second<<"\n";
        }
    }
}
