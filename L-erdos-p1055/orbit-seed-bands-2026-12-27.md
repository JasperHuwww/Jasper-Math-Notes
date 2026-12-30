# Terminal residues and the range of the last prime test

Local research for L-erdos-p1055, node p1055_orbit_product_cover v1.
Sections 1 and 2 give Lean theorems. Sections 3 through 8 give a paper
argument for independent review. The genuine pointwise exclusion remains
open. Logs in the analytic estimates are natural.

## 1. An exact criterion using affine residues

Write a word w of length d in **descending** path order. Its letters are
even integers at least 2. At position i use the product P_i of the suffix
w_i,...,w_(d−1), and the sum C_i of the strict prefix products of that
suffix, starting with the empty product. P_d=1 and C_d=0. Put D=P_0.
For any integer b>0 define

    v_i = P_i b − C_i,        v_d=b,        v_i+1 = w_i v_(i+1).

Here v_i+1 on the left means the value v_i plus one. For a prime p write
Good(w,d,b,p) if P_i b differs from C_i modulo p for every i including d.
This only uses residue classes. In [OrbitSeedWord.lean](code/OrbitSeedWord.lean)
the definitions are in OrbitChain.SeedWord. The proof of iff_rough
identifies this test with avoiding divisibility at every vertex.

Call the word admissible if for every prime p≤d+1 or dividing D there is
some good residue b modulo p, with choices independent across primes.
Theorem large proves that all other primes allow such a residue by
injecting excluded residues into positions. Theorem iff_prime_seeds says
that admissibility is equivalent to the following property. For every
L and every lower bound there is a larger prime b passing all primes
through L and all divisors p of D. The proof uses CRT and primes in
progressions. It gives no upper bound for b.

Theorem realize_near gives the missing finite interface. Assume
admissibility, d≥1, 2^d D<M and a prime M<b≤2M passing the tests through
L and at every prime divisor of D. Then

    gcd(D,C_0)=1,      Uncovered L M d b D C_0.

This includes all projections through M. A second seed supplies the
projections and can be arbitrarily large. For L≥d+1 the first seed
already proves admissibility (near). For the two specific words below,
doubling_near and alternating_near need only L≥2 and L≥61 respectively.

## 2. The exact sparse assertion and a proved limitation

For K≥1, r≥2 and a bit index n put M=2^n and d=floor(n/(16Kr)).
A band passes a prime test T if there is any word w as in §1 and
**any integer** M<b<2M such that D^r<M and Good(w,d,b,p) for every
prime satisfying T(r,n,p). Define SparseBands(T) by the assertion

    for every L≥1 there exist K≥L, r≥2 and N such that for every m≥N,
    2L · #{passing n in [m,2m)} ≤ m.

The number counts bit indices once, with no restriction on the number
of witnesses at a passing index. [OrbitSeedBands.lean](code/OrbitSeedBands.lean)
proves orbit_cover_iff_bands with the exact predicate

    OrbitCover ↔ SparseBands(Root),
    Root(r,n,p) ⇔ p^(2r) < 2^(n+(n+1)r).

For large n every vertex lies above M and its r-th power is less than
2^(n+(n+1)r). A composite vertex would have a least prime divisor in Root.
Thus b and every other vertex are automatically prime. The size estimate
also gives the upper bound M². The converse uses the two-sided centers
from [the sparse reduction](orbit-centers-2026-12-27.md) to extract a
word with this product bound at many indices. This version removes the
gcd iteration, a separate primality assumption, and the extra budget
2^d D<M from the test.

Write FixedCut(Y) for p≤Y(n). The theorem not_sparse_of_pure proves
that it suffices to find **one** H≥1 with the following property to
disprove SparseBands(FixedCut(Y)). For arbitrarily large m and every
n in [m,2m) there is an integer 2^n<b<2^(n+1) with

    p ∤ 1+2^j(b−1)      for all primes p≤Y(n) and 0≤j≤floor(n/H).

Indeed taking L=H works simultaneously against every K≥L and r≥2 by
shortening this same word. In Lean this supply property is PureBlocks.
The unconditional theorem sparse_half_false proves failure at Y(n)=floor(n/2).
For n≥6 the primorial through floor(n/2) is strictly below 2^n by the
4^t bound and the factor 3. Take b−1 to be the first multiple of this
primorial above 2^n−1. This elementary witness can be composite.

