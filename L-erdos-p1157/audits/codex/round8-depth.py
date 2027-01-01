"""Exhaust all nonempty subsets for several small depth inequalities."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations

def edges(H,t):
    # Explicit graph on angles, testing pairs of projected sets directly.
    at=defaultdict(list)
    for i,j in combinations(range(len(H)),2):
        k=len(H[i]&H[j])
        assert k<t
        if k==t-1:
            at[i].append(j)
            at[j].append(i)
    active=set()
    pending=[(0,1)]
    while pending:
        i,j=sorted(pending.pop())
        if (i,j) in active:continue
        active.add((i,j))
        for a,b in [(i,j),(j,i)]:
            for c in at[a]:
                if (H[c]&H[b])-H[a]:pending.append((a,c))
    return active

def layer(H,t,latest):
    V=frozenset.union(*H)
    L=[]
    for T in combinations(sorted(V),t):
        if not latest.intersection(T) or any(set(T)<=B for B in H):continue
        C=frozenset(T+(max(V)+1+len(L),))
        # Test eligibility by actually adjoining the block on its own.
        if any(j==len(H) for i,j in edges(H+[C],t)):L.append(C)
    return L

def test(H,L,t,D,full):
    graph=edges(H+L,t)
    a=len(H)
    assert {(i,j) for i,j in graph if j<a}==edges(H,t)
    inner=[0]*len(L)
    past=[0]*len(L)
    for i,j in graph:
        if j<a: continue
        if i<a:past[j-a]+=1
        else:inner[j-a]|=1<<(i-a)
    n=1<<len(L)
    cn=[0]*n
    size=[0]*n
    equal=[]
    for x in range(1,n):
        j=x.bit_length()-1
        rest=x^(1<<j)
        cn[x]=cn[rest]+past[j]+bin(rest&inner[j]).count("1")
        size[x]=size[rest]+1
        gap=D.numerator*size[x]-D.denominator*cn[x]
        assert gap>=0
        if gap==0:equal.append(x)
    assert equal==([n-1] if full and L else [])
    return n-1,len(equal)

if __name__=="__main__":
    assert __debug__
    for t in (2,3):
        H=[frozenset(range(t+1)),frozenset(list(range(t-1))+[t+1,t+2])]
        V=H[0]|H[1]
        A=layer(H,t,V)
        D=Fraction(t+1)
        assert len(A)==2*t*(t-1)
        print("first layer",t,len(A),test(H,A,t,D,True))
        if t==2:
            D=t+1+t*D/(t+2*(t-1)*D)
            tests=equals=0
            for i in range(1,1<<len(A)):
                J=[B for j,B in enumerate(A) if i>>j&1]
                L=layer(H+J,t,frozenset.union(*J)-V)
                a,b=test(H+J,L,t,D,len(J)==len(A))
                tests+=a
                equals+=b
            print("second layer",t,tests,equals)
