# Classification of the independent-label fourth power on group tables

[PROOF, provisional hand proof] The following uses only finite group representation theory, elementary subgroups and box estimates. In particular we include the bounded-index reduction for finite unitary images. The condition differs from the analogous one for common labels in [trilinear compactness §7](trilinear-compactness.md).

## 1. Statement

Let $G_n$ be finite groups of order $n\to\infty$ and $T_n$ arbitrary restrictions of their multiplication tables of size at least $\delta n^2$, with $\delta>0$ fixed. For a pivot let $M_s$ send the matched rows at label $s$ to their matched columns. Put
$$
 L_0(f)=\mathbb E_{s,t}\ b\big(f(x,y)f(M_t^{-1}y,M_s x)\big),
$$
with independent uniform labels, zero on undefined moves, and $b$ the fourth box power of a real function on the full grid as in [one-step signs](one-step-signs.md). The following are equivalent.

1. For one pivot, $L_0(f)=o(1)$ for every uniformly bounded real sequence with $b(f)\to0$, including on subsequences.
2. The same holds for all pivots.
3. For each fixed $j$, the orders $|H/[H,H]|$ for $H\le G_n$ with $[G_n:H]\le j$ are bounded independently of $n$.

One may test just balanced signs, by [one-step signs (3)](one-step-signs.md). We call condition 3 the uniform bounded-index abelianization condition. For the upper implication we can use the full table, since a restriction cuts each moved product down to a rectangle, which only decreases its box fourth power. Any permutation of the roles gives a multiplication table after relabellings. Use $xy s^{-1}=1$, cyclic permutations and inversion in reverse order.

## 2. Bounded-dimensional images and four homomorphisms

Assume condition 3. For each $D$ there is $M=M(D)$ bounding the order of the image of **each** complex irreducible representation of degree at most $D$. There need not be a bound on the number of images or kernels.

Here are details. In any finite $P\le U(d)$, $d\le D$, let $V$ be the elements at operator distance less than $\alpha=1/(4D)$ from the identity. Then $\langle V\rangle$ has bounded index by packing the compact unitary group at separation $\alpha$. It is abelian. Induct over the distinct distances of $u\in V$ from the identity to prove that each commutes with every $v\in V$. For nonidentity $u$ the commutator has distance at most $2\|u-I\|\|v-I\|<\|u-I\|$ and hence centralizes $\langle V\rangle$ by induction. On each irreducible summand of that subgroup in the given unitary space the commutator is scalar with determinant one. A nontrivial root of unity of order at most $D$ is at distance greater than $\alpha$ from one. Thus the commutator is trivial, as required. Pull back this abelian subgroup under the representation. Its image has order bounded by condition 3. This proves the claim uniformly over the finitely many dimensions.

We need the following finite fact. For any probability distribution of homomorphisms $\pi:G_n\to P_\pi$ with image orders at most $M$, and any fixed $\epsilon>0$, there is a normal $H\triangleleft G_n$ of bounded index (depending on $M,\epsilon$ and the function in condition 3) such that

* every $\pi(H)$ is perfect, possibly trivial,
* with probability at least $1-\epsilon$ two independent draws $\pi,\rho$ satisfy
$$
              (\pi,\rho)(H)=\pi(H)\times\rho(H).                 \tag{1}
$$

To start, replace the current normal subgroup $B$ by $[B,B]$ successively at most $M$ times, starting at $G_n$. Each index is bounded by condition 3 with the preceding index bound. Every image descends through its derived series, hence becomes perfect and stays perfect. This operation is available after every later restriction.

If the pair failure probability exceeds $\epsilon$, fix a first draw $\pi_0$ with conditional failure probability greater than $\epsilon$. Replace $B$ by $B\cap\ker\pi_0$, normal of relative index at most $M$. For every failing partner its image has strictly decreased in order. Indeed if $\rho(B\cap\ker\pi_0)=\rho(B)$ one can correct the second coordinate arbitrarily without changing the first. Restore perfect images by the preceding operation. At each such round the expected image order decreases by at least $\epsilon$ and no image increases. Fewer than $1+M/\epsilon$ rounds suffice. This proves the finite fact.

For **four pairwise independent** draws with that marginal law, (1) holds between the first and all three others except at cost $3\epsilon$. On this good event
$$
      \pi_1(H\cap\ker\pi_2\cap\ker\pi_3\cap\ker\pi_4)=\pi_1(H).
                                                                    \tag{2}
$$
In fact each $B_j=H\cap\ker\pi_j$ for $j>1$ has full first image. The group $[[B_2,B_3],B_4]$ lies in their intersection by normality, and maps onto the perfect group $\pi_1(H)$. Pairwise independence here is probabilistic. Joint independence of the four draws is unnecessary.

