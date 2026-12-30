"""Generate all maximally spanning internal triple families for the fan test.
Canonical labelling is used only to merge isomorphic labelled copies.
"""
from pathlib import Path
from itertools import combinations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_triples import canonical


def children(H):
    n=len(H)+3
    shadow={e for b in H for e in combinations(b,2)}
    for x,y in combinations(range(n),2):
        if (x,y) not in shadow:
            yield H+((x,y,n),)


def main(limit):
    folder=Path(__file__).resolve().parent/'tmp'/'cores_v1'
    folder.mkdir(exist_ok=True,parents=True)
    for m in range(2,limit+1):
        output=folder/f'{m}.txt'
        if output.exists():
            layer=[tuple(tuple(ord(c)-97 for c in e) for e in line.split())
                   for line in output.read_text().splitlines()]
        else:
            if m==2:
                layer=[((0,1,2),(0,3,4))]
            else:
                layer=sorted({canonical(J) for H in layer for J in children(H)})
            temp=output.with_suffix('.next')
            temp.write_text(''.join(' '.join(''.join(chr(97+i) for i in e) for e in H)
                                    +'\n' for H in layer))
            temp.replace(output)
        print(m,len(layer),flush=True)


if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 7)
