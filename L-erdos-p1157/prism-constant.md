# An explicit asymptotic constant for the prism bound

[PROOF, provisional quantitative audit, 2026-12-28] With the hypotheses of [strict prism](strict-prism.md), the argument allows
$$
                 \limsup_n P\le 1/128-2^{-6144}.                  \tag{1}
$$
This small constant is intended to expose the losses. There is no bound here for the first order at which a given tolerance holds. In particular no effective form of hypergraph removal is assumed.

**Update.** [Linear prism](linear-prism.md) and [cycle charges](cycle-charges.md) give the stronger asymptotic gap $2^{-92}$ under the same hypotheses.

Use full denominators $n^j$ for $j$ free coordinates unless an average is specified otherwise. In this note a bound on a mass means an upper bound up to $o(1)$ as $n$ tends to infinity. All constants such as $d$ below are fixed independently of $n$. Suppose along a subsequence
$$
       P\ge 1/128-d^2,\qquad d=2^{-3072},\qquad \epsilon=2^{60}d .
$$
We follow [switching moment §§1–4](switching-moment.md). Its estimates (3) and (4), the cut errors and the ordinary angle errors are still vanishing errors. No compactness assertion at exact equality will be used.

## 1. Scalar deficit and retained triangles

For the functions $R,g$ of switching moment §2 and sorted $a\le b\le c$, write
$$
          D=3/4-R(a,b,c)-g(a)-g(b)-g(c).
$$
We use $D\ge \max_{u=a,b,c}|u-1/2|^2/64$. Here are details.

* If $b\ge1/2$ write $x=b-1/2$, $y=c-b$. Then $g(a),g(b)\le x^2/2$ and $g(c)\le x^2/2+y/12$ by the derivative on the upper interval. Hence $D\ge 3x^2/2+5y/12+(b-a)(1-c)$. If $c\ge3/4$ use $x+y\ge1/4$. Otherwise the last term is at least $(b-a)/4$.
* For $b<1/2$ put $x=1/2-b$, $y=c-1/2$. Replacing $a$ by $b$ gains at least $(b-a)(1-c)$ in the objective being subtracted. For $-x\le y\le0$ the remaining deficit is at least $x^2$ by the affine endpoint test of switching moment §2. For $0\le y\le1/2$ use $g(c)\le y/16$. The resulting affine lower bound on the remaining deficit is at least $x^2$ at zero and at least $1/64$ at $1/2$. Indeed $(1/2-x)^2+2x^3\ge3/64$ by splitting at $1/4,3/8$. Thus it is at least $(1-2y)x^2+y/32$. If $y\ge1/4$ this suffices alone. Otherwise include the gain $(b-a)/4$.

Since $\mathbb E_e D\le96d^2$ under uniform occupied cells, the mean maximum deviation of the three colour fractions is at most $2^7 d$. Use the retained triangles $\mathcal T$ and their counts $m_0$ of switching moment §1. Put $T=|\mathcal T|/n^3$. For each pivot the retained triangles inject, up to ordinary flip errors, into unordered opposite-colour angles. Hence $T\le1/16$ by degree concentration. From (4) there and $\alpha_U(e)\le n$,
$$
        n^{-3}\sum_{\mathcal T}(m_0/n-1/8)_+\le2^7d.
$$
Since $n^{-3}\sum_{\mathcal T}m_0/n=P+o(1)$, we get $T\ge1/16-2^{11}d$ and $n^{-3}\sum_{\mathcal T}|m_0/n-1/8|\le2^9d$. In each part the mass of unretained triangles with that internal colour product negative is at most $2^{11}d$. Thus (6) of switching moment, with all three products positive off the retained family and negative on it, has error mass at most $2^{13}d$.

## 2. Vertex signs, completion and mixed transfers

