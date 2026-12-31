# Numerical nullity and robust matching defects for signed Latin matrices

[PROOF, provisional hand proof] Assume the setup of [the Gaussian comparison §1](latin-gaussian.md) with $O(n)$ labels, entries bounded by $B/\sqrt n$ on the matching supports, and $\nu=\mathcal N_E/n^5=o(1)$. The two designated parts have size $n$. Keep the fixed auxiliary matrices $D_j$ of size $b$ with both squared sums identity. The coefficient matrix $R$ can be any contraction with label rows and $O(n)$ columns. Use independent real random variables of mean zero, variance one and uniformly bounded fourth moments in (2) there. This includes a single fair sign per label with $R=I$, $b=1$.

## 1. Two profiles

For $e,\lambda>0$ form the deterministic and random quantities
$$
 \begin{split}
 d_n(e)&=\max_{\mathcal E_R(U,W)\le e}(\tau U+\tau W-1)_+,\\
 b_n(\lambda)&={1\over bn}\#\{i:\sigma_i(G)\le\lambda\}.
 \end{split}                                                       \tag{1}
$$
The maximum is over orthogonal projections on the two parts, using
$\mathcal E_R(U,W)=n^{-1}\sum_l\|WB_l U\|_F^2$ from
[the projection test](latin-projection-test.md). Count all $bn$ singular values with multiplicity. For fixed $e,\lambda>0$,
$$
 b_n(\lambda)\ \ge\ d_n(e)-e/\lambda^2-o_{\mathbb P}(1).
                                                                    \tag{2}
$$
Conversely for every fixed $0<e<1$ there is $\lambda_e>0$ such that with probability tending to one
$$
                 b_n(\lambda_e)\le d_n(e)+e .                       \tag{3}
$$
In particular for either $\mathop{\rm Lim}=\limsup$ or $\liminf$,
$$
 \boxed{\quad\lim_{\lambda\downarrow0}\mathop{\rm Lim}_{n}
              \mathbb E b_n(\lambda)
       =\lim_{e\downarrow0}\mathop{\rm Lim}_{n} d_n(e).\quad}         \tag{4}
$$
Indeed apply (2) first at fixed $\lambda$, then send $e$ to zero. Use (3) for the other inequality. All the estimates are uniform for prescribed deterministic data subject to the given bounds and decay of $\nu$. They do not assert one random draw works simultaneously for every $R$.

## 2. Lower bound

Choose maximizing $U,W$ and let $G_1=(W\otimes I_b)G(U\otimes I_b)$. When $d_n(e)>0$, $G-G_1$ has a kernel of dimension at least $bn d_n(e)$, by the rank bound from its zero block. Intersect this kernel with the right singular space of $G$ above $\lambda$. On the intersection $G_1$ has norm at least $\lambda$ on each unit vector. Consequently
$$
           b_n(\lambda)\ge d_n(e)-\|G_1\|_F^2/(bn\lambda^2).
$$
This is automatic for $d_n(e)=0$. The mean of $\|G_1\|_F^2/(bn)$ is $\mathcal E_R(U,W)$ since $\sum_j\|D_j\|_F^2=b$.

The map from real coefficients $g$ to $G$ has bounded operator norm from Euclidean to Frobenius space. Indeed the $A_s$ are orthogonal with Frobenius norms at most $B$, $R$ is a contraction and the auxiliary list is fixed. The same holds for $G_1$ and the Hermitian dilation $H$. Thus the squared norm of $G_1$ is a real quadratic form $g^{\mathsf T} M g$ with $\|M\|_{\rm op}=O(1)$ and $\operatorname{tr}M=O(n)$. Independence and the fourth-moment bound give variance at most a constant times $\operatorname{tr} M^2=O(n)$ by pairing the two off-diagonal terms and centering the diagonal. This proves (2).

## 3. Resolvent comparison and concentration

Fix $t>0$. With normalized trace on the dilation write
$$
     F_t(H)=\tau(I-i\sqrt t\,H)^{-1}
           =\tau(I+tH^2)^{-1}.
$$
The equality holds by symmetry about zero. Let $D$ be the empty-word compression of the tree resolvent in [the projection test §2](latin-projection-test.md). We claim
$$
                        F_t(H)=\tau D+o_{\mathbb P}(1).             \tag{5}
