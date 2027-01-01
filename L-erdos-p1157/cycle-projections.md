# A host test using Fourier projections on actual relative cycles

[PROOF, provisional hand proof] This test applies to a full Latin table with an arbitrary two-colouring. No comparison to an algebraic colouring model and no rank or saturation assumption are needed. It gives scales from quadratic to cubic. The Fourier order below is a harmonic number on each individual cycle, so even order one can probe arbitrarily long paths.

**Update, 2027-01-01.** [Harmonic balance](harmonic-balance.md) raises the unweighted first-harmonic threshold to $41/400$ and gives a separate cycle-constant test for fragmented permutations. The earlier estimates below remain valid.

## 1. Host parameter

Use row matchings $H_x:Y\to Z$. For ordered distinct $x,t$ let $\Pi_{xt,d}$ project on real functions on $Y$ which on each cycle of $H_t^{-1}H_x$ use only the frequencies $-d,\ldots,d$, reduced modulo that cycle length. Constants on the different cycles are independent. Write $\Pi^\circ$ for the same projection minus the single global constant projection. Use normalized counting norms and define
$$
 \Lambda_d(W)=
 \sup_{v\ne0}\ \frac{\mathbb E_{x,t} W_{xt}
       \|\Pi^\circ_{xt,d}(v_x-v_t)/2\|_2^2}
                               {\mathbb E_x\|v_x\|_2^2}.            \tag{1}
$$
Here $v_x$ are arbitrary real vectors on $Y$, and $0\le W_{xt}=W_{tx}\le1$ are optional weights on the row pairs. The diagonal contributes zero. The parameter is an ordinary top eigenvalue, lies in $[0,1/2]$, and is bounded above by $\max_x\|\mathbb E_t W_{xt}\Pi^\circ_{xt,d}\|_{\rm op}$ with the diagonal omitted, by the square triangle inequality and inversion symmetry. Use $W=1$ by default. Write $\omega=\mathbb E W$.

Let $N,Q,s_X,s_Y,\mathcal E_f$ be as in [three Gram matrices](three-gram.md), in particular $Q\le12N/n^2$. For every integer $r\ge1$,
$$
 \boxed{\quad
   \sqrt{\Lambda_{2r-2}(1)+s_X/(2n)}
       \ \ge\ \frac12-\frac{s_Y}{2n}
                     -\frac{\sqrt3}{r}(1+Q).\quad}                 \tag{2}
$$
Consequently if $1\ll r\le n$ and $\Lambda_{2r-2}(1)\le1/4-\epsilon$ for fixed $\epsilon>0$, then every colouring has $\Omega_\epsilon(n^2 r)$ unordered monochromatic four-sets using at most seven letters. Indeed $N=o(n^2r)$ on a subsequence would give $Q=o(r)$ and $s_X+s_Y=o(n)$ by (1) of that note. For fixed $r>2\sqrt3$, a fixed gap below $(1/2-\sqrt3/r)^2$ gives a quadratic bound. There is also a first-harmonic result:
$$
 N=o(n^2)\quad\Longrightarrow\quad
 \boxed{\Lambda_1(W)\ \ge\
            \frac{4-\sqrt{15}}{16}(\omega-1/2)_+-o(1).}            \tag{3}
$$
All three choices of row part are allowed, in either ordering of the other two. Thus a host-only gap at even one choice suffices.

## 2. Counting sign changes exactly

Write $D(y)=(f_{xy}-f_{ty})/2$, $\mu=\|D\|_2^2$ for a fixed pair. Around a cycle of length $L$ on $Y$, use the cyclic word of length $2L$ from [line powers §2](line-powers.md), with $x$ on the even slots, and $t$ on the preceding odd slots at the same $y$. Denote these signs by $X_j$ and write
$$
             U_j=(-1)^j X_j(1-2\,1_{X_{j-1}=X_j=X_{j+1}}).
$$
This sign changes at an adjacent step **exactly** if the two adjacent signs are equal and the two outside signs are equal. For different adjacent signs both indicators are zero. For equal signs exactly one indicator is one if the outside signs differ. This accounts for both the true and opposite double crosses, including cycles of length two on $Y$. Put $U(y)=U_{2j}$ at the corresponding column. Then $D(y)U(y)=D(y)^2$.