For clarity take a relation $A(x,i)B(x,z)C(i,z)=1$ on shadow triangles with error mass $e$. On four-cycles of $F$, the negative products of $A$ have mass at most $64e$ by the common-$z$ argument, with typical common size $(1/16+o(1))n$ and four possible errors. Let $D(x,y)$ be the majority product of the two $A$ signs on common labels. Disagreements with $D$ have mass at most $256e$, since a minority label can be paired with either order of a majority label and the common size is $(1/4+o(1))n$. Triangle failures of the three $D$ signs have mass at most $3\cdot8\cdot256e$ using the common size on triples. Fixing a reference row and then taking majority in each column therefore factors $A$ with error at most $4(256+3\cdot8\cdot256)e<2^{15}e$. The factor four suffices by typical column size $n/2$ and counting both orders of a disagreeing pair.

Apply this twice with $e=2^{13}d$, as in switching moment §3. The binary rule on actual cells has error at most $2^{29}d$. The product on the three internal vertices agrees with the prescribed retained/unretained sign except on mass at most $2^{30}d$, by the same two factorization errors and the triangle error of §1. Each of the two first obtained vertex halves has size $n/2$ within $2^{32}dn$ up to $o(n)$. Indeed the switching imbalance in absolute mean at its pivots is bounded, in the full denominator, by twice the mean colour-fraction deviation, and changing a sign costs two per error. Use the cut with the factorization, giving the single-axis mean with coefficient $1/2$. For the last vertex sign use the actual-edge product rule and the cut of the third shadow. Its half-size error in the probability denominator is at most $2\cdot2^{29}d+(2\cdot2^{32}d)^2$, since the latter cut gives the product of the two single-axis means. All six half sizes differ from $n/2$ by at most $2^{35}dn+o(n)$.

Remove triangles of $\mathcal T$ with any of the three actual cell errors or a wrong internal product, at cost at most $2^{32}d$, since one cell has at most $n$ lifts in a specified role. For the new multiplicities $m_1$, the normalized sum of $|m_1/n-1/8|$ on remaining occurrences is at most $2^{34}d$. Indeed decreasing the multiplicities costs at most the deleted mass, as each multiplicity is at most $n$. Remove entire roots with $m_1<n/10$ at cost at most $40\cdot 2^{34}d$. The candidates per outer pair are fewer than $3n/20$ except on negligible mass by the half sizes and the cuts. Delete the exceptional roots too. As in switching moment §4 the remaining roots form a partial Latin square $W$. Their occurrences have mass at least $1/16-2^{41}d$. Their total number divided by $n^2$ is at least $1/2-2^{46}d$, since
$$
       n^{-3}\sum_{\rm remaining}(m_1/n-1/8)_+\le 2^7d
$$
and each root has at least $n/10$ occurrences, so its contribution to the excess in counting cells rather than occurrences costs at most a factor ten.

Use $Q=W\sqcup E_{\rm good}$ where $E_{\rm good}$ discards the actual binary errors. The signs throughout are those of the original host. On each pair of parts the uncovered fraction is at most $\epsilon$. In each orientation the mixed entry rule fails on at most $\epsilon$ mass of ordered actual angles, including undefined cells. To check this, the angle with two good cells of opposite vertex classes has an actual third cell by ordinary flip. Outside the $3\cdot 2^{29}d$ cell errors its internal product is negative, so use the $2^{30}d$ triangle error and the $2^{41}d$ deletion bound, allowing both orders. These estimates leave slack in $\epsilon$.

Consequently [block transpose (1)](block-transpose.md) on any choice of axes fails with mass at most $2^4\epsilon$. For the three choices of positive pair one invokes the mixed entry rule once, with bounded load one for that choice by Latin uniqueness. The remaining sign follows from the required negative product of the four signs. Undefined input cells cost at most $3\epsilon$. For a mixed pair at a common pivot with at least one actual cell, the completed skew fails on mass at most $2^5\epsilon$. Indeed in the real-missing case each positive cross supplies a mixed actual angle forcing the other cross to be positive, as in [complementary angles §2](complementary-angles.md). Each erroneous actual angle has at most one lift per choice of which cell and which cross.