## 3. A larger range with a prime terminal

The following paper result uses the normalized square weight and
the primitive character and bilinear estimates from the independent
[balanced prime argument](orbit-prime-supply-2026-12-27.md). Its new
features are the uniform progression modulus, a class of general
words, cofinal blocks free of very close exceptional zeros, and the
connection to the exact sparse assertion.

Fix a>0, C>0, an integer J≥1 and 0<η≤1. Set Y=floor(n (log n)^a).
There is a constant H₀ such that for any fixed H₁≥H₀ there are
arbitrarily large dyadic R for which the following holds for **every**
n in [R,2R) and every length s in [n/H₁,n/H₀]. Take any admissible
word of length s with log D≤Cs. Read the letters upward, from b.
Suppose at most J disjoint intervals are repetitions of words of
length at most J and together cover all but at most s^(1−η) letters.
The repeated words, letters, lengths, and locations may vary.
Count primes x<b<2x, x=2^n, which pass Good for all p≤Y and all
p dividing D. Let δ_p be the proportion of **unit** residues passing
at p. The count is between one half and twice

    (x/log x) ∏_{p≤Y or p|D} δ_p.                                      (1)

The assertion is simultaneous in the words. Each word may use different
terminals. The lower bound grows exponentially in n. In particular
there is no hypothesis on the number of primes with 2 primitive.

Choose H₀ also large enough that s log 2 + Cs < n log 2. By §1 each
prime counted gives an Uncovered witness with M=2^n and L=Y. Taking
s=floor(n/H) for a fixed integer H>H₀ and H₁=2H gives PureBlocks for
the constant word 2, even with prime b. Consequently the paper argument
disproves SparseBands(FixedCut(Y)) for **every fixed a>0**. It also
gives actual misses at that reduced cutoff with m=n≤4Ks for a suitable
fixed K. The second example uses s=2 floor(n/(2H)) and repeats 122,2
upward. Its product is 244^(s/2) and its longest doubling run has
length one. Its local admissibility was proved independently of this
analytic argument in alternating, including the exceptional primes
of that word. This example has the same final cutoff and the same
original projection range.

For Root the last prime cutoff is about √2 M^(1/2+1/(2r)).
Even a large fixed a leaves Y far below this. No conclusion that
the other sifted vertices are prime follows from (1).

## 4. Separating a progression and analyzing the free primes

All constants below can be chosen uniformly in the word. Write λ=log s
and τ=log λ. For one of the repeated intervals the input is D₀b−A₀
with 0≤A₀<D₀. One period acts by y↦B y−c with 1≤c<B. Its fixed point
is α=c/(B−1). At a nonempty prefix of the period, including the full
period, let the map be y↦U y−V. At this position after t full periods
the value is

    Uα−V + U B^t D₀ (b−ρ),        ρ=(A₀+α)/D₀.

Here Uα−V>0 since the remaining letters take it to α by a positive
slope and a nonpositive intercept. The claims on all the integer
offsets follow by composing y↦d y−1 for d≥2.

Let Q be the squarefree product of the primes ≤2s+3, those dividing
D, and the primes dividing any of the positive integers

    B−1,   (B−1)A₀+c,   Uc−(B−1)V

from those intervals and phases. There are O_J(1) displayed integers,
each ≤2D². Hence log Q≤B₀s, with B₀ depending only on C,J, by the
prime number theorem. Primes of Q outside the tested set only require
a unit. Fix one allowed progression b≡b₀ mod Q. Such a choice exists
by admissibility and §1. At the end sum over all allowed progressions.

Let P consist of the remaining tested primes. Each is >2s+3 and ≤Y.
On the units let X_p indicate failure, β_p=1−δ_p, h_p=X_p−β_p, and
extend h_p by zero at 0. Since the seed itself is a unit, β_p≤s/(p−1)<1/2.
At each phase the bad set consists of a nonzero center ρ translated by
a nonzero multiple of consecutive powers B^(−t). Stop at one full
cycle if needed. The uncovered letters cost at most s^(1−η) additional
residues at p since every slope is nonzero modulo p.

