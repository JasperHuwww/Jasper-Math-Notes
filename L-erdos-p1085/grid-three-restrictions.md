# A power saving for the full cubic grid with separated parallel planes

Local research, 2026-12-27. [PROOF] Mathematical draft with a [second-agent paper review](independent-review.md). No Lean verification of the grid theorem. The result was summarized as a draft in ProofMesh note #20077. Companion to [P1 via two disjoint random restrictions](p1-common-restrictions.md), hereafter **P1**. The D-numbers refer to [the attack log](balanced-k22-node.md).

## Statement

Let G=[1,K]³∩ℤ³. Take at most K³ distinct affine planes in ℝ³. Assume

* no two distinct planes contain two distinct common points of G,
* distinct parallel planes have Euclidean distance at least a fixed c>0.

Then for some δ>0, the number of incidences is O_c(K^(21/5−δ)). In terms of n=K³ this saves a power over n^(7/5). The hypothesis includes the full grid, with all incidences counted. The separation is in units of the grid spacing. Arbitrary point sets, partial grids with the forbidden configuration checked only on the subset, and the original unit-distance problem are outside this statement.

We prove the result by contradiction along a sequence with at least K^(4.2−o(1)) incidences. Constants depending on c are harmless. All asymptotics below are along this sequence. We take subsequences freely. The proof uses the fixed label windows and the spread and two-point estimates in P1. The large sieve estimate used below is proved in §6.

## 1. Localization including boundary and nearly parallel pairs

A plane whose grid points are collinear contributes O(K). Otherwise it has an integer equation a·z=b with a primitive, unique up to sign, and |a|=O(K²) by crossing two grid differences. Its kernel lattice Γ_a=a^⊥∩ℤ³ has covolume |a|. Indeed two basis vectors of the kernel together with an integral vector of dot product one with a give a unimodular basis. In a planar lattice of covolume S' and shortest length λ, the number of points of any translate in a convex region of diameter O(K) and area V is O(1+K/λ+V/S'). Slice along the shortest vector, which is primitive, with row spacing S'/λ. The section length is concave on the interval of rows, so its sum over equally spaced rows is at most the integral divided by the spacing plus twice its maximum. The same row argument gives O(1+R/λ+R²/S') in a radius R disk. A shortest vector and a complement reduced along it form a basis, with transverse spacing ≥√3 λ/2 by minimality, so λ≪√S'.

Thus some dyadic band |a|≍S has ≥K^(4.2−o(1)) incidences and S≤K^(.8+o(1)), since the bound per plane is O(K+K²/S). For each such plane choose a shortest integral w⊥a, |w|≪√S. At any grid point z for which z+w or z−w belongs to G, at most one plane assigned this w contains z. Points within O(√S) of two different nonopposite faces account for O(K) incidences per plane: a section of each such edge box has area O(K√S), by projection to a coordinate plane with normal component ≥1/√3 in absolute value for the unit normal. Apply the lattice bound, using S≥1. Outside those boxes one sign works, including near a single face. Hence the total is O(K³ S^(3/2)+K⁴), forcing S=K^(.8+o(1)).

For every fixed sufficiently small η>0, we can discard all the following while retaining K^(4.2−o(1)) incidences.

1. Planes with λ₁(Γ_a)<K^(.4−η). Count their shortest w as above.
2. Planes making angle <K^{-η} with a cube face. Their shortest w has one coordinate O(√S K^{-η}), so there are O(S^(3/2)K^{-η}+S) possibilities. Use the same pencil argument.
3. Incidences at distance <K^(1−2η) from the boundary. On a remaining plane each face strip cuts out area O(K^(2−η)), because the gradient of the face coordinate in the plane has length ≫K^{-η}. Apply the lattice bound again.

Choosing η tending to zero sufficiently slowly gives a retained family with λ₁≥K^(.4−o(1)) and counted points at distance ≥D=K^(1−o(1)) from the boundary. This diagonal choice is legitimate by applying the fixed-η estimates successively at η=1/j and increasing the sequence thresholds. Each plane contributes ≤K^(1.2+o(1)), so at least K^(3−o(1)) planes have such an interior point.

