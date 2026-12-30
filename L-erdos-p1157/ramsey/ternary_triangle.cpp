// Explore the averaged deletion inequality for ternary predictors.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
struct T {
    int m[3]={}, r[2][3]={}, n[2][3]={};
    string ex;
    bool covered=true, balanced=true, two=true, lat=true;
    int mask=0;
};
int main(){
    map<vector<int>,T> data;
    for(int bits=0;bits<19683;bits++) {
        int a=bits;
        T t;
        int k[2][3][3]={};
        for(int i=0;i<9;i++){
            int c=a%3;
            t.ex+=char(48+c);
            t.m[c]++;
            k[0][c][i%3]++;
            k[1][c][i/3]++;
            a/=3;
        }
        vector<int> key;
        for(int c=0;c<3;c++){
            key.push_back(t.m[c]);
            if(!t.m[c]) t.covered=false;
            if(t.m[c]!=3) t.balanced=false;
            for(int j=0;j<2;j++){
                for(int l=0;l<3;l++){
                    t.n[j][c]+=k[j][c][l]>0;
                    t.r[j][c]+=k[j][c][l]>=2;
                }
                if(t.n[j][c]<2)t.two=false;
                if(t.n[j][c]<3)t.lat=false;
                key.push_back(t.n[j][c]);
                key.push_back(t.r[j][c]);
            }
        }
        if(!t.covered)continue;
        t.mask=1+2*t.balanced+4*t.two+8*(min({t.m[0],t.m[1],t.m[2]})>=2);
        data[key]=t;
    }
    vector<T> v;
    for(auto &e:data)v.push_back(e.second);
    cout<<v.size()<<endl;
    int best[16];
    string example[16];
    fill(best,best+16,1000);
    for(const auto &a:v) {
        if(!(a.m[0]<=a.m[1] && a.m[1]<=a.m[2]))continue;
        for(const auto &b:v)for(const auto &c:v){
            if(a.lat && b.lat && c.lat)continue;
            int s=0;
            auto at=[&](const T &u,const T &v,const T &w){
                for(int j=0;j<3;j++)
                    s+=w.m[j]*(u.r[0][j]*(2*v.n[1][j]-3)+v.r[1][j]*(2*u.n[0][j]-3));
            };
            at(a,c,b);at(b,a,c);at(c,b,a);
            int k=a.mask&b.mask&c.mask;
            if(s<best[k]){
                best[k]=s;
                example[k]=a.ex+" "+b.ex+" "+c.ex;
            }
        }
    }
    for(int i=0;i<16;i++)if(best[i]<1000)cout<<i<<" "<<best[i]<<" "<<example[i]<<endl;
}

