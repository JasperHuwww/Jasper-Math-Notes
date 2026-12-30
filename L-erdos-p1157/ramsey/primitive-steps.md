# Exact avoidance and the four evaluation sequences

[PROOF, provisional hand proof] We use the positive common step on both axes throughout, as in [four primes §1](../four-primes.md). Reversing the column endpoint exchanges this convention with [product steps](product-steps.md). A square at $(x,y,g)$ has cells $(xg^i,yg^j)$, $i,j\in\{0,1\}$. For a mark $A\subseteq G^2$ let $d(A)$ be its density and $Q_G(A)$ the probability of four marked cells for independent uniform $x,y,g$, including the identity. Property (D) means that for every fixed $\delta>0$ the infimum of $Q_G(A)$ over the specified family and $d(A)\ge\delta$ is positive.

## 1. Statement

Fix $p$, a fixed finite nontrivial $p$-group $P$ of permutations of $k$ letters, and $B_l=(C_{p^l})^k\rtimes P$. Write $T(r,l)$ for the joint evaluation group on $r$ generators in $B_l$, as in [word flows §2](../word-flows.md). Let $\pi:T(r,l)\to\mathbb F_p^r$ read the exponent sums modulo $p$. Call a step **primitive** if $\pi g\ne0$. All uses of this word refer to the finite $p$-group Frattini quotient.

Define
$$
 a(r,l)=\max\{d(A):A\subseteq T(r,l)^2,\quad
      A\text{ contains no square at any primitive step}\},\qquad
 a_r=\sup_{l\ge1}a(r,l).
$$
Then
$$
 \boxed{\quad\inf_r a_r=\lim_{r\to\infty}a_r
   =\sup\big\{\limsup_j d(A_j):A_j\subseteq T(n_j,n_j)^2,\
                              Q_{T(n_j,n_j)}(A_j)\to0\big\}.\quad} \tag{1}
$$
In particular (D) is equivalent to an **existence** assertion. At each fixed density, it suffices to find a single rank $r$ forcing a primitive square for every coefficient precision $l$. Neither a rate in $r$ nor a count uniform in $r$ is required. Precision must remain unrestricted. This applies to each of the four rows of [four primes §4](../four-primes.md).

Increasing $l$ cannot decrease $a(r,l)$ by the natural quotient onto the smaller evaluation group, preserving $\pi$. Increasing $r$ cannot increase it. Restrict a mark to pairs of left cosets of the subgroup on the first $r$ letters and choose a pair retaining at least the mean density. The subgroup is exactly $T(r,l)$ by independent evaluations and its primitive steps stay primitive. For the lower bound in (1), choose near optimizers in ranks tending to infinity. They have $Q\le p^{-r}$. Pullback through $T(n,n)\twoheadrightarrow T(r,l)$ for $n\ge\max(r,l)$ preserves $Q$ and $d$. We prove the converse next.

## 2. Sampling words

In $T(r,l)$ any ordered list of elements with independent images under $\pi$ extends to the image of the standard generating list by an automorphism. This is the proof of [evaluation steps §1](evaluation-steps.md) with different parameters for rank and precision. The quotient by $p$th powers and commutators has rank exactly $r$ by the cyclic evaluations. A list projecting to a basis generates, and arbitrary images of the generators define an endomorphism.

In particular let $G$ be **any finite group satisfying the identities of $B_l$**, for example a subgroup or quotient of a finite power of $B_l$. Choose a homomorphism $\phi:T(r,l)\to G$ by assigning the generators independent uniform elements. For every fixed primitive $g$, $\phi(g)$ is exactly uniform on $G$. In fact a list independent modulo $\pi$ gives independent uniforms. Precomposition by the automorphism above permutes the set of all assignments.

Given $A\subset G^2$, take independent uniform $u,v\in G$, independent of $\phi$, and pull back to
$$
       A^*=\{(x,y):(u\phi(x),v\phi(y))\in A\}.