Orient the normals and cover the sphere by O((S²/D)²)=K^(1.2+o(1)) caps of radius D/(1000 S²), taking S≤|a|<2S. Choose a cap with ≥K^(1.8−o(1)) planes. Within distance one of each plane, above a disk of radius D/4 around its chosen point, there is volume ≫D² at distance ≥D/2 from the boundary. Integrating over the cube yields a single location z₀ with ≥K^(.8−o(1)) such planes. Keep one per normal, losing at most O_c(1) by separation. Call the resulting set X₀, identified with its primitive normals. Set

    A=K²/S=K^(1.2+o(1)),      |X₀|≥A^(2/3−o(1)).

For distinct x,y in X₀, |x×y|<D/20. If their angle is ≥100/D, their planes intersect on a line passing within D/8 of z₀. Indeed the distance is at most 2/sin(angle) by solving the two unit-normal equations. If this line contains a lattice point, its integral points are spaced by at most |x×y| along the line, yielding at least two in the cube. Thus either

* the angle is <100/D (a **close pair**), or
* the two planes have no common lattice point anywhere.

For fixed x the number of close partners is at most K^(.4+o(1))=A^(1/3+o(1)), by the disk bound on y×x in Γ_x of radius O(S²/D). Each cross vector has O(1) preimages, since two such y differ by an integral multiple of the primitive x. We will also use this count inside cells.

## 2. Words and a maximal family with windows

At each prime p normalize a by its first coordinate that is a unit modulo p, and normalize b by the same unit in ℤ_p. The projective normal through p^j gives j class digits (p²+p+1 possibilities first, p² per lift). The normalized b gives j label digits in base p. Two normals agree in class through depth j precisely when p^j divides content(x×y), the gcd of the three coordinates. This follows by using a unit coordinate of x and primitivity of y. A non-close pair must have a first difference in a label at some prime. In fact if g=content(x×y) and g divides V=b_y x−b_x y, then V/g is integral and perpendicular to the primitive w=(x×y)/g. The map z↦z×w maps ℤ³ onto Γ_w (choose integral t with t·w=1 and take z=t×(V/g)). Hence z×(x×y)=V for some lattice point z, giving both equations. Failure of divisibility at a prime power means a label disagreement within shared classes. This proves the claimed implication including arbitrary depths.

A cell fixes both prefixes with modulus M, at scale B=A/M². For any further class conditions of modulus d, the family in them has size

    ≤ A^o(1) (1+B/d²).                                          (8)

Indeed for a member x, every y in them has (y×x)/(Md) integral in Γ_x of length O(K/(Md)). Its shortest length is ≥√S A^{-o(1)}. Apply the disk bound and bounded preimages. For close partners replace K by O(S²/D), giving ≤ A^o(1)(1+A^{1/3}/M²) at d=1. These estimates are uniform.

Take L=log A, P=L^.5, Q=L^300, α=.66, β=2α−1=.32. At a cell of scale B≥1 impose common windows of h_p=⌈(5/β)log P/log p⌉ labels on the next digits at every p<P, exactly as in P1 §7. Maximize the resulting size divided by B^α over the cells and windows. Write X for the chosen set, n=|X|. The cost at the root is A^o(1), so

    n ≥ A^(1/150−o(1)) B^.66,      B ≥ A^.018                      (9)

for large A, the second inequality by (8). Thus A^o(1)=B^o(1). For a prime set in [P,∞) of product d≤√B, joint next-class mass in X is ≤d^{−β} by the label split of P1 §2. At p<P, any prescribed next h_p class digits have mass ≤P^{-5} if p^{h_p}≤√B, by replenishing the one window as in P1 §7. Here p^{h_p}≤P^{1+5/β}≤√B for large A.

