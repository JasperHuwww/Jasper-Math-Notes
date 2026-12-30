# Ruling out identifications by three-term progressions

[PROOF, provisional hand proof for independent review] Start from [domino groups §4](domino-groups.md). This uses the doubled-row observation in [doubled rows §1](ramsey/doubled-rows.md) and reduces the four-term input there to **three** terms even if only one axis has identifications. It uses no power distortion bound. The main additional tool is a finite Ramsey argument in §2 for a different homomorphism at each point.

**Update.** [Row images](row-images.md) now removes the extra axis coverage and progression assumptions. For the intrinsic criterion it suffices to keep the prediction and both original overlapping shape tests in [domino groups §1](domino-groups.md). The earlier conditional arguments below remain valid.

## 1. Statement

Use a partial Latin table in the subcubic half regime on three parts. Suppose that after negligible losses the surviving cells have
$$
                         \alpha_x\beta_y=\gamma_z
$$
in a group $L$ of order $m=(1+o(1))n$, with $\gamma$ injective and each input map of multiplicity at most two. We assume $n-o(n)$ retained vertices per part, with degrees $n/2+o(n)$ uniformly, and $o(n^3)$ four-sets on at most seven points. Call the sets of double values on the two axes $A,B\subset L$. Then
$$
 \boxed{\quad \mathbb E_{a,h}1_A(a)1_A(ah)1_A(ah^{-1})=o(1).\quad} \tag{1}
$$
The corresponding assertion holds for $B$ with multiplication on the left. The laws include all repetitions.

Consequently, if every subset of density bounded below in the groups $L$ has the left side in (1) bounded below, the given representation is impossible. Indeed (1) then permits deletion of $o(n)$ more vertices to obtain injections. Use [group gap §1](group-gap.md) on the remaining cells. In particular this implication only needs the prediction and two overlapping shape tests (1)–(3) of [domino groups](domino-groups.md) when the reconstructed groups have the stated recurrence property. We do not assume the latter on all groups.

## 2. A finite pointed coincidence lemma

Fix $\rho>0$ and a finite group $K$. Let $D\subset L$ have density at least $\rho$ and give each $a\in D$ an arbitrary homomorphism $\phi_a:L\to K$. For independent uniform $a,r$ in $L$,
$$
 \Pr\{a,r\in D,\quad \phi_a(a)=\phi_a(r),\
                 \phi_r(a)=\phi_r(r)\}\ge c(\rho,K)>0.            \tag{2}
$$
Homomorphisms may be completely dependent on the point. In particular, if each $a$ chooses a subgroup $H_a$ of index at most $q$, then $a^{-1}r\in H_a\cap H_r$ on a positive proportion of ordered pairs. Use the permutation action on left cosets, embedded into $S_q$ by fixing any unused points.

Choose $e=|K|$, $t=e|K|$ and an integer $d$ sufficiently large in terms of these constants. With independent uniform $x,g_1,\ldots,g_d$ in $L$, put
$$
          a_I=x\prod_{i\in I}^{\longrightarrow} g_i,\qquad I\subseteq[d]
$$
in increasing order. Distinct indices $I,J$ have independent uniform values. Indeed the ratio is uniform by varying one letter in their symmetric difference, and $x$ supplies the uniform translate. With probability at least $\rho^{2^d}$ all the points lie in $D$. To see this condition on the last letter $g_d$ and apply the previous dimension with the set $D\cap Dg_d^{-1}$. Its average density is the square of the old one, so induction and Jensen suffice.

Condition just for the combinatorial argument on such a successful cube. Colour the $t$-subsets $I$ by the ordered list of $\phi_{a_I}(g_i)$ on their selected positions. Colour the $(t+1)$-subsets $J$ by the list, in order, of
$$
                     \phi_{a_{J\setminus\{j\}}}(g_j),\qquad j\in J.
$$
Finite Ramsey applied twice gives $2t$ indices homogeneous for both colourings. On this set the selected list is fixed, say $k_1,\ldots,k_t$. Also for any fixed $t$-subset the images of the unused letters under its homomorphism are constant within each gap, including the two end gaps. Indeed the second colour uses only the rank of the inserted index.

