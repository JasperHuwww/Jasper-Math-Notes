from parity import search
from pathlib import Path
V,J=search(1,1<<23)
assert V[0][1]==1<<23 and V[1][1]==0
def pack(name,values):
    b=max(values).bit_length()
    z=sum(v<<(b*i) for i,v in enumerate(values))
    assert b*len(values)<65536
    return f"def {name} (x : ℕ) := ({hex(z)} >>> ({b}*x)) % {1<<b}"
data='\n'.join(pack(tag+str(i),l) for tag,ls in [('v',V),('j',J)] for i,l in enumerate(ls))
Path('parity.inc').write_text(data)
print('threshold',V[0][1],sum(sum(t) for t in J))