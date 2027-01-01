# Three-wise independent relabellings can lose cubic counts at one pivot

[Provisional hand proof for independent audit.] This strengthens the profile obstruction of [pivot obstruction](pivot-obstruction.md). The colouring below actually has subcubic monochromatic count in one orientation. It uses fewer colours but a different sufficient growth condition. The other two orientations retain the positive comparison. This result is about the restricted random law. For older examples on unrestricted Latin tables see [three stars](../three-stars.md) and [circle stars](../circle-stars.md).

## 1. Statement

Let $G=\mathbb F_2^p$, $H=\mathbb F_2^r$, $m=2^p$, $h=2^r$, $n=mh$. Take $p\to\infty$ and $r/p\to\infty$ at arbitrary rates. Use addition on $G$ as the base and prescribe addition on $H$ in every cell. Relabel only the output axis within each cell. There exist laws on these relabellings such that

1. any three distinct cells have independent full uniform permutations,
2. with probability tending to one there is an **eight-colouring of the entire lift** with $o(n^3)$ monochromatic ordered squares at the output pivot, hence also a mark of density at least $1/8$ with subcubic count at this pivot,
3. the comparison and positive-density conclusions at the other two pivots hold with probability tending to one.

Item 3 is by [duplicated coordinates §§1–5](duplicated-coordinates.md), since here any two cells are independent. The base has cubic square counts in every positive-density mark at each pivot by the abelian input of [product steps §2](product-steps.md). Thus even for transfer of **positive counts**, four is the sharp number of independent cells sufficient universally with full uniform single-axis relabellings, by the upper results [overlapping moves](overlapping-moves.md) and [duplicated coordinates](duplicated-coordinates.md). This sharpness concerns arbitrary aspect ratios, not a threshold at every prescribed pair of orders. The negative construction uses a common randomized axis. It does not give a subcubic count summed over the three pivots or prove palette optimality without extra hypotheses.

## 2. A random graph on the rows of a base matching

Work at one base output $s$ and one physical output $a$ within it. Each row $i$ has a tag $(C_i,b_i)$ with $C_i\in\mathbb F_2^2$ and $b_i\in\mathbb F_2$. In the first version take independent uniform tags. Form a graph, writing $D_{ik}=0$ for an edge and $D_{ik}=1$ for a nonedge, on unordered pairs of different rows. At equal side bits join exactly the different $C$ values. At opposite side bits join different $C$ values independently with probability $1/3$. In particular
$$
                     C_i=C_k\quad\Longrightarrow\quad D_{ik}=1.
                                                                    \tag{1}
$$
The three edge indicators on any three rows are independent fair bits. Given the tag at one vertex the probability of an incident edge is $(3/4)(1/2+1/6)=1/2$ and two incident edges are conditionally independent. The probability of a triangle is
$$
           \frac{4\cdot3\cdot2}{4^3}
             \left(\frac14+\frac34\frac1{9}\right)=\frac18.       \tag{2}
$$
These are the seven nonempty subset moments required for the uniform law on three bits.

For a first construction split each bit $D_{ik}$ as the sum of two bits by giving one end a fresh fair bit and the other its sum with $D_{ik}$. In the vector of row $i$, store its bit at coordinate $t=s+i+k$. Fill coordinate $s$ by an independent private bit. The $m$-bit vectors on any three rows are independent uniform. On the internal edges this follows by (2) and the independent splits. Each edge leaving the triple contributes just one independently padded bit even when all graph data are fixed. In §4 below this takes $L=m$ bits and works when $h/2^m\to\infty$. The exponent is improved next.

## 3. Shorter vectors with the same three-cell law

Choose $1\le d\le p$ and write $i=(u_i,v_i)$ in $d$ and $p-d$ bits. Set $B=2^d$ and use a space of dimension
$$
                      L=B(1+p-d)
