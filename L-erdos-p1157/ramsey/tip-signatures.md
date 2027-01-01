# Local singular values forced by crossed tip lists at length seven

[PROOF, provisional, priority independent review] We apply [signature slices](signature-slices.md) and [word transport](word-transport.md) to the two different keys of [tip seven](../tip-seven.md). The common tip is kept throughout. This gives a sufficient condition for **all three owners** at binary length seven.

## 1. Setting

Take partial Latin tables $T$ on three $n$-sets, density tending to $1/2$ and $N=o(n^3)$ unordered four-entry sets on at most seven physical vertices. We use the three cut conclusions at half from [half cap §1](../half-cap.md). Write $w$ for the largest mean absolute normalized degree error from half, so $w=o(1)$. Write $F,G,H$ for the $XY,XZ,YZ$ shadows and $f,g,h$ for their signs.

Let $m(i,b,v)$ count genuine loose triangles with tips $i,b,v$ in those parts, in the unambiguous three roles of [tip replacements §1](../tip-replacements.md). We take the version without coincidences. It differs from the all-page count only on at most $n^2$ individual pages. Write $M_X$ for the matrix of multiplicities indexed by $i$ and $(b,v)$, $r_X=\|M_X M_X^\top/n^3\|_F^2$, likewise for the other parts, and $D=n^{-3}\sum m^2$. Thus $r_X\le K$ by [prism pages (2)](prism-pages.md) and entrywise comparison. We have $r_X\le D\le\sqrt{n r_X}$ by substochasticity and Cauchy. Define $B_Y,B_Z$ to be the unconditioned one-shift costs at the two-tip keys on those parts, using the genuine triangle pages, e.g.
$$
   B_Z=\mathbb E_{i,b} S_Z(\lambda_{ib}),\qquad
   \lambda_{ib}(v)=m(i,b,v)/n .
$$
Each law has mass at most one by the fixed-pair count. Let $J_X$ be the mass in units $n^5$ of the ordered pattern
$$
     (x,b,c)\in T,\qquad
     \text{triangles at tips }(i,b,v),(i,u,c),
                 \qquad F(x,u)G(x,v)H(u,v)=1 .                     \tag{1}
$$
This includes all choices of the two triangles. We impose no further restrictions on coincidences yet.

For each $i$ put $B_i^\circ=\{b:F(i,b)=0\}$, $C_i^\circ=\{c:G(i,c)=0\}$ and let
$$
     K_i(u,c)=4m(i,u,c)/n
$$
on the entire $Y\times Z$ board, with ordinary Euclidean singular values. The name $K_i$ is local to this note. We prove the following dichotomy.

* If $B_Y+B_Z+J_X=o(1)$, then for every fixed $\epsilon\in(0,1/4)$, for at least $(1-\epsilon)n$ indices $i$, the matrix $K_i$ has at least
$$
          \exp\left(\frac{c_\epsilon}{B_Z+w+J_X+\sqrt{B_Y+w}
                                           +\sqrt{B_Z+w}}\right)   \tag{2}
$$
singular values above $1/\sqrt2-\epsilon$. The same lower bound applies to each of the other orientations under its corresponding hypotheses. Section 5 gives a version using the measured sign error and the actual $B_Z+w$ without the square root on that term.
* Consequently if on some positive fraction of $i$ the number above a fixed threshold strictly below $1/\sqrt2$ is bounded, then $B_Y+B_Z+J_X$ is bounded below. If also $r_X=o(n)$, one of these three tests supplies $\gg n^3/r$ distinct originally missing targets with three actual owners, each with $\gg n^2$ injective ordered binary certificates of length seven. Here $r$ is $r_Y,r_Z$ or $r_X$ according to the test. A single deletion of at most $\epsilon n^2$ entries can give **minimum binary cost exactly seven** and **infinite integral and word costs** at that scale, preserving all three owners. A linear-sized vertex-disjoint family of their six-point loose triangles can be kept.

These conclusions are conditional. We have no general upper bound excluding (2). In the proof we derive the stronger measured exponent first.

## 2. The crossed sign law

