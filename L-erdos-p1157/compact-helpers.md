# High intercalate pairs escape every trilinearly approximable mark

[PROOF, provisional hand proof] This combines the corrected tetrahedron of [signed lists §§3–6](signed-lists.md) with the uniform trilinear approximation of [trilinear compactness §1](trilinear-compactness.md). It allows arbitrarily small positive densities in place of the strict majority test. All holes and sign conditions below concern the original table.

## 1. Statement

In a near-full order-$m$ table with **one** odd signing $F$ as in signed lists §1, let $G$ denote the graph of distinct label pairs with $f\ge1-\theta_m$, $\theta_m\to0$. For any mark $M$ in the table put $d_M(b)=|M_b|/m$, the marked fraction of the matching of $b$. If $M$ admits uniform trilinear approximation, then
$$
                \mathbb E_{a,b} G(a,b) d_M(b)=o(1).              \tag{1}
$$
In fact it suffices that at each fixed accuracy $\eta>0$ the row functions
$$
      v_{C,D}(r)=\frac{1}{m}\sum_{(r,y,b)\in M} 1_C(y)1_D(b)      \tag{2}
$$
for *all* column sets $C$ and label sets $D$ admit a common $L^1$ net of bounded size along the sequence, with values in $[0,1]$. This follows from trilinear approximation by replacing the measure of $M$ by its product-partition average on the three axes. The error against every row sign is at most the chosen accuracy, so the resulting bounded step function has the required $L^1$ accuracy. Round its values on the fixed number of bins.

For example, if the full table has this approximation, the high graph has vanishing density. By the pair dichotomy the ordered mean of $f$ on every linear subset is then at most $1/4+o(1)$. More locally, if the high graph has positive density, the labels of normalized high degree above a suitable fixed positive threshold form a linear set on which **no positive-density submark** admits uniform trilinear approximation. The conclusion about each mark holds along any subsequence with the indicated hypotheses. By [trilinear compactness (2)](trilinear-compactness.md) failure of approximation on such marks also obstructs (H) on them in all three orientations on a further subsequence.

## 2. Many signed fixed points of the same words

Suppose (1) fails on a subsequence. There are linearly many $b$ with both $|M_b|$ and $|N(b)|$ at least $\delta m$ for a fixed $\delta>0$. For each such $b$ count rectangles
$$
                \begin{array}{c|cc}
                     &y_0&y\\\hline
                      x&a&s\\
                      x'&h&c
                \end{array}                                     \tag{3}
$$
whose two rows are in the domain of $M_b$ and whose four labels lie in $N(b)$. The position indicator for this restriction has density at least $\delta^2-o(1)$ by near-fullness. Two applications of Cauchy thus give $\Omega(m^5)$ pairs of rectangles and helpers in total.

Put $V=P_cP_hP_a$, $W=P_s V$, and $D=N(a)\cap N(h)\cap N(c)\cap N(s)$, determined by the four letters. Write $\sigma_W$ for path sign, using arbitrary signed completions as in signed lists §1. We have $Wx=x$. Group the records by their rectangle and discard rectangles with fewer than $\delta' m$ eligible helpers, for some sufficiently small fixed $\delta'>0$. This retains $\Omega(m^4)$ rectangles. Move an eligible helper through $W$ at $x$. Failures cost $o(m^5)$ in all by the marginal argument of signed lists §4. In detail the tested starts are the four actual vertices of the rectangle, each with its next letter, and each such vertex-letter datum has at most $m^2$ preimages. Each successful helper gives
$$
                    W P_b x=P_b x,\qquad
                    \sigma_W(P_b x)=\sigma_W(x).
$$
Hence we may keep $\Omega(m^4)$ rectangles each with at least $\delta' m/2$ successes.

For the word $W$ with its **ordered four letters**, and the chosen sign $\alpha=\sigma_W(x)$, let $S,C$ be the sets of rows and columns, respectively, fixed by $W$ with sign $\alpha$. Every retained key $(W,\alpha)$ has $|C|\ge \delta'm/2$ and $|D|\ge\delta'm$ by the preceding count and Latin uniqueness. At any fixed $b\in D$, interchanging it through the four letters at a uniform start in either part has at most $4\theta_m$ failure probability. Consequently $P_b$ takes $S$ into $C$ and $C$ into $S$ with at most $4\theta_m m$ exceptions on each side. This uses the bijective completed prefix for fixed letters. In particular $S$ has linear size as well.