$$
consisting of all binary functions of $i$ that are affine in $v_i$ separately on each bucket $u_i$. Its evaluation column is $\lambda(i)=e_{u_i}\otimes(1,v_i)$. Thus the functions are $i\mapsto z\cdot\lambda(i)$. Translations of the argument act invertibly on coefficient vectors, since they permute buckets and translate the remaining bits. Any three different evaluation columns are independent over $\mathbb F_2$. They are distinct, and the sum of their constant-coordinate components has odd total parity.

### A graph whose bits are sums of two evaluations

For the given $(s,a)$ take the three tag bits to be the values of three independent uniform affine functions of $i$. They are independent uniform on any three distinct rows. For each unordered pair of different buckets take an independent uniform nonzero vector $\rho\in\mathbb F_2^2$. At different buckets put an edge according to the same rule as §2 on equal sides. On opposite sides require $C_i+C_k=\rho$. Thus (1) holds off the buckets. At three different buckets (2) and the two-edge calculations are unchanged. At two rows in one bucket and one in another, conditional on the tag of the lone row and on $\rho$, the two crossing edge indicators are independent fair bits. Indeed a uniform tag is adjacent in three same-side cases and one opposite-side case out of eight.

For pairs in the same bucket use an independent uniform affine function $\ell_i$ of the tail per row and set
$$
                     D_{ik}=\ell_i(v_k)+\ell_k(v_i).
$$
Within any three different rows the private values contributed at a given vertex to the other vertices of its bucket are independent uniform, since evaluation at two distinct inputs is independent. These bits are independent of all different-bucket rules. Thus the triangle law is exactly uniform also with repeated buckets. Within-bucket pairs may violate (1) and will cost $1/B$.

There exist vectors $z_i$ of length $L$ with
$$
                 z_i\cdot\lambda(k)+z_k\cdot\lambda(i)=D_{ik}
                        \quad(i\ne k).                           \tag{3}
$$
For the same bucket take the private affine functions. For two different buckets write $X=C_i+C_k$, $b=b_i+b_k$. The nonedge bit is
$$
       (1+X_1)(1+X_2)+b(\rho_2X_1+\rho_1X_2).                   \tag{4}
$$
For $b=0$ this is the indicator of zero. For $b=1$ it is the complement of the indicator of $\rho$, since the binary linear form vanishes exactly on $0,\rho$. For a fixed bucket pair (4) has total degree at most two in the two tails. Put each term involving just one tail at its own row, as a constant on the opposite bucket. Put the constant and all mixed terms at the row in the earlier bucket of a fixed ordering. The mixed terms are linear in the other tail. These prescriptions on different buckets are compatible since every row has a separate affine function on each bucket. This proves (3).

### A symmetric random matrix

Independently choose a uniform symmetric binary $L$ by $L$ matrix $A$, including independent diagonal bits. Replace $z_i$ by
$$
                            z_i'=z_i+A\lambda(i).
$$
This preserves (3). On three distinct rows the joint law of their three new vectors is exactly uniform on the full product. Indeed for any three independent vectors $v_1,v_2,v_3$, the image of
$$
              A\longmapsto (A v_1,A v_2,A v_3)
$$
on the symmetric matrices is precisely the subspace given by the three consistency conditions $v_i\cdot (Av_j)=v_j\cdot(Av_i)$, $i<j$. Extend the three vectors to a basis. In that basis specifying the first three columns of the symmetric bilinear form requires just those three relations, with all remaining entries in the complementary square free. The linear map has uniform fibres on its image. Conditional on $z$, the shifted triple is uniform on the coset specified by its three bits in (3). The three bits are independent uniform **before** the matrix is chosen, so averaging over them gives the full uniform law. This step does not use independence of the graph and its tags.

Finally take $V_i$ to be the coefficient vector giving
$$
          V_i\cdot\lambda(t)= z_i'\cdot\lambda(t+s+i)
                        \quad\text{for all }t .
$$
This is an invertible deterministic change for each row, so the three-wise law persists. At $t=s+i+k$ we have
$$
                       (V_i+V_k)\cdot\lambda(t)=D_{ik}.          \tag{5}