The line masses satisfy
$$
   \sum_v m(i,b,v)/n=\tfrac14(1-F(i,b))+o_{L^1}(1)                 \tag{3}
$$
and its rotations. For example, at fixed $i,b$, a triangle gives distinct internal data determined by a common $Z$ neighbour of $i,b$. Thus the left side is at most the normalized codegree, which is $1/4+o_{L^1}(1)$ by the shadow cut bound. If $F(i,b)=1$ a pair of tips is covered and this charges a four-set, with at most a fixed number of descriptions per four-set. Finally the total triangle mass is $1/8+o(1)$ by counting shadow triangles and removing actual entries. This proves (3). In particular $K_i$ has row and column sums at most four, with mean absolute deviations from $1_{B_i^\circ},1_{C_i^\circ}$ tending to zero, averaged over $i$.

Let $\Lambda$ denote the unnormalized measure in (1) before imposing the last three tests. Use uniform $i,b,c$, retain $H(b,c)=1$ with $x$ its owner, and draw $u,v$ independently under $m(i,u,c)/n,m(i,b,v)/n$ given those data. Then
$$
       \Lambda(1)=1/128+o(1),\qquad
       \theta:=\Lambda\{f(x,u)g(x,v)h(u,v)=1\}
              \le4J_X+O(\sqrt{B_Y+w}+\sqrt{B_Z+w}).               \tag{4}
$$
For the mass, (3) gives to leading order $1/16$ times the density of $H(b,c)(1-F(i,b))(1-G(i,c))$, which tends to $1/8$ by cut convergence.

Every linear and quadratic signed term in the expansion of the three tests costs $O(\sqrt{B_Y+w}+\sqrt{B_Z+w})$. Indeed under a raw key law, the mean square of its signed degree against a uniform input is $O(B_Y+w)$ or $O(B_Z+w)$ by [letter pin (3)](../letter-pin.md) and the raw marginal. For $f$ alone, or in $fg$, integrate $u$ first. At fixed $i,c$ the actual owner $x$ as $b$ varies has marginal dominated by uniform. The corresponding argument handles $g$. For $h$ alone, or in $fh$, integrate $v$ first. At fixed $i,b$ drop the center restriction after taking absolute values. Averaging $u$ over uniform $c$ gives marginal dominated by uniform by the bound on each line. For $gh$ reverse $u,v$. These are all the lower terms. Now $8J_X$ is their sum plus $2\theta$, giving (4).

If $B_Y+B_Z=o(1)$, the three pair bits thus have asymptotically uniform pair marginals under $\Lambda/\Lambda(1)$. If also $J_X=o(1)$ their law tends to the uniform law on $000,011,101,110$. This describes the two-owner obstruction to the three-owner conclusion. It does not impose a parity condition away from the actual center.

## 3. A conditional operator at a fixed pair of tips

For fixed $i,b$ define the set
$$
             L_{ib}=\{c\in C_i^\circ:H(b,c)=1\}.
$$
For all but $o(n^2)$ choices of $i,b$ its size is $(1/4+o(1))n$, by the cut of $H$ tested on the fixed $C_i^\circ$ and degree convergence. The following two estimates hold in the mean over $i,b$:
$$
 \begin{split}
   n^{-1}\sum_{c\in L_{ib}}\left|\sum_u K_i(u,c)-1\right|&=o(1),\\
   n^{-1}\sum_u\left|\sum_{c\in L_{ib}}K_i(u,c)
                          -\tfrac12 1_{B_i^\circ}(u)\right|&=o(1).
 \end{split}                                                       \tag{5}
$$
For the first use (3). For the second, removing columns outside $C_i^\circ$ costs $o(1)$ by (3). The remaining error beyond half the row sum is bounded by the signed degree of the $Z$ law at $i,u$ against uniform $b$, which costs $O(\sqrt{B_Z+w})$ in mean absolute value. Apply (3) on rows. The estimated row sums concern the **same columns** $L_{ib}$ on the entire input set.

