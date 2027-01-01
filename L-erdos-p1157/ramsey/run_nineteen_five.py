"""Additional branch inequalities for k=19. Reuse the m=16 tests at k=18."""
from run_capped_five import base,execute
import sys
params={11:(1,4,7),12:(1,3,9),13:(1,2,9),14:(1,2,9),15:(2,4,9),17:(2,2,9),18:(5,2,9)}


def options(sizes):
    return [(m,d,*params[m]) for m in sizes for d in range(5,m)]


if __name__=='__main__':
    sizes=list(map(int,sys.argv[1:]))
    if sizes:
        execute(options(sizes))
    else:
        execute(options(sorted(params)),base/'nineteen-five-checks.txt')
