# Reductions with no cap on a one-endpoint prediction

[PROOF, provisional, conditional reductions] Assume the hypothetical low-count sequence of [row endpoint](row-endpoint.md), now with no cap on the row predictions except the trivial range $[0,1]$ for normalized codegrees. All levels below are divided by $d^2$, $d=1/15$. This note does not assume the cap-two classification. We exclude some arrangements of level sets and give a range reduction under one additional hypothesis. The problem of excluding all row-predictable sequences is open.

## 1. A local upper bound even without row prediction

There is first a statement not requiring any prediction. In any typical link cut limit $W$ from the fifteen-colour low-count regime, let $U$ be any isolated measurable subset of positive measure $u$. Its triangle density with all variables in $U$, using the **ambient** denominator, satisfies
$$
      \int_{U^3} W(x,y)W(y,z)W(z,x)\le 3d^3u .                      \tag{1}
$$
This formulation refers to typical anchor sequences selected after removing negligible global incidence errors as in [pencil rows §2](pencil-rows.md). In fact if the family of anchors has positive density, the near-equality sets cannot occur on a positive proportion of those anchors. The non-strict bound suffices here.

For a proof transfer $U$ to the vertices using whole intervals. There are $o(n^2)$ crossing edges and therefore $o(n^2)$ crossing designated cliques at the pair $K$. Write $\bar R,\bar Z$ for the means of $R_{K,Q},Z_Q$ from pencil rows on a uniform active link edge in $U$, with $Q$ its four-set. Keep only the blocks through $K$ with their four further vertices in $U$. A uniform such block followed by a uniform pair of the four vertices gives the same law up to $o(1)$ in total variation, since there are $(du/2+o(1))n^2$ edges there. Each pencil on $K$ stays on the same side unless it uses a crossing block. Their lost weight is $o(n^3)$ as in mixed cells §4. Hence the proof of [pencil rows (4)](pencil-rows.md) works on this side and gives $5\bar R+4\bar Z\le1+o(1)$. The estimate uses the two **other** axes only through $R_{K',Q}\ge Z_Q$ on the same face, so it requires no control of their side choices. The triangle integral is $d^2u\lim\bar R$, by the codegree interpretation of $R_{K,Q}$ and cut convergence. A common neighbour outside $U$ costs a crossing edge. This proves (1).

For the strictness assertion use [pencil rows §3](pencil-rows.md) at the face level. Outside an arbitrarily small fixed fraction, active faces have $Z_Q$ bounded below by a positive constant. Every positive isolated set has measure at least $d$ by degree. Thus a positive fraction of anchors admitting such sides would give a positive fraction of all active face incidences there. The lower bound forces a positive average $\bar Z$ on that family.

## 2. At most two pieces in a colour with an internal class

Restore the row prediction hypothesis. By [row prediction §1](row-prediction.md), every typical limit has at most fifteen levels, each concentrated on an isolated set, and $D_W=d^2 l(x)$ on positive edges. Applying (1) to each level gives $l\le3$. Partition each level further into its isolated supports $N$ coming from positive internal classes, and the remaining part, if any. The supports have measure $1/l$ and are disjoint when different. The remaining part is isolated with a countable independent partition. Thus every piece of positive measure $v$ is of one of these two kinds.

* A support has $v=1/l\ge1/3$.
* A remainder has $v\ge4/(15/4+3l)\ge16/51$ by pencil links §3 on the isolated piece.

There are at most three pieces. We can also discard $o(n^2)$ further anchors so that no typical link has essential minimum level greater than $5/2$. For any fixed $\epsilon>0$, a positive density of anchors in a fixed colour with almost every pivot above $5/2+\epsilon$ would give a positive fraction of wedges with both levels above that number. This contradicts the triple row sum since levels are nonnegative. More formally this applies also to sequences of families with vanishing exceptional pivot fraction. For each integer $j$ the fraction of anchors with fewer than $1/j$ of their pivots at or below $5/2+1/j$ has upper limit tending to zero as $j\to\infty$, by the wedge bound. To pass to typical limits without losing small positive-measure level sets, note that the empirical **link-level law** on $[0,1/d^2]$ has sublimits whose every atom has mass at least $d$, by degree. In the compact class of such laws the minimum of the support is continuous. Approximate the finite laws by nearest laws in this class in weak distance, with errors tending uniformly to zero by typical compactness. The wedge bound now excludes approximants with minimum above $5/2+\epsilon$ up to $o(n^2)$ anchors for each fixed $\epsilon$. Use a slow threshold.

If there are three pieces and at least one support, each support has size at most $1-32/51=19/51$, hence level at least $51/19$. Every remainder has size at most $1-1/3-16/51=6/17$, hence level at least $(4/(6/17)-15/4)/3=91/36$. Both exceed $5/2$, a contradiction. This leaves at most two pieces whenever there is a positive internal class in this colour. In particular two distinct supports fill the space, with side sizes $s,1-s$ for $1/3\le s\le1/2$ and levels $1/s,1/(1-s)$.

## 3. Bootstrap when each colour has at most one support

Assume for this section that no typical simultaneous limit has a colour with two different supports from positive internal classes. The palette integral of [pencil levels §2](pencil-levels.md) applies because each colour contributes at most $d$ on the common-part squares. Thus every colour has a full constant square at level $p=1/|N|$ and, if nonflat, one isolated remainder at a single level $q$, by §2. We obtain
$$
  p,q\le 11/5,\qquad
  p\ge207/127,\qquad q\ge 43/36\qquad\text{for nonflat colours}.      \tag{2}
$$

To see this, $p\le3$ gives $q\ge h(p)\ge h(3)=3/4$ by (2) of row endpoint. All levels, including the flat ones, are therefore at least $3/4$. Whenever all typical levels are at least $m_0$, the same-side directed test strengthens to
$$
                              5l+4m_0\le 15.                        \tag{3}
$$
Indeed in the analogue of [row endpoint (8)](row-endpoint.md), let the two other levels be $y,z$. The normalized common completion in these units is bounded by $\min(y,z)$ in mean positive excess. Hence their contribution $3(y+z)-2\min(y,z)$ is at least $4m_0$. This applies on either isolated side. The uniform lower bound up to negligible pivot errors transfers to the two neighbouring axes on a typical pair by averaging over triples. The estimates pass to every typical limit after discarding negligible anchor sets, as in §1. With $m_0=3/4$ we get the cap $12/5$, so that $q\ge h(12/5)=29/28>1$. Now (3) with $m_0=1$ gives $11/5$. Substitution in the two size inequalities yields (2).

The constant-side vector $p$ still lies in the finite reciprocal list of pencil levels §3. However the homogeneous triangle argument for flat pairs now has an exception. We record it precisely. In a triangle of identical $p$ profiles with the same nonempty nonflat support $S$, the constant-side marks at each opposite point each have sum $|S|$, so their numbers exceed $|S|/3$. Thus some two mark the same colour. Any such colour must be marked at **all three** positions with $p\le5/3$. Indeed the alternative of two marks and one remainder costs at least $2p+h(p)>5$ as in row endpoint §1. Conversely every nonflat colour of this profile with $p\le 5/3$ must be marked on all three axes. Its remainder has $q\ge25/12$, so even one remainder would cost at least $25/12+2(207/127)>5$.

Consequently any obstruction to the all-flat Ramsey test in the single-support case must involve some nonflat coordinates with
$$
                       207/127\le p\le5/3,\qquad
                       25/12\le q\le 11/5.
$$
This assertion allows varying $q$ at identical $p$ profiles. If only $o(n^2)$ anchors have such a coordinate (using the finite list for $p$), the finite reciprocal list and the same Ramsey count as in row endpoint §1 give positive all-flat density on every fixed positive-density subset. The estimates here alone do not rule out these coordinates or the double-support alternative.

[DATA] [check_row_unbounded.py](check_row_unbounded.py) checks the three-piece arithmetic, both transport iterations and 3,208 choices of triangle roles at sampled rational levels. The interval arguments and empirical restrictions are by hand.
