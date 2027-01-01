"""Search for violations of 82 A <= 204 m + 153 (Z_* - 1)."""
from hashlib import sha256
import sys
import run_capped_five as core


def patch(old,new):
    assert core.source.count(old)==1,old
    core.source=core.source.replace(old,new)


patch('if(score<=0||score<bonus)return false;',r'''if(score<=0)return false;
    assert(P==3&&bonus==5&&limit==(M+2)/2);
    int local[target]={};''')
patch('if(hits&&m<=limit)continue;','')
patch('for(int y=e;y;y&=y-1)avail[__builtin_ctz(static_cast<unsigned>(y))]|=v;',
      '''for(int y=e;y;y&=y-1){
                    int j=__builtin_ctz(static_cast<unsigned>(y));
                    avail[j]|=v;
                    if(size+1<=(m+2)/2)local[j]|=v;
                }''')
patch('int R=0,byroot=0;','int R=0,byroot=0,native=0;')
patch('int u=wt(avail[i]);','''int u=wt(avail[i]);
        native+=wt(local[i]&avail[i]);''')
patch('if(score<=P*byroot)return false;',r'''if(score<=P*byroot)return false;
    int twice=min(score+5*M-bonus,2*(1+28*(M-2)/5));
    if(41*twice<=204*M+153*(native-1))return false;
    if(!s)assert(native==R);''')
core.key=sha256(core.source.encode()).hexdigest()
core.cache=core.storage/('moving-'+core.key)
core.cache.mkdir(exist_ok=True,parents=True)


def options(sizes):
    return [(m,d,3,5,(m+2)//2) for m in sizes for d in range(5,m)]


if __name__=='__main__':
    sizes=[int(x) for x in sys.argv[1:]]
    if sizes:
        core.execute(options(sizes))
    else:
        core.execute(options(range(11,19)),core.base/'moving-five-checks.txt')