## 3. A quantified profile test

Fix a row sign class and take $D$ the opposite class, so $|D|\ge n/4$. For a pair of completed cells $e=(p,s,t),e'=(p,b,c)$ at this row put
$$
       U_e(x)=f(x,s)g(x,t),\qquad U_{e'}(x)=f(x,b)g(x,c).
$$
For an arbitrary list $\mathcal L$ of these ordered pairs of mass $q=|\mathcal L|/n^3$, suppose
$$
       n^{-4}\sum_{(e,e')\in\mathcal L}
           \#\{x\in D: U_e(x)\ne \sigma U_{e'}(x)\}\le A
$$
for a fixed sign $\sigma$. Then
$$
                              q^8\le 2^{29} A.                    \tag{2}
$$
Indeed at each $p$ pick $b$ uniformly among **all** $n$ labels, skipping undefined cells. Use in [rectangle labels (1)](rectangle-labels.md) the second table consisting of the cells $e$ paired on the list to the chosen $e'$. Test $f(\cdot,s)$ against $\sigma U_{e'}g(\cdot,t)$. In expectation the selected edge density is $q$ and the error mass is at most $A$. Activation is at least one eighth of selected density up to a uniform cut error. Jensen gives (2). The same proof allows either orientation and any fixed vertex class of the pivot, with no restriction on the other two vertex classes.

On pairs of the same label class the completed skew fails with mass at most
$$
                             \beta=2^{-365}                       \tag{3}
$$
on each axis, including undefined cells. For the calculation split by the two pivot signs and the four ordered occupancy types. For a fixed part of this split let $\mathcal L$ be the failures with all entries defined. Real-real errors are negligible. In the other cases use the two simultaneous activations of [complementary angles §6](complementary-angles.md). A missing cell requires both signs at $x$ positive, a real cell requires their product negative. Successful transfers send both cells to actual cells at $p$. Comparing them and using the two mixed skews at $x$ gives the required identity. Each of these mixed pairs at $x$ has at least one actual member, since at least one of the original cells is missing. In the notation of that calculation, $s'$ is opposite to $b$ and $b'$ is opposite to $s$.

The total mass of simultaneous activations on $\mathcal L$ is at most $2^{12}\epsilon$. In detail, two transfers and two mixed skews cost at most $2\cdot2^4\epsilon+2\cdot2^5\epsilon$. For a transfer the other original label is free. For the ordinary flip at $p$ the extra $x$ recovers both original pairs by inversion. For each mixed skew at $x$, $p$ and the tested pair recover both original cells. Undefined auxiliary positions cost at most four times $\epsilon$, since each is specified by $x$ and one original label or symbol and those pairs have at most $n^2$ lifts. The flip errors on the actual images cost $o(1)$.

For the real-missing case the simultaneous activation fraction relative to $D$ equals $(1-\mathbb E_D U_e U_{e'})/8$ up to vanishing absolute mean error. For two missing cells it equals $(1+\mathbb E_D U_e U_{e'})/16$ to the same precision. The cuts for terms of order at most three use only injectivity in $Q$ and the original cuts, so these errors still vanish. Thus in (2) we can take $A=2^{15}\epsilon$ with $\sigma=+1$ and $-1$ respectively. Each list has $q^8\le 2^{44}\epsilon$. Combining at most eight lists and the uncovered positions gives (3), since $\epsilon=2^{-3012}$. The mixed skew with at least one actual member is separately bounded in §2. There is no need to estimate the mixed skew of two missing cells here.

## 4. Transfers to the eligible centres

Count errors of (2) of [strict prism](strict-prism.md) in the full denominator $n^4$. At an eligible centre $(x,r)$, abbreviate $t=Q_i x,u=Q_j x,a=T_i u,b=T_j t$. The two incident actual cells, the two inverse cells at $r$ and the two cross cells are defined apart from at most $6\epsilon$ mass. For a cross at $(i,u)$ choose $x,r$ to recover $j$ and all remaining indices. The other charges use the same bounds. The two skews at the original labels involve an actual member and have combined cost at most $4\beta$. The ordinary flip at $x$ has a vanishing cost. Thus it remains to bound mismatches $g(a,r)\ne g(b,r)$.

Opposite label signs cost at most $\epsilon$ by the entry rule. Equal label signs and the opposite symbol half for $r$ cost at most $2^6\beta$ by [block transpose §2](block-transpose.md). In that calculation the skew at the new label $k$ is on two rows of the **same** class, covered by (3). The skews at $i,j$ involve an actual member because the test is eligible. The two transfer errors are bounded by §2. Each has at most one free coordinate as specified in block transpose §2.

For equal label signs and the original symbol half, orient so that $h(i,u)=1,h(j,t)=-1$. Split by the sign of $x$. In one such piece give each actual angle $(x,i,j)$ weight equal to its number of mismatching eligible $r$ divided by $n$. Omit tests for which any of the six initial cells above is undefined. Let $q$ be the weighted mass. Formula (2) above applies unchanged to weights in $[0,1]$ by independently retaining each ordered pair with its prescribed probability and applying Jensen again.

Choose $s$ satisfying [block transpose (7)](block-transpose.md). The four row transfers at $s$ cost at most $4\cdot2^4\epsilon$ in the denominator $n^5$. For the last two transfers the original cell and $x$ recover $i,j$ and $r$ remains free. For the new angle with one missing cell and one actual cell, use the mixed-sign form of block transpose (3) when $H(I,r)=1$, where $I=N_t s$. The cost is at most $2^6\beta$ before lifting, and the lift leaves only $s$ free. Indeed at the new label the two rows have equal vertex class, at each old label of this new angle at least one of the two compared cells is real, and the initial skew of the new angle has one real member. This avoids every mixed-class skew with both members missing. The two further transfer errors are bounded by §2. Altogether at most $2^{10}\beta$ mass in the five indices remains with a mismatch, a successful choice of the four signs and $H(I,r)=1$.

At each fixed original angle, discard undefined auxiliary positions at cost at most $4\epsilon$ in aggregate and use injectivity of $s\mapsto I$. The cut of $H$ replaces $H(I,r)$ by $1/2$ against the chosen $s$ set and the mismatching $r$ set, with vanishing error even if either is small. Thus the weighted mean mass of choices of $s$ with the four prescribed signs in the full denominator is at most $2^{12}\beta$. By the expansion in block transpose §4 this mass equals one eighth of the weighted mismatch mass of $U_{xi}$ and $U_{xj}$ on the opposite row half, up to $o(1)$. Apply (2) with $A=2^{15}\beta$. Hence
$$
                   q^8\le2^{44}\beta,\qquad q\le 2^{-40}.
$$
Undo the two orientations and the two choices of row sign. Including all previous errors, the full mass of failures of the opposite-centre rule is at most $2^{-36}$.

Finally in [strict prism §2](strict-prism.md) each bad centre admits at most two ordered lifts to an arc pair, and all other costs in (3) there are ordinary flip errors. There are three arc placements with at most $n$ completions per placement. The activation factor is sixteen. Hence
$$
             P^2\le\mathcal N/n^5\le 96\cdot 2^{-36}+o(1),
$$
contradicting $P\ge 1/128-d^2>2^{-8}$. This proves (1).

## 5. Arithmetic checks

[DATA] [Exact arithmetic](code/check_codex_prism_constant.py) verifies the loss comparisons over the rationals. A separate integer grid at denominator 192 checked the scalar deficit on 1,216,865 sorted triples. The first audit used a loose sum of two half-size errors and failed its comparison. The displayed product of means in §2, which follows by the cut on the third shadow, suffices with the stated constants. The grid is a check on the analytic proof of §1. The combinatorial arguments and limiting steps are hand proofs.