Restrict to pairs $i,b$ with $\sum_v\lambda_{ib}(v)\ge1/8$. By (3) these include almost all $b\in B_i^\circ$ except on average $o(n)$ letters. On retained pairs take $p_{ib}$ proportional to $\lambda_{ib}$. Independently sample $k$ letters $v_1,\ldots,v_k$ from $p_{ib}$. On rows $u$ label by the sign vector $(h(u,v_j))_j$ modulo global negation. On columns $c\in L_{ib}$ with actual center $x$ over $b,c$, label by $(g(x,v_j))_j$ modulo global negation. Under the original pair average with the restriction indicator, the expected mass
$$
 n^{-1}\sum_{c\in L_{ib},u} K_i(u,c)
                 1_{\{\text{row and column labels differ}\}}
                         \ \le\ 32 k\theta .                       \tag{6}
$$
Indeed when the parity in (4) is negative for every sampled $v_j$, the vectors differ by the single sign $-f(x,u)$. The factor 32 accounts for $K_i$ and for normalizing the sampled law. No test uses an independent replacement for the shared tip $i$.

## 4. A quantitative supply of small cells

For the uniform row input $u$, let $\pi$ be the distribution of its label at a fixed realization of the sampled letters. We need most of the **mass**, rather than most labels by number, on small cells. Put $a=B_Z+w$. In the restricted pair average the mean of $E(p_{ib})$ in [letter pin §1](../letter-pin.md) is $O(a)$, and the same holds for $|d_{p_{ib}}-1/2|$ by the negative degree estimate and marginal domination. We claim
$$
           \mathbb E[k-H(\pi)]\ll 1+\sqrt{k}+k^2a+k\sqrt a.         \tag{7}
$$
Expectations of deficits include the pair restriction indicator. Here are details to avoid pointwise assumptions on exceptional laws. Discard $d_p<1/4$ at cost $O(ka)$ by Markov. For the other laws the directed entropy bound [word transport (2)](word-transport.md) and $(1-t)^j\ge1-jt$ give a deficit at most $2k|d_p-1/2|+k^2 E(p)+O(\sqrt k)$ for the combined two-part input. The entropy for any one part has at most twice this deficit plus two by conditioning on the fair type bit and using the upper bound $k$ on the other part. Complementing all signs and quotienting by global negation cost at most one further bit. These estimates give (7), even without its last term.

By the chain rule, if mass $q$ is on cells of probability above $2^{-k/2}$ then $H(\pi)\le1+qk/2+(1-q)k$. Thus the mean of this mass is $O(k^{-1/2}+ka+\sqrt a)$. Choose
$$
                k=\left\lfloor c'_\epsilon/(a+\theta)\right\rfloor. \tag{8}
$$
Here $a>0$ for any large table in our setting, since the nonzero pages permit a repeated output with positive one-shift success. We can make the loss from large cells and the crossing loss in (6) arbitrarily small in expectation, uniformly for large $n$, by choosing $c'_\epsilon>0$ sufficiently small. In contrast with a bound on total variation of the entire word, this argument permits $k$ of order $1/a$ when $\theta=O(a)$.

## 5. Compression onto the actual columns

We show that (2) holds even with denominator $a+\theta$ in its exponent. Fix a small $\delta>0$ depending on $\epsilon$. For all but at most $\epsilon n$ indices $i$, we may select $b\in B_i^\circ$ and a list of the length in (8) such that $|B_i^\circ|=(1/2+o(1))n$, both losses in (5) are at most $\delta$, the mass in (6) is at most $\delta$, and the total uniform row mass of cells larger than $2^{-k/2}n$ is at most $\delta$. Indeed choose $c'_\epsilon$ so the joint bad probability is below $\epsilon/4$ by (5)–(8) and Markov. Almost every $i$ has at least $n/3$ eligible $b$.

Write $B=B_i^\circ$, $L=L_{ib}$ and $K=K_i$ for this paragraph. Partition $B$ into row cells $U_j$ and $L$ into column cells $V_j$ by the assigned labels. Put
$$
     a_j=|U_j|,\quad b_j=|V_j|,\quad
     t_j=\sum_{U_j\times V_j} K,\qquad
     d_j=\sum_{U_j\times(L\setminus V_j)}K
                  +\sum_{(B\setminus U_j)\times V_j}K .
