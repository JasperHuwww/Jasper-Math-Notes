# P1055 weighted prime paths, coefficient 768

Import `OrbitParityGain` and use the namespace
`OrbitChain.Spacing.ReturnCost.Duration.Parity`.
This is a local Lean 4.36.0 result. It uses no Artin, Hooley, ERH or GRH input.
It does not settle the original product-cover problem and has no ProofMesh Host receipt.

## Exact conclusions

Let U(0)=1, U(n+1)=2^U(n), and L(r)=min{n | r≤U(n)}.
For a prime p of class r with r≥2, put d=max(0,L(r)−5).

| Theorem | Strict lower bound on p |
| --- | --- |
| class_768, expanded_768 | 2^(r+1+768d) |
| class_772 | 2^(r+1+max(0,772d−4)) |
| class_plus768, for r>187254 | 2^(r+1+768+772 max(0,L(r)−6)) |
| class_after_cutoff, for r>187254 | 2^(r+1+768) |

The two uniform bounds agree at d=0 and d=1. The second gains 4(d−1)
more bits when d≥2. The Lean subtraction is natural subtraction.
The expanded theorem spells out both the recursive class predicate and
the tower inverse. The descent_768, descent_772, descent_plus768 and
descent_finite statements use the index convention of Descent.

For 0≤W≤768 the theorem class_finite gives p>2^(r+1+W) when
r>cutoff(W). The tests in checkpoints and finalCutoff give

    W             12    44    132    388    478    644    760    764    768
    cutoff(W)     58   779   7289  48984  74187 152761 183407 185047 187254

All cutoffs are sufficient. No optimality is claimed.

## Proof and numerical checks

A run is a sequence of steps x ↦ 2x−1. For i<j, E is the product
of the jump multipliers d in x ↦ 2dx−1, w=floor(log₂ E), and
M=j−i+inner L i j counts all steps from the end of run i to the
start of run j. Runs may be empty. We retain the original one-phase
certificates from OrbitDurationData and improve one case.

Suppose the two end runs have length at least 11 and E<8192.
The old bound gives M≤16. Their residues are 1 modulo 2145 by
the Sweep divisibilities, with the sentinel case handled explicitly.
An intermediate run at residue 1 would incur at least 540 on both
sides, impossible since 540²>8192. A pure step cannot first hit 1
from a different residue because 2145 is odd.

Use even and odd labels V₀ and V₁ on the units modulo 2145.
At phase r a step from u to z satisfies

    2 V_{1−r}(z) ≤ d³ V_r(u).

For the first departure from 1 use source 1 and d≥2. Ordinary source
states exclude 1. The two labels are bounded by 2²³. For each state a
verified threshold J with J³ times the source at least 2²⁴ covers the
infinite tail. The kernel checks all smaller admissible transitions.
The telescope gives 2^M V_{M mod 2}(1) ≤ E³. If M=16 then
V₀(1)=2²³, so 2³⁹ ≤ E³ < 8192³ = 2³⁹. This proves cap12.
The argument needs the previous M≤16 bound and excludes precisely its
even endpoint. It claims no bound on odd returns from V₁(1)=0.

For an interval whose end runs dominate the interior, G(w) bounds M
and H(w) bounds the smaller endpoint. At a maximal interior run of
height h, both child spans are bounded by the appropriate side table.
The change is side(12,h)≤15 for h≥11. The induction checks the
largest h in each band cut at 3, 9 and 11. It carries the older
Flank.I estimate for w<16. The superadditive T=G+H+[w=8]
then bounds all steps outside a single maximal run in any interval.

Weights 16 through 385 use a checked prefix of 1,277 Sweep primes.
Weights 386 through 764 use the old Flank.stock at certified indices.
Each of the last two bands uses one disjoint extension of an older
stock. The final exponent requirement is G(w)+w+1.

| Weights | Old index | Old exponent | Extra primes | Extra exponent | Required at right end |
| --- | ---: | ---: | ---: | ---: | ---: |
| 765–767 | 625 | 63736 | 74 | 1248 | 64984 |
| 768–771 | 644 | 65268 | 36 | 608 | 65875 |

Index 635 plus 47 primes supplied only 64190+793=64983 in the first
band. Replacing the split point preserves the terminal prime 120829.
Constant H across each band keeps the bound nondecreasing. Extending
the generation limit from 121547 to 122149 raises the available
Sweep prime count from 4288 to 4312. The two extensions are applied
separately. Their lists are not multiplied together.

    w           G         H         T
    767      64216    120827    185043
    771      65103    122147    187250

The trim lemma loses two edges and adds at most three to the floor
of the normalized price logarithm. Thus cutoff(W)=T(W+3)+4.
The first block buys 768 bits. Subsequent blocks buy 772 bits.
The seed estimate and tower induction yield class_772, which implies
class_768 by the elementary inequality 768d≤max(0,772d−4).

## Reproduction

The package includes 41 unchanged source dependencies and 10 new modules
listed in new.txt. The new files can coexist with OrbitDurationGain.
Only copy the files in new.txt when integrating into the current research
tree. No external theorem file is required beyond Lean and Mathlib.

To verify from the unpacked sources, use Python 3 and Lean 4.36.0 with
the matching Mathlib dependencies. The build script accepts LEAN_BIN
and MATHLIB_PACKAGES. The latter is the directory containing mathlib
and its sibling packages, each with a .lake/build/lib/lean subtree.

    shasum -a 256 -c SHA256SUMS
    python3 -B duration_check.py
    python3 -B packed_check.py
    python3 -B build.py

The default build resolves the dependency order and builds all 51 files
serially. With the verified base objects already present, the shorter
command is `python3 -B build.py OrbitDurationParity --new`.
The saved verification.log covers the 10 new modules. The local verification
used the cached base and repeated compilation of the new modules in
a separate directory. The optional Coexist.lean probe requires the earlier
OrbitDurationGain build, which is not imported by the new result.

The standard-library Python scripts are checks and generators only.
duration_check.py computes exact prefixes and also runs a direct
first-return DP. packed_check.py independently decodes the Lean fields
and tests the padded table actually used in the proof. It checks 1,193,512
ordered split and height combinations and 5,793 two-phase transitions
below their verified tail thresholds.

In a scratch copy, make_labels.py, make_parity.py and make_grid.py
regenerate OrbitDurationData.lean, parity.inc, OrbitParityNumbers.lean
and stock.inc. The two .inc files are the embedded sections of
OrbitDurationParity.lean and OrbitParityStock.lean. Regeneration is
optional. Lean checks the supplied constants directly.
