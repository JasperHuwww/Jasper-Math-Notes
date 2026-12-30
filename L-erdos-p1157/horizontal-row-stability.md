# All dense row masks on a selected horizontal sequence

[PROOF mod LIT, provisional hand proof.] We strengthen [horizontal restriction](horizontal-restriction.md). The only additional external input is the affine copy count from [horizontal grading §2](horizontal-grading.md). Use uniform probability norms. All assertions concern the graph, independently of the Latin square transfer.

## 1. Statement

Select the sequence in horizontal restriction §3 by inserting the maximization of the limiting **mean of each test before its energy**. Include $1,f$ first, enumerate all finite products of smaller tests and all $Tb$ for smaller tests $b$. We use real unit-bounded tree tests. The proof of (1)–(7) there is unchanged. For restrictions to a fixed direction, once (1) holds for the new test its recomputed expected mean is automatically correct, so the energy argument still applies.

Let $B$ be any one of these tests and let $P_k$ be the rank-$k$ horizontal core projection. On the chosen sequence,
$$
  \|\mathbb E_z B(r,z)-\mathbb E B\|_{L^2(r)}=o(1),                 \tag{1}
$$
and for any functions $a:V\to[-1,1]$ of mean zero,
$$
            \|P_k(aB)\|_2=o(1)\quad(k\text{ fixed}),\qquad
            \|T(aB)\|_2=o(1).                                      \tag{2}
$$
Both estimates are uniform in $a$. In particular a horizontal step to an arbitrary prescribed positive-density set of rows has the same rooted averages in mean square as an unconstrained step. Combining (1) with horizontal restriction (2) also gives the global mean in place of its row mean. No assertion is made for row masks chosen separately at each root.

## 2. Restricting inside an arbitrary row set

Let $A\subseteq V$ have density at least a fixed $\alpha>0$, varying along the sequence. We can take affine $h$-spaces $u+H$ inside $A$ for $h\to\infty$ sufficiently slowly. Each such row space carries all the central coordinates. Take a uniform left coset of $H\oplus\wedge^2H$ above this row space, by choosing a uniform central translate independently. A statement in mean square over the whole strip $(u+H)\times Z$ therefore means the same as the corresponding averaged coset statement.

We will request sufficiently generic directions for a countable list of fixed-rank families of **core** coefficients $c_\xi(r)$, of norms satisfying
$$
   \sum_\xi \|c_\xi\|_2^2=O(1),\qquad
       \max_\ell \sum_{L_\xi\supset\ell}\|c_\xi\|_2^2=o(1).         \tag{3}
$$
Here and below $\ell$ ranges over lines in $V^*$. These include the projections of every test by horizontal restriction (3). For any fixed family of rank $k$ choose directions such that
$$
     \sum_{L_\xi\cap H^\perp\ne0}\|c_\xi\|_2^2=o(1).                \tag{4}
$$
To justify the simultaneous choice, first fix $h$ and pick $h$ independent uniform random vectors (before imposing linear independence). The expected left side for their span is at most $(p^k-1)p^{-h}\sum_\xi\|c_\xi\|_2^2$, by a union bound. Its variance tends to zero at fixed $h$. Indeed the bad events for two disjoint supports are independent, and for each support the total weight of intersecting supports tends to zero by (3). A uniform affine image with these directions lies in $A$ with probability bounded below in terms of $\alpha,p,h$ by [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) applied to all shifts, as in horizontal grading §2. The chance of dependent directions is $o(1)$. Thus for any finite list we can impose the bounds by their expectations plus $1/h$ together with containment in $A$. Now increase $h$ and the list length sufficiently slowly. The variance estimate is used **before** sending $h$ to infinity. We call such choices admissible, also requiring the strip density of $f$ to tend to $\lambda_p^\infty$. The latter follows by putting only rows of density $\lambda_p^\infty+o(1)$ in $A$ first, which costs $o(1)$ by horizontal grading §2.

For a core coefficient of rank $k$, $\|c_\xi\|_\infty^2\le p^k\|c_\xi\|_2^2$. Therefore (4) also bounds discarded squared norms summed at any one row. On all remaining frequencies the step over $H$ covers the $L_\xi$ readings uniformly. A core field with such frequencies stays in the corresponding restricted core and its restricted walk agrees exactly with its ambient walk.

## 3. A supporting inequality on a strip

