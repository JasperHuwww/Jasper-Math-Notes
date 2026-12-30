# P1055 orbit cover — exact reduction and a certified finite miss

Local handoff, 2026-12-27. This follows the [initial triage](orbit-product-cover-2026-12-27.md)
and [Claude's chain heuristics](heuristics-research.md) §§2–4.
Task `L-erdos-p1055`, node `p1055_orbit_product_cover`, open listing v1.
The asymptotic claim remains open. No lease, submission or remote verification.

## What is proved locally

[OrbitChain.lean](code/OrbitChain.lean) defines `OrbitChain.OrbitCover` using the
exact statement from the read-only listing (text comparison passed). In the
following table M = 2^m. A path has s steps and s+1 prime terms.

| Lean result | Meaning |
|---|---|
| `miss_iff_chain` | At fixed M, s, b there is a missed instance for some D,A iff there is a chain ending at b with the product bound below. |
| `orbit_cover_iff_exclusion` | The eventual quantifiers can be kept exactly when exchanging missed instances for bounded-product chains. |
| `orbit_cover_iff_sublinear` | OrbitCover holds iff for every positive integer K and all sufficiently large m, every prime path inside (M,M²) with u(i+1) ∣ (u(i) + 1) has K·s < m. |
| `orbit_cover_iff_uniform_drop` | Equivalently, set F(p) = P⁺(p+1), the greatest prime factor. For each integer K ≥ 1 and all sufficiently large m, every prime p < M² satisfies F^[s](p) ≤ M whenever m ≤ K·s. |

The last equivalence isolates one deterministic iteration. No choice of
orbit, auxiliary divisor, prime successor or terminal residue remains.
It does not prove that the uniform drop occurs.

### Proof outline

1. **Miss to chain.** Put xᵢ = f^[i](A), Hᵢ = gcd(D,xᵢ), uᵢ = (Db−xᵢ)/Hᵢ.
   Divisibility in the target detects a small prime divisor of uᵢ exactly.
   The size hypotheses give M < uᵢ < M². A missed orbit therefore gives primes.
   Here uₛ = b and u(i) + 1 = aᵢ·u(i+1), with aᵢ = Hᵢ₊₁/Hᵢ even and ≥ 2.
   Telescoping gives
   2^s · ∏ aᵢ < M. Only the divisibility part of nesting is used.
2. **Chain to miss.** Normalize H₀ = 1, Hᵢ = ∏_{j<i} aⱼ, D = Hₛ,
   Yᵢ = Hᵢuᵢ, xᵢ = Db−Yᵢ and A = x₀. Then Yᵢ₊₁ = Yᵢ + Hᵢ and
   Hᵢ₊₁ ≥ 2Hᵢ. Thus for i < j the gap satisfies
   0 < xᵢ−xⱼ ≤ Hⱼ−Hᵢ. Since every uᵢ > M > D is prime, gcd(D,xᵢ) = Hᵢ.
   This recovers the orbit, all nesting conditions and the sum identity.
   For every allowed q, each uᵢ is coprime to q. Reflection x ↦ Db−x mod q
   injects occupied residues into the allowed set. The second projection
   inequality follows from the first alone by summing
   (c−j)(c−j−1) ≥ 0 over padded fiber counts c. See `projection` and
   `collision_bound`.
3. **Dropping the product bound asymptotically.** For a path in (M,M²)
   with M ≥ 2, the multipliers are automatically even. For any prefix of
   length n with product Pₙ, one has
   2^n ≤ Pₙ and Pₙ·(uₙ−1) ≤ u₀−1. Thus Pₙ < M.
   For any t ≤ ⌊s/2⌋, the product Q over the last t steps satisfies
   2^t·Q ≤ P_{s−t}·Q = Pₛ < M. Thus `suffix_chain` keeps the same terminal
   prime b. With s ≥ 5 and t = ⌊s/2⌋, m ≤ K·s gives m ≤ 4K·t.
   The converse uses the sublinear estimate with 4K.
4. **Determinism.** For p < M², two distinct primes above M dividing p+1
   would have product > M². Any successor above M is therefore F(p).
   Once a prime trajectory reaches ≤ M it stays there for M ≥ 3.
   The small exceptional transition 2 ↦ 3 is included.

## Finite lower bound on the threshold

The [extension to m=44](orbit-centers-2026-12-27.md#5-finite-example)
raises the K=1 lower bound to **45**. It reuses ten primes from the
original certificate below. See `OrbitChain.Witness.threshold_ge_45`
in [OrbitExtension.lean](code/OrbitExtension.lean).

[OrbitWitness.lean](code/OrbitWitness.lean) proves `OrbitChain.Witness.miss40`
and `threshold_ge_41`. All eleven primes have explicit Lucas certificates
checked by Mathlib. For K = 1, no valid threshold can be ≤ 40.

    m = 40, s = 10, M = 1099511627776
    D = 281149440, A = 9837977, b = 1099511650207
    u₀ = 309127084729164096103
    multipliers from b upward = 44, 2, 20, 2, 6, 52, 2, 8, 2, 8

This mixed chain has no consecutive doubling steps. It illustrates the gap
in a strategy based only on long doubling runs. The finite witness does not
give arbitrarily large m for one fixed K.

## Reproduction

Local Lean 4.36.0, existing Mathlib build, no network. Run from
`notes/L-erdos-p1055/code` with Bash. The paths below describe the local setup.

```bash
set -e
out=$(mktemp -d)
export LEAN_PATH="$out:$(printf '%s:' "$HOME"/Goldbach/goldbach-work/lean/.lake/packages/*/.lake/build/lib/lean)"
lean436="$HOME/.elan/toolchains/leanprover--lean4---v4.36.0/bin/lean"
"$lean436" -o "$out/OrbitChain.olean" OrbitChain.lean
"$lean436" OrbitWitness.lean
python3 orbit_search.py --search
```

The five axiom checks returned only `propext`, `Classical.choice`, `Quot.sound`.
The Python search uses a probable-prime filter solely for discovery and reproduced
the witness. Running without `--search` prints the normalized orbit directly.
The formal proofs do not use Python. The frozen template, permitted imports,
shared prelude and Host verification have not been checked.

## Additional observation on the projection sieve [paper only]

For arbitrary finite R and D > 0, the entire family of projection tests is
equivalent to the following finite condition. For each prime
p ≤ min(M, |R|), put d = p^v_p(D). The residues

    { (x/d) mod p : x ∈ R and d divides x }

must omit a residue. For necessity use q = pd and the subset of multiples of
d. When nonempty, its H is {d} and V has p−1 elements. For larger primes
than |R| the omission is automatic.

For sufficiency fix any allowed q. For each prime p dividing q, choose a
residue of c mod p such that (D/d)c avoids the displayed set mod p. This
is possible since D/d is a unit mod p. Combine by CRT and choose c large
enough that Dc > max R (empty R is immediate). If d ∤ x, the valuation
of Dc−x equals that of x. Otherwise it equals v_p(D) by construction.
Thus gcd(Dc−x,q) = gcd(gcd(D,x),q) for every x, and reflection proves
the two inequalities as above. The c obtained this way need not be prime
or lie in the required interval.

## Remaining work

The key estimate is uniform over starting primes. An average bound or the
exclusion of a fixed periodic multiplier pattern would leave the worst path
uncontrolled. In particular, pure doubling gives u_{s-r} = 2^r(b−1)+1.
For every finite prime cutoff one can choose b ≡ 1 modulo the product of
those primes so all these forms avoid them. That observation alone guarantees
neither prime terms nor the prescribed size. Any next approach must account
for the growing scale. No claim is recommended on these reductions alone.
