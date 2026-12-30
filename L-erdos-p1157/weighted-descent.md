# Weighted conditional means without a lower multiplicity cutoff

[PROOF, provisional hand proof] We use the half regime, so $E$ is partial Latin with $(1/2+o(1))n^2$ edges and $N=o(n^3)$ four-edge sets on at most seven points. Set
$$
          R=1+N/n^2,\qquad v=n/R\longrightarrow\infty .
$$
The proof uses [tip predictor §2](tip-predictor.md), [moving glue §1](ramsey/moving-glue.md), the rank reduction of [tensor descent §§3–5](tensor-descent.md) and [multiplicity gap §2](multiplicity-gap.md). The new point is a direct lower bound for the weighted pairing **during** the rank reduction, with a different dual test allowed at each step. This avoids needing a uniform numerical margin for arbitrarily thin restrictions.

## 1. Statement

Take any list of distinct triangles
$$
        (a,s,t),(x,b,t),(x,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $P_b:A_b\to B_b$ for the matching at $b$, $g=2G-1$, and use
$$
 W_\tau(p)=g(p,c)g(a,P_b p),\qquad
 U_\tau=\{p\in A_b:W_\tau(p)=-1\}.
$$
Assume the two active tests
$$
 n^{-4}\sum_\tau\sum_{p\in U_\tau}\big(F(p,s)+H(s,P_b p)\big)=o(1). \tag{1}
$$
This holds on the triangles of any symmetric graph of label pairs with negligible total unsigned reversal mass, by [adaptive triangles §7](adaptive-triangles.md). Multiplicity $m$ always counts representations of $(a,b,c)$ in the list itself. Then for **every** fixed $C>0$,
$$
        \boxed{\quad n^{-3}\#\{\tau:m\le(\log v)^C\}=o(1).\quad} \tag{2}
$$
There is no lower restriction on $m/R$. In particular this removes the lower endpoint in [multiplicity gap (1)](multiplicity-gap.md), under the two tests there. The proof works in each of the three orientations.

Suppose (2) fails. Restrict on a subsequence to at least $\delta n^3$ occurrences with $m\le M=\lceil(\log v)^C\rceil$. We can additionally insist on $|U_\tau|/n\ge\delta$ by decreasing $\delta>0$. Indeed $M R/n=o(1)$ and the two-draw activation argument at the end of [adaptive triangles §7](adaptive-triangles.md) excludes a positive sublist with $|U_\tau|/n=o(1)$ uniformly. For clarity, at any fixed $a,b$ with a list of size at least $\gamma n$, the symbol law has atoms at most $M/(\gamma n)$. The two sampled columns are almost entirely positive on the same set of $(1/4+o(1))n$ rows in mean. Jensen at an independent label forces a positive probability that both activate there. The unconditional ordered symbol-pair atoms are $O_\gamma(M/n^2)$, so repeated symbols and both-positive angles cost $O_\gamma(MR/n)$. Here $\gamma$ can be any sufficiently small fixed constant for a contrary sublist.

Drop holes $h=(a,b)$ supporting fewer than $\delta n/2$ of the remaining entries. Use a uniform surviving hole and at it a uniform entry $s$ with output $c=c_h(s)$. Denote the label list by $S_h$. There are $\Omega(n^2)$ holes. Both $(a,b,s)$ and $(b,c,s)$ have atoms $O_\delta(n^{-3})$, by the two Latin keys. Let $\pi$ denote the marginal law of $c$ and $\pi_h$ its conditional law. The law now stays fixed throughout the descent. All norms on row functions use uniform probability on the full row part, filling missing entries by zero.

## 2. Positive margin with a marked second choice

For any weights $0\le w(h,j)\le1$ on the entries put
$$
 q_h(p)=\mathbb E_{j\in S_h} w(h,j) W_{h,j}(p),\qquad
 d_h=\mathbb E_{j\in S_h} w(h,j)
$$
on $A_b$, setting $q_h$ to zero outside. Uniformly in such weights,
$$
 \mathbb E_{h,p}(q_h(p))_-=o(1),\qquad
 \lim_{\eta\downarrow0}\limsup_n
    \Pr_{h,p}\{p\in A_b,\ d_h\ge\gamma,\ q_h(p)\le\eta\}=0          \tag{3}
$$
for each fixed $\gamma>0$.

Indeed for any varying sets $V_h\subseteq A_b$, (1) gives
$$
 \mathbb E_{h,p}1_{V_h}q_h
   \ \ge\ 2\mathbb E_{h,p,j} 1_{V_h} w(h,j)
                        (1-F(p,j))H(j,P_b p)-o(1).
$$
Use $W\ge 2F-1+2(1-F)H$ outside the errors. The cut of $F$ removes $2F-1$ separately at each hole against the bounded $j$ weights, with $|S_h|\gg n$. Taking the negative set proves the first assertion. For a contrary lower-level set in the second assertion, the count on the right would vanish, whereas dropping $1-F$ leaves positive mass by the cut of $H$ and injectivity of $P_b$. Freeze $a$ on a positive fibre, converting the law to full counts using $|S_h|\gg n$ and the hole count. Use the actual partial Latin position $(b,z)\mapsto p=T_b z$ on $p\in V_{ab}$, test $j$, the mask $w((a,b),j)1_{j\in S_{ab}}$ and $H(j,z)$. Moving glue inserts $1-F(p,j)$ on positive mass, a contradiction. Bounded weights can first be thresholded at a sufficiently small fixed level. This proves (3), including uniformity by choosing contrary sequences.

In particular let $s,j$ be two independent choices given $h$, and $w=w(h,s,j)\in[0,1]$. Write $q_{hs}$ for the conditional average in $j$, keeping $s$ fixed. The same statements hold under the joint law of $h,s,p$ with $d_{hs}=\mathbb E_j w(h,s,j)$. To see this one may choose a most offending $s$ separately at each $h$ for either conclusion of (3). Thus whenever $\liminf\mathbb E w>0$,
$$
              \liminf\mathbb E_{h,s,p}1_{U_{h,s}}(p)
                                        (q_{hs}(p))_+>0 .         \tag{4}
$$
Indeed $d_{hs}$ is bounded below on positive mass, and each set in (4) has density at least $\delta$. The lower bound can depend on the positive mass in the premise. No assertion for $w$ depending also on $p$ is made.

## 3. Testing against the discrepancies

Set $\alpha=1/(8(C+1))$ and $l=\lfloor M^\alpha\rfloor$. For a fixed $D\ge1$ use real matrices $L_b(p,s)$ supported on $A_b$ in the row coordinate, with
$$
          \|L_b/n\|_{\rm op}\le M^{-\alpha},\qquad
              \mathbb E_{b,p,s} L_b(p,s)^2\le D^2               \tag{5}
$$
in full normalization. Define
$$
 b_n(D)=\inf_L \mathbb E_{h,s,p} 1_{U_{h,s}}(p)(1-L_b(p,s))_+ .
$$
We will force a contradiction from
$$
                    \lim_{D\to\infty}\limsup_n b_n(D)=0.          \tag{6}
$$
Section 5 proves (6) by minimax. Until that section assume (6).

For a map $c\mapsto Y_c$ into any real Hilbert unit ball let
$$
 (\mathcal P Y)(h)=\mathbb E_{s\in S_h}Y_{c_h(s)},\qquad
 D_\pi(Y)=\sum_{c,d}\pi(c)\pi(d)\langle Y_c,Y_d\rangle^2 .
$$
Set $c=c_h(s)$, $c'=c_h(j)$ and
$$
 w=\langle Y_c,Y_{c'}\rangle^2,\qquad
 U^L_{h,s}(p)=-L_b(p,s)g(p,c),\qquad
 I_L=\mathbb E_{h,s,j}w\langle U^L_{h,s},g_{c'}\rangle.
$$
Here $g_d=g(\cdot,d)$, whereas $U_{h,s}$ without superscript is the discrepancy set. We claim that on any subsequence with $\|\mathcal P Y\|_2$ bounded below, there is some **fixed** $D$ and a choice satisfying (5) such that
$$
                              \liminf I_L>0.                       \tag{7}
$$
Indeed $\mathbb E w\ge\|\mathcal P Y\|_2^4$ by Jensen and conditional independence. On $A_b$ the product $g(p,c)g(p,c')$ is $W_{h,s}(p)W_{h,j}(p)$. Thus
$$
 I_L=\mathbb E_{h,s,p}\left[-L_b(p,s)q_{hs}(p)+
                             2L_b(p,s)1_{U_{h,s}}(p) q_{hs}(p)\right].
$$
The first term vanishes uniformly. At fixed $h,j$, average in $p,s$ first. It is the pairing of $L_b$ against $W_{h,j}$ on rows and $w(h,s,j)1_{s\in S_h}$ on labels, with density change $n/|S_h|=O_\delta(1)$. The second term loses $o_D(1)$ on the negative part of $q$ by (3), Cauchy and $\mathbb E_{h,s,p}L_b^2=O_\delta(D^2)$. Its remainder for a minimizing $L$ is at least
$$
             2\mathbb E 1_{U_{h,s}}(q_{hs})_+ - 2 b_n(D).
$$
Now use (4) first and then (6) to choose $D$. This order lets the margin in (4) depend arbitrarily on the subsequence and the lower bound on $\|\mathcal P Y\|_2$.

## 4. The reduction of the coefficient budget

For $k\ge1$ consider the property that for every varying unit-ball feature $Z_c$ there are real coefficients $A(h,d)$ satisfying
$$
 \mathbb E_h\sum_d\pi(d)A(h,d)^2\le k,\qquad
 \left\|\mathcal P Z-\sum_d\pi(d)A(\cdot,d) Z_d\right\|_2=o(1).    \tag{8}
$$
It holds for $k_0=\lceil M^2\rceil$, with zero error for large $n$. Indeed take $A(h,d)=\pi_h(d)/\pi(d)$ on the support. Since $\pi_h(d)\le 2M/(\delta n)$, the cost is at most $2M/\delta$.

If (8) holds at $k$, put $k'=\lceil k/\sqrt l\rceil$. We claim
$$
              D_\pi(Y)\le1/k'\ \Longrightarrow\
                                 \|\mathcal P Y\|_2=o(1).          \tag{9}
$$
For otherwise use (7) for this particular feature sequence. For each $c$ put
$$
 W_c^*=\sum_d\pi(d)\langle Y_c,Y_d\rangle^4\, g_d\otimes g_d .
$$
Here $g_d\otimes g_d$ denotes the rank-one operator. Project off its first $l$ directions by $J_c$, so $\|J_cW_c^*J_c\|_{\rm op}\le\operatorname{tr}(W_c^*)/l$ and
$\mathbb E_\pi\operatorname{tr}(W_c^*)\le D_\pi(Y)$. We may replace $U^L$ by $J_cU^L$ at cost $o(1)$. In fact
$$
           \mathbb E_{h,s}\|(1-J_c)U^L_{h,s}\|^2
                         \le O_\delta(l M^{-2\alpha})=o(1)
$$
using the $(b,c,s)$ atom bound, then at fixed $b,c$ the operator norm in (5) with the row multiplier $g_c$. This projection can depend on $c$ but not on the hole in that estimate.

Temporarily discard first choices with $\|U^L\|>T$, at cost $O_\delta(D^2/T)$ in the pairing, by its mean squared norm bound. Apply (8) to $Z_d=g_d\otimes Y_d\otimes Y_d$ in the Hilbert tensor product, pairing the resulting approximation against $J_cU^L\otimes Y_c\otimes Y_c$ on the retained first choices. The conditional mean uses the original, unrestricted second law. The error costs at most $T o(1)$. Cauchy on the substituted sum bounds its magnitude by
$$
      \sqrt k\left(\mathbb E_{h,s}1_{\{\|U^L\|\le T\}}
          \langle J_cU^L,W_c^*J_cU^L\rangle\right)^{1/2}
          \ \le\ T\sqrt{k D_\pi(Y)/l}\ \le\ T l^{-1/4}.
$$
For fixed $D$, take $n$ to infinity first and then $T$ to infinity. This contradicts (7), proving (9).

To get (8) at $k'$, project any $Z$ onto the first $k'$ eigenvectors of $\sum_d\pi(d)Z_d\otimes Z_d$. Its residual has pointwise norm at most one and $D_\pi\le1/k'$ by the trace bound, hence costs $o(1)$ by (9). For each retained unit eigenvector divide the corresponding scalar feature by the square root of its positive eigenvalue to obtain orthonormal $\phi_i$ in $L^2(\pi)$. The coefficients $\sum_i(\mathcal P\phi_i)(h)\phi_i(d)$ give the projected mean with cost at most $k'$ by conditional Jensen. This argument works on every subsequence. In particular (8) has no fixed error floor from the test in (7). Only the law is kept through the iteration.

After a bounded number of steps depending on $\alpha$ we reach $k'=1$, since $l\to\infty$ and $k_j\le k_0 l^{-j/2}+(1-l^{-1/2})^{-1}$. Equation (9) applied to the constant unit feature is impossible.

## 5. Minimax on the missing entries

It remains to justify (6). If it fails, monotonicity in $D$ gives a subsequence and $D_n\to\infty$ as slowly as desired with $b_n(D_n)\ge\beta>0$. Define the bounded nonnegative array
$$
 V_b(p,s)=n^2\sum_{a:(a,b)\ {\rm retained}}
        \frac{1_{s\in S_{ab}}1_{U_{ab,s}}(p)}
             {\#\{\text{retained holes}\}\ |S_{ab}|}.
$$
Its pairing with $(1-L)_+$ in the full product measure is exactly the objective in §3. It satisfies $\|V\|_\infty\le C_\delta$ by the hole count and list lengths, and $\mathbb E VF=o(1)$ by (1). By finite-dimensional compact convex minimax applied to $\langle T,1-L\rangle$, there is $0\le T\le V$ with
$$
                \mathbb E T\ge\beta,\qquad
                \sup_{L\text{ in (5)}}\langle T,L\rangle\le C_\delta .
$$
Indeed maximizing first over $T$ gives the positive part, and $L=0$ is feasible.

Let $T_b^{\rm low}$ contain the modes with $\sigma(T_b/n)\le C_\delta M^{-\alpha}/D_n$. Then $L_b=D_n T_b^{\rm low}/C_\delta$ satisfies (5), using also the zero rows outside $A_b$. Hence $\mathbb E (T^{\rm low})^2\le C_\delta^2/D_n$. The remaining modes have rank at most $D_n^2 M^{2\alpha}$ per $b$ and normalized Frobenius norm at most $C_\delta$. Their average in $b$ has normalized nuclear norm at most $C_\delta D_n M^\alpha$, so retains all but $o(1)$ squared norm up to rank $\lceil D_n^3 M^{2\alpha}\rceil$. By slow choice this is $o(\log v)$. Consequently $\bar T(p,s)=\mathbb E_b T_b(p,s)$ has positive mass, is bounded, has $\mathbb E \bar T F=o(1)$ and is approximable to vanishing normalized squared error at rank $o(\log v)$. After constant rescaling this contradicts [multiplicity gap §2](multiplicity-gap.md) on missing cells. This proves (6) and completes the proof of (2).

## 6. Consequences for label graphs and squares

First (2) also gives $m/(\log v)^C\to\infty$ in occurrence measure, by increasing the exponent. As a result, whenever
$$
          N=O\big(n^2(\log n)^C\big)                              \tag{10}
$$
for any fixed finite $C\ge0$, **all** lists satisfying (1) have
$$
 \begin{split}
 & n^{-4}\sum_\tau |U_\tau|=o(1),\\
 &\lim_{\eta\downarrow0}\limsup_n
            n^{-3}\#\{\tau:m\le\eta n/R\}=0 .                     \tag{11}
 \end{split}
$$
Indeed $\log v\sim\log n$ and $m/R\to\infty$ in occurrence measure by (2). Given the tip, take its internal label uniformly on its own list. Apply [fresh flip (5)](fresh-flip.md) to $U_\tau$, which is fixed at that tip, using the first test of (1). On a positive contrary sublist of tips drawn proportionally to their multiplicities the marginal label atoms are $O(1/n)$ and the conditional maximum can be taken $o(1/R)$ after trimming. This proves the first assertion. The second follows by the same two-draw argument as in §1 on a contrary sublist with $m R/n\to0$. Neither part requires that the allowed label pairs contain a square.

Now write $K(S)$ for [square synchronization §1](square-synchronization.md), the **unsigned** reversal mass at label pairs in $S^2$, with full denominator $n^4$. At (10), in all three orientations and for any fixed $\rho_0>0$,
$$
             \boxed{\quad\liminf_n\ \inf_{|S|\ge\rho_0 n}
                                      K(S)>0.\quad}               \tag{12}
$$
Otherwise apply (11) to the list in [finite options (1)](finite-options.md) on a contrary subsequence. It obeys (1) by the unsigned comparison in adaptive triangles §7. Its discrepancy tends to zero by (11), contradicting finite options (2), since (10) implies $N=o(n^{5/2})$. That last step uses [coloured paths](ramsey/coloured-paths.md). Equivalently one can use finite options (8) directly against (2). The proof of (12) does not use a spectral condition, the unrestricted conclusion of [label profiles](ramsey/label-profiles.md), or the unproved insertion discussed in [real routes §4](real-routes.md).

A variant of (12) holds for the two defect graphs of finite options §1. It suffices that $rh=o(n)$ and $r=O((\log v)^C)$, with $v$ still defined from the total $N$. Use the trimmed fresh flip of [Gram window (3)](ramsey/gram-window.md) with $r$ in the first part of (11), then finite options (2) in its graph form. The symbol-pair graph counted at a common label can in this case be used in the two-draw argument with threshold $n/100$ and ordered pair count $O(nh)$. In detail, the preimages in the positive set have simultaneous probability at least $1/16-o(1)$. The contribution from distinct pairs below threshold is at most $1/100$ plus the missing-cross error. Exceptional vertices cost $o(1)$ by the single marginals, and pairs above threshold and repetitions cost $O_\gamma(Mh/n)$. Thus the second part of (11) holds there with $h$ in place of $R$.

For comparison, (12) with $R=o(\log v)$ follows already from [label profiles (1)](ramsey/label-profiles.md) and [multiplicity gap (11)](multiplicity-gap.md). Choose $A\to\infty$ with $A R=o(\log v)$. The former gives $B_g(A R)\to1$ and the latter gives $B_g(A R)\le1/2+o(1)$. The new ingredient for arbitrary fixed logarithmic powers is the repeated reduction in §4 applied without any growth assumption on $m/R$.

In particular under (10) the graphs $K_3(i,j)\le t_n$ for $t_n\downarrow0$ have no asymptotically complete induced graph on a positive fraction of the labels. For each fixed $\rho_0>0$, every such square has a fixed positive proportion of pairs with $K_3$ bounded below, since $0\le K_3\le1$. This does not imply the bipartite deletion statement of [universal switching (11)](universal-switching.md) at the larger count scale. The reversal contains six real edges and is not by itself a four-edge witness. No strict half-density gap follows here.

## 7. A simultaneous weight at general multiplicity

**Full-sequence update.** [Step transfer (2)–(3)](ramsey/step-transfer.md) and [discrepancy products (3), (12)–(16)](discrepancy-products.md) upgrade (13) below. Use the actual upper count in its first line as the weight on the entire sequence, zeroing it on the two error events. Its mass is at least $\delta^2-o(1)$ and the same weight works at every fixed exponent. The proof uses the intermediate subsequential statement **with a prescribed target set** and a second descent. The distinction between limsup and liminf in the original intermediate argument remains necessary.

There is a useful dual form even when (10) fails. Suppose a list satisfying (1) has at least $\delta n^3$ entries with $|U_\tau|\ge\delta n$ and own multiplicities at most $M$, with $M\to\infty$ and $M\le n$. For each fixed $\xi>0$, from every subsequence one can take a further subsequence on which there is a bounded array $0\le T_b(p,s)\le1$ of positive lower-limit mass with
$$
 \begin{split}
 T_b(p,s)&\le n^{-1}\#\{\tau\text{ on this sublist with }b,s
                        \text{ specified},\ p\in U_\tau\},\\
 T_b(p,s)&=0\quad\text{unless }p\in A_b,\quad F(p,s)=H(s,P_b p)=0,\\
             &\mathbb E_b\sum_{j>\lceil M^\xi\rceil}
                               \sigma_j(T_b/n)^2=o(1).
 \end{split}                                                       \tag{13}
$$

The positive lower bound here can depend on $\xi$ and the subsequence. Indeed apply §§2–4 with $\alpha=\min(\xi/4,1/4)$. On any given subsequence (6) is impossible. Take a further subsequence and $D_n\to\infty$ slowly as in §5 such that $b_n(D_n)\ge\beta$ for some $\beta>0$. Use minimax and the indicated truncation at rank $D_n^2 M^{2\alpha}$. Rescale the weight by the fixed factor $\#\{\text{retained holes}\} \min_h |S_h|/n^3$ to obtain the pointwise upper bound in (13). Zero it on the two error events from (1), at $o(1)$ cost in normalized squared norm by boundedness. The rank estimate follows by best approximation. We have used a lower bound for a limsup over $n$ at each $D$ and do not infer a lower bound for the corresponding liminf uniformly in $D$.

Here is a **full-sequence** consequence. Put $f=2F-1$, $h_0=2H-1$, and take real coefficients $u,v',w$ depending arbitrarily on $b$ with $|u|+|v'|+|w|\le C_0$, $-u-v'+w=1$. At $p\in A_b$ use
$$
     J_b(p,s)=u f(p,s)+v' h_0(s,P_b p)+w f(p,s)h_0(s,P_b p).
$$
Zero rows outside $A_b$ and columns outside the labels $s$ used in the sublist at $b$. For every fixed $\xi>0$,
$$
            \liminf_n\mathbb E_b B_{J_b}(M^\xi)>0,\qquad
            B_A(k)=\sum_{j\le\lceil k\rceil}\sigma_j(A/n)^2 .     \tag{14}
$$
This is uniform in the indicated coefficients at fixed $C_0$. Otherwise take a subsequence with the left energy tending to zero, then use (13) on a further subsequence. In full normalization $\langle T,J\rangle=\mathbb E T$ has positive lower limit. Replacing $T$ by its stated rank approximation costs $o(1)$ by boundedness of $J$. Pair each approximating matrix against $J_b$ by Cauchy after projecting $J_b$ onto its left subspace. This costs $o(1)$ by the vanishing head energy, a contradiction. In particular this applies simultaneously to the two negative single signs and the positive product sign on a matching.

For example, suppose $N=o(n^{5/2})$ and $K(S)\to0$. Fix $\xi>0$ and $\beta>0$. For every $S'\subset S$ of size at least $\beta n$,
$$
       \liminf_n\ \inf_{S'}\min\left\{B_{f1_{S'}}(R^\xi),
                              B_{h_0^\top 1_{S'}}(R^\xi)\right\}>0. \tag{15}
$$
Ignore empty ranges. Indeed $R\to\infty$ by (12), and [finite options (8)](finite-options.md) gives the sublist with $M=O(R)$ on any contrary sequence of $S'$. Use (14) with exponent $\xi/2$ and the fact that restricting rows and columns and reindexing along an injection cannot increase a singular value. The analogous assertion for the product uses the average of the heads on the individual matchings in (14). No bound on a single prescribed matching follows.

## 8. Checks

[DATA] [Weighted descent checks](code/check_codex_weighted_descent.py) tested 60 synthetic arrays with the two Latin keys, 1,798 holes and 9,114 weighted pairings, including their separate centring estimates. They retained the actual negative and deficit errors. The matrix tests included 168 projection costs, 504 comparisons after discarding large first vectors only, 60 changes of normalization and 180 spectral tests. The earlier [tensor descent checks](code/check_codex_descent.py) were rerun, including 196 conditional feature projections and 560 pairs of ordered projections. These tests cover finite calculations. They do not prove removal, limiting statements or feasibility of any contrary sequence.
