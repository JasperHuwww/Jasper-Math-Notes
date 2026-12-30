# P1055 — rigidity of small multipliers and the periodic sieve

Local follow-up to [the orbit equivalences](orbit-chain-reduction-2026-12-27.md)
and proof idea #8233, node `p1055_orbit_product_cover` v1. The full problem
remains open. Index from the largest prime downwards throughout:

    u(i) + 1 = a(i) u(i+1),   0 ≤ i < s.

An admissible word has a choice of nonzero residues at every vertex satisfying
the equations modulo each prime p, with the choice allowed to depend on p.
An actual prime chain passes this test for each p smaller than its least term.
Admissibility alone says nothing about whether all terms can be prime together.

## 1. Alphabet {2,4,6} [local Lean 4.36 proof]

[OrbitSmall.lean](code/OrbitSmall.lean), theorem `OrbitChain.Small.rigid`.
If all primes exceed 19 and s ≥ 51 then a(i) = 2 for i+3 ≤ s. The last two
edges may be different. The axiom report contains only propext, Classical.choice
and Quot.sound. The finite computations use `decide +kernel`. No Host check.

Write u(0)+Cᵢ = Dᵢu(i), starting at D₀=1, C₀=0. Update C by C+D and D by Da.
Modulo 3 a term of residue 1 allows 2 or 4, with next residue 1 or 2 respectively.
A term of residue 2 forces 6, then either residue. For p in {5,7,11,13,17,19},
p never divides D. Every marked bit Cᵢ mod p forbids one value of −u(0).
An entirely marked mask is a contradiction. The kernel checks that no path
starting with 6 reaches 51 steps and none starting with 4 reaches 48.
After the first 2, the new residue mod 3 is 1, so at length 51 the second step
must also be 2. The word 2,2,4 cannot extend to five edges by the tests at 3
and 5. The word 2,2,6 already fails at 3. Induction now forces the prefix.

## 2. Alphabet {2,4,6,8} [two exhaustive programs, outside Lean]

For s ≥ 220 and all primes > 221, every such word has the form

    L  2^(s−4)  R      (the middle denotes repetitions)
    L ∈ {22,82,68},    R ∈ {22,24,28,46}.

In particular there are at most four non-doubling edges. Proof by computation
at length 220, followed by overlapping all length-220 windows. The following
two enumerations independently force every central position. The first also
prints all possible ends. Both count pairs of a word and a compatible
mod-3 residue at the small end. Residue ambiguity at 46 explains 15 vs 12.

* [Descending](code/orbit_eight.cpp) uses the Cᵢ masks above, adding the option
  8 at residue 1. Products and offsets are kept modulo the product of the
  primes 5 through 43. Final candidates undergo direct residue propagation for
  every prime from 47 through 221.
* [Ascending](code/orbit_eight_reverse.cpp) starts at b and iterates x ↦ ax−1.
  If x = Db−C then the forbidden seed is C/D. Each step adds the reciprocal of
  the new product to this residue. The final pass reconstructs the descending
  offsets independently. In both programs the modulus is 43#/6, so even eight
  times the modulus fits in 64 bits.
* Both visited 2,295,005,965 states through depth 220. Both retained 357 pairs
  after sieving through 43 and 15 after the remaining primes. The union of
  positions allowing non-2 was {0,1,218,219}. No prime p>221 can exclude a
  length-220 word since the 221 terms forbid at most 221 residues.

The 12 end combinations remain locally admissible at every length s ≥ 220.
For odd p other than 7,41 take the interior terms equal to 1. Above the middle,
the only additional values needed are 7 and 41. Below, for R=24,28,46, one may
use b=1/2,1/4,1/4 respectively. The intermediate term in 46 is 1/2. For p=2
use all ones. At 7 and 41, x ↦ 2x−1 has period dividing 3 and 20 respectively.
[orbit_local_test.py](code/orbit_local_test.py) checks all phases after a full
period, which suffices since the subsequent interior residues repeat.

Consequence for arbitrary paths: cut at each multiplier ≥10. If there are r
such steps, at most r + 219(r+1) edges can be non-2. More precisely some
uninterrupted doubling run has length ≥ ceil((s−r)/(r+1))−4 whenever
s−r > 219(r+1). This gives a direct link between rare large jumps and long
doubling runs. The product bound alone does not ensure rare jumps.

## 3. Exact sieve for repeating words [paper proof and computation]

