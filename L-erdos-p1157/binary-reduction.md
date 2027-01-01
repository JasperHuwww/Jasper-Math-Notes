# Only the elementary binary quotient can retain internal degree variation

[PROOF, provisional hand proof] The inputs in the Latin application are the relative estimates over group bases, the reflection comparison and the bounded private quotient theorem. The abstract argument in §§1–3 does not use a variance gap or require any bound on the number of irreducibles.

## 1. Weighted reflections

Let $G$ vary over finite groups. Set $G^2=\langle g^2:g\in G\rangle$ and $V=G/G^2$. The subgroup is normal and the quotient is elementary abelian of exponent dividing two, since every element is its own inverse. Put
$$
      R_i(k)=ik^{-1}i,\qquad (U_i h)(k)=h(R_i(k)).
$$
The $U_i$ are self-adjoint involutions and $U_{R_i(k)}=U_i U_k U_i$ by direct multiplication. Write $\Pi$ for averaging over cosets of $G^2$. Suppose $-1\le r\le1$ and
$$
 \begin{split}
 \mathbb E_i (1+r(i))\|U_i r-r\|_2^2&=o(1),\\
 \max_{\substack{N\triangleleft G,\ [G:N]\le b\\g\in G}}
           |\mathbb E_i r(i)1_{gN}(i)|&=o_b(1)
                          \qquad\text{for every fixed }b .       \tag{1}
 \end{split}
$$
Then
$$
                          \|r-\Pi r\|_2=o(1).                     \tag{2}
$$
We use uniform probability norms. Every function on $V$ is fixed by all $U_i$, so there is a real obstruction to improving (2) using only these tests.

## 2. Selecting one representation

On complex functions, decompose into the orthogonal coefficient spaces of irreducible unitary representations by finite group Fourier analysis. Pair each space with that of its contragredient, using the space once for self-dual representations. Each resulting block is stable under every $U_i$, since inversion interchanges the two spaces and translations preserve each. The coset projection retains exactly the one-dimensional real characters, which are unchanged by every reflection.

On the block of degree $d$ the average $A=\mathbb E_i U_i$ acts by a real scalar $a$ with $|a|\le1/d$. Indeed, setting $q=ik^{-1}$ gives the central square average $h(k)\mapsto\mathbb E_q h(q^2 k)$. Its scalar multiplied by $d$ is
$$
         \mathbb E_q\operatorname{tr}\pi(q^2)
           =\operatorname{tr}\left(\operatorname{swap}
                        \mathbb E_q\pi(q)\otimes\pi(q)\right).
$$
The invariant tensor space has dimension at most one by irreducibility, so this is $0,1$ or $-1$, with the same value for the dual. On nonreal one-dimensional characters it is zero by character orthogonality. In particular $a\le1/2$ outside the coset projection.

Suppose along a subsequence $\|r-\Pi r\|_2^2\ge\eta>0$. By orthogonality the first line of (1) is the sum of the corresponding errors of the blocks, keeping the **original weight** in each summand. Select one nonzero block outside the projection and normalize its component to a unit vector $h$ such that
$$
       \mathbb E_i(1+r(i))(1-\phi_i)=o(1),\qquad
       \phi_i=\langle h,U_i h\rangle\in[-1,1],\qquad
       \mathbb E_i\phi_i=a .                                     \tag{3}
$$
Such a choice follows by the weighted mean with weights the squared component norms. The chosen block need not have mass bounded below.

## 3. Two cases

If its dimension parameter $d$ is bounded on a subsequence, $1-\phi_i$ is a polynomial of bounded degree with bounded coefficients in the entries of $\pi(i)$ and their conjugates. To see the bounds explicitly, use the basis $\sqrt d\,\pi_{ab}$ in each coefficient space. Expand $\pi(ik^{-1}i)=\pi(i)\pi(k)^*\pi(i)$, and likewise on the dual. The coordinates of the unit vector have absolute value at most one. Taking the inner product in $k$ keeps every coefficient bounded in terms of $d$ alone. The [finite orbit test](finite-orbit-test.md) with $w=(1+r)/2$, $\lambda=1/2$ now gives $\mathbb E_i(1-\phi_i)=o(1)$, contrary to $a\le1/2$.

