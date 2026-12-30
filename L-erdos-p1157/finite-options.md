# Extending a bounded list of alternatives at each hole

[JOINT CONSEQUENCE, provisional hand proof] We use the new [coloured paths](ramsey/coloured-paths.md) with the shared-label skew of [square synchronization](square-synchronization.md). In contrast to the two signs in [label profiles](ramsey/label-profiles.md), each hole can have an arbitrary bounded number of unrelated options. A bounded collection of incompatible tests certifies that a proposed extension cannot be made. This yields a subcubic-range improvement of [active gap](active-gap.md), including arbitrary dense squares of labels.

**Later result.** [Three-input paths](ramsey/three-input-paths.md) removes the extra rate hypothesis in (2) and (8) by a different path count. The packing method in §2 below is also used in [local discrepancy](local-discrepancy.md).

## 1. Statement

Use the half regime, so $|E|=(1/2+o(1))n^2$, $N=o(n^3)$, and $E$ is partial Latin. Write $S\subseteq Y$ for any moving set of labels with density $\rho\ge\rho_0>0$. Use full denominators. For triangles
$$
       (a,s,t),(x,b,t),(x,s,c),\qquad b,s\in S,\qquad
       F(a,b)=G(a,c)=H(b,c)=0,                                     \tag{1}
$$
use the usual matching $P_b:A_b\to B_b$ with inverse $T_b$. Define the active discrepancy
$$
  \mathcal D(S)=n^{-4}\sum_{(1)}\sum_{p\in A_b}
                  1_{\{g(p,c)\ne g(a,P_b p)\}} .
$$
No additional activation at $s$ is imposed on the testing edge. We prove
$$
          \boxed{\quad N=o(n^{5/2})\quad\Longrightarrow\quad
                    \liminf_n\inf_{|S|\ge\rho_0 n}
                          \mathcal D(S)>0.\quad}                   \tag{2}
$$

More generally it suffices to have two scales $r,h\ge1$ with $rh=o(n)$ and these two graph bounds, each allowing deletion of $o(n)$ vertices on the relevant axis before counting at any fixed threshold.

* At each fixed $\eta>0$, only $O_\eta(nr)$ distinct ordered row pairs have at least $\eta n$ common symbols with both opposite row-label cells occupied, as in [Gram window §1](ramsey/gram-window.md).
* Only $O(nh)$ distinct ordered symbol pairs $c,c'$ have at least $n/100$ common **labels** at which both opposite row-symbol cells are occupied. Denote that number of common labels by $e(c,c')$.

Use $r=h=R=1+N/n^2$ for (2), by the ordered angle charges. The second choice of orientation matters. The proof does not identify this graph with the graph at a common row.

Suppose $\mathcal D(S)=o(1)$ on a subsequence. Then $K(S)=o(1)$. Indeed at a common symbol $t$ of distinct $b,s$, orient so $x=T_b t$ is active at $s$ and $a=T_s t$ is missing at $b$, which is possible up to negligible exceptions. Complete the triangle using $c=P_s x$. A test with $p\in A_b\cap A_s$ and both reversal crosses occupied has $g(a,P_b p)=1$, while $g(p,c)=-1$ by the flip at $s$ against $g(x,P_s p)=1$. Each exceptional flip costs at most $O(n)$ lifts, and the discarded diagonals are negligible. This gives the claim, as in [reverse words (6)](reverse-words.md).

Write $H_b^0=X\setminus A_b$. For a label $s$ put $I_{bs}\subseteq H_b^0$ equal to the rows $a$ giving (1), and $c_a(s)$ for the unique resulting symbol, suppressing $b$. We shall construct a fixed finite colouring $\chi_b(s)$ of ordered pairs in $S^2$ such that, apart from $o(n^5)$ choices of $b,s,j,a,p$,
$$
 a\in I_{bs}\cap I_{bj},\quad \chi_b(s)=\chi_b(j)
           \quad\Longrightarrow\quad
                   g(p,c_a(s))=g(p,c_a(j)).                       \tag{3}
$$
This contradicts the transposed assertion of coloured paths §§1–7. The discrepancy hypothesis and unsigned statistic are invariant under exchanging $X,Z$.

## 2. At most four options in the sampling law

