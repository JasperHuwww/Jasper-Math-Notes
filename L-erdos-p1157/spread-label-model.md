# A limitation on extracting a common label scale

[PROOF, synthetic example] This is a boundary to [label product bands](label-product-bands.md). We build partial Latin tables of density tending to one half with all three half cuts, an aligned binary partition, and a symmetric bipartite graph $D$ which is cut-uniform of cross density one half. They have the following properties in both orientations of the crossing.

1. For **every** dense cell mark on the second label half and every dense restriction of the first label half the three-variable test [marked comparison characters (1)](marked-comparison-characters.md) is positive. Even the four-face omission in [paired boxes (1)](paired-boxes.md) holds with exact zero on the forbidden test. The fourth traces are $o(n)$ and diverge for dense marks. The simultaneous conclusions of [label product bands (1)–(2)](label-product-bands.md) hold.
2. For every list of ordered closed walks of fixed even length the mass at sublinear own word multiplicities vanishes as specified in §4. In particular every dense submark has $\Omega(n^5)$ ordered Latin octahedra.
3. Yet on the label rectangle, with singular values in probability normalization,
$$
                     \sup_{r\ge1}\sqrt r\,\lambda_r(2D-1)=o(1).
                                                                    \tag{1}
$$
This remains true on any dense rectangular restriction. Thus a bounded number of dyadic bands **common to the tuples** cannot replace the per-tuple choice even for single labels using just those tests.

Here the host has $\Omega(n^3)$ four-edge witnesses and $\mathbb E DK_3$ stays positive. In particular the angle and comparison identities on the original records are not inputs to this example. The example gives no counterexample in the small-count regime.

## 1. Three independent pairs of binary coordinates

Take $m=2^d$ with $d\to\infty$. Use the group
$$
          G=\mathbb F_2\times V_1\times V_2\times V_3\times S_3^d,
 \qquad V_1=V_2=\mathbb F_2^{d+m},\qquad V_3=\mathbb F_2^d .
$$
Here $S_3$ is the permutation group on three elements. Set $n=|G|$. On rows $y$ and symbols $z$ in $G$ give the full cell the label $k=y^{-1}z$. The first bit partitions the labels into $I,J$ with exact binary addition on the three axes. All remaining coordinates are independent uniform on each label half. We use $i\in I,k\in J$ first. Reserve $A,B,C$ in this note for three signs, with the cell mark denoted by $M$.

On $\mathbb F_2^{d+m}$ define a frequency map $r$. Use the first $d$ bits for an integer $j\in\{0,\ldots,m-1\}$. Output a string whose first $j$ bits are the first $j$ of the remaining $m$ bits, whose next bit is one, with all further bits zero. At level $j$ there are $2^j$ frequencies of mass $1/(m2^j)$ each. No two levels overlap.

Write $i_b,k_b$ for the coordinates in $V_b$. With binary dot products define
$$
 A(i,k)=(-1)^{r(i_1)\cdot k_1},\qquad
 B(i,k)=(-1)^{i_2\cdot r(k_2)},\qquad C(i,k)=(-1)^{i_3\cdot k_3}.
$$
Set
$$
           q=\frac{A+B+CA-CB}{2},
 \qquad D(i,k)=D(k,i)=\frac{1+q(i,k)}2.
$$
This is a sign, using $A$ for $C=+1$ and $B$ for $C=-1$. Set $D=0$ on both same-side squares.

## 2. Spectra and the two marked tests

The squared singular values of $A$ are precisely the masses of the frequency map with zeros appended. Indeed the covariance on the second coordinate is a mixture of orthogonal rank-one character projections. The same holds for $B$ by transposition. Thus $r\lambda_r^2\le2/m$ for both matrices, now using $r$ for a rank index. The products $CA,CB$ are tensor products on independent pairs of axes. If $(a_j),(b_l)$ are squared singular values with $j a_j\le K$ and $\sum b_l\le1$, then
$$
            \#\{(j,l):a_j b_l\ge t\}\le\sum_l K b_l/t\le K/t
                         \qquad(t>0).
$$
Hence the same weak bound holds on the products. The singular-value bound for a sum follows by summing four rank-$(l-1)$ approximants, leaving operator norm at most half the sum of the four $l$-th singular values. This proves (1), with $\sup r\lambda_r^2\le32/m$. Restricting the rectangle costs only the fixed change of normalization. In particular the cut estimate on $D$ follows.

By character orthogonality the operator norm of $C$ is $2^{-d/2}$. The nonconstant terms in
$$
              q A=(1+C+AB-CAB)/2,\qquad
              q B=(1-C+AB+CAB)/2
