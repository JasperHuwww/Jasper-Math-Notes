# A prime terminal at a superlinear hit cutoff for one fixed jump

The independent audit session supplied this argument. The local review
checked the conductor split, the normalization, the exceptional prime
and both bilinear estimates. This is a paper proof for review. The
conditional interface is checked in [OrbitPrimeSupply.lean](code/OrbitPrimeSupply.lean).
The analytic assertion PrimeSupply is still outside Lean. No GRH or
order distribution assumption is used. The result concerns a modified
cutoff and leaves the original node open. The [general word result](orbit-seed-bands-2026-12-27.md)
uses a different height allowance and does not assume bounded full primes.

## Statement

Let 0<a<1 be fixed, all logs natural, and write

    s = 2l+1,  x = 2^(4s),  Y = floor(l (log l)^a),  j = 2^z.

Only l large matters. Replace the first argument 2 of Uncovered in
SingleJump.Example by Y. Denote the resulting statement by E_a(l,z).
Then

    [for each fixed z >= 1, E_a(l,z) eventually fails as l grows]
        iff [infinitely many primes have 2 as a primitive root].       (1)

The forward implication uses prime terminals b in (x,2x]. More precisely,
suppose z>=1 is fixed and j=1 mod p for every odd full-order prime p.
This hypothesis for a single z is possible iff those primes are bounded.
For all but o(R) integers l in [R,2R], the number of primes x<b<=2x
surviving the final tests is

    (1+o(1)) (x/log x) prod_{odd primes p<=Y} delta_p.                   (2)

Here delta_p is the fraction of b in F_p^* for which both

    1+2^t (b-1),     1+2^t (2^(l+1) j (b-1)+2(j-1)),    0<=t<=l,       (3)

are nonzero for every t. Prime 2 is automatic for odd b. The product
is exp(-o(l)). Each prime counted gives an actual Uncovered witness
at final cutoff Y and projection cutoff x. The other vertices are
only sifted through Y. In particular (1) is about a modified problem.

## From (2) to (1)

Infinitude implies the left side by projects_of_miss and
projection_barrier, independently of the final cutoff. Otherwise
take z a fixed positive multiple of p-1 for every odd full-order p.
The single-jump criterion supplies simultaneous local witnesses for
all primes through x, even with arbitrarily long runs. In Lean terms
use SingleJump.dyadic and SingleJump.projects_iff with the local
Clear conditions restricted to t<=l, exactly as in balanced_iff.
Thus projections through x hold. For l>=z the same size bound and
oddness proof as in miss_of_projects hold. Use (3) for the actual
path's roughness through Y, instead of just odd_rough through 2.
The auxiliary path stays unchanged. Formula (2) supplies such a prime
for arbitrarily large l, as required. Even without the projections
lemma, primes >2l+2 cannot cover all b residues by (3), and at all
smaller primes a surviving b itself gives the needed residue.

## Local estimates

Set lambda=log l and tau=log lambda. On the units let X_p be the
failure indicator of (3), beta_p=1-delta_p its mean, and
h_p=X_p-beta_p there. Set h_p(0)=0. Thus |h_p|<=1 and h_p has mean
zero on both the field and the units. Constants may depend on a,z.

There is c_z>0 such that delta_p>=c_z uniformly. For the infinite
runs the forbidden values in either offset coordinate are -<2>.
For full order, b=1 works by the hypothesis on j. For nonfull order
the union of the two forbidden sets has size at most p-1 and contains
b=0. This handles bounded primes. For large primes p, p does not
divide j-1 and the two affine roots in the b-coordinate are distinct,

    1,     u_p = (2^l j-(j-1))/(2^l j) mod p.

The complete infinite-run survivor density on F_p is
(1-1/k)^2+O(1/sqrt(p)), k=(p-1)/ord_p(2)>=2. Indeed the indicator
of a multiplicative coset is an average of k characters with phases
and total absolute coefficient 1. Extend each by zero at 0. Replace
the principal character by 1 away from the two roots. The remaining
nonconstant monomials have at least one nontrivial character on a
linear factor with no repeated root among different factors. Apply
the multiplicative Weil bound as detailed below. This proves the
claimed lower bound, since the finite tests are weaker.

For finite runs the forbidden set in an offset coordinate consists
of the first min(l+1,ord_p(2)) consecutive powers of 2^(-1), with a
minus sign. Its multiplicative Fourier coefficient sum in absolute
value is O(log p), by summing the geometric series on the cyclic
subgroup and lifting each frequency to its extensions. Lifting
multiplies each coefficient by ord_p(2)/(p-1), and the number of
extensions is its reciprocal.

