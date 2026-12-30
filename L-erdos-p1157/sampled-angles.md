# Sampled angles, rectangle excess and the spectrum between scales

[PROOF, provisional hand proof for audit] The qualitative half cap and the tripartite equality model overlap Wu–Peng, as discussed in [half cap](half-cap.md). This note gives a finite one-sided bound by sampling pivots with a degree correction. It also forces energy on **both** adjacent shadows outside a prescribed grouping of labels. It does not assume either centre statistic is small.

## 1. A finite comparison

In a partial Latin square $E\subset X\times Y\times Z$ with all sizes $n$, write $F,H$ for the indicators on $XY,YZ$ and use $Z$ as the row index of $H$ here. Define
$$
 Q=\sum_{x,s,d:\ F(x,s)=F(x,d)=1} H(P_s x,d)H(P_d x,s),\qquad
             (x,s,P_s x)\in E .
$$
Thus $Q\le n^2+12N$, including repeats. For distinct $s,d$ a positive term gives a four-edge set spanning at most seven points, with at most twelve ordered choices for its first two edges. $N$ counts all such sets. It suffices to control this one orientation.

Fix any $Y_0\times Z_0$ and keep only edges in this rectangle. In §§1–3 all indicators are for this restricted system. Its $Q$ is at most the initial one. Use $h=2H-1$ on the rectangle and zero elsewhere, with inner products and squared norms always divided by $n^2$. Put
$$
 D=\frac{|E\cap(X\times Y_0\times Z_0)|-|Y_0||Z_0|/2}{n^2}.
$$
Partition $Y_0$ into $K$ nonempty groups. For $S$ of size $m$ let $p_x,q_z$ be the fractions of active labels in $S$ at $x,z$ respectively. Let $\bar h$ be the average within each group separately at each $z$, and $U=\|\bar h\|_2^2$. On vectors indexed by $S$ use the uniform inner product $\langle\, ,\,\rangle_S$. Let
$$
  A_S=\{(x,z):\exists s\in S,\ P_s x=z\},\qquad
  a_x=F(x,\cdot)-p_x,\quad b_z=h(z,\cdot)-\bar h(z,\cdot)
$$
on the group. In particular $|A_S(x,\cdot)|=mp_x$ and $|A_S(\cdot,z)|=mq_z$ by linearity. With $0<\tau\le1$ and $l>0$, retain $(S,x,z)$ with $(x,z)\in A_S$, $m\ge l$, $p_x\ge\tau$. Define
$$
     C=\frac1{n^2}\sum_{\rm retained}
                          \frac{\langle a_x,b_z\rangle_S}{p_x}.
$$
Then
$$
 \boxed{\quad C\le-D-\frac U2+\tau+\frac{Kl}n+
                             \frac{Q}{\tau l n^2}.\quad}           \tag{1}
$$

Indeed before centring the sum at $x,S$ over $s,d$ active at $x$ of $h(P_s x,d)$ is at most the corresponding contribution to $Q$. Pair the two orders and use $i+j-1\le ij$ for bits $i,j$, including the repeated order. Divide by $mp_x$. For any retained incidence, its summand before centring is
$$
        \frac{\langle F(x,\cdot), h(z,\cdot)\rangle_S}{p_x}
        =\bar h(z,s)+\frac{\langle a_x,b_z\rangle_S}{p_x}.
$$
Over all incidences the sum of the first term divided by $n^2$ is
$\sum_{S,z\in Z_0}m q_z(2q_z-1)/n^2=D+U/2$. Small groups cost at most $Kl/n$ in edge mass, and low degrees at most $\tau$. The threshold on $x$ applies to the whole ordered pair, so the two orders have the same weight. This proves (1).

## 2. Turning the correlation into a refinement

For each retained group sample $L_S=\lceil A n/m\rceil$ independent uniform pivots $x\in X$, for a constant $A>0$. Refine that group by their $F(x,\cdot)$ bits. Leave the other groups alone. Write $U'$ for the new energy and let $c=1-\exp(-A)$. Then
$$
      \mathbb E U'\ge U+c\,C^2
       \quad\text{and}\quad
      B_h\left(K+\sum_{S:\,m\ge l}L_S\right)\ge U+c\,C^2,          \tag{2}
$$
where $B_h(j)$ is the energy of the first $j$ singular values of $h/n$, padded with zeros. In both inequalities $c C^2$ can be divided by $|Y_0|/n-|E\cap(X\times Y_0\times Z_0)|/n^2$ if positive.

To see this put $r_{xz}=\langle a_x,b_z\rangle_S/\sqrt{p_x(1-p_x)}$ with zero value for a constant $a_x$. At each $z$ take the first sample joined to $z$ in $A_S$ if there is one. The probability of a hit is at least $1-\exp(-Aq_z)\ge c q_z$. Given a hit the chosen row is uniform among the $mq_z$ neighbours. Project $b_z$ on the span of all sampled centred vectors in that group. The squared norm is at least $r_{xz}^2$ on the hit, even if a different sample would work better. Multiplying by $m/n^2$ and summing yields an expected gain of at least
$$
                    \frac c{n^2}\sum_{\rm retained}r_{xz}^2 .
