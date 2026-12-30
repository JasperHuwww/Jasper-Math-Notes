# Greedy infinite sequence: a_{m+1} = least n > a_m with 2n and n + a_i squarefree for all i.
# Uses a squarefree sieve up to 2*LIM.
import sys, math
LIM=int(sys.argv[1])
M=2*LIM+2
sf=bytearray([1])*M
p=2
import itertools
# simple sieve of primes up to sqrt(M)
r=int(M**0.5)+1
isp=bytearray([1])*(r+1); isp[0]=isp[1]=0
for i in range(2,r+1):
    if isp[i]:
        for j in range(i*i,r+1,i): isp[j]=0
        for j in range(i*i,M,i*i): sf[j]=0
A=[]
n=1
checkpoints=[10**k for k in range(2,20)]
ci=0
while n<=LIM:
    if sf[2*n] and all(sf[n+a] for a in A):
        A.append(n)
    n+=1
    if n>=checkpoints[ci]:
        x=checkpoints[ci]; L=math.log(x); l=math.log(L)
        print(x,len(A), round(len(A)/(L*l)**2,3), round(len(A)/(L*L*l),3), round(len(A)/L**2,3))
        ci+=1
print(A[:40])
