# Ambient prism and mixed overlap bounds from marked moves

[PROOF, provisional hand proof conditional on the marked move argument] Write $T$ for a partial Latin table of order $m$. Let
$$
      P=m^{-4}\sum_\omega m_\omega^2,\qquad
      \mu=m^{-3}\sum_{ij}r_{ij}c_{ij}
$$
use the **whole table**, in the conventions of [cyclic load §§1,4](cyclic-load.md). The representation count includes repetitions. The mixed overlap can use any single choice of the label part. We use [marked moves §§1–4](marked-moves.md).

* If $T$ has $o(m^4)$ grids, then $\max(P,\mu)\le7/20+o(1)$ by §5. For $\mu$ alone §6 gives $61/200+o(1)$.
* If only a mark $E\subseteq T$ has $o(m^4)$ grids, and its degrees on the label part are at least $(1/2-o(1))m$ in mean deficit, then
$$
           \max(P,\mu)\ \le\ \frac{13}{32}+o(1)                     \tag{1}
$$
For $\mu$ alone §7 gives an upper bound strictly below $0.393$. Under the one-sided cuts of §8 the two ambient thresholds improve to $7/20,61/200$, including for the strict half-gap application. The second estimate is asymptotic and does not specify a convergence rate.

In the second assertion only the mark is tested for grids. For every fixed $\xi>0$ there are positive $\epsilon,c$ such that, if either ambient statistic is at least $13/32+\xi$, every $E\subseteq T$ of size at least $(1/2-\epsilon)m^2$ has at least $cm^3$ four-sets spanning at most seven vertices at all sufficiently large orders. Indeed a contrary sequence with vanishing constants would have density tending to half and all three projected degrees close to half in mean by [half cap §§1,7](half-cap.md). Its grid count would be $o(m^4)$ by [grid crosses §§1–3](ramsey/grid-crosses.md), contradicting (1). The near-half assertion here needs the degree conclusion for a counterexample. Purely from the degree hypothesis and a fixed excess over (1) one gets $\Omega(m^4)$ grids inside $E$, thus also the fixed-colour consequences.

## 1. Keeping both steps

Let $S$ be the symmetric matrix on positions of [cyclic load (7)](cyclic-load.md). With $J$ as there, $mP=\langle S^2,J\rangle$ and $m\mu=\|S^2\|_{\rm HS}^2$. Retain in $S_0$ just the moves passing (3) of marked moves with the two arms on opposite sides of its bipartition or both in the residual class. Put $B_0=S-S_0$. With the slowly vanishing threshold of that note,
$$
     \|B_0 S\|_{\rm HS}^2=\operatorname{tr}(S B_0^2 S)
        \le \operatorname{tr}(B_0 S^3)=o(m).
$$
Indeed the omitted moves have $m S^3(q,v)=o(1)$ apart from $o(m^3)$ exceptions, and $S^3(q,v)\le1/m$. The inequality uses entrywise nonnegativity. Transpose for the other order. Hence replacing $S^2$ by $S_0^2$ costs $o(1)$ on both normalized statistics by Cauchy, using $\|J\|_{\rm HS},\|S^2\|_{\rm HS}\le\sqrt m$. Since the entries of $J,S_0^2$ are at most $1/m$, for the row sums $D_0$ of $S_0$ we obtain
$$
             \max(P,\mu)\le m^{-2}\sum_{q}D_0(q)^2+o(1).          \tag{2}
$$

For letter $b$ write $f_b(x),g_b(y)$ for the same sign of a cell $(x,y,b)$ on its two endpoints if in the bipartition, and zero on either axis elsewhere. Let $u_b(x),v_b(y)$ be the two indicators of the residual class of that letter. Put
$$
   p_b=\mathbb E f_b^2=\mathbb E g_b^2,\quad
   s_b=\mathbb E f_b=\mathbb E g_b,\quad
   t_b=\mathbb E u_b=\mathbb E v_b,\qquad p_b+t_b\le1.
$$
Define kernels on the full product by
$$
   F=\mathbb E_b f_b\otimes g_b,\qquad B=\mathbb E_b u_b\otimes v_b,\qquad
   D=\tfrac12\mathbb E_b(f_b^2\otimes g_b^2)-F/2+B .
$$
Here $D$ includes all permitted pairs of arms and $D_0\le D$. In particular
$$
  0\le D\le(1-F+B)/2,\qquad |F|+B\le1,\qquad
  \mathbb E D=\mathbb E_b[(p_b^2-s_b^2)/2+t_b^2].                \tag{3}
$$

## 2. A finite sign estimate with missing positions

