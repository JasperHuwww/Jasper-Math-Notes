import sys
mod=int(sys.argv[2])
def reducible(word):
    # alternating-sign cyclic word: letter j has sign (-1)^j ; free reduction of cyclic word with classes mod 'mod'
    st=[]
    for j,a in enumerate(word):
        tok=(a%mod, 1 if j%2==0 else -1)
        if st and st[-1][0]==tok[0] and st[-1][1]==-tok[1]: st.pop()
        else: st.append(tok)
    # cyclic reduction
    while len(st)>=2 and st[0][0]==st[-1][0] and st[0][1]==-st[-1][1]: st=st[1:-1]
    return len(st)==0
ws=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
non=[w for w in ws if not reducible(w)]
print('hits',len(ws),'projectively-free-reducible',len(ws)-len(non),'NON-trivial',len(non))
for w in non[:20]: print(' ',w)