There are only $O_{\delta'}(m^3)$ such keys. Indeed for any three fixed letters the first three steps determine the fourth on a fixed row if its closing edge is actual. We may assume all four letters have $o(m)$ missing incidences, uniformly, by first dropping rectangles with exceptional letters. This costs $o(m^4)$ since any one label has at most $m^3$ preimages. For a fixed admissible word the four prescribed letters with completed prefixes thus cost $o(m)$ bad starts in all. It follows that every retained key contributes a linear number of actual closed starts, and the total across all keys is at most $m^4$.

## 3. A predictable weight on fixed rows

There are $\Omega(m^5)$ successful pairs of rectangles and helpers kept in §2. For each, the triple $(x,P_b x,b)$ is in $M$, with $P_b x\in C$ and $b\in D$. At a fixed key, $x,b$ recover the rectangle. Since at most $m^2$ such pairs occur per key, by the upper bound on the number of keys there are $\Omega(m^3)$ keys each giving
$$
           \mathbb E_r 1_S(r) v_{C,D}(r)\ge\zeta
$$
for some fixed $\zeta>0$. Also
$$
            \mathbb E_r 1_{S^c}(r) v_{C,D}(r)\le 4\theta_m
$$
by moving the helper back from $C$. No further membership assumption on $M$ is used. Thus (2) produces a bounded row weight of positive mass essentially supported on the required fixed rows. Every triple of letters in an arbitrary three of the four positions has bounded multiplicity among these keys. To see this, on each of the linearly many actual rectangles of the key the start $x$ and those three letters recover the fourth by the spanning tree. For each specified triple there are at most $m$ such starts across the keys.

## 4. Correcting a column

Fix one key. For $t\in S$ put
$$
                         l=P_s t=Vt,\qquad l'=V^{-1}t=W^{-1}l .
$$
For all but $o(m^2)$ pairs $r,t\in S$ we have
$$
                    F(r,l)F(r,l')=\alpha\,\sigma_{W^{-1}}(l).    \tag{4}
$$
Indeed $r,l$ are dominated on the full denominator by the independent uniform law since $P_s$ is a bijection. This continues through each prefix of $W^{-1}$. The normalized errors are uniform in the keys by the letter exclusions of §2, the ordinary hole count, and the $1/m$ bound on a matching coincidence per step. Apply signed lists (8). We may also require both three-step words from $t$ and $P_s t$ to be actual and $l$ a typical column of the signing.

Take a net for (2) at accuracy $\zeta/8$. Equations (4) and §3 show that for each key some net point $u$ gives, on all but $o(m)$ of the $t\in S$,
$$
                     |\mathbb E_r u(r) F(r,l)F(r,l')|\ge\zeta/2.
$$
This follows by bounding the omitted row mass at each typical $t$ before replacing the weight by its approximation. For any specified $l'$ only boundedly many typical $l$ can satisfy this test with **any** of the net points, by signed lists (5) and the bounded cardinality of the net. This list is common to all keys.

We have $\Omega(m^4)$ successful choices of a key and $t$. Freeze $h$, a common sign of the position $(t,l)$, and a single list index. Given $a,c$ there are only boundedly many choices of $s$ by §3. Hence we can also freeze the index of the actual $s$ in an ordered list depending on $a,h,c$, giving $\Omega(m^3)$ triples $a,c,t$ with $s=s(a,c)$. The sign $\alpha$ may be frozen as well. The four faces of [signed lists §6](signed-lists.md) now apply with the correction independent even of $a$. They contradict the odd signing by tetrahedron removal. This proves (1).

## 5. Nature of the obstruction

The unweighted table need not have the approximation, and (1) does not by itself control pairs with $f$ bounded away from both zero and one. The argument supplies a family of $\Omega(m^3)$ signed words with large fixed sets on **both** axes under the contrary positive weighted high-density hypothesis, independently of any approximation. On these keys the mark weights (2) cannot even put positive probability inside a fixed-radius ball around any single bounded row test, with the radius chosen as in §4. Otherwise take that ball alone in place of the net. This latter requirement is stronger than failure of trilinear approximation witnessed by arbitrary three vertex tests.

[DATA] [Local checks](code/check_codex_two_end_overlap.py) used 31 small signed covers. They verified the exact action on both signed fixed sets for 4,984 keys, 25,598 positive mark weights and 123,984 comparisons away from the coincidence exceptions. They do not test the asymptotic list estimate.
