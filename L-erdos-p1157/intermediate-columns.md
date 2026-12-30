# Local structure forced by intermediate sign correlation

[PROOF, provisional hand draft] Use the half-density regime with $o(n^3)$ boxes, the notation of [triangle correlation](triangle-correlation.md), and the single assumption $K_5(X,Z;Y)=o(1)$. Write $f_s(p)=\widehat F(p,s)$ and $g_c(p)=\widehat G(p,c)$ for columns on $X$. All norms and inner products on $X$ use uniform probability. Put $\gamma_F=\|f\|_{\rm op}$ and $\gamma_G=\|g\|_{\rm op}$ for the normalized operators. Both are $o(1)$ by cut discrepancy.

## 1. Two local requirements on the original letters

There are constants $\theta,\kappa>0$ with the following conclusions. For $s\in Y,c\in Z$ put
$$
\begin{aligned}
 L_F(s)&=\#\{s'\ne s:\langle f_s,f_{s'}\rangle\ge\theta\},\\
 N_G(c)&=\{c':\theta\le\langle g_c,g_{c'}\rangle\le1-\theta\}.
\end{aligned}
$$
Write $P_G(c)$ for the largest number of members of $N_G(c)$ whose columns have pairwise ordinary normalized Hamming distance greater than $\theta$. Then at least $\kappa n^2$ **actual** edges $(r,s,c)$ satisfy simultaneously
$$
    L_F(s)\ \ge\ {\kappa\over\gamma_G^2},\qquad
    P_G(c)\ \ge\ {\kappa\over\gamma_F^2}.                         \tag{1}
$$
The second bound requires many **separated** directions at an intermediate angle. It cannot be met just by repeating large numbers of essentially orthogonal columns, even with no rate on their maximum multiplicities.

