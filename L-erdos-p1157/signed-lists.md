# Bounded lists for the reversed path in an odd signed table

[PROOF, provisional hand proof] The colouring obstruction in [three moves §4](three-moves.md) survives when a column computed from one path must first be corrected by a **bounded list**. The correcting map can depend on one of the two variable letters. This gives a cut bound on high pairs even on small positive-density parts of the label set. Only one odd signing is used.

## 1. Statement

Consider a partial Latin table of order $m$ with $o(m^2)$ ordinary holes and a sign array $F$ on the row-column positions. Assume negative sign product on every fully occupied nontrivial matched rectangle in this projection. Use the high graph $G$ on labels given by intercalate fraction $f\ge1-\theta_m$ between distinct labels, where $\theta_m\to0$ at any speed. Put $p_*=1/\sqrt2$. Uniformly for all label sets $A,B$,
$$
                    e_G(A,B)\le p_* |A||B|+o(m^2).               \tag{1}
$$
Here $e_G$ counts ordered edges, allowing overlap between the sets. Neither positivity of the high density nor a rate on the holes is assumed. The proof of (1) does not use any short-cycle dichotomy.

Write $P_j$ for the involution of the matching of $j$, arbitrarily completed on missing incidences. Use also its signed permutation on the disjoint union of rows and columns, assigning to each of the two ends of an actual edge the common sign $F$ there and arbitrarily assigning the same sign at both ends of a completion edge. For a word $W$ let $Wv$ denote the unsigned action and $\sigma_W(v)$ the product along its path. Every adjacent swap of high letters at a successful start preserves the endpoint and **negates** this product, by the intercalate condition. For fixed high letters and a start uniform on either part, failure costs at most $\theta_m$.

## 2. Selecting rectangles

If (1) fails, after taking a subsequence and restricting $A$ we may suppose both classes have positive limiting proportions, and every $a\in A$ has at least $p|B|$ neighbours in $B$ for some fixed $p>p_*$. This follows by averaging before the restriction. Use rectangles all four of whose labels are in $A$, in the order
$$
                 \begin{array}{c|cc}
                     &y_0&y\\\hline
                      x&a&s\\
                      x'&h&c
                    \end{array}                                  \tag{2}
$$
and let $Z$ be their probability on four independent uniform vertices. Then $Z$ is bounded below by the fourth power of the position density of $A$, hence by a positive constant for large $m$.

For $b\in B$ write $Z_b$ for the same probability with **all four** labels further in $N(b)$, and $Y_b$ with just $a,h$ further in $N(b)$. We have
$$
       \mathbb E_b Z_b\ge p^4 Z,\qquad
       \mathbb E_b Y_b\le\sqrt{Z\,\mathbb E_b Z_b}.                \tag{3}
$$
Indeed, the fourth root of the rectangle count on nonnegative kernels is convex. Expand a sum and bound a four-factor rectangle by the product of the four individual fourth roots by Cauchy first in the two rows, then in the two columns. The average incidence kernel for $A\cap N(b)$ dominates $p$ times that for $A$, giving the first estimate. For the second, condition on the two rows and apply Cauchy to the two common-column densities, then use Jensen.

Write $B_0=B\cap N(a)\cap N(h)$ and $D=B_0\cap N(c)\cap N(s)$ on (2). For any $\lambda$ strictly between $1/2$ and $p^2$, (3) implies
$$
         \mathbb E 1_{(2)} (|D|-\lambda |B_0|)\gg m .
$$
There are therefore $\Omega(m^4)$ such rectangles with
$$
                           2|D|-|B_0|\ge \kappa m                \tag{4}
$$
for some fixed $\kappa>0$. We use $x,a,h,c$ as coordinates on the rectangles. They recover $y_0,x',y$ and the closing label $s=s_{x,h}(a,c)$. Each triple of letters together with $x$ has atom at most $m^{-4}$ in the original full denominator, by the spanning tree of the rectangle. All asymptotic loss estimates below use full denominators.