Let $s_{xt}$ count all changes on the doubled cycles. It is even and bounds the total number of changes of the restriction $U$ around the original cycles. Each $Y$ or $Z$ comparison of the two specified rows is used exactly once, with ordered rows. Hence, setting $s_{xx}=0$,
$$
      \mathbb E_{x,t} s_{xt}=B_Y+B_Z+Q_Y+Q_Z
          =2+2(Q_Y+Q_Z)-s_X-(s_Y+s_Z)/2\le2+2Q.                 \tag{4}
$$
On equal rows take $D=0$, $U=1$. At this point no estimate on the shapes or lengths of cycles has been used.

## 3. Smoothing on each cycle

If $L\le2r-1$ keep $U$ unchanged. Otherwise on $\mathbb Z/L$ convolve $U$ with the probability proportional to
$$
     K(h)^2,\qquad K(h)=r^{-1}\left|\sum_{j=0}^{r-1}
                                           e^{2\pi i jh/L}\right|^2 .
$$
The resulting real vector $V$ is supported in the frequency range of $\Pi_{xt,2r-2}$ and has absolute value at most one. Under uniform counting the mean of $K^2$ is $(2r^2+1)/(3r)$, while the mean of $4\sin^2(\pi h/L)K^2$ is $2/r$. Indeed Parseval gives the squared norm of the triangular coefficients $1-|a|/r$ for $|a|<r$ and then of their first difference. No frequencies there collide since $L\ge2r$. The mean circular distance of $h$ under the convolution law is at most $\sqrt3 L/(4r)$ by Cauchy and $2|\sin(\pi h/L)|\ge4\,\operatorname{dist}(h,0)/L$.

A shift by one costs two per change in unnormalized absolute difference. Sum over cycles to get
$$
            \langle D,V\rangle\ge\mu-\frac{\sqrt3}{2r}s_{xt}.
$$
By Cauchy the left side is at most $\|\Pi_{xt,2r-2}D\|_2$. The full constant mode costs $\mathbb E_{x,t}(\mathbb E_y D)^2\le s_X/(2n)$ in mean square. Finally $\mathbb E_{x,t}\mu=1/2-s_Y/(2n)$. This proves (2). For $W$ the same calculation gives
$$
 \sqrt{\omega(\Lambda_{2r-2}(W)+s_X/(2n))}
    \ \ge\ \omega/2-\tfrac12\sqrt{\mathcal E_f/n}
                         -\sqrt3(1+Q)/r,                           \tag{5}
$$
using $\mathbb E(1-2\mu)^2=\mathcal E_f/n$. Thus a gap below $\omega/4$ at positive weight also suffices at growing $r$, by the uniform fourth-moment estimate (7) of the three-Gram note.

## 4. Keeping only the first harmonic

If $s_{xt}\le2$, all original cycles have constant $U$ except possibly one with a single positive interval. On that cycle with interval fraction $a$ the squared projected norm at degree one, normalized on that cycle, is at least
$$
                    (1-2a)^2+\frac8{\pi^2}\sin^2(\pi a)
                         \quad (L\ge3)
$$
by the geometric sum and $L\sin(\pi/L)\le\pi$. For smaller cycles the projection is the identity. The displayed expression is at least $5/8$. Indeed put $y=\pi|1-2a|$. After multiplication by $\pi^2$ the expression is $y^2+4+4\cos y$. Its minimum occurs for $0\le y\le2$ by the derivative. There it is at least $8-y^2+y^4/6-y^6/180\ge8-45/26>5\pi^2/8$ by the alternating Taylor bound and completing the square.

Thus $p=\|\Pi_{xt,1}U\|_2^2\ge5/8$. Resolve $D=\mu U+E$ with $E\perp U$ and $\|E\|_2^2=\mu-\mu^2$. Testing against the unit vector in the direction $\Pi_{xt,1}U$ gives
$$
           \|\Pi_{xt,1}D\|_2\ge
             \mu\sqrt p-\sqrt{\mu-\mu^2}\sqrt{1-p}.
