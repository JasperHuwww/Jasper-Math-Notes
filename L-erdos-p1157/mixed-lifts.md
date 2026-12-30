# Supersaturation in lifts by arbitrary Latin squares with one randomized vertex class

**Shorter proof.** [Two-row test](two-row-test.md) simplifies the deterministic argument and proves the simultaneous theorem without the auxiliary approximations in §§9–10.

[PROOF, local draft] This concerns **every fixed positive density**. It is independent of the half-density analysis. Sections 1–4 randomize only the internal symbol labels. **The final theorem in §10** allows arbitrary partial blocks, any one prescribed class per block randomized independently and uniformly, and a quotient bound summed over the three orientations. [Transitive lifts](transitive-lifts.md) allows weaker distributions for $\log r=o(m^2)$ by [block moments](block-moments.md). The internal Latin squares themselves are arbitrary. No relative growth condition, mixing of the quotient or mixing of the internal Latin squares is required. There is also a deterministic four-coefficient test for affine lifts.

## 1. Statement

Let $Q$ be a partial Latin square on rows $Y$, columns $Z$ and letters $X$, all of size $m$. Use the orientation with letters $X$. Assume that for each fixed $\delta>0$ every subset of $\delta m^2$ or more occupied cells of $Q$ has at least $b(\delta)m^3$ ordered boxes in this orientation, including trivial boxes, for some positive bound independent of $m$. This assumes only the one specified orientation. A full Latin square is allowed.

For each occupied $(y,z)$ with $Q(y,z)=x$, put any order-$r$ Latin square on its block of internal rows and columns. Its $r$ symbols are relabelled by an independent uniform bijection onto the internal labels of $x$. The resulting partial Latin square $L$ has order $n=mr$ and letters $(x,a)$. Empty quotient cells carry no edges.

**Theorem.** As $m\to\infty$, for each fixed $\kappa>0$, with probability tending to one **every** subset of $L$ of at least $\kappa n^2$ cells has $\Omega_{\kappa,b}(n^3)$ nontrivial ordered boxes of this orientation. The bound and probability are uniform in $r$ and the deterministic input squares. The subsets may be chosen after all permutations are known.

Sections 7–8 extend this to arbitrary **partial** Latin blocks and give a second choice of randomization.

The deterministic estimate in §§2–3 implies a relative counting lemma in its own right. The proof uses the same box Cauchy–Schwarz step as [Theorem Q](theorem-Q.md), but estimates the internal modes before averaging over the quotient letters. The argument does not use either of the fibre assumptions in [extension counting §1](extension-counting.md).

## 2. A test on four blocks

For an incident $x,y$ write $z=Q_x(y)$ for the unique column at letter $x$ in row $y$. For $a\in[r]$ let $H_{x,y,a}$ take the internal row coordinate to the internal column coordinate in block $(y,Q_x(y))$ by the matching labelled $a$. Each $H$ is a permutation, and for fixed internal row the $r$ images are distinct as $a$ varies. Use the same physical ordering of the internal coordinates across all blocks in each quotient row and column.

For a quotient rectangle $B=(y_1,y_2,z_1,z_2)$, its internal coordinates are $(b_1,b_2,t_1,t_2)\in[r]^4$. It is immaterial whether its four corners are occupied. A move at $(x,a)$ is defined if $Q_x$ is defined at both $y_i$ and its inverse is defined at both $z_j$. Put $\tilde y_j=Q_x^{-1}(z_j)$. The new coordinates are
$$
\left(H_{x,\tilde y_1,a}^{-1}(t_1),H_{x,\tilde y_2,a}^{-1}(t_2),
H_{x,y_1,a}(b_1),H_{x,y_2,a}(b_2)\right)
\tag{1}
$$
in the rectangle $(\tilde y_1,\tilde y_2,Q_x(y_1),Q_x(y_2))$. For each $x$ this is a partial involution of quotient rectangles, with all internal coordinates allowed wherever it is defined.

Let $P_{B,x}$ be the average over $a$ of the permutation **pushforwards** in (1), from the indicated source block to its target. Set $P_{B,x}=0$ if undefined. On the mean-zero subspace of the $r^4$-point source use the positive contraction
$$
G_{B,x}=(P_{B,x})^*P_{B,x}.
$$
Each defined permutation preserves means and the zero-mean space. Define the deterministic parameter
$$
\Lambda=\mathbb E_B
\left\|\frac1m\sum_{x\in X}G_{B,x}\right\|_{\rm op}
\tag{2}
$$
where $B$ has four independent uniform coordinates and the norm is on that subspace. If $r=1$ the norm there is zero.

For a real function $k$ on cells with $|k|\le1$ (zero extension allowed), put
$$
\mathcal C(k)=\sup_{|U|,|V|,|\psi|\le1}
\left|\mathbb E_{y,b,z,t} k(y,b,z,t)U(y,b)V(z,t)\psi(y,z)\right|.
$$
Thus the ordinary row and column tests may be multiplied by arbitrary quotient-cell weights. For any other three real tests of absolute value at most one,
$$
n^{-3}|N_L(f,g,h,k)|\le (\Lambda+\mathcal C(k))^{1/8}.
\tag{3}
$$
Here $N_L$ sums over ordered matched pairs of actual edges at positions 2 and 3, with no occupancy restriction on the diagonals 1 and 4 beyond the tests supplied. The bound applies equally to slot 1.