## 3. A coefficient test indexed by a row difference

Work on the full table. For each $a\in G_n$ choose an irreducible $\pi_a$ of degree at most fixed $D$. Let $\phi_a$ be a normalized matrix coefficient $\sqrt{d_{\pi_a}}(\pi_a)_{ij}$ with the indices chosen arbitrarily. For any real $|f|\le1$ with $b(f)\to0$ we have, uniformly over all choices,
$$
        \mathbb E_{x,x'}\left|\mathbb E_y
              f(x,y)f(x',y)\overline{\phi_{x^{-1}x'}(y)}\right|
                                              \longrightarrow0.   \tag{3}
$$

Use §2 with the image distribution of $\pi_a$ at uniform $a$, and fix $\epsilon$ before taking the limit in $n$. On differences for which $\pi_a(H)=1$, all these unit vectors are in the space of functions on $G_n/H$, of bounded dimension. For any fixed unit vector $\phi$ on this quotient its supremum is at most $\sqrt{[G_n:H]}$, and
$$
 \mathbb E_{x,x'}|\mathbb E_y f(x,y)f(x',y)\overline{\phi(y)}|^2
               \le \|\phi\|_\infty^2 b(f).
$$
Expand first in $y,y'$ to see the estimate. Bound the maximum by the norm of the projection of $f(x,\cdot)f(x',\cdot)$ on that space and sum over a bounded orthonormal basis. This contribution tends to zero.