$$
At $N=o(n^2)$ we have $\mu=1/2+o(1)$ outside $o(n^2)$ ordered pairs by (7) of the three-Gram note. Hence the projected square at the indicated pairs is at least $(4-\sqrt{15})/16-o(1)$. By (4) at most $1/2+o(1)$ of all pairs have four or more changes. Dropping the global constant costs $o(1)$ in mean square. Testing (1) with the actual sign rows proves (3).

## 5. A long-cycle consequence

Suppose a fraction $\gamma$ of all ordered row pairs have a relative cycle longer than $(3/4+\epsilon)n$. At $N=o(n^2)$ most pairs have each directed disagreement sign on $(1/4+o(1))n$ columns, by the Gram estimate and line balance. Thus outside $o(n^2)$ exceptions each such long cycle sees both signs of $D$ and has at least two changes. Consequently
$$
                   s_X+(s_Y+s_Z)/2\le2(1-\gamma)+o(1).
$$
If $\gamma=1-o(1)$ almost every pair has exactly two changes, both on its long cycle, and (3) improves to $(4-\sqrt{15})\omega/16-o(1)$. In this case $S=o(1)$, and for this row part the Gram difference satisfies $\|L_X\|_F^2=o(n^3)$ by (3) of the three-Gram note, since the total excess above two changes is $o(n^2)$ and $|L_X|\le 2n$. If the lengths are $(1-o(1))n$ on almost every pair, the improved first-harmonic test can omit the individual cycle constants and all shorter cycles. Their total contribution to the projected $D$ energy is $o(1)$ by boundedness and the global mean bound.

These tests do not assert that every Latin square has a spectral gap. In particular with all relative cycles of length two the degree-one projections already include every nonconstant vector.

## 6. Localization of large products

Here is a separate estimate for $N=o(n^2)$, with $\rho>1/\sqrt2$ fixed. Form the bipartite graph between rows $x$ of $f$ and columns $z$ of $h$ with
$$
                       |\langle f_x,h^z\rangle|>\rho n .
$$
There are $O_\rho(n)$ edges and every $o(n)$ letters have $o(n)$ total incidence in this graph. The tolerance for this assertion is fixed, unlike a near-parallel test.

For each of the two vector families make an auxiliary graph joining distinct vectors whose corresponding **other** rows have more than $\eta n$ agreements giving true hits using the first board. More precisely on $X$ the edge test is $J_Z^X(x,t)>\eta n$ and on $Z$ it is $J_X^Z(z,w)>\eta n$. Choose $0<\eta<\rho^2-1/2$. Both graphs have $o(n)$ edges.

In any neighbourhood of the bipartite graph an independent subset in the appropriate auxiliary graph has bounded size. Split according to the sign of the large inner product. On one sign take $b$ vectors $F_i$ with inner products at least $\rho n$ against a common sign vector, and let $G_i$ be their other rows. Then
$$
  \sum_{i,j}\operatorname{dist}(F_i,F_j)\le (1-\rho^2)nb^2/2,
       \qquad
  \sum_{i,j} \#\{G_i=G_j\}\ge nb^2/2
$$
by squaring the two vector sums. Here the second count is of agreeing coordinates. For distinct indices each agreement gives a hit except for at most twice the first distance, by following the two Latin matchings as in [one-board quartets §1](one-board-quartets.md). Independence and the diagonal give $(\rho^2-1/2)nb^2\le\eta nb^2+nb$. Split signs to obtain the desired constant $C_\rho$.

Write $w_v=1+\deg_{\rm aux}(v)$. At every vertex $\sum_{u\sim v}1/w_u\le C_\rho$ in the bipartite graph. Indeed the vertices preceding all their auxiliary neighbours in a uniform ordering form an independent set and have inclusion probabilities $1/w_u$. Consequently for any letter sets $I,J$ the edge count between them is bounded by
$$
             C_\rho\sqrt{\sum_{i\in I}w_i\sum_{j\in J}w_j}
$$
by Cauchy with the two factors $\sqrt{w_i/w_j},\sqrt{w_j/w_i}$ on each edge. This proves both estimates. The argument applies after any rotation or reordering of the three parts.

