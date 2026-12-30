# Bounded label refinements, Latin charts and three orientations

[PROOF mod LIT, provisional.] Use [horizontal squares](horizontal-squares.md) throughout, including its inputs. Put $\lambda=\lambda_p^\infty$ at a fixed odd prime.

## 1. Only the two matched ends need the same colour

Let $f=\sum_{l=1}^q f_l\le1$ with $q$ fixed and $f_l\ge0$ on $G^2$. If
$$
                      \sum_l\mathcal T(f_l,f_l,f,f)=o(1),             \tag{1}
$$
then the full relative conclusion of [horizontal squares §6](horizontal-squares.md) holds for $f$ with the same threshold $\lambda$, independently of $q$. The lower example there uses just one colour.

Here are the changes in that proof. Suppose an excess $\eta>0$ occurs on a positive fraction of projected cells at threshold $\sigma=\alpha(J)/|J|$. When the projected size is bounded, a positive-density cell has some colour of positive density, and the projected zero step gives the contradiction by additive counting. Otherwise refine the same initial partition for $f$ and all $f_l$ simultaneously. Use the sum of their squared projection norms, at most $q+1$, for the two stopping arguments of [central cap §3](central-cap.md). Thus on the selected cells the coarse conditional expectations $M=\sum M_l$ and the fine ones satisfy all required estimates. On $M\ge\sigma+\eta/2$ at least one $M_l\ge\sigma/q$. In each selected cell take a most frequent such choice, breaking ties in a fixed order. Restrict to a positive fraction of cells with the same chosen colour $l_0$, and inside each take $H$ to be the indicator of the corresponding coarse event. Its mean is at least $\eta/(2q)$ there.

Use chart counting at this last density. At an edge bound $\mathcal T(H,H,f,f)$ by $(q/\sigma)^2\mathcal T(M_{l_0},M_{l_0},f,f)$, which is at most $(q/\sigma)^2(2\omega+2\tau(b)+o(1))$ by (1). At vertices still use $M$, whose lower bound on $H$ is unchanged. Choose the tolerances with the altered constants. The independence-number proof is unchanged. In particular at mean exceeding $\lambda$ by a fixed amount the left side in (1) is bounded away from zero.

## 2. A criterion for partial Latin tables

In a partial Latin table let $A$ be any set of filled cells. Give each row, column and actual symbol a coordinate in a group $G$ of the indicated class. Use only a subcollection $D\subseteq A$ where the coordinates satisfy
$$
                     z_{\rm symbol}=x_{\rm row}y_{\rm column}^{-1}.
$$
Suppose each group symbol has at most $q$ actual symbols above it on this subcollection. First suppose the rows and columns each have distinct coordinates. If the number of ordered squares in $D$ with actual matched symbols identical is $o(|G|^3)$, then
$$
     \sum_{(x,y)\text{ occupied by }D} T(x,y)
                \ \le\ \lambda\sum_{x,y\in G} T(x,y)+o(|G|^2)        \tag{2}
$$
uniformly for the tests of central cap §1. Indeed, colour the cells by the index of the actual symbol within its group symbol. Count on the full group board, by zero extension. Equality of group symbols and equality of these indices is exactly the required equality of actual symbols. Trivial steps cost at most $|G|^2$. In particular $T$ may select the whole product of the available row and column coordinates. If both supports are linear in $|G|$, this uses the actual rectangular density.

Next suppose each group row and column has at most $b$ preimages for fixed $b$. Choose independently at each nonempty group row and column one uniform preimage. Any nontrivial counted square downstairs uses four distinct actual cells in $D$, and every ordered actual square can be counted at most once in any such selection. The upper bound (2) is uniform over all these deterministic selections by the sequence formulation. Averaging gives (2) with the occupied indicator replaced by the fraction of $D$ in the actual rectangle above $(x,y)$, zero for empty rectangles. If the nonempty multiplicities are $b_x,c_y\le b$, multiply the test by $b_xc_y/b^2$, which is another permitted test including the zero multiplicities. This recovers (2) with the left side counting *all* cells of $D$ with their test weights, and the first sum on the right counting all actual positions with multiplicity. For tables of order $N\asymp |G|$, the error is $o(N^2)$ and a fixed excess in $N^2$ units forces $\Omega(N^3)$ actual squares. Errors in the coordinate equation on $o(N^2)$ cells can be discarded. There are no assumptions on completion rules within a fibre.

Each nontrivial square has four distinct triples on at most seven points. Conversely each unordered four-set has boundedly many such readings. Thus this gives a sufficient criterion for cubic BES counts in partial Latin tables. It requires the stated chart and a density excess on the aligned cells. We have no such chart for a general hypothetical dense free system.

