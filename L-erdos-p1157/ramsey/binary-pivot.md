# One prescribed pivot on products of binary projective tables

[PROOF, provisional hand proof for priority independent audit] The three-axis argument of [ternary gap](ternary-gap.md) does not give the result here. The unconditional comparison of a mark with its complement has a counterexample in [pinned comparison §6](pinned-comparison.md). We make this comparison on a suitable layer, with an error tending to zero in two successive limits. The new steps are the actual-letter cap in §§2–3 and a [triangle replacement](copied-coordinate.md) in §6.

## 1. Claim and dependencies

Let $B$ be the product of arbitrarily many binary projective Steiner tables of arbitrary orders $a_i=2^{d_i}-1\ge3$. At a single position the letters are the nonzero binary vectors and the operation is $B(x,y)=x+y$ for $x\ne y$, $B(x,x)=x$. Let $n$ be the product order. For an **arbitrary** mark $F$ of ordered cells use just
$$
      A=(x,y),\quad B'=(u,y),\quad C=(x,v),\quad D=(u,v),
                      \qquad B(u,y)=B(x,v)=s.                    \tag{1}
$$
Under the uniform law $x,y,s$ are independent uniform, giving $n^3$ ordered outcomes including trivial ones. Write $Q(F)$ for the probability of four hits.

**Theorem.** There are absolute constants $\epsilon,c>0$ such that
$$
                  \mathbb E F\ge 1/2-\epsilon
                      \quad\Longrightarrow\quad Q(F)\ge c.        \tag{2}
$$
Neither other pivot counts nor symmetry of $F$ is required. This gives $\Delta<1/2$ in [one diagonal §1](one-diagonal.md). The asserted result is a threshold theorem, not a density-zero bound.

We use the following local results.

* The reduction in [one diagonal §§1–2](one-diagonal.md) gives $\Delta\le\alpha_h(a,L)$ for every individual finite test. Recall that $\alpha_h$ is the largest proportion of the layer $V_h(a,L)$ with no all-marked rectangle (1) without a common diagonal coordinate. Here the $L$ factors have the same order $a$ and layer membership means exactly $h$ coordinates where the two letters agree.
* The simultaneous nine-point map of [ternary gap §3](ternary-gap.md) is used below with **one** chosen axis, a prescribed layer and a different finite obstruction. No palette theorem is needed.
* In [binary factors §1](binary-factors.md) the change from independent triples to constant off-diagonal cells takes at most three simultaneous comparisons, based on the abelian tetrahedron removal input to [product steps §2](product-steps.md). It works also conditional on using only the two indicated types, since their mass ratio stays the same.
* We use the relative cap and equality statement [invariant signs §§6–7,12](invariant-signs.md). Their hypotheses will be checked on the actual layer. They do not need the other orientations.

Fix any $h\ge1$, for example $h=1$. Take $a=2^d-1\to\infty$ and $L=\lfloor\lambda a\rfloor$ with $0<\lambda\le1$ fixed. Use $M=M(x,y)$ for the equality mask, $W=1_{|M|=h}$, and $w=\mathbb E W\to e^{-\lambda}\lambda^h/h!>0$. All $o(1)$ errors below may depend on $h,\lambda$ unless specified otherwise. If the theorem fails then along **each** such sequence we can take independent marks $F\le W$ of relative density at least $1/2-o(1)$, by the first input. Indeed failure gives a sequence of product marks with $Q\to0$, density at least $1/2-o(1)$, and necessarily growing order by trivial outcomes. We will contradict independence for one sufficiently small fixed $\lambda$.

## 2. A reversed-letter estimate

