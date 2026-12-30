# Small check: build p upward (x -> m*x-1, least even m with prime result, m < x so x = P+(p+1)),
# then test the exact node conditions for B=8 on the real trajectory.
import random
def mr(n):
    if n < 4: return n in (2, 3)
    if n % 2 == 0: return False
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
lg = lambda x: x.bit_length()-1          # Nat.log 2
B = 8
rnd = random.Random(1)
q = rnd.getrandbits(120) | (1 << 119) | 1
while not mr(q): q += 2
chain = [q]
for _ in range(12):
    m = 2
    while not mr(m*chain[-1]-1): m += 2
    chain.append(m*chain[-1]-1)
for top in range(1, len(chain)):
    traj = chain[top::-1]                 # traj[s] = f^[s] p, p = chain[top]
    L = lg(traj[0]); y = [lg(v) for v in traj]
    for t in range(len(traj)):
        ok = (2*(B*t+2) <= L and L < 4*B*(t+1)+4 and L+4 <= 2*y[t]
              and all(traj[s] >= 5 and y[s]+2*B*s <= y[t]+2*B*t for s in range(t+1)))
        if ok: print(f"WITNESS B={B}: L={L}, t={t}, y={y[:t+1]}, multipliers={[(traj[s]+1)//traj[s+1] for s in range(t)]}")
