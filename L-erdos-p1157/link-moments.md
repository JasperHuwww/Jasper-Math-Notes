# Restricted link moments and strictness of the triangle bound

[PROOF, provisional hand proof] Use the hypotheses and notation of [link matchings](link-matchings.md) at half density with $N=o(n^3)$, in particular the two-pivot first-load assumption on the symmetric label graph $D$. This applies to every sequence of graphs with vanishing unsigned probability at quadratic count. We obtain
$$
                  \limsup t(K_3,D)<1/36.                            \tag{1}
$$
This is strictness of a bound on the **label graph**. It is not a strict half-density bound for the Latin system. The strictness proof in §§3–5 uses the earlier link cuts, codegrees and six-cycle parity. The moment refinement in §§1–2 is independent of it.

## 1. The proposed fourth moment and a refinement

A local handoff on [ColumnCovarianceRectangleKit, PR 856](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/856/files) suggested the estimate below using sampled row patterns. We prove it here without a library dependency. The elementary covariance motivation is that for any real matrix $U$ its four-corner product average with replacement is at least $(\mathbb E_j(\mathbb E_x U(x,j))^2)^2$. Indeed average the square of the column inner product kernel by first interchanging axes and then applying Jensen. In particular with the zero-padded $U_i$ of [triangle overlays §5](triangle-overlays.md), averaging in $i$ gives at least $P^2$ for the unrestricted one-letter bias $P$ of [pair walk spectrum §9](pair-walk-spectrum.md). That direction alone does not bound the number of triangles from above.

Here put $\alpha_i=|A_i|/n$, $d_i=|D_i|/n$, and on $x\in A_i$ write
$$
       v_j(x)=f(x,j)h(j,P_i x),\qquad z_{jk}=\mathbb E_{x\in A_i}v_j(x)v_k(x).
$$
All expectations over $j,k$ use the full label measure. The vectors and inner products depend on $i$. Use zeros for an empty row domain and discard the negligible set with $\alpha_i<1/4$. For **any** weights $0\le w_j\le1_{D_i}(j)$, chosen separately at each pivot, define
$$
 t_i(w)=\mathbb E_{j,k} w_j w_k D(j,k),\qquad
 C_i^{(r)}(w)=\mathbb E_{j,k}w_j w_k z_{jk}^{\,r}.
$$
For each fixed $a\ge1$ we have, in mean positive excess in $i$,
$$
  4t_i(w)\le C_i^{(2a)}(w)-C_i^{(2a+1)}(w)+o(1)
              \le C_i^{(2a)}(w)+o(1).                            \tag{2}
$$
In particular at $w=1_{D_i}$, $a=1$, the ordered normalized link edge count satisfies
$$
    t_i\le \tfrac14 C_i^{(2)}+o(1)
     \le \frac{d_i\kappa_i}{4\alpha_i}+o(1)
     = \tfrac12 d_i\kappa_i+o(1),                                  \tag{3}
$$
with $\kappa_i=\|U_i/n\|_{\rm op}^2$. The middle inequality is the squared Hilbert-Schmidt norm of the positive covariance $\mathbb E_j w_j |v_j\rangle\langle v_j|$ bounded by its trace times its operator norm. On the probability space of the active rows its trace is $d_i$, and its operator norm is at most $\kappa_i/\alpha_i$ by restriction. These normalizations distinguish (3) from triangle overlays (6), where the earlier bound was $2\kappa_i$. The new bound also gives a gain when the odd moment is substantial.

For the proof use $\phi(z)=z^{2a}(1-z)$. It is nonnegative on $[-1,1]$ and $\phi(-1)=2$. On link edges $z=-1$ up to vanishing total absolute error by [triangle overlays (1)](triangle-overlays.md). Consequently
$$
       2 t_i(w)=\mathbb E_{j,k} w_j w_k D(j,k)\phi(z_{jk})+o(1)