$$
The first version of §2 has exactly (5) with $\lambda(t)$ a coordinate vector.

## 4. Permutations and actual colours

Use independent experiments for every $(s,a)\in G\times H$. As in [pivot obstruction §2](pivot-obstruction.md), balance the lists $a\mapsto V_i(s,a)$ independently within each cell to size $h/2^L$ per value, then complete each list uniformly to a bijection $B_{i,s}:H\to H$ onto the old letters with those first $L$ bits. The initial list law is invariant under arbitrary permutations of the physical letters and one chooses uniformly among all minimum-change balancings. Consequently every resulting bijection is uniform. Three lists are independently uniform even at a common $s$ by §3, and the independent kernels preserve their independence. The actual old-to-new relabelling is $B_{i,s}^{-1}$. The mean fraction $\eta$ of changed positions satisfies $\mathbb E\eta\le \tfrac12\sqrt{2^L/h}$.

At each triple with row $(i,x)$, column $(s+i,y)$ and physical output $(s,a)$ use the eight-colour value
$$
                 \big(C_i(s,a),\ \operatorname{pr}_L(x+y)
                                               \cdot\lambda(s)\big).
$$
This is an existence argument after exposure, with latent tags serving to exhibit a colouring. At a square with these and the other matched row $(k,x')$ the other matched column tag is $y'=x'+B_{k,s}(a)$. The two crossed base outputs coincide at $t=s+i+k$. The sum of the two crossed colour bits is
$$
 \operatorname{pr}_L(x+y'+x'+y)\cdot\lambda(t)
        = (V_i(s,a)+V_k(s,a))\cdot\lambda(t)=D_{ik}
$$
unless at least one of the matched projections was changed. Thus away from changes and repeated buckets, equal first colours on the matched pair force different second bits on the crosses. No assumption is made about the relabellings on the crossed positions. A uniform ordered square has independent uniform base rows, and each matched slot has uniform $(s,a,i)$ marginal. The total monochromatic probability, including repeats, is at most
$$
                         B^{-1}+2\eta .                          \tag{6}
$$
In the version of §2 take $B=m$. In §3 choose $B$ a power of two tending to infinity with $B\le\min(m,r/(2(p+1)))$. This gives $L\le r/2$, so the second term tends to zero in probability as required. More quantitatively with the largest such power the expected bound is $O(1/m+p/r+h^{-1/4})$.

There is also a fixed-ratio consequence for **profile separation** under three-wise independence: choose a fixed $B$ sufficiently large in terms of the uniform positive model lower bound for eight colours. Then a sufficiently large fixed $r/p$ suffices for (6) to be below this lower bound, even though (6) itself need not vanish. The 32-colour profile obstruction in pivot obstruction has a smaller sufficient size requirement. Its §8 gives 37 colours at every positive lower bound on $h/m$. For sufficient conditions in the small-block regime see [three return traces](three-factor-traces.md). A [converse for these sampled colours](triangle-converse.md) gives a positive cubic count at bounded $h/m$ and the matching order for the sixteen-colour construction when $h/m$ diverges.

## 5. A lower bound specific to the graph rule

In a binary edge scheme where the three edge indicators on a uniform triple are independent fair in the limit, three auxiliary colours cannot make every edge join different colours up to negligible error in the whole edge set. This statement concerns the intermediate graphs, and does not give a lower bound for the original unrestricted palette problem.

Indeed the mean squared deviation of edge degree from $1/2$ tends to zero by the first two moments on triples of distinct vertices. The same holds for the complement, whose ordered triangle density tends to $1/8$. The assertions can be in expectation over the graph. If the edge violations are negligible, fill the missing within-class pairs in the complement at negligible cost to both quantities. For three classes, including empty ones, let $\alpha_j$ be the class masses. Ordered triangles entirely in one class contribute $\sum_j\alpha_j^3$ up to $o(1)$. For triangles with two in one class and one outside, at an outside vertex in class $j$ the total degree into the other classes is $1/2-\alpha_j$ in mean absolute error. Its sum of squared degrees into those two other classes is at least half the square of this total. Counting the three positions for the outside vertex gives the lower bound
$$
   \sum_j\alpha_j^3+\frac32\sum_j\alpha_j(1/2-\alpha_j)^2-o(1)
      \ \ge\ 11/72-o(1).
$$
For the last inequality use Jensen on $x^2+\frac32(1/2-x)^2$ at the size-biased class mass. Its mean $\sum\alpha_j^2$ is at least $1/3$, where the function is increasing. Since $11/72>1/8$ this is impossible. The graph rule of §2 attains four auxiliary colours, and §3 allows a vanishing fraction of exceptions. The argument does not require the class sizes to be fixed before seeing the graph.

## 6. Sixteen colours for arbitrarily slowly diverging $h/m$

This construction improves the growth condition at the cost of a larger palette. For $1\le d\le p$ put $L=p+2^d-d$ and assume $r\ge L$. The expected upper bound for the minimum monochromatic probability at this pivot will be
$$
                          2^{-d}+\sqrt{2^L/h}.                   \tag{7}
$$
This tends to zero for suitable slowly growing $d$ whenever $h/m\to\infty$. The first term is important for the constant in the bit splitting below.

Write $q_d$ for the first $d$ bits. Use all functions of $q_d$ plus linear functions on the remaining bits, with $\lambda(i)=(e_{q_d(i)},i_{>d})$. This space is translation invariant and includes every affine function on $G$. Thus any three distinct evaluation columns are independent as in §3. Independently at each $s,a$ choose a uniform affine map $i\mapsto X_i\in\mathbb F_2^4$ and one shared coin choosing the function $Q$ by
$$
 \begin{array}{c|l}
 \text{probability}&Q(x)\\\hline
 16/21 & 1+x_4+(1+x_1)(1+x_2)(1+x_3)\\
 5/21  & x_4+x_1 .
 \end{array}
$$
Temporarily use the graph bit $D^*_{ik}=1+Q(X_i+X_k)$. Give the auxiliary colour $C_i=X_i\bmod\langle(1,0,0,1)\rangle$, with eight possibilities. Both functions vanish at zero and at the nonzero vector in this line. Thus equal colours imply $D^*_{ik}=1$ for every pair.

On any three different rows the three $X$ values are independent uniform. Each $Q$ is one on eight vectors. Given the coin, edges on a two-edge path are independent and fair, by independent uniform differences. For the first $Q$ its support is the seven nonzero elements of the hyperplane $x_4=0$ and the single vector $(0,0,0,1)$. Two ordered uniform differences and their sum all land in this set exactly on the $7\cdot6$ ordered distinct pairs of nonzero elements in that hyperplane. The triangle probability is $42/256$. For the linear $Q$ the probability is zero. Averaging the coin gives $1/8$, so the three edge bits are independent uniform. This last assertion is unconditional on the coin, which must be freshly sampled for different physical letters.

We need some care in splitting this bit for (3), since the same function space is used at both endpoints. Work first with the polynomial in independent four-bit variables $X,Y$. For the cubic product term expand $\prod_{j=1}^3(1+X_j+Y_j)$. Pair the monomials under exchanging $X,Y$. Each nonconstant pair consists of distinct monomials, and each monomial is of degree at most one on at least one side. There is no nonconstant fixed monomial because $X_j,Y_j$ cannot both occur for any $j$. For $1+Q(X+Y)$ the constant term is one, so keep that term **outside** this splitting. Write
$$
          Q(X+Y)=U(X,Y)+U(Y,X)
$$
by taking the monomial of each pair affine in $Y$ (choose one on ties). This gives an affine reading in the other base row for each of the two orientations, after the substitutions $X=X_i,Y=X_k$. The additional constant one in $D^*$ cannot simply be assigned to one endpoint of every unordered pair using a fixed constant function per vertex. Nor does an arbitrary orientation necessarily have affine rows.

Instead put
$$
   z_i\cdot\lambda(k)=U(X_i,X_k)+1_{\{q_d(i)<q_d(k)\}},\qquad
   D_{ik}=Q(X_i+X_k)+1_{\{q_d(i)\ne q_d(k)\}}.
$$
This is a permitted reading. Equation (3) now holds identically. On every triple of different rows, $D$ still has uniform law since the change from $D^*$ is addition of a deterministic bit vector. Off the ties of $q_d$ we keep (1). Apply the symmetric random matrix and translation of §3 with this $\lambda$, followed by §4. The cost of the ties gives the first term of (7). For example take $2^d$ the largest power of two at most $\min(m,(r-p)/2)$ once this quantity is at least two. This yields $O(1/m+1/(r-p)+(m/h)^{1/4})$. There is no claim of the stronger rate without the tie term.

## 7. A rank obstruction to exact splitting

Fix the data for one $(s,a)$. More generally suppose that a symmetric bit table on $m$ rows has readings as in (3) in a common space of dimension $L$. Put its diagonal equal to zero. Over $\mathbb F_2$,
$$
                     D=Z\Lambda^{\mathsf T}+\Lambda Z^{\mathsf T}
$$
where the two matrices have rows $z_i,\lambda(i)$ respectively. In particular its rank is at most $2L$. A set of $t$ rows with $D_{ik}=1$ for every different pair gives the principal submatrix $I_t+\mathbf 1\mathbf 1^{\mathsf T}$ of rank at least $t-1$. Thus such a set has size at most $2L+1$. Taking all rows explains the obstruction to splitting the off-diagonal constant exactly by short readings, even without any independence requirement.

For any $q$ auxiliary colours this also gives
$$
             \Pr_{i,k}(C_i=C_k,\ D_{ik}=0)\ \ge\
                              \frac{1}{q(2L+1)}                  \tag{8}
$$
with independent uniform rows including repeats. In one colour class of size $t$, form the graph of pairs with bit zero, excluding loops. A random ordering selects an independent set by keeping each vertex earlier than all its neighbours. The expected size is $\sum_i(1+d_i)^{-1}\ge t^2/\sum_i(1+d_i)$ by Cauchy. Every independent set has size at most $2L+1$, and the denominator counts ordered zero entries including the diagonal in this class. Sum over classes and use $\sum t^2\ge m^2/q$. For distinct rows only, subtract at most $1/m$ in the full denominator.

This is a limit on the particular implication (1) with common linear readings. A zero entry of equal auxiliary colours does not ensure a monochromatic square. In particular (8) gives no lower bound for the actual minimum count or for the optimal error in (7) by a different method.

## 8. Reproducible finite checks

* [Eight-colour checker](check_triangle_law.py), seed 11571363. Each of the eight bit patterns has 1,728 realizations with three independent displacements. The two crossing bits with a shared displacement have 384 realizations per pattern. The symmetric matrix image has rank $3L-3$ in 6,196 tests. At order 64 the checker visits all 262,144 ordered descriptions including repeats, with 11,776 monochromatic descriptions and 11,776 forced contrasts on disjoint events. At orders 1,024 and 4,096 it visits 65,536 and 262,144 descriptions respectively by sampling one endpoint pair per matched input. The counts of forced contrasts are 4,498 and 25,986. In all three tests every monochromatic description has a repeated bucket or a changed matched projection.
* [Sixteen-colour checker](check_triangle_coin.py), seed 11571365. The two difference tables have triangle counts 42 and 0, and the weighted counts are 10,752 per bit pattern. There are 6,136 rank checks and 1,245,184 comparisons with actual old letters after balancing. Among equal auxiliary colours with unchanged matched projections, 76,412 comparisons off the bucket ties force different crossed bits. On 19,684 comparisons with distinct rows in a common bucket under the same conditions, the crossed bits agree. These last comparisons need not be monochromatic.

The graph and rank enumerations are exact for the displayed finite tests. Random choices in the lift tests serve to exercise the identities, with no claim of formal certification.