Here are the details. For each full letter $s$ let $T_s$ be the involution of cells defined by crossing the matching of $s$, and set $k_s=k\circ T_s$ on its domain and zero otherwise. Use normalized expectations throughout. In the box count based at a first diagonal cell $(i,j)$, the antidiagonal tests are functions of $(i,s)$ and $(j,s)$ respectively, zero for undefined incidences. Cauchy–Schwarz in $(i,j)$ removes $f$ and gives
$$
|n^{-3}N_L|^2
\le \mathbb E_{s,s'}\|k_s k_{s'}\|_\square ,
$$
where $\|h\|_\square^4=\mathbb E_{i,i',j,j'}h(i,j)h(i',j)h(i,j')h(i',j')$. Indeed for fixed $s,s'$ the other factors are a bounded row test and a bounded column test, controlled by the normalized box norm by two more Cauchy–Schwarz inequalities. By fourth powers and expansion,
$$
|n^{-3}N_L|^8
\le \mathbb E_{s,s'}\|k_s k_{s'}\|_\square^4
=\|W\,\Box k\|_2^2,\quad
W=\mathbb E_s T_s^{\otimes 2},
$$
where $\Box k$ denotes the pointwise product on the four corners. This identity uses that every matching domain is a rectangle. All undefined moves act as zero. Pullback and pushforward of the entire rectangle move agree because it is a partial involution.

Let $R_B$ denote the internal mean of $\Box k$ in quotient rectangle $B$. Even if $k$ has zero mean in each quotient cell, $R_B$ need not be zero because the four factors share internal coordinates. Instead,
$$
\mathbb E_B R_B^2\le\mathbb E_B |R_B|\le\mathcal C(k).
$$
Indeed insert $\operatorname{sgn} R_B$ in the four-corner integral and fix the second full row and second full column. The sign becomes a weight on the first quotient cell, the two adjacent factors are a row test and a column test, and the opposite factor is constant.

Block constants and their orthogonal complement are invariant under all moves. The constant component costs at most $\mathcal C(k)$ by contraction. On the other component write $h_B=\Box k-R_B$, of normalized internal squared norm at most one. Jensen in the quotient letter, grouping the pushforwards from their sources, gives
$$
\|W h\|_2^2\le\mathbb E_{B,x}\|P_{B,x}h_B\|_2^2
=\mathbb E_B\left\langle h_B,\left(\mathbb E_x G_{B,x}\right)h_B\right\rangle\le\Lambda.
$$
This proves (3). All inner products and norms here are normalized.

## 3. From the test to deterministic transfer

**Claim.** If $\Lambda=o(1)$ and $m\to\infty$ then the conclusion of §1 holds deterministically. This does not require the fibres themselves to be cut-quasirandom.

### 3.1. A weighted approximation on triples

Use zero extension for empty quotient cells. For any bounded test $Z(y,z,x,b,t,a)$ write
$$
\begin{aligned}
\mu(Z)&=m^{-2}\sum_{Q(y,z)=x}\mathbb E_{a,b} Z(y,z,x,b,H_{x,y,a}(b),a),\\
\mu_0(Z)&=m^{-2}\sum_{Q(y,z)=x}\mathbb E_{a,b,t} Z(y,z,x,b,t,a).
\end{aligned}
$$
The sum runs over the occupied quotient cells with their letters. We first prove
$$
|(\mu-\mu_0)(\psi(y,z)U(y,b)V(z,t)J(x,a))|=o(1)
\tag{4}
$$
uniformly for real tests bounded by one. The freedom to choose $\psi$ on the entire quotient is important.

To see this consider the internal **single-cell** pushforward $P^1_{y,z,x}$, the analogue of (1) with just one row and one column, again averaged over $a$. Let $d_x$ be the number of quotient cells with letter $x$, divided by $m$. For a family of functions $h_{y,z}(b,t)$ of block mean zero and normalized internal norm at most one, applying (2) to the same functions on rectangles independent of the second internal row and column gives
$$
\mathbb E_{y,z,x} d_x^2\|P^1_{y,z,x}h_{y,z}\|_2^2\le\Lambda.
$$
Indeed a second independent quotient row and column allow the move with probability $d_x^2$, and the second internal coordinates remain constant in the test. For $d_x<\tau$ the unweighted contribution to the average is at most $\tau^2$ by the same domain count on the first cell. Else remove the weight at cost $\tau^{-2}$. Thus the unweighted mean of the squared norms is $o(1)$.

