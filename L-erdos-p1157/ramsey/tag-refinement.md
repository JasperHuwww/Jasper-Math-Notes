# A colour obstruction and its repair by extra group names

[Provisional hand proof.] Small ordinary excess in the original group names does not pass to colour classes, even when the colour shadows look uniform inside every name block. The example below also gives a refinement theorem under random balanced tag assignments. The actual four-entry count can behave well despite failure of the original comparison for general pairs of tests.

## 1. Statement

Use [crossed name mixing §1](crossed-name-mixing.md) on a partial Latin table $E$ with balanced group names $G$ of order $m$, each of size $h$ on sides of order $n=mh$. Write
$$
     \delta=|E|/n^2,\quad
     \Delta=\mathcal N(E)/n^4-m\delta^8,\qquad
     k=\#\{\text{conjugacy classes of }G\}.
$$
Suppose $\Delta=o(k)$ and $k\to\infty$. Let $H$ be any fixed group of order $\ell\ge2$ dividing $h$. In each fibre on each of the three axes, assign its physical vertices independent **between fibres** uniform balanced lists of $H$ tags, with each tag appearing $h/\ell$ times. Give a physical entry of tags $\alpha,\beta,\gamma$ the colour $c=\alpha\beta\gamma$. Write $E_c$ for this colour and $\delta_c$ for its density in the original $n^2$ units.

With probability tending to one the following asymptotic statements hold simultaneously for all colours. Equivalently all listed errors tend to zero in probability in their indicated units.

1. $\delta_c=\delta/\ell+o(1)$ and
$$
       \Delta'_c=\mathcal N(E_c)/n^4-m\ell\delta_c^8=o(k).       \tag{1}
$$
This is the excess for balanced names in $G\times H$. Use the two input tags unchanged and the output tag $c\gamma^{-1}$, since $\alpha\beta=c\gamma^{-1}$. These are exact names on $E_c$. There are $k\,k_H$ conjugacy classes in the product, with $k_H$ fixed. In particular [crossed name mixing (1)](crossed-name-mixing.md) applies with error $o(1)$ on every colour **in these refined names**. This part allows bounded $h$.
2. If $\delta$ is bounded below, every colour fails both small excess and the general two-test comparison with error $o(1)$ **in the original names**.
3. If also $h\to\infty$, at each prescribed pivot
$$
          Q_i(E_c)/n^3=\ell^{-4}Q_i(E)/n^3+o(1).                 \tag{2}
$$
For a full host each side tends to $\ell^{-4}$. If $h/m^2\to\infty$ the difference of the shadow of each colour from $1/\ell$ times the host shadow has vanishing normalized cut norm inside **every** original block, simultaneously at all pivots.

The hypotheses with full hosts and large $h$ are nonvacuous by [named lifts §§1–2](named-lifts.md), for example with $G$ cyclic growing and $H$ cyclic of order four, taking sufficiently large dyadic $h$. This example does not obstruct the target of finding witnesses. It obstructs deducing the general comparison in a fixed chart from the uncoloured excess and ordinary internal cuts.

## 2. A small repeated-name population

Represent an ordinary counted diagram by a cube as in [named lifts §1](named-lifts.md). Call it exceptional if any of the three directions repeats a **group name** among its four parallel edges. Its contribution to $\mathcal N(E)/n^4$ is at most
$$
                            36\delta^8+6\Delta .                 \tag{3}
$$
For one direction use it as the output. The array $N$ of rectangle multiplicities on physical output words has
$$
          \|N-m\delta^4 1_{\mathcal P}\|_2^2\le n^4\Delta,\qquad
                           |\mathcal P|=n^4/m
$$
by [crossed name mixing (2)](crossed-name-mixing.md). The proportion of $\mathcal P$ with repeated names is at most $6/m$, since any three output names are uniform independent on this support. On this part sum $N^2$ using $(u+v)^2\le2u^2+2v^2$. The cost in the normalized units is at most $12\delta^8+2\Delta$. Permute directions in the cube, including repetitions, and sum. In particular we need no comparison of $m/h$ with $k$.

## 3. Random balanced refinement

