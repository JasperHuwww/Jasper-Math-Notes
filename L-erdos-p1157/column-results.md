# BES(7,4) and weighted column tests

Guide to §§12.690–709, 2026-12-30. These are local hand proofs and finite checks. No independent certification, publication or priority claim. BES(7,4) remains open in these notes.

## What the reduction says

Start with [extreme transfer](extreme-transfer.md). The following restricted problem is equivalent to BES. Exclude a sequence of partial Latin tables on equal parts, of positive linear minimum degree, containing no four distinct triples on at most seven points, with $\Theta(\log n)$ columns exactly the positive entries of a two-coloured extremizer of [extreme rectangles](extreme-rectangles.md). Equivalently, proving the exclusion on this subclass would suffice. Those columns have density half, and both colours have zero count inside the completed strip. The colouring applies only to the strip.

The construction in the hard direction starts from a **hypothetical** dense free input. Copy the strip on three pairs of core parts with the same column labels. Put the input on cyclically shifted pairs using fresh labels. The pivot checks prove additivity of counts. The two-copy variant has an actual mixed witness. The simultaneous version in all three roles uses one wider rectangle per role, split into the requested lists. Different shifts at one role fail even for a progression-free shift set. Thus the restriction is genuine but does not by itself control the shifted tables.

For why the distinction between zero and subcubic counts matters, see the earlier [guide to subcubic examples](star-results.md).

## The weighted test

View the columns of a partial Latin table as partial matchings between $n$ rows and $n$ symbols. Sample columns independently according to $\pi$ and let $r(x)$ be the active mass at a uniformly chosen row or symbol, choosing the two sides equally. Let $d,a,b$ be its first three moments. Let $P$ be the probability that two sampled columns are both active there and each is active at the other column's opposite endpoint. This includes repeated samples, which cost $\sum_i\pi_i^2d_i$ for the individual normalized column sizes $d_i$.

* [One-mark chains](one-mark-chains.md) gives $\Gamma=9d/2-6a-b+4P\ge0$, with a finite logarithmic improvement. Its version for a list of distinct sample positions admits an exact classification of the activity-set law and all degree vectors at equality.
* [Triangle coupling](triangle-coupling.md) gives $\delta=d-a-2b/3+P\ge d/(3000w)^2$ for $w=\lceil80\log_2(2n)\rceil$. For either test substitute just the repeated-sample contribution for $P$. A violation certifies a genuine witness in the table. Small $\delta/d$ forces the actual two endpoint degrees on sampled edges to approach the uniform law on the upper triangle in the unit square.
* [Pinned columns](pinned-columns.md) treats a specified column, which can a priori contribute a singular distribution on the antidiagonal. Its finite inequality on three specified labels gives the strongest deletion result. Under zero nonrepeated hit count at the two large parts, delete column mass $O(\Gamma/d)$. Every retained pair apart from a matching then has $\Omega(dn)$ three-edge path components in the overlay. Section 7 gives the explicit conservative constant $10^{-30}$ for the three-label inequality.

## A single ground set

Use a linear triple system and take the matching for $i$ to be the map $x\mapsto z$ when $\{i,x,z\}$ is a block, using two copies of the vertex set. The activity indicators are rows of the shadow matrix $S$, the graph of vertex pairs in blocks. With zero count one can compute every weighted statistic above from $S$ alone.

* [Weighted shadow](weighted-shadow.md) relates covered pairs to the missing crosses. At a covered pair **any** positive cross is forbidden. Therefore after the deletion of [pinned columns](pinned-columns.md) the induced shadow has maximum degree one. [Matching shadow](matching-shadow.md) gives an alternative proof with smaller constants at intermediate errors, and explicit free examples on which the induced graph is a perfect matching. The deletion order is also sharp by [pinned columns §6](pinned-columns.md).
* [Ambient profile](ambient-profile.md) controls edges outside the sampled columns. If $d\to1/2$ and $\Gamma\to0$, the normalized minimum degree tends to zero and the whole linear density is at most $479107/2400000+o(1)<1/5$. The degree convention here is the number of neighbours in $S$ divided by the total number of vertices. The linear density is $3|\mathcal H|/\binom N2$. The proof uses the sail exclusion and the local [half cap](half-cap.md).
* Conversely, if BES fails, [extreme transfer §5](extreme-transfer.md) allows every fixed $0<d_0<1/2$ at $\Gamma\to0$ and positive normalized minimum degree. As $d_0$ increases towards half the conditional lower bound has order $1-2d_0$, the scale of the upper bound. These weighted hypotheses are separate from the ambient density.

## Further checks and open point

[Diffuse columns](diffuse-columns.md) and [column tournaments](column-tournaments.md) give bounds on prediction from dispersed lists near the full-table thresholds. [Rectangle stability](rectangle-stability.md) gives a quantitative loss for the extremal two-colour pair correlation for wide lists.

The ten local checkers linked in these notes passed on the recorded finite ranges, including both failed gluing schemes as negative controls. They do not prove the asymptotic statements. The unsolved step is to force an actual witness in a general positive-density system. In the equivalent subclass it is necessary to control what happens away from the prescribed lists.
