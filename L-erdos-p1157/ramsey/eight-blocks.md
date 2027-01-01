# Eight independent blocks at small fibre size

[Provisional hand proof.] This uses a different local sampling hypothesis from [six steps §2](six-arm-returns.md). It permits arbitrary prescribed Latin fillings and only eight-wise independence across base cells, with an aspect restriction. It complements the unrestricted aspect ratio and twenty-wise independence in [lift profiles §8](../lift-profiles.md), which works on more general bases. Here neither uniform Latin fillings nor an external containment theorem is required.

**Update.** [Split returns](split-returns.md) and [pinched six](pinched-six.md) improve the single-axis estimates under their respective assumptions. [Six blocks](six-blocks.md) treats three relabelled axes without an aspect restriction.

## 1. Statement

Let $G$ have $m$ elements and $k$ conjugacy classes, and let $m,h\to\infty$. At each base cell prescribe **any** order-$h$ Latin table on its three incident fibres. Apply a random bijection to one prescribed axis there, with the choice of axis allowed to vary across cells. Each bijection has uniform distinct ordered pair images. The random choices at any at most eight distinct cells are mutually independent. No higher independence is assumed. Suppose
$$
                              h^2=o(k).                           \tag{1}
$$
Alternatively relabel **two** prescribed distinct axes per cell by independent such bijections, still with eight-wise independence of the block choices, and assume only
$$
                              h=o(k).                             \tag{2}
$$
A further independent relabelling inside the block is harmless.

Then with probability tending to one the joint conclusion of [pinned returns §§3–4](pinned-returns.md) holds at all three pivots. This includes the extremal count comparison at identical coverage and the finite palette result in bounded nilpotency class, on exactly seven physical vertices. The same holds for density at any threshold where the base has a positive bound. The profile comparison itself assumes no such base result.

## 2. Pinned test for one randomized axis

For the pinned statistic (1) of that note take a one-way legal name word $\lambda$ and two starting names $i,j$. Good data mean $i\ne j$ and four distinct name letters. This happens with probability $1-O(1/m)$. Then all eight base cells are different. Positions with different name letters are distinct, and at the same position the two starts give different cells by bijectivity of every preceding step. The two four-step experiments are independent. In each of them for every fixed physical word $w$, conditioning on three of the four blocks gives mean return one. Indeed the remaining single required entry has probability $1/h$ on each of the $h$ paths through those three blocks.

