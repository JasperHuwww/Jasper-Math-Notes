# A cap on individual matching densities in the one-pivot half regime

**Update, 2026-12-30.** [Seven switches §5](seven-switches.md) now gives a strict global one-pivot half gap on all groups. The estimates below remain separate finite or local statements.

[PROOF, provisional hand proof] We apply the primary path of [the label cube](label-cube.md) without the auxiliary row or column. The sign budget of [helper components](helper-components.md) is not required here.

## 1. Matching frequencies

Use rows and columns of equal size $n$. On a Latin table mark a set $F$ of cells, also denoting its indicator on row-column positions by $F$. For a label $s$ write $s v$ for the row matched to column $v$. Define
$$
  d_s=\mathbb E_v F(s v,v),\qquad
  \Phi=\Pr_{s,v,w}
  [ F(sv,v)=F(sw,w)=1,\ \ F(sv,w)=F(sw,v) ] .                    \tag{1}
$$
This includes coincident endpoints. For a partial table retain only true matching edges in (1), and take $F=0$ on holes.

On the group table with entry $xy^{-1}$ and $D=\{s:d_s\ge1-\lambda\}$ of density $\delta$, we have
$$
                  (1-14\lambda)\delta^8\le7\Phi
                       \qquad(0\le\lambda<1/14).                 \tag{2}
$$
In particular whenever the marked density tends to $1/2$ and the number of nontrivial matched rectangles wholly marked in this projection is $o(n^3)$, then
$$
                       \mathbb E_s(d_s-13/14)_+=o(1).             \tag{3}
$$
The label axis is the one indexing the prescribed matching. No test in another projection is needed.

Indeed under those asymptotic assumptions the position indicator has $o(1)$ cut discrepancy from $1/2$ by [half cap §§1,7](half-cap.md). For fixed $s$ average the sum of the two crossed indicators on the two marked matching endpoints. In full units the result is $d_s^2+o(1)$ uniformly, since each average is the cut test on the two sets of marked endpoints. Thus the frequency with both crossed positions unmarked equals that with both marked up to $o(1)$, in those same units. The latter is $o(1)$ after averaging over $s$. This gives $\Phi=o(1)$ and (3) follows from (2) at each fixed $\lambda<1/14$.

## 2. The odd loop

Take the seven switches of label cube §2, with each of the six letters an independent uniform group translation. With probability at least $\delta^8$ all eight labels are in $D$. Conditional on any such tuple choose $v$ uniformly and start at $(s_0v,v)$. The final pair equals the first, since the seven switches compose to $T_{s_0}$ fixing it. At each step the two matching endpoints are individually uniform given the six letters, so the probability that all fourteen are marked is at least $1-14\lambda$. We do not require the initial position marked. Nor do we require independence among the fourteen positions.

If each step on this event has unequal cross indicators, the indicator of the current pair flips seven times, impossible on a closed walk. Consequently some step contributes to (1). Before selection, at each step the label and the two matching columns are independent uniform by the relative words of label cube §3. Summing the seven costs proves (2). In the special case of a two-colouring with subcubic monochromatic count in one direction, apply the half cap to both colours and then (3) twice. Thus the mean distance of $d_s$ from the interval $[1/14,13/14]$ tends to zero for either colour.

## 3. Subrectangles

Here is a version for the setting of label cube §4. Use $k$ matching bijections on parts of size $m$ with at least $(1-\gamma)m$ disjoint genuine edges per matching. Require $d_s\ge1-\lambda$ for all selected labels, measured on **marked genuine** edges in these parts. Count $\Phi$ over these $km^2$ choices, allowing crosses at arbitrary positions with the given indicator. With $t,C,\epsilon$ as in label cube §5,
$$
       (1-14\lambda-14\epsilon-7\gamma)_+\, t^8
                        \ \le\ 7 C (m/k)\Phi .                    \tag{4}
$$
Use the seven-step loop on the exact maps, requiring each of the fourteen matching inputs to agree with its representative and to be marked there. Each costs at most $\epsilon+\lambda$ conditional on the tuple. The initial label needs no agreement test at $v$. The seven private occurrences cost at most $\gamma$ each. The same marginal bound $C/(k^2m)$ as for the seven distinguished readings in label cube §5 proves (4). In particular all costs refer only to the actual selected matched edges, even when some crossed label is unknown.

## 4. Two almost commuting families

Let $A,B$ be any linear sets of labels in a partial Latin table satisfying [helper components (1)](helper-components.md). If $\Phi=o(1)$ in the original full denominator, then
$$
                       \mathbb E_{s\in A}(d_s-13/14)_+=o(1).       \tag{5}
$$
This applies in the one-pivot half regime above, even with no other hypothesis on the host holes.

Otherwise keep only a linear subset of $A$ where $d_s\ge13/14+\eta$ for a fixed $\eta>0$. Use the bounded partitions from helper components §§2–3. Each such label has marked density at least $13/14+\eta$ on average over the column classes, in their relative units. Choose a single column class with this density for a linear subfamily, then a single image class as there. Trimming and restricting to genuine edges between the two classes cost $o(1)$ per retained label, so we may take $\lambda=1/14-\eta/2$. By helper components §4 the parameters in (4) have $t$ bounded below, $\epsilon,\gamma=o(1)$, and $k,m$ linear. The $\Phi$ on the subrectangle is $o(1)$ by its original budget and the linear sizes. All crosses read the original indicator, including at positions outside the selected matchings. This contradicts (4). Exchanging the families gives the corresponding conclusion on $B$.

These statements constrain matching densities in a hypothetical sequence. They do not prove a strict global one-pivot gap on all groups, and (2) concerns the frequency of equal crossed bits with two marked endpoints, not just four marked positions.