$$
For real Gaussians its expectation is $\tau D+o(1)$ by the moment comparison. To pass to the resolvent approximate $(1+tu^2)^{-1}$ by a polynomial on $[-3\sqrt C,3\sqrt C]$, for example by a geometric series in $t(9C-u^2)/(1+9Ct)$. The tree spectrum lies in $[-2\sqrt C,2\sqrt C]$. The limiting upper contribution of any **fixed** polynomial in absolute value, or the constant one, outside the larger interval is zero. Indeed dominate each tail monomial of degree $d$ by $|u|^{2h}(3\sqrt C)^{d-2h}$ and use the even moment comparison at fixed $2h>d$, then send $h$ to infinity.

For the Gaussian variance use an independent copy $g'$ and integrate along $g\cos\theta+g'\sin\theta$ from $0$ to $\pi/2$. The velocity at each $\theta$ is an independent standard Gaussian relative to the position. By integral Cauchy and the independent-copy variance identity the variance is at most $(\pi^2/8)\mathbb E\|\nabla_g F_t\|^2$. The resolvent has norm at most one, so its normalized trace derivative in direction $H'$ has modulus at most $\sqrt{t/(2bn)}\|H'\|_F$. The map bound from §2 proves variance $O_t(n^{-1})$.

To compare both first and second moments for the other laws we use
$$
 \max_i\|C_i\|_F=O(1),\qquad \sum_i\|C_i\|_{\rm op}=o(n).             \tag{6}
$$
Here $C_i$ are the coefficient matrices of $H$. For the second assertion, write $v_l=\bar R_l\otimes R_l$ using the columns of $R$. They form a list with $\sum_l v_l v_l^*\le I$, since they are images of the diagonal coordinate vectors under $\bar R\otimes R$. The proof of [Latin tensor norms (2)](latin-tensor-norms.md) applies directly with this inequality and $\|v_l\|\le1$. In the present scaling it gives $\sum_l\|B_l\|_4^8\le B^8 n\nu$ in Schatten norms. Hölder over the $O(n)$ columns proves (6).

Differentiate in a single real coefficient three times. For $F_t$ and for $F_t^2$ the third derivative is bounded globally by
$$
               O_t\big(\|C_i\|_F^2\|C_i\|_{\rm op}/(bn)\big).
$$
In the trace with three insertions of $C_i$ use two Frobenius bounds and one operator bound, with all resolvents contractive. For a product of first and second derivatives use the operator bound on the first derivative and two Frobenius bounds on the second. Replace one coefficient at a time by a standard Gaussian. Taylor expansion at zero cancels terms through degree two, and (6) makes the sum of remainder bounds $o(1)$. Thus (5) holds for the stated laws.

## 4. Upper bound

The extraction in [the projection test §3](latin-projection-test.md) gives, for any integer $m\ge1$ and $t>1$, projections of energy at most $t^{-1/(4m)}$ and normalized rank sum at least
$$
           1+\tau D-2t^{-1/4}-1/m-Ct^{-1/(4m)}.
$$
The construction works unconditionally, with no lower bound on $\tau D$. Choose $m$ and then $t$ so that the energy is at most $e$ and the three errors sum to at most $e/3$. Thus $\tau D\le d_n(e)+e/3$. Since $b_n(\lambda)\le(1+t\lambda^2)F_t(H)$, choose $t\lambda_e^2\le e/3$ and apply (5). This proves (3).

## 5. Ordinary labels give an exact matching interpretation

Take $R=I$ and $b=1$ with $D_1=1$. At an occupied cell use any prescribed phase divided by $\sqrt n$. The conclusions (2)–(4) hold also with $d_n$ replaced throughout by
$$
   d^{\rm cut}_n(e)=
     \max_{|E\cap(U\times W)|\le e n^2}
                      (|U|+|W|-n)_+/n,                             \tag{7}
$$
where $E$ denotes the occupied shadow and $U,W$ are vertex subsets. Indeed $\Phi$ and its adjoint preserve diagonal matrices by the matching property. Iteration on finite trees and passage to the limit keep $X_t,Y_t$ diagonal. Thus the extracted eigenspaces in §4 can be chosen coordinate. The proof of (2) already permits this restriction. In particular at the limit of vanishing energy thresholds the two defects in (1) and (7) agree in the sense of (4), for both choices of limiting operation.