$$
For $B\subseteq T(r,l)^2$ write $q_*(B)$ for the probability of a marked square **and** a primitive step, with the full step denominator. Then
$$
 \mathbb E d(A^*)=d(A),\qquad
 \mathbb E q_*(A^*)=(1-p^{-r})Q_G(A).                         \tag{2}
$$
For each fixed $x,y,g$ with $g$ primitive, the left translations give independent uniform starts even conditional on $\phi$, then the step is uniform by the preceding argument. No surjectivity of the random homomorphism and no independence of different word values is needed.

## 3. Uniform removal at fixed rank

For fixed $r$ and $\epsilon>0$ there is $\eta>0$, independent of $l$, such that $q_*(B)<\eta$ implies one can delete at most $\epsilon |T(r,l)|^2$ cells from $B$ to leave no primitive square.

Indeed let $W$ be the joint evaluation on $r$ generators in $P$. The permutation coordinates give a surjection $T(r,l)\to W$ with abelian kernel $K$, since the kernel embeds into a product of the abelian bases. The map $\pi$ factors through $W$ by the order-$p$ subgroup of $P$. In particular the binary case uses the full permutation quotient here. Its Frattini kernel in $T(r,l)$ need not be abelian. Put $b=|W|$, fixed independently of $l$.

Condition on one of the at most $b^3$ triples of images of $x,y,g$ in $W$ with primitive step. Write
$$
     x=x_0 a,\qquad y=y_0 c,\qquad g=h t,\qquad a,c,h\in K
$$
for fixed lifts $x_0,y_0,t$. The variables $a,c,h$ are independent uniform on $K$. With $K$ written additively, the four tests pull back to tests at $(a+ih,c+jh)$ because the shifted row is $x_0(a+h)t$ and the shifted column is $y_0(c+h)t$. Each slot identifies $K^2$ bijectively with a coset pair. There is no commutation across $t$. The conditional four-test density is below $b^3\eta$.

Here are the details passing from partite tetrahedron removal to actual cells. For independent $s_{ij}\in K$ put
$$
      a=-s_{10}-s_{11},\quad c=-s_{01}-s_{11},\quad h=\sum s_{ij}.
$$
Slot $ij$ omits $s_{ij}$. Every $(a,c,h)$ has $|K|$ lifts by choosing $s_{11}$. At any fixed cell of a slot there are exactly $|K|$ faces in that part, by the rank-two map with unit pivots (equivalently by the uniform law of the cell). For any one square the $|K|$ lifts give **all** those faces at each slot, since the omitted variable is determined by $h$ and the other three.

By [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6), for sufficiently small $\eta$ delete faces of total normalized mass at most $\epsilon/(4b)$ to kill all tetrahedra for this triple. Mark each slot cell with at least a quarter of its faces deleted. Their summed normalized mass in the four copies of $K^2$ is at most $\epsilon/b$. They cover every original four-test square by applying the union bound to its $|K|$ lifts. Delete these cells on the original board. A normalized mass in a slot costs $1/b^2$ as much globally. Summing over at most $b^3$ triples gives the claimed cost. The argument includes bounded $K$ by taking the threshold sufficiently small there.

## 4. Finishing the equivalence

With $\eta$ from §3, (2) and Markov give the finite estimate
$$
 d(A)\le a(r,l)+\epsilon+\frac{(1-p^{-r})Q_G(A)}{\eta}.          \tag{3}
$$
On every good pullback the first two terms suffice, on the exceptional event use the trivial bound one. Apply (3) at $l=n_j$, let $j$ tend to infinity, then let $\epsilon$ decrease to zero and take the infimum over $r$. This proves (1).

The same proof gives a common bound for all the finite $G$ of §2 with varying $l$. Conversely those families contain the diagonal sequence. For a fixed $p$ and fixed $P$ the argument does not require the degree-seven cutoff. For the application to the strict half problem the four zero limits are a sufficient condition via the other transfers. The full fixed-density conclusion on those sequences has not been proved here.
