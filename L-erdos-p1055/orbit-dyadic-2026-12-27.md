# Dyadic rigidity for signed binary residues

Local results on `p1055_orbit_product_cover` v1. Theorems in
[OrbitDyadic.lean](code/OrbitDyadic.lean), namespace
`OrbitChain.Contact.Dyadic`, were checked with Lean 4.36.0.

## Folded residues

Suppose n>2^(L+1) and 1+2^j n is prime for 0≤j≤L. For any power
P=2^t≤L+1 let M(P)=2^P−1. If

    n ≡ ±(2^a+2^b−2^c) mod M(P),

then a ≡ b and a+1 ≡ c mod P. Hence M(P) divides n.
The exponents need not be distinct or lie in [0,P). See `rigid`
and `collapse`.

To lift width k to width 2k, use the whole factor F=2^k+1.
Neither sign of a power of two is possible for n modulo F.
Indeed if n ≡ −2^i then a j in [0,2k) with j+i divisible by
2k makes 1+2^j n a multiple of F strictly larger than F.
For the positive sign use 2^k ≡ −1. No primality of F is needed.
If a,b coincide modulo k but differ modulo 2k, the first two
terms cancel modulo F. Otherwise they sum to 2^(a+1) there.
If a+1,c now differ modulo 2k, the difference is another signed
power, also impossible. Width one starts the induction.

When P≥4, both n and M(P) are multiples of 15, using the full
orders at 3 and 5 for n. A positive sum of one, two or three powers
of two cannot be zero modulo 15. A two-power difference can be
rewritten with three signed terms. Thus **every** representation
of either sign of n modulo M(P) by at most three signed powers
forces the residue to be zero. In particular `weight_test` rejects
nonzero low-weight cyclic residues and their complements even for
integers whose ordinary binary expansion is dense.

An independent enumeration divided the mixed-sign expression by
2^a to set a=0, then tested all pairs (b,c) modulo P against every
factor 2^k+1 for k=1,2,4,…,P/2. For each dyadic width 2 through
256 only (0,1) survived, as predicted.

## Both exponent differences at the same growing modulus

For L≥2129 put

    B = 13611498349616877384675,
    P = 2^floor(log₂(L+1)),     J = BP.

The earlier `force_signed` result supplies both congruences modulo
4B. Combine the odd factor B with P. A signed three-power n then
satisfies 2^J−1 | n by `three_divides`. More specifically, if
n=2^v w with w odd and w=±(2^u(2^d+1)−2^z), d>0, then

    J | d,      u+1 ≡ z mod J,      2^J−1 | w.

For n<2^(2m), m≤4KL, and w representable by at most three signed
powers, the odd part belongs to a list of cardinality ≤3R(R+1),
where R=⌊(16K+4)/B⌋. With 1≤r≤R and 0≤q≤R the three forms are

    2^(Jr)+1−2^(Jq+1),
    2^(Jq+1)−(2^(Jr)+1),
    2^(Jq−1)(2^(Jr)+1)−1.

Subtraction is truncated in the list, which can include spurious
values. Oddness forces u=0 or z=0. The signed size bounds give
d≤2m and both u+1,z≤2m+2. Since 2P>L+1, the quotient bounds
follow. The list depends on L through J, but its size bound does
not. There is no claim of a bounded list for dense odd parts.

## Actual orbit

The theorem `cover` applies at any vertex i≤s. With the original
hypotheses in its signature, failure of the final hit produces a
prime path. Set L to the length of the consecutive doubling run
immediately before i and n to the vertex value minus one. The
suffix product and offset recover n from the terminal prime.
All three tests in `Test n L m` follow. Only the list assertion
requires m≤4KL with the **local** length L. A bound on m in terms
of the entire path length s alone does not give that comparison.
The general obstruction still needs to handle arbitrary signed
weight or to force some suitable vertex into a restricted family.
