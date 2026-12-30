# Matched squares through a normal subgroup with large representation orbits

[PROOF, provisional hand proof for independent audit] This gives a relative counting theorem. The kernel may be abelian and the extension need not split. The new input for the diagonal cells is [small images (8)](small-images.md). For the two cells sharing the label we use a separate averaged estimate on a bipartite graph.

## 1. Statement

Let $G=G_n$ be finite groups of order tending to infinity with arbitrary normal subgroups $K=K_n$. Write $Q=G/K$, $\bar x=xK$. For every fixed $D\ge1$ assume
$$
          \min_{\substack{\sigma\in\widehat K,\ \sigma\ne{\bf1}\\
                          d_\sigma\le D}} |G\cdot\sigma|
                               \longrightarrow\infty.             \tag{1}
$$
This means all **nontrivial** irreducible complex representation classes of $K$ of degree at most $D$, including the nontrivial characters. The action is conjugation. Use infinite minimum for the empty list.

Assume two properties of the quotient sequence.

* For each fixed $j$, the orders of the abelianizations of all subgroups of index at most $j$ in $Q$ stay bounded.
* For every $\delta>0$ the quotient tables have a uniform square bound
$$
 \inf_{F:\ 0\le F\le1,\ \mathbb E F\ge\delta}
     \mathcal S_Q(F)>0,\qquad
 \mathcal S_Q(F)=\mathbb E_{a,a',c}
       F(a,a^{-1}c) F(a',a'^{-1}c)
       F(a,a'^{-1}c) F(a',a^{-1}c),                              \tag{2}
$$
  with infimum also over the sequence. Including repeated rows here accommodates bounded quotients. The indicator version suffices by thresholding at $\delta/2$.

Then **the same uniform square bound holds on $G$**. In particular every fixed positive-density subset of the full group table has $\Omega(|G|^3)$ distinct four-cell sets on at most seven vertices. There are only $|G|^2$ trivial ordered choices, and the number of ordered descriptions of one set is bounded. The density is arbitrary and fixed. Coordinate relabellings, any one prescribed pivot and taking a fixed number of colours are allowed, for the latter by passing to a largest colour class of the mark.

The statement concerns sequences. Besides the density, the constants may depend on the functions in (1)–(2) and the bounded-index assumption. No claim is made for unrestricted normal subgroups.

## 2. Diagonal masks with boundedly many colours per coset

The bounded-index assumption passes from $Q$ to $G$. In fact if $H\le G$ has index at most $j$, every linear character of $H$ occurs on restriction of a representation of $G$ of dimension at most $j$, by induction from $H$ (the coordinate of the identity coset contains the original character). Every representation of $G$ of degree at most $j$ is trivial on $K$ eventually. Its restriction to $K$ has a conjugation-stable list of constituents of total dimension at most $j$, so (1) leaves only trivial constituents. Therefore every character of $H$ factors through its image in $Q$. This proves the assertion by finite abelian duality, including the case of bounded quotient order.

For every fixed degree cutoff $L$, the intersection of kernels in [small images §5](small-images.md) thus contains $K$ eventually. The row derivative estimate there gives, for any real $|f|\le1$,
$$
  \|W h_f\|_2^2\le D^{-2}+C_D^{1/2}/\sqrt L+
                      \mathbb E_{a\in Q} b_{\bar x=a,\,y\in G}(f)
                                                                    \tag{3}
$$
for all sufficiently large $n$ at each fixed $D,L$. In fact one can project the derivative in that proof onto the smaller cosets of $K$, since the low functions are constant on them. The column version follows by inversion and exchange of the inputs. Here $W$ is the common movement on ordered rectangles and the box powers on each coset use its own uniform probability.

The four-cell multilinear count with three other unit-bounded factors is at most $(\|W h_f\|_2^2)^{1/8}$ in absolute value if $f$ is in either crossed position by [Theorem Q, Lemma 2](theorem-Q.md). Hence for every $\epsilon>0$ and all $0\le F\le1$ there is a $P$ with these properties:

1. $P$ is the average of $F$ on rectangles indexed by a quotient row, a quotient column and one of at most $k(\epsilon)$ colours inside each of those two cosets. A row colour is a function of the actual row alone and similarly for columns.
2. Either crossed occurrence of $F$ can be replaced by $P$ with absolute error at most $\epsilon$, uniformly in the other three factors bounded by one, for all sufficiently large $n$.

Indeed choose $D$, then $L$ so the first two terms of (3) are small enough for error $\epsilon/2$. In each row coset separately approximate $F$ on that coset times all columns by averaging over a partition of the rows, keeping the column variable unrestricted. A cut witness above $\eta$ splits by its row set for an energy increment of at least $\eta^2$. Thus the number of colours is bounded in terms of $\eta$, independent of the number of cosets. The residual has box fourth power at most $4\eta$ by freezing one corner. Choose $\eta$ small enough for (3). Next approximate **this average** on all rows times each column coset, averaging only on the column side in the same manner. The second error is controlled by the column version of (3). The two averaging operators commute and the final function has the asserted form. The partition construction is global on the opposite axis at each step. No test error is summed over quotient vertices.

## 3. Averaging over a quotient row at fixed quotient label

For $|u|,|v|,|w|\le1$ on $G$, assume that one of them has zero mean on every coset of $K$. Write $\mathbb E_{x:a}$ for uniform sampling above $a$. We claim
$$
 \mathbb E_{a,b\in Q}
    \left|\mathbb E_{x:a,\,y:b} u(x)v(y)w(xy)\right|=o(1)          \tag{4}
$$
uniformly. This is an averaged absolute bound for three global vertex tests. Allowing all tests to depend jointly on $(a,b)$ would invalidate the proof.

Choose representatives $g_a,h_b$ and write $x=g_a k,y=l h_b$ with $k,l$ independent uniform in $K$. On the label coset at $c=ab$ use fixed representatives $z_c$, with $s=z_c m$. Put $u_a(k)=u(g_a k)$, $v_b(l)=v(l h_b)$, $w_c(m)=w(z_c m)$. On this pair of cosets the term is
$$
        \mathbb E_{k,l} u_a(k)v_b(l)\,w_c(z_c^{-1}g_a k l h_b).
$$
The last argument factors as
$$
    z_c^{-1}g_a k l h_b
      =\operatorname{Ad}(z_c^{-1}g_a)(kl)\,(z_c^{-1}g_a h_b).
$$
For each $\sigma\in\widehat K$ let $U_a(\sigma),V_b(\sigma),W_c(\sigma)$ be the $L^2$ norms of the corresponding Fourier pieces. Use conjugation of $w$ if needed so the test is a Hilbert space pairing. Each vector of norms has squared sum at most one. By Schur orthogonality the absolute value is bounded by
$$
    \sum_{\sigma\ne1}\frac{U_a(\sigma)V_b(\sigma)
                            W_c(\tau_{a,c}\sigma)}{\sqrt{d_\sigma}},
                                                                    \tag{5}
$$
where $\tau_{a,c}$ permutes classes by transport through $\operatorname{Ad}(z_c^{-1}g_a)$, in the direction required for pairing. The constant term vanishes by the centering. The bound follows from the Fourier matrix product for convolution on $K$ and the Hilbert–Schmidt inequality. At fixed $c,\sigma$, uniform $a$ sends $\tau_{a,c}\sigma$ uniformly over its $G$-orbit. Indeed changing a representative by $K$ changes the automorphism by an inner one and the induced map on classes factors through the quotient, with uniform group element there up to inversion or a fixed translate.

The tail above $D$ costs at most $1/\sqrt D$. In the remaining terms restrict to $\sigma$ with $\mathbb E_b V_b(\sigma)^2\ge\eta$. The discarded terms cost at most $\sqrt\eta$ in mean by Cauchy in $\sigma$, using the $W$ norm and then independence of $a,b$ on the sum of $U_a^2 V_b^2$. There are at most $1/\eta$ remaining terms. For each, the mean square of $W_c(\tau_{a,c}\sigma)$ is at most $1/|G\cdot\sigma|$, now using independence of $a,c$. This proves (4) by (1).

For row and column colour indicators $u,v$ let $p_a=\mathbb E_{x:a}u(x)$ and $q_b=\mathbb E_{y:b}v(y)$. On the bipartite space of $a\in Q$ and $s$ above a fixed $c$ put
$$
 r_c(a,s)=\mathbb E_{x:a}u(x)v(x^{-1}s).
$$
Then
$$
              \mathbb E_c\|r_c(a,s)-p_a q_{a^{-1}c}\|_{\rm cut}
                            =o(1).                               \tag{6}
$$
Indeed, for each $c$ take the column side of a witnessing rectangle and assemble these indicators into one $w(s)$ on $G$. The remaining row test has absolute value at most one and depends only on $a,c$. Bound by (4) applied after centering $w$ on each label coset, using the bijection $b=a^{-1}c$. For fixed $a,c$, averaging over $s$ gives exactly $p_a q_b$. No cut approximation of a single table inside a single quotient cell is required.

## 4. A dominated model for the marked arms

Take $0\le F\le1$ of density at least $\delta$ and $P$ of §2. Write $i,j$ for the row and column colours, with frequencies $p_{a,i}$ and $q_{b,j}$ in their cosets. Put
$$
 \tau=\delta/4,\qquad
 D_{ab}^{ij}=1_{\{P_{ab}^{ij}\ge\tau\}},\qquad B=F D .
$$
Assign zero on empty colour rectangles. Since $P$ is the actual conditional mean, $\mathbb E B\ge3\delta/4$. In the two matched positions restrict to $B$ and replace the two crossed $F$ by $P$ using §2. By nonnegativity lower both $P$ factors to $\tau D$. It remains to lower bound the mixed count $T$ of the two $B$ arms and the two $D$ crosses, since
$$
                       \mathcal S_G(F)\ge\tau^2 T-2\epsilon.      \tag{7}
$$

For fixed $c$ and $s$ above $c$, let $b=a^{-1}c$ and
$$
 g_c^{ij}(a,s)=\mathbb E_{x:a} B(x,x^{-1}s)
                         1_{\{i(x)=i,\,j(x^{-1}s)=j\}} .
$$
Its majorant is the $r_c$ of §3 for those colours. With $b'=a'^{-1}c$,
$$
  T=\mathbb E_{c,s:c,a,a'}
        \sum_{i,j,i',j'} g_c^{ij}(a,s)g_c^{i'j'}(a',s)
                       D_{ab'}^{ij'}D_{a'b}^{i'j}.                \tag{8}
$$
In this formula $c$ is uniform, $s$ uniform above $c$, and $a,a'$ independent uniform in $Q$.

There are models $\widetilde g_c^{ij}(a,s)$ satisfying
$$
  0\le\widetilde g_c^{ij}(a,s)\le p_{a,i}q_{b,j}D_{ab}^{ij},
   \qquad
  \mathbb E_c\|\widetilde g_c^{ij}-g_c^{ij}\|_{\rm cut}=o(1).      \tag{9}
$$
Indeed at fixed $\eta$ use a product partition in $a,s$ for each $c$ and each colour pair, with cut error at most $\eta$ for $g$ and bounded number of parts by the usual squared-energy argument. Refine from the start by the row mask $D_{ab}^{ij}$ and bins of width $\eta$ of $p_{a,i}q_{b,j}$. On an atom the average of $g$ is bounded above by the average of the majorant. The total mass of the excess of the step average over the desired cap is thus at most $\eta$ plus the number of atoms times the cut error in (6) on that $c$. The average was already zero where $D=0$. Clip at the actual cap and let $n$ increase, then let $\eta$ decrease by a slow diagonal. This proves (9).

In (8) both replacements cost $o(1)$. For the first freeze $c,a'$ and all four colours. The second arm is then a bounded function of $s$ alone and the two masks are functions of $a$ alone. The reverse replacement is the same. Sum over the **bounded** colour count only. Also
$\mathbb E_{c,s:c,a}\sum_{ij}\widetilde g_c^{ij}\ge3\delta/4-o(1)$.

## 5. Sampling on the quotient

Independently at each quotient row draw a colour of law $p_{a,\cdot}$, independently at each quotient column a colour of law $q_{b,\cdot}$, and independently at each label $c$ draw one uniform $s_c$ above $c$. Use all three independent lists to put on the quotient cell $(a,b)$ of label $c$ the weight
$$
                Z(a,b)=\frac{\widetilde g_c^{ij}(a,s_c)}
                                      {p_{a,i}q_{b,j}},
$$
where $i,j$ are the sampled endpoint colours. A zero denominator has probability zero. By (9), $0\le Z\le D$ at those colours and its expected density is at least $3\delta/4-o(1)$. Thus for all large $n$ the event of density at least $\delta/4$ has probability at least $\delta/4$. By (2) we have
$$
                     \mathbb E\mathcal S_Q(Z)\ge c_*>0            \tag{10}
$$
with $c_*$ depending only on $\delta$ and the uniform bound in (2), **independent of $\epsilon$ and of the number of colours**.

On every nontrivial quotient square the two row colours and two column colours are independent and the two matched cells use the **same** $s_c$. Bound the two crossed weights by the two $D$ values. The denominators of the other two weights cancel the four colour probabilities, so its expected product is bounded by the corresponding summand of the model version of (8), summed over the four colours and averaged over $s$. This is valid even if the labels of the two crosses coincide. Trivial quotient squares have mass $1/|Q|$. Hence
$$
                      T\ge c_*-1/|Q|-o(1).
$$
Choose $\epsilon<\tau^2 c_*/8$ before making any partitions. This proves (7) has a positive lower bound if $|Q|\to\infty$.

On bounded quotient orders, all bounded-degree irreducibles of $G$ eventually factor through the quotient at every fixed cutoff. Thus [trilinear compactness §7](trilinear-compactness.md) gives (H) on this subsequence and [one-part counting](one-part-counting.md) applies, with thresholding for weights. Treat every putative vanishing subsequence by these two cases. This finishes §1.

## 6. Examples and limits

A fixed finite perfect group $P$ gives quotients $P^m$ of arbitrary length satisfying (2) by [product steps §3](ramsey/product-steps.md) and the bounded-index assumption by [independent groups §6](independent-groups.md). For any extension of such a quotient by an abelian kernel where every nontrivial dual orbit has growing size, (1) holds. The proof never chooses a homomorphic section. A split example already follows by the step comparison of [product steps §2](ramsey/product-steps.md). Here even when the kernel is abelian, large orbits are essential to the proof of (4). A growing **central** kernel has singleton character orbits and is not covered.

An example with noncommutative kernels uses any sequence of perfect kernels of growing minimum nontrivial degree. That case also follows directly by relative fibre counting. One may combine the two mechanisms by taking a direct product of a kernel with growing minimum degree and an abelian normal subgroup with large dual orbits, with the action preserving the two factors. The transfer requires only (1) on the actual kernel. The classification of [independent groups](independent-groups.md) alone gives no such orbit statement.

[DATA] [Finite checker](code/check_codex_orbit_extensions.py). On 30 marks on five groups with cyclic kernels, including $C_4\to C_2$ and $Q_8\to C_2^2$, the integer and rational tests passed 15,144 character transports, 276 orbit uniformities, 55,824 mixed records and 26,200 supported colour assignments for the quotient comparison. In 12,120 assignments the two crosses shared a label. The checker uses pointwise clipping for the sampling test, without claiming pointwise clipping gives (9). The limiting arguments require independent review.

## 7. A subgroup criterion in place of the bounded-index assumption on $Q$

One can keep (2) and **drop the other quotient assumption** if a collection of subgroups controls the kernel in the following sense. Here and below assertions about bounded indices are uniform along the sequence.

Suppose $K\lhd G$ is a product $N_1\cdots N_r=K$ of a bounded list of subgroups in the indicated order, where a product of independent uniform elements of the $N_i$ is uniform in $K$. This is automatic for subgroups normal in $K$ generating $K$. For every $i$ suppose there is some $H_i\le G$ such that

* $N_i\lhd H_i$, and $H_i/N_i$ satisfies [small images (1)](small-images.md),
* every nontrivial bounded-degree irreducible of $N_i$ has growing orbit under $H_i$, in the uniform sense of (1).

Then (2) on $Q$ implies (2) on $G$. No normality of the $H_i$ in $G$ is required. Taking $N_1=K$ already permits a single subgroup of the quotient acting with growing orbits, with no restriction on the abelianizations of subgroups outside that subgroup.

First, (1) follows. Otherwise some nontrivial $\sigma$ of $K$ has bounded degree and bounded orbit. Its restriction to $N_i$ has only trivial constituents eventually. Indeed, the restrictions of the bounded list of $G$-translates of $\sigma$ contain all the $H_i$-translates of each constituent, since $N_i$ is normalized by $H_i$. The list has bounded total dimension. Since the $N_i$ generate $K$ this is impossible. In particular every step from §3 to §5 remains available once we prove the replacement of §2.

As in §2 each $H_i$ satisfies the bounded-index assumption, and for fixed $L$ every representation of $H_i$ of degree at most $L$ is trivial on $N_i$ eventually. For the left regular action of $G$, let $P_i$ be averaging over $N_i$ and put $P=P_1\cdots P_r$, averaging over $K$. Let $\Pi$ project onto the components of degree at most $D$ in the simultaneous left action on a pair. For any vectors $\alpha,\beta$ of norms at most one with $P_i\alpha=0$, we have
$$
      \|\Pi(\alpha\otimes\bar\beta)\|_2
                   \le C_{D,i}^{1/4} L^{-1/4}                 \tag{11}
$$
eventually at each fixed $L,D$. The same holds with the two factors exchanged. Indeed the range of $\Pi$ is contained in the sum of components of $H_i$ of degree at most $D$, since restriction does not increase degree. Decompose each factor into orthogonal irreducible copies under $H_i$. The first factor has zero projection through degree $L$ by $P_i\alpha=0$. Now apply [small images (6)](small-images.md) on all product blocks and add squares.

For $\|k\|_2\le1$ telescope
$$
        k-Pk=\sum_{i=1}^r (1-P_i)P_{i+1}\cdots P_r k.
$$
Every summand is killed by its own $P_i$, with norm at most one. Apply (11) to
$(k-Pk)\otimes\bar k+Pk\otimes\overline{(k-Pk)}$. This gives
$$
       \|\Pi(k\otimes\bar k)\|_2^2
            \le \|Pk\|_2^4+o(1)                               \tag{12}
$$
uniformly at fixed $D$, first taking an upper limit at fixed $L$ then letting $L$ grow. In particular the row estimate (3) holds with $D^{-2}+o(1)$ in place of the first two terms. The column version follows by inversion. This finishes the transfer. No commutation of the $P_i$ is used in the telescope.

For example, the quotient may contain an arbitrarily large direct abelian factor in addition to $P_0^m$ for a fixed finite perfect group $P_0$. It suffices that $P_0^m$ act with growing orbits on nontrivial low-degree kernel classes. The bound (2) in this example follows by the abelian step comparison followed by the bounded-factor bound in [product steps](ramsey/product-steps.md).

The same proof works with an approximation to kernel averaging by products of the $P_i$. More precisely, for each fixed $\zeta>0$ allow a separate bounded list satisfying the two conditions above and $\|P_1\cdots P_r-P_K\|_{\rm op}\le\zeta$ on $L^2(G)$ eventually. Here $P_K$ averages over $K$ and $N_i\le K$. A norm error less than one implies generation, by testing a nonconstant mean-zero function of the cosets of the generated subgroup in $K$, extended by zero. The telescope now costs at most $2\zeta$ more in the projected tensor norm, which is harmless since $\zeta$ is arbitrary.
