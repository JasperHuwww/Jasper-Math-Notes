from collections import deque
from math import gcd
q=2145
def search(s,c,a=3,b=2):
 lab=[[c if gcd(x,q)==1 else 0 for x in range(q)] for _ in range(2)]
 lab[1][1]=0
 active=deque([(0,1,s)]+[(r,x,c) for r in range(2) for x in range(2,q) if lab[r][x]])
 ct=0
 while active:
    r,u,p=active.popleft()
    if u!=1 and lab[r][u]!=p:continue
    d=1+(u==1)
    if p<=0:return None
    while p*d**a<b*c:
        v=(2*d*u-1)%q
        w=(p*d**a)//b
        ct+=1
        if ct>1000000:return None
        if w<lab[1-r][v]:
            if w==0:return None
            lab[1-r][v]=w
            if v!=1:active.append((1-r,v,w))
        d+=1
 js=[[0]*q for i in range(2)]
 for r in range(2):
    for x,p in enumerate(lab[r]):
        if not p: continue
        if x==1:p=s
        d=1+(x==1)
        while p*d**a<b*c:
            assert b*lab[1-r][(2*d*x-1)%q]<=p*d**a
            d+=1
        js[r][x]=d
 return lab,js
if __name__=="__main__":
 for k in range(21):
    s=1<<k
    for m in [23,24,25,26,28,30,35]:
        c=s<<m
        t=search(s,c)
        if t and t[0][0][1]>=s<<23:
            print("success",s,c,t[0][0][1],max(t[1][0]),sum(sum(x) for x in t[1]))
            break
    if t and t[0][0][1]>=s<<23:break