## 7. A further fourth-moment gap

When $N=o(n^2)$, $S=o(1)$ and $\|L_X\|_F^2=o(n^3)$, in particular in the long-cycle regime $\gamma=1-o(1)$ of §5, one has
$$
       \boxed{\quad \max(\mathcal E_f,\mathcal E_g)
                       \le (8-\sqrt2)/(3-1/\sqrt2)+o(1).\quad}              \tag{6}
$$
These are the two boards incident with $X$.

To prove this, the graph of §6 has at most $2n+o(n)$ edges. Indeed discard rows incident to pairs with $|L_X|>\delta n$ or $J_Z^X>\delta n$, where $\delta>0$ is fixed sufficiently small depending on $\rho$. These are $o(n)$ rows, hence touch $o(n)$ edges. Two remaining neighbours of the same column with the same sign of the large product have $f$ distance at most $(1-\rho)n$. Thus they have at least $(\rho-\delta/2)n$ agreements of $g$ by the Gram difference. At least $(3\rho-2-\delta/2)n>\delta n$ give hits, impossible. Each column has at most one remaining neighbour of each sign.

Use $H_i,H,U_i$ of [three Gram matrices §§7–9](three-gram.md). Each $B_i=1+o(1)$ and $2H_i\le B_i+o(1)$ by the both-large estimate. Write $u_i^{\rm large}=u_i$ at large incidences and zero elsewhere. Put
$$
      b_i(p)=\min\big(1,\,2|2u_i^{\rm large}(p)-
                           \sum_j u_j^{\rm large}(p)|/n\big).
$$
Then, with the union of the large incidences viewed as entries, for every $i$,
$$
            U_i=\frac1n\sum_{\rm union} b_i^2+o(1),\qquad
            \frac1n\sum_{\rm union}b_i\le 2H+o(1).                \tag{7}
$$
Indeed $b_i$ differs from $|C_i|/n$ by $o(1)$ in squared sum with factor $1/n$ over the whole table by (2) of the three-Gram note, $S=o(1)$, $Q=o(1)$ and the entry cutoff. Clipping cannot increase this error. The second assertion follows by the triangle inequality directly on the large terms. For any $\rho>1/\sqrt2$, use an intermediate smaller threshold in §6 and the squared error to obtain $\#\{b_Y>\rho\}\le2n+o(n)$. Since $b^2\le\rho b+(1-\rho)1_{b>\rho}$ on $[0,1]$, it follows that
$$
              U_Y\le2\rho H+2(1-\rho)+o(1).
$$
The small Gram difference at $X$ gives $\mathcal E_f=\mathcal E_g+o(1)=U_X+o(1)\le 2H+o(1)$. The individual row bound at $Y$ from (12) of the three-Gram note gives
$$
   \mathcal E_f \le U_Y+2(B_X+B_Z)-4(H_X+H_Z)+o(1)
                 \le U_Y+6-4H+o(1).
$$
Here $2H_Y\le1+o(1)$. Combining and using $H\ge\mathcal E_f/2-o(1)$ gives
$$
           (3-\rho)\mathcal E_f\le 8-2\rho+o(1).
$$
This proves (6), namely
$$
     \limsup\max(\mathcal E_f,\mathcal E_g)
            \le\frac{8-\sqrt2}{3-1/\sqrt2}<2.873,                \tag{8}
$$
by letting $\rho$ decrease to $1/\sqrt2$. No concentration hypothesis on the comparison arrays is used.

If the hypotheses on $L_X$ and $S$ also hold with $Y$ in place of $X$, all three energies agree up to $o(1)$ and equal $U_Y+o(1)$. Now $2H\le3+o(1)$ immediately gives
$$
             \max_{F=f,g,h}\mathcal E_F\le2+1/\sqrt2+o(1).          \tag{9}
$$
In particular this holds if the long-cycle assumption with $\gamma=1-o(1)$ holds at two parts. It forces each ordinary sign rank to be at least $(1/(2+1/\sqrt2)-o(1))n$ by Cauchy. These energy bounds require few actual witnesses and the stated hypotheses on the relative cycles or Gram differences. They do not prove that the number of witnesses is large from the lengths alone.
