#include <cstdio>
#include <algorithm>
int id[16];
int cache[16][16];
int M[36];
long long cases=0;
void rec(int i,int n,int r,int b){
 if(i==16){M[b]=std::max(M[b],r);cases++;return;}
 for(int c=1;c<=4&&c<=n+1;c++){
  int rr=0,bb=0;
  for(int j=1;j<i;j++)if(j<(j^i)&&(j^i)<i){
    int u=id[j],v=id[i^j];
    rr+=(u!=v&&c!=u&&c!=v);
    bb+=u==v?c!=u:c==u||c==v;
  }
  id[i]=c;
  rec(i+1,std::max(n,c),r+rr,b+bb);
 }
}
int main(){rec(1,0,0,0);for(int i=0;i<36;i++)if(M[i])printf("%d %d\n",i,M[i]);printf("cases %lld\n",cases);}
