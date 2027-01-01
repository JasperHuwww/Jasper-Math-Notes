# Exact switch resolutions without an octahedron hypothesis

[PROOF, provisional hand proof] We use only [local matching rounding](crossing-colours.md) §3 and the geometry of the six positions in [crossing six](crossing-six.md). This removes the outer multiplicity condition from the switch result. All switch counts refer to admissible records.

## 1. The degree bound

For any set $\mathcal A$ of admissible records on a partial Latin table of order $n$, associate to each record the three actual entries $U(p)=\{e_X,e_Y,e_Z\}$ and the three vacant pairs $V(p)=\{ab,ac,bc\}$. Pairs remember their axes. Define
$$
 \Delta_+=\max_e|\{p:e\in U(p)\}|,\qquad
 D_-=\max_{p}|\{p':V(p')\cap V(p)\ne\varnothing\}|,\qquad
 D=\max(\Delta_+,D_-).                                           \tag{1}
$$
Use zero for empty maxima. Both numbers are at most $3n$. One also has
$$
          D_-=\max_{o:\,m_o>0}
                   \left(\sum_{v\in V(o)}d_v-2m_o\right),          \tag{2}
$$
where $m_o$ counts the records with outer triple $o$ and $d_v$ counts the records containing the vacant pair $v$. Indeed two vacant pairs determine $o$. Each $d_v\le n$ by the matching reversal.

For any $J=\Theta(n)$ with $J\ge D+\epsilon n$, $\epsilon>0$ fixed, one can partition **all** records into $J$ classes with no conflicts on either the actual entries or the vacant pairs. Given a prescribed list of $\exp(o(n^2))$ tests of absolute value at most one on $\mathcal A$, the classes satisfy
$$
       \max_{j,\phi}\left|\sum_{p\in I_j}\phi(p)
                      -J^{-1}\sum_{p\in\mathcal A}\phi(p)\right|
                    =o(n^2).                                      \tag{3}
$$
Thus $D+o(n)$ colours suffice at linear $D$. This saves the sum over the three actual degrees and the negative degree in the graph-colouring argument. In particular $(3+o(1))n$ colours always suffice. The maximum in (1) is an upper bound, with no general optimality assertion about its second argument.

We prove the result directly. Distinct actual entries have joint record degree at most nine, by fixing their roles. An actual entry and a vacant pair have joint degree at most three by [crossing six §2](crossing-six.md). We cannot require the analogous bound for two vacant pairs.

## 2. Lists of available colours

Let $B=J-\epsilon n/2$. Fix a small $u>0$ with $q=1-u$ and $Jq^6>B$ with linear slack. For every actual entry or vacant pair and every colour reserve that position in that colour independently with probability $u$. With probability tending to one every record has at least $u^6 J/2$ colours reserved at all its six positions. Those colours are for the finishing step. A first-stage assignment must have no reserved position in its colour.

Choose $\tau\downarrow0$ sufficiently slowly. Call $o$ large if $m_o\ge\tau n$. Each vacant pair belongs to at most $1/\tau$ large triples. For each colour, independently of the reservations and across colours, choose a random disjoint collection of large triples on the vacant pairs as follows. Give these triples independent exponential clocks of rates $m_o$. Keep $o$ provisionally if its clock is smallest among all the large triples sharing any of its vacant pairs, including itself. The probability is $m_o/L_o$ for the sum $L_o$ of the rates in this neighbourhood, by integrating the exponential density. Since $L_o\le D_-\le B$, retain the provisional winner with additional independent probability $L_o/B$. Thus its final probability is $m_o/B$, and winners use disjoint vacant pairs.

