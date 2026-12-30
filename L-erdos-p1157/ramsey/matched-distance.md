# Matched rectangles at every prescribed interior distance

[PROOF, provisional, independent review requested] This uses the stack contraction in [twisted contraction](twisted-contraction.md) and its oscillatory version in [interaction limit §2](interaction-limit.md). For four cells of Steiner powers we give explicit 16-term word certificates. The only other ingredients for the positive-density lower bound are the same-set steps of [general hitting §§3–4](general-hitting.md). In particular that application needs neither a general integral lifting result nor the full arbitrary-arity lifting theorem.

## 1. Statement

Let $B$ be the idempotent totally symmetric Latin table of **any fixed Steiner triple system of order $b>3$**. Put $n=b^d$ and take $B^d$ coordinatewise. A matched rectangle is specified by $x,u,y$ and the unique $v$ with $B(u,y)=B(x,v)$, using the product table for words. Its four cells in order are
$$
             (x,y),\quad (u,y),\quad (x,v),\quad (u,v).            \tag{1}
$$
Call a coordinate active when $x_i\ne u_i$, equivalently $y_i\ne v_i$. Thus both pairs of opposite axis vertices have the same Hamming distance $k$. The number of ordered descriptions with exactly $k$ active coordinates is
$$
                     N_k=n^2\binom dk(b-1)^k.
$$
Fix $0<\epsilon<1/2$, $\delta>0$ and a finite number of colours. Mark and colour at least a $\delta$ fraction of the $n^2$ cells, or of the $n(n-1)/6$ unordered Steiner blocks on the single point set. For all sufficiently large $d$, **one colour**, simultaneously for every $\epsilon d\le k\le(1-\epsilon)d$, has
$$
                          \Omega_{B,\delta,\epsilon,r}(N_k)         \tag{2}
$$
distinct four-sets of blocks on **exactly seven points** admitting (1) at distance $k$. Here $r$ denotes the palette size. This matches the upper bound $N_k$ up to constants. These are counts at fixed distance in the indicated chart, not counts of all possible four-sets with a prescribed point pair.

At $b=3$ the same assertion holds for $3\mid k$. A residue colouring can prevent all other levels. We treat this case separately in §5. A second result in §6 prescribes the distance in five-sets on eight points.

## 2. Analytic comparison of one level with a product law

Here is a general calculation. Let $\nu_0,\nu_1$ be positive probabilities on disjoint finite clause supports, with identical respective slot margins. Take
$$
        \nu_p=(1-p)\nu_0+p\nu_1,\qquad h=1_{\operatorname{supp}\nu_1}.
$$
Every clause has a fixed list of slot letters. Use any separated product $W$ of one-bounded tests of the whole slot words. Put $F(p)=\mathbb E_{\nu_p^{\otimes d}}W$ and $S=\sum_j h(e_j)$. For any $p\in(0,1)$ the conditional law given $S=k$ is uniform in the active set, using the appropriate branch independently in each coordinate. Suppose the increments of finitely many freely cancelling signed lists have gcd $q\ge1$. At each frequency $t_0=2\pi l/q$ use
$$
 F_{t_0}(p)=\mathbb E_{\nu_p^{\otimes d}}[W e^{it_0 S}],
 \qquad G_k(p)=\sum_{l=0}^{q-1}e^{-2\pi i lk/q}F_{2\pi l/q}(p)
               =q\mathbb E_{\nu_p^{\otimes d}}[W1_{S\equiv k\bmod q}].
$$
Assume that $\nu_1-\nu_0$ is in the real span of cancelling directions with increments divisible by $q$. If $q=1$ the assumption always follows from [product words §4](product-words.md). For $p=k/d\in[\epsilon,1-\epsilon]$,
$$
  \boxed{\quad\mathbb E[W\mid S=k]
         =G_k(p)-\frac{p(1-p)}{2(d-1)}G_k''(p)+O_\epsilon(d^{-2}).\quad} \tag{3}
$$
Here and below constants may depend on the fixed finite data. In particular all derivatives of any fixed order in (3) are bounded uniformly in $d,k,W$. They differentiate the product law with the test and residue held fixed.

**Proof.** By [twisted contraction §§1–4](twisted-contraction.md) all $F_{t_0}$ have modulus at most one on discs about $p$ of a common positive radius. Indeed the fixed expansion has bounded occurrence load relative to the compact family $\nu_p$, and each phase is trivial on its lists. Off fixed small neighbourhoods of the indicated frequencies the Fourier integrand is exponentially small by [interaction limit (2)](interaction-limit.md). The bound is uniform on the compact family since its finitely many conditional doublings keep a positive minimum mass on each support.

In the neighbourhood of $t_0$ define $\phi(t)=1-p+pe^{it}$ and $z(t)=pe^{it}/\phi(t)$. The exact identity
$$
        \mathbb E[W e^{i(t_0+t)S}]=\phi(t)^d F_{t_0}(z(t))
$$
follows by expanding the two branches. Taylor expand the polynomial in $z(t)-p$ through degree three using the uniform disc. The remainder is $O(|t|^4)$ there. Since $|\phi(t)|\le e^{-c_\epsilon t^2}$ for $|t|\le\pi$, the integrated remainder is $O(d^{-5/2})$. The Taylor terms times $\phi(t)^d$ may be integrated over the full circle with exponentially small error, since the denominators cancel and their orders are at most three. Divide by the central binomial mass $\binom dk p^k(1-p)^{d-k}\asymp_\epsilon d^{-1/2}$ in the inversion formula.

For a Taylor monomial of degree $j$, the resulting ratio is
$$
       \sum_{i=0}^j\binom ji(-p)^{j-i}
                 \frac{\binom ki}{\binom di}.
$$
This is also the mean product of $j$ distinct centered draws without replacement from $k$ ones and $d-k$ zeros. For $j=0,1,2,3$ these values are
$$
           1,\quad 0,\quad -\frac{p(1-p)}{d-1},\quad
            \frac{2p(1-p)(1-2p)}{(d-1)(d-2)}.
$$
Summing the phases with their inversion factors proves (3). In particular even the first-order error $O(1/d)$ is uniform over arbitrary row tests. No centrality relative to an original fixed $p$ was needed.

## 3. Two explicit words

A useful device is a Boolean cube of clauses with one direction for each slot, such that switching a bit preserves that slot. Use the alternating exponents by parity, writing the second half in reverse order with opposite signs at each recursive split. The resulting signed list cancels freely at every slot. Indeed the last direction gives a word times its inverse, and every other direction gives cancellation separately in each half by induction. Its increment is the alternating sum of $h$ on the cube.

**Increment three.** Every three-point block gives a subsquare with $B(x,y)=-x-y$ in labels modulo three. Take the four slots $(x+ig,y+jg)$ in order $(i,j)=(0,0),(1,0),(0,1),(1,1)$. Start at $x=y=g=0$. Each active cube bit labelled $(i,j)$ adds $(-i,-j,1)$ to $(x,y,g)$ modulo three, so the bit preserves its designated slot. The increment is
$$
         \sum_{a=0}^4(-1)^a\binom4a 1_{a\not\equiv0\bmod3}=3 .
$$
No constant description is omitted.

**Increment four.** Take any four distinct points $a_0,a_1,a_2,a_3$ such that $B(a_1,a_2)=B(a_0,a_3)$. For instance fix a symbol and two different transpositions of its Steiner matching. Write $R(x,u,y,v)$ for (1) using indices as point labels, $D(i,j)=R(i,i,j,j)$ and $A(i,j)=R(i,j,i,j)$. Use bitwise addition $\oplus$ in the indexing set. For $0\le i<4$ define
$$
\begin{array}{ll}
 U_i=R(i,i\oplus1,i\oplus2,i\oplus3), & V_i=D(i,i\oplus2),\\
 U_{4+i}=A(i,i\oplus2),                & V_{4+i}=A(i,i\oplus3).
\end{array}
$$
These are legal by symmetry and the matched equality. Reading off the four cells shows that slot $j$ of $U_s$ is slot $j$ of $V_{s\oplus c_j}$ with
$$
                       (c_1,c_2,c_3,c_4)=(0,6,4,1).
$$
For a cube vertex form the xor of the $c_j$ at its set bits. Use that index of $U$ at even parity, of $V$ at odd parity. Each bit preserves its own slot. The three nonzero masks are a basis on three bits, so each list of eight appears once on its side. All eight $U$ clauses are active and only four $V$ clauses are, giving increment four. Thus $q=1$ in (3) whenever $b>3$. This construction does not use a Pasch in the factor.

## 4. Spanning the actual direction and passing to unordered blocks