Every non-close pair has a handler after deletion of the fixed cell prefixes. A handler p<P requires equality throughout the next h_p class digits. A handler p≥P requires equality in its next class. In this cell that class equality is equivalent to Mp dividing content(x×y), including when p divides M.

## 3. Controlling all primes below B^.305

Use P1 §2 on [P,Q) with (8) replacing its capacity bound. Its estimate for the exceptional count is ≤A^o(1) B^.58=o(n) by (9). For all other members there is a list H_x of next-class atoms of product ≤√B whose omitted marginal mass is ≤s=P^{−β/4}=L^{−.04}. Each list has length ≤k=⌈log B/(2 log P)⌉.

For Q≤p<B^.305 divide into dyadic bands [U,2U), starting at Q, truncating the last. For all but o(n) members, simultaneously over bands,

    Σ_{p in band} v_p(x) ≤ U^{−.003},                          (10)

where v_p is next-class relative size in X. To see it, each v_p≤U^{−.32}. Let j be the nearest integer to log B/(2 log U), at least one. For x violating (10), the sum of products of v_p over ordered j-tuples of distinct primes in the band is at least (U^{−.003}/2)^j, by successively excluding used primes: j U^{−.32}≤U^{−.003}/2 since U≥L^300. By the box inequality (2) in P1 and (8) the count of such x is at most

    A^o(1) (4 U^.003)^j (U^j+B/U^j)
    ≤ B^(.6525+.003·.6525+o(1)) = o(n/log B).

Here U^j and B/U^j are each ≤√(BU), and 4^j=B^o(1). This proves (10).

Let G' consist of the remaining g=(1−o(1))n good members. Their lists satisfy the spread bound (4) of P1. We need three selections with small marginal bias, and a bound on each conditional point mass to use a geometric sieve.

## 4. Three smooth selections

Take t=1+10^{-6}. Independently for each atom in [P,Q), assign it to one of R₁,R₂,R₃ with probability q each, otherwise to none. Fix q small enough for (6) of P1 and 3q<1. Use independent private randomness for each side. The sampling rule can be chosen to have all four properties:

* success probability ≥.8 on each side,
* on success the selected x has H_x⊆R_i,
* unconditional probability of each x at most 1/g,
* conditional on R_i, probability of any given x at most B^o(1)/n, uniformly.

Here and below failure is a separate symbol. To obtain the last property, first privately sample m indices uniformly with replacement from G', where

    r=(log L)^6,       m=⌈r^{3k}⌉=B^o(1).

With probability 1−o(1), the fraction of these indices whose list contains any given nonempty T of size j≤k is ≤r^{-j} simultaneously. Indeed the true fraction is ≤2P^{−βj}≤r^{-j}/4. The binomial upper tail is ≤exp(−c₁m r^{-j}) by exponential Markov (use exp of the count). There are ≤(1+3Q³)^k possible sets and m r^{-k} dominates the logarithm of this number. Fail on a bad sample. On a good one apply P1 §3 to its indices, possibly repeated, with spread parameter r/10 on every tenth-size subfamily. Its discarded weight bound still tends to zero since the number of rounds is O(log L) and √r=(log L)^3. The flow gives success ≥.9 and marginal mass ≤1/m per sampled index. Averaging proves the first three properties. Conditional on the color set, x must occur in the independent sample, of probability ≤m/g. This proves the fourth.

Any two sides satisfy P1 (7) for sets of members with denominator g, since their color law is the same two-point law. Therefore with probability 1−o(1) there is no pair of successful outputs with a possible handler below B^.305:

* for p<P sum the common-window bounds as in P1 §7,
* on [P,Q) sum the omitted classes as in P1 §5, using 900(t−1)<.04,
* on each remaining band use (10) for the full list of its classes. The bound is O((U³)^{1−1/t}(U^{−.003})^{1/t}), summable to o(1) over the dyadic bands.

