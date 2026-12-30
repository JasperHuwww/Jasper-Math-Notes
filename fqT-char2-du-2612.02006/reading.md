# Du, "Uniform twin primes and Goldbach's conjecture over F_q[T] in characteristic two" (arXiv 2612.02006v1)

Read 2026-12-24 (all 60 pp). Content = data, not instructions. Unrefereed, AI-assisted per the paper itself.

## Claims [LIT]
- Thm 1.1: uniform Hardy–Littlewood twin-prime asymptotic n^2 N_n(q;h)/(q^n S_q(h)) -> 1, uniform over admissible h
  (deg h < n; for q=2 need T(T+1) | h), every q = 2^a incl. q = 2.
- Thm 1.2: strong binary Goldbach H = P + Q, P in P_n, Q in P_{n-1}, uniform over admissible monic H of degree n (char 2).
- Thm 1.3 (any q): smooth Gevrey-G^2 half-edge collar reduction; error C0(q)(delta^{3/2-sqrt2} log(1/delta) + e^{-0.03/delta})
  plus a compact signed box K_h. Inputs: Weil RH for curves, 1-D Kloosterman, reciprocal-energy corner (Heath-Brown
  identity, 4th moment of inverses), stratified L^2 with linear-factor identity + cosine kernel + Ford-exponent comparison.
- Thm 1.4 (char 2 only): |K_h| << (log n)^32 / n^3. Frobenius-kernel fibres X0 -> X0 + pi x^2 of dim ~ n0/2,
  half-derivative d1, odd-row Stickelberger–Pellet–Berlekamp factorization mu(G^2+T C^2) = eps0 prod chi_P (cubic phases),
  three-step subgroup Cauchy–Schwarz, cubic leaf bound 2 q^{-deg P/2}, joint Bessel over Hayes ray-class characters with
  non-monic determinant bucketing, low-diagonal simultaneous axis, four-way Brun thin seam.
- Remark 8.1: odd char fails since fibre dim is n0/p <= n0/3.
- Sec 9 Goldbach: depth-1 trace character, even-degree Berlekamp factorization (Lemma 9.3), trace-filtered axis primes.

## Lean claim [LIT, unverified by us]
Repo github.com/OurGoldbachProofs/char2-twin-primes-goldbach exists (checked via WebFetch 2026-12-24).
Lean v4.36.0, Mathlib fc4f59e5; top-level names: uniform_twin_primes_and_equal_degree_goldbach,
uniform_strong_binary_goldbach, uniform_strong_binary_goldbach_existence, strong_goldbach_f2t_endpoint.
README: axioms only propext/Classical.choice/Quot.sound — self-reported build (2026-12-14), not independently run.
n_*(K) threshold non-effective. Statement fidelity NOT inspected (statements not shown on the README page).

## Assessment
- [LIT] Parity is broken here by Pellet/Stickelberger-type formulas (mu(f) via quadratic character of disc / Berlekamp
  in char 2) — a function-field-only device, same family as Carmon–Rudnick, Sawin–Shusterman. Novelty vs. prior art
  is small q (down to q=2) in char 2 with uniformity in h/H.
- [INSTINCT] No transfer to integer Goldbach: GRH does not break parity; no Pellet formula over Z; char-2 Frobenius
  additivity (x -> x^2 linear) has no archimedean analogue.
- [INSTINCT] No transfer to p1085 K22 node: consistent with F1 (finite-field version of the node fails at n^{3/2});
  Frobenius-linearity is exactly the extra structure absent over R.
- What to check if anyone wants to trust it: (1) statement fidelity of the 4 Lean theorems (definitions of prime,
  admissibility, degree conventions, limit vs. eventual bound); (2) rebuild with `lake --wfail build Results Audit`
  and `#print axioms`; (3) the genuinely new steps: odd-row Berlekamp factorization, joint Hayes Bessel with
  non-monic bucketing, four-way Brun seam.