$$
On the other hand
$$
 C^2\le
 \left(\frac1{n^2}\sum_{\rm retained}r_{xz}^2\right)
 \left(\frac1{n^2}\sum_{\rm retained}\frac{1-p_x}{p_x}\right).
$$
The second factor is bounded by the stated denominator since a positive $p_x$ occurs $mp_x$ times and the unrestricted sum of $m(1-p_x)$ over $S,x$ equals $n|Y_0|-|E\cap(X\times Y_0\times Z_0)|$. The sampled vectors have disjoint group supports between groups and are orthogonal to the old averaging space. They lie in the new averaging space, and together with the old one span a space of dimension at most the rank budget in (2). The projection estimate proves both assertions. In particular the factor $1/p_x$ does not cost a diverging loss after squaring.

## 3. Tower height linear in the reciprocal rectangle excess

Let $0<d\le1/2$. Define
$$
    K_0=1,\quad K_{i+1}=K_i\,2^{\lceil 8K_i/d\rceil},\qquad
    T=\lceil64/d\rceil.
$$
For any rectangle of excess $D\ge d$,
$$
                          \frac Q{n^3}>\frac{d^3}{512K_T}.         \tag{3}
$$
Indeed suppose the reverse inequality holds. Start with one group, and at stage $i$ use $\tau=d/8$, $l=dn/(8K_i)$, $A=1$. The number of groups at the start is at most $K_i$. All three errors in (1) are at most $d/8$ each. Thus $-C\ge(d+U)/2$. Choose a refinement attaining at least the expected gain in (2). It has at most $K_{i+1}$ groups and
$$
                         U'\ge U+(d+U)^2/8 .
$$
Since $U\le1$, $1/(d+U)$ drops by at least $1/(8+d+U)\ge1/10$ at each step. This is impossible through $T$ steps. The extra slack in $T$ is inessential.

In particular for $v=n/(1+N/n^2)\to\infty$,
$$
      \sup_{Y_0,Z_0} D=O(1/\log^* v).                              \tag{4}
$$
Here logs in $\log^*$ are base two, ending at a value at most one. For example $M_i=64K_i/d$ satisfies $M_{i+1}\le2^{M_i}$, since $\log_2 M_i+M_i/8+1\le M_i$ for $M_i\ge128$. By (3), $v<6144 K_T/d^3\le M_T^3$, whence $\log^* v\le T+\log^* M_0+2=O(1/d)$. This is a one-sided rectangle estimate including at the full square. No lower bound on $|Y_0|,|Z_0|$ is required.


## 4. The other shadow and a simultaneous increment

Now use the whole system at half density with $N=o(n^3)$. Let
$$
     u=\|\bar f\|_2^2,\quad w=\|\bar h\|_2^2,\qquad
     f(x,s)=2F(x,s)-1.
$$
Both bars average across the same groups in $Y$. Assume $K=o(v)$, $v=n/(1+N/n^2)$. For any $j=j_n$ with $K^2=o(j)$,
$$
 \boxed{\quad B_f(j)\ge u+\max(w^2,u^2/2)-o(1),\qquad
              B_h(j)\ge w+\max(u^2,w^2/2)-o(1).\quad}             \tag{5}
$$
In particular the whole gain cannot be put into just one of the two signs.

Use $l=\epsilon n/K$ and $\tau=\epsilon$, with $0<\epsilon<1$ fixed. The $Q$ error in (1) is $o_\epsilon(1)$ and $D=o(1)$. The rank budget is $O_{\epsilon,A}(K^2)$. Sending first $n$, then $A$ to infinity, then $\epsilon$ to zero in (2), and using the denominator $1/2+o(1)$, gives $B_h(j)\ge w+w^2/2-o(1)$.

For the other sign, sample independently $L_S$ vertices of $Z$ in each group of size $\ge l$. Project $a_x$ on the resulting span of $b_z$. This time use
$$
       t_{xz}=\langle a_x,b_z\rangle_S/\|b_z\|_S
$$
with value zero at a zero denominator. At a retained $x$ the hit probability is at least $1-\exp(-A\epsilon)$, since $mp_x$ vertices are available. Conditional on the hit they are uniform. The gain for the **sign** $f$ in the same rank budget, using the old group space also, is at least
$$
        4(1-\exp(-A\epsilon))\,
                         \frac1{n^2}\sum_{\rm retained} t_{xz}^2/p_x.
$$
Here the sum includes $mp_x$ terms for each retained $S,x$. Cauchy applied to $C$ bounds its square by the final normalized sum times
$$
        \frac1{n^2}\sum_{\rm retained}\|b_z\|_S^2/p_x\le1,
$$
since $\|b_z\|_S^2=1-(2q_z-1)^2\le1$. This proves $B_f(j)\ge u+w^2-o(1)$. Interchange $X,Z$ for the remaining assertions. These iterated limits prove the stated $o(1)$ form by taking subsequences of convergent energies. They do not require a fixed error rate for a vanishing density deficit.

## 5. Spectral consequences without a prescribed partition