## 3. Columns of the signing

Extend $F$ by zeros at holes. After deleting $o(m)$ columns from consideration as targets, the absolute normalized inner products of any two different remaining columns are uniformly $o(1)$. Indeed retain columns with $o(m)$ holes using a slow tolerance. For two such columns, link the row of each common letter in the first column to its row in the second. These arrows form a partial permutation with $m-o(m)$ arrows. The products of the two entries in the respective rows have opposite signs at the two ends of each arrow with both cross positions occupied. The missing ends cost $o(m)$ by injectivity. Sum the cancellations to get the assertion, as in [odd row sums §2](ramsey/odd-row-sums.md).

Consequently for any vector $u$ on rows with $|u|\le1$ there are only $O_\kappa(1)$ retained columns $l$ with
$$
                       |\mathbb E_r u(r) F(r,l)|\ge\kappa/2.      \tag{5}
$$
In fact, for any $k$ such columns, add them with signs chosen to make the individual correlations positive. Cauchy gives $k^2\kappa^2/4\le k+o(1)k^2$. The conclusion is uniform over the vectors.

## 4. A common set of fixed rows

On a selected rectangle put
$$
                  V=P_cP_hP_a,\qquad W=P_s V ,
                    \qquad Wx=x .
$$
Choose $b_0,b,b_1,b_2$ as independent uniform labels, with membership tests imposed subsequently. For $b_0,b\in D$ put $r_b=P_{b_0}P_b x$. Then, except for $o(m^6)$ choices of the rectangle and the first two labels,
$$
                W r_b=r_b,\qquad \sigma_W(r_b)=\sigma_W(x).       \tag{6}
$$
Move the two helpers through $W$ by eight adjacent signed interchanges. One must take account of the dependence of $s$ on the other letters. To do so start with the actual path of $W$ at $x$. Move $b$ through it one edge at a time, testing at each of the four original vertices before applying $b$. Each vertex together with its next letter has at most $m^2$ preimages among the rectangles, by specifying the corresponding position and the two other vertices. For the next helper the four test starts are the $P_b$ images of those four vertices. For fixed $b$ these are again injective in the individual vertices, with the same bound. Thus the failure probability is $o(1)$ on the full denominator. The sign of $P_{b_0}P_b$ cancels because the initial and final vertex of $W$ are identical. We may require the initial $b$ edge at $x$ to be actual, paying $o(1)$ by near-fullness. For fixed $x,b_0$, the map $b\mapsto r_b$ is then injective.

Similarly, for $b_1,b_2\in D$ we have, with the same type of error,
$$
             t=P_{b_2}P_{b_1}x,\qquad Vt=P_s t,\qquad
              l=P_s t,\qquad l'=V^{-1}t=W^{-1}l .                \tag{7}
$$
Require the two helper edges defining $t$ to be actual. Also require the steps of $V$ and $V^{-1}$ from $t$, and $P_s t$, to be actual, and $l$ retained as a target in §3. These extra exclusions are $o(1)$: with the rectangle and $b_1$ fixed and the second helper edge actual, $t$ has atoms at most $1/m$ before imposing further tests. Each letter of $V$ or $P_s$ has marginal at most $1/m$ on the original rectangles. A prefix is bijective with fixed letters, which pays for the exceptional incidences.

## 5. Comparing the two output columns

For a single letter $j$ and opposite-part vertices $r,l$ the odd signing gives, whenever the four entries are actual and the two $j$ edges are distinct,
$$
         F(P_j r,P_j l)=-\sigma_{P_j}(r)\sigma_{P_j}(l)F(r,l).