Otherwise take $d\to\infty$. The second line of (1) includes $\mathbb E r=o(1)$. Thus (3) and $a=o(1)$ imply $\mathbb E r(i)\phi_i=1-o(1)$. Consequently
$$
     \mathbb E r^2=1-o(1),\qquad
     \mathbb E_i\|U_i h-r(i)h\|_2^2
             =1+\mathbb E r^2-2\mathbb E r(i)\phi_i=o(1).
$$
Write $b_i=\|U_i h-r(i)h\|_2$. The involution identity gives
$$
        |r(R_i(k))-r(i)^2r(k)|\le b_{R_i(k)}+2b_i+b_k.
$$
Indeed expand $U_i U_k U_i h$ from the right, using isometry and $|r|\le1$ at every step. Since $R_i$ permutes the uniform measure, averaging over $i,k$ proves $\mathbb E_i\|U_i r-r\|_2^2=o(1)$ **without the weight**. By the scalar gap in §2 this last expression is at least $\|r-\Pi r\|_2^2$, contradicting the original lower bound $\eta$. This proves (2).

## 4. Internal degrees over a group

Consider a partial Latin table of order $mb$ aligned over the group base $G$ of order $m$ with $b$ vertices per fibre, as in [lift reflections](lift-reflections.md). Assume half density and subcubic counts in all three orientations. Base orders, fibre sizes and the operations inside the individual cells are unrestricted. Write $F$ for the physical row-column occupancy. For each actual column $y$ put
$$
             r_y(i)=\mathbb E_{x\in X_i}(2F(x,y)-1).
$$
Then
$$
                     \mathbb E_y\|r_y-\Pi r_y\|_2^2=o(1).         \tag{4}
$$
The same holds after permuting the axes with the corresponding group coordinates.

Indeed, the first condition of (1) holds in mean over columns by [lift reflections (3)](lift-reflections.md), since $|s|^2\le 2|s|$ on $[-2,2]$. That proof uses the opposite relative cut supplied for group tables by [universal adjacent §3](universal-adjacent.md). For each fixed bound in the second condition of (1), choose for each column its own maximizing normal subgroup and coset. Projection of the three base names into that quotient gives a bounded private Latin chart, exact on all entries. With common multiplier one and the indexing input the column, [private quotients (1)](private-quotients.md) gives this condition in mean as well. If (4) failed, diagonal selection would give a single column on each of a subsequence of boards with positive discrepancy yet both conditions in (1), for every fixed index bound. This contradicts (2). The projection for a permuted group table is unchanged up to relabelling since inversion and passage to the opposite group preserve the square subgroup.

In particular **bounded order of $V$ suffices for $\mathbb E_y\|r_y\|_2^2=o(1)$**, by the second condition of (1) for the finitely many cosets. This includes perfect groups and arbitrary odd-order groups. It imposes no bound on the other representations of degree two or higher.

## 5. Precise meaning of the reduction

For uniform $x,y$, any $[-1,1]$ function $D(i,y)$ of the row name and the **whole column** has the same correlation with $2F-1$, up to $o(1)$ uniformly, as its average in $i$ over the binary coset. This follows by orthogonality and Cauchy from (4). In particular the supremum of these correlations changes by $o(1)$ on replacing $G$ by $V$. This assertion allows $D$ to vary with the table. It does not give a different arbitrary multiplier on the physical rows in each column.

There is an exact equivalence for the asymptotic variance problem over all group lifts. The assertion that the above mean squared degrees tend to zero in every group lift holds if and only if it holds in every lift over elementary abelian binary groups. To see sufficiency, coarsen the fibres to the cosets of $G^2$. Their sizes remain equal, the table is still aligned and the signed degrees are precisely $\Pi r_y$. Necessity follows by inclusion. In the binary case the reflections are the identity.

The obstruction in §1 is present even with the coset tests. On $G=\mathbb F_2^{2s}$ take $r(u,v)=(-1)^{u\cdot v}$ in two blocks of length $s$. Every normalized Fourier coefficient has magnitude $2^{-s}$ by summing first over $v$. The Fourier coefficients of a coset indicator have absolute sum one, so all coset tests are small. The signed second moment is one. This is only an example for the abstract tests (1), not an incidence construction.

## 6. A single binary factor for all exact group readings

