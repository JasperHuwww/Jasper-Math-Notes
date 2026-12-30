import sys,itertools
src=open(__file__.replace('lev.py','germ.py')).read().split("nonid=")[0]
exec(src)
nonid=[x for x in range(1,q) if x!=1]
half=int(sys.argv[5]) if len(sys.argv)>5 else 5   # letters per side
def word(letters,startM):
    h=[1]+[0]*(N-1); useM=startM
    for l in letters:
        g=m(l) if useM else K(l)
        h=comp(h,g); useM=not useM
    return h
# left: starts with M, right: starts with K, same number of letters -> relation word of length 2*half alternating
Ls=[{} for _ in range(N+1)]
for t in itertools.product(nonid,repeat=half):
    h=tuple(word(t,True))
    for nn in range(1,N+1): Ls[nn][h[:nn]]=Ls[nn].get(h[:nn],0)+1
cnt=[0]*(N+1)
for t in itertools.product(nonid,repeat=half):
    h=tuple(word(t,False if half%2==1 else False))
    for nn in range(1,N+1): cnt[nn]+=Ls[nn].get(h[:nn],0)
tot=len(nonid)**(2*half)
print('p',p,'Q',q,'letters/side',half,'total',tot,' counts by truncation level n=1..N:',cnt[1:])