In fact for every fixed $l$ and every such $c$ we can find $\lfloor\kappa/\gamma_F^2\rfloor$ neighbours in $N_G(c)$ with the indicated separation and a common sign vector $w$ with $\langle w,g_{c'}\rangle\ge\theta$ on the whole set and at $c$. They may be chosen so that **every** $l$ of these neighbours contain a pair with inner product at least $\theta$ when $l$ exceeds a constant depending on $\theta$. This last assertion is about large $l$ only.

## 2. Selecting the triangles

Use the notation
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
of [reverse words (5)](reverse-words.md). Count only missing outer triples $(a,b,c)$. A fixed $a,b,s$ determines the entire triangle when present. Put $w(p)=Z_p(a,b)$ at the missing cell, and put $h=\langle w,g_c\rangle$. By [triangle correlation (12)](triangle-correlation.md), $h$ is bounded away from zero in probability in the iterated-limit sense there. Indeed the central red cell $(r,s,c)$ has mass $O(n^{-2})$, and reversal carries its invariant sign $V$ to $w$ in mean Hamming distance. Also
$$
                       \mathbb E_\tau h=\mathcal R+o(1),
$$
since the central red cell has $n/4+o(n)$ moves in mean absolute error, by the common-neighbour estimate and the flip. By [signed transfer (17)](signed-transfer.md) the limsup of this mean is strictly below one. Consequently for some fixed $\delta>0$ a positive fraction of the triangles have
$$
               \delta\le h\le1-\delta,\qquad
               \langle f_s,w g_c\rangle\ge\delta/2.               \tag{2}
$$
The second inequality follows from the first up to negligible exceptions. On $F(p,s)=1$ we have $w(p)=g_c(p)$ in the averaged sense of [odd extension (2)](odd-extension.md). Thus $\langle f_s,wg_c\rangle=1-h+o_{L^1(\tau)}(1)$ by the degree of $s$.

We may restrict further to outer triples with
$$
                     m(a,b,c)\ge \xi/\gamma_G^2                   \tag{3}
$$
for sufficiently small fixed $\xi>0$, by [triangle correlation (13)](triangle-correlation.md). In imposing (2) one should distinguish the test on $h$, which is common to the entire fibre of size $m$, from the second test, which can fail at individual $s$. Discard fibres where more than half of the $s$ fail the second test while $h$ passes the first. These fibres have total mass $o(n^3)$. Retain the successful entries in the remaining fibres. Each has at least $\xi/(2\gamma_G^2)$ successful entries, still a diverging number.

## 3. Two counts with a common direction

Here is a useful elementary bound. If $v_i$ are unit vectors with $\langle v_i,v\rangle\ge\alpha>0$ for a common unit vector $v$, then in **every** sublist of size $m$ the sum of all ordered pair inner products, including repetitions, is at least $\alpha^2 m^2$. This follows by testing the vector sum against $v$. At least $\alpha^2m^2/2$ ordered pairs consequently have inner product at least $\alpha^2/2$. This also bounds the size of any sublist with no such pair of distinct indices by $2/\alpha^2$.

In each retained fibre apply the bound with $v=wg_c$, $v_i=f_s$ and $\alpha=\delta/2$. Keep just the $s$ having at least $\alpha^2 m'/4$ qualifying neighbours including themselves among the $m'$ successful entries of that fibre. At least $\alpha^2 m'/4$ entries survive. This gives the first inequality of (1), allowing for the single self-pair and choosing $\theta,\kappa$ small. The total number of remaining triangles is still $\Omega(n^3)$.

Discard holes $a,b$ with fewer than $\rho n$ remaining choices of $s$, for small fixed $\rho>0$. This discards at most $\rho n^3$ triangles. For each remaining hole let $S$ be its remaining set of $s$, writing $c_s$ for the third outer letter. The letters $c_s$ may repeat. The list $g_{c_s}$ has inner product at least $\delta$ with $w$. Thus at least $\delta^2|S|/4$ of the indices $s$ have at least $\delta^2|S|/4$ indices $s'$ with
$$
                  \langle g_{c_s},g_{c_{s'}}\rangle\ge\delta^2/2.
                                                                  \tag{4}
$$
Keep these indices as centres. For any sign vector $v$ and any $s'$ with $d(g_{c_{s'}},v)\le\delta/8$, the second test of (2) gives
$$
             \langle f_{s'},wv\rangle\ge \delta/4.
$$
Since the $s'$ at a hole are distinct, the number of such indices is at most
$$
        {16\over\delta^2}\sum_{s'}\langle f_{s'},wv\rangle^2
               \ \le\ {16 n\gamma_F^2\over\delta^2}=o(n).         \tag{5}
$$
Remove the ball of radius $\delta/8$ around the centre from the list in (4), then pick a point and remove its ball repeatedly. This supplies at least $\kappa/\gamma_F^2$ distinct neighbours at distance greater than $\delta/8$ from the centre and each other. In particular their inner products with the centre are below $1-\delta/4$. The common-vector conclusion follows by the same elementary bound on any sublist, using $v=w$. Constants can be decreased to use the same $\theta,\kappa$ throughout.

Finally there are $\Omega(n^3)$ surviving centre triangles and at most $n$ per central edge, since its remaining choice is the moving letter $t$. Thus (1) holds on $\Omega(n^2)$ original edges as asserted.

## 4. A criterion with no bound on cluster sizes

In particular each fixed odd reversal from length five on has positive liminf under the half assumptions if for each fixed $\theta>0$ the numbers $P_G(c)$ are bounded in probability over uniform $c$. More generally it suffices to have $\gamma_F^2 P_G(c)\to0$ in probability for every fixed $\theta$. Likewise $\gamma_G^2 L_F(s)\to0$ suffices. Apply the result to any subsequence with a vanishing reversal probability and use [odd extension §1](odd-extension.md). The first test works, for example, if after discarding $o(n)$ columns the $g_c$ lie in classes of ordinary Hamming diameter $o(1)$ with upper pairwise inner products $o(1)$ between classes. In this example perform the proof after removing all triangles at a discarded $c$, a loss of $o(n^3)$ by linearity. Such removal is needed since a small set of atypical columns could affect many untrimmed packing numbers.

The conclusion still leaves general half-density systems open. In particular cut discrepancy alone only bounds the relative sizes of these neighbourhoods, which does not preclude the two diverging absolute counts in (1).