A record with large $o$ requires $o$ to win in its colour. A record with small $o$ requires that no winner meet any of its vacant pairs. Write $\pi_p$ for the probability of this requirement alone. For large $o$ it is $m_o/B$. For small $o$, let $d_v^{\rm sm}$ count the records with small outer triple at $v$. Then for **every** $v\in V(p)$,
$$
          B\pi_p\ \ge\ B-\sum_{o'\ {\rm large}:\,V(o')\cap V(p)\ne\varnothing}
                             m_{o'}
                    \ \ge\ d_v^{\rm sm}+\epsilon n/2 .             \tag{4}
$$
The second bound uses the union count in (1), since all those large records and the small records through $v$ are disjoint sublists of this union. In particular the small-record probabilities are bounded below independently of $\tau$.

## 3. Fractional assignments

Use a vertex for each record, and local vertices separately at every colour. At an eligible colour take the record vertex and the three actual entries there. For small $o$ also take its three vacant pairs there. For large $o$ instead take one common vertex for $o$ there, and two private padding vertices for that assignment. Every edge now has size seven. A matching respects the required conflicts since the winner conditions make sharing a vacant pair impossible between a small and a large record or between two distinct winning triples. Assign every eligible edge the weight
$$
                            w_p=(Jq^6\pi_p)^{-1}.                  \tag{5}
$$
Padding vertices may increase the size polynomially, as allowed in [crossing colours §3](crossing-colours.md).

A common large vertex has load at most $m_o B/(Jq^6 m_o)=B/(Jq^6)<1$. At a vacant pair, the load from small records is at most $B/(Jq^6)$ by (4). Padding vertices have vanishing loads. For fixed $p$ its record load is $1+o(1)$ uniformly with high probability by concentration over independent colours, since $Jq^6\pi_p\gg\tau n$.

At one actual entry $e$ and colour condition on that position being unreserved. The expected load is $\deg(e)/(Jq)\le D/(Jq)$, bounded below one with fixed slack. This load concentrates uniformly. For fixed $\tau>0$, each of its at most $3n$ summands has magnitude $O_\tau(1/n)$ and reads only $O_\tau(1)$ independent variables. Besides the other five reservations these are clocks and retention coins within two neighbourhood steps of its vacant pairs. A given other reservation is read by $O(1)$ incident records by the joint degree bounds of §1. A clock or retention coin is read by $O_\tau(1)$ incident records, since reaching it requires a vacant pair among a bounded list, each occurring $O(1)$ times at $e$. Thus exposing the $O_\tau(n)$ variables gives exponentially small tails in $n$ at any fixed tolerance by bounded differences. This works over all entry-colour pairs.

For each colour the predicted sum on any test in (3) has expectation $J^{-1}\sum_p\phi(p)$. Its deviation is $o(n^2)$ uniformly. Indeed there are $O_\tau(n^2)$ variables at that colour, each affecting $O_\tau(n)$ records by the same bounded neighbourhood argument and the individual degree bounds, so every difference is $O_\tau(1)$ by (5). Use the exponential bound on scale $n^2$. All these choices hold together with probability tending to one at fixed $\tau$ and fixed positive tolerances. Diagonalize to take $\tau\to0$ and all tolerances to zero slowly enough, keeping $\tau n\to\infty$.

## 4. Rounding and the final assignments

Divide weights by $1+o(1)$ to enforce the record capacities. Pair loads involving any record or private padding vertex are $O(1/(\tau n))$. At a common colour, pairs involving one actual entry have this bound as well by the joint degree bounds of §1, including a common large vertex by fixing one of its pairs. Distinct small vacant pair vertices have joint load $O(\tau)$ since they fix one small $o$ if compatible and each contributing weight is $O(1/n)$ by (4). There are no other nonzero pair loads.

Apply [crossing colours §3](crossing-colours.md) with the colour tests at scale $n^2$ and the counts of records incident to each actual entry or vacant pair at scale $n$. In the latter tests count every record on its true six positions even if its assignment edge uses a common large vertex. Each position misses $o(n)$ assignments, uniformly. The total unassigned count is $o(n^3)$. For these records use the colours reserved at all six positions, avoiding previous finishing conflicts and taking a least used finishing colour among those available. At least $u^6J/2-o(n)$ choices remain, and the maximum finishing load per colour is $o(n^2)$. There is no conflict with the first stage, which tested all six reservations. This proves (3).

## 5. The leading number for switches and the half case

Under the two uniform projections and $o(n^3)$ inadmissible records of [crossing six §1](crossing-six.md), retain just the admissible records having codegree at most $(\delta^2+o(1))n$ on each of the six positions, choosing the error slowly. This loses $o(n^3)$ records by the $L^1$ estimate of that note. On these records $\Delta_+,D_-\le(3\delta^2+o(1))n$. By (3), $J=(3\delta^2+o(1))n$ classes suffice, each with $(\delta/3+o(1))n^2$ switches. Their number is forced to leading order by the three actual entries per switch. This proves [crossing switch §1](crossing-switch.md) **with no assumption on $m$**. In fact if the degree bounds hold at the maximum over the initial records, no trimming is needed.

At arbitrary positive density and $N(M)=o(n^3)$, one may always take $J=(3/4+o(1))n$ for all but $o(n^3)$ records. Indeed by [half cap §1](half-cap.md) every projection is at most $1/2$ on all rectangles up to uniform additive error $o(n^2)$ in sums. At a fixed $x$, sum the excess of the codegrees $c(x,y)$ over $\deg(x)/2$ on just the $y$ with positive excess, using the rectangle on these $y$ and the label neighbours of $x$. This gives $o(n^2)$ uniformly in $x$. All but $o(n)$ values of $x$ have degree at most $(1/2+o(1))n$ by the same rectangle property. Thus on each axis pair only $o(n^2)$ sites have codegree above $(1/4+o(1))n$ with an appropriate tolerance. Trim incident records and apply (1). In this argument one uses only the one-sided half caps.

At limiting density $1/2$, these caps imply two-sided cut discrepancy $o(1)$ on all three projections. The switches leave only $o(n^2)$ original entries untouched in each retained class. Each switched table has density $2/3+o(1)$. The four individual new roles have density $1/6+o(1)$ each. They also have the **joint coloured square profile** of four independent constant densities $1/6$, in the sense of [crossing profiles §1](crossing-profiles.md), including that note's mixed tests with one original arm. To verify the hypotheses, each new role has reference $(4/3)$ times its full image indicator up to $o_{L^1}(1)$. For $p$ use the triangle $FGH$. For $r_Z$ use $GH$ times the reversal of $F$, and similarly at the other pivots. On $GH$ that reversal differs from $1-F$ in $o(n^3)$ positions by the half-density argument of [crossing uniform §5](crossing-uniform.md). Each reference therefore agrees with $1/6$ on three unary products with vanishing error by cut discrepancy. Use the catalogue of [crossing profiles §§2–4](crossing-profiles.md) in (3). These joint tests treat colours on the new roles as independently specifiable functions. They do not test equality of the four roles' switch indices across an arm pair.