$$
in mean absolute error. To apply the one-sided cut bound (5) of link matchings, sample $l$ independent uniform active rows at this pivot. Replacing the inner products by the sampled means costs at most $\operatorname{Lip}(\phi)/\sqrt l$ in expectation, uniformly in the pivot. The sampled test is constant on at most $4^l$ rectangles of sign patterns. On each rectangle the label weights are handled by integration of their level sets. Hence for fixed $l$ one may bound the right side from above by replacing $D(j,k)$ by $1/2$, with $o_l(1)$ mean error and the sampling costs. Undo sampling and send $l$ to infinity. Finally $C_i^{(2a+1)}$ is the squared norm of $\mathbb E_j w_j v_j^{\otimes(2a+1)}$. This proves (2). The bound is uniform over the chosen weights. The empirical argument uses the one-sided cut with a nonnegative test, not a signed estimate obtained by cancelling its monomials individually.

## 2. Two distinct sets and a localization

For $0\le w,w'\le1_{D_i}$ define the bilinear versions by replacing $w_jw_k$ by $w_jw'_k$. Exactly the same argument gives the first inequality of (2) with those versions. One must retain the odd inner product, which may now have either sign. In particular
$$
       2t_i(w,w')\le C_i^{(2a)}(w,w')+o(1)
          \le\sqrt{C_i^{(2a)}(w) C_i^{(2a)}(w')}+o(1).
$$
The first step can also use $\phi(z)=z^{2a}$ directly. All these estimates permit any common probability law on active rows with atoms at most $L/n$ for fixed $L$, since the only change in the initial comparison is at most a fixed factor on the total errors. The last norm bound in (3) then uses the new covariance.

For any fixed $\delta>0$ the right side of the second bound of (2) can be replaced by
$\mathbb E_{j,k}w_jw_k1_{\{|z_{jk}|>1-\delta\}}$
up to vanishing mean positive excess, by taking $a$ large after the limit. In fact one gets a signed refinement. For any continuous $0\le\psi\le1$ supported on $|z|>1-\delta$ with $\psi(-1)=\psi(1)=1$ and even, apply the same proof to $(1-z)\psi(z)$. This gives
$$
       4t_i(w)\le \mathbb E_{j,k} w_jw_k(1-z_{jk})\psi(z_{jk})+o(1).
$$
Nonnegativity of the odd term need not hold for this last test. These are local moment budgets for the triangle problem, not an assumption that all four-corner patterns are Latin rectangles.

## 3. Completion of a saturated directed cut

We first show that three disjoint label sets $B_1,B_2,B_3$ of densities bounded below cannot have the following property, with indices modulo three. On each $B_r\times B_{r+1}$ a proportion $1/2+o(1)$ of the pairs have $w_{ij}=1/2+o(1)$ in the notation of link matchings §1 (the agreement fraction in units of $n$). The latter statement is an average over the prescribed pairs. This obstruction uses only the half regime and the angle rules.

For such a rectangle let $L$ be the prescribed pairs. For $i,j$ in the two parts put
$$
 a_{ij}=\mathbb E_x F(x,i) F(x,j) H(j,P_i x).
$$
We have $a_{ij}=w_{ij}/2+o(1)$ in pair mean by equality of the 11 and 00 counts to first order. Further,
$$
    \mathbb E_{i\in B_r,j\in B_{r+1}} a_{ij}=1/8+o(1).
$$
At each fixed $x$, the $P_i x$ for the active first labels are distinct, so the cut of $H$ replaces the last factor by $1/2$ against the two active label sets. The joint activity is $1/4+o(1)$ in mean by cut of $F$. The prescribed half already contributes $1/8+o(1)$ to the mean. Nonnegativity forces $a_{ij}$ and hence $w_{ij}$ to be negligible in mean off $L$ in the rectangle. Recalling $w_{ij}+w_{ji}=1/2+o(1)$, **all** the cross rectangles now consist of near-extreme pairs in mean. Their orientations need not be constant off $L$.

## 4. Counting the coupled six-cycles

Let $G_r$ be the $XZ$ shadow of labels in $B_r$, let $\rho_r=|B_r|/n$ and set
$$
        K_r(x,y)=\mathbb E_tG_r(x,t)G_r(y,t),\qquad
        K(x,y)=K_1(x,y)K_2(x,y)K_3(x,y).
$$
Then the normalized number of actual closed six-walks with ordered labels in the classes $1,1,2,2,3,3$ is
$$
 \mathbb E_{x,y,p} K_1(x,y)K_2(y,p)K_3(p,x)
 \ \ge\ \mathbb E_{x,y,p}K(x,y)K(y,p)K(p,x)
 \ \ge\ (\mathbb E_{x,y}K(x,y))^3 .                               \tag{4}
$$
The first inequality uses $0\le K_r\le1$. For the second, $K$ is a Gram kernel of the vectors $\prod_r G_r(x,t_r)$ on independent $t_r$. Thus the trace of the cube of its probability-normalized operator dominates the cube of the pairing with the constant unit vector. By Cauchy
$$
 \mathbb E K\ge
    \left(\mathbb E_x \prod_{r=1}^3 \mathbb E_t G_r(x,t)\right)^2
    =(\rho_1\rho_2\rho_3/8)^2+o(1),
$$
using cut of $F$ for the three degrees. Repeated vertices cost $O(n^5)$ in the unnormalized count. The six edge labels have all nine nonadjacent pairs in different classes. This contradicts the parity test (12) of [link matchings §7](link-matchings.md) after §3. It proves the obstruction there without any independence assumption on labels around an actual cycle.

## 5. Equality in the coarse triangle bound would give all three cuts

Suppose along a subsequence $t(K_3,D)\to 1/36$. Use the construction of [link matchings §6](link-matchings.md), taking $\eta,\gamma\downarrow0$ sufficiently slowly with $\eta/\gamma^6\to0$. More explicitly, do the estimates for fixed $\gamma$ and $\eta=\gamma^8$ first, then take a diagonal sequence. We obtain symmetric matrices $P,Q=\min(P,1/2),J=1_{\{P>\gamma\}}$ satisfying
$$
 \|D-P\|_{\rm cut}=o(1),\qquad t(K_4,J)=o(1),\qquad
  1/36-o(1)\le t(K_3,Q)\le t(K_3,J)/8+o(1).
$$
Hence $t(K_3,J)\to2/9$ by the same four-clique-free sampling estimate. Diagonals of $J$ may be zeroed at negligible cost.

### 5.1. Elementary stability

We include the argument since a near-extremal conclusion for the support of $P$ is needed. Write $d_x$ for the degree in $J$ divided by $n$, $t_x$ for the rooted ordered triangle density at $x$ and $t=\mathbb E_x t_x$. Then
$$
                  t_x\le d_x^2/2+o(1)
$$
in mean positive excess. Indeed in a graph on $m$ points with average adjacency $e$ and triangle density $t'$ one has $t'\ge 2e^2-e$ by the common-neighbour lower bound and Cauchy. Use this in the neighbourhood of $x$. Its triangle count contributes to $K_4$ at $x$, so its relative triangle density is negligible in mean whenever $d_x$ is bounded below. Small $d_x$ cost arbitrarily little by $t_x\le d_x^2$.

Thus on a uniform ordered triangle $(x,y,z)$ of $J$,
$$
  \mathbb E(d_x+d_y+d_z)=3\,\mathbb E_x d_x t_x/t
                   \ge 3\sqrt{2t}-o(1)=2-o(1)
$$
by Jensen for $t_x^{3/2}$. The normalized size of the triple intersection of the neighbourhoods has vanishing mean, by $t(K_4,J)=o(1)$. It follows that almost every vertex sees exactly two members of a typical triangle, in mean. Also for each of the triangle's three edges the normalized edge count induced by its common neighbours has vanishing mean. For this last assertion bound the number of choices of the third triangle vertex by $n$ and use the four-clique bound again.

Fix one triangle with all these conclusions. Partition the other vertices by their unique non-neighbour in the triangle, assigning exceptions arbitrarily. Each class induces $o(n^2)$ edges since it lies up to $o(n)$ points in the common neighbourhood of one triangle edge. Write $p_1,p_2,p_3$ for the three proportions. Then
$$
             2/9-o(1)\le6p_1p_2p_3\le2/9.
$$
Hence all three sizes tend to $1/3$, and cross edges are missing only on $o(n^2)$ pairs (each missing pair excludes every third-class completion). Write $B_1,B_2,B_3$ for this partition.

### 5.2. Returning to the original graph and orienting its edges

Within each class $P$ has vanishing mean since $J$ does. On cross pairs $Q$ is $1/2$ in $L^1$ up to vanishing errors. Indeed the within-class contribution to its triangle count is negligible, and on triples of distinct classes the value of the product is at most $1/8$, with mean deficit tending to zero. A deficit of $\delta$ in a single factor costs at least $\delta/4$ in that product. For $P$ itself the excess above $1/2$ also vanishes there. Use the estimate
$$
                \mathbb E P(i,k)P(j,k)(P(i,j)-1/2)_+=o(1)
$$
from link matchings §6 with $k$ in the third class, where the first two factors are each at least $1/2-o(1)$ in mean negative error. Therefore $D$ converges in cut norm to the matrix equal to $1/2$ on the cross rectangles and zero on the three diagonal blocks.

In particular on almost all cross pairs $|S_{ij}|/n=1/12+o(1)$. To see this in $L^1$ telescope the two common-neighbour factors against a test of $i,j$ of modulus one, using cut at fixed $i$ or fixed $j$. On cross **edges** this exceeds $1/16$ by a fixed positive margin. Thus by [link matchings §7](link-matchings.md) almost all these edges have one vanishing agreement class. Orient from $i$ to $j$ if $w_{ij}>w_{ji}$, breaking ties arbitrarily. Almost every oriented edge has $w_{ij}=1/2+o(1)$, and all but $o(n^3)$ cross triangles are cyclic.

For a fixed $i\in B_1$ let $O_2,O_3$ be its outgoing sets in the other two classes. Every edge between them gives a noncyclic triangle. But by cut there are $|O_2||O_3|/2+o(n^2)$ such edges uniformly. Thus for typical $i$ one outgoing set has size $o(n)$. Likewise one incoming set is small. Its degrees to each class are $n/6+o(n)$ by cut, so almost all edges at $i$ go out to one class and come in from the other. The same holds in each part. In each part choose the majority of these two vertex orientations. The three majorities must be consistent across every pair of parts since two linear inconsistent groups would share $\Omega(n^2)$ edges by cut, each an exception at one end. The same argument against an opposite minority using an adjacent majority makes every minority negligible. Up to renaming the parts the orientations are therefore $1\to2\to3\to1$ except on $o(n^2)$ pairs.

This gives exactly the three saturated directed cuts excluded in §§3–4. The contradiction proves (1). The argument is sequential and does not specify a numerical gap. In the formulation using first-load tightness the proof is for each admissible sequence. At $N\le Cn^2$ and vanishing unsigned probability, a uniform gap for fixed $C$ follows by diagonalizing any contrary examples before invoking the first-load result.

[DATA] [check_codex_link_moments.py](code/check_codex_link_moments.py) checked 49,074 moment inequalities on five-column sign tables, 28,655 four-clique-free graphs on three through six vertices (16 equality examples), and 12,096 labelled host tests of the Gram bound. The independent enumeration counted 43,517 coupled walks, with 5,498 nondegenerate. In the stability check the squared unnormalized left side must be multiplied by the number of vertices because the rooted degree product uses a fourth-power denominator. This was corrected in the script. The hand proof uses probability notation throughout.