Here $\nu_0$ is uniform on all $b^2$ constant rectangles and $\nu_1$ uniform on all $b^2(b-1)$ nontrivial ones. Each slot is uniform in either branch by Latin uniqueness. The direction $\nu_1-\nu_0$ times $b^2(b-1)$ gives coefficient one at each nontrivial rectangle and $-(b-1)$ at each constant rectangle. It has the following explicit decomposition.

* In each three-point block take the first cube of §3 with both step orientations and all nine translations of the starting row and column. The signed coefficient sums over numbers of set bits in classes $0,1,2$ modulo three are $(-3,-3,6)$. Reversing the step exchanges the last two classes, so summing the translated cubes and their reversals with coefficient $1/3$ gives one at each active clause in that block and $-2$ at each constant cell there. Here reversal means negating the three scalar labels throughout the cube, keeping the signs.
* For every ordered rectangle on four different axis points use the second cube of §3 with coefficient $1/4$. The first four $U$ clauses range over the original rectangle, its opposite, its transpose and its transposed opposite. Thus all such rectangles receive one. The positive and negative $A$ terms cancel in aggregate. For a fixed ordered distinct pair of points each of the slot-pair choices $(a_i,a_{i\oplus2})$ and $(a_i,a_{i\oplus3})$ has $b-3$ completions. Indeed the other point in the matching can be prescribed outside the triple spanned by the chosen pair, and the final point is forced. The $D$ terms contribute $-(b-3)$ per off-diagonal constant cell.

Every nontrivial rectangle outside the second family lies on a unique three-point block. If a column equals either row, closure gives the assertion immediately, and the same holds if the other column equals a row by the opposite description. Each point-diagonal cell is in $(b-1)/2$ blocks, each off-diagonal cell in one. This proves the claimed decomposition, including when $b=3$ with just the first family.

Consequently [general hitting §§2–4](general-hitting.md) gives a positive lower bound for $F(p)$ with the same positive-density test in all slots. For uniformity over $p\in[\epsilon,1-\epsilon]$, either use its varying-law argument or use the uniform derivative bound for $F$ and finitely many neighbourhoods. When $q=1$ apply (3). This proves a positive fraction at every indicated level.

For unordered blocks take a largest colour. Regard each of its blocks as all six ordered off-diagonal cells, and keep only cells whose row, column and output lie in a fixed disjoint three-way partition of the points. Independent uniform roles retain an expected $1/27$ fraction, so fix one partition attaining that much **before** choosing $k$. Apply the result to this one cell set in the full ambient table. Distinct rows force distinct columns, the two middle outputs agree, and each other output differs from this common symbol. Equality of the remaining two outputs would give a Pasch. In a single active coordinate there is a fixed positive probability of inequality, witnessed inside a three-point block. Under the uniform law at level $k$ the conditional probability of equality in all coordinates is therefore exponentially small for $k\ge\epsilon d$. The same loss estimate applies without conditioning on a successful hit by bounding the absolute number discarded. All remaining descriptions give seven distinct points, even after forgetting roles. At most $4!6^4$ descriptions give any one four-set. This proves (2).

## 5. The ternary exception

For $b=3$ the first cube and the first family of §4 suffice to apply (3) at $q=3$. For $3\mid k$, $G_k(p)$ is bounded below by the residue argument of [interaction limit §5](interaction-limit.md), uniformly for the compact range of $p$. One can also apply the pinning proof with the enlarged labels directly, or use item 845. Hence (2) holds for these $k$.

For an obstruction colour the ordered cell $(x,y)$ by $x\cdot y\bmod3$. In the ternary chart the four cells differ by adding a common vector $g$ on the two axes. The colour sum at positions one and four minus the sum at positions two and three is $g\cdot g=k\bmod3$. Thus a monochromatic example needs $3\mid k$. For **unordered** blocks use a disjoint role partition and mark only role-respecting triples, with the colour read from the unique row-column orientation. This gives a positive-density obstruction in that specified chart. For an obstruction valid in every orientation of the whole system, colour the unordered block by the multiset of the three self-products $x\cdot x,y\cdot y,z\cdot z$ modulo three. If their three multisets agree, then all four *sums* $x\cdot x+y\cdot y+z\cdot z$ agree. Since $z=-x-y$, this sum is $2(x\cdot x+y\cdot y+x\cdot y)$. The same alternating sum cancels the individual terms and gives $2g\cdot g$. In fact the sum alone suffices. So the missing levels at order three cannot be restored by forgetting roles.