Write $m(E')$ for the size of a maximum matching of a subgraph. Then
$$
       d^{\rm cut}_n(e)=1-\min_{|E\setminus E'|\le e n^2} m(E')/n,
                          \qquad E'\subseteq E.                    \tag{8}
$$
For each rectangle in (7) delete its occupied entries. All remaining edges meet the complementary cover of size $2n-|U|-|W|$. Conversely for any allowed deletion choose a maximum matching. Reach left vertices $U$ and right vertices $V$ from the unmatched left vertices by following unmatched edges forward and matched edges back. Every reached right vertex is matched by maximality of the size, and its partner is reached. The reached left vertices are these partners and the unmatched left vertices. Every remaining edge from $U$ ends in $V$. Put $W=Y\setminus V$. Then $|U|+|W|-n=n-m(E')$ and all originally occupied cells there were deleted.

For independent fair signs on the labels, write $G_{E'}$ for the same signed matrix with the deleted cells zeroed. Put
$$
             a_n(e)=1-\min_{|E\setminus E'|\le e n^2}
                                          \operatorname{rank}(G_{E'})/n .
$$
Even if the deletion is made **after** the random signs have been seen,
$$
      d^{\rm cut}_n(e)\ \le\ a_n(e)\ \le\ b_n(\lambda)+e/\lambda^2.   \tag{9}
$$
For the first inequality use a zero rectangle. For the second, intersect the kernel of $G_{E'}$ with the high singular space of $G$ as in §2 and use $\|G-G_{E'}\|_F^2\le en$. In particular, for either limiting operation,
$$
    \lim_{e\downarrow0}\mathop{\rm Lim}_n\mathbb E a_n(e)
           =\lim_{e\downarrow0}\mathop{\rm Lim}_n d^{\rm cut}_n(e).
$$
A useful version without expectations is that for each fixed $\epsilon>0$ there is $e_0>0$ such that with probability tending to one
$$
     d^{\rm cut}_n(e_0)\le a_n(e_0)\le d^{\rm cut}_n(\epsilon)+2\epsilon .
$$
Take $\lambda_\epsilon$ from (3) and $0<e_0\le\epsilon\lambda_\epsilon^2$. The upper bound holds simultaneously for every smaller budget.

## 6. A dense separation at zero

In (4) one cannot simply substitute $\lambda=0$ on the left. Even a linear minimum degree on **all three** parts is insufficient.

Let $m=p^2$ for increasing odd primes and take the full Latin table $L$ on $m$ vertices per part from [the additive offset example §4.1](latin-realignment.md). Its symbol at row $(i,u)$ and column $(j,v)$ is $(i+j,u+v+i^2j)$ over $\mathbb F_p$. Its statistic is $1-(1-1/p)^3=o(1)$. Set $n=3m$ and make three row and column groups $A,B,C$, each indexed by this same set. Occupy just the following blocks.
* Use $L$ on $A\times C$ and $C\times A$ with the same first copy of the label set.
* Use $L$ on $B\times C$ and $C\times B$ with the second and third label sets, respectively.
* On $B\times B$ take a single full matching of $L$, giving it the corresponding **first-copy** label.

This is partial Latin. Every vertex on every side has degree at least $m$. Projection onto $L$ has at most five choices per triple, so the numerator $\mathcal N_E$ is at most $5^8\mathcal N_L$ by the eight-cell formulation. Hence $\nu=o(1)$.

Use unit weights before signing and the common normalization. With column groups in order $C,B,A$ and row groups $A,B,C$, the matrix is block lower triangular. Both outer diagonal blocks are signed full copies of $L$ and the middle is a signed permutation times the normalization. The sum of the three ranks lower bounds the full rank by taking invertible minors on the diagonal. Each outer rank is $m-o_{\mathbb P}(m)$ by [Catalan moments](latin-catalan.md), without any need for independence between those blocks. Thus the exact nullity fraction vanishes in probability.

Deletion of just $m$ cells, the middle matching, leaves $A,B$ rows adjacent only to $C$ columns. The resulting graph has maximum matching size $2m$. Under any further budget $e n^2$ each of the two outer diagonal blocks retains a matching of size at least $m- e n^2/m$, by averaging the $m$ disjoint full matchings there. Thus the right side of (4) is $1/3$. The example is a separation of rank statistics and makes no scarcity assertion about its four-sets.

## 7. Finite checks

The [checker](code/check_codex_small_singular.py) independently enumerated all subgraphs for every bipartite mask of orders one through three and compared (8) on 2,867 budgets. It tested the construction in §6 at $p=3,5$ with 86 sign assignments. All 86 rank inequalities passed, including 80 assignments with full initial rank and loss exactly $n/3$. It also enumerated the ordinary rectangle-pair counts for $p=3$. The moment limits and the perturbation statements are hand proofs.