If $r_f,r_h=o(\log v)$, cover their leading projected vectors simultaneously with a slowly vanishing mesh as in [group scores §6](group-scores.md). Then $K=v^{o(1)}$ and (5) holds at some $j=v^{o(1)}$ with $u,w$ on the right replaced by $B_f(r_f),B_h(r_h)$. If $r_f,r_h=o(\log\log v)$ one can take $j=o(\log v)$. In the latter case the old overlay bounds at $j$ imply
$$
  L_f+L_h+L_f^2+L_h^2\le2/3+o(1),\qquad
  L_f+L_h\le\sqrt{7/3}-1+o(1),\qquad L_i=B_i(r_i).                \tag{6}
$$
This strengthens the strict conclusion of group scores (7) by a different argument. At the larger $o(\log v)$ scale, if the two heads sum to $2/3+o(1)$ then group scores gives full compression in $v^{o(1)}$ directions, stronger there than the single increment.

More generally for fixed $d\ge1$ put $\log^{(d)}$ for the $d$-fold iterated logarithm. If both ranks are $o(\log^{(d)}v)$, then
$$
              L_f+L_h\ \le\ a_d+o(1),\qquad
              a_1=2/3,\quad a_{d+1}=\sqrt{1+2a_d}-1.              \tag{7}
$$
Indeed when $d\ge2$ the next simultaneous rank can be $o(\log^{(d-1)}v)$, and (5) increases the sum $s$ by at least $s^2/2-o(1)$. This proves (7) by induction. In particular $a_d\to0$, so no positive energy can occur on a scale below every fixed iteration. The tower restriction on $v$ is substantial. These arguments do not yield a strict density gap or rule out positive energy at a general subpolynomial rank.


## 6. Masks with a bounded number of distinct rows

There is more freedom in (3). Take any mask $M\subseteq Y\times Z$ with at most $k$ distinct rows and let
$$
      D=n^{-2}\sum_{s,z} 1_M(s,z)(H(z,s)-1/2)
$$
using the original $H$. For $d\le D$ positive the same (3) holds with $K_0=k$. Indeed start with the row classes, restrict $E$ by the mask and only refine those classes. In any descendant group use just its own eligible set of $z$ in computing the sign, padded by zeros elsewhere. The two crosses of the ordered pair in (1) are eligible since the two labels have the same mask. All sums still add, and the denominator bound in (2) becomes $1-|E|_{\rm kept}/n^2$. No estimate pays $k$ separate copies of the excess.

In particular, writing $V=n^3/Q$ for $Q>0$, the following uniform form holds for some absolute $C_0$,
$$
             D>0\quad\Longrightarrow\quad
      \log^* V\le \log^* k+C_0/D.                                \tag{8}
$$
This follows as in §3 with $M_0=64k/D$ and $\log^*(64k/D)\le\log^*k+O(1/D)$, for example by bounding the product by the square of its larger factor. When $Q=0$ there is no edge. For a partition of labels into at most $k$ groups the full positive mass of its conditional excess is bounded by the supremum of $D$ in (8), by taking the mask of the cells with average above $1/2$. This works for arbitrarily chosen groups.

## 7. A quantitative symmetric shadow bound

Let $E_0$ be a linear system of $m_0$ triples on $n$ vertices with $N_0$ four-edge sets spanning at most seven points. Put $v_0=n/(1+N_0/n^2)\to\infty$. Then
$$
                      6m_0/n^2\le 1/3+O(1/\log^* v_0).            \tag{9}
$$
For the symmetric shadow $F$ of [half cap §2](half-cap.md), use all ordered pairs of a triple with its remaining vertex as pivot in the Latin square. Thus $Q=O(n^2+N_0)$ by the disjoint crossing pairs argument there. With $d_0=\mathbb E F$, $D_0=\mathbb E_x(\mathbb E_y F(x,y))^2$, $T_F=\mathbb E F(x,y)F(x,z)F(y,z)$, the same angle count gives $T_F\le D_0/4+O(1/v_0)$. Every angle with two joining pairs gives a witness with a bounded number of preimages, even when those two pairs meet.

Set $t=\log^*v_0$ and $w=1/2-F$. Approximate $w(y,z)$ by its row averages $P(y,z)$ on a partition of at most $k=2^{\lceil t^2\rceil+1}$ groups at normalized cut error at most $1/t$. Indeed while some rectangle fails, split each group by its row side. The normalized squared norm of the projection increases by at least $1/t^2$, using the rectangle indicator and orthogonality. By (8) the negative part of $P$ has normalized $L^1$ norm $O(1/t)$ since $\log^* k=o(t)$. Replace it by zero to get $P_+\in[0,1/2]$. It follows that
$$
 \begin{split}
 d_0/4-D_0+T_F
    &=\mathbb E F(x,y)w(x,z)w(y,z)\\
    &=\mathbb E F(x,y)w(x,z)P_+(y,z)+O(1/t)\ge-O(1/t).
 \end{split}
$$
In the replacement fix $x$ and use the cut estimate on two bounded factors by layer cake. For the lower bound fix $y$ and apply (4) to the nonnegative factors on $x,z$. Now $D_0\ge d_0^2$ proves (9). This argument only needs one truncated row-average matrix.

