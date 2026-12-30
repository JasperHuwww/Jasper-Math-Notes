# Local conflicts forced by a vanishing centre sign

[PROOF, provisional hand proof] The argument of [adjacent centres](adjacent-centres.md) also gives a structural result at subcubic count. Only three tests there need a rate on the faulty angles. The rate can instead be imposed as an exclusion of disjoint sets with many internal conflicts. We give the quantitative scale because a single bound on total conflicts would lose the localization.

## 1. Statement

Use $|E|=(1/2+o(1))n^2$, $N=o(n^3)$, $Y$ the output and the square-root uniform integrability hypothesis on either positive strip of $f$. Exchange $X,Z$ for the case of $h$. Write $A_b,B_b,P_b$ as in [adjacent centres §1](adjacent-centres.md). Define symmetric kernels on like vertices by setting the diagonals to zero and putting, for distinct vertices,
$$
\begin{aligned}
  w_X(x,x')&=\frac1n\sum_{b:\,x,x'\in A_b}
                  G(x,P_b x')G(x',P_b x),\\
  w_Z(z,z')&=\frac1n\sum_{b:\,z,z'\in B_b}
                  G(T_b z,z')G(T_b z',z),\\
  w_Y(b,j)&=\frac1n\sum_{x\in A_b\cap A_j}
                  H(b,P_j x)H(j,P_b x).
\end{aligned}
$$
The first two count the same angles using different endpoint pairs. The last uses a pivot in $X$. Each lies in $[0,1]$, with total at most $12N/n$ by charging the two distinct edges and the two occupied crosses to a four-edge set.

A pack at size $l$ and level $c>0$ consists of disjoint sets $D$ of exactly $l$ vertices in **one** part, covering at least $cn$ vertices of that part, each satisfying
$$
                       \sum_{x,x'\in D} w(x,x')\ge c l^2 .        \tag{1}
$$
Each such set includes $\Omega_c(l^2)$ ordered pairs each with $\Omega_c(n)$ bad pivots. A pack implies $N\ge c^2 n^2l/12$. The converse from the total alone is not used.

Suppose $K_\sigma=o(1)$ for either sign. Keep a positive mass of favourable triangles of [adjacent centres §1](adjacent-centres.md), with multiplicities within the retained family at most $M=o(n)$. Such a family exists for some $M$ by the subcubic inputs in §2 below. Define
$$
                  l=\left\lfloor\min(\sqrt n,n/M)\right\rfloor .
$$
**Then a pack at size $l$ and some fixed positive level must exist for all large $n$.** It suffices to allow $w_X,w_Z$ at size $l$ and $w_Y$ at size $\lfloor\sqrt n\rfloor$ in this assertion. The part may vary. A pack at the larger size also gives one at the smaller size by partitioning internally, as explained in §2.

In particular, at subcubic count both centre signs have positive lower limits if no such pack in any of the three kernels exists along any subsequence at a growing size. This includes, for example, the condition that for every fixed $\epsilon,\gamma>0$ one may delete at most $\epsilon n$ vertices in each part so the graph $w\ge\gamma$ on the remainder has bounded average degree, with the bound depending on $\epsilon,\gamma$. Indeed a proposed pack survives a sufficiently small deletion in the sum of its internal weights, since each deleted vertex costs at most $2l$ in that sum. Taking $\gamma$ sufficiently small leaves $\Omega(nl)$ edges above threshold, impossible at bounded average degree.

## 2. A sampling lemma

Let $w$ be any symmetric $[0,1]$ kernel with zero diagonal on $n$ vertices. Let $l\to\infty$ with $l=o(n)$. Given random data take a conditional distribution $\pi$ with
$$
                 \max_x\mathbb E\pi(x)\le C/n,\qquad
                 \max_x\pi(x)\le C/l