Consider a primitive period of t even ratios, with D=∏aᵢ and C=∑_{i<t}Dᵢ.
One full upward cycle sends x to Dx−C. Rotate to start at each vertex i.
The rational fixed values cᵢ/e in lowest terms all have the same denominator
e, since e divides D−1 and each aᵢ divides D. They satisfy

    c₀/e = C/(D−1),    cᵢ+e = aᵢ cᵢ₊₁.

Here cᵢ and e are odd. Unless every multiplier is 2, 0<cᵢ<e by the geometric
sum bound. Repeating the word can survive every fixed prime only if:

1. For p dividing e, the full-period map mod p is a translation. If p does
   not divide C, every orbit hits zero. Hence e·rad(e) divides D−1.
   When the translation vanishes, the offsets Cᵢ must omit some residue mod p.
2. For p dividing D, one period resets to the rational fixed value modulo p.
   Thus gcd(cᵢ,D)=1 for every i. Consequently the entire part of cᵢ+e supported
   on primes dividing D must be aᵢ. This determines the next numerator uniquely
   and makes an exhaustive scan possible without enumerating all words.
3. If p divides neither D nor e, the rational cycle works unless some cᵢ
   vanishes. In the latter case set z=e·u(0)−c₀. A full cycle multiplies z by D.
   The forbidden values over all cycles form {−Dᵢcᵢ} times the subgroup generated
   by D. Check that the union misses some residue. For h=ordₚ(D), raising to
   the h-th power labels cosets exactly (including zero as a separate label).

These are also sufficient, by choosing a surviving periodic residue orbit
for each prime. In particular any rejected word dies after at most p+1 full
periods at the rejecting prime p, counting a possible initial reset.

### K=1 and periods at most 12

For a miss with K=1, 2^s ∏aᵢ < 2^m ≤ 16^s. With a fixed repeated pattern
this forces D ≤ 8^t asymptotically. This bound also suffices to restrict the
search when the pattern varies with s: for s=kt+r, D^k < 8^(kt+r), 0≤r<t.
Thus for fixed t and large k, the integer D is at most 8^t.

[period_scan.cpp](code/period_scan.cpp) loops over D=2^t j with j≤4^t. An
odd prime-square sieve gives all e dividing (D−1)/rad(D−1). For each e>1 try
each possible least cᵢ and use step 2 above. An earlier return to that least
numerator would shorten the primitive period. The scan omits the pure word,
and t=1 with a>2 always dies at a prime dividing a−1.

For t=2,...,12 the counts surviving the necessary conditions were
1, 1, 3, 1, 5, 8, 15, 70, 80, 105, 277. All 566 were rejected by
[period_check.py](code/period_check.py). Direct propagation of nonzero residues
independently confirmed each rejection, with rejecting primes and counts
3:344, 5:208, 7:8, 11:2, 13:1, 17:1, 71:1, 197:1. The independent recheck
validates the listed rejections. Completeness still depends on the scan.
This only excludes short periodic mixed patterns for K=1.

### A mixed family that survives all fixed primes

For larger K take the repeating descending word (2,122). Its upward cycle
is x ↦ 244x−3, with fixed pair 1/81,41/81. These residues work at every
prime except 3 and 41. At 3 use ones. At 41 start with x=2. Under each cycle
x+1 is multiplied by −2. Since (−2)^20 = 1 and 3^20 = −1 mod 41, x+1
never equals 0 or 1. The intermediate term 122x−1 = −(x+1) also survives.
For any chosen finite set of primes the CRT combines these local seeds.
The multiplier budget allows this pattern at K=2 (take m=8s, even s).
This shows why a fixed finite sieve cannot exclude all mixed patterns.
It supplies no all-prime path of growing length.

## Reproduction

In the code directory use the Lean environment of the previous handoff.
The command sequence uses a temporary output directory. The periodic scan
keeps deterministic atomic JSON shards and can resume in the same directory.

```bash
set -e
"$lean436" OrbitSmall.lean
out=$(mktemp -d)
for f in orbit_eight orbit_eight_reverse period_scan
do
  clang++ -O3 -std=c++17 "$f.cpp" -o "$out/$f"
done
"$out/orbit_eight" 220 12 3000000000 > "$out/descending.txt"
"$out/orbit_eight_reverse"
python3 -B period_check.py "$out/period_scan" "$out/shards" 12
python3 -B orbit_local_test.py "$out/shards"
```