$$
The mean absolute bounds (5), together with (6), give
$$
          \sum_j\big(|t_j-a_j/2|+|t_j-b_j|+d_j\big)\le 7\delta n.
$$
For the column error include the mass on rows outside $B$ from (5). Discard the large cells of §4 and every cell where this combined individual error is greater than $\sqrt\delta\,a_j$. The remaining nonempty cells cover at least $n/3$ rows for sufficiently small $\delta$. Thus their number is at least $2^{k/2}/3$.

Use normalized indicators of the remaining $U_j$ and $V_j$ for the two orthonormal systems. The compression of $K$ between them has diagonal $t_j/\sqrt{a_j b_j}=1/\sqrt2+O(\sqrt\delta)$ and off-diagonal operator norm $O(\sqrt\delta)$. Indeed for unit coefficient vectors $r,s$ the off-diagonal absolute bilinear form is at most
$$
  \left(\sum_j d_j r_j^2/a_j\right)^{1/2}
  \left(\sum_j d_j s_j^2/b_j\right)^{1/2}
$$
by Cauchy over the crossing weights. Take $\delta$ sufficiently small and use min-max to obtain the asserted singular values, even on the $B\times L$ submatrix. The explicit estimate (2) follows by (4). In particular this is a restriction on column sets selected by the **actual shadow**, stronger than the same count in the full matrix. One cannot replace $1/\sqrt2$ by one in this proof: the selected columns retain only half of the row sums.

## 6. Preserving the three owners

If the large-singular-value requirement fails as in §1, some one of the three tests has mass bounded below, allowing the choice to depend on the table. At $r_X=o(n)$ we have $D=o(n)$ and all $r$'s are $o(n)$. For the two one-shift tests the proof is [prism pages §§4,6](prism-pages.md) with a constant mass in place of $1/L$. Its projection squared sum is at most $r/n^3$. For the crossed test use [tip seven §§2–3](../tip-seven.md). Its projection squared sum is at most $r_X/n^3$, so the mass on actual targets is $o(1)$ by Cauchy. The two triangles and the center can be required to use all twelve names distinctly within their respective parts at $o(1)$ cost. For clarity, at either fixed tip pair a prescribed internal meeting point fixes the triangle. Thus a collision of such a point with any name of the other half or with the center costs $O(n^4)$ choices. The two free tips are on different axes, and $u=b$ or $v=c$ costs $O(n^4)$ by the line counts.

