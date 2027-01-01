"""Check the star neighbourhood construction by actual layers and member angles."""
from collections import defaultdict, Counter
from itertools import combinations
from check_general_depth import indexed_component, whole, next_counts, params

data=Counter()


def test(t,s,h):
    H,K=whole(t,s,h,False)
    l=s-1
    B,N,F,b,P=params(t,s)
    R=l*(B-1)
    intro={z:0 for z in H[0]|H[1]}
    levels=[0,0]
    V=defaultdict(set)
    parent={}
    deps={}
    for i in range(2,len(H)):
        old=H[i]&intro.keys()
        a=1+max(levels[intro[x]] for x in old)
        levels.append(a)
        V[a].add(i)
        deps[i]={intro[x] for x in old}
        parent[i]={intro[x] for x in old if levels[intro[x]]==a-1}
        intro.update({x:i for x in H[i]-old})
    A=defaultdict(set)
    lower=defaultdict(set)
    for i,j in K:
        if levels[i]==levels[j]:
            A[i].add(j)
            A[j].add(i)
        else:
            lower[j].add(i)
    for i in parent:
        if levels[i]<2:
            continue
        data['parents outside lower neighbours']+=len(parent[i]-lower[i])
        for j in A[i]:
            if j<i:
                continue
            assert parent[i]&parent[j]
            U=parent[i]|parent[j]
            assert len(U)<=2
            assert all(y in A[x] for x,y in combinations(U,2))
            data['horizontal pairs']+=1
        for j in lower[i]-parent[i]:
            assert any(g in A[j] or j in lower[g] for g in parent[i])
            data['indirect lower pairs']+=1

    def star(i):
        return {x for x in V[i] if 0 in lower[x]}

    def expand(U,i):
        return {x for x in V[i] if parent[x]<=U}

    def counts(U):
        a=sum(len(lower[x]) for x in U)
        b=sum(len(A[x]&U) for x in U)
        assert b%2==0
        return len(U),a+b//2

    def prefix_chain(U,i):
        seq=sorted(U)
        for h2 in range(i+1,i+1+d):
            pos={x:j for j,x in enumerate(seq)}
            total=expand(set(seq),h2)
            result=sorted(total,key=lambda x:(max(pos[p] for p in parent[x]),x))
            sizes={0,1,len(seq)//3,len(seq)//2,max(0,len(seq)-1),len(seq)}
            for end in sizes:
                prev=set(seq[:end])
                curr=expand(prev,h2)
                assert curr==set(result[:len(curr)])
                assert counts(curr)==next_counts(t,s,*counts(prev))
                data['prefix identities']+=1
            seq=result
        return seq

    stars={i:star(i) for i in range(1,h+1)}
    balls={i:V[i]&set().union(stars[i],*(A[x] for x in stars[i])) for i in stars}
    for i in stars:
        assert len(stars[i])==s*(B-1)*R**(i-1)
        if i>=2:
            assert all(len(parent[x])==1 and parent[x]<=stars[i-1] for x in stars[i])
            region=balls[i]|set().union(*(A[x] for x in balls[i]))
            assert all(parent[x]<=balls[i-1] for x in region)
            data['radius contractions']+=len(region)
    for d in range(1,h):
        for last in range(d+1,h+1):
            keep={0,1}
            for i in range(1,last+1):
                if i<=d:
                    U=V[i]
                else:
                    U=balls[i-d]
                    n,a=counts(U)
                    for j in range(i-d+1,i+1):
                        U=expand(U,j)
                        n,a=next_counts(t,s,n,a)
                        assert counts(U)==(n,a)
                        data['matrix checks']+=1
                assert all((lower[x]|parent[x]|deps[x])<=keep for x in U)
                assert stars[i]<=U
                keep.update(U)
            cut_seq=prefix_chain(balls[last-d],last-d)
            for size in {0,1,len(cut_seq)//4,len(cut_seq)//2,len(cut_seq)-1}:
                base=keep-set(cut_seq)
                I=sorted(base|set(cut_seq[:size]))
                set_I=set(I)
                sub=indexed_component([H[i] for i in I],t)
                assert {(I[i],I[j]) for i,j in sub}=={(i,j) for i,j in K if i in set_I and j in set_I}
                data['truncated families']+=1
            seq=sorted(keep)
            J=indexed_component([H[i] for i in seq],t)
            assert {(seq[i],seq[j]) for i,j in J}=={(i,j) for i,j in K if i in keep and j in keep}
            data['families']+=1
            data['proper cuts']+=int(len(keep)<2+sum(len(V[i]) for i in range(1,last+1)))
            data['induced angles']+=len(J)
    print(t,s,h,len(H),len(K),flush=True)


if __name__=='__main__':
    for t,s,h in [(2,2,6),(2,3,3),(3,2,3),(4,2,2),(3,3,2),(2,4,2),(5,2,2)]:
        test(t,s,h)
    print(dict(data))