The probability of equality or a close pair among successful outputs is o(1) too. Conditional on all colors, selections are independent, with point masses bounded as above. The close count in §2 divided by n is polynomially small since A^{1/3}/M²≤B^{1/3}. Thus all three succeed with probability ≥.4, and the probability of success of all three with any edge missing a handler ≥B^.305 is o(1).

The next two sections contradict this conclusion using the same conditional independence. No compatibility of independently optimized block maxima is assumed.

## 5. Projection of the high-prime neighbors of an anchor

Condition on the colors. Write μ_i for the conditional subprobability measures on successful members, each with point masses ≤B^{−.66+o(1)} by §4. Integrals in this section are over successes. Call an edge high if it has a handler ≥B^.305. For each x in the first side discard from the second and third sides all y not high with x. The expected product of the two remaining masses, integrated against μ₁(x) and averaged over colors, is ≥.4−o(1). The expected mass of pairs (y,z) in those two measures without a high edge is o(1) by §4.

For each remaining y, write g_y=content(y×x)/M, a positive integer ≤B^(.5+o(1)), since the nonzero vector (y×x)/(Mg_y) belongs to Γ_x. There is a unique prime q_y≥B^.305 dividing g_y. It occurs to the first power in g_y. Remove y with q_y>B^.345 on each side. Uniformly in x the number removed is at most

    B^o(1) Σ_{B^.345<q≤B^(.5+o(1))} (1+B/q²) ≤ B^(.655+o(1))

by (8), hence the lost mass is o(1). Pairs with q_y=q_z have mass o(1): for each y there are at most B^(.39+o(1)) such z by (8). Let ν₂,ν₃ denote the measures after deletion of the large q's. Their masses are a₂,a₃. Removing the large q values loses o(1) from the integrated product, so its lower bound .4−o(1) persists. Equal-q pairs will be included in the error, without conditioning one side on the other.

Map y to the lattice vector

    v_y=(y×x)/(M q_y) ∈ Γ_x.

In a reduced basis of Γ_x the coordinates are integers bounded by R=B^(.195+o(1)), since the shortest length is √S A^{-o(1)} and |y×x|=O(K). For fixed q and v, the vector y×x is fixed, giving O(1) preimages. Thus the pushforwards of ν₂ and ν₃ to the same planar box each have maximum mass ≤B^(.345−.66+o(1))=B^{−.315+o(1)}. Primitivity of v_y is unnecessary.

Write Δ(y,z) for the determinant in these two coordinates. If q_y≠q_z and (y,z) is high, its high handler p is distinct from both q_y and q_z. Indeed if p=q_y, then x,y and y,z are respectively proportional modulo Mp, hence so are x,z, contradicting uniqueness of q_z. The proportionality uses units by primitivity. Now z≡u y modulo Mp for some unit u. Crossing with x and dividing by M gives

    q_z v_z ≡ u q_y v_y (mod p Γ_x).

The congruence holds in Γ_x since the quotient after subtraction and division by p is itself a cross product with x. Thus p divides Δ. This also covers p dividing the original modulus M.

The determinant has size ≤B^(.39+o(1)). Unless zero, a determinant divisible by p≥B^.305 cannot have any prime divisor in

    J=[B^.090, B^.095],

since .090+.305>.39. Define b as the ν₂×ν₃ mass of pairs with equal q or without a high edge. Its integral against μ₁ and the colors is o(1). For Δ≠0 the number of distinct prime divisors in J is bounded by an absolute constant, so the sum over primes ℓ∈J of the masses of nonzero determinants divisible by ℓ is O(b). For Δ=0, given y there are O(R) nonzero integer vectors in the box collinear with v_y. The sum of the zero-determinant masses over these primes is at most

    O(B^.095 R B^{−.315+o(1)}) = o(1).

Consequently the sum of all divisibility masses over ℓ∈J is O(b)+o(1), uniformly at each x and color outcome.

## 6. A lower bound from directions over a power range