Write $L_i(w,w')=\mathbb E_T R_i(w)R_i(w')$ for one experiment on fixed good data. Average over two independent uniform words with the four given name letters. We always have $\mathbb E_{w,w'} L_i=1$ since the mean of $R_i$ over words equals one in every table. The following two estimates hold, with distinct roles according to the axis choices.

* If any cell in this experiment relabels a row or column, then $0\le L_i\le2$ and $\mathbb E_{w,w'} (L_i-1)_+\le 1/h$. To see this, condition on the other three cells. Follow the three fixed steps between the endpoints of the remaining cell. The return is the number of agreements of its random permutation $\pi$ with a bijection $\kappa_w$ determined by the word and those three cells. If necessary use $\pi^{-1}$, whose ordered pair law is the same. For each fixed input $t$, varying just the letter in that remaining cell makes $\kappa_w(t)$ run once through the fibre. Put $c=|\{t:\kappa_w(t)=\kappa_{w'}(t)\}|$. Equal permutation inputs in the two agreements contribute $c/h$, distinct inputs at most one by the ordered pair law. Also $\mathbb E_{w,w'}c=1$. These bounds give the assertion after averaging the conditioning.
* If all four cells relabel their pivot, then $L_i\le h/(h-1)$ whenever $w\ne w'$, and always $L_i\le h$. For different words choose a position at which they differ. Condition on all other blocks. For each pair of paths through those blocks the two needed old pivot values are prescribed. The two different physical letters give probability at most $1/(h(h-1))$, and there are $h^2$ path pairs. The general upper bound follows from $R_i\le h$ and its first moment.

In both cases $L_i\le2$ off the diagonal and $\mathbb E (L_i-1)_+=O(1/h)$, since the identical-word probability is $h^{-4}$. Thus
$$
        \mathbb E_T S_{ij}^2=\mathbb E_{w,w'} L_i L_j
                             \le 1+O(1/h).                       \tag{3}
$$
Indeed use $L_i L_j\le1+2(L_i-1)_++(L_j-1)_+$ off the diagonal and pay at most $h^{-2}$ on it. Also $\mathbb E_T S_{ij}=1$ on good data. On bad data $S_{ij}\le h$ deterministically by the first moment over words. Consequently
$$
                        \mathbb E_T\gamma=O(h^{-1/2}+h/m).
$$
This suffices in both ranges. If a second axis is randomized, condition on its permutation in these eight blocks, exposing only that local family. This preserves the required independence on the first axes. No conditioning on an entire array of extra random choices is justified by eight-wise independence.

## 3. Controlling the ordinary count

Write $\Delta=\mathcal N(T)/n^4-m$ as in bundled arms. Counting all one-way legal words gives exactly
$$
                    \Delta=m\,\mathbb E_{\lambda,i,j}(S_{ij}-1).
$$
This is nonnegative by the first moment over physical words. On good data the mean in the random experiment is zero after subtracting one. Hence $\mathbb E_T\Delta=O(h)$ already. Under (1) this gives $h\Delta/k=o(1)$ in probability.

For two randomized axes we have a better estimate. In any one block one prescribed entry has probability $1/h$ and two different prescribed entries have joint probability at most $1/(h(h-1))$. Condition on the images for the first triple. If just one randomized coordinate changes its prescribed image has probability at most $1/(h-1)$. If both change, expose one of the two new images first and use Latin uniqueness on the other. Conflicting triples have zero probability.

The eight positions in $S_{ij}$ use at most two positions per base cell with at most $3/m^2$ exceptional probability. Indeed a rectangle of names has a repeated cell only when one side collapses. Both rectangles have the same collapsing sides because their words agree. A double collapse costs $1/m^2$ by the independent names of the initial two rows and two columns of the first rectangle. In a single collapse, different starting row names give disjoint sets of cells. If the rows collapse this follows from the row names. If the columns collapse it follows from the different first columns at the common first letter. A single collapse and equal starts cost at most $2/m^2$.

Outside these exceptions apply the positive path comparison with independent uniform bijections for each block and physical pivot as in [pinned returns §2](pinned-returns.md). The factor for the entire product is at most $(h/(h-1))^4$, since at most four blocks require two different triples. This gives $\mathbb E_T S_{ij}=O(1)$ even for the bad data in §2 outside the exceptions. Explicitly, on a singleton physical letter the comparison gives a moment at most two, and with no singleton the pairing bound $3/h^2$ pays for $h^2$. On the exceptions again use $S_{ij}\le h$. We obtain
$$
                    \mathbb E_T\Delta=O(1+h/m).
$$
This suffices under (2). All ordinary-count arguments apply with the three roles permuted, by cyclically renaming the group equation and using the same fixed relabelled axes in each physical block.

Finally [bundled arms §6](bundled-arms.md) gives the crossed-slot estimates from $h\Delta=o(k)$, and §2 gives the additional estimate for the weighted vertex test. Apply [pinned returns §3](pinned-returns.md) jointly. All probability conclusions follow by Markov and a finite union bound.

## 4. Checks

[Exact checker](check_eight_blocks.py) verifies the return estimates on one randomized position at each of the three possible axes, with fixed remaining matchings, for 217,059 ordered word pairs at orders two through four. It also checks the exception implication on 151,721 projected pairs of rectangles in groups of order at most ten from the local list. Of these, 50,393 reuse a block and 5,765 use a block at least three times. The random input on distinct blocks is a hypothesis, not a conclusion of these computations.