Group the $m^2$ positions into $m$ sets $L_b$ of size $m$ containing the respective actual matchings, distributing the holes arbitrarily to fill the sizes. These sets need not be matchings. Write $H=\mathbb E F^2$, $s_2=\mathbb E_b s_b^2$. We first have
$$
                  H\le(\mathbb E_b p_b+s_2)/2.                  \tag{4}
$$
Indeed
$$
 \langle f_a,f_b\rangle\langle g_a,g_b\rangle
   \le \tfrac14(\langle f_a,f_b\rangle+\langle g_a,g_b\rangle)^2
   \le \tfrac14\mathbb E_{(x,y)\in L_b}(f_a(x)+g_a(y))^2.
$$
Use Cauchy on the signed part of the $b$-matching, where the two signs at the ends agree. Its normalized size is at most one. Average over $a,b$. This calculation includes the case where just one of $f_a(x),g_a(y)$ is zero.

There is also an independent finite estimate
$$
                          H\le4/9+(5/9)s_2.                     \tag{5}
$$
For each $a$, extend $f_a,g_a$ separately to $\pm1$ functions $f_a',g_a'$ by independent fair signs at zero values. Take the random test $Z=(1+f_a'\otimes g_a')/2$ with $a$ uniform. Then $\mathbb E_Z Z=(1+F)/2$. For a realized test put $s(Z,b)=\mathbb E_{L_b} Z$, let $r_b=\mathbb E_Z s(Z,b)$ and let $t'_a=\mathbb E_{b,Z\mid a}s(Z,b)=(1+s_a^2)/2$. Both means average to $t'=(1+s_2)/2$.

Let $U_{ab}=\langle f_a,f_b\rangle\langle g_a,g_b\rangle$. This is symmetric with average $H$. For every realization the product with the two $a$ functions replaced by their extensions is bounded above by $s(Z,b)^2$. In fact the absolute half-sum of the correlations is at most the proportion of $L_b$ where the two extended signs agree, by summing only on the signed part of the matching. Average over the independent extensions to get
$$
                     U_{ab}\le\mathbb E_{Z\mid a}s(Z,b)^2 .
$$
Thus $r_b$ and $t'_b$ both dominate the same column mean of $U$, using symmetry. In particular $\mathbb E|r_b-t'_b|\le2(t'-H)$. This does not require the entries of $U$ to be nonnegative.

The mean within-group variance of $(1+F)/2$ is at most $\mathbb E_{Z,b}s(Z,b)(1-s(Z,b))\le t'-H$ by Jensen. The remaining squared distance to $1/2$ is
$$
       \mathbb E_b(r_b-1/2)^2
           \le\tfrac12\mathbb E_b|r_b-1/2|
           \le t'-H+\tfrac12(t'-1/2).
$$
The sum is $H/4$, giving (5). For $E=T$ the residual classes are empty, and (2)–(3) give
$$
              \max(P,\mu)\le(1-2s_2+H)/4+o(1)
                       \le13/36-13s_2/36+o(1).
$$
This bound uses the stronger input that the arm graphs admit the bipartition through every vertex. In the case $E=T$ this follows under grid scarcity by marked moves. It also follows under the older hypotheses of [light moves](light-moves.md).

## 3. Paying for unmarked components

Suppose now that $t_b\le1/2+o(1)$ in mean positive excess. Put $t=\mathbb E_b t_b$, $v=\mathbb E_b t_b^2=\mathbb E B\le t/2+o(1)$. By (3),
$$
              \mathbb E D^2\le\mathbb E D\le 1/2-t/4+o(1).        \tag{6}
$$
Independently, expand $(1-F+B)^2$ and use $|F|\le1-B$ to obtain
$$
 \begin{split}
   4\mathbb E D^2
       &\le 1-2s_2+H+4v-\mathbb E B^2\\
       &\le 3/2-t/2-3s_2/2+4v-v^2                               \\
       &\le 3/2+3t/2-t^2/4+o(1),                                \tag{7}
 \end{split}
$$
using (4) and $p_b\le1-t_b$. The increasing upper bound from (7) meets (6) at $t=5-\sqrt{23}$. This already gives $(\sqrt{23}-3)/4+o(1)$. The following partition sharpens it.

The bounds are qualitative in the constants of the removal implications. There is no assumption here that a near-half table embeds in a host with either statistic above the required threshold. The two statistics can both be small even in full tables.

## 4. A split by residual size

For a single label let $D_b$ be its contribution to (3) before averaging. Take $G=\{b:t_b\le1/6\}$ and write $g=|G|/m$. On the other labels,
$$
     \mathbb E_{x,y} D_b\le (1-t_b)^2/2+t_b^2\le3/8
