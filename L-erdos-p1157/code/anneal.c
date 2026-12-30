/* Simulated annealing: maximize loose-triangle count of a partial Latin square
   (rows,cols,symbols = 0..n-1) subject to "closed" = no 4 edges on <=7 points,
   i.e. every triangle (x,y)=a,(x,y')=z,(x',y)=z has (x',y') empty, a notin row x', a notin col y'.
   Usage: anneal n steps seed T0 T1 [grp [file]] > out.txt  (grp=2: file = group table; grp=0 with file: start from that closed square)  (grp=1: symbols forced to (x+y) mod n, i.e. subsets of the Z_n Cayley table)   (prints best square as n lines of n ints, -1 = empty) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MX 64
int n; int G[MX][MX]; int L[MX][MX], RP[MX][MX], CP[MX][MX]; /* RP[x][s]=col of s in row x, CP[y][s]=row of s in col y */
long tri=0; int cells=0;
static unsigned long long rs=88172645463325252ULL;
static unsigned long long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static double ur(){return (xr()>>11)*(1.0/9007199254740992.0);}
/* triangles containing cell (x,y) with symbol s (assumed present or hypothetical) */
long tri_with(int x,int y,int s){
  long t=0;
  for(int z=0;z<n;z++) if(z!=s && RP[x][z]>=0 && RP[x][z]!=y && CP[y][z]>=0 && CP[y][z]!=x) t++;      /* role e1 */
  for(int c=0;c<n;c++) if(c!=y && L[x][c]>=0 && CP[c][s]>=0 && CP[c][s]!=x) t++;                       /* role e2 */
  for(int r=0;r<n;r++) if(r!=x && L[r][y]>=0 && RP[r][s]>=0 && RP[r][s]!=y) t++;                       /* role e3 */
  return t;
}
/* would adding (x,y,s) create a non-closed triangle? assumes Latin-valid. return 1 if bad */
int bad_add(int x,int y,int s){
  /* (1) e as e1 */
  for(int z=0;z<n;z++){ if(z==s) continue; int yp=RP[x][z], xp=CP[y][z]; if(yp<0||xp<0) continue;
    if(L[xp][yp]>=0 || RP[xp][s]>=0 || CP[yp][s]>=0) return 1; }
  /* (2) e as e2: e1=(x,c)=a, apex s, e3=(xp,c)=s ; free (xp,y,a) */
  for(int c=0;c<n;c++){ if(c==y) continue; int a=L[x][c]; if(a<0) continue; int xp=CP[c][s]; if(xp<0) continue;
    if(L[xp][y]>=0 || RP[xp][a]>=0 || CP[y][a]>=0) return 1; }
  /* (3) e as e3: e1=(r,y)=a, apex s, e2=(r,yp)=s ; free (x,yp,a) */
  for(int r=0;r<n;r++){ if(r==x) continue; int a=L[r][y]; if(a<0) continue; int yp=RP[r][s]; if(yp<0) continue;
    if(L[x][yp]>=0 || RP[x][a]>=0 || CP[yp][a]>=0) return 1; }
  /* (4a) (x,y) is the free cell: z in row x at col c, z in col y at row r, (r,c) filled */
  for(int z=0;z<n;z++){ int c=RP[x][z], r=CP[y][z]; if(c<0||r<0) continue; if(L[r][c]>=0) return 1; }
  /* (4b) s lands in free row x: (x,c)=z, (r,c)=s, z in row r */
  for(int c=0;c<n;c++){ int z=L[x][c]; if(z<0) continue; int r=CP[c][s]; if(r<0) continue; if(RP[r][z]>=0) return 1; }
  /* (4c) s lands in free col y: (r,y)=z, (r,c)=s, z in col c */
  for(int r=0;r<n;r++){ int z=L[r][y]; if(z<0) continue; int c=RP[r][s]; if(c<0) continue; if(CP[c][z]>=0) return 1; }
  return 0;
}
void put(int x,int y,int s){ L[x][y]=s; RP[x][s]=y; CP[y][s]=x; cells++; }
void del(int x,int y){ int s=L[x][y]; L[x][y]=-1; RP[x][s]=-1; CP[y][s]=-1; cells--; }
int main(int argc,char**argv){
  n=atoi(argv[1]); int grp=(argc>6)?atoi(argv[6]):0; long steps=atol(argv[2]); rs^=(unsigned long long)atol(argv[3])*2654435761ULL; xr();
  double T0=atof(argv[4]), T1=atof(argv[5]);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){L[i][j]=RP[i][j]=CP[i][j]=-1;}
  /* argv[7]: grp==2 -> file with n x n group table; else optional init square (must be closed) */
  if(argc>7){ FILE*f=fopen(argv[7],"r"); char line[4096];
    int i=0; while(i<n && fgets(line,sizeof line,f)){ if(line[0]=='#'||line[0]=='\n') continue; char*p=line;
      for(int j=0;j<n;j++){ int v=(int)strtol(p,&p,10); if(grp==2) G[i][j]=v; else if(v>=0){ put(i,j,v); } } i++; }
    fclose(f);
    if(grp!=2){ for(int x=0;x<n;x++)for(int y=0;y<n;y++) if(L[x][y]>=0){ /* recount tri */ }
      long t=0; for(int x=0;x<n;x++)for(int y=0;y<n;y++) if(L[x][y]>=0){ int s=L[x][y];
        for(int z=0;z<n;z++) if(z!=s && RP[x][z]>=0 && RP[x][z]!=y && CP[y][z]>=0 && CP[y][z]!=x) t++; }
      tri=t; } }
  long best=-1; static int B[MX][MX];
  for(long it=0;it<steps;it++){
    double T=T0*pow(T1/T0,(double)it/steps);
    int x=xr()%n,y=xr()%n;
    if(L[x][y]<0){ int s=grp==1?((x+y)%n):grp==2?G[x][y]:(int)(xr()%n); if(s<0) continue; if(RP[x][s]>=0||CP[y][s]>=0) continue; if(bad_add(x,y,s)) continue;
      long d=tri_with(x,y,s); /* adding never lowers tri */ put(x,y,s); tri+=d; }
    else { int s=L[x][y]; del(x,y); long d=tri_with(x,y,s); /* triangles lost */
      if(d==0 || ur()<exp(-(double)d/T)) { tri-=d; } else { put(x,y,s); } }
    if(tri>best){best=tri; for(int i=0;i<n;i++)for(int j=0;j<n;j++)B[i][j]=L[i][j];}
  }
  printf("# n=%d best_tri=%ld\n",n,best);
  for(int i=0;i<n;i++){for(int j=0;j<n;j++)printf("%d ",B[i][j]);printf("\n");}
  return 0;
}
