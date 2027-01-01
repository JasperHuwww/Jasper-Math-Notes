"""Grouped maximum degrees and a stronger necessary score for the 19-block forest test."""
from hashlib import sha256
import sys
from run_moving_five import patch,core

# Last branch uses a lower bound on the maximum only, after building this many neighbours.
patch('constexpr int target=18;', 'constexpr int target=19; constexpr int cutoff=11;')
patch('array<int,25>', 'array<int,26>')
patch('d[19+wt(', 'd[20+wt(')
patch('constexpr int G=1,B=5;', 'constexpr int G=3,B=15;')
patch('int m=F.H.size(),s=M-m,old=0;', '''int m=F.H.size(),s=M-m,old=0;
    int upper=(D==cutoff?M-1:D);
    assert(M==target&&5<=D&&D<=cutoff);''')
patch('F.deg[i]>D','F.deg[i]>upper')
patch('min(s,D-F.deg[i])','min(s,upper-F.deg[i])')
patch('b=init+G*s*D;', 'b=init+G*s*upper;')
patch('int score=min(a+2*G*old,b+G*old);','''int bound=2*(1+28*(M-2)/5);
    int score=min({a+2*G*old,b+G*old,G*bound-B*M+bonus});''')
patch('P==3&&bonus==5','P==11&&bonus==14')
patch('int twice=min(score+5*M-bonus,2*(1+28*(M-2)/5));','int twice=(score+B*M-bonus)/G;')
patch('int slots[2]={s-D+F.deg[0],D-F.deg[0]},phase=!!slots[1];','''int need=max(0,D-F.deg[0]);
    bool open=(D==cutoff&&need==0);
    int slots[2]={s-need,need},phase=!!need;''')
patch('z=hits[t]&1U;', 'z=open?0:(hits[t]&1U);')
# In the high branch, only the first need slots force hits. Later slots
# may also hit the root. Give the same candidate to both optimistic lists.
patch('mx[z][j]=max(mx[z][j],value);','''mx[z][j]=max(mx[z][j],value);
                    if(D==cutoff&&z==1){
                        ++hist[0][j][value];
                        mx[0][j]=max(mx[0][j],value);
                    }''')
patch('V=target*14+1','V=target*18+1')
patch('value=(j%3)*h','value=G*(j%3)*h')
patch('floor=2*(j%3)','floor=2*G*(j%3)')
patch('max(0,(j%3)-P)','max(0,G*(j%3)-P)')
patch('0<P&&P<=10','0<P&&P<=11')
patch('bool(hit&1)!=(m<=D+1)', '((m<=D+1||D<cutoff)&&bool(hit&1)!=(m<=D+1))')
patch('if(G.deg[m-1]>D)continue;', 'if(D<cutoff&&G.deg[m-1]>D)continue;')
patch('if(G.deg[i]>D)cap=false;', 'if(D<cutoff&&G.deg[i]>D)cap=false;')

core.key=sha256(core.source.encode()).hexdigest()
core.cache=core.storage/('twenty-'+core.key)
core.cache.mkdir(exist_ok=True,parents=True)


if __name__=='__main__':
    args=list(map(int,sys.argv[1:]))
    core.execute([(19,d,11,14,10) for d in (args or range(5,12))],
                 None if args else core.base/'twenty-five-checks.txt')
