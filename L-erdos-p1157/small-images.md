# Products of bounded-degree representations

[PROOF, provisional hand proof] The following strengthens the subgroup argument of [independent groups §2](independent-groups.md). All groups here are finite, with normalized counting measure. All representation degrees are complex dimensions.

## 1. Three equivalent conditions

For a family of finite groups $G$ consider the condition
$$
 \forall j\quad \sup_{G,H:\ [G:H]\le j}|H/[H,H]|<\infty .           \tag{1}
$$
Write $P_D$ for orthogonal projection onto matrix coefficients of irreducibles of degree at most $D$. Then the following are equivalent.

* Condition (1).
* For each fixed $D$ and each fixed $p\ge2$ there is $C(D,p)$ uniform on the family with $\|P_D f\|_p\le C(D,p)\|P_D f\|_2$.
* The same assertion for $p=4$.

We prove more, a weighted tuple count for all tensor relations, and a version for operators between large irreducibles. Constants below can depend on the bounds in (1). There is no assumption that the number of bounded-degree irreducibles stays bounded.

For the converse, if $H$ has index at most $j$ and $N=[H,H]$, the function $1_N$ belongs to the range of $P_j$. Indeed, expand $1_N$ on $H$ into characters of $H/N$ and extend each by zero to $G$. The left translates of each such extended character span a space of dimension at most $j$, using left cosets of $H$. This proves the assertion. The fourth to second norm ratio is $[G:N]^{1/4}$. A uniform fourth norm bound therefore gives (1).

## 2. Bounded reconstruction from the pair quotients

Assume (1). The images of irreducibles of degree $\le D$ have order at most $M(D)$ by [independent groups §2](independent-groups.md). Also for each fixed $J,M$ any subgroup $B$ of index at most $J$ admits only boundedly many normal subgroups with solvable quotient of order $\le M$. In fact the $M$th derived subgroup of $B$ lies in every such kernel, and its index in $G$ is bounded by $M$ successive applications of (1). There are only boundedly many intermediate subgroups.

Fix $r\ge2$ and let $\pi_i$ be irreducibles of degree $\le D$ for $1\le i\le r$. Allow taking contragredients in any specified positions. Suppose their tensor product contains an invariant vector. Set $K_i=\ker\pi_i$. We first have
$$
                 \bigcap_{j\ne i}K_j\ \subseteq\ K_i .             \tag{2}
$$
The intersection on the left is normal in $G$ and acts only on the $i$th leg. A nonzero invariant tensor forces $\pi_i$ to have fixed vectors for this subgroup. By normality and irreducibility it fixes the whole space.

For each unordered pair put $B_{ij}=K_iK_j$, and for each position $i$ put $B_i=\bigcap_{j\ne i} B_{ij}$. Each $B_i$ is normal of index $\le M^{r-1}$. In the quotient by $K_i$ the image of $B_i$ equals the image of $B_i\cap K_j$ for **every** $j\ne i$, since $K_i\le B_i\le K_i K_j$. Take the left-normed commutator subgroup of the $r-1$ groups $B_i\cap K_j$ in any order, with one group standing for itself. Its image in $B_i/K_i$ is the entire $(r-1)$st lower central subgroup. But the commutator subgroup lies in $\bigcap_{j\ne i}K_j$ by normality, hence has trivial image by (2). Therefore
$$
       B_i/K_i \text{ is nilpotent of class at most }r-2.        \tag{3}
$$
This includes triviality for $r=2$.

Consequently, fixing all pair subgroups adjacent to $i$ leaves **boundedly many** choices of $\pi_i$ up to equivalence. Indeed $B_i$ is fixed, (3) and the solvable quotient observation bound the possible $K_i$, and a fixed kernel leaves at most $M$ irreducibles. Conversely for a fixed $\pi_i$ there are boundedly many choices for the entire incident list, since each $B_{ij}$ contains $K_i$ and $[G:K_i]\le M$. This proof of both bounds avoids counting arbitrary homomorphisms from $G$ to a fixed nonabelian simple group.

## 3. Weighted count and the norm inequality

Let $a_i(\pi)\ge0$ be any weights on the irreducibles through degree $D$. Then
$$
      \sum_{\text{invariant tuples}}\prod_{i=1}^r a_i(\pi_i)
                      \le C_{D,r}\prod_{i=1}^r
                            \left(\sum_\pi a_i(\pi)^2\right)^{1/2}. \tag{4}
$$
For each $i$ define $F_i((B_{ij})_{j\ne i})$ to be the sum of the weights at $i$ over representations occurring with that incident list in some eligible tuple, counting a representation once. The two bounds of §2 give $\sum F_i^2\le C'_{D,r}\sum a_i^2$ by Cauchy. Sum the product of the $F_i$ over arbitrary choices of the pair subgroups. This dominates the left side since the pair list is determined by the tuple. Each pair variable lies in only two factors. Summing it out by Cauchy replaces each of these factors by its partial $\ell^2$ norm. Continuing gives at most $\prod_i\|F_i\|_2$ with counting measure. This proves (4).