$$
Here we read $F$ symmetrically between the parts. Iterating along the four successive letters of $W^{-1}$ at $r_b,l$, using (6)–(7), gives
$$
              F(r_b,l')F(r_b,l)=\sigma_W(x)\sigma_{W^{-1}}(l).    \tag{8}
$$
The right side is independent of $b$. The equality holds apart from $o(m^8)$ records with all four helpers in $D$. To see this, fix the rectangle and $b_0,b_1$. With the actual helper edges already required, the two vertices $r_b,l$ have joint atoms at most $m^{-2}$ as $b,b_2$ vary independently before imposing the remaining tests. This persists through each prescribed prefix. The two cross positions in a single test cost $o(1)$ by the ordinary hole bound. Coincident matching edges cost $1/m$. For missing matching incidences of the tested letter average its missing degree using the original rectangle marginal, as in §4. This verifies (8) even with no rate on the total holes.

There are $\Omega(m^7)$ choices of rectangle and $b_0,b_1,b_2\in D$ by (4). Outside $o(m^7)$ exceptions these have (7) and (8) for all but $o(m)$ choices of $b\in D$. Use the following list depending on $x,h,b_0,a,l'$ **only**. Form the row set
$$
          R=\{P_{b_0}P_b x:b\in B_0,\ P_b x\text{ actual}\}.
$$
Put $u(r)=1_R(r) F(r,l')$. By injectivity, (4) and (8), the absolute sum of $u(r)F(r,l)$ is at least $2|D|-|B_0|-o(m)\ge\kappa m/2$. Thus the correct $l$ is in the list (5), which has bounded size. This step does not use the set $D$ in forming the list.

## 6. The four faces

Order every list arbitrarily in advance. For fixed $x,h,b_0,a,c,t$ the number of choices of $b_1,b_2$ giving $t$ is at most $m$ since the second step is actual. Fix $x,h,b_0$ and a single list index so that $\Omega(m^3)$ distinct triples $a,c,t$ recover the correct $l$. Denote the selected map $l'\mapsto l$ by $C_a$ where it is defined. The map may be many-to-one.

On four independent parameters $a,c,p,d$, the latter two rows, write $U_j=P_h P_j$ on rows and set
$$
   t_1=U_a^{-1}p,\quad t_2=U_c^{-1}d,\qquad
   l_1=P_c p,\quad l_2=C_a(P_a d).
$$
As in [three moves §4](three-moves.md), require all four positions $(t_i,l_j)$ to have one specified sign and be actual, the two diagonal positions to have actual label $s_{x,h}(a,c)$, and the defining steps of the displayed paths on the relevant faces to be actual. These tests are on faces: $(t_1,l_1)$ omits $d$, $(t_2,l_2)$ omits $p$, $(t_1,l_2)$ omits $c$ and $(t_2,l_1)$ omits $a$. The correction depends on $a$ and its input, so it respects both of its faces.

For the retained triples put $p=U_a t,d=U_c t$. The two rows coincide at $t$ and both columns give $l$ by (7) and the correction. Choose a sign occurring on a fixed positive fraction of the root positions. These tetrahedra are face-disjoint since either diagonal face recovers $t$ and either cross face recovers $t$ then the missing letter via the actual step. By [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) there are $\Omega(m^4)$ accepted tuples. At most $m^3$ have equal rows, by fixing $a,c,p$. Unequal rows imply unequal columns by the common actual label. This gives a matched rectangle with constant sign, a contradiction. No inversion of $C_a$ is used. This proves (1).

## 7. A hereditary intercalate bound

We deduce a quantitative bound on **every** fixed positive fraction of the label set. With the convention $f(a,a)=0$, for each fixed $\delta>0$ we have uniformly
$$
      \sup_{|U|\ge\delta m}\mathbb E_{a,c\in U}f(a,c)
            \le \frac{1+3/\sqrt2}{8}+o(1)<0.39017               \tag{9}
$$
for large $m$. In particular $4I/m^3$ obeys the same bound. This supersedes both global constants of [chord cuts §7](chord-cuts.md), using that section's common-neighbour estimate.

Work on $U$ with its own probability measure, keeping full denominators for the start row in $f$. Use [five swaps (4)](five-swaps.md), from [odd row sums §5](ramsey/odd-row-sums.md), to take a slow high threshold so that
$$
               \mathbb E ( f-1/4-3G/4)_+ =o(1).
$$
Write $h=\mathbb E G$, $w=\mathbb E f$, and take limits of these scalars along a subsequence. By [local triangles §§1–5](local-triangles.md) in the sign colouring,
$$
            \mathbb E_{a,b,c} f(a,c) G(a,b)G(c,b)=o(1).           \tag{10}
$$
Indeed the two high pairs can each miss only $\theta_m m$ interchanges, and all three letters may be restricted to $U$.

For any fixed $\epsilon>0$ approximate $G$ by its symmetric block averages on a partition of bounded size with cut error at most $\epsilon$. For completeness, whenever the error exceeds $\epsilon$, refine by the two sides of a cut witnessing that excess. This increases the squared norm of the block averages by at least $\epsilon^2$ by orthogonal projection. It stops in at most $\lceil\epsilon^{-2}\rceil$ steps. Truncate the block averages at $p_*$, losing $o(1)$ in $L^1$ by summing (1) on the boundedly many blocks. Denote the truncated kernel by $p_* K$, with $0\le K\le 1$. Put $h'=\mathbb E K=h/p_*+o(1)$ and $Z(a,c)=\mathbb E_b K(a,b)K(c,b)$. By (10),
$$
                 \mathbb E f Z=O(\epsilon)+o(1).
$$
In each replacement freeze the vertex opposite the changed edge of the triangle and integrate two bounded nonnegative unary tests against the cut error. Also $\mathbb E G Z=O(\epsilon)+o(1)$ since $G\le f/(1-\theta_m)$ pointwise. One more replacement gives $\mathbb E K Z=O(\epsilon)+o(1)$. The triangle inequality $\mathbb E K Z\ge 2(h')^2-h'$ follows by summing $K(a,b)K(c,b)\ge K(a,b)+K(c,b)-1$ against $K(a,c)$. Hence $h\le p_*/2$ in the limit as $\epsilon\downarrow0$.

For fixed $\eta,\lambda>0$, the area $u$ of $\{Z\ge\eta\}$ is at least $h'-2\lambda-\eta/\lambda$ by the degree proof of [chord cuts §7](chord-cuts.md), which applies to $[0,1]$ kernels. On this set the mean contribution in full units of $f$ is $O(\epsilon/\eta)+o(1)$. On its complement use the high-pair dichotomy above. Thus, taking the limits in $m,\epsilon,\eta,\lambda$ in that order,
$$
             w\le \tfrac14(1-h/p_*)+\tfrac34 h
                \le \tfrac18+\tfrac38p_* .
$$
This proves (9).

## 8. Why one cannot simply transfer the sign at the root

In (8) the row for the comparison is $r_b$. Substituting $t$ for $r_b$ would put the two inputs $t,l=P_s t$ on the very matching used in the first step of $W^{-1}$. On coinciding edges the single-step formula has the opposite sign. Thus moving a cross test to the reversed column by that formula alone would not give the needed root test. The independent $b$ and the list in §5 avoid that coincidence. The list argument above requires a strict majority of its reference row set and does not prove that the high graph has vanishing density.

[DATA] [Finite tests](code/check_codex_signed_lists.py) use 31 exact covers through the identity on fixed signed matrices at orders four and eight. There are 310 tests of (3), 138,128 comparisons away from coincidences and 30,208 list roots forming 11,110 collections with injective face projections. All these roots happened to have $l=l'$. Separately, on the double of the nonabelian group of order 21 in [four charts §6](four-charts.md), impose only the signs of the swaps and the four local steps for one rectangle at a time. Binary elimination checks consistency of these local requirements and derives (8) in 5,712 comparisons with $l\ne l'$. This uses no global signing of that double and asserts none. The limiting argument is a hand proof.