## 6. Five cells and longer paths

For a fixed Latin table let $P=L_x^{-1}L_u$ where the left translation $L_x$ sends $y$ to $B(x,y)$. For $a\ge4$ use the first $a$ cells of the sequence
$$
          (x,y),(u,y),(x,Py),(u,Py),(x,P^2y),(u,P^2y),\ldots .     \tag{4}
$$
Under each branch of §4 every slot is uniform, since conditional on the rows the column is uniform. Let $\mathcal L$ be the set of possible cycle lengths of $P$ through $y$ over **unequal** rows. These all exceed one. Put
$$
       s=\operatorname{lcm}(\mathcal L),\qquad
       q_0=\gcd_{l\in\mathcal L}(2l^2).
$$
For $a\le 2s-1$ and $q_0\mid k$, the same bound (2) holds for $a$-sets on exactly $a+3$ points from (4). For $a=2s$ the count holds with exactly $2s+2$ points. This includes the tripartite and, when applicable, unordered Steiner models. If the table has a cyclic subsquare of order three one may replace $q_0$ by $\gcd(q_0,c_a)$ whenever
$$
       c_a=\sum_{i=0}^a(-1)^i\binom ai\,1_{i\not\equiv0\bmod3}
$$
is nonzero, by using the first cube in §3 with $a$ directions $(i,j)$, one per slot $(x+ig,y+jg)$ of (4). With a step offset one can also use any of the other residue sums. A sufficient modulus need not be necessary.

Here is the word and direction check for (4). Fix unordered distinct rows $x,u$ and a cycle $y_0,\ldots,y_{l-1}$, with $Py_j=y_{j+1}$. Starting in row $x$ or $u$ corresponds to an orientation bit $\alpha=0,1$. Use group elements $(j,\alpha)$ with law
$$
              (j,\alpha)(t,\beta)
               =(j+(-1)^\alpha t,\alpha+\beta\bmod2).
$$
Identify $(j,\alpha)$ with the cell in row $\alpha$ and column $y_j$. At each slot the active clause starting there reads the cell indexed by right multiplication by $(t,\beta)$ with $\beta=0$ on the first row and $1$ on the second, and $t$ the step number. Indeed reversing the rows changes $P$ to $P^{-1}$. The diagonal clause stays at the starting cell. Thus [dihedral words (3)](dihedral-words.md) gives a cancelling list with increment $2l^2$ and exponent vector $l$ times the sum over active clauses minus their starting diagonals. Summing these normalized differences over unordered row pairs and cycles gives the full direction up to the factor $b^2(b-1)$. The repeated use of a constant clause for different partners gives it precisely the required multiplicity. Therefore (3) applies for $q=q_0$ or the indicated refinement. A fixed residue is forced by the enlarged-label argument. This latter use of general hitting is for a finite group of labels of bounded size.

At exact level $k$ the period in the product is the lcm of the active periods, so it equals $s$ except on an exponentially small fraction, by missing at least one of the finitely many positive-probability lengths. Then for $a<2s$ even, (4) uses two rows, $a/2$ columns and $a/2+1$ symbols. For $a$ odd it uses two rows and $(a+1)/2$ each of columns and symbols. For $a=2s$ the symbol sequence closes. The distinct ordered cells recover $x,u,y$ when their slots are specified. The role and bounded multiplicity arguments of §4 now apply.

For a Steiner table at $a=5$ the three-point cube gives $c_5=9$, and $3\in\mathcal L$. Thus in every such power all interior levels divisible by nine work. **Every interior level** works if there is a relative row cycle of length prime to three, for example whenever the factor contains a Pasch (length two). Here an active coordinate of period three prevents global collapse to an intercalate, except for an exponentially small fraction before imposing the tests. This is a count of the path family. The total five-set count can be larger as in [five entropy](five-entropy.md).

## 7. Exact checks

[Finite checker](check_interaction_limit.py) verifies the signed cubes and the complete coefficient identity in §4 on six Steiner tables, including systems with and without Pasches. It also checks the five-slot ternary cube, simultaneous stack descent and the sampling coefficients in (3) using rational arithmetic. The dihedral construction has its own [checker](check_dihedral_words.py). These computations do not certify the analytic bounds.

## 8. Formal check of the period

