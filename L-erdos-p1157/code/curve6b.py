# Sample length-6 words with letters in F_27^* (s0=1); flag words whose fibre contains a curve:
# for 3 random e in F_{3^12}, P1(e,.) and P2(e,.) have a common root u1 other than the spurious u1=t1/s1 (if t1/s1 in F_9).
import sys, random, itertools, time
import flint
p=3; J=12; seed=int(sys.argv[1]); nsamp=int(sys.argv[2]); random.seed(seed)
F=flint.fq_default_ctx(p,J); PR=flint.fq_default_poly_ctx(F); X=PR.gen()
P2_,P3_=p*p,p**3; ee=P2_-p; Q=p**J
g=F.gen(); z=g**((Q-1)//26); F27s=[z**i for i in range(26)]
assert len(set(str(a) for a in F27s))==26
def rev(f,d):
    c=f.coeffs(); c=c+[F.zero()]*(d+1-len(c)); return PR(c[::-1])
def scal(c,e):
    out=[]; pw=F.one()
    for a in c: out.append(a*pw); pw=pw*e
    return PR(out)
es=[F.random_element() for _ in range(3)]
U=(X-X**P2_)**(p-1)
def test(S,T):
    N=[U*(T[i]-S[i]*X) for i in range(3)]; D=[(T[i]-S[i]*X**P2_)**p for i in range(3)]
    Nt2=rev(N[2],P3_); Dt2=rev(D[2],P3_); ntc=Nt2.coeffs(); dtc=Dt2.coeffs(); N1u=N[1]*X**ee
    c1=T[1]/S[1]; spur = (c1**9==c1)
    hits=0
    for e in es:
        f1=N[1]*D[0](e)-D[1]*(N[0](e)*e**ee)
        f2=scal(ntc,e)*D[1]-N1u*scal(dtc,e)
        gg=f1.gcd(f2)
        if spur:
            while gg.degree()>0 and gg(c1)==0: gg=gg.exact_division(X-c1) if hasattr(gg,'exact_division') else divmod(gg,X-c1)[0]
        if gg.degree()>0: hits+=1
    return hits
t0=time.time(); res={}
cnt=[0]*4; hitw=[]
for it in range(nsamp):
    word=(0,)+tuple(random.randrange(26) for _ in range(5))
    S=[F27s[word[0]],F27s[word[2]],F27s[word[4]]]; T=[F27s[word[1]],F27s[word[3]],F27s[word[5]]]
    h=test(S,T); cnt[h]+=1
    if h==3: hitw.append(word)
print('samples',nsamp,'hit-count histogram (#e of 3 with genuine common root):',cnt,'time',round(time.time()-t0))
open(f'curve6b_{seed}.txt','w').write('\n'.join(' '.join(map(str,h)) for h in hitw))