$$
are cut-small by the tensor products. In fact at $i\in I$ the sign $A(i,k(y,z))$ is the product of a function of $i,y$ and one of $i,z$. For a dense cell set $M$ labelled in $J$ and a dense $I'\subset I$ we get
$$
       \mathbb E_{i\in I',y,z} M(y,z)q(i,k(y,z))A(i,k(y,z))
                            =\tfrac12\mathbb E M+o(1) .          \tag{2}
$$
Each label has at most $n$ cells, so the cut error applies. Use $B$ instead with the two roles interchanged. Test by the two factors and use the three Cauchy inequalities to get the three-variable box bound. The proof of label product bands from its §2 on uses just this hereditary input, cut homogeneity and the trace upper bound below. Consequently it applies also to the model. In particular fixed dyadic indices chosen independently of the column, even a bounded number varying with the order, cannot suffice for a typical single column. By (1) their total energy is $o(1)$.

For the four-face test take independent dense marked cell sets of labels in $I,J$, respectively. Both $A$ and $B$ are negative simultaneously on one quarter of their product up to $o(1)$, by the cuts of $A,B,AB$. There $D$ is zero. Split each negative product according to which of its two factors is negative. The two factors of $A$ see the first cell together with just one coordinate of the second, and the two factors of $B$ have the opposite dependencies. One of the four choices has positive mass. These are precisely four indicator masks on proper faces. This argument concerns the orientations with the labels as the derived entries.

## 3. Reversal trace

In the unmarked group table the matching at symbol $z$ is $(M_z f)(y)=f(y^{-1}z)$. Thus $M_z^*M_t f(k)=f(kz^{-1}t)$. The two factors of the crossed operator use right translations by a common uniform $g$ and $g^{-1}$. On expanding the fourth power, its trace is
$$
 n^2\Pr(g_1g_2g_3g_4=1,\quad g_1^{-1}g_2^{-1}g_3^{-1}g_4^{-1}=1)
       = n\Pr(g_1g_2g_3=g_3g_2g_1).
$$
The last event says that $g_2g_1$ and $g_2g_3$ commute, and these are independent uniform elements. The commuting probability of $S_3$ is $1/2$ by its centralizer sizes $6,2,2,2,3,3$. Thus the trace is $n2^{-d}$. In the row orientation use left translations and the same count. Every mark and subsequent deletion can only decrease the expanded nonnegative trace. On dense marks the divergence follows by (2) and the finite bound [comparison traces (7)](comparison-traces.md), since the top singular value tends to zero. This argument uses no small-grid hypothesis to calculate the trace.

## 4. Walk multiplicities and thinning

For a fixed even length $l$ the word of group labels around a closed row-symbol walk determines the last label from the others by the alternating product equation. In any subtable and even on any list of distinct ordered walks there are at most $n^{l-1}$ such words. Hence at most $\epsilon n^l$ listed walks have own word multiplicity at most $\epsilon n$. At length four a dense mark has $\Omega(n^4)$ ordered rectangles by Cauchy, hence $\Omega(n^5)$ ordered pairs of rectangles with the same four labels by the same count. The other entry orientations follow also by cycling the group equation, with inversions on appropriate coordinates.

Retain each full cell independently with probability $1/2$. In each projection the positions are independent Bernoulli within that projection. The half cuts follow with probability tending to one by the exponential tail for each rectangle and a union bound, also in each fixed binary block. The preceding deterministic tests are unchanged for dense marks on surviving cells.

To check the missing hypotheses, count ordered distinct cells of a common label with both opposite row-symbol cells retained as well. In the full table there are $n^2(n-1)$ initial ordered pairs and the four positions are distinct. A specified cell occurs in at most $4n$ records, since in a crossed position the common label determines both original cells. Thus the retained count has mean $n^2(n-1)/16$ and variance $O(n^4)$ by independence on disjoint lists. Every witness has at most twelve descriptions by the initial ordered pair. This proves $N=\Omega(n^3)$ with high probability.

For the unsigned reversal choose $i,k$ with $D(i,k)=1$, and arbitrary $x,v$. Each of the $\Omega(n^4)$ choices in the full table requires retention of at most six cells. Each cell has $O(n^2)$ possible records per slot. For either crossed position fixing $i,k$ and that position recovers $x,v$ by the two matchings. For an original cell one letter and the other free endpoint suffice. Thus the surviving record count has expectation $\Omega(n^4)$ and variance $O(n^6)$. This gives the asserted positive lower bound on $\mathbb E DK_3$ and completes the distinction between the diagnostic tests and the small-count assumptions.

## 5. Checks

[DATA] [Finite checks](code/check_codex_spread_label_model.py) include 65,808 frequencies, 20 tensor laws, 16,000 face decompositions with 4,021 joint omissions, both trace expansions on $S_3$ (2,592 words), 1,296 rectangles and the two cell-load bounds. The thinning argument uses the counts and variance estimates, not numerical concentration tests.