Use the minimum-degree core and the normalized group $U$ of [exact names §2](exact-names.md) for a half-dense sequence with all three counts subcubic. Work on this core of order $n$. Define $\xi(x)$ by evaluating at $x$ a basis of all normalized scalar solutions over $\mathbb F_2$,
$$
        s_p=t_q=0,\qquad s_x+t_y=u_z\quad ((x,y,z)\in T_0).
$$
The three name maps so obtained are the quotient maps to $V=U/U^2$ in linear coordinates. Indeed the solution space is the full dual of this finite vector space, by the presentation.

Let $D_y(x)$ be any $[-1,1]$ reading of the row names of **any family of exact group charts on the core**, which can be different at each physical column. This includes arbitrary joint functions even for infinite families. Then
$$
 \sup_D\left|\mathbb E_{x,y} f(x,y)
       \left(D_y(x)-\mathbb E_{x':\,\xi(x')=\xi(x)}D_y(x')\right)\right|
                       =o(1),\qquad f=2F-1 .                     \tag{5}
$$
In fact the conditional signed degrees themselves satisfy
$$
       \big\|\mathbb E(f\mid A_x,y)-\mathbb E(f\mid\xi(x),y)\big\|_2=o(1)
                                                                    \tag{6}
$$
under the physical law. Every $D_y$ factors through $A_x$ by the same presentation, so (6) implies (5).

To prove (6), make the fibres of all three universal name maps have size $b$ equal to the nearest integer to $n/|U|$, by discarding excess vertices and adding isolated vertices. Only $o(n)$ changes per part are needed by (3) there and $|U|=o(n)$. This changes only $o(n^2)$ occupied pairs including any lost to third-part deletions. The resulting order is asymptotic to $n$, and (4) applies. For clarity, for either coordinate $A_x$ or $\xi(x)$ the squared norm of the conditional expectation is the supremum of $\mathbb E(2fD-D^2)$ over bounded readings of that coordinate and $y$, $|D|\le1$. These suprema change by $o(1)$ in the edit since the alphabets can be extended by zero. Their difference is the squared norm in (6) by nestedness. The same proof applies to the single repaired group $L$ in [saturated names](saturated-names.md) after the stated incidence edits.

Thus any nonvanishing correlation in (5) before subtracting the binary conditional mean requires unbounded binary dimension along the witnessing sequence. The surviving binary degree functions still obey
$$
       \mathbb E_y\max_{\chi\in\widehat V}
            |\mathbb E_x f(x,y)\chi(\xi(x))|=o(1)
$$
by the private two-name test, including the trivial character. If all the charts take values in odd-order groups, their joint image is itself of odd order. Indeed it is finite as an image of $U$, and a finite sublist already separates its elements. In this case the joint readings average to constants along the cosets of $U^2$ under uniform measure on $U$, because $U^2$ maps onto the whole joint image. The physical conditional averages therefore differ from those constants by $o(1)$ in mean by total variation. All such correlations vanish by (5) and the global degree bound. These conclusions also apply to restrictions of exact charts from the original table to its core. They do not allow unrelated small exceptional entry sets in each individual chart.

## 7. A boundary example for the weighted reflection argument

Mean zero cannot simply replace the second line of (1). In the dihedral group $D_8=\langle a,b\mid a^4=b^2=1,\ bab=a^{-1}\rangle$ set
$$
      r(a^k)=2\,1_{k=3}-1,\qquad r(a^k b)=1_{k\ \mathrm{odd}}
                              \quad(0\le k<4).
$$
The mean is zero. Every reflection centre $a^j b$ fixes the rotations under $R_{a^j b}$ and preserves the parity of the reflection indices. The only other centre of positive weight is $a^3$, which maps $a^k$ to $a^{6-k}$ and fixes all reflections. Hence the weighted discrepancy is zero. Yet the square subgroup is $\{1,a^2\}$, and on the coset $\{a,a^3\}$ the values are opposite. The squared residual is $1/4$. Pullback along a direct product with any increasing group preserves this obstruction. The example is at the level of (1) only.

[Finite checks](code/check_codex_binary_reduction.py) include the reflection identities, the full spectral inequality on the tested vectors, a squared polynomial form of the braid estimate and the flat Walsh example. These checks do not prove the asymptotic lemmas.