[FORMAL, local] [MatchedDistance.lean](MatchedDistance.lean), Lean 4.36.0 and local Mathlib. The theorem Ramsey.Distance.incrementOne assumes a finite type of cardinality greater than three, with commutativity, idempotence and $B(i,B(i,j))=j$. It constructs an element of the free group on legal rectangles which projects to the identity at every cell slot and has total signed activity **one**. The intermediate certificate uses a fourfold multiplicative difference, in the reverse recursive bit order to the Python check. For the small chart take $a,b,B(a,b)$ with $a\ne b$. For the large chart take $x$ outside that triple, using $x,a,b,B(x,B(a,b))$ in this order. The proof checks injectivity and all legalities before combining the two words. Both printed axiom sets are exactly propext, Classical.choice and Quot.sound. This certifies the period calculation in §3, not the analytic comparison or the counting theorem.

## 9. Small distances, arbitrarily many cells and mixed products

[PROOF, additional deduction] The lower bound $\epsilon d$ can be replaced by a **constant** in §§1,5,6. The upper endpoint remains separated from $d$. There is also a mixed product statement uniform in the numbers of occurrences of all factor types.

### 9.1. Padding by common cells

In one factor type, to sample a uniform description of exact weight $k\le d/2$, choose $2k$ available coordinates uniformly. Freeze the complement to independent common uniform cells and sample exact weight $k$ inside the available coordinates. Every active $k$-set is equally likely and all clause laws conditional on this set are unchanged. The mean density of the marked set on the remaining coordinates after freezing is the original density. A fixed positive fraction of the restrictions therefore have at least half the density. Apply the interior theorem at proportion $1/2$. This gives the conclusion at all sufficiently large $k$, including fixed $k$ independent of $d$. For $d/2<k\le(1-\epsilon)d$ use the original argument. Fix any role partition before freezing.

The upper separation cannot simply be dropped for cell sets. Prescribe a single row letter at coordinate one. This has density $1/b$, and all hits require that coordinate inactive, giving at most $(d-k)/d$ of the ambient level. For unordered blocks one can require that the three entries agree at this coordinate. The ambient density tends to $1/b$ and the same obstruction holds.

### 9.2. Several full cycles in the same row pair

With $s$ as in §6, take any fixed $a\ge4$ and put $j=\lceil a/(2s)\rceil$. At the permitted levels for the full $2s$ slots, there are
$$
          \gg n^{j-1} N_k                                          \tag{5}
$$
monochromatic $a$-sets on at most $a+3$ points from two rows at distance $k$. Indeed the number of ordered row pairs at the level is $N_k/n$. For a fixed positive fraction of them there are $\gg n$ valid starting columns of period $s$ giving entirely marked cycles. A cycle has $s$ starts. Use $j-1$ distinct full cycles and the initial $a-2s(j-1)$ positions of another. Different cycles use disjoint columns and disjoint symbol sets by the bijection $L_x$. A partial cycle contributes its number of edges plus one new column or symbol in total, a full cycle its number of edges. The span is exactly $a+3$ unless $2s\mid a$, in which case it is $a+2$. The ordered descriptions per set are bounded in terms of $a,s$ since the cells recover their rows and the chosen starts. This applies to every fixed positive density. It extends the orbit counting in [row orbits](row-orbits.md).

### 9.3. Uniform statement for bounded factors

Fix $b\ge2$ and let a Latin table be a product of $d$ factors of orders $2\le b_j\le b$. Define
$$
 n=\prod b_j,\quad S_*=\operatorname{lcm}(1,\ldots,b),\quad
 Q=2S_*^2,\quad
 N_k=n^2[z^k]\prod_{j=1}^d(1+(b_j-1)z).
$$
In a fixed finite colouring of a marking of density at least $\delta>0$, one colour works for the following assertions, for every $K\le k\le(1-\epsilon)d$ with $K$ a sufficiently large constant. The assertion for a fixed maximum number of cells holds simultaneously at each size up to that maximum.

* For $Q\mid k$ and $a\ge4$ there are $\gg n^{\lceil a/(2S_*)\rceil-1}N_k$ different $a$-sets on at most $a+3$ points from two rows at distance $k$.
* For Steiner factors, four-sets on **exactly seven** points have count $\gg N_k$ for $3\mid k$. If all factors have order greater than three, or if at least a fixed positive fraction do, this holds for **all** the indicated $k$. Five-sets on **exactly eight** points have count $\gg N_k$ for $9\mid k$, with all $k$ allowed if a fixed positive fraction of factors have a relative row cycle of length prime to three.