Of the $|K|+1$ ordered prefix products of lengths $0,e,2e,\ldots,t$, two coincide. Thus the selected list has a consecutive interval of length $\ell>0$ divisible by $e$ with product identity. Choose two $t$-subsets identical before and after that interval, with the first interval block entirely before the second and disjoint from it. This uses $t+\ell\le2t$ indices. Under the first homomorphism, the first block has product identity by selection and the second by the single-gap rule and Lagrange's theorem. Under the second homomorphism the roles reverse. The two products, including the common prefix, suffix and $x$, therefore agree under both maps. Union bound over the fixed number of index pairs proves (2). The ordered nature of the products avoids any need to interchange two group letters.

## 3. Signs with many almost reversing shifts

For a sign $p$ on $L$ write
$$
              q_p(h)=\Pr_{b\in L}\{p(b)=p(hb)\}.
$$
If $q_p(h)\le\epsilon$ for at least $\lambda m$ shifts, there is a subgroup $H$ of index at most $1/\lambda$ such that
$$
              q_p(k)\ge1- 2\epsilon\lceil 3/\lambda\rceil
              \quad (k\in H).                                    \tag{3}
$$
In fact let $U$ be the set of these shifts and $V=UU^{-1}$. Each element of $V$ changes the sign on at most $2\epsilon$ of the points, by the triangle inequality and translation invariance. The subgroup generated by $V$ has the asserted index since $|V|\ge |U|$. Its word diameter in $V$ is at most $\lceil3/\lambda\rceil$. Along a shortest path the translates of $V$ about every third successive vertex are disjoint, as $V$ is symmetric and contains the identity. Sum the sign error along such a path to obtain (3).

## 4. Two copies of a row

The three shadows have vanishing cut discrepancy from half. Thus except at $o(n^3)$ ordered pairs of cells at any common coordinate, exactly one of the opposite pairs is covered. This follows as at [matrix flips (1)](matrix-flips.md) in each orientation. We always use the retained table. For each $a\in A$ number the two rows by signs. Every physical column $y$ except for $o(n)$ of them has a unique incidence with one of these rows, by their degrees, injectivity of $\gamma$ and Latin uniqueness. Let $p_a(y)$ be its sign where defined. In what follows symbols are written by their images under $\gamma$.

Suppose first $|B|\gg n$, and take a uniform $a,h,b$ with $a,ah,ah^{-1}$ doubled and $b\in B$. Both physical columns over $b$ are used at each of these row values outside a negligible set of triples. The two choices of row at $a$ have opposite signs, as otherwise $ab$ repeats. If there is a column over $hb$, use a fixed representative. At $a$ its choice coincides with one of the two choices over $b$. The row flip now fails, since both opposite column-symbol pairs are present by the incidences at $(ah,b)$ and $(ah^{-1},hb)$. If a column over $h^{-1}b$ exists use the same test with $h^{-1}$. If neither exists take a physical column over $b$ and its cells above $a,ah$. The column flip fails since the two opposite row-symbol pairs require columns over $hb,h^{-1}b$ respectively. This proves (1) on this subsequence.

The exceptional costs here use full denominators. Each prescribed incidence test has at most a constant times $n$ choices per failed row-value and physical-column pair, by fixing $h$ first. The row flip determines $a$ and the two column values, hence $b,h$ up to the two conventions. The column flip determines $b,a,ah$. We can drop $h=1$ at cost $O(1/m)$.

It remains to consider $|B|=o(n)$ after extraction. Take one physical representative per available column value and now write $p_a(b)$ for its sign. Complete arbitrarily on the missing columns and exceptional pairs. This costs $o(n^2)$ sign positions. The symbol flip applied to rows over $a,r=ah$ at the positions $(a,hb),(r,b)$ gives
$$
               p_a(b)p_a(hb)=-p_r(b)p_r(hb)                     \tag{4}
$$
outside $o(m^3)$ triples with $a,r\in A$. Indeed the two products test whether the same physical row is used at the other column. Both original cells have symbol $ahb$. The two cells determine $a,r,b$ and thus $h$. Each prescribed sign position in (4) has bounded load in units of $m$, since $a,r,b$ are independent uniforms before the membership tests. Therefore
$$
     \mathbb E_{a,r} 1_A(a)1_A(r)
          |q_{p_a}(a^{-1}r)+q_{p_r}(a^{-1}r)-1|=o(1).            \tag{5}