## 3. Vanishing at all three orientations

Write $\Delta$ for the supremum of limiting cell densities with $o(|G|^3)$ four-sets on at most seven points in marked group tables, allowing all three matching orientations, still at the fixed prime and class. Then
$$
                         \lambda^3\le\Delta\le\lambda.              \tag{3}
$$
The upper bound follows at one pivot. For the lower bound first work on $G_m$. The relation $x y^{-1}=z$ can be rewritten as $z^{-1}x=y$ or $zy=x$. Permuting the roles and inverting coordinates gives the chosen square chart at each of the three pivots. For each chart take the mark (3) of horizontal squares, and translate its two inputs independently on the left by uniform group elements. This preserves its ordered square count, by common right steps. Take the intersection of the three independently translated marks. Each cell has probability $\lambda_m^3$ of surviving, so fix translations at least attaining this density. Each pivot now has normalized count at most $p^{-m}$.

For completeness, in a tripartite linear table four distinct triples spanning at most seven points must have at least two parts with at most two points apiece. A part of size one forces four entries in both other parts, which is impossible. Thus two parts have size two and the four triples use all four pairs between them. The third part has size at most three so some pair of opposite positions agrees. This proves the claimed all-orientation upper count for the constructed marks. No equality between the two thresholds in (3) is asserted.

Consequently vanishing of the horizontal independent fraction is equivalent also to cubic supersaturation at **all** fixed positive densities for these marked tables when any pivot is acceptable. This is a count statement. Even if $\lambda>0$, subcubic counts need not give a four-set-free example.

## 4. One diffuse axis suffices

Let the three parts have size at most $N\to\infty$ and $|G|\le C N$. There is no lower bound required on $|G|$. On the aligned triples $D$ write $m_X(x)$ for the number of actual vertices in a part $X$ mapping to $x$ and $d_X(x)$ for the total number of triples incident to those vertices. It is enough on **any one** part to have
$$
          \lim_{q\to\infty}\limsup_{N\to\infty}
                N^{-2}\sum_{x:\ m_X(x)>q}d_X(x)=0.                  \tag{4}
$$
This is weaker than a uniform bound on multiplicities. It follows in particular if the normalized incidence mass of every $o(N)$ projected coordinates on that part tends to zero, by a diagonal argument.

In fact let $X,Y,Z$ be the parts in any order. Keep the triples with $m_X\le q$. Above a fixed projected $Y$-coordinate, at any fixed actual $Z$-vertex, the projected $X$-coordinate is determined. Thus there are at most $q$ such triples by linearity of the actual table. At most $N/Q$ projected $Y$-coordinates have $m_Y>Q$. Their contribution after this restriction is at most $qN^2/Q$. The identical estimate holds for $Z$. This proves (4) simultaneously on all three parts and allows truncation at a fixed bound for any fixed desired error. For bounded multiplicities, if $|G|/N\to0$, there are only $o(N^2)$ triples after truncation. Otherwise pass to a subsequence with $|G|\asymp N$ and apply §2 in the **original** prescribed orientation. Restoring positions increases the right-hand side for a nonnegative test. Hence
$$
       \sum_{(i,j,k)\in D}T(x_i,y_j)
              \le \lambda\sum_{i,j}T(x_i,y_j)+o(N^2)               \tag{5}
$$
whenever the actual count is $o(N^3)$. The implicit error is sequential, with (4) required along the sequence.

There is also a concentration alternative without (4). Suppose the left side exceeds the leading term in (5) by at least $\eta N^2$ along a sequence with subcubic count. For each fixed $Q$ the truncated triples with all three multiplicities at most $Q$ contribute at most the leading term plus $o_Q(N^2)$. Given any fixed $q$ choose $Q\ge12q/\eta$. Among the remaining triples, those with even one multiplicity at most $q$ cost at most $6qN^2/Q$, by the ordered choices of the small and large part in the preceding count. Therefore at least $(\eta/2-o_Q(1))N^2$ triples have all three multiplicities above $q$. Taking $q$ to infinity sufficiently slowly finds three projected sets of size $o(N)$ carrying at least $\eta N^2/3$ aligned triples **jointly**. This refers to the coordinates of the chart. The actual vertices supporting the triples can still have linear size.

## 5. Checks

[Checker](code/check_codex_horizontal_lifts.py). In the order-27 example all 2,187 changes of axes agreed with the respective group relations. In 24 irregular restrictions of lifts with permuted fine labels, the two ordered lists from actual and coloured tests agreed on 22,109 successes including repetitions. The mixed-multiplicity bound passed 2,592 ordered tests. These check the algebra and counting conventions, not the limiting colour argument.