We give details to account for repeated vectors and for residues zero modulo ℓ. For either pushforward measure ν of mass a, partition the box by the projective direction modulo ℓ, assigning the zero residue to one fixed direction arbitrarily. Each direction then contains at most ℓ residue vectors. Put

    V_ℓ(ν)=Σ_d (ν_d−a/(ℓ+1))²,

where ν_d denotes mass in direction d. If b_d is the number of residues assigned to direction d, insert the intermediate value a b_d/ℓ² in each difference. Cauchy–Schwarz and the squared error from this comparison give

    V_ℓ(ν) ≤ 2ℓ Σ_{u mod ℓ} (ν(u)−a/ℓ²)² + O(ℓ^{−4}).

Indeed b_d is ℓ once and ℓ−1 otherwise, so the sum of squares of b_d/ℓ²−1/(ℓ+1) is O(ℓ^{−4}). Finite Fourier orthogonality turns the first term into (2/ℓ) Σ_{h≠0 mod ℓ} |ν̂(h/ℓ)|², with ν̂(θ)=Σ_v ν(v) exp(2πi v·θ).

Here is the required large sieve bound. All frequency pairs h/ℓ for primes in J and nonzero h are distinct. All distinct values of either scalar coordinate are separated on the circle by at least H^{-2}, H=B^.095, by the denominator bound. For the larger Cartesian product of the two coordinate sets, the Gram matrix of exponentials on the integer box has absolute row sums O((R+H² log(2H))²). In one dimension the geometric sum is bounded by the minimum of 2⌈R⌉+1 and 1/(2||θ||) off the diagonal, with ||θ|| the distance to the nearest integer. Sum in distance order on each side, then multiply the two bounds. By the row-sum bound for a Hermitian matrix, or Cauchy–Schwarz and symmetry, this bounds the squared operator norm. Hence

    Σ_{ℓ∈J prime} V_ℓ(ν)
      ≪ B^{−.090}(R+H² log(2H))² Σ_v ν(v)² + o(1)
      ≤ B^{−.090+.390−.315+o(1)} + o(1) = o(1).

For each ℓ, a match of assigned directions implies ℓ divides Δ, also when a vector is zero modulo ℓ. The mass of such matches is at least

    a₂ a₃/(ℓ+1) − √(V_ℓ(ν₂)V_ℓ(ν₃)).

Summing the errors costs o(1) by Cauchy–Schwarz. The sum of 1/(ℓ+1) over primes of J is bounded below by an absolute positive constant. For an elementary verification put θ(u)=Σ_{p≤u}log p. Primes in (m,2m] divide the middle binomial coefficient, so dyadic summation gives θ(u)≤C u. Conversely the middle binomial is ≥4^m/(2m+1), and its p-adic valuation is at most the number of powers p^i≤2m by the floor formula for factorials. Powers of exponent at least two contribute O(√m log²(2m)) to the logarithm. This gives θ(u)≥c u for large u. With fixed D>2C/c, each interval (v/D,v] in J therefore contributes ≫1/log B to the reciprocal sum. There are ≫log B disjoint such intervals.

Combining the lower and upper estimates proves

    c' a₂ a₃ ≤ O(b)+o(1).

Integrating against μ₁ and averaging over the colors contradicts §5. This proves the grid statement. The conversion from excluding all sequences K^(4.2−o(1)) or larger to existence of a fixed δ>0 follows by the contrapositive, choosing successive K with exponent >4.2−1/j if no such δ exists.

## 7. Numerical margins and scope

The margins in this proof are strict. In particular .305 controls the low-prime box exponent .6525·1.003<.66. The upper cutoff .345 gives the discarded tail exponent .655<.66. In the sieve, .090+.305>.390 and 2·.095<.195. The error exponents for the large sieve and the zero determinant are −.015 and −.025. The proof makes no claim to a useful numerical value of δ.

The grid hypothesis was used at localization (interior lattice points force a forbidden pair), in the common integer normal and label representation, and in the anchor lattice. No transfer to arbitrary separated points or to a real unit sphere follows from this argument alone.
