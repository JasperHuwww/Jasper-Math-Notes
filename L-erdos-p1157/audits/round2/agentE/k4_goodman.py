# Check the exact identity  3*L_mono = 6*A_mono - n(n-1)(n-3)/4  for 2-coloured STS(n)
# (L_mono = monochromatic loose triangles, A_mono = monochromatic angles), which gives the
# elementary k=4 case: mean j over mono angles >= 2 > 1.
import sys, random
sys.path.insert(0, '.')
from ambient import stinson
from check_components import analyse
rng = random.Random(11); bad = 0; cnt = 0; minratio = 9
for n in [7, 9, 13, 15, 19, 21, 25, 27, 31, 33, 37]:
    for rep in range(4):
        S = stinson(n, rng)
        for p in [0.5, 0.3, 0.1, 0.0]:
            c = [rng.random() < p for _ in S]
            L = A = 0; j2 = 0
            for col in (False, True):
                H = [S[i] for i in range(len(S)) if c[i] == col]
                if len(H) < 2: continue
                ang, joins, tri, comps, cov = analyse(H)
                L += len(tri); A += len(ang); j2 += sum(1 for a in joins if len(joins[a]) >= 2)
            cnt += 1
            if 4 * 3 * L != 4 * 6 * A - n * (n - 1) * (n - 3): bad += 1
            if A: minratio = min(minratio, 3 * L / A)
print("cases", cnt, "identity failures", bad, "min mean j over mono angles", round(minratio, 3))