For a fixed test $B$ put $C=PB$, retaining the core at all ranks. Write the following bounded real function of a row:
$$
 K_B(r)=\sum_\xi p^{-k}\left(|B_\xi(r)|^2+
          2\Re(B_\xi(r)\overline{C_\xi(r)})-|C_\xi(r)|^2\right),
                  \qquad k=\operatorname{rk}\xi .
$$
Each $C_\xi$ is just conditional expectation of $B_\xi$ on its $L_\xi$ readings. Thus $\mathbb E_r K_B(r)=D(B)$, and
$$
 \sum_{k>K}p^{-k}|C_\xi(r)|^2\le
 \sum_{\xi:\ k>K}\|C_\xi\|_2^2\le1
$$
where the left sum runs over frequencies of the indicated ranks. Also $\sum_\xi|B_\xi(r)|^2\le1$. In particular $|K_B|\le4$.

Write $\langle\,\cdot\,\rangle_I$ for averaging on the strip over $I=u+H$ and $\|\cdot\|_I$ for its probability $L^2$ norm. Let $D_I(B)$ be the mean energy on the cosets above $I$, using the ambient test. On every admissible strip we claim
$$
      D_I(B)\ \ge\ \langle K_B\rangle_I+
                                   \|T_HB-TB\|_I^2-o(1).           \tag{5}
