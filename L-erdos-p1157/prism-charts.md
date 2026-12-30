# A strict half gap near the sharp grid-free prism threshold

[PROOF, provisional hand proof conditional on the cited inputs] Let $T$ range over partial Latin tables of order $m$. Let $P$ denote the unrestricted prism moment in [quarter prism](quarter-prism.md).

## 1. Strict half gap

There are absolute $\epsilon,c>0$ such that at all sufficiently large $m$,
$$
          P(T)\ge 1/4-\epsilon,\qquad
          E\subseteq T,\qquad |E|\ge(1/2-\epsilon)m^2
       \quad\Longrightarrow\quad N(E)\ge c m^3.                  \tag{1}
$$
Here $N(E)$ counts unordered sets of four distinct cells on at most seven vertices. The input on $T$ uses neither an intercalate bound nor an actual closing edge at a tip. The last step uses [group gap](group-gap.md), in particular all three orientations. The conclusion in (1) does not prescribe a pivot.

Otherwise take $\epsilon,c\downarrow0$ and $m\to\infty$ in contrary examples. By [half cap §§1,7](half-cap.md), each shadow of $E$ has normalized cut discrepancy $o(1)$ from $1/2$. By [grid crosses §§1–3](ramsey/grid-crosses.md), $E$ has $o(m^4)$ grids. Thus the hypotheses of quarter prism apply with its marked alternative. Necessarily $P\to1/4$. We will give an almost full group chart on each of the four blocks of that note. These charts also apply in the whole-table grid-sparse case without the half-density assumption.

## 2. Compare two predicted cells

Fix signs $(i,j,k)$ of product $+1$ and the almost full block $X_i,Y_j,Z_k$. Write $X,Y,L$ for these classes and $X',Y',A$ for the opposite classes. Pad each of the six sets separately to their maximum size $l=(1/2+o(1))m$. Retain only the cells agreeing with the sign rule. Denote the actual matching from $X$ to $Y$ for $b\in L$ by $R_b$, and the two matchings
$$
              U_a:X\to Y',\qquad V_a:Y\to X'
$$
for $a\in A$. Complete each matching to a permutation between its prescribed sets of size $l$. Only the original entries enjoy Latin disjointness. Each completion changes $o(l^2)$ incidences in aggregate over its letters. Let $F:X\times Y\to L$ extend the original outputs arbitrarily at unfilled positions. Then (10) of quarter prism gives
$$
                  F(r,t)=B(V_a t,U_a r)
$$
outside probability $o(1)$ on uniform independent $r,t,a$. Extend $B$ arbitrarily on dummies. Pick $a_0$ with error $o(1)$ over $r,t$. For any $a$ the map
$$
           (r,t)\mapsto(T_a r,W_a t),\qquad
      T_a=U_{a_0}^{-1}U_a,\qquad W_a=V_{a_0}^{-1}V_a
$$
is a bijection. Comparing with the prediction using $a_0$ at the image gives
$$
                F(T_a r,W_a t)=F(r,t)                            \tag{2}
$$
in probability $1-o(1)$. No statement about $B$ on an independent cell of the original table is used.

## 3. Transporting the actual matching

Require both cells in (2) to be actual. The error stays negligible by the bijections. At a uniform $r,b$ on which the original cell exists, $t=R_b r$ gives a subprobability dominated by uniform $(r,t)$, by the Latin property. Hence
$$
            \mathbb E_{a,b} d(R_b T_a,W_a R_b)=o(1)
$$
in normalized Hamming distance. Pick $b_0$ with mean error $o(1)$ over $a$. Then $S_b=R_{b_0}^{-1}R_b$ satisfies
$$
                    \mathbb E_{a,b} d(S_bT_a,T_a S_b)=o(1).      \tag{3}
$$
Both families have the required almost regular action. For each fixed starting row, the images under its original labels are distinct, since the maps after the original matching are fixed bijections. The mean missing fraction is $o(1)$. These are exactly the inputs to [four charts §§3–5](four-charts.md) with $S_b$ as the family to be rounded and $T_a$ as the auxiliary family. They yield a finite group of order $l+o(l)$ and injections from subsets of size $l-o(l)$ of the three original parts of this block. For all but $o(l^2)$ of its actual cells their images satisfy the group law with label first and row second. This proves the claimed chart on each of the four sign blocks.

In (1) the cut discrepancy on the marked $XY$ projection gives density $1/2+o(1)$ in the chosen block after discarding the exceptions. Thus the group chart carries a mark of relative density $1/2+o(1)$ and $o(l^3)$ four-sets, contradicting group gap.

## 4. A fixed-colour equivalence

For either convention below use the same convention throughout, namely arbitrary four-sets on at most seven points or matched rectangles in one fixed projection. The following two statements are equivalent.

* Every fixed finite palette gives cubic monochromatic supersaturation in all sufficiently large finite group tables.
* For every fixed palette size $q$ there are $\epsilon_q,c_q>0$ such that the same conclusion with at least $c_qm^3$ occurrences holds for every $q$-colouring of every sufficiently large partial Latin table with $P\ge1/4-\epsilon_q$.

Indeed in a contrary sequence for the second assertion the whole table has $o(m^4)$ grids by grid crosses, even for one prescribed orientation. Apply quarter prism with the whole table and §§2–3. Each group chart has only $o(l^2)$ missing cells after transfer. Fill these with arbitrary colours. A cell of a Latin square is in $O(l)$ matched rectangles in each orientation, by choosing a second incident entry for a matched cell or an opposite matched pair through the row for a cross. Thus almost all of the cubic output from the first assertion is available in the original chart. Permuting roles of a group table preserves its class up to isotopy.

Conversely use the double of [four charts §6](four-charts.md) on any group of order $l$. Each tip which is itself a cell has at least $l$ representations by the opposite label class, so $P\ge1/4$ at order $2l$. Use disjoint palettes on its four group blocks, pulling a contrary colouring back separately on each block. This proves the reverse implication, with a possible increase from $q$ to $4q$.

The same argument in §§1–3 gives a conditional one-orientation version when all three degree lower bounds of quarter prism are explicitly known and one has a one-orientation group half gap. Neither a one-orientation group conclusion nor a general positive-density lower bound on $P$ is asserted here.

[DATA] [Checker](code/check_codex_grid_switching.py) includes 5,248 predicted positions on cyclic and noncommutative doubled tables with and without a single-block modification. The cases with exact prediction included 2,408 disagreements with the actual entry at the predicted position. The transport through the anchor and 5,032 commuting tests passed. The asymptotic extraction and the group input remain hand proofs.