Use the original law (1). The outer masks agree exactly, since $u=B(y,s)$ and $v=B(x,s)$ with a bijection in each coordinate. Given $M=I$, write $t=x_I=y_I$ and $t'=u_I=v_I=B(t,s_I)$. For every family of real functions $g_I$ on $h$ letters with $|g_I|\le1$ write $\bar g_I=\mathbb E_t g_I(t)$. Use arbitrary real tests $f(x,y),G(x,s),H(y,s)$ bounded by one. Then
$$
 \mathbb E W f(x,y)G(x,s)H(y,s)
               \big(g_M(t')-\bar g_M\big)=o(1).                  \tag{3}
$$
In this formula values outside the layer are immaterial. The test $f$ may use the mask and all actual letters. This step works for arbitrary Steiner factors of the same order.

Here are the details. Average over a uniform $h$-subset $I$ and uniform $t$, and set $x_I=y_I=t$. On the remaining coordinates take $x,y$ independent uniform, putting the restriction of no more equalities inside $f$ by multiplying by the corresponding indicator. This computes (3) after multiplication by $\binom Lh a^{-h}=O_{h,\lambda}(1)$. Write
$$
          b_{I,t}(s)=g_I(B(t,s_I))-\bar g_I .
$$
It is centered and bounded by two. By Cauchy after discarding the bounded $f$, it suffices to show
$$
 \mathbb E_{I,t,s,r} b_{I,t}(s)b_{I,t}(r)
                K^G_{I,t}(s,r)K^H_{I,t}(s,r)=o(1),               \tag{4}
$$
where $r$ is an independent pivot and
$K^G_{I,t}(s,r)=\mathbb E_{x\mid x_I=t}G(x,s)G(x,r)$, with the analogous definition for $H$.

For a bounded function $l$ on one word, the average over $I$ of the squared norm of $\mathbb E(l\mid x_I)-\mathbb E l$ is at most $(h/L)\mathbb E |l|^2$. Decompose into orthogonal tensor supports. A nonempty support is contained in $I$ with probability at most $h/L$. Apply this to both kernels in (4), for fixed $s,r$, to replace them by their unconditional versions at a cost $O(\sqrt{h/L})$. Now $b_{I,t}(s)b_{I,t}(r)$ is centered on the word of pairs $(s,r)$ and depends only on $I$. Apply the same estimate to the product of the two unconditional kernels, using Cauchy. This proves (4).

We also need the cut estimate
$$
             \|Wg_M(t)-\mathbb E Wg_M(t)\|_{\rm cut}=o(1).        \tag{5}
$$
Given $I,t$ on the actual layer, the remaining letters are independent across coordinates, each ordered pair uniform off the diagonal. The transition on those coordinates has norm at most $1/(a-1)$ off constants by tensoring. Thus for any rectangle test the conditional integral equals the product of its two conditional means given $I,t$, up to $1/(a-1)$. Each mean may be replaced on average by its unconditional value by the preceding support estimate. This proves (5) uniformly.

## 3. Twisted cut estimates at relative saturation

On the proposed sequence of independent marks, $Q(F)\le L/a^2=o(1)$ by the union bound for common diagonal positions. By the relative cap, $\mathbb E F=w/2+o(1)$. Put
$$
                          S=2F-W .
$$
For any submark $F'\le F$, let $R'_s=G'(x,s)H'(y,s)$ indicate its two marked middles, and let $q'=\mathbb E_s R'_s$. By relative saturation (invariant signs (15)),
$$
             \mathbb E R'_s|S(A)+S(D)|=o(1) .                     \tag{6}
$$
The error is uniform by domination by the original arm event. Reversing the outers exchanges the middles and preserves $R'_s$. Consequently
$$
 \mathbb E q' S(A)g_M(t)
     =-\mathbb E R'_s S(A)g_M(t')+o(1)
     =-\mathbb E q' S(A)\bar g_M+o(1)=o(1).                       \tag{7}
$$
The first step uses reversal and (6), the second uses (3), and the last uses (6) and reversal again with the invariant weight $\bar g_M$.

It follows that, uniformly over the actual-letter selectors,
$$
                       \|S\,g_M(t)\|_{\rm cut}=o(1).              \tag{8}
$$
To justify the implication, first take a Boolean selector $g$, set $U=Wg_M(t)$ and $B_0=Fg_M(t)$. For every restriction $F'$ of $B_0$ to a rectangle, (7) and (5) imply
$$
               2\mathbb E q' B_0=(\mathbb E U)\mathbb E q'+o(1).
$$
This is precisely the uniform inequality (9) of invariant signs §6 used **after** the move estimate there. Hence the row-bin proof gives the one-sided cap $\mathbb E 1_R1_C B_0\le(\mathbb E U)\Pr(R)\Pr(C)/2+o(1)$. Alternatively use the finite partition proof of §10 there, whose final inequality uses just this estimate. No invariance of $U$ is required now. Apply the same argument to the complementary selector and use $\|S\|_{\rm cut}=o(1)$ and (5) for both sides of (8). Uniformity follows since any violating sequence of selectors is admissible in (3)–(7). Integration over level sets gives all real selectors of absolute value at most one.

In particular the probability-kernel operator norms of $Sg_M(t)$ also tend to zero uniformly. Indeed the fourth power is bounded by the four-corner integral of this kernel on an unconstrained rectangle, which is at most four times its cut norm by freezing the two other variables at one position. A bound on the scalar mean of each selector would not suffice in §6.


## 4. A lower bound on equality of both diagonals

Let $\mathcal E$ require all four positions of (1) in the layer and no common diagonal position. Its probability tends to $(e^{-\lambda}\lambda^h/h!)^3$. Indeed the allowed triples of pairwise disjoint $h$-subsets $I,J,K$ are the masks of $A,B',C$ respectively, with $D$ also having mask $I$. Each of their $3h$ positions has probability $(a-1)/a^2$ of the prescribed type. At each remaining position the total probability of $O$ or independent type is $(a-1)(a-2)/a^2$. Multiplying and summing gives the limit. Conditional on $\mathcal E$ the three sets are uniform disjoint, and the coordinate outcomes given them are independent, uniform over the allowed local outcomes.

Write $P_+,P_-$ for the probabilities under this conditional law of four marked and four unmarked cells. Let $D_+,D_-$ denote the probabilities of the two patterns $0110,1001$ respectively, so the subscript refers to the colour of the middle pair. For **every** two-colouring of the layer and all $L\ge3h$, $a\ge3$,
$$
                     P_++P_-+D_++D_-\ge c_*>0,                   \tag{9}
$$
where $c_*$ is independent of $h,\lambda$. In fact it suffices to take $c_*=\Phi^{\circ3}(1/36)$ with the positive nondecreasing abelian comparison function of [product steps (4)](product-steps.md) chosen at most the identity.

Condition on the masks and replace all remaining independent types by off-diagonal constants. This uses the three comparisons of §1, simultaneously across the remaining coordinates with the masks as outside data. At each round the selected cosets and flags are frozen before applying the abelian comparison. In the modified law every remaining coordinate is uniform of type $O$.

Use the nine cells $(i,j)$ of the ternary table of entries $-i-j$. Choose three uniform pairwise disjoint $h$-subsets of $[L]$ indexed by $t\in\mathbb F_3$. At each position in subset $t$ take a uniform block of the binary table with an independent uniform bijection $\phi$ from $\mathbb F_3$ onto it. Send $(i,j)$ there to $(\phi(i),\phi(j+t))$. At every remaining position use a common uniform off-diagonal cell. Each grid point has precisely the mask assigned to $i-j$.

For any choice of two rows and two columns of the ternary grid, exactly one diagonal has common entry. Order the two rows and two columns so this is the middle pair of (1). The two outer cells have equal difference $i-j$ and the middle two have the two other differences. Indeed the four cells can be written $(i,j),(i+e,j),(i,j+e),(i+e,j+e)$ for $e\ne0$. At an active coordinate the map preserves their matching. Given which of the three differences is diagonal there, the image of the ordered pair of distinct rows is uniform, and it determines the local outcome of the required type. This verifies that **each fixed test** among these nine has the modified conditional law, using a single map for all of them.

Every binary three-by-three matrix has a two-by-two submatrix with **both diagonals individually constant**. Otherwise there is no checkerboard, so the three rows are nested by inclusion of their one-sets. The middle row has two equal bits, which yield a constant rectangle with one extreme row. Thus at least one of the nine tests sees one of the four patterns. Some fixed pattern on a fixed test has probability at least $1/36$. Comparing it back as a product of four tests proves (9).

In the original conditional law of a near-half independent mark we have $P_\pm-D_\pm=o(1)$ for each sign. Indeed fix the two middle hits of that colour, using $F$ or $W-F$. The difference between the indicators for equal outers of that colour and equal outers of the opposite colour is $\pm(S(A)+S(D))/2$, which vanishes also when the two outer cells are off the layer. The full integral is $o(1)$ by the cut of $S$ against the rectangle of arms at fixed pivot, using reversal for the second outer. Deleting common diagonal outcomes costs $o(1)$ and the conditioning has positive limiting probability. This step does not use independence of the complement.

## 5. The two easy cubic terms

Expand the difference of the four-hit and four-miss indicators on the layer exactly as in [pinned comparison (7)](pinned-comparison.md). In conditional expectation,
$$
 8(P_+-P_-)=\mathbb E\left[
         \sum_T S(T)+\sum_{\{T,U,V\}}S(T)S(U)S(V)
                                        \ \middle|\ \mathcal E\right],       \tag{10}
$$
where the sums range over the four individual positions and all three-element subsets. Each single position is uniform on the layer, by the coordinate symmetries and the uniform masks. The linear terms are $o(1)$.

For the two cubics with both middles and an outer, membership in the layer is already ensured by the three factors since the outer masks coincide. The extra exclusion of common diagonals costs $o(1)$ before division by the limiting positive event probability. In the full law, condition on $s$ and test the outer sign against separate functions of $x$ and $y$. Its cut norm is $o(1)$, proving that these two conditional cubics are also $o(1)$. The two remaining cubics are equal by reversal. It is enough to show
$$
     \left|\mathbb E[S(A)S(B')S(D)\mid\mathcal E]\right|
                                      \le C\lambda+o(1)           \tag{11}
$$
for an absolute $C$ (a constant depending just on fixed $h$ would also suffice).

## 6. The third moment with both outers

### 6.1. A nearby additive experiment

Let $V$ be the **full** binary vector space of size $a+1$. Extend $S$ by zero to words with any zero letters. Choose $I,J,K$ uniformly disjoint as in §4. In $V^L$ take independent uniform $u,y$ except for $u_J=y_J$, with those letters common uniform. Independently sample $p$ uniform with $p_I=0$, then overwrite $p_K=u_K$. Define
$$
       q_I=0,\qquad q_J=p_J+y_J,\qquad
       q_K=y_K,\qquad q_\ell=p_\ell\quad(\ell\notin I\cup J\cup K).
                                                                    \tag{12}
$$
Use $x=y+p$, $v=u+q$. This is an additive comparison for $p=x+y$ and $q=u+v$, not for the actual entries of the Steiner table.

At $I$ we need two distinct nonzero $u,y$, giving $x=y,v=u$. At $J$ we need distinct nonzero $x,u=y$, giving $v=x+u$. At $K$ we need distinct nonzero $u,y$, giving $x=v=u+y$. Elsewhere $x,u,y$ are independent uniform on $V$. If nonzero and of type $O$ or independent they give exactly $v=x+u+y$. The stipulated conditions hold jointly except with probability at most $7L/(a+1)$ by the union bound on local failures (outside the masks even linear independence suffices). Conditional on all these conditions we obtain exactly the law of §4, since the free letters in each case are uniform and the local counts do not depend on the names of the positions. Therefore the cost in (11) of using (12) is at most $14\lambda$.

### 6.2. Removing the copies

Write the two outer functions as
$$
                      G_y(p)=S(y+p,y),\qquad H_u(q)=S(u,u+q).
$$
For fixed $I,J$ condition on the letters of $u,y$ in $I\cup J$ and on $p_J$. On the remaining positions the three original words $u,y,p$ before overwriting are independent product-uniform. The three tests are $S(u,y)$, $G_y$ and $H_u$, with all frozen data inserted. They do not depend on $K$. By [copied coordinate (1)](copied-coordinate.md) with a uniform $h$-subset of the remaining coordinates, we may replace $p_K,q_K$ in (12) by **two fresh independent uniform lists** with an error $o(1)$ in the averaged cubic. This step averages over $K$ before any estimate on the resulting inner product. The common background $p=q$ elsewhere and the shift on $J$ are retained.

### 6.3. Fourier expansion and the actual-letter twist

For fixed $I$ use normalized real Fourier coefficients on the group $V^{[L]\setminus I}$, inserting zero on $I$ into both outer tests. Extend the frequencies by zero on $I$ and write $\chi_\xi(z)=(-1)^{\langle \xi,z\rangle}$. At fixed $I,J,K,u,y$, integrating the two outer functions over the fresh and common letters now gives exactly
$$
       \sum_{\xi:\xi_I=0}
             1_{\xi_K=0}\,
             \widehat G_{I,y}(\xi)\widehat H_{I,u}(\xi)
                                  \chi_\xi(1_J y).               \tag{13}
$$
Here $1_J y$ means the word equal to $y$ on $J$ and zero elsewhere. The two independent lists at $K$ kill every nonzero frequency there. At the other positions orthogonality equates the two frequencies, and the shift contributes the displayed sign. Both coefficient vectors have norm at most one by Parseval.

We can sample $I,J,K$ as three independent uniform $h$-subsets, changing the averaged expression by $o(1)$. Use the bounded formula (13) itself as an extension to collisions and note that $u,y$ are sampled using only $J$. Average first over $K$, supplying weights $d_\xi=\Pr(\xi_K=0)\in[0,1]$ independent of all other parameters. In the law of $J,u,y$ require that no zero letters occur and that $J$ is the **exact** equality mask. The cost is at most $6\lambda$ in expectation by a union bound and the unit bound on (13). Under this conditioning $u,y$ are uniform on the layer and $J=M(u,y)$. In particular the conditioning does not change $I$.

It remains, for each fixed $I$, to bound
$$
  \frac1w \sum_{\xi:\xi_I=0} d_\xi
       \mathbb E_{u,y}
          S(u,y)\chi_\xi(1_{M(u,y)}y)
                    \widehat G_{I,y}(\xi)\widehat H_{I,u}(\xi),    \tag{14}
$$
with independent uniform $u,y$ in the original nonzero alphabet. The first two factors in the expectation are the kernel of (8) with an actual-letter selector. Uniformly in $\xi$, its operator norm is $o(1)$. Thus (14) is at most $o(1)/w$ in absolute value, by Cauchy over $\xi$ and the two Parseval bounds averaged in $y,u$. Here $w$ has a positive limit at each fixed $\lambda$. No estimate uniform in $\lambda$ for this last operator norm is needed. This proves (11) with $C=20$.

## 7. Conclusion and scope

Independence gives $P_+=0$ exactly. Equations (10)–(11) give $P_-\le5\lambda+o(1)$. By the final estimate of §4 the left side of (9) is at most $10\lambda+o(1)$. Choose $0<\lambda<c_*/10$ first, then let $a\to\infty$ at fixed $h$. This contradiction proves (2). The bound on the cubic does not require quantitative uniformity of (8) as $\lambda$ tends to zero.

In fact the layer proof by itself shows that for this fixed $\lambda$ and $h=1$ the upper limit of $\alpha_1(a,\lfloor\lambda a\rfloor)$ is strictly below half. Otherwise there is a subsequence of independent marks of relative density at least $1/2-o(1)$, just contradicted. By the two monotonicities in [one diagonal §6](one-diagonal.md) and the repetition argument in [ternary grid (8)](ternary-grid.md), this gives
$$
                  \limsup_{\min(a,L/h)\to\infty}
                              \alpha_h(a,L)<1/2 .                 \tag{15}
$$
This includes arbitrary growth of $h$ in the indicated regime. It does not show convergence to zero.

A family with a uniform square bound in the chosen orientation may be adjoined by freezing it to a common cell, using the four-test intersection argument of [pinned comparison §4](pinned-comparison.md). There is no conclusion here about arbitrary Latin products of growing individual orders. The result strengthens the one-orientation estimate of [invariant signs §8](invariant-signs.md) when the reciprocal tail is unbounded, and its finite-layer counterpart in §7. At a small finite tail the quantitative estimate in that note can be much stronger.


## 8. The sharp relative threshold on mask families

[PROOF, provisional] Let
$$
                 d_*=\inf_{a,L}\alpha_1(a,L)<1/2
$$
where $a$ runs over binary projective orders. For arbitrary products as in (2), any sequence of marks with $Q(F)=o(1)$ satisfies
$$
             \mathbb E_M\big(\mathbb E[F\mid M]-d_*\big)_+=o(1).   \tag{16}
$$
This strengthens [ternary grid (4)](ternary-grid.md) to one orientation with a possibly different gap. It identifies the best constant for this statement, without identifying its numerical value or proving it positive.

Choose a fixed $a,L_0$ with $\alpha_1(a,L_0)\le d_*+\epsilon$. Take any fixed $L\ge L_0$. Apply the random map of [one diagonal §2](one-diagonal.md) on $V_1(a,L)$, with cutoff depending on $a,L$. Each fixed cell maps to a uniform cell. Each fixed no-common-diagonal test has success probability $o(1)$ by the finite number of conditional comparisons there, also for tests with independent coordinates. Thus with probability $1-o(1)$ the entire pullback is independent. The finite size may depend on $L$.

Let $\mathcal U$ be **any** family of masks on the target, chosen before drawing the map. All input cells with a given single equality index $j$ have the same image mask: every coordinate either has a common cell or reads a fixed input coordinate by an injection. Call the index good if that mask belongs to $\mathcal U$. Let $r$ be the number of good indices. For an independent pullback, if $r\ge L_0$ its density on the good portion is at most $\alpha_1(a,L_0)$. Indeed restrict to a uniform $L_0$-subset of the good indices, inserting common uniform off-diagonal cells at all remaining input positions. The expected density in this smaller layer equals the density on the good portion, and independence is preserved. If $r<L_0$ the good portion has mass at most $L_0/L$. Taking expectations and using the single-cell marginal gives
$$
         \mathbb E F1_{\mathcal U}
          \le (d_*+\epsilon)\Pr(M\in\mathcal U)+L_0/L+o(1).
$$
Take the positive-excess family for $d_*$, let the host grow first, then $L\to\infty$ and $\epsilon\downarrow0$. This proves (16). No independence between the good indices or lower bound on their count was used.

For sharpness take the one-diagonal extremal subset on $L=a$ and extend it by zero. Its $Q$ is at most $1/a$, and the one-diagonal family has mass tending to $e^{-1}$ and conditional density at least $d_*$. Thus a smaller constant fails. Equivalently, $d_*$ is the supremum of possible limiting relative densities on families of masks of positive limiting mass at vanishing count. This is a relative assertion. The corresponding **global** threshold still satisfies only $e^{-1}d_*\le\Delta\le d_*$ here.


## 9. Checks and limitations

[FORMAL, local] [BinaryPivot.lean](BinaryPivot.lean) checks the finite single-axis Boolean obstruction by kernel reduction and the four local identities behind (12), in Lean 4.36.0. Only propext occurs in the printed axiom sets. This does not formalize any estimate or the theorem.

[DATA] [check_binary_pivot.py](check_binary_pivot.py) compares the full non-$T$ distributions against (12) in integer counts for 3, 7, 15, 31, checks the nine tests and 512 colourings, and runs finite layer, Fourier and copied-coordinate identities. The first implementation of the synthetic law accidentally admitted $u=y$ at $I$. Its entire excess consisted of the common diagonals, expressly excluded in §6.1. The corrected test passed. The replacement tests verify the resampling and two Cauchy bounds, not decay of the conditional residual over all functions.

For independent review the most sensitive points are (3) after conditioning on $x_I=y_I=t$, the reversal against **every** submark in (7), the simultaneous slice approximation in copied-coordinate §2, and the independence of the selector $K$ from the three functions before (13). The argument discards no terms of (13) on the basis of individual small coefficients. Parseval and the uniform family of bounds (8) are both required.