$$
up to a positive excess negligible in the full label measure. Indeed the last quadratic is convex with both endpoints $1/6,1/2$ giving $3/8$. Thus all ordered label pairs with at least one endpoint outside $G$ contribute at most $(1-g^2)3/8+o(1)$ to $\mathbb E D^2$, since $D_a D_b\le D_b$ pointwise. When $g<1/4$ use the trivial $1/2$ upper bound on the other pairs.

For $g\ge1/4$ take the averages in (3) and (4) just on $G$, denoted by subscripts $G$. Then
$$
                 H_G\le(1-t_G+s_{2,G})/(2g).
$$
Indeed in the Cauchy bound of (4), for fixed $a\in G$ extend the sum of **nonnegative** squares over $L_b$ from $b\in G$ to all $b$, at the cost of $1/g$. The other label $a$ stays restricted. Using the first line of (7) for this restricted average and dropping the favourable $-\mathbb E B_G^2$ gives
$$
     g^2\mathbb E D_G^2\le
        \frac{g^2}{4}+\frac{g}{8}
         +g\mathbb E_{b\in G} t_b(g t_b-1/8)
         +\frac{g(1-4g)}8 s_{2,G}.
$$
The last term is nonpositive. For $g\le3/4$ the preceding expectation is also nonpositive. For larger $g$ its contribution is at most $g(g/6-1/8)/6$. Consequently
$$
    \mathbb E D^2\le
       3/8+g(1-g)/8+ g(g/6-1/8)_+/6+o(1)
                        \le13/32+o(1).
$$
For the last inequality, up to $g=3/4$ maximize $g(1-g)$ at $1/2$. For $g\ge3/4$ use $g(1-g)\le3/16$ and $g(g/6-1/8)/6\le1/144$, with $3/128+1/144<1/32$. This proves (1).

## 5. Symmetric variance improvement for the entire table

In fact (5) can be replaced by
$$
                          H\le 2/5+(4/5)s_2.                     \tag{8}
$$
This avoids the random extensions. Keep the unaltered zero values and write
$$
     Z_a(x,y)=(1+f_a(x)g_a(y))/2,\qquad w_{ab}=\mathbb E_{L_b} Z_a .
$$
Let $r_b$ be its column mean and $l_a=(1+s_a^2)/2$ its row mean. Again let $U_{ab}$ be the product of the two correlations. We have
$$
            U_{ab}\le\min(w_{ab}^2,w_{ba}^2).
$$
Indeed, the absolute half-sum of correlations is bounded by the mean of $|f_a(x)+g_a(y)|/2$ on the signed part of $L_b$, normalized by the entire size of $L_b$. This is at most $w_{ab}$ since $|f+g|\le1+fg$ on the unit square. Now use symmetry. Thus
$$
 H\le \mathbb E w^2-\tfrac12\mathbb E|w_{ab}^2-w_{ba}^2|
   \le \mathbb E w^2-\tfrac12\mathbb E(w_{ab}-w_{ba})^2
   \le \mathbb E w^2-\mathbb E(r_b-l_b)^2 .
$$
The last step projects the skew difference on its row and column means, orthogonal since each is centered.

The within-group variance of $\mathbb E_a Z_a$ is at most $\mathbb E(w-w^2)$ by Jensen and $0\le Z_a\le1$. Therefore
$$
 \frac H4\le \frac{1+s_2}{2}-H+
                  \mathbb E_b[(r_b-1/2)^2-(r_b-l_b)^2]
          \le 1/2+s_2-H .
$$
Here the bracket is at most $l_b-1/2$ since $r_b\le1$ and $l_b\ge1/2$. This gives (8). When $E=T$, (2)–(3) with $B=0$ now give
$$
              \boxed{\quad\max(P,\mu)\le7/20-(3/10)s_2+o(1).\quad} \tag{9}
$$
In particular either statistic above $7/20$ by fixed slack forces $\Omega(m^4)$ grids. The sign estimates do not require a completion of the partial Latin table to a full one.

## 6. A third degree factor for the mixed overlap

For the second statistic in (2) we have the stronger bound
$$
      \mu\le\mathbb E D_0^3+o(1)\le\mathbb E D^3+o(1).             \tag{10}
$$
In fact each entry of $S_0^2$ in row $q$ is at most $D_0(q)/m$. Summing squares, the upper bound after dividing by $m$ is
$$
 m^{-2}\sum_{q,v}S_0(q,v)D_0(q)D_0(v)\le m^{-2}\sum_q D_0(q)^3.
$$
This uses symmetry and the arithmetic-geometric mean inequality. The extra factor need not apply to the different statistic involving $J$.

With $A=(1-F)/2$ use
$$
  A^3\le(1+2r)A^2-(2r+r^2)A+r^2
$$
by $(1-A)(A-r)^2\ge0$. For $E=T$ take $r=3/10$, use $\mathbb E A=(1-s_2)/2$ and $\mathbb E A^2\le7/20-3s_2/10$ by (8). This gives
$$
              \mu\le 61/200-(27/200)s_2+o(1).                   \tag{11}