In (1) at a missing target let the owners be
$$
                 (x,u,w'),\quad(x,p,v),\quad(j,u,v).
$$
They supply three new names. We check the exclusions needed to impose this on the twelve-name pattern. First remove assignments where the pairs of tips in either old triangle are not all holes. Each bad triangle extends in at most $n^2$ ways and there are $O(N)=o(n^3)$ such triangles. Hence $H(u,c)=H(b,v)=F(i,u)=0$ and $w'\ne c,p\ne b,j\ne i$. Missingness handles $w'\ne v,p\ne u,j\ne x$.

At fixed $i,b,c$ and first triangle (tips $i,b,v$), an equality of $w'$ to a specified name fixes $u$ by $x$, and equality of $j$ to a specified name fixes $u$ by $v$. These restrictions have total mass $o(1)$, since
$$
    \mathbb E_{i,c}\max_u m(i,u,c)/n
                 \le \sqrt{D/n}=o(1)
$$
by Cauchy and the definition of $D$. This handles those two new names against the first triangle. Interchange the two sides for $p,j$ against the second. For $w'$ prescribed by the second triangle, freeze that triangle and $i,c$. Then $u,w'$ determine $x$, and $x,c$ determine $b$, leaving at most $n$ choices on the first list. This costs $O(n^4)$ in total, and the same argument applies to $p$ prescribed by the first triangle. This proves full injectivity of the enlarged pattern outside a vanishing mass.

On the fifteen-name pattern the three extra tips force all three new owner coefficients to vanish. The proof of [tip seven §4](../tip-seven.md) now applies unchanged to the original seven slots. Binary cost is seven and no integral or word proof exists on the pattern. With independent names and blanks as in [letter exact §3](../letter-exact.md), retain all ten indicated types of entries and the all-blank entries. The surviving assigned mass is bounded below for a choice costing at most $\epsilon n^2$ deletions, and projection to names gives the simultaneous cost assertions with the three owners present. They would be lost if only the original seven types were retained.

Finally the extra owners are unique, so throwing away targets below $c n^2$ certificates costs at most $c$ over the whole table. The squared-sum bound proves the stated target count. For disjointness the pairs $(x,u),(x,v)$ have mass at most $1/n^2$ by line sums and the matching at $x$. For $(u,v)$, at each $i$ drop the center restriction and sum over $b,c$ separately, each line costing at most $n$. Thus this pair has the same bound. Each root or tip has mass at most $1/n$, and greedily retaining a loose triangle excludes at most $36/n$ mass as before.

This conditional result does not resolve the general three-owner conclusion at length seven. The crossed sign law is obtained for arbitrary subcubic $N$ at half under the two small one-shift assumptions. The additional parameter $r_X=o(n)$ enters only in passing to missing and injective targets.

## 7. A longer walk at the unshortened entropy scale

For most retained $i,b$ there is also a restriction on powers of a degree-normalized submatrix. It can be stronger than counting large singular values when $\theta$ is larger than $a=B_Z+w$. Use the actual weights $W(u,c)=K_i(u,c)1_{L_{ib}}(c)$, row and column sums $d_u,e_c$, and
$$
      R(u,c)=W(u,c)/\sqrt{d_u e_c}
$$
with zeros where the denominator vanishes. For every fixed $\epsilon>0$ and positive integer $l$ with $l\theta=o(1)$, when $a+\theta=o(1)$, on all but $\epsilon n^2$ of the eligible pairs for sufficiently large $n$,
$$
            \log_2\operatorname{tr}((RR^\top)^{2l})
                                 \ \ge\ c_\epsilon/a .              \tag{9}
$$
To see this run the alternating stationary walk with stationary edge weights $W/\sum W$, starting on rows and using $2l$ steps. The row marginal is within $o(1)$ in total variation of uniform on $B_i^\circ$ for all but $o(n^2)$ pairs by (5), and the normalization is $(1/4+o(1))n$. Each column in use determines $x$ from the original base $b,c$. On a step $(u,c)$ the two binary signs $h(u,v),g(x,v)$ differ by a predictable factor $-f(x,u)$ except for the parity errors in (4), for a query $v\sim p_{ib}$. Thus the product at two independent queries agrees at the two ends except on at most twice the step error. The two-query relative error over the entire walk tends to zero on typical pairs by stationarity, (4) and $l\theta=o(1)$. No deletion has been made in the transitions.

The response at row $u$ uses the matching letters $v$ and bit $H(u,v)$. Apply [word transport (5)](word-transport.md) to the endpoint law with any fixed $\tau<1/2$. Here its first marginal is only close in variation to a law bounded by $1/(\tau n)$, which suffices by a coupling cost $o(k)$ in the entropy of a word of length $k$. The queries have $d_p\to1/2$ and $E(p)\le C_\epsilon a$ off the stated exception by the estimates of §4. Hence the endpoint mutual information is at least $c_\epsilon/a$ by the same countersequence argument as in word transport §3. Finally the stationary product second moment of the endpoint density is exactly $\operatorname{tr}((RR^\top)^{2l})$. This proves (9). The normalization is important when $l$ grows. The lower bound (9) alone does not provide the large singular values for the original unnormalized matrix in §5.

## 8. Checks

[DATA] [Local checker](check_tip_signatures.py) ran on 544 tables and 1,632 axis orientations. Of 247,707 weighted crossed assignments, 212,222 had positive parity and 204,162 hit all three owners, including coincidences. It checked the lower signed terms, the target second moment and 10,644 two-letter quotient tests, of which 4,550 had nonzero crossing mass. There were 6,909 rational stationary walk checks. The fifteen-name template passed all 1,024 binary subset tests and has rational rank ten increasing to eleven on adjoining the target. These checks do not certify the asymptotic arguments.
