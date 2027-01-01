"""Nineteen-block positive controls including the transition to unrestricted moves."""
from array import array
from collections import Counter
from pathlib import Path
from random import Random
import subprocess
from tempfile import TemporaryDirectory
from run_twenty_five import core
from check_eighteen_pruning import harness,mask
from check_flag_survival import state
from check_joint_insertions import candidates

rng=Random(1510)
stats=Counter()


def grow(d):
    H=[{0,1,2,3,4},{0,1,2,5,6}]
    while len(H)<19:
        A,F=state(H,4,1)
        deg=Counter(v for pair in A for v in pair)
        choices=[]
        for T in sorted(candidates(H,F),key=sorted):
            hits={i for i,B in enumerate(H) if len(T-B)==1 for x in T-B if (i,x) in F}
            if (0 in hits)!=(len(H)<=d):
                continue
            if len(hits)>d or any(deg[i]>=d for i in hits):
                continue
            choices.append((len(hits)+rng.random()*2,sorted(T)))
        if not choices:
            return None
        H.append(set(max(choices)[1])|{len(H)+5})
    return H


def neighbours(A,i):
    return {a if b==i else b for a,b in A if i in (a,b)}


def exact(H,A):
    # Compute supports of ALL subsets, irrespective of prefix tightness.
    n=len(H)
    blocks=list(map(mask,H))
    nb=[mask(neighbours(A,i)) for i in range(n)]
    avoid=[mask(B|set().union(*(E for E in H if len(E&B)==3))) for B in H]
    seen=[0]*n
    unions=array('I',[0])*(1<<n)
    for s in range(1,1<<n):
        i=(s&-s).bit_length()-1
        z=unions[s]=unions[s^(1<<i)]|blocks[i]
        j=bin(s).count('1')
        if j==1:
            continue
        assert bin(z).count('1')>=j+5
        if bin(z).count('1')!=j+5:
            continue
        hit=[i for i,b in enumerate(nb) if s>>i&1 and b&s]
        if not hit:
            for i in range(n):
                if s>>i&1:
                    avoid[i]|=z
        elif j<=1+n//2:
            for i in hit:
                seen[i]|=z
    stats['subset unions']+=(1<<n)-1
    return sum(bin(p&~q).count('1') for p,q in zip(seen,avoid))


def sample(d):
    H=None
    for _ in range(10):
        H=grow(d)
        if H:
            break
    assert H
    A,_=state(H,4,1)
    assert len(neighbours(A,0))==max(len(neighbours(A,i)) for i in range(19))==d
    value=15*19-6*len(A)+11*exact(H,A)
    key=min(d,11)
    tests=[]
    for q in range(2,20):
        K,F=state(H[:q],4,1)
        assert K=={(i,j) for i,j in A if j<q}
        inputs=[]
        for i,E in enumerate(H[:q]):
            N=neighbours(K,i)
            inputs.extend((mask(E),len(N),mask(x for j,x in F if i==j),mask(N)))
        pure=[]
        U=set().union(*H[:q])
        for j in range(q,19):
            T=H[j]&U
            if len(T)!=4:
                continue
            if (q<=key or key<11) and ((0,j) in A)!=(q<=key):
                continue
            pure.append(mask(T))
        assert q==19 or pure
        for sign in ([1] if q<19 else [1,0]):
            tests.append([19,key,11,value+sign,10,q,sign,*inputs,len(pure),*pure])
            stats['terminal' if q==19 else 'continuations']+=1
            if q>=12 and q<19 and key==11:
                stats['open']+=1
    return tests


if __name__=='__main__':
    tests=[]
    for d in range(5,19):
        tests.extend(sample(d))
    header=core.source.split('int main(')[0]
    assert header.count('bonus==14')==header.count('if(41*twice<=204*M+153*(native-1))return false;')==1
    header=header.replace('bonus==14','true').replace('if(41*twice<=204*M+153*(native-1))return false;','')
    with TemporaryDirectory(dir=core.storage) as td:
        folder=Path(td)
        (folder/'pruning.hpp').write_text(header)
        cpp=folder/'test.cpp'
        exe=folder/'test'
        cpp.write_text(harness)
        subprocess.run(['clang++','-std=c++17','-O2',str(cpp),'-o',str(exe)],check=True)
        subprocess.run([str(exe)],input=''.join(' '.join(map(str,row))+'\n' for row in tests),text=True,check=True)
    print(core.key,dict(stats))