$$
at all data. If no packs at size $l$ of any fixed positive level exist on a subsequence, in the sense that the supremum of possible levels tends to zero there, then
$$
                    \mathbb E\sum_{x,x'}\pi(x)\pi(x')w(x,x')=o(1). \tag{2}
$$

Otherwise let the left side be at least $\eta>0$. Greedily avoid already used vertices, until their number exceeds $\eta n/(8C)$. For any current forbidden set $W$ of at most this size, replacing the kernel by zero on pairs meeting $W$ loses at most $\eta/4$ in mean by the marginal bound. Some data then give weighted sum at least $\eta/2$ on the remaining pairs. Draw $d=\lfloor\eta l/(32C)\rfloor$ independent samples at these data, increasing $C$ to at least one. Their expected total ordered weight on the remaining pairs is at least $\eta d(d-1)/2$. The expected number of repeats beyond first occurrences is at most $\binom d2 C/l$. Dropping repeats costs at most $2d$ per repeat, and removing $W$ now costs nothing by construction. Thus some set of at most $d$ distinct available vertices has weight at least $\eta d^2/4$ for large $n$. Pad arbitrarily to $l$ outside $W$ and repeat. This proves (2). Conversely a pack gives such a law by sampling a uniform member set and then a uniform vertex in it.

The same fact proves the smaller-size assertion in §1: the law from a larger pack still obeys both bounds at the smaller size. Equivalently one can split each larger set by a random partition into blocks of the smaller size with one leftover block, and keep the blocks with weight bounded below in relative units.

## 3. Where the estimates are used

Assume on a contrary subsequence the possible pack levels tend to zero in all three tests at their stated sizes. Work throughout on that subsequence.

1. The favourable mass, bounded-multiplicity exclusion and sublinear upper cutoff in [adjacent centres §1](adjacent-centres.md) use only subcubic $N$. The lower bound $Q\ge(1+d_{bs})/2-o(1)$ and the discrepancy identity use [one flat side §§4–5](one-flat-side.md). Although that note states a joint result with a quadratic hypothesis, the error there requiring the rate is in its **upper** activation bound in §3. The lower bound uses flatness for (6) there, and otherwise only the cut bounds, flips and the bounded-list reduction. Its $00$ step uses the full global switch. No activation upper bound from that note is needed.
2. In [diffuse rows §1](diffuse-rows.md), to get vanishing row mean for a diffuse marginal and conditional atoms $o(1/\sqrt n)$, the only cost requiring a rate is the chance of a repeat or two positive crosses in the conditional pair with a fresh uniform pivot. This is at most the maximum atom plus (2) for $w_X$. The argument of §§4 and 6 there gives the $O(\sqrt n)$ partner bound for rows and columns of $g$ outside an arbitrarily small deletion. The §6 change to an activated law preserves the small-atom hypothesis after its indicated trimming. Likewise apply the row proof with $f^\top$ and opposite sign matrix $h$ to estimate the partners of rows of $h$. This uses (2) for $w_Y$ at size $\lfloor\sqrt n\rfloor$. The partners of columns of $f$ itself use only singular truncation.
3. For the conditional matching norm bound of [partner rectangles §§2–3](ramsey/partner-rectangles.md), require endpoint atoms $O(1/l)$ instead of $o(1)$. In the direct activation inequality the error is bounded by the maximum atom and (2) for $w_X$ or $w_Z$. In the flipped inequality first discard activation weights below a **fixed** $\xi>0$. Normalize the weighted data on the remainder. The conditional atoms are $O_\xi(1/l)$, and the diffuse marginal follows by uniqueness at the fresh label. The total activation weight is $1/2+o(1)$, so normalization is harmless. Invoke (2) on the opposite part and undo the normalization. Send $\xi$ to zero after the limit. The restriction proof with covariance leaves uses only a bounded factor loss at fixed tolerance and the partner estimates of step 2. The exceptional triple count there costs $O_\eta(1/l)=o(1)$.
4. In [adjacent centres §§2–3](adjacent-centres.md), every independent experiment has conditional atoms $O(k/n)$ for $k=\lceil\sqrt n\rceil$ or $k$ equal to the selected median, which is at most $M$. Therefore these atoms are $O(1/l)$ including after any fixed refinement. The residual test uses the same law at each fixed $J$ before choosing a slowly growing window. The lower-family sampling in §5 there has the required bound too. The large-list argument in §6 uses only the partner estimates in step 2, the cut bounds, and the spectral truncation of $f$.

This recovers the contradiction (8)–(10) of that note. Thus the supremum over the three pack levels has positive lower limit, as asserted. No lower bound uniform in the number of kept favourable occurrences is required, beyond a fixed positive mass.

## 4. A quantitative consequence for multiplicities

Write $R=1+N/n^2$. If $R=o(\sqrt n)$, $K_\sigma=o(1)$ and the strip hypothesis holds, then on favourable occurrences $mR/n$ stays away from zero in probability, even using their own multiplicities within a common dense set of output labels. Indeed a contrary positive mass with $mR/n\to0$ uniformly can be kept with $m\le M=o(n/R)$. Here $l/R\to\infty$, contradicting the pack bound $N\ge c^2n^2 l/12$. The restricted favourable mass exists by skew and the label-pair counts on the restriction, and has the full lower comparison by inheritance.

Consequently $n^{-3}\sum m_S^2=\Omega(n/R)$ for full triangle lists on any dense output set $S$, and [prism overlap (2)](prism-overlap.md) gives $\Omega(n^5/R^2)$ ordered Latin octahedra on those labels. Repetitions cost $O(n^4)$, negligible in this range. These conclusions assume a vanishing bit and do not produce a strict density gap.


[DATA] [check_codex_conflict_packs.py](code/check_codex_conflict_packs.py) checked 24,402 subset inequalities and 10,046 witness ledger entries on 98 partial addition tables, and summed the exact sampling and repeat bounds on 19,432 ordered samples. These checks do not prove the limiting selection.