$$
On the other hand, when both $ah,ah^{-1}$ are doubled, a common choice at $(a,b),(a,hb)$ would violate the row flip just as in the two-column argument. Thus
$$
          \mathbb E_{a,h} 1_A(a)1_A(ah)1_A(ah^{-1})q_{p_a}(h)
                              =o(1).                              \tag{6}
$$

For any fixed $\lambda>0$, set $\epsilon=1/(10\lceil 3/\lambda\rceil)$. Only $o(m)$ values $a\in A$ can have at least $\lambda m$ shifts with $q_{p_a}(h)\le\epsilon$. Otherwise apply (3) and (2) on this dense family with the common index bound $\lceil 1/\lambda\rceil$. For a positive density of pairs both terms inside (5) before subtracting one are at least $4/5$, impossible. The contribution of shifts with $q_{p_a}\le\epsilon$ to (1) is consequently at most $\lambda+o(1)$ and the rest is $o(1)$ by (6). Send $\lambda$ to zero. This completes the proof also for arbitrary sequences by subsequence extraction. Interchanging the two inputs and inverting all three group maps gives the other axis.

## 5. A family with a three-term input

As one explicit application, the conclusion of §1 rules out a contrary sequence modelled on arbitrary direct products of finite simple groups, including the cyclic factors. Here is the count argument. The only mixing result used is [Bhangale, Harsha and Roy, Theorem 1](https://arxiv.org/pdf/2109.12627#page=2), for the three-term law $(x,xg,xg^2)$ in a $D$-quasirandom group, with absolute error at most $(2/\sqrt D)^{1/4}$ for three indicators. Changing the starting point by one step gives precisely the law in (1). We use no four-term extension of that theorem.

Given a density floor $\delta>0$, choose $D$ so this error is below $(\delta/2)^3/2$. Split off the product $Q$ of the nonabelian simple factors having minimum nontrivial representation degree at least $D$. It has the same degree bound by restriction to the factors. If $Q$ is trivial use the point law. The other nonabelian factors have order bounded in terms of $D$ by [product steps §5](ramsey/product-steps.md) (the compact packing argument for a faithful unitary image). Fix all steps outside $Q$ to the identity. Averaging the fibre densities and applying the three-term estimate on fibres of density at least $\delta/2$ gives a positive count with this restriction.

To return to uniform steps use the bounded-factor schedule of [doubled rows §3](ramsey/doubled-rows.md) with three tests, or with a fourth identically one. Namely, a vanishing uniform count would still vanish after collapsing the bounded factors and then the abelian part, since the outside step commutes with the selected abelian step at each round. The number of rounds is bounded as a function of $D$, which was chosen **before** the comparison. This contradicts the preceding lower bound. On this particular family [product steps](ramsey/product-steps.md) also gives an independent and stronger positive-density square result by retaining one input representative per image. The use of (1) is as a reduction applying to any family with the three-term input, without requiring the latter square result.

## 6. Finite checks

[DATA] [Pointed row checker](code/check_codex_pointed_rows.py) passed 5,000 ordered block substitutions, 140 exact pair laws on the three-dimensional ordered cube and 6,857 translation set checks. It also checked the 16 multiplicative sign comparisons in (4) and the elementary choice alternatives with a doubled column. The tests simulate the lists after Ramsey selection. The finite Ramsey existence argument and the limiting statements are hand proofs.

## 7. A relative three-term comparison in nonsplit extensions

[PROOF, provisional hand proof] The following variant compares to a quotient even with arbitrary conjugation on the kernel. We adapt the changes of variables in [Bhangale, Harsha and Roy, proof of Theorem 1, pp. 7–8](https://arxiv.org/pdf/2109.12627#page=7). We give the details to make clear that ordinary untwisted mixing is not being invoked on a twisted fibre.

Suppose $N\lhd L$ and every nontrivial complex irreducible representation of $N$ has dimension at least $D$. Write $\overline F$ for the average over each coset of $N$. For real $F_i$ of absolute value at most one, the three-term count in $L$ differs from its count on $L/N$ with the three averaged functions by at most
$$
                              (2/D)^{1/4}.                        \tag{7}
$$
In fact the bound holds on **each** conditional experiment with fixed quotient starting point and step, with main term the product of the three conditional means.

Choose any lifts $x_0,g_0$ of these two quotient elements. The starting point and step are $x_0 u,hg_0$, with $u,h$ uniform independent in $N$. The three positions have internal coordinates $u, uh, uh\phi(h)$ after removing $x_0$ on the left and $1,g_0,g_0^2$ respectively on the right, where $\phi(h)=g_0 h g_0^{-1}$. These use fixed cosets even when there is no section respecting multiplication. In the rest of the proof work in $N$ only. Centre the last function $C$ by its own mean. The removed part gives the main term since the first two positions are independent. For a general real input the centred $C$ may have modulus as large as two. We use $\|C\|_2\le1$ by the variance formula.

With $x=uh$ set $\Theta=\mathbb E_{x,h} A(xh^{-1})B(x)C(x\phi(h))$. Write $\Delta_b C(y)=C(y)C(yb)$. Cauchy in $x$ and then $y,a$ gives
$$
\begin{aligned}
 |\Theta|^2
 &\le \mathbb E_{y,a,t}\Delta_a A(y)
                  \Delta_{\phi(t^{-1}a^{-1}t)} C(yt\phi(t)),\\
 |\Theta|^4
 &\le \mathbb E_{x,b,g,t} \Delta_b C(x)
       \Delta_{\phi(g)^{-1} b\phi(g)} C
                   (x\phi(t)^{-1}g\phi(t)\phi(g)).
\end{aligned}                                                    \tag{8}
$$
For the first line the two increments are $t,a^{-1}t$, and $y=xt^{-1}$. For the second use increments $t,tg$ in the preceding inner average, now setting $x=yt\phi(t)$ and $b=\phi(t^{-1}a^{-1}t)$. All variables displayed in each expectation are independent uniforms by these bijections.

Write $m_b=\mathbb E\Delta_b C$. The total constant contribution in (8) is at most $\mathbb E_b |m_b|^2\le 1/D$. Indeed $m_b$ is a correlation of two copies of the mean-zero function $C$ with $\|C\|_2\le1$. In each nontrivial isotypic space the squared norm over $b$ of a matrix coefficient is at most the fourth power of the vector norm divided by its representation degree, by summing the multiplicity copies before applying Schur orthogonality and the triangle inequality. Different types are orthogonal.

For a mean-zero $V$, write $T_g V(x)=\mathbb E_s V(xs^{-1}g s\phi(g))$. On each irreducible type of the right action this is multiplication by $\chi(g)/d$ followed by a unitary, by the conjugacy average. Thus
$$
                 \mathbb E_g\|T_g V\|_2^2\le D^{-2}\|V\|_2^2.
$$
The second difference index $b'=\phi(g)^{-1}b\phi(g)$ is still uniform **independently of $g$**. Applying Cauchy to the nonconstant contribution, the first norm is at most one since
$\mathbb E_b\|\Delta_b C\|_2^2=\|C\|_2^4\le1$.
The second is at most $1/D$ by averaging first over $g$ at fixed $b'$ with $V=\Delta_{b'} C-m_{b'}$. This proves (7). Only the $L^2$ bound on the centred $C$ was used, which is why the constant also works for the real functions stated above.

It follows that any sequence of extensions with kernel minimum degree tending to infinity and quotients having uniform three-term recurrence has that recurrence, regardless of splitting or action. For indicators of mean at least $\delta$ in $L$, take the quotient set where the conditional density is at least $\delta/2$, of measure at least $\delta/2$, and use (7). In particular this covers arbitrary extensions of abelian quotients by such kernels. The quotient may also be a product as in §5. For applications to the two-shape test we require only the three-term count in these modelling groups. None of these comparisons proves the corresponding four-term mixing assertion.

[DATA] [Twisted progression checker](code/check_codex_twisted_progressions.py) verified 14,464 coset substitutions, including the nonsplit quaternion extension over the Klein four group and the action of a transposition on the alternating group of degree five. There were 25 exact pairs of expanded changes of variables with 201,120 terms in the second expansions. The group-theoretic bounds in (7) are proved above and are not inferred from these tests.