Centre $U$ at each $y$. Its removed mean gives no discrepancy in (4), by the uniformity of $H_{x,y,a}(b)$ for uniform $b$. For the centred $U$ use Cauchy–Schwarz against $J$ in $(x,a)$, writing the remaining expression as an average over $y,b$ with $z=Q_x(y)$. On expanding the square, the two rows $y,y'$ have columns $z=Q_x(y),z'=Q_x(y')$. The internal product is
$$
\mathbb E_{a,b,b'} U(y,b)V(z,H_{x,y,a}b)
                      U(y',b')V(z',H_{x,y',a}b').
$$
This is the inner product of $P^1_{y,z',x}h_{y,z'}$ with $h_{y',z}$ for $h_{y,z'}=U(y,\cdot)V(z',\cdot)$, by the change of variable $t'=H_{x,y',a}b'$. These functions have mean zero and norm at most one. Take the absolute value, drop the two quotient weights, and change $y'$ to $z'$. The preceding unweighted bound and Cauchy–Schwarz prove (4).

### 3.2. Two diagonal replacements

Let $F$ be any indicator on occupied cells of density at least $\kappa$ in the full square. For fixed $\epsilon>0$ choose partitions of the **whole** row and column sets into at most $K=K(\epsilon)$ classes each, and let $P$ be the average of $F$ conditional on the two classes and the quotient cell. We can arrange $\mathcal C(F-P)\le\epsilon$. Indeed signed tests can be replaced by sign-valued tests by multilinearity. Split the row and column partitions by their sign tests. Together with the already recorded quotient cell this captures the whole witness, giving an energy increment of at least $\epsilon^2$ on the uniform full cell space. Thus $K=2^{\lceil\epsilon^{-2}\rceil}$ suffices.

Put $\tau=\kappa/4$, $D=1_{\{P\ge\tau\}}$, and $G=FD$. Then $\mu(G)\ge\kappa-\tau$. Restrict the two matched edge tests to $G$. By (3) and symmetry, changing the two diagonal inputs to $P$ costs at most $2(\Lambda+\epsilon)^{1/8}$ in normalized count. Hence
$$
n^{-3}N_L(F,F,F,F)
\ge \tau^2 n^{-3}N_L(D,G,G,D)-2(\Lambda+\epsilon)^{1/8}. \tag{5}
$$
No cut estimate for $D$ is needed.

### 3.3. Modelling the two matched edges

For any fixed $\eta>0$ there is $0\le A\le D$ on the enlarged space of $\mu_0$ with
$$
|\mu(G\psi UVJ)-\mu_0(A\psi UVJ)|\le \eta+o(1)
\tag{6}
$$
for the tests in (4). Indeed start with the row and column partitions above, one symbol class and all quotient cells distinguished. Project $G$ on actual edges under $\mu$ and refine each of the three vertex partitions by the sign tests whenever the discrepancy on actual edges exceeds $\eta$. At most $\lceil\eta^{-2}\rceil$ steps are required by the same projection energy bound. Extend the resulting averages by zero on unoccupied atoms. They are bounded by $D$ everywhere since $D$ was measurable at the start. On each triple of vertex classes the model is just a bounded function of the quotient cell, so (4) applies, with a bounded number of terms depending only on $\epsilon,\eta$. This proves (6).

In the quotient box sum, at a fixed matched letter $x$ use $y,y'$ for its two incident rows and $z=Q_x(y),z'=Q_x(y')$ for their matched columns. The two diagonal masks use $(y,z'),(y',z)$. Expand each as a sum of at most $K^2$ products of one quotient weight, one global row-class indicator and one global column-class indicator. In a product of two such terms the internal row and column factors regroup into tests on the two matched edges individually. The remaining scalar weight may depend arbitrarily on $(x,y,y')$.

At fixed $x,a$ the two matched internal rows are independent. In each term first fix $y'$ and integrate the second edge with its tests, obtaining a bounded function of $(x,a)$, zero on missing incidences. The scalar weight now depends on $(x,y)$, equivalently on the first quotient cell $(y,z)$. Thus (6) changes the first edge to independent internal coordinates with weight $A$, at cost at most $\eta+o(1)$ after averaging. To replace the second edge fix $y$ and integrate the already replaced first edge in precisely the same way. This is why a common bounded partition of the full vertices and the arbitrary quotient test in (4) suffice. The total cost is at most $2K^4(\eta+o(1))$.

Write $T$ for the resulting normalized sum. It uses independent uniform $b,b',t,t',a$ per quotient box, with factors
$$
D(y,b,z',t')D(y',b',z,t)
 A(y,z,x,b,t,a) A(y',z',x,b',t',a).
$$

### 3.4. Sampling on the quotient

Choose independently one internal coordinate per quotient vertex in each part. On occupied quotient cells use the values of $A$ at these samples as a random weight $R$. By (6), the expected density is at least $\kappa-\tau-\eta-o(1)\ge\kappa/2$ for $\eta\le\kappa/8$ and large $m$. With probability at least $\kappa/4$ this density is at least $\kappa/4$. On that event the cells of weight at least $\kappa/8$ have density at least $\kappa/8$. The expected weighted quotient box count normalized by $m^3$ is therefore at least
$$
b_*=(\kappa/4)(\kappa/8)^4 b(\kappa/8)>0.
$$
On every nontrivial quotient box its contribution is at most that to $T$, since on the diagonals $A\le D$, and the five remaining sampled coordinates are independent. Trivial quotient boxes have total normalized weight at most $1/m$. Thus $T\ge b_*-1/m$.

Choose $\epsilon$ so small that $2(2\epsilon)^{1/8}\le\tau^2 b_*/8$, then $\eta\le\kappa/8$ with $2K^4\eta\le b_*/8$, and let $m$ grow to absorb all other errors. Formula (5) now gives a positive uniform lower bound. Only $O(n^2)$ ordered boxes of $L$ are trivial. This proves the deterministic claim.

## 4. Random symbol relabellings give the test, with no aspect-ratio restriction

For $y_1\ne y_2,z_1\ne z_2$, skip at most four letters $x$ for which $y_i=\tilde y_j$ for some $i,j$, equivalently the letter of one of the four quotient cells. For every other defined move the four internal permutations in (1) come from four different blocks. Different $x$ use disjoint sets of blocks as well. Call these letters good, including undefined moves with operator zero. The omitted letters contribute at most $4/m$ to the norm in (2). Rectangles with a repeated row or column have proportion at most $2/m$ and can be discarded at that cost.

For fixed such $B$ and good $x$ the random $G_{B,x}$ are independent across $x$. Assume first $r\to\infty$. On the mean-zero subspace,
$$
0\preceq G_{B,x}\preceq I,\qquad
\mathbb E G_{B,x}\preceq \frac1{r-1}I. \tag{7}
$$
Indeed expand $P^*P$ by two internal labels $a,a'$. Equal labels give the identity for defined moves. For distinct labels, in each of the four coordinates the composition of a matching and the inverse of a different matching has expectation $(\mathbf J-I)/(r-1)$, where $\mathbf J$ is the all-ones matrix. For a fixed starting point, after the first image is fixed the second matching returns uniformly to one of the $r-1$ other points by Latin bijectivity. This argument also applies if the first matching is an inverse. The swap of the coordinate pairs in (1) cancels on composition. Independence across the four blocks gives a tensor product of the four displayed matrices. Its eigenvalues on the nonconstant space have the form $(-1/(r-1))^j$ with $1\le j\le4$. Hence the largest possible eigenvalue of the average in (7) is bounded by $1/r+(1-1/r)/(r-1)^2=1/(r-1)$.

For clarity a short trace bound avoids any external matrix concentration input. For symmetric $C$ and $0\preceq G\preceq I$ put $h(t)=\operatorname{tr}\exp(C+tG)$. Then $h''(t)\le h'(t)$. Indeed in an eigenbasis of $C+tG$ with eigenvalues $\lambda_i$, differentiating the exponential series gives
$$
h''(t)=\sum_{i,j}|G_{ij}|^2\int_0^1 e^{(1-s)\lambda_i+s\lambda_j}\,ds
\le \operatorname{tr}(e^{C+tG}G^2)\le h'(t).
$$
For the integral formula, differentiate each matrix power with the derivative in each possible position and integrate the resulting monomials $(1-s)^j s^k/(j!k!)$ to recover $1/(j+k+1)!$. The inequality uses the chord bound for the exponential. Integrating gives $h(t)\le h(0)+(e^t-1)h'(0)$ for $t\ge0$. Add one independent summand at a time to $C=t\sum G_{B,x}$, taking conditional expectation using (7). With $S_B$ the good sum, for $t>0$
$$
\Pr(\|S_B\|>\delta m)
\le r^4\exp\left(-t\delta m+\frac{m(e^t-1)}{r-1}\right).
\tag{8}
$$
This follows by bounding the largest exponential eigenvalue by the trace. Taking $t=\tfrac12\log(r-1)$ makes the right side tend to zero for every fixed $\delta>0$ whenever **both** $r,m\to\infty$, even if $r$ grows arbitrarily fast compared with $m$. The estimate is uniform over the allowed $B$. Hence $\mathbb E\Lambda=o(1)$ and Markov suffices. No union bound over subsets or rectangles is needed.

For precise uniformity in §1, fix $\kappa$ and the quotient bound. By §3 there are $\lambda_0>0$ and $m_0$ such that $\Lambda\le\lambda_0$ and $m\ge m_0$ suffice, since all small errors there are controlled by $\Lambda$ and $1/m$. Choose a large fixed $r_0$ and use (8) with $\delta=\lambda_0/4$ for $r\ge r_0$. The probability in (8) tends uniformly to zero as $m$ grows by the same exponent. By Markov the fraction of bad rectangles tends to zero in probability, giving $\Lambda\le\lambda_0$ with high probability. For $r<r_0$ some fixed internal triple $(b,t,a)$ occurs among at least $(\kappa/r_0)m^2$ marked quotient edges by averaging over the $r^3$ possibilities. Every ordered quotient box in that set lifts at those fixed internal values. This deterministic bound loses at most a factor $r_0^3$ in normalization and completes §1.

## 5. Deterministic affine lifts

Let the internal coordinates be a finite field $K$ of order $r$. In block $(y,Q_x(y))$ use the matchings
$$
H_{x,y,a}(b)=a+\lambda_{x,y} b+e_{x,y},\qquad \lambda_{x,y}\in K^\times,
$$
with arbitrary offsets $e_{x,y}$. Then (2) admits a direct test. As $a$ varies, the four images in (1) are translates of the images at $a=0$. On the **source** coordinates this is equivalent to translating by
$$
a\,v_{B,x},\qquad
v_{B,x}=(\lambda_{x,y_1}^{-1},\lambda_{x,y_2}^{-1},-1,-1)
$$
in the displayed convention. This particular parametrization always leaves the frequency of $t_1-t_2$ invariant. Scaling the internal **letter** in each block can break that obstruction for (2). The one-sided test of §9 avoids it altogether.

More generally take
$$
H_{x,y,a}(b)=\alpha_{x,y}a+\beta_{x,y}b+e_{x,y},
\qquad \alpha_{x,y},\beta_{x,y}\in K^\times.
$$
Now the source direction is
$$
v_{B,x}=(\alpha_{x,y_1}/\beta_{x,y_1},\alpha_{x,y_2}/\beta_{x,y_2},
-\alpha_{x,\tilde y_1},-\alpha_{x,\tilde y_2}).
\tag{9}
$$
Indeed translating the input $t_j$ by $-\alpha_{x,\tilde y_j} a$ accounts for the inverse at $a$, and translating $b_i$ by $(\alpha_{x,y_i}/\beta_{x,y_i})a$ accounts for the forward map. The remaining permutation at $a=0$ is an isometry. Thus $G_{B,x}$ is exactly projection onto invariants of translation by $K v_{B,x}$. In the additive Fourier basis indexed by $\xi\in K^4$ the eigenvalue is $1_{\{\xi\cdot v_{B,x}=0\}}$. This uses the characters $u\mapsto\chi(\xi\cdot u)$ for a single fixed nontrivial additive character $\chi$ of $K$. They are orthogonal because a nonzero linear form on $K^4$ is surjective.

Consequently it suffices that for typical quotient rectangles, **no linear hyperplane through zero contains a positive proportion of the directions**, counted with denominator $m$ and ignoring undefined moves. This criterion is independent of every offset. In particular one may take $\beta=1$ throughout and use only relabellings of the internal symbols of additive group tables.

For iid uniform $\alpha\in K^\times$ and $\beta=1$, the test holds with high probability as $m,r\to\infty$ without a growth restriction. For fixed $B$ and good $x$ the directions are independent with independent nonzero coordinates. Each fixed proper subspace has probability at most $1/(r-1)$ by solving for one coordinate. The expected proportion of exceptional rectangles follows for instance by (8), since the individual projections are diagonal and have expectation at most $1/(r-1)$ on nonconstant frequencies. This also handles fixed deterministic nonzero $\beta$.

### An explicit example

Take $K=\mathbb F_p$ with $p$ an odd prime tending to infinity and $Q(y,z)=y+z$ on $K$. Set $\beta=1$, and take
$$
\alpha_{x,y}=\begin{cases}(x+y)^{-1}&x+y\ne0,\\1&x+y=0.\end{cases}
$$
Here $\tilde y_j=x-z_j$. For all but $O(1/p)$ of the rectangles, the four poles $-y_1,-y_2,z_1/2,z_2/2$ are pairwise distinct. Off these poles the four functions in (9) are reciprocal linear functions with distinct poles and nonzero numerator. A nontrivial linear combination has nonzero numerator after multiplication by the common denominator, as seen at the four poles. Its degree is at most three. Hence even allowing all four poles as exceptions, at most seven choices of $x$ lie in any prescribed hyperplane. This proves $\Lambda=O(1/p)$, uniformly in the offsets.

For completeness the quotient supersaturation used here follows from the [finite multidimensional Szemerédi theorem, as stated on p. 4](https://arxiv.org/pdf/1603.00894#page=4). Choose a fixed grid side $k$ at density $\delta/2$ for the axis-parallel unit square pattern. Sample a grid $(y+i h,z+j h)$ with uniform $y,z$ and uniform nonzero $h$, $1\le i,j\le k$. For $p>k$ at least $\delta/2$ of these grids have density at least $\delta/2$. Each contains a marked square. For fixed grid start and positive integer step the image square is uniform among the $p^2(p-1)$ positive-parameter choices, since multiplication by that integer permutes $K^\times$. At most $k^3$ grid patterns are possible. A union bound yields a uniform positive normalized count. Thus §3 gives supersaturation in this order-$p^2$ lift with arbitrary offsets. It gives the full $p^6$ scale, whereas a single dense order-$p$ block only gives the $p^3$ scale.

## 6. Scope

This proves deterministic transfer from the quotient under (2) with small parameter, and verifies that test for arbitrary input Latin blocks after randomizing just one label class. It does not show that an arbitrary prescribed system of relabellings satisfies (2). For example a translation invariant direction in §5 can make the parameter large even on a lift known to contain many boxes. One should first try a different orientation or quotient before interpreting a large parameter as evidence for a counterexample.

## 7. Arbitrary partial Latin blocks, still randomizing only the symbols

**Corollary.** The random theorem in §1 continues to hold if every quotient block is prescribed as an arbitrary partial Latin square of order $r$, with exactly the same randomization of the $r$ symbol labels. There is no lower bound on the density of individual blocks. The marked set must have density at least $\kappa$ in the full order-$mr$ array as before.

Here are details including the coupling required for adversarial subsets. First extend each prescribed block to a full Latin square of order $2r$, using the original row, column and symbol sets as the first $r$ of each kind. For clarity, a bipartite graph of maximum degree at most $r$ is a union of $r$ matchings. Pad the sides to equal sizes and add edges, allowing multiplicities, between deficient vertices until $r$-regular. A regular bipartite multigraph of positive degree satisfies Hall's condition by counting edges at a subset and its neighbours, so remove a perfect matching and repeat. Apply the decomposition to the holes in the original square and label them by $r$ fresh symbols. Next complete each of the $r$ old rows to a permutation of all $2r$ symbols by assigning its missing symbols to the $r$ new columns. Use the same decomposition of the missing row-symbol graph, whose row degrees are $r$ and symbol degrees at most $r$. Finally the graph of missing column-symbol pairs is $r$-regular and decomposes into the $r$ new rows. This proves the embedding.

For each block sample an independent uniform permutation $\pi$ of all $2r$ symbols. On old symbols $i$ where $\pi(i)\le r$ retain that assignment, and complete these assignments by a uniform bijection of the remaining old symbols to the remaining old targets. Call the resulting permutation on $[r]$ $\sigma$. Its distribution is uniform, by invariance under permutations of the old targets. The subset $I=\{i\le r:\pi(i)\le r\}$ is independent of $\sigma$ by the same symmetry conditional on $I$, and each old symbol belongs to $I$ with probability $1/2$. Apply this coupling independently in every block.

Suppose the small lift admits a marked set of size at least $\kappa n^2$ with fewer than $c n^3$ nontrivial boxes. Choose one such set as a function only of the small permutations, in a fixed ordering to break ties. Even conditional on all of them, in expectation half its edges agree with the large lift. With conditional probability at least $1/3$ at least a quarter of its edges agree, since the retained proportion lies in $[0,1]$. They give density at least $\kappa/16$ in the large array of order $2n$. Every box among these edges is also a box in the small marked set, since all three coordinates of every retained edge agree. Take $c$ smaller than eight times the large-array constant at density $\kappa/16$. The small failure probability is at most three times the large failure probability, which tends to zero by §1. No independence of the marks from the small permutations was used.

## 8. Another sufficient randomization for full blocks

For full Latin blocks one may instead keep all symbols fixed and relabel the internal **rows and columns** independently and uniformly in each block. This includes arbitrary prescribed relabellings on the remaining class. Indeed at each of the four distinct blocks in §4 and for distinct $a,a'$, the source composition is a fixed derangement conjugated by the uniform permutation of that source class. Its expectation is $(\mathbf J-I)/(r-1)$. Target relabellings cancel in the composition. Thus (7) and the whole proof apply. The coupling in §7 extends this version to partial blocks too, using independent row and column couplings. The conditional mean retained proportion is now $1/4$, so retain at least $1/8$ with conditional probability at least $1/7$ and apply the large-lift result at density $\kappa/32$.

## 9. A one-sided test and randomizing only one vertex class

[PROOF] We can weaken (2) and, as a consequence, permit randomizing **only the rows** in each block. Interchange the two sides for the corresponding columns-only result. Together with §4, any one of the three classes suffices, without changing the box orientation. All statements in this section use one fixed choice of class throughout the array.

Let $\Lambda_Y$ be (2) with the norm restricted to functions on $[r]^4$ whose mean in $(b_1,b_2)$ vanishes for every fixed $(t_1,t_2)$. This subspace is preserved by $G_{B,x}$ because each summand in the product of a pushforward with an adjoint acts by a separate permutation on each coordinate. It is smaller than the full mean-zero subspace. Assume only $\Lambda_Y=o(1)$ as $m\to\infty$.

**Diagonal estimate.** Replace the cut test by
$$
\mathcal C_Y(k)=\sup_{|U|,|V|\le1}
 \left|\mathbb E k(y,b,z,t) U(y,b)V(y,z,t)\right|.
$$
The second test can now use the entire column and the quotient row. In §2 project $\Box k$ onto functions independent of $(b_1,b_2)$, leaving both internal columns untouched. The projected squared norm is at most $\mathcal C_Y(k)$ by inserting the sign of the projected average and fixing the second full row and column. The sign then depends only on $(y,z,t)$. This projected component maps under $W$ into functions independent of $(t_1,t_2)$, while its orthogonal complement maps into the orthogonal complement of that image space, by the coordinate swap in (1). Thus the squared norms add, and the same Jensen argument gives (3) with $\Lambda_Y,\mathcal C_Y$.

**Triple estimate.** We need the stronger version of (4) testing $U(y,b)V(y,z,t)J(x,a)$. Centring $U$ is still valid. Denote the pushforward on the single internal row by $H_{x,y,a}$ as well as the underlying permutation. After Cauchy–Schwarz against $J$ the square is bounded by an average over $x,y,y'$ of
$$
\left|\left\langle \mathbb E_a (H_{x,y,a}U_y)\otimes(H_{x,y',a}U_{y'}),
                V_{y,Q_x(y)}\otimes V_{y',Q_x(y')}\right\rangle\right|,
\tag{10}
$$
where $U_y(b)=U(y,b)$ and $V_{y,z}(t)=V(y,z,t)$. Missing incidences have value zero. Bound (10) by the norm of the first factor, which is independent of the two column tests. Its mean square with weight $d_x^2$ is at most $\Lambda_Y$, by inserting two dummy quotient columns in (1) and using the function $U_y\otimes U_{y'}$ constant on both internal columns. Removing the weight on $d_x\ge\tau$ costs $\tau^{-2}$, and the other letters contribute at most $\tau^2$ without the weight. This proves the claimed triple estimate. It is important to take the norm **before** averaging $x$, since the two column tests in (10) can depend on $x$ through the quotient cell.

**Transfer.** In §3.2 partition the full rows only and project $F$ onto the row class, quotient row, and entire column. A failure of $\mathcal C_Y$ gives the same energy increment by splitting rows alone. The masks now have at most $K$ terms $U_i(y,b)V_i(y,z,t)$. For (6) on actual edges keep the entire $(y,z,t)$ information, refining only a row partition and a symbol partition. On each row-class and symbol-class pair the model is a bounded function of $(y,z,t)$, so the stronger triple estimate applies. The model still vanishes outside $D$.

To check the crossed occurrence of the column factors explicitly, a product of the two masks contributes terms
$$
U_i(y,b) V_i(y,z',t')\,U_j(y',b') V_j(y',z,t).
$$
Hold $y'$ fixed and average the second matched edge. With $z'=Q_x(y')$ fixed by $x,y'$, its factor $U_j(y',b')V_i(y,z',t')$ depends also on the first quotient row $y$. This is an extra dependence that cannot be absorbed directly in $J(x,a)$. We address it below.

For each $(x,y')$ form the bounded matrix in $(a,t')$
$$
R_{x,y'}(a,t')=G(y',b',z',t')U_j(y',b'),\qquad
b'=H^{-1}_{x,y',a}(t').
$$
Here the change from $b'$ to $t'$ preserves uniform measure at fixed $a$. Approximate each such matrix in normalized cut norm to precision $\sigma>0$ by a sum of at most $L=L(\sigma)$ rectangle indicators with coefficients in $[0,1]$, by the elementary two-coordinate partition energy argument. These partitions can be completely separate for different $(x,y')$. The error in the count is at most $4\sigma$ since at fixed $x,y,y'$ the other factors, after averaging the first internal row, are a bounded function of $a$ times $V_i(y,z',t')$. In each rectangle term we can now integrate $t'$ first. We are left with a bounded coefficient depending on $(x,y,y')$ and a separate test of $a$ depending only on $(x,y')$. With $y'$ fixed the former coefficient is absorbed into the first $V$-test as a quotient weight, and the latter is a valid $J(x,a)$. Thus (6) in its stronger form replaces the first edge at total cost at most $L(\eta+o(1))$. Undo the auxiliary rectangle approximation at cost at most $4\sigma$.

To replace the second edge, approximate instead the matrix of the already modelled first edge at fixed $(x,y)$, namely
$$
(a,t)\longmapsto
\mathbb E_b A(y,z,x,b,t,a)\,U_i(y,b).
$$
The same argument with roles reversed works regardless of the model complexity. Hence the total error in this step is at most $2K^2(8\sigma+L(\eta+o(1)))$. Choose $\epsilon$ and $K$ from the target $b_*$, then $\sigma$ and $L$, then $\eta$, then the size thresholds. The random sampling argument of §3.4 applies unchanged with the entire internal column sampled once per quotient column. This proves transfer under $\Lambda_Y=o(1)$.

**Random rows only.** Independently permute the internal row labels in all quotient cells, keeping both columns and letters fixed. For a good $x$ and $a\ne a'$ the two internal row coordinates of the source composition in §4 are independently conjugated derangements. Their mean matrices are $(\mathbf J-I)/(r-1)$, while the two internal column permutations have norm one and are independent of these two row permutations. On the subspace in the definition of $\Lambda_Y$ at least one of the first two factors is mean-zero in the tensor decomposition into constants and their complements. The norm of the expectation for distinct labels is therefore at most $1/(r-1)$. Including $a=a'$ gives $\mathbb E G_{B,x}\preceq(2/r)I$ there. The proof of (8) applies with $2/r$ in place of $1/(r-1)$ and the same dimension upper bound $r^4$. Bounded $r$ works as in §4 and partial blocks as in §7, coupling only the row permutations. Transposition gives the columns-only version.

**Affine consequence.** In (9) it now suffices to test hyperplanes whose normal has at least one nonzero entry among the first two. Thus $H_{x,y,a}(b)=a+\lambda_{x,y} b+e_{x,y}$, the parametrization that failed the full test, works whenever for typical distinct $y_1,y_2$ no nontrivial affine linear relation between $\lambda_{x,y_1}^{-1}$ and $\lambda_{x,y_2}^{-1}$ holds on a positive proportion of $x$. Missing incidences are ignored and the denominator is $m$. A quotient-independent example assigns distinct field elements $s_x$ to the letters and distinct $u_y$ to the rows in a field of size at least $m$. Set $\lambda_{x,y}=s_x+u_y$ when nonzero and $1$ otherwise. Clearing two distinct poles bounds the number of solutions by four including the possible poles. Thus $\Lambda_Y\le 5/m$ for **any quotient** and all offsets. The conclusion requires only the original quotient supersaturation hypothesis.

## 10. Simultaneous transfer when the quotient has supersaturation in the sum of orientations

[PROOF] In the random theorem the quotient need only satisfy the following weaker hypothesis. Every set of at least $\delta m^2$ quotient edges has at least $b(\delta)m^3$ ordered boxes **summed over the three orientations**. Then for each fixed $\kappa>0$, with probability tending to one uniformly in the input squares and in $r$, every set of $\kappa n^2$ lifted edges has $\Omega_{\kappa,b}(n^3)$ nontrivial boxes summed over those orientations. This uses just one independent random vertex relabelling per block, even in the partial-block case. A different prescribed choice of which single vertex class to randomize in each block is also allowed.

Here we may start with full blocks and a common randomized class $X$. Call an occupied quotient edge $e=(x,y,z)$. We first give a strengthened triple estimate. Define $\mu,\mu_0$ as in §3, using the same actual or independent internal triple measures regardless of which part is viewed as the symbol. Then with high probability as $m,r\to\infty$,
$$
\sup_{U,V,W}
\left|(\mu-\mu_0)\big(U(x,a)V_e(b)W_e(t)\big)\right|=o(1).
\tag{11}
$$
Tests are bounded by one. The $X$ test is global, but **both** other tests may vary arbitrarily from one quotient edge to another. Quotient weights can be absorbed in either. This estimate uses the randomization itself, not just the small deterministic parameters.

### 10.1. Proof of (11)

For each fixed global sign test $U$, centre its $r$ values separately at each $x$. In block $e$ the difference in (11) is tested by $V_e,W_e$ against a matrix
$$
K_e(b,t)=u(\pi_e L_e(b,t)),
$$
where $u$ is the centred list at $x$, of mean zero and absolute value at most two, and $L_e$ is the original Latin square in the block. The independent model has zero contribution for this centred test. The removed mean cancels since the uniform internal $(b,t)$ marginal is the same in both measures.

Let $Z_e$ be the maximum absolute normalized bilinear average of $K_e$ against two signs. Its expectation is $O(r^{-1/4})$ uniformly in the test and the square. Indeed $Z_e^4\le\|K_e\|_\square^4$. For a uniform ordered rectangle the probability of repeated letters among its four positions is $O(1/r)$, by the Latin property, including the repeated row or column cases. If the four letters are distinct, the four random values are sampled without replacement. Their product has expectation $O(1/r)$ by comparison with independent sampling with replacement, whose expectation is zero. This proves the claimed bound by Jensen.

Changing a permutation by one transposition changes $Z_e$ by at most $4/r$, since only two symbols are affected, with $r$ occurrences each and the two original sign values differing by at most two. The function $Z=m^{-2}\sum_e Z_e$ therefore has deviations bounded by
$$
\Pr(Z-\mathbb E Z>\lambda)\le \exp(-\lambda^2 m^2 r/32).
$$
Indeed reveal the permutations image by image. Two continuations differing in the next image can be coupled by a single transposition, so each martingale increment has absolute value at most $4/(m^2 r)$, and there are at most $m^2r$ increments. For a mean-zero increment bounded in absolute value by $c$, the chord bound on the exponential gives conditional exponential moment at most $\cosh(tc)\le e^{t^2c^2/2}$. Multiplication and optimization in $t$ give the displayed inequality. A union bound over the $2^{mr}$ global sign tests with $\lambda=8/\sqrt m$ gives (11). Multilinearity extends it to all real unit-bounded tests. In particular with high probability the error is bounded by an absolute constant times $r^{-1/4}+m^{-1/2}$.

### 10.2. One model for all three orientations

Use the full test of §2 on the $X$-pivot boxes, and the one-sided test of §9 with $X$ as the separated row class on the $Y$- and $Z$-pivot boxes. Sections 4 and 9 show that all three parameters are small simultaneously with high probability. No probabilistic independence of these estimates is required.

For each orientation $i$ form its own diagonal approximant $P_i$ to the same marked indicator $F$, and threshold $D_i=1_{\{P_i\ge\tau\}}$ with $\tau=\kappa/12$. Each is viewed on the space of triples via the relevant diagonal pair, even under the independent measure. On actual edges take the **same**
$$
G=F D_XD_YD_Z.
$$
Since averaging on actual cells in any orientation is the uniform edge marginal, $\mu(G)\ge\kappa-3\tau$. Each normalized count is bounded from below as in (5), using its own $D_i$ on the diagonals and this $G$ on both matched edges.

Construct a single model $A$ for $G$ as follows. Keep every quotient edge distinguished. Use one bounded partition of the whole $X$ vertex class, and bounded partitions of the internal $Y,Z$ vertices **separately for every quotient edge**. Start by including all the partitions and bit tests used for the $D_i$. This has bounded complexity per block. In fact $D_X$ uses global classes on $Y,Z$ with a quotient weight. Each of $D_Y,D_Z$ uses a global class on $X$ and an arbitrary bit on one other internal vertex depending on the quotient cell and that class. There are boundedly many such bits per block.

Refine by the three sign tests of any failure of the actual-edge cut approximation against the tests in (11). The energy proof takes at most $\lceil\eta^{-2}\rceil$ steps, as in §3. Extend the conditional averages by zero on unoccupied atoms. We have $0\le A\le D_i$ on the independent triple space for **all** $i$. To apply (11), index the parts of each local partition by the same bounded range, padding with empty parts. For a fixed triple of indices the value of the model is a bounded function of $e$. Thus (11) gives the analogue of (6) with a single $A$ for the whole stronger class of tests.

For the $X$-pivot use §3.3, and for each other pivot use the auxiliary two-variable approximations of §9. All the matched-edge tests required there belong to the class in (11). In particular when $X$ is the separated row, its test is global, and the arbitrary quotient-dependent test on the unsplit column is permitted. The independent model gives three quantities $T_i$. Sample one internal vertex per quotient vertex, **the same samples and the same model** for the three counts. Each diagonal pair in each direction majorizes the sampled weight there because $A\le D_i$. The proof of §3.4 now gives
$$
\sum_i T_i\ge (\kappa/4)(\kappa/8)^4 b(\kappa/8)-3/m .
$$
Choose all tolerances as before with a factor three of slack in the errors. This proves the claim for both orders tending to infinity. The finite-tolerance split in §4 applies unchanged using the explicit estimate in (11) in the large-$r$ range. For bounded $r$ use the same fixed internal triple in all orientations.

### 10.3. Partial blocks and a varying choice of randomized class

The coupling of §7 preserves every retained triple itself, hence all three types of box, so it proves the assertion for arbitrary partial blocks. Finally partition the quotient support according to which of $X,Y,Z$ the prescription randomizes. With high probability the result holds on each of the three subarrays at density $\kappa/3$, by applying the theorem for a common randomized class with the other blocks taken empty. The quotient hypothesis is inherited since it concerns every sufficiently dense subset. Some subarray carries at least $\kappa n^2/3$ marked edges. The choices of class here are prescribed before the independent random relabellings. The assertion does not take a union bound over all such prescriptions.

To relate the three-orientation assumption to the usual configuration count, a linear tripartite four-edge configuration on at most seven vertices has at least five intersecting edge pairs. No vertex can be in three edges, since these would use seven vertices including just one in that part, and a fourth edge using no new vertex cannot pass through that vertex by linearity. Thus the intersection graph contains two triangles sharing an edge. At the shared pair the two further edges must occupy different crosses of the two remaining parts, by linearity. This gives a box in one of the three orientations. Conversely each nontrivial box is a configuration and each configuration has bounded ordering multiplicity. Therefore ordinary supersaturation in the quotient suffices.
