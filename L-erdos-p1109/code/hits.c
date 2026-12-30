// Count monic (P1..P4) of degree d over F_q by (h0,h1): dims of syzygies of (P_i^2) of degree <=0, <=1.
// Hits with h1>=2 (lambda1+lambda2<=2) are tested for pairwise coprimality and distinctness.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int q,d;
static int inv[64];
static uint64_t rng=88172645463325252ULL;
static inline uint64_t xr(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static int rankmod(int M[][16],int m,int n){
  int r=0;
  for(int c=0;c<n&&r<m;c++){
    int p=-1; for(int i=r;i<m;i++) if(M[i][c]){p=i;break;}
    if(p<0) continue;
    if(p!=r) for(int j=0;j<n;j++){int t=M[p][j];M[p][j]=M[r][j];M[r][j]=t;}
    int iv=inv[M[r][c]]; for(int j=0;j<n;j++) M[r][j]=M[r][j]*iv%q;
    for(int i=0;i<m;i++) if(i!=r&&M[i][c]){int f=M[i][c]; for(int j=0;j<n;j++){M[i][j]=(M[i][j]-f*M[r][j])%q; if(M[i][j]<0)M[i][j]+=q;}}
    r++;
  }
  return r;
}
static int pdeg(int*a,int n){for(int i=n-1;i>=0;i--) if(a[i]) return i; return -1;}
static int coprime(int*a0,int*b0){ // polys len d+1
  int a[16],b[16]; memcpy(a,a0,sizeof(int)*(d+1)); memcpy(b,b0,sizeof(int)*(d+1));
  int da=pdeg(a,d+1), db=pdeg(b,d+1);
  while(db>=0){
    while(da>=db && da>=0){ int f=a[da]*inv[b[db]]%q; for(int i=0;i<=db;i++){a[da-db+i]=(a[da-db+i]-f*b[i])%q; if(a[da-db+i]<0)a[da-db+i]+=q;} da=pdeg(a,da+1);}
    int t[16]; memcpy(t,a,sizeof t); memcpy(a,b,sizeof t); memcpy(b,t,sizeof t); int tt=da; da=db; db=tt;
  }
  return da==0;
}

static int kerdim(int F[4][32],int D,int k){ int M[40][16]; int m=k+D+1,n=4*(k+1);
  for(int r=0;r<m;r++) for(int c=0;c<n;c++) M[r][c]=0;
  for(int i=0;i<4;i++) for(int s=0;s<=k;s++) for(int t=0;t<=D;t++) M[s+t][i*(k+1)+s]=F[i][t];
  return n-rankmod(M,m,n); }
int main(int argc,char**argv){
  q=atoi(argv[1]); d=atoi(argv[2]); int f=atoi(argv[3]); long long N=atoll(argv[4]); int maxhits=atoi(argv[5]);
  for(int a=1;a<q;a++) for(int b=1;b<q;b++) if(a*b%q==1) inv[a]=b;
  int D=2*d; long long qd=1; for(int i=0;i<d;i++) qd*=q; int P[4][16],F[4][32]; int hits=0; long long tot=0;
  for(long long it=0;it<N&&hits<maxhits;it++){
    for(int i=0;i<4;i++){ long long c=xr()%qd; for(int j=0;j<d;j++){P[i][j]=c%q;c/=q;} P[i][d]=1; }
    int bad=0; for(int i=0;i<4&&!bad;i++) for(int j=i+1;j<4;j++) if(!memcmp(P[i],P[j],sizeof(int)*(d+1))){bad=1;break;}
    if(bad) continue; tot++;
    for(int i=0;i<4;i++){ memset(F[i],0,sizeof(int)*(D+1)); for(int a=0;a<=d;a++) for(int b=0;b<=d;b++) F[i][a+b]=(F[i][a+b]+P[i][a]*P[i][b])%q; }
    if(kerdim(F,D,f)<2) continue;
    if(f>0 && kerdim(F,D,f-1)>0) continue;
    int ok=1; for(int i=0;i<4&&ok;i++) for(int j=i+1;j<4;j++) if(!coprime(P[i],P[j])){ok=0;break;}
    if(!ok) continue;
    hits++; printf("HIT");
    for(int i=0;i<4;i++){ printf(" "); for(int j=0;j<=d;j++) printf("%d%s",P[i][j],j<d?",":""); }
    printf("\n");
  }
  fprintf(stderr,"tot=%lld hits=%d\n",tot,hits);
}