Use uniform eligible holes $a,b$ with $b\in S$ and at least $\rho n/8$ choices of $s$ in (1). All but $o(n^2)$ holes are eligible by square synchronization §2. Choose two independent uniform internal labels at a hole with outputs $c,c'$. Their separate $(b,c)$ and $(b,c')$ atoms are $O(1/n^2)$ by Latin uniqueness. The columns $g_c,g_{c'}$ agree on $A_b$ in mean normalized Hamming error by the discrepancy hypothesis. Whenever a fixed or moving pair set $\mathcal P\subset Z^2$ has size $o(n^2/r)$,
$$
            \mathbb E 1_{\mathcal P}(c,c')
                         \operatorname{dist}(g_c,g_{c'})=o(1).    \tag{4}
$$
This is [Gram window §4](ramsey/gram-window.md) with an arbitrary pair set in place of its Gram threshold. In detail the atoms of $(b,c,c')$ are $O(1/n^2)$. Choose $L/r\to\infty$ slowly with $L|\mathcal P|/n^2\to0$. Discard the pairs of total mass less than $L/n^2$ each. At a remaining pair the maximum atom of $b$ is $O(1/L)$. On a positive-mass restriction the marginal of $b$ is still $O(1/n)$. Apply Gram window (3) to the disagreement set and the fresh label $b$.

The second graph hypothesis and $rh=o(n)$ show that (4) applies to all high-$e$ pairs outside the deleted vertices. It applies also to the full-distance ball pairs
$\operatorname{dist}(g_c,g_{c'})\le 1/7$, after suitable deletions. To verify the count, first discard the $o(n)$ atypical-degree symbols, then remove the symbols with degree greater than $L' h$ in the second graph, where $L'\to\infty$ slowly enough that $L'rh=o(n)$. This loses $o(n)$ symbols. The proof of [active gap (4)](active-gap.md) gives a bounded independence number inside each such ball. In fact for its centre $c$, let $U=\{p:G(p,c)=1\}$. Each ball member $d$ has at least $(3/7-o(1))n$ labels $y$ with $T_y d\in U$. For two members $d,d'$ their two sets have intersection at most $(1/7+1/100+o(1))n$ if the pair is outside the graph. Indeed the missing count on $U$ is at most $(1/14+o(1))n$ for each member by the two degrees, and the two partial inverses are injective. This bound is strictly below $(3/7)^2 n$, so Jensen on an independent family of such sets bounds its size by a constant, including the diagonal contribution. Greedy independent selection now bounds the retained ball size by $O(1+L'h)$. The total pair count is $o(n^2/r)$.

Consequently there is $\alpha_n\downarrow0$ so slowly that outside vanishing resampling mass each pair either has distance at most $\alpha_n$ or has distance greater than $1/7$ and $e(c,c')<n/100$. Also outside vanishing single-draw mass,
$$
  |Y_c(A_b)|=(1/4+o(1))n,\qquad
  Y_c(A_b)=\{y:T_y c\in A_b\},
$$
by the shadow cuts and the diffuse $(b,c)$ law. On $A_b$ each such column differs from the common test $g(a,P_b\cdot)$ on $o(n)$ rows, after one further negligible loss. Use uniform tolerances for these tests by a slow diagonal.

Sample five independent choices at the same hole. With probability $1-o(1)$ all the preceding tests hold simultaneously for the samples. They cannot be pairwise farther than $\alpha_n$ on this event. Otherwise the five sets $Y_c(A_b)$ have pair intersections at most $(1/100+o(1))n$, since agreement on $A_b$ makes both crosses occupied outside the corresponding errors by injectivity. Their union would have size at least $(5/4-10/100-o(1))n>n$.

At almost every hole in the averaged sense, at most four balls of radius $\alpha_n$ therefore cover all but vanishing sampling mass. Indeed if the optimum uncovered fraction is $u$, five draws are pairwise farther than that radius with probability at least $u^4$ by successive exposure. Use centres that are sampled columns from the finite support, without imposing any relation between different holes. Assign covered draws to one centre. Discard cells of this assignment with conditional mass below $\tau_n\downarrow0$ sufficiently slowly. Off $o(n^2)$ holes each pair of remaining cells contains a pair of draws satisfying the preceding pair tests, since the total conditional bad-pair mass there can be taken below $\tau_n^2/2$. Thus two centres are within $3\alpha_n$ or farther than $1/7-2\alpha_n$. Merge connected components of the close relation, which have diameter at most $9\alpha_n$. Retain a centre in each, chosen among the original single-good draws in that component if necessary, changing distances by $O(\alpha_n)$. To justify the choice include single failures in the pair failures, also for pairs in a cell with itself.

We have obtained at most four sign vectors $w_{ba,d}(p)$ per hole, each a full column, and an assignment $d_s(a)$ on $a\in I_{bs}$ such that
$$
 \mathbb E_{b,s,a}1_{\{a\in I_{bs}\}}
             \operatorname{dist}(g_{c_a(s)},w_{ba,d_s(a)})=o(1).
                                                                    \tag{5}
$$
Here and below we include only $b,s\in S$. At exceptional or empty holes use a singleton with arbitrary sign vector. Distinct states at a hole differ on at least $n/8$ **hole** rows $p\in H_b^0$, since the good centres agree up to vanishing tolerance on $A_b$. The change from sampling to full counts is allowed by eligibility and the bound of $n$ on the number of labels at each hole.

## 3. Completing all the states with finitely many witnesses

This section works for any fixed bound $q$ on the number of states and any fixed separation $\gamma n$ on the holes between different states. Suppress $b$ in the state notation. A pair of states $d,e$ at $a,p$ is compatible if
$$
                         w_{a,d}(p)=-w_{p,e}(a).                  \tag{6}
$$
The states observed on $I_{bs}$ satisfy (6) up to $o(n^4)$ errors in $b,s,a,p$ by (5) and the shared-label skew [square synchronization (5)](square-synchronization.md). In substituting (5) the other coordinate has the full uniform denominator.

We use the following transfer from [label profiles §3](ramsey/label-profiles.md). For auxiliary indices $\xi$ in a fixed power of an $n$-set and a mark on $b,\xi,s$, let $D_{b,\xi}$ be a set of $m$-tuples of holes at $b$ independent of $s$, $m$ fixed. If the marked mass with all tuple coordinates in $I_{bs}$ is negligible, so is the marked mass without this requirement. All denominators count every free index. Indeed on a positive contrary mass insert membership for each coordinate $p$ in turn. Use the cut of $F$ to impose $F(p,s)=1$ at fixed $b,\xi$ and other coordinates, then moving glue for the position $(p,s)\mapsto P_s p$ at test $b$. The mark and previous activations use $b,s$, the tuple test uses $b,p$. This inserts $H(b,P_s p)=1$, giving membership up to negligible ordinary flip errors.

For every hole $a$ and candidate $d$ define its error fraction
$$
   e_{as}(d)=n^{-1}\#\{p\in I_{bs}:(d,d_s(p))\text{ is incompatible at }a,p\}.
$$
We claim $\min_d e_{as}(d)=o_{L^1}(1)$ on all $b,s,a$. Fix the number $q'\le q$ of states at $a$. The product of their errors counts ordered witness tuples $p_1,\ldots,p_{q'}$ of active rows, one rejecting each state. Split by the fixed finite list of states observed on these witnesses. With $b$ and witnesses fixed, the condition on $a$ that it has $q'$ states and each is rejected is independent of $s$. If $a$ is also active, at least one error of the observed assignment occurs, since its own state is rejected. This costs $o(1)$ by freeing the other witnesses. The transfer with $m=1$ removes the activation of $a$. Thus the mean product tends to zero and the claim follows by bounding below by the $q'$-th power of the minimum.

At each hole choose a minimizing state $z_s(a)$. On active holes it agrees with $d_s(a)$ apart from $o(n^3)$ errors. In fact for each pair of distinct options the fraction of active witnesses on their difference set stays away from zero in measure over $b,s,a$, by the same transfer with $m=1$ for $p$ and the separation hypothesis. This fraction is at most the sum of the two error fractions. On active holes the observed state has vanishing mean error, as does the minimizing one. The argument also shows that **every alternative** to $z_s(a)$ has error staying away from zero in measure, now on all holes.

We next show
$$
  (z_s(a),z_s(a'))\text{ is compatible on }a,a'
                    \quad\text{apart from }o(n^4)\text{ choices}. \tag{7}
$$
Suppose a positive fraction fails. Split by the two state counts and the chosen states $d,e$. On a positive subfamily every other state at either endpoint has at least $\zeta n$ rejecting active witnesses for some fixed $\zeta>0$. Choose one witness for each alternative. This gives positive full mass even after adjoining these boundedly many indices. Again split by the observed states on the witnesses. The conditions on $(a,a')$ now consist only of the two state counts, incompatibility of $d,e$, and the specified rejections of every alternative. In particular **drop** the conditions that $d,e$ were minimizing and that there were many witnesses. What remains is independent of $s$ given $b$ and the witness indices. By transfer with $m=2$, there is positive mass with both endpoints active. Their observed states either give the incompatible pair or include a rejected alternative. Every such record therefore charges an observed error at an endpoint pair or a witness pair. The other coordinates are free and the charge is negligible, a contradiction. This also covers singleton lists, which need no witnesses.

## 4. A bounded palette and the active gap

For each retained $b$, discard $s$ having too many errors in (7), with the tolerance tending sufficiently slowly to zero that the total discard is $o(n^2)$. At each $b$ the assignments on the remaining labels have the following gap in number $D$ of differing holes:
$$
                        D(\gamma n-D)\le o(n^2)
$$
uniformly. Indeed for any differing hole the options differ on at least $\gamma n$ hole tests. On the tests with unchanged states at least one assignment fails (6) whenever the two options differ there. In particular distances below $\gamma n/2$ are uniformly $o(n)$.

For clarity, the following packing proof bounds a maximal family with mutual distances at least $\gamma n/2$. Choose a fixed number $h_0$ with
$\binom q2(1-\gamma)^{h_0}<\gamma/8$. If the family has more than $q^{h_0}$ members take just $q^{h_0}+1$. At $h_0$ independent uniform test rows, the expected number of pairs of options, counted over all holes, which agree at all tests is below $\gamma n/8$. We can sample uniformly among holes, since each pair differs on at least $\gamma n$ of them. With probability tending to one the chosen assignments each have $o(n)$ compatibility errors against the sampled tests, by Markov and the fixed family size at pivots with $\Omega(n)$ holes. Pivots with fewer than $\gamma n/2$ holes need only one centre. With positive probability both the error bound and fewer than $\gamma n/4$ undistinguished pairs hold. Two assignments agree at every sampled test by pigeonhole. At each differing position their states must be undistinguished or one assignment violates (6) against a sampled test. They differ at fewer than $\gamma n/2$ positions, a contradiction.

Colour the labels $s$ at $b$ by their nearest chosen assignment, assigning any colour on the discarded pairs. Within colours the completed assignments coincide up to $o(n)$ errors, uniformly on retained labels by the gap. The overlap with the original active states and (5) now prove (3). By coloured paths this contradicts the small count and proves (2).

## 5. What a small reversal count would still need

Under (2)'s count assumption, let $K(S)=o(1)$ and $R=1+N/n^2$. There must be constants $\delta,\eta,C>0$ such that at least $\delta n^3$ occurrences in (1) satisfy
$$
      m_S(a,b,c)\le C R,\qquad
      n^{-1}\#\{p\in A_b:g(p,c)\ne g(a,P_b p)\}\ge\eta .           \tag{8}
$$
Here $m_S$ is the multiplicity in (1) before taking this restriction. By (2) the second test holds on positive mass for some fixed $\eta$. At each tip the set of mismatching rows is independent of the representation. On any contrary sublist of these tips with $m_S/R\to\infty$ uniformly and positive mass, take the label uniformly among all representations at the tip, drawing the tip proportional to $m_S$. Its conditional atoms are $o(1/R)$ and its marginal atoms are $O(1/n)$. By [adaptive triangles (2),§7](adaptive-triangles.md) almost all mismatching rows miss the selected label. This contradicts [fresh flip (5)](fresh-flip.md). Subsequence selection proves (8). Under the two graph conditions one may replace $R$ here by $r$ using Gram window (3).

In particular, on a sequence with $R=o(\sqrt n)$ it suffices for $\liminf K(S)>0$ that **no** fixed multiple of $R$ capture positive occurrence mass along a subsequence. Indeed a vanishing-count subsequence would have (8). Also $B_g(A R)\to1$ for every $A\to\infty$ on such a vanishing-count sequence by (8) and residual masks (3). The parallel [label profiles](ramsey/label-profiles.md) gives the latter spectral consequence even outside this range.

Equation (8) concerns the unmasked test. On the contrary sequence the disagreements in (8) must be almost entirely where $F(p,s)=H(s,P_b p)=0$. This proof does not force either indicator to be positive there. In particular (2) does not by itself prove a positive reversal count in that entire range or a strict occupancy gap.

## 6. Checks

[DATA] [Finite checks](code/check_codex_finite_options.py) verified the scalar margins of §2 and 875 weighted finite sampling tests, including 399 with positive mass missed by the best four centres. For $q=4,\gamma=1/8$ the sample bound in §4 permits $h_0=45$. On 1,440 arrays with at most four states per hole the tests covered 8,241 active states, 30,882 option pairs and 5,316 incompatible active endpoint pairs at the chosen states. Of these 5,307 had a full list of witnesses, including 1,841 where a charge to an observed alternative was needed. Both the distance inequality and the undistinguished-pair count held with their explicit error terms. These tests do not establish the asymptotic insertion or the path theorem.
