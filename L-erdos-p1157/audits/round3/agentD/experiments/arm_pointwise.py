# Agent D: exact-rational grid checks of the pointwise inequalities in arm quarter.
from fractions import Fraction as Fr
N=40
bad={'(6)':0,'(7a)':0,'(7b)':0,'(13)':0,'2(1-U)U^2':0}
As=[Fr(1,2),Fr(80,100),Fr(85,100),Fr(91,100),Fr(1)]
for i in range(N+1):
  U=Fr(i,N)
  if 2*(1-U)*U*U!=U/2-2*U*(U-Fr(1,2))**2: bad['2(1-U)U^2']+=1
  for j in range(N+1):
    V=Fr(j,N); t=U+V-1
    # (7): (U+V-1)_+ <= UV and <= 2V(U-1/2)_+ + 2U(V-1/2)_+
    if max(0,t)>U*V: bad['(7a)']+=1
    if max(0,t)>2*V*max(0,U-Fr(1,2))+2*U*max(0,V-Fr(1,2)): bad['(7b)']+=1
    for l in range(N+1):
      w=Fr(l,N)
      for A in As[:-1]:
        # (6) pointwise: t w <= A (t+w)_+ - (2A-1) t_+   for t in [-1,1], w in [0,1]
        if t*w > A*max(0,t+w)-(2*A-1)*max(0,t): bad['(6)']+=1
      if w<=min(U,V):
        for A in As:
          if t*w+abs(U-V)*w*w > A*max(0,t+w)-(2*A-1)*max(0,t): bad['(13)']+=1
print('violations on 41^3 exact grid:',bad)
