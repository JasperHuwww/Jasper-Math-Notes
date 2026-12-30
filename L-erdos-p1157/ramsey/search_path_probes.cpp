// Search certificates for inserting one more probe in the two-path argument.
// Each state stores only the Latin cells needed for decoding.
// The test letter belongs to the free basis. Its partner can be an
// independent coordinate (cut) or a decoded partial Latin output.
#include <cstdint>
#include <string>
#include <vector>
#include <map>
#include <iostream>
#include <sstream>
#include <algorithm>
using namespace std;
using B = uint64_t;
const string vars="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
B encode(const string& s){ B a=0; for(char c:s) a|=B(1)<<vars.find(c); return a; }
string decode(B a){string s; for(char c:vars) if(a&encode(string(1,c))) s+=c; return s;}
B bit(B m) {return m&-m;}
int sizeB(B m){return __builtin_popcountll(m);}
int ix(B m){return __builtin_ctzll(m);}
vector<B> parts(string s){istringstream f(s);vector<B> r;for(string k;f>>k;)r.push_back(encode(k));return r;}
struct Cert{ B allowed,basis,test,ex; };
vector<B> edges,base,questions;
vector<vector<Cert>> save;
B all=0;
int nfilters;
B closeB(B m){
    B h;
    do{
        h=m;
        for(B e:edges){B missing=e&~m;if(!(missing&(missing-1)))m|=e;}
    }while(h!=m);
    return m;
}
void examine(B m){
    if(closeB(m)!=all)return;
    B side[52]={};
    for(B f=m;f;f-=bit(f))side[ix(f)]=closeB(m^bit(f));
    auto unsplit = [&](B query){
        B mask=m;
        for(B f=m;f;f-=bit(f))if((side[ix(f)]&query)==query)mask^=bit(f);
        return mask;
    };
    B dep[96]; int n=0;
    for(B e:edges)dep[n++]=unsplit(e);
    for(B e:base)dep[n++]=unsplit(e);
    B testDeps[62];
    for(int q=0;q<int(questions.size());q++)testDeps[q]=unsplit(questions[q]);
    for(int q=0;q<int(questions.size());q++){
        B pair=questions[q],t=pair&m;
        if(!t||(pair&~all))continue;
        B ex=0;
        if(t==pair){
            t=bit(t);ex=pair^t;
        }else{
            if(q<nfilters|| (testDeps[q]&t && !(side[ix(t)]&(pair^t))))continue;
            for(B v=m^t;v;v-=bit(v)){
                B r=bit(v);
                if((testDeps[q]&r)&&(closeB((m^t^r)|(pair^t))&r))ex|=r;
            }
        }
        if(!ex)continue;
        B req=ex|t;
        bool ok=true;
        for(int p=0;p<n;p++)if((dep[p]&req)==req){ok=false;break;}
        if(!ok)continue;
        B allowed=0;
        for(int p=0;p<int(questions.size());p++)
            if((testDeps[p]&req)!=req)allowed|=B(1)<<p;
        auto& store=save[q];
        for(auto old:store)if(!(allowed&~old.allowed)){ok=false;break;}
        if(ok){
            store.erase(remove_if(store.begin(),store.end(),[&](Cert c){return !(c.allowed&~allowed);}),store.end());
            store.push_back({allowed,m,t,ex});
        }
    }
}
void enumerate(B m,B rest,int k){
    if(!k){examine(m);return;}
    while(sizeB(rest)>=k){
        B c=bit(rest);rest^=c;
        enumerate(m|c,rest,k-1);
    }
}
int main(int argc,char** argv){
    if(argc!=5)return 1;
    edges=parts(argv[1]);base=parts(argv[2]);questions=parts(argv[3]);nfilters=int(questions.size());
    for(B p:parts(argv[4]))questions.push_back(p);
    for(B p:edges)all|=p;
    if(sizeB(all)!=7+int(edges.size())||questions.size()>61)return 2;
    save.resize(questions.size());
    enumerate(0,all,7);
    for(int q=0;q<int(questions.size());q++)for(auto c:save[q])
        cout<<q<<" "<<c.allowed<<" "<<decode(c.basis)<<" "<<decode(c.test)<<" "<<decode(c.ex)<<endl;
}
