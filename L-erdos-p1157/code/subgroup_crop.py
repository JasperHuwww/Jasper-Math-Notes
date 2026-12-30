"""Best closed P with <= k rows, cols, symbols inside a larger group table G:
choose random k-subsets R, C, S of G, crop (cells with symbol outside S forbidden), anneal."""
import sys, random, subprocess
A = '/private/tmp/claude-1429503521/s/725946816289/scratchpad/anneal'
def load(p): return [list(map(int, l.split())) for l in open(p) if l.strip()]
name, k, trials, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
T = load(f'out/table_{name}.txt'); N = len(T); rng = random.Random(seed); best = (0, None)
for t in range(trials):
    R = rng.sample(range(N), k); C = rng.sample(range(N), k)
    # pick S as the k symbols occurring most in R x C (ties random)
    cnt = {}
    for x in R:
        for y in C: cnt[T[x][y]] = cnt.get(T[x][y], 0) + rng.random() * 1e-3 + 1
    S = sorted(cnt, key=lambda s: -cnt[s])[:k]; lab = {s: i for i, s in enumerate(S)}
    path = f'/private/tmp/claude-1429503521/s/725946816289/scratchpad/crop_{name}_{seed}.txt'
    with open(path, 'w') as f:
        for x in R: f.write(' '.join(str(lab.get(T[x][y], -1)) for y in C) + '\n')
    out = subprocess.run([A, str(k), '3000000', str(t + 1), '3.0', '0.05', '2', path], capture_output=True, text=True).stdout
    tri = int(out.split('best_tri=')[1].split()[0])
    if tri > best[0]: best = (tri, out)
print(f'{name} k={k}: best tri {best[0]}')
open(f'out/crop_{name}_k{k}.txt', 'w').write(best[1])