$$

## 7. A marked third moment

Under the degree condition of (1) use the same split $G$ as in §4. Ordered triples with a letter outside $G$ cost at most $(3/8)(1-g^3)+o(1)$ in (10), since the three factors take values in $[0,1]$. At $g\le1/2$ use $g^3/2$ for the remaining cost, giving at most $25/64+o(1)$ overall. At $g\ge1/2$ use $D_G\le A_G+B_G/2$ and $0\le D_G,A_G\le1$, so $\mathbb E D_G^3\le\mathbb E A_G^3+3v_G/2$. Apply §6 with $r=1/8$ and the restricted estimate from §4. Since $v_G\le t_G/6$,
$$
 \mathbb E D_G^3\le
 \frac{25}{128}+\frac{5}{32g}+
      \left(\frac14-\frac5{32g}\right)t_G+
      \frac{20/g-63}{128}s_{2,G}.
$$
The last coefficient is negative. Use $0\le t_G\le1/6$ and add the other triples. Above $3/8$ the excess is at most
$$
 \begin{cases}
 (20g^2-23g^3)/128 & 1/2\le g\le5/8,\\
 (50g^2-53g^3)/384 & 5/8\le g\le1.
 \end{cases}
$$
The two maxima occur at $40/69$ and $100/159$ respectively. Thus
$$
             \mu\le 3/8+250/14283+o(1)<0.393
$$
for large enough orders, where the correction to $3/8$ is $20(40/69)^2/384$. Consequently the ambient mixed-overlap threshold in the strict half-gap assertion can already be lowered to $0.393$. No use of cyclic agreement or of a full-table embedding theorem enters this estimate.

[DATA] [Finite checker](code/check_codex_switch_mass.py) checked 266,303 records with the two predictions, 540 sign boards including 34,467 random-completion atoms, 422 splits, and 1,080 symmetric restrictions for (10). In the majorizing matrix the residual cells can have self-loops. The actual arm graphs are simple. The computation checks finite inequalities and recovery, without certifying any asymptotic transfer.

## 8. Two one-sided cuts remove the cost of residual components

Here is a stronger result in the half-density application, where the counterexample has more than just the degree hypothesis in (1). In fact fix $\lambda,\rho\in(0,1]$ with
$$
                       \lambda^{-1}+\rho^{-1}\ge3 .
$$
Let the $XZ$ and $YZ$ shadows of the **mark** dominate $1-\lambda,1-\rho$ in the one-sided cut sense. Thus on every rectangle their masses in units $m^2$ are bounded below by the indicated constant times rectangle measure, up to $o(1)$ uniformly. The choice $\lambda=\rho=2/3$ suffices. So does $\lambda=1/2,\rho=1$, which uses just one shadow.

If the mark has $o(m^4)$ grids, the ambient bounds (9) and (11) hold, with the signs of the accessible parts of the matchings. Indeed set $u(x)=\mathbb E_b u_b(x)$ and $v(y)=\mathbb E_b v_b(y)$. The residual indicators are bounded by the two **absent** marked shadows. For fixed $x$, against the test $\{b:u_b(x)=1\}$ the missing $YZ$ shadow gives
$$
        \mathbb E_y (B(x,y)-\rho u(x))_+\le o(1)
$$
uniformly, just by taking the set of positive excess in $y$. The other test gives $B\le\lambda v$ in mean positive excess. Thus $3B\le u+v$ in mean positive excess. Since $f_b^2\le1-u_b$ and $g_b^2\le1-v_b$, (3) sharpens to
$$
       2D\le1-u-v+3B-F\le1-F
                   \quad\text{in mean positive excess}.           \tag{12}
$$
This suffices for both moments, as all compared quantities are bounded. More precisely, for one-sided discrepancies $\delta_X,\delta_Y$ the error in $\mathbb E(D^j-A^j)_+$ is at most $j(\delta_X/\lambda+\delta_Y/\rho)/2$, by the same calculation for $A=(1-F)/2$. Equations (8)–(11) apply with no change in their limiting constants.

Consequently, for each fixed $\xi>0$, either
$$
               P(T)\ge7/20+\xi,\qquad
               \mu(T)\ge61/200+\xi                               \tag{13}
$$
suffices for a strict half gap with cubic supersaturation on all marks of $T$, by the same contradiction as in the introduction. For $\mu$ the cuts concern the projection used for that statistic. In (13) use [half cap §7](half-cap.md) on the putative near-half sequence. With the cut assumptions already given, the conclusion of (13) is directly $\Omega(m^4)$ grids **in the mark**. The degree-only estimates above remain useful in the absence of these cut hypotheses.