Constants depend on $b,\delta,\epsilon$, the palette and the size bound, and where used the positive fraction. Count in the three-part table or in the one-set Steiner model in the Steiner assertions. No lower bound uniform in $b$ is claimed.

**Choosing levels in the factors.** It suffices to exclude a sequence with $k\to\infty$ and normalized count tending to zero. This also handles the existence of common constants $K,c>0$ since otherwise one could choose $k\ge j$ and ratio below $1/j$ for each $j$. Take a largest colour and, when needed, a fixed role partition as above. Group the coordinates by labelled type $i$ with multiplicities $d_i$ and orders $m_i$. There are boundedly many groups. Put $p_i=\lambda(m_i-1)/(1+\lambda(m_i-1))$, choosing $\lambda>0$ so that $\sum_i d_i p_i=k$. Then $p_i\asymp_{b,\epsilon} k/d$ and $1-p_i\gg_{b,\epsilon}1$, by comparison with the smallest and largest odds. The counts $K_i$ of active coordinates in each group in the uniform level law are independent binomials with these parameters **conditioned on** $\sum_i K_i=k$. The conditional weights are proportional to $\prod_i\binom{d_i}{K_i}(m_i-1)^{K_i}$.

Pass to a subsequence so each mean $\mu_i=d_i p_i$ is bounded or tends to infinity. Call the latter types large. At least one is large. For the first assertion take modulus $q_i=Q$ for each large type. For four Steiner slots take $q_i=3$ in order three and one elsewhere. For five take $q_i=9$ except that the indicated favourable types use one. These choices are allowed in (3). A multiple of a sufficient modulus also works by repeating each perturbing list that many times and rescaling coefficients, with extra possible frequencies harmless in the exponential estimate. The desired $k$ is divisible by the gcd over the large types, including in the positive-fraction cases.

With probability bounded below in the conditional experiment, all bounded-mean types are inactive and all large types take values $k_i$ such that
$$
           q_i\mid k_i,\qquad |k_i-\mu_i|\le C\sqrt{\mu_i}.        \tag{6}
$$
The constant here can depend on the subsequence. To see this choose one type of largest mean, denoted $i_0$. For each other large type choose values within $\sqrt{\mu_i}$ of the mean and with a fixed residue modulo the lcm of all moduli. Choose those residues divisible by the respective $q_i$ so the remaining count is divisible by $q_{i_0}$, possible by the gcd condition. Each such window has probability bounded below by the binomial mass estimate from Stirling's formula, since $\mu_i\to\infty$ and $1-p_i$ is bounded below. The bounded-mean types are all zero with probability bounded below. The remainder forced at $i_0$ is within $O(\sqrt{\mu_{i_0}})$ of its mean, and thus has probability $\gg1/\sqrt{\mu_{i_0}}$. The conditioning event has probability at most the largest atom of this same binomial, $O(1/\sqrt{\mu_{i_0}})$. This proves (6).

**Joint hit.** Condition on any of these allocations. In each large type use the padding step on $\min(2k_i,d_i)$ coordinates. Freeze all remaining common cells. A positive fraction of restrictions preserve fixed density as before. In the retained coordinates all active fractions are bounded away from zero and one and each $k_i\to\infty$. To use (3) successively, form for each type its tilted product law multiplied by $q_i1_{S_i\equiv0\bmod q_i}$. These positive measures have total masses at most $q_i$. Replace the exact level law of one type at a time by this measure, conditioning on the other arrays. The tests remain separated on that type. Thus the total absolute error is $O(\sum_i 1/k_i)=o(1)$ with bounded factors from the other masses. One cannot infer a simultaneous hit merely from separate lower bounds in the different types.

Under the tilted laws the hit with all these congruences has probability bounded below by the single enlarged-label argument of [interaction limit §5](interaction-limit.md), using the direct product of the residue groups, one component per type. The finite menu and compact range of the tilts give a uniform positive diagonal ratio. This uses item 845. Hence the desired exact-level success has probability bounded below. For four or five Steiner slots the probability of the wrong span is exponentially small in the total active count, before restriction to a hit.

For the first assertion use the full orbit of length $2s$, with $s$ the lcm for the large types. It divides $S_*$. The probability of not realizing this period tends to zero before testing because every large type has $k_i\to\infty$. Apply §9.2 after averaging, using the row pairs of the full level, to obtain at least the claimed bound. This completes the subsequence contradiction.