Here is the local estimate needed later. Write A_p for the distinct
centers of the repeated intervals modulo p. For k≥1 affine copies
h_p(a_i v+b_i) with a_i nonzero and with the preimage sets of A_p
pairwise disjoint, the absolute complete mean of their product is

    ≪_J k (C_J log p)^(O_J(k)) / √p + O(k s^(1−η)/p).                 (2)

To see this first omit uncovered letters and recenter. The change in
each factor has normalized L¹ norm at most 2s^(1−η)/p. Telescope the
product using the bound 1 on both versions. For the other factors
expand each string of powers in multiplicative characters as in the
[local estimates](orbit-prime-supply-2026-12-27.md#local-estimates).
On its cyclic subgroup the geometric series has total absolute
normalized Fourier coefficients O(log p) by the harmonic sum.
Extension to the full group preserves this bound. Off the centers
and zero, take unions by expanding one minus the product of the
complementary indicators. Combine characters at coinciding centers
before separating the constant term. The resulting coefficient sum
is (C_J log p)^(O_J(1)). The constant term is bounded by the same
quantity times O_J(1/√p) by centering. Indeed a nonconstant monomial
is a generator character evaluated on a polynomial having at least
one root of multiplicity strictly between 0 and p−1 and at most J
distinct roots. Apply the [multiplicative Weil bound, Chang Theorem 1.5](https://math.ucr.edu/~mcc/paper/DubProc.pdf#page=2).
For the k copies, disjointness allows the same argument with ≤kJ
distinct roots. Omitting and restoring the exceptional inputs costs
at most O_J(k/p) times the coefficient sum. This proves (2), including
coincident phase centers and intervals with no full cycle modulo p.

## 5. The square weight on P

Since H₁ is fixed, log Y=λ+aτ+O(1). The difference of the prime
reciprocal sums above 2s+3 and through Y gives

    μ=∑_{p in P} β_p ≤ (a+o(1))sτ/λ.

This follows from [Dusart Theorem 6.10](https://arxiv.org/pdf/1002.0442#page=10).
Fix a₁>a. Use independent uniform units at the primes of P, with
expectation E. For d=ceil(a₁sτ/λ) set

    ψ_p=(β_p−X_p)/δ_p,    w_p=β_p/δ_p,
    G=∑_{|V|≤d} ∏_{p in V} ψ_p,   Z_i=∑_{|V|=i} ∏_{p in V} w_p,
    Z=∑_{i≤d} Z_i,   A=G²/Z,   B'=A∑ X_p,   S=1_{all X_p=0}.

Write P₀=∏_{p in P}δ_p. Then

    EA=1,   EB'=o(1),   ZP₀=1−o(1),   A−B' ≤ ZS ≤ A.                (3)

Orthogonality gives the first identity. P₀ Z_i is the probability of
i failures. The exponential Markov bound gives probability exp(−Ω(d))
of at least d failures because μ≤(1−ε)d with fixed ε>0. Conditional
on a failure at p, ψ_p=−1 cancels all degrees below d in G and leaves
only degree d terms omitting p. Thus EB'≤μ Z_d/Z. The sandwich follows
directly from G=Z on success and nonnegativity on failure. Also
P₀≥exp(−2μ).

Expand H=A or B' on the units as ∑_U c_U f_U, f_U=∏_{p in U} h_p.
First use X_p²=X_p. The expansion satisfies

    |U|≤2d+1,  log D_U≤(2a₁+o(1))sτ,   D_U=∏_{p in U}p,
    c_empty=EH,     ∑|c_U| ≤ exp(O(sτ²/λ)).                          (4)

Indeed the sum is bounded by (1+π(Y)) times the square of the partial
binomial sum through degree d on π(Y) points, times a fixed constant
to the power 2d+1. Use π(Y)=O(s λ^(a−1)) and either the usual
(eπ(Y)/d)^d bound or 2^π(Y) when π(Y)≤2d. Evaluate this expansion on
all integers with the zero extensions of h_p, denoting it by H*.
Every prime in (x,2x) is a unit at all relevant primes once H₀ is large,
since Q≤exp(B₀s). On those primes H*=H.

## 6. Small conductors and a common sequence of blocks

For a dyadic R define Z_R=exp(2(B₀+1)R/H₀), so Q exp(s)≤Z_R on the
entire block. For arbitrarily large dyadic R we have, simultaneously
for all n in [R,2R),

    ∑_{1<q≤Z_R} ∑_{χ primitive mod q}
      |∑_{x<t≤2x} Λ(t) χ(t)| ≤ x/100.                               (5)

Here and below H₀ can be increased before choosing the blocks. We use
[Landau–Page and Gallagher as given by Ramaré, Theorems 11.1 and 11.2](https://ramare-olivier.github.io/Maths/ChennaiLectures2010.pdf#page=61).
For clarity, fix a small absolute c₀>0 such that at most one primitive
real character of conductor ≤Z has a real zero ≥1−c₀/log Z, for Z
large. This uses height 2 in Landau–Page. Call R bad if there is such
a zero with c₀ replaced by c₀/3. Since Z_(2R)=Z_R², consecutive bad
blocks must use the same character by uniqueness at Z_(2R). If every
sufficiently large block were bad, one fixed character would have
zeros arbitrarily close to 1, impossible by nonvanishing at 1.
Thus good blocks are cofinal.

Apply Gallagher with endpoint 2x, interval length x and parameter Z_R.
Its size hypotheses exp(√log(2x))≤Z_R and Z_R^(a₀+1)≤2x hold for large R
and sufficiently large H₀. Its error divided by x is bounded by an
absolute constant times exp(−c log x/log Z_R). If the theorem subtracts
a possible exceptional main term, restore it. On a good block its
absolute size is at most x exp(−(c₀/3)log x/log Z_R), by integrating
t^(β−1) from x to 2x for the exceptional zero β. Since log x/log Z_R
is at least H₀ log 2/(2(B₀+1)), (5) follows. No quantitative bound
on the gaps between good blocks is needed.

For D_U≤exp(s) expand the progression indicator in characters modulo
Q with normalization 1/φ(Q). Each f_U has only primitive conductors
D_U in its character expansion, by centering on each unit group and
squarefreeness. A character on Q has a unique primitive conductor
q|Q. Since Q and D_U are coprime, the primitive character of conductor
q D_U determines U and both character factors. There is no multiplicity
in applying (5). Moreover each coefficient including c_U before the
progression normalization is bounded by EH≤1. It is, up to a phase,
a Fourier coefficient of the entire nonnegative H, since the nontrivial
local components identify U. This avoids multiplying (5) by (4).

Inducing to the primitive character changes the von Mangoldt sum only
on prime powers over divisors of Q, with cost O(log Q log(2x)) per
character. Even the bound Z_R² on their number gives negligible total
error before division by φ(Q) for large H₀. The principal character
contributes (EH+o(1))x/φ(Q) by the prime number theorem. Thus the
small products together differ from EH times x/φ(Q) by at most
(1/100+o(1))x/φ(Q), uniformly in the chosen allowed progression.

## 7. Large products in a progression

We give details because simply applying an unrestricted bilinear
estimate to an indicator of a progression would lose a factor Q.
Choose γ>2a₁ log 2 and θ with 2a₁ log 2/γ<θ<1. Increase H₀ so that

    H₀(log 2)/5 > B₀+2,       H₀(log 2)/2 > B₀+γ+2.

Let D_U>exp(s), f=f_U. Pack primes in U until their product q₀ first
exceeds exp(s/4), so log q₀=s/4+O(λ). Pack the remaining primes into
successive blocks q₁,...,q_h of log size at most γs, starting a new
block only on overflow. By (4), h≤(2a₁/γ+o(1))τ+1. Thus k=2^h≤λ^θ
eventually. All blocks are coprime to one another and to Q.

Consider a longer variable m of scale M≫√x, restricted to m≡t mod Q,
and write m=Qv+t. Use W=ceil(2M/Q)+2 as denominator, even on shorter
intervals. Put E₀=exp(−c s/λ^θ) with c>0 sufficiently small. We claim

    sup_{l,t,I} |W^(−1) ∑_{v in I} f((Qv+t)l)| ≪ E₀,
    avg_{l,l'} sup_I |W^(−1) ∑_{v in I}
                         f((Qv+t)l) f((Qv+t)l')| ≪ E₀.               (6)

Here I has at most W integers. In the second line t is fixed and l,l'
are independent uniform integers in the same fixed progression modulo
Q in a dyadic box of scale N≫x^(1/5). The bounds are uniform in the
residue classes.

Remove each period q_i for i=1,...,h in turn. At a given step write
the product as F(v)G(v), with F the factor of that period and G the
remainder, both real and bounded by 1. Average translations v↦v+q_i z
over 0≤z<q₀. The normalized endpoint error is ≤2q_i q₀/W=exp(−Ω(s)).
Periodicity and Cauchy in v give

    |W^(−1) ∑_I F(v)G(v)|²
       ≤ E_{z,z'} |W^(−1) ∑_I G(v+q_i z)G(v+q_i z')| + exp(−Ω(s)).

Apply Jensen at each step. The k-th power of the initial absolute
average is bounded by the expected final absolute correlation plus
O(k exp(−Ω(s))). Squaring errors costs at most a factor two each time
since the averages are bounded by 1. Only the q₀-period remains.
Replace its sum by the complete mean times |I|/W with error ≤2q₀/W,
then discard that factor. This upper bound is independent of I.

The k shifts are S_e=∑_i q_i z_(i,e_i), where e runs over binary
strings of length h and each i uses a fresh pair of independent z's.
For p|q₀ and a center ρ the preimage in the variable v is

    (ρ/l−t)/Q − S_e mod p.

If l vanishes modulo p the whole local product is zero. Otherwise the
centers within one copy are distinct. Between different strings a
collision has probability 1/p, since some fresh shift variable has a
nonzero coefficient. In the second line of (6), temporarily use
independent uniform residues l,l' modulo q₀. Within a string a collision
between the two copies then has conditional probability 1/(p−1) given
two units, since both centers are nonzero. Taking a union bound gives
O_J(k²/p) for all relevant collisions at a prime. When there is no
collision use (2) with k or 2k. Since log p∼λ and k≤λ^θ, the expected
absolute local mean is at most p^(−κ) for some fixed κ>0, for example
κ=min(1/4,η/3), once s is large.

Complete means factor by CRT. The shift variables and, in the second
case, the uniform l,l' are independent across the primes of q₀. Thus
the expectation is at most q₀^(−κ). Actual l,l' in the progression
cost O(q₀ Q/N) in total variation, exponentially small by the choice
of H₀. Taking the k-th root, with Jensen for the average over l,l',
proves (6).

## 8. Transfer to prime terminals

We claim uniformly for the large products that

    |∑_{x<t≤2x, t≡b₀ mod Q} Λ(t) f(t)| ≪ (x/Q) exp(−c' s/λ^θ).       (7)

Use the elementary convolution identity in the [balanced argument](orbit-prime-supply-2026-12-27.md#passing-to-primes)
with cutoff floor(x^(1/5)). Explicitly, with μ₀ the Möbius function,
1 the constant function and <,> subscripts here denoting respectively
the parts at or below and strictly above this cutoff,

    Λ = Λ_< + (μ₀)_< * log − (μ₀)_< * Λ_< * 1
        + ((μ₀)_> * 1) * Λ_>.

It follows by expanding log=Λ*1 and using μ₀*1 equal to the identity
of convolution. The first term vanishes. The next two have a short
multiplier l≤x^(2/5) with coefficient bounded by 1 or log l. Skip
nonunits modulo Q. The longer variable has one class t=b₀/l mod Q,
so use the first line of (6) at scale 2x/l and partial summation for
the logarithm. This costs powers of log x only, besides x/Q and E₀.

For the last term take dyadic boxes of scales M,N, with M the longer,
MN comparable to x, M≫√x and N≫x^(1/5). The coefficients a_m,b_l
satisfy global mean square bounds by powers of log x, using
d(t)²≤d₄(t) for the Möbius convolution and summing d₄. Split l first
into its unit classes u modulo Q. Each pairs bijectively with a class
t=b₀/u for m. Let A_t and B_u denote the sums of squared coefficients
over those classes in this box. Put V=ceil(2N/Q)+2. Cauchy in m and
expansion of the l sum bound the square of this class contribution by

    A_t W ∑_{l,l' in u} |b_l b_l'| sup_I |C₂(l,l',I)|,

where C₂ is the normalized correlation in (6). The product cut and the
two box restrictions leave an interval in v. By another Cauchy, |C₂|≤1
and the second line of (6), the bound is O(A_t W B_u V E₀^(1/2)).
Sum the square roots over u by Cauchy. The bijection of unit classes
uses only the global mean squares, yielding O((MN/Q)(log x)^C' E₀^(1/4))
per box. This proves (7) with a smaller c' after summing the boxes.

By (4), (7) is summable with error o(x/Q), because λ^(1−θ)/τ² tends
to infinity. Combine with §6. Higher prime powers contribute at most
O(√x (log x)² exp(O(sτ²/λ)))=o(x/Q). Consequently the prime sums of
A and B' on the progression, normalized by φ(Q) log x/x, differ from
their model means by at most 1/100+o(1). Removing the logarithmic
weight is legitimate by nonnegativity and log b/log x=1+o(1).
Apply (3). The number of surviving primes on each allowed progression
is between (0.98−o(1)) and (1.01+o(1)) times x P₀/(φ(Q) log x).
There are precisely φ(Q) times the product of the tested local
densities at primes dividing Q such progressions. Summing proves (1).
Even one progression gives an exponentially growing lower bound
since log Q≤B₀s, log x≥H₀s log 2 and P₀≥exp(−o(s)).

The proof does not quantify the first usable block. It makes no
primality claim for any vertex other than b. Neither the analytic
estimate nor the cited character sum theorems are imported as Lean
assumptions.

## 9. Every large index and every prescribed prime with one adjustable letter

The audit session suggested choosing the sign of a multiplier when an
exceptional character exists. Applying this on the **multiplier**
variable lets us prescribe the prime b as well. This section is a
paper argument. The finite change of variables, including all new
divisors and the exact offset, is proved in
[OrbitSeedScale.lean](code/OrbitSeedScale.lean).

Fix a,C,J,η as in §3. For every sufficiently large fixed K and each
fixed r≥2, put

    M=2^n,  s=floor(n/(16Kr)),  t=floor(n/(4r)),  x=2^t,
    Y=floor(n(log n)^a).

For all sufficiently large n take **any** admissible word w as in §3
of this length and **any** prime M<b<2M. One can multiply the first
upward letter by an integer k which is either a prime in (x,2x)
or a product of two primes in that interval. The modified word has
product Dk, the same offset C_0, and satisfies

    (Dk)^r<M,     2^s Dk<M,
    gcd(Dk,C_0)=1,     Uncovered Y M s b (Dk) C_0.

It also passes Band(FixedCut(Y),K,r,n) with this particular b.
This strengthening changes one letter. The unmodified result of §3
retains its cofinal block restriction.

**Proof.** Here t/s tends to 4K. In particular x exceeds D,Y and all
primes of Q in §4 once K is large. The inequalities on Dk follow from
log₂ D≤Cs/log 2, log₂ k≤2t+2, and the definitions of s,t with r fixed.
Test the original word on y=kb. At every nonterminal position the
new value at b is precisely P_i y−C_i. Every prime p dividing k exceeds
D, whereas 0<C_i<P_i≤D for i<s. Thus it cannot divide that value.
At the terminal position p<b. Theorems stretch_sifted and stretch_miss
apply if y passes the original tests through Y and at the primes of D.
The suffix products increase by k away from the terminal while the
offsets are unchanged. The theorem stretch_band needs only the tested
residues for the smaller band assertion.

To produce k, repeat §§4–8 on a variable prime l in (x,2x), with Q
enlarged to include primes through 100s+3. Increase B₀ accordingly.
We have log Y=λ+aτ+O_(K,r)(1). Fix any allowed class y₀ modulo Q.
Use Z*=exp((B₀+1)s) as Gallagher parameter. All size and packing
inequalities hold for large K since log x/s tends to 4K log 2.
On this individual index the nonprincipal sum (5), **omitting the
one possible exceptional character**, is at most x/100. This uses
Gallagher directly, with no passage to a subsequence.

Let e be either 1 or a prime in (x,2x) and try k=e l. Write c=be,
which is a unit at every tested prime and every prime of Q. Then l
has class y₀/c modulo Q. In all estimates for P replace h_p(v) by
h_p(cv). This permutes the unit group and replaces each nonzero
center ρ by ρ/c. The proof of (2) and every estimate in §§5,7,8 are
uniform under this dilation. It remains to control the exceptional
primitive character χ, if present.

* If its conductor divides Q, choose e so χ(y₀/c)=−1. Use e=1 if it
  works. Otherwise a prime e with χ(e)=−1 exists in (x,2x). Indeed the
  corrected Gallagher estimate at the same parameter gives

      ∑_{x<v≤2x} Λ(v)χ(v) = −∫_x^(2x) u^(β−1) du + O(x/100),

  with absolute error at most x/100 after increasing K. The prime
  number theorem and the negligible prime powers preclude all prime
  values being +1. There are no prime factors of the conductor in this
  interval. For the chosen sign, only the empty free support can
  contribute to this character. Its additional main term is
  EH times the nonnegative integral divided by φ(Q). For H=A this
  can only help the lower bound. For H=B' it is o(x/φ(Q)).
* Otherwise take e=1. A contributing exceptional conductor must
  contain at least one free prime p. The coefficient for H=B' has
  absolute value at most EB'=o(1) before progression normalization.
  For H=A replace A by ZS in that Fourier coefficient. By (3) the
  L¹ error equals 1−ZP₀=o(1). For ZS the absolute coefficient is
  ZP₀ times a product of conditional character means over the
  nontrivial free components. At p the mean is at most β_p/δ_p by
  cancellation of a nonprincipal character on the whole unit group.
  This is ≤1/99 by the enlargement of Q. All other means are at most
  one. Thus even a full size exceptional contribution cannot destroy
  positivity. If the conductor does not occur in the small-support
  expansion there is no exceptional contribution to that part.

In the absence of an exceptional character use e=1. In every case
(3) and (7) now give, on the selected progression, at least
xP₀/(2φ(Q) log x) prime choices of l for large n. This tends to
infinity exponentially in s. If necessary omit l=e. All estimates are
uniform in b and w. This proves the claimed supply. The argument
uses a fixed chosen class and makes no assertion about equidistribution
of every unmodified progression at every n.

## 10. A finite transition checked in the kernel

[OrbitSeedExample.lean](code/OrbitSeedExample.lean) checks a prime b and
an alternating word of 24 upward steps, with K=2 and m=192. Here

    b = 6277101771116950616574302776386774675195533691750830794171
    D = 44532586081169051256761614336
    A = 549785013347766064898291535.

The seed was found by fixing the least good residue at each prime
through 109, then testing the resulting progression from 2^192 upward.
The initial candidate was 6277101735386958943023327488207917071600056497582784600731
and the increment was 279734996817854936178276161872067809674997230.
The reported seed is at zero-based index 127728. The search used a
cutoff of 1024 and small-factor screening for a recursive Lucas certificate.
The Lean proof checks the seed directly and needs no search result.

Theorem miss1128 includes every projection through 2^192. Theorems
hit1129 and no_miss1129 show exactly where the weakened witness stops
working. The third descending offset is 549785013347766064898291288
and its gcd with D is 488. At this position the normalized value
is divisible by 1129. This rules out a miss for these parameters at
the original cutoff.

The independent [finite test](code/orbit_seed_check.py) checks 219461
seed-residue comparisons, 2030 regular phase instances including 253
with repeated centers, and the hit by direct reconstruction of the
gcd orbit. It puts 445 other phase instances aside as progression
exceptions. These are finite checks of the local formulas only.

## 11. Two refinements of the quantifiers

**A common prime multiplier.** The audit session also proposed the
following exchange of quantifiers in §9. Keep n,K,r and the same
size assumptions. There is one prime k in (x,2x) for the **whole**
family of words at this index. For each word, one of k or k² as the
multiplier gives at least one third of the prediction (1) with M in
place of x and with the original local factors. Here we count b
instead of prescribing it.

Indeed the Gallagher parameter Z* is independent of the word. Use
a prime k of negative sign as in §9 if the exceptional character exists,
and any prime in the interval otherwise. Now carry out the prime sum
on b at height M. The same parameter still satisfies the hypotheses
for large n, since r is fixed. For each allowed y₀ whose progression
modulus contains the exceptional conductor, exactly one of
y₀/k or y₀/k² has negative sign. At least half the allowed classes
make the same choice. On those classes the lower bound of §§6–9
is at least 0.9 of the prediction per class, with the favorable
exceptional main term retained. If the conductor does not divide Q,
the free-prime estimate of §9 works with k alone on all classes.
The prime k is larger than Q and Y, while k² is smaller than M.
The argument for the additional divisor in stretch_miss applies
equally to k². The same k works for the family since only the
common exceptional character was used in its selection.

**No end adjustment under a uniform real-zero bound.** For the
unmodified word in §3 the only use of a subsequence is (5).
Suppose there is a fixed c>0 such that every primitive real
nonprincipal character of large conductor q has no real zero β
with (1−β)log q<c. Then (1) holds for every sufficiently large n.
Indeed for q≤Z_R this gives 1−β≥c/log Z_R, and the finitely many
smaller conductors are harmless by nonvanishing at 1. In §6 take
c₀ smaller if needed. Every sufficiently large block is good.

The hypothesis is the conclusion claimed in [Kerr, Theorem 1](https://arxiv.org/pdf/2610.21099#page=1)
and in the large-conductor version in [Banks](https://arxiv.org/pdf/2610.15483#page=1).
These are literature leads. This last implication is recorded separately
and conditionally. No preprint result is needed in §§1–10 or for the
common multiplier, and none is used as a Lean axiom.

## 12. An equivalent demand for many distinct prime hits

This is a second exact reduction for the genuine node, independent
of the analytic estimates. Keep K≥1, r≥2, d=floor(n/(16Kr)),
2^n<b<2^(n+1), D^r<2^n and an arbitrary legal word as in §2.
For each fixed H≥1 consider the following assertion for all sufficiently
large n, uniformly in b and the word.

If all tests through D pass, there are at least H **distinct** primes
p>D satisfying Root(r,n,p) for which Good fails.

The assertion quantified over K,r,H is ManyHits. It is equivalent to
OrbitCover by orbit_cover_iff_many in [OrbitSeedHits.lean](code/OrbitSeedHits.lean).
The bound on n may depend on all three parameters. There is no
unconditional claim of any such lower bound on the number of hits.

To see why the primes cannot repeat, suppose p divides v_i and v_j
for i<j. Write P,C for the product and strict-prefix sum on [i,j).
Then v_i+C=P v_j and 1≤C<P≤D, hence p≤C<P. This gives
repeated_small without primality of the vertices. Now let
t=floor(n/(32KrH)). There is room for H disjoint groups of t+1
vertices and n≤64KrH t for large n. By sublinearity, assuming
OrbitCover, each group contains a composite, since an all-prime
group would be a path of t edges in (2^n,2^(2n)). Its least factor
is a Root prime by sized. All these factors exceed D by hypothesis
and hence are distinct. Conversely take r=2 and H=1. Every p≤D
satisfies Root since D²<2^n. No sufficiently late band can pass
Root, proving the sparse assertion of §2.

Two additional paper consequences follow from the same argument.

* One may replace the preliminary range p≤D by p^J≤D for **any
  fixed J≥1**, and demand H distinct Root hits above that new range.
  Partition the first J floor(d/J) letters into J equal pieces. The
  smallest piece product P has P^J≤D. In that piece take H disjoint
  groups as above with t=floor(n/(64KrHJ)). Each group fits for
  large n, and n≤128KrHJ t. All its composite least factors satisfy
  p^J>D, so none can repeat within that piece. The converse already
  follows for J=1.
* On the original preliminary range the product of the distinct
  Root hits must eventually exceed 2^(A n) for each fixed A>0.
  Each such prime exceeds D≥2^d and d≥n/(32Kr), so choose H>32KrA.
  Equivalently, one can delete any collection of primes above D
  of total binary logarithm at most A n and still demand one hit.
  This too implies the original exclusion by taking the deleted
  collection empty and using the small tests first.

The remaining step is to prove even one hit for arbitrary words at
the required scale, or a sparse upper bound as in §2. The new
equivalence allows an approach through the product of distinct
prime divisors in a prescribed range. The lower-cutoff constructions
do not establish the much stronger preliminary condition through D.