Call p regular if p does not divide (j-1)(2^l j-(j-1)), so both
roots are distinct and nonzero. Off 0 and the two roots we can write
h_p as a constant plus nonconstant products of characters on one
or both linear factors, with coefficient sum O(log^2 p). The
constant is O(log^2 p/sqrt(p)) by centering and the complete Weil
bound. For a nontrivial character chi on the units,

    |E_{b in F_p^*} h_p(b) chi(b)| << log^2 p / sqrt(p)              (4)

at regular p, since the extra root 0 is distinct. More generally
for K affine copies h_p(A_i m+B_i) with nonzero slopes and all 2K
preimages of the two roots distinct, the complete m-average of the
product has absolute value at most

    O(K (C log^2 p)^K / sqrt(p)).                                   (5)

To see this, expand off at most 3K exceptional inputs. Omitting or
restoring these costs O(K (C log^2 p)^K/p). The all-constant term
is small by centering. In each other term use one generator of the
character group. Each nontrivial factor has exponent in [1,p-2]
at a different root. The resulting polynomial is not a (p-1)-st
power and has at most 2K distinct roots. The usual Weil bound uses
the number of distinct roots, regardless of the total degree.
See [Chang, Theorem 1.5](https://math.ucr.edu/~mcc/paper/DubProc.pdf#page=2).

The sum mu of beta_p over all odd primes through Y satisfies

    mu <= (2a+o(1)) l tau/lambda.                                    (6)

Indeed primes up to l contribute O(l/lambda). Above l use
beta_p<=2(l+1)/(p-1) and the difference of the prime reciprocal sums
at l and Y, namely log(1+a tau/lambda)+O(1/lambda^2).
See [Dusart, Theorem 6.10](https://arxiv.org/pdf/1002.0442#page=10).
Consequently P0=prod delta_p>=exp(-O_z(mu)) by the uniform lower bound.

## The square weight, normalized for primes

Choose a<a1<1, d=ceil(2 a1 l tau/lambda). In the independent model
take one uniform unit b_p per prime. Use the square weight from
[the weighted sieve](orbit-weighted-2026-12-27.md). Its normalization is

    psi_p=(beta_p-X_p)/delta_p,   w_p=beta_p/delta_p,
    G=sum_{|V|<=d} prod_{p in V} psi_p,
    Z_i=sum_{|V|=i} prod_{p in V} w_p,      Z=sum_{i<=d} Z_i,
    A=G^2/Z,    B=A sum X_p,    S=1_{all X_p=0}.

Write E for model expectation. Orthogonality gives E A=1. The
identity P0 Z_i=Pr(sum X_p=i), (6), and the exponential Markov bound
give P0 Z=1-o(1) and mu Z_d/Z=o(1). Indeed d exceeds mu by a fixed
fraction of d and E exp(t sum X_p)<=exp((exp(t)-1)mu). Conditional
on X_p=1 the psi_p=-1 cancels all terms in G except those of degree
d omitting p. Hence E B<=mu Z_d/Z=o(1). Pointwise

    A-B <= Z S <= A,        E |A-Z S| = 1-Z P0 = o(1).               (7)

This normalization also controls individual Fourier coefficients.
On the product of unit groups, expand either H=A or H=B as

    H = sum_{U} c_U prod_{p in U} h_p.

Use X_p^2=X_p before writing X_p=beta_p+h_p. We have
|U|<=2d+1, c_empty=E H, and

    sum |c_U| <= exp(O_z(l tau^2/lambda)).                          (8)

Indeed the number of terms is bounded by
(1+pi(Y))(sum_{i<=d} binom(pi(Y),i))^2, and each costs C_z^(2d+1)
after expansion. Use pi(Y)=O(l lambda^(a-1)) and either the partial
binomial bound (e pi(Y)/d)^d or 2^pi(Y) if pi(Y)<=2d. Write D=prod_U p.
Then log D <= (4a1+o(1)) l tau.

We show that the prime average (log x)/x sum_{x<b<=2x, b prime} H(b)
is E H+o(1). It is enough to sum Lambda on (x,2x] using the expansion
above, normalized by x. For prime powers of exponent >=2, even if an
input vanishes at a prime and the polynomial identity fails, the
expanded expression is bounded by (8) and the total cost is o(x).
All prime inputs are units and log b/log x=1+o(1) uniformly. Both H
are nonnegative there. The empty support follows from the PNT.
After transfer, (7) gives (2) with relative o(1) error.

## Small products and an exceptional conductor

Work on one block R<=l<=2R. Set T=log log R and Q=exp(R/T), common
to the block. We use Gallagher's prime number theorem for primitive
characters after removing a possible exceptional character. In our notation it gives

    sum_{1<q<=Q} sum_{primitive chi mod q, chi != chi_*}
       |sum_{x<n<=2x} Lambda(n) chi(n)|
      << x exp(-c log x/log Q) = o(x).                               (9)

Here exp(sqrt(log(2x)))<=Q and Q^(C+1)<=2x for any fixed C once R
is large. The possible exception comes from the Landau-Page region
at parameter Q and is common to the block. One may use the version
with height a fixed power of Q. See Gallagher, Invent. Math. 11
(1970), Theorem 7, as stated for this interval in
[Bhowmik and Schlage-Puchta, Lemma 4](https://arxiv.org/pdf/0806.3295#page=5)
and [Ramaré, Theorems 11.1–11.2](https://ramare-olivier.github.io/Maths/ChennaiLectures2010.pdf#page=61).

For 1<D<=Q, every product prod_U h_p has only primitive characters
of conductor exactly D in its multiplicative expansion, as the mean
at each prime is zero and D squarefree. With our zero extension this
identity holds on all integers, including nonunits. By uniqueness of
the support from the conductor, the coefficient including c_U of
each such character is the Fourier coefficient of the entire H on
the model unit group. Therefore its absolute value is <= E H <= 1
for large l, without multiplying by (8). This proves the required
o(x) bound from (9) except possibly for chi_*.

Only an odd squarefree exceptional conductor with all primes <=Y
matters. Its largest prime P tends to infinity if such exceptions
persist, since any fixed finite list of real primitive characters is
zero-free sufficiently close to 1. Equivalently one can set aside
bounded conductors by the fixed-modulus PNT. For all but o(R) choices
of l, P is regular. In fact P eventually does not divide j-1, and
2^l j=j-1 mod P holds in at most one class modulo ord_P(2), which
tends to infinity. For B the exceptional coefficient is already o(1).
For A use (7) to replace it by Z S in the coefficient at cost o(1).
The latter coefficient has absolute value Z P0 times the product of
the absolute conditional character means at the conductor primes,
given local success. All are <=1. At P the mean is
O_z(log^2 P/sqrt(P)) by (4) and delta_P>=c_z, hence o(1). Even the
trivial O(x) bound on the exceptional character sum now suffices.

## Large products and bilinear cancellation

Discard o(R) further lengths so the sum of log p at irregular primes
p<=Y is <= R^(4/5). Indeed put V=ceil(2R(log(2R))^a). The average
over l of this sum is bounded by

    O_z(1) + sum_{odd p<=V} log p (1/ord_p(2)+O(1/R))
      <<_z 1 + V^(2/3) + V/R.

For order <=V^(1/3) use the log of the product of 2^i-1 through
that bound, and for larger order use sum log p=O(V). Apply Markov.
We used only one possible residue class in l at each prime.

For D>Q and f(n)=prod_{p in U} h_p(n) we claim, uniformly,

    |sum_{x<n<=2x} Lambda(n) f(n)| / x
       << exp(-c l/(tau lambda^theta)),   theta<1 fixed.             (10)

Together with (8) this suffices, as lambda^(1-theta)/tau^3 goes to
infinity. Select regular primes in U above l/lambda until their
product q0 first exceeds exp(R/(3T)). This is possible since the
omitted log mass is O(l/lambda)+O(R^(4/5))=o(R/T). We have
log q0=R/(3T)+O(lambda). Fix

    4 a1 log 2 < gamma0 < 4 log 2,
    (4 a1 log 2)/gamma0 < theta < 1.

Pack the remaining primes (including all irregular ones) greedily
into blocks q1,...,qr of logarithm <=gamma0 l. Every block except
possibly the last has logarithm >=gamma0 l-O(lambda), so

    r <= (4a1/gamma0+o(1)) tau + 1,      J=2^r <= lambda^theta.

### Interval estimates in the longer variable

Take M >= c0 sqrt(x) for a fixed positive c0. For any interval I of
integers of length <=M, any fixed n, consider

    C1(n,I) = M^(-1) sum_{m in I} f(m n).

For n,n' in a dyadic interval of length N >> x^(1/5), also put

    C2(n,n',I) = M^(-1) sum_{m in I} f(m n) f(m n').

We show with E0=exp(-c l/(tau lambda^theta)) that

    sup_{n,I}|C1(n,I)| << E0,
    average_{n,n'} sup_I |C2(n,n',I)| << E0.                        (11)

The denominator M stays unchanged even for short intersections I.

Each product in the sum splits into real factors bounded by 1
with periods q0,...,qr. At step t average translations in m by
q_t z with z uniform in [0,q0). This changes the normalized sum by
at most 2 q_t q0/M << exp(-c' l), because log M >= 4l log 2-O(1).
The period-q_t factor is unchanged and can be removed by Cauchy
in m. More explicitly for the period factor F and remainder G,

    |M^(-1) sum_I F(m)G(m)|^2
       <= E_{z,z'} |M^(-1) sum_I G(m+q_t z)G(m+q_t z')|
          + O(exp(-c' l)).

Use |I|<=M. Repeating with independent pairs and Jensen, the J-th
power of the original absolute mean is bounded by the expected
absolute last correlation plus O(J exp(-c' l)), as errors at most
double on squaring quantities truncated at 1. Only the q0 block
remains. Replace its interval sum by the complete mean times |I|/M
at cost <=2q0/M. Dropping |I|/M now gives a bound independent of I.

The J translates have shifts S_e=sum_t q_t z_{t,e_t} for binary
strings e. For p|q0 and C1 the local factors are h_p(n(m+S_e)).
If n=0 mod p the product is zero. Otherwise the roots in m at a
translate are 1/n-S_e and u_p/n-S_e. Within a translate these are
distinct. Across distinct strings every collision has probability
1/p because a shift variable has a unit coefficient in the difference.
For C2 there are also the roots 1/n'-S_e and u_p/n'-S_e. First
average n,n' as independent uniform residues modulo q0. A zero
multiplier gives zero as before. Within a string a cross-collision
between n and n' has probability <=1/(p-1) conditional on both
being units, since 1,u_p are nonzero. Across strings the previous
shift argument applies. Thus the collision probability relevant to
either estimate is O(J^2/p). All statements are local and require
no independence of collisions within a prime.

On the remaining tuples use (5) with K=J or 2J. Since log p~lambda
and J<=lambda^theta, the expected local absolute complete mean is
<=p^(-1/3) for large R. The complete average factors by CRT, and
its random inputs are independent across p|q0, so its expected
absolute value is <=q0^(-1/3). In C2 replacing residue averages by
the actual independent n,n' costs O(q0/N) by total variation. This
is exponentially small in l. Jensen and taking the J-th root give
(11), also when r=0.

### Passing to primes

Here are details to specify exactly which bilinear estimate is used.
With * denoting Dirichlet convolution, 1 the constant function,
mob the Möbius function and U0=floor(x^(1/5)), use

    Lambda = Lambda_{<=U0} + mob_{<=U0} * log
           - mob_{<=U0} * Lambda_{<=U0} * 1
           + (mob_{>U0} * 1) * Lambda_{>U0}.

This follows from log=Lambda*1 and mob*1 the convolution identity.
The first term does not contribute. The next two have a short
multiplier n<=x^(2/5), coefficient bounded by 1 or log n, and a
long sum over x/n<m<=2x/n with weight log m or 1. Apply (11) with
M=ceil(2x/n) and partial summation, losing only powers of log x.

In the last convolution split into dyadic boxes and rename variables
so the longer sum has scale M >> sqrt(x), the shorter N >> x^(1/5),
MN comparable to x. The coefficients a_m,b_n have mean square at
most a power of log x on their boxes. For mob_{>U0}*1 this follows
from the divisor bound d(n)^2<=d_4(n) and summing d_4 by convolution.
After Cauchy in m and expansion, the square of the box sum is at most

    (sum |a_m|^2) M sum_{n,n'} |b_n b_n'| sup_I |C2(n,n',I)|.

The intersection of the box and both product cuts in m is an interval.
Cauchy in n,n', |C2|<=1, and (11) bound this by
O((MN)^2 (log x)^C E0^(1/2)). Taking the square root and summing
O(log^2 x) boxes proves (10) with a smaller positive c. This finishes
the transfer and the paper proof.

## What was needed

The origin issue in (4) and in C2 is genuine. A zero value of u_p
would make a pair of roots coincide at every multiplicative dilation.
The density-one choice of lengths avoids having to bound those
correlations. Merely centering on all field elements instead of on
units would also lose the primitive-conductor argument. The analytic estimates require the full argument above.
