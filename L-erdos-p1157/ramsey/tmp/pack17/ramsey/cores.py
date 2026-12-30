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


def write_layer(path,layer):
    temp=path.with_suffix('.next')
    temp.write_text(''.join(' '.join(''.join(chr(97+i) for i in e) for e in H)
                            +'\n' for H in layer))
    temp.replace(path)


def read_layer(path):
    return [tuple(tuple(ord(c)-97 for c in e) for e in row.split())
            for row in path.read_text().splitlines()]


def main(limit):
    folder=Path(__file__).resolve().parent/'tmp'/'cores_v1'
    folder.mkdir(exist_ok=True,parents=True)
    for m in range(2,limit+1):
        output=folder/f'{m}.txt'
        if output.exists():
            layer=read_layer(output)
            assert all(len(H)==m and all(len(e)==3 for e in H) for H in layer)
        else:
            if m==2:
                layer=[((0,1,2),(0,3,4))]
            elif m<10:
                layer=sorted({canonical(J) for H in layer for J in children(H)})
            else:
                start=0
                merged=set()
                while start<len(layer):
                    end=min(start+250,len(layer))
                    batch=folder/f'core-{m}-{start}-{end}.txt'
                    if not batch.exists():
                        sub=sorted({canonical(J) for H in layer[start:end] for J in children(H)})
                        write_layer(batch,sub)
                    merged.update(read_layer(batch))
                    start=end
                layer=sorted(merged)
            write_layer(output,layer)
        print(m,len(layer),flush=True)


if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 7)