Write $P_D f=\sum f_\pi$ in the orthogonal coefficient spaces. In the $2k$th moment all products vanish outside tuples with an invariant, using duals on the conjugated factors. On degree $d$ the sup norm is bounded by $d\|f_\pi\|_2$ by the orthonormal coefficient basis. Apply (4) with $r=2k$ and $a_i(\pi)=\|f_\pi\|_2$ to obtain the asserted norm bound, then use monotonicity for intermediate $p$. This proves the equivalences.

## 4. Small-degree projection of a rank-one tensor

Let $\pi,\rho$ be arbitrary irreducibles of degrees $d,e$. On matrices $Q:V_\rho\to V_\pi$ let $G$ act by $Q\mapsto\pi(g)Q\rho(g)^*$. Use the ordinary unnormalized Hilbert–Schmidt inner product. Write $\Pi_D$ for the orthogonal projection to the sum of all isotypic components through degree $D$ of this action. We claim
$$
  Q=\Pi_D Q\quad\Longrightarrow\quad
      \|Q\|_{\rm op}^4\le \operatorname{tr}((QQ^*)^2)
               \le \frac{C_D}{\max(d,e)}\|Q\|_{\rm HS}^4.         \tag{5}
$$

Decompose $Q=\sum_\sigma Q_\sigma$ into isotypic components. The span of the orbit of the **one vector** $Q_\sigma$ has dimension at most $d_\sigma^2$, even at high multiplicity, by writing its translates in terms of the $d_\sigma^2$ matrix entries of $\sigma$. For an orthonormal basis $U_l$ of that span, $\sum_l U_l U_l^*$ is invariant under $\pi$ and has trace the dimension of the span, so equals a scalar identity. The analogous identity holds for $\sum_l U_l^* U_l$. Cauchy yields
$$
              \|Q_\sigma\|_{\rm op}
                  \le D\,\|Q_\sigma\|_{\rm HS}/\sqrt{\max(d,e)} .
$$
Expand $\operatorname{tr}((QQ^*)^2)$. Each term vanishes unless the four indicated types, with duals in positions two and four, have an invariant. This follows by simultaneous group averaging of the invariant trace functional. Each surviving absolute value is at most the product of two operator norms and two Hilbert–Schmidt norms, by splitting into two adjacent products. Apply (4) with the Hilbert–Schmidt weights to prove (5).

By duality, for any unit vectors $v,w$,
$$
             \|\Pi_D(v w^*)\|_{\rm HS}^2
                   \le \frac{C_D^{1/2}}{\sqrt{\max(d,e)}}.        \tag{6}
$$
The same estimate holds in the representation $\pi\otimes\rho$ on decomposable unit vectors by using the dual of the second representation in (5).

## 5. A row derivative inequality

Let $k$ be any complex unit-bounded scalar function on $G$. Then for all $D,L\ge1$
$$
 \mathbb E_a\|P_D(k(x)\overline{k(xa)})\|_{L^2_x}^2
                 \le \|P_L k\|_2^4+C_D^{1/2}/\sqrt L .           \tag{7}
$$
Indeed $(x,a)\mapsto(x,xa)$ preserves uniform measure and identifies simultaneous left translation of the pair with left translation in $x$ at fixed $a$. Thus the left side is the squared projection norm of $k\otimes\bar k$ onto degrees $\le D$ for the diagonal left action. Decompose each regular representation into orthogonal irreducible copies, retaining the multiplicity index. In the product of any two such copies the vector is a decomposable tensor. Isotypic projection respects the decomposition into these invariant product spaces. The low-low contribution is at most $\|P_L k\|_2^4$. On every other block apply (6) and sum the squared input norms.

For a complex unit-bounded cell function $f(x,y)$ write $h_f$ for the four-corner product with conjugations and $W$ for the common motion on repeated ordered rectangles. Let $K=K(L)$ be the intersection of kernels of all irreducibles through degree $L$. It is normal. With cosets $U$ of $K$ on the rows, use normalized internal box powers on $U\times G$. We obtain
$$
         \boxed{\quad\|W h_f\|_2^2
             \le D^{-2}+C_D^{1/2}/\sqrt L
                          +\mathbb E_{U} b_{U\times G}(f).\quad} \tag{8}
$$
To check the projection step, write $(x,x',y,y')=(x,xa,y,by)$. In [array covariance §7](array-covariance.md) the common move, apart from the relative-coordinate relabelling, is $F(x,y)\mapsto\mathbb E_u F(u,x^{-1}uy)$. Its restriction to input first-coordinate degrees $>D$ has norm $\le 1/D$ by the same orthogonal expansion (the coefficient $F_{ij}(u)$ is paired with the entries of $\pi(u)$). The low and high images are orthogonal. Apply (7) for each fixed $y,y'$ with $k(x)=f(x,y)\overline{f(x,y')}$. Every low-$L$ function is constant on cosets of $K$, so bound $\|P_L k\|_2^4$ by $\mathbb E_U|\mathbb E_{x\in U} k(x)|^2$ using $\|k\|_2\le1$. Averaging over $y,y'$ gives the last term in (8).

The index of $K$ can be unbounded even at fixed $L$. Formula (8) therefore requires local control at potentially many row cosets, and the next counting step must take this into account.

[DATA] [Integer checks](code/check_codex_small_images.py) include 23,540 kernel tests on $S_3,D_8$ (912 with $B_i\ne K_i$), 53,920 derivative terms and 13,960 translation and degree-one channel checks. These are finite checks on ingredients only.