On all other differences let $K_y(x,x')=w(x,x')\overline{\phi_{x^{-1}x'}(y)}$ where $|w|\le1$ chooses the phase for the absolute value. Set $K_y=0$ on the differences already treated. For fixed $y$ apply the bipartite box bound to $K_y$ against $f(\cdot,y)$ on both sides. By Jensen the fourth power of the contribution is bounded by
$$
 \mathbb E_{x_1,x_2,x'_1,x'_2}\mathbb E_y
      K_y(x_1,x'_1)\overline{K_y(x_1,x'_2)K_y(x_2,x'_1)}
                           K_y(x_2,x'_2).
$$
The four differences $x_i^{-1}x'_j$ are pairwise independent uniform group elements, even on adjacent edges of the rectangle. On the good event of (2) the inner mean is zero. When the first coefficient is used its representation is nontrivial on $H$. Its restriction to $H$ has no fixed vectors, by irreducibility on $G_n$ and normality of $H$. Average $y$ by right multiplication by a uniform element of the intersection in (2). The other three coefficients are unchanged and the first averages to zero. The exceptional contribution is bounded by $3D^2\epsilon$ since each coefficient is bounded by $\sqrt D$. Taking $n$ to infinity and then $\epsilon$ to zero proves (3). This explains why conditioning only on a difference matters. Arbitrary coefficients indexed by the two rows separately do not have these independence properties.

## 4. Sufficiency

Set
$$
 h(x,x',y,y')=f(x,y)f(x',y)f(x,y')f(x',y'),\quad
 R(a,b)=\mathbb E_{x,y} h(x,xa,y,by).
$$
Under independent labels the output first row $t y^{-1}$ and first column $x^{-1}s$ are independent uniform, conditional on the original rectangle. If the original relative coordinates are $a=x^{-1}x'$ and $b=y'y^{-1}$, the two new relative coordinates are $b^{-1},a^{-1}$. Consequently
$$
                L_0(f)=\mathbb E_{a,b} R(a,b)R(b^{-1},a^{-1})
                         \le\mathbb E_{a,b}|R(a,b)|^2.            \tag{4}
$$
This identity uses ordered samples with replacement.

For fixed $a$, put $g_{x,a}(y)=f(x,y)f(xa,y)$ and
$$
 p_\pi(a)=\mathbb E_x\|\operatorname{proj}_{\pi}g_{x,a}\|_2^2
$$
where the projection is onto the matrix coefficients of $\pi$. The sum over irreducibles is at most one. Since $R(a,b)$ is the $x$-mean of the correlations of $g_{x,a}$ with its left translates,
$$
        \mathbb E_b |R(a,b)|^2
       \le \sum_\pi\frac{p_\pi(a)^2}{d_\pi}
       \le \frac1D+\max_{d_\pi\le D} p_\pi(a).                    \tag{5}
$$
Indeed on the coefficient space of $\pi$, translation acts on one matrix index, unitarily. Writing the correlation as a trace against $\pi(b)$ or $\pi(b)^*$, its coefficient matrix is a sum of outer squares indexed by the second index, with trace the squared projection norm. Averaging over $x$ preserves positive semidefiniteness. The Hilbert–Schmidt norm is at most its trace $p_\pi(a)$. Schur orthogonality gives (5) with the same convention for every representation.

Choose a maximizing $\pi_a$ in (5). Some normalized coefficient has mean squared correlation at least $p_{\pi_a}(a)/D^2$ over $x$ at this $a$. The absolute correlation is bounded by one, so (3) shows that the mean of this maximum tends to zero. Let $D$ grow after $n$. This proves sufficiency, including restrictions.

## 5. Necessity even for arbitrary positive-density restrictions

Suppose condition 3 fails. Pass to subgroups $H\le G_n$ of bounded index $j$ and abelianizations $B$ of order tending to infinity. Partition rows into cosets $aH$ and columns into $Hb$. Some rectangle $aH\times Hb$ has at least $\delta |H|^2$ actual cells of the restriction. Their products are in $aHb$. In the local coordinates $x=au,y=vb,s=awb$ the operation is $uv=w$ on $H$. This argument works in each orientation.

Choose a nondegenerate symmetric bicharacter $\chi$ on $B$, for instance the product of the usual pairings on finite cyclic summands. Write $\bar u$ for the image of $u$ in the additive group $B$. Use the unit-bounded complex function
$$
               F(au,vb)=\chi(\bar u,\bar v)
$$
on the entire rectangle, zero elsewhere. Its box fourth power with conjugations is $j^{-4}/|B|$ by orthogonality. Both real and imaginary parts have at most this fourth power by the Schatten norm triangle inequality.

For $s,t\in aHb$ write their local parameters as $w_s,w_t$. On the product of the actual local row domain of $s$ and column image of $t$, the ratio
$$
 \chi(\bar u,\bar v)\,
   \overline{\chi(\bar w_t-\bar v,\bar w_s-\bar u)}
$$
is a product of two unit phases in $u$ and $v$, by symmetry and bilinearity. Elsewhere the product $F\overline{F_{s,t}}$ vanishes for this pair of labels. If $d_s$ denotes the local retained degree normalized by $|H|$, the box fourth power for this product is $j^{-4}d_s^2d_t^2$. Thus
$$
                   \mathbb E_{s,t} b(F\overline{F_{s,t}})
                           \ge j^{-6}\delta^4.                   \tag{6}
$$
The expectation is over all global labels. We used only nonnegativity on the rest.

For real functions write $L_0(f,g)=\mathbb E_{s,t}b(f g_{s,t})$. By splitting both factors in (6) into real and imaginary parts and applying the box triangle inequality followed by Minkowski, at least one such pair of parts has $L_0(f,g)\ge j^{-6}\delta^4/4^4$. Convert to one test by [one-step signs (7)](one-step-signs.md) with independent labels in place of common labels. Explicitly for independent uniform row and column signs $r_x,c_y$, let $z=(f+r_x c_y g)/2$. The box norm of $z$ is at most the larger of those of $f,g$. In the expansion of $2^8\mathbb E L_0(z)$ only the full or empty choice on each rectangle survives, except for coincidences of row or column vertices between or inside rectangles, of probability $O(1/n)$. Hence the result is $L_0(f)+L_0(g)+2L_0(f,g)+O(1/n)$ by symmetry. A realization violates condition 1. This proves necessity.

## 6. Distinctions and applications

For a fixed finite nontrivial perfect group $P$, the groups $P^k$ satisfy condition 3. A subgroup of index at most $j$ has a coset action of degree at most $j$. Nontrivial images of the individual factors are commuting perfect subgroups in $S_j$. There are at most a bounded number, since each additional such subgroup increases the generated group strictly (if contained already it would be abelian). All other factors lie in the subgroup and are perfect. Thus its abelianization has order bounded in terms of $P,j$. For these same powers the number of bounded-dimensional irreducibles diverges by the separate projections. Hence (H) fails on every dense restriction by [trilinear compactness §7](trilinear-compactness.md), while condition 1 here holds, even on the full table.

For distinction in the other direction of the hierarchy, on arbitrary abelian groups of growing order condition 3 fails already at index one. Bounded abelianization of $G_n$ alone would not suffice. For example let the group be a cyclic group of growing odd order extended by inversion of order two. Its abelianization has order two and its index-two cyclic subgroup witnesses failure.

The test here concerns independent labels. It does not force the common-label test or give a counterexample to supersaturation when it fails. See [independent crosses](independent-crosses.md) for a positive counting consequence.

[DATA] [Local finite checks](code/check_codex_independent_labels.py) include 24 group relative-coordinate expansions, an elementary perfectness check on $A_5$ and 24 coordinate choices on its cube. These test special identities and bounds only.