On an ordinary nonexceptional cube all twelve tags are independent uniform since every physical vertex lies in its own axis and name fibre among the twelve. The probability of a fixed common colour $c$ is exactly $\ell^{-7}$. Indeed replace $\gamma$ by $c\gamma^{-1}$ at the four output vertices. The constraints become the ordinary cube of the group $H$, with exactly $\ell^5$ assignments by freely choosing the first rectangle inputs and one input row of the other rectangle. If the rows and columns of the first rectangle are $x,u$ and $y,v$, and the new row is $r$, the new columns are $r^{-1}xy,r^{-1}xv$ and the remaining row is $ux^{-1}r$. This checks the claim in nonabelian groups as well.

Clearly $\mathbb E\delta_c=\delta/\ell$. For every assignment of the tags $\Delta'_c\ge0$ by the support bound on the refined names. By (3),
$$
 \mathbb E\Delta'_c
      +m\ell\big(\mathbb E\delta_c^8-(\delta/\ell)^8\big)
           \le \ell^{-7}\Delta+36\delta^8+6\Delta=o(k).
$$
Both terms are nonnegative by Jensen. Markov gives (1), and since $k\le m$ the Jensen gap vanishes. For nonnegative $s,t$,
$s^8-t^8-8t^7(s-t)\ge|s-t|^8$ by expansion for $s\ge t$, and for $s<t$ by integrating $8(t^7-u^7)\ge 8(t-u)^7$ from $s$ to $t$. This gives the density assertion. Use a union bound over the fixed palette.

## 4. Failure in the old names

The old excess is exactly
$$
   \mathcal N(E_c)/n^4-m\delta_c^8
                  =\Delta'_c+m(\ell-1)\delta_c^8 .
$$
Thus the excess divided by $k$ is bounded below at fixed positive host density. The general comparison actually fails. At the output pivot use both physical cross tests equal to the indicator that the input tags are both the identity. The old block averages are exactly $\ell^{-2}$, so the proposed main term there is $\delta_c^2\ell^{-4}$. In the refined chart the same two tests hold precisely when the two starting tags and the direction tag are the identity. Hence the actual tested count in the $n^3$ denominator is
$$
                           \delta_c^2\ell^{-3}+o(1)
$$
by (1) and the refined comparison. The gap stays positive. The analogous tests work at other pivots using the cyclic convention for the refined names. The test may depend on the tags, as allowed by the general comparison.

## 5. Physical counts and internal cuts

Fix a block of the original input names, of side $h$. Each entry in it has the same output name. For prescribed refined input tags, membership in $E_c$ prescribes all three tags of the entry. Its probability is $\ell^{-3}$. Its count in the block has variance $O_\ell(h^3)$. Indeed at most $3h^3$ ordered pairs of entries share a physical vertex. For pairs sharing none, the two distinct tag draws without replacement in each part change the product probability by $O_\ell(1/h)$. Divide the count by $(h/\ell)^2$. Thus the refined block fractions are within $O_\ell(h^{-1/2})$ in expected absolute error of the original block fractions divided by $\ell$. This holds on average over refined blocks as well and works cyclically since prescribing any two tags determines the third. For $h\to\infty$ use the uniform laws of each endpoint of the base walk and telescope the two block fractions in the refined comparison. The old step is the projection of the product step, and $\delta_c^2=\delta^2/\ell^2+o(1)$. Applying the host comparison yields (2).

For a cut estimate let $F$ be the shadow difference in §1 inside one block. Its normalized four-corner product mean is nonnegative and bounds the fourth power of the normalized cut norm by two Cauchy inequalities. We claim its expectation is $O_\ell(1/h)$. Repeated rows or columns and repeated third vertices in the rectangle each cost $O(1/h)$ by Latin uniqueness. If any entry is missing the product is zero. Otherwise condition on the tags of the two rows and columns. The four required third tags are now prescribed, and the actual four tags have the balanced law without replacement, within $O_\ell(1/h)$ total variation of independent uniform tags by coupling the four sampled positions. Under independence the four centered tests have zero product expectation. This proves the claim. Sum over the three choices of pivot, the $\ell$ colours and all $m^2$ blocks. The expected sum tends to zero if $h/m^2\to\infty$, giving the simultaneous assertion.

[Finite checker](check_tag_refinement.py) counts 143,945 projected group cubes in seven tables and verifies 76 physical colour restrictions, including nonabelian tags. It checks the ordered output rule, fibre balance by construction, support bounds and the summed lower bound for old excess. The asymptotic assertions are hand proofs.