$$
In the first term of the energy, averaging the central translate removes cross terms, giving $\langle\sum_\xi p^{-k'}|B_\xi(r)|^2\rangle_I$ with $k'=\operatorname{rk}(\xi|_{\wedge^2H})\le k$. The second term is $\|T_HB\|_I^2$. At each preserved frequency ($k'=k$), $T_HC_\xi$ in central coefficient notation agrees with $(TB)_\xi$, and this restricted walk is self-adjoint on the strip with square $p^{-k}$ on $C_\xi$. Expand the second term around $(TB)_\xi$ to obtain exactly the last two terms of $K_B$ at that frequency plus the squared difference. At each dropped frequency we require a uniform bound only on the **positive** cross term in $K_B$, since the negative square may be dropped for an upper bound. The sum of the cross terms in absolute value on dropped frequencies tends to zero. At bounded ranks use (4) and the supremum estimate of §2. Above rank $K$ use Cauchy with the first weighted factor at most $p^{-K/2}$ and the second at most one. Moreover
$$
       |(TB)_\xi(r)|\le \|C_\xi\|_2
$$
by the kernel formula. At high ranks this alone would not ensure smallness of the dropped part of $TB$ on an arbitrarily thin strip. We resolve that point next.

In §2 impose one further admissibility requirement for each test. The sum of $|(TB)_\xi(r)|^2$ over dropped frequencies must be $o(1)$ on average over the strip. This is possible in the same diagonal construction. At stage $j$ consider the first $j$ tests, and discard rows where for one of them the sum of $|(TB)_\xi(r)|^2$ above rank $j$ exceeds $p^{-j/2}$. The ambient mean of each such tail is at most $p^{-j}$ by the walk norm, so at most $j p^{-j/2}$ of all rows are removed. For ranks through $j$ use (4), first choosing $h$ large in terms of $j$, then the ambient dimension sufficiently large. Thus admissible strips exist inside every prescribed dense row set. On dropped frequencies the squared norm of $T_HB$ may now be replaced by the squared norm of $T_HB-TB$ up to $o(1)$ by Cauchy and $\|T_HB\|_I\le1$. This proves (5).

## 4. Mean and energy induction

The following properties hold in test order:

* (1) holds and $\mathbb E_r|K_B(r)-D(B)|\to0$.
* On every admissible strip, $\|B[H]-B\|_I=o(1)$, $D_I(B)=D(B)+o(1)$ and $\|T_HB-TB\|_I=o(1)$. The expected recomputed mean and energy above the strip converge to their selected optima.

In the second assertion one must ensure that ambient row functions with vanishing mean deviation are typical on the strip. We may impose this for a fixed countable list of such functions by first discarding exceptional rows, with list length increasing sufficiently slowly. To avoid any circularity fix in advance all functions $\mathbb E_z B(r,z)$ and $K_B(r)$ for which convergence in mean absolute deviation from their respective means holds along the sequence. Require convergence of their mean absolute deviations on admissible strips as well. This prescription and the preceding tail prescription are compatible with any prescribed dense row set. When arguing by contradiction on a subsequence retain the prescriptions already established.

Indeed, the induction for $\|B[H]-B\|_I$ uses just the earlier properties, by contraction and multiplication. For a random independent set obtained as a uniform coset above $I$, the earlier objectives therefore have optimal expectations. Apply the selection property in horizontal restriction §3 to the next objective, the mean of $B$. If (1) failed, a positive fraction of rows would exceed the mean by a fixed positive amount on a subsequence, by boundedness. An admissible strip inside those rows contradicts the selected upper bound. This proves (1), so the strip also gives the correct expected mean. The selection property applied to the next objective gives $D_I(B)\le D(B)+o(1)$, since the recomputed test is close on the strip. If $K_B$ had nonvanishing mean deviation, choose an admissible strip in its upper tail and use (5) to contradict this energy bound. Now the strip mean of $K_B$ is $D(B)+o(1)$, so (5) supplies the remaining properties. For the first tests the same proof starts with exact recomputation of constants and the mark. This proves the induction.

## 5. Arbitrary biased rows

First, if $C=P_k B$ then
$$
                   \|P_k(aC)\|_2=o(1) .
$$
Indeed in each central frequency this projection multiplies $C_\xi$ by the conditional mean of $a$ on the $L_\xi$ readings. The squared norm is bounded by
$$
     p^k\sum_{\theta\ne0}|\widehat a(\theta)|^2
                  \sum_{\xi:L_\xi\ni\theta}\|C_\xi\|_2^2=o(1)
$$
by (3). For $k=0$ this term is zero. Write $B'=Q_kB-C$ with $Q_k$ the central rank projection. If $\|P_k(aB')\|_2$ stays positive on a subsequence, put $W=P_k(aB')$. This new core family satisfies (3) since $\|W_\xi\|_2\le\|B_\xi\|_2$ on the relevant rank. Add it to the admissibility list.

The real function
$$
     R(r)=\mathbb E_z\,B'(r,z) W(r,z)
$$
has mean zero and $\mathbb E_r a(r)R(r)=\|W\|_2^2$. It is bounded by $p^{k/2}$ by Parseval at each row. Take an admissible strip entirely in a fixed positive upper tail of $R$. By (4), frequencies with dropped rank contribute $o(1)$ to its strip average. On preserved frequencies, $W_\xi$ is in the restricted core and $T_H$ has square $p^{-k}$ there. Consequently
$$
      \langle R\rangle_I =
            p^k\Re\sum_{\xi:\ k'=k,\ \operatorname{rk}\xi=k}
            \mathbb E_{r\in I}\big((T_H B-TB)_\xi(r)
                                  \overline{(T_H W)_\xi(r)}\big)+o(1).
$$
Here $T_H(P_kB)$ equals $TB$ at these frequencies. The right side vanishes by §4 and $\|W\|_I\le p^{k/2}$. This contradiction proves the first assertion of (2). For the second, the contribution in $L^2$ of all ranks above $K$ to $T(aB)$ is at most $p^{-K/2}$, so fixed ranks suffice.

All the conclusions (1)–(2) pass to $L^2$ approximation by finite linear combinations of the tests, since conditional expectation, projection, unit-bounded multiplication and $T$ are contractions. For example one can include bounded continuous functions of a fixed list of bounded tests and fixed nonzero spectral projections of the walk applied to them.

## 6. The destination mask can depend on the source row

Here is a stronger consequence. For a test $B$ and a fixed source row $r$ define the matrix, with probability norms,
$$
  K_r(z,s)=B(s,z+r\wedge s),\qquad
  K_r^\circ(z,s)=K_r(z,s)-TB(r,z).
$$
Then
$$
     \mathbb E_r\|K_r^\circ\|_{L^2(s)\to L^2(z)}^2=o(1).             \tag{6}
$$
In particular (2) for the step allows **arbitrary masks $a(r,s)$ with zero mean at each $r$ and row $L^2$ norm at most one**. The mask still cannot depend on $z$. This includes every test in §1 and passes to $L^2$ limits as there, by the mean squared Hilbert-Schmidt norm.

To control high ranks, first note a consequence of the rank-drop term in horizontal restriction (5). For each fixed $R$,
$$
   \sup_{\eta}
       \sum_{\xi:\ \operatorname{rk}(\xi-\eta)\le R,\
                      \operatorname{rk}\xi>R}\|B_\xi\|_2^2=o(1).
                                                                     \tag{7}
$$
Indeed for a proposed centre $\eta$ take an isotropic subspace $H$ of dimension at least $m/2$ for $\eta$ by taking the radical and one vector in each symplectic pair. Each indicated frequency restricts to rank at most $R$, so pays at least $p^{-R}(1-2p^{-2})$ in that estimate. The statement includes centres of unbounded rank.

In the $z$-Fourier basis the rows of $K_r$ are
$$
                v_{\xi,r}(s)=B_\xi(s)e_p(\xi(r\wedge s)).
$$
Let $M_r$ retain just those rows with $\operatorname{rk}\xi>R$ in this basis. Then $\|M_r\|_{\rm op}^4\le\sum_{\xi,\eta}|\langle v_{\xi,r},v_{\eta,r}\rangle|^2$ over retained indices. For differences of rank at most $R$ this sum is $o(1)$ uniformly in $r$ by (7), Cauchy and Parseval. At larger differences, averaging over $r$ samples a uniform horizontal frequency in $L_{\xi-\eta}$. Thus the remaining sum has expectation at most
$$
       p^{-R}\sum_{\xi,\eta}\mathbb E_s
                 |B_\xi(s)|^2|B_\eta(s)|^2\le p^{-R}.
$$
Hence $\limsup\mathbb E_r\|M_r\|_{\rm op}^2\le p^{-R/2}$.

At ranks through $R$, for any fixed $r$ and any centred input $a$ of supremum norm at most one, the output has squared norm at most $\sum_{k\le R}\|P_k(aB)\|_2^2$. Indeed the phase on $s$ for each $\xi$ is **one** character from $L_\xi$, and every such coefficient is retained in $P_k$. By (2) this is uniformly small, including when $a$ depends on $r$. Complex tests follow by taking real and imaginary parts. For a centred unit $L^2$ input truncate at a large fixed height $D$ and recenter. The discarded part costs at most $2/D$ in $L^1$, hence also at most $2/D$ in the output $L^2$ norm before or after the Fourier projection, since the original kernel has modulus at most one. Send $D$ to infinity for fixed $R$, and then $R$ to infinity. This proves (6).

In particular, at each root row one may choose a new arbitrary test set of central coordinates. Against such a set, the degree into each destination row equals the degree averaged over destination rows in mean square over $r,s$, up to $o(1)$, by the adjoint of (6). For instance use $1_{\{TB(r,z)>\delta\}}$ or the indicator of another mark on the source row. There is no lower bound for $TB(r,z)$ itself on the independent set.

## 7. A conditional tree law

For each fixed finite rooted tree choose one bounded tree test $B_v$ per vertex. At rows $(r_v)$ and uniform central coordinate $z$ at the root, propagate along the tree by adding $r_v\wedge r_w$ on every oriented parent-child edge $vw$, obtaining central coordinates $z_v$. Let
$$
     M((r_v))=\mathbb E_z\prod_v B_v(r_v,z_v).
$$
Then for independent uniform rows,
$$
                     \operatorname{Var}_{(r_v)} M=o(1).             \tag{8}
$$
In particular this holds simultaneously for the probabilities of every specified $0,1$ pattern of the original marks by expanding complements. It implies the same asymptotic mean for any row-tuple law of uniformly bounded density, or more generally any uniformly integrable family of such densities.

Indeed remove a leaf $w$ with parent $v$. With the other rows fixed, change variables to $z_v$. The remaining product is a bounded function of $z_v$ independent of $r_w$. Thus the squared error averaged over $r_w$ from replacing the leaf factor by $(TB_w)(r_v,z_v)$ is at most $\|K_{r_v}^\circ\|_{\rm op}^2$ for the leaf test, using the adjoint of (6). Integrate over the other rows. Absorb the replacement at the parent and iterate. For the last row use (1). The resulting constant equals the mean by the recursion for independent rows. The assertion for uniformly integrable densities follows by truncation. No analogue for a general singular row law or an imposed cycle closure has been proved here.

## 8. Finite checks and scope

[Exact tests](code/check_codex_horizontal_restriction.py) at $p=3$, $m=3$ run one central mode at a time against all hyperplane directions. They cover 351 energy inequalities in horizontal restriction, 741 preserved-rank strip identities and 729 pairs in the Gram estimate. Extending the preserved-rank strip identity verbatim to dropped ranks fails in all 312 tested strips of that type. These are arithmetic checks. The selection, limiting choices of directions, and density arguments remain hand proofs.

The simultaneous choice in §1 is important. These statements have been obtained for one asymptotically maximizing sequence. They do not prove that the independent fraction vanishes. The row-set argument needs uniformity on all sufficiently large ambient dimensions for the affine copy count at each **fixed** dimension of the desired affine copy.
