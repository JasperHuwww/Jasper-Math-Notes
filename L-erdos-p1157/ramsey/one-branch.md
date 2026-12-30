# One marked family and dispersion at pairs of letters

[JOINT PROOF, provisional hand proof] We use p1157 [two-path count §§1–5](../two-path-count.md) and [marked paths §§1–4](../marked-paths.md). The change in the word calculation is to interchange the last two swaps in the bottom comparison. At two swaps we can then use the scalar relation from the original unsigned statistic. This avoids changing any chosen branch and permits transport on just one positive-density family of marked middle edges. We assume global smallness of the unsigned statistic for this improvement. The original abstract marked-path obstruction has no such assumption.

## 1. Statement

Use the half regime with $N=o(n^3)$, $K_3^Y=o(1)$ and the notation of [pair centres §1](pair-centres.md). In particular $f,g,h$ are the signs on row-label, row-symbol, label-symbol pairs, and $P_b,T_b$ are the actual partial matching and inverse. Write $X_x=g(x,\cdot), Z_t=g(\cdot,t)$. We claim the following three properties are incompatible.

* There is a sublist $L\subset E$ of at least $\delta n^2$ real edges for fixed $\delta>0$. Write $J$ for its label support.
* For each $b\in J$ there is **one** permutation $\Phi_b$ from rows to symbols extending $P_b$ such that
$$
     (V_b u)(p)=-f(p,b)u(\Phi_b p),\qquad
                V_b X_x\simeq f(x,b)Z_{\Phi_b x}.                 \tag{1}
$$
This holds on the full product of $b\in J,x$, including a free vector coordinate.
* On triangles
$$
         (a,s,u),\quad (y,b,u),\quad (y,s,c)
$$
with all three outer pairs missing and **only the middle edge** $(y,b,u)$ required to belong to $L$, one has
$$
                           V_b X_a\simeq-Z_c.                     \tag{2}
$$
It suffices to impose this with $s\in J$. All errors use the full denominator, $n^3$ for a triangle before testing the vector. There is no condition on triangles whose middle edge is unmarked.

The other scalar input is
$$
       g(T_b t,P_d p)=-g(T_d t,P_b p)                             \tag{3}
$$
apart from $o(n^4)$ choices of $b,d,t,p$ with both labels real at both ends. Indeed both-positive cases count $K_3^Y$, and the both-negative mass differs by $o(1)$ by [pair centres §2](pair-centres.md). This uses the cut on the two relabelled rectangles of $g$.

## 2. Word proof without a reset

On the disjoint sum of the two function spaces use the signed involution $B_b$ acting by $V_b$ on functions of symbols and by $V_b^*$ on functions of rows. A word means its value on $X_x$ at $t$, and a swap arrow negates the value up to negligible error. As in [marked paths §2](../marked-paths.md), (1) transports either input sign vector through any fixed suffix, with an overall sign, in full product mean. A swap at either end of the remaining pair is permitted by a real angle whose middle edge is marked. Indeed the proof applies (2) only to that edge. When both ends have both real incidences we can swap directly by (3), regardless of the middle edge. Both factors in a two-letter evaluation are then real and the two minus signs cancel. The version on functions of rows is the same scalar identity with the roles of the starting and testing ends exchanged.

Use exactly the two paths and the marked crosses of [marked paths §3](../marked-paths.md), with this $L$. In particular the paths in the row-symbol graph are
$$
 x\xrightarrow{j}u\xrightarrow{o}y\xrightarrow{i}z
       \xleftarrow{d}x,\qquad
 x\xrightarrow{k}u'\xrightarrow{o}y'\xrightarrow{l}z'
       \xleftarrow{e}x,
$$
and the test paths are $t\xrightarrow{i}r\xrightarrow{o}v$ and $t\xrightarrow{l}r'\xrightarrow{o}v'$. The marked crosses are $(d,t),(e,t),(d,u'),(e,u),(y',j),(i,v'),(k,v')$. Put $w=P_j y'$ and $a=T_i v'$. The further host conditions are
$$
 H(j,u')=F(r',i)=0,\qquad F(a,k)=H(k,u)=F(r,l)=H(l,w)=1 .
$$
Here $F,H$ are always host projections. By the flips at $y'$ and $v'$ these imply additionally
$$
                         H(o,w)=F(a,o)=1.                         \tag{4}
$$
The first flip compares the two edges on $y'$ with labels $o,j$. The second compares the two edges at $v'$ with labels $o,i$. Given $y',o,j$ choose $k$ to recover $x$, leaving $t,i,l$ free. Given $v',o,i$ choose $l$ to recover $t$ through $r'$, leaving $x,j,k$ free. Thus each additional flip costs $o(n^7)$. By two-path count the retained mass is still $\Omega(n^7)$.

Use [marked paths §4](../marked-paths.md) through its first two sequences
$$
 de\to ed,\qquad
 d l o k\to l d o k\to l o d k\to l o k d,\qquad
 e i o j\to i e o j\to i o e j\to i o j e .
$$
All needed middle edges are marked, since the seven swaps use coactive marked edges at $x$, then $t,u',x$ and $t,u,x$ respectively. Expand a rightmost $d$ as $i o j$ and a rightmost $e$ as $l o k$ by (1) along the real paths. This shows that $l o k i o j$ and $i o j l o k$ have opposite values.

Keep the same operators. Compare the words by
$$
\begin{array}{ccccccc}
 i o j l o k &\to& i o l j o k &\to& i l o j o k &\to& i l j k\\
 l o k i o j &\to& l o i k o j &\to& l o i o k j &\to& l i k j .
\end{array}                                                       \tag{5}
$$
The final arrow of each row includes cancellation of the two adjacent $o$'s.

* In the top row the first swap tests $j,l$ at $y'$ with middle $(y',j,w)$ since $H(l,w)=1$. For the second swap the prefix $i$ reaches $r$ from $t$, and the suffix $j o k$ reaches $w$ from $x$. Both $o,l$ are real at both $r,w$ by the path conditions and (4). Apply (3). For the last swap the walk from $u'$ via $o,j$ to $w$ is marked and $j$ is absent at $u'$.
* In the bottom row the first swap tests $k,i$ at $v'$ with middle $(a,i,v')$ since $F(a,k)=1$. For the second swap the prefix $l o i$ reaches $a$ and the suffix $j$ reaches $u$. Both $o,k$ are real at both $a,u$ by the path conditions and (4). Apply (3). For the last swap the prefix $l$ reaches $r'$, and its walk via $o,i$ to $a$ is marked with $i$ absent at $r'$. This uses the coordinate test of marked paths §2. The suffix no longer needs to be a real path for this swap.
* Finally compare $i l j k\to l i j k\to l i k j$ at $t,x$ with marked middle edges $(r,i,t),(x,j,u)$ by $F(r,l)=H(k,u)=1$.

The error bounds use the four laws in marked paths §3. In particular for the swaps in (5) fix $o,i,j,k,l$ first, before restrictions. The two free indices $x,t$ reach their respective ends by separate permutations, even with repeated $o$. Hence at the two new applications of (3) the law on the two labels and two input vertices is dominated by the uniform law. For the other swaps and the expansions the old projection bounds are unchanged. The two sides of (5) each receive three minus signs, and the final two swaps preserve the relative sign. The original words therefore have equal values, contradicting the opposite values on the same positive mass. This proves §1.


## 3. Dispersion on pairs of letters

Continue to assume $N=o(n^3)$ and $K_3^Y=o(1)$. No global active agreement or spectral assumption is needed. Write $A_b,B_b$ for the domain and image of $P_b$. For $t\in B_b$ and a hole $a\notin A_b$ with $G(a,t)=1$, use
$$
       s=M_t a,\quad y=T_b t,\quad c_a(t)=P_s y ,
$$
where $P_s a=t$. Require the triangle valid with all three outer pairs missing. Invalid choices here cost $o(n^3)$ by the flips. Write $I_b(t,t')$ for the holes valid at both inputs. Define
$$
   d_b(t,t')=\frac1n\sum_{a\in I_b(t,t')}
                     \Pr_p\{g(p,c_a(t))\ne g(p,c_a(t'))\}.
$$
Then
$$
 \boxed{\quad\lim_{\eta\downarrow0}\limsup_n
    n^{-3}\#\{(b,t,t'):t,t'\in B_b,\ d_b(t,t')\le\eta\}=0.\quad}  \tag{6}
$$
This is a statement on pair averages across the common holes. It is not a lower-tail conclusion about a single pair of draws at a single hole.

**A graph observation.** Given graphs $D_b$ on $n$ vertices with $\sum_b|D_b|\ge\delta n^3$ counting ordered pairs, along a subsequence there are sets $U_b$ with $\sum_b|U_b|\gg n^2$ such that all but $o(n^3)$ pairs from these sets (summed over $b$) have at least $\kappa n$ common neighbours in $D_b$ for fixed $\kappa>0$. All selected vertices have positive degree. Empty sets are allowed.

Here are details. Use the rows $h_{bt}=1_{D_b(t)}$ in probability $L^2$. A positive fraction of $b,t$ have degree at least $\delta n/2$. Project first on the constant vector. For the residual vectors use the conditional covariance argument of [weighted tests §1](weighted-tests.md) at fixed $b$, averaging eigenvalues over $b$. Choose a slowly growing cutoff $s_n$ such that the correlations beyond it are $o(1)$ in mean absolute value over $b,t,t'$ by (2) there. For fixed small $\epsilon=\delta/16$, take a fixed head large enough that discarding residual middle vectors of norm above $\epsilon$ loses less than half the positive fraction. At each $b$ keep a largest class of the remaining high-degree vertices, grouped by the projection including the constant and fixed head in a net of radius $\epsilon$. This gives the required total size since the net sizes are bounded. For two projections in one class their inner product is at least $(\delta/2)^2-2\epsilon^2$ by polarization. The middle costs at most $\epsilon^2$ and the tail correlations vanish in mean, proving the observation with $\kappa=\delta^2/8$. Discard sets of size below $\rho n$ for sufficiently small fixed $\rho>0$ without losing the positive total lower bound.

Suppose (6) fails. Along a subsequence use the graphs of pairs with $d_b\le\eta_n\to0$ and positive total density. Apply the observation on the full sets of symbols, with isolated vertices outside $B_b$. For almost all $(b,t,t',a)$ with $t,t'\in U_b$ and $a\in I_b(t,t')$, at least $\kappa n/3$ common neighbours $u$ give valid triangles at $a$. Indeed their set before requiring $G(a,u)=1$ is fixed at $b,t,t'$, so cut gives half its size up to $o(n)$ in absolute mean over $a$, uniformly. Invalid triangles have cost $o(n^5)$ before averaging in $u$ and dropping exceptional tuples. For every valid such $u$ the column distance at $a$ for $t,t'$ is at most the sum of those for $t,u$ and $u,t'$. Each of the latter distances occurs at most $n$ times over the unused input. Summing and dividing by $\kappa n/3$ proves
$$
                         \sum_b\sum_{t,t'\in U_b}d_b(t,t')
                              =o(n^3).                            \tag{7}
$$

## 4. Constructing the single permutation

Use just labels with $|U_b|\ge\rho n$ as retained above, and mark the real edges there with symbol in $U_b$. We give the rounding and transport details. The number of valid $t\in U_b$ per hole $a,b$ is $|U_b|/2+o(n)$ in mean absolute error over the holes, by cut on $G$. On the symbol side the analogous count at $b,c$ is the same in mean over symbol holes. Indeed for fixed $b,t$ the map $a\mapsto c_a(t)$ is injective and its range agrees up to negligible aggregate error with the $c\notin B_b$ satisfying $G(T_b t,c)=1$ by [synchronization §1](synchronization.md). Apply the cut on the image $T_b U_b$.

For each hole let $w_{ab}$ be the coordinatewise majority of $Z_{c_a(t)}$ over the valid selected $t$. Then on the selected triangles
$$
                              w_{ab}\simeq Z_{c_a(t)}
$$
by (7), the typical linear number of choices and the fact that the minority proportion is at most the probability of disagreement for two independent draws. For fixed $b$ give each occurrence of $(a,c_a(t))$ weight $2/|U_b|$. The row and column sums have total absolute deviation $o(n^2)$ from one over the indicated holes. Delete pairs having more than a slowly vanishing distance from $w_{ab}$, then trim excess weight over one in each row and column. The total loss is $o(n^2)$. The support of the remaining fractional matching has a matching at least as large as its weight, by bipartite matching integrality. Complete on the unused holes arbitrarily, and extend the real matching, giving permutations $\Phi_b$ with $Z_{\Phi_b a}\simeq w_{ab}$ on the holes.

At two real rows the skew relation in (1) is the ordinary flip. At a hole $a$ and an active test $p$ use the first test of [reverse words (6)](../reverse-words.md). For $s=M_t a$ with $t\in U_b$ valid there, it gives
$$
           F(p,s)=1\quad\Longrightarrow\quad
                    g(p,c_a(t))=g(a,P_b p)
$$
apart from $o(n^4)$ choices. The left column may be replaced by $w_{ab}$ at the same aggregate cost. At each typical hole the $s$ form a set of size at least $\rho n/3$ by the count above and injectivity. For all but $o(n)$ test rows uniformly at that hole, at least $\rho n/8$ of these labels are active by cut on $F$. Thus $w_{ab}(p)=g(a,P_b p)$ on active tests apart from $o(n^3)$ errors. This obtains all the active agreement used here **after** the common representative has been chosen.

At two holes $a,p$ choose the same $t\in U_b$ giving valid triangles. In (3) take the labels $d=M_t a,e=M_t p$, symbol $t$ and row $y=T_b t$. Both labels are real at both ends since $P_d y=c_a(t), P_e y=c_p(t)$. Thus directly
$$
                       g(p,c_a(t))=-g(a,c_p(t)).                  \tag{8}
$$
There is no loss of normalization. The tuple $(d,e,t,y)$ recovers $a,p$ and $b$. This proves [synchronization (3)](synchronization.md) under global smallness of the unsigned count alone, before restricting to $U_b$. The common choices number $|U_b|/4+o(n)$ in mean absolute error by two successive cut estimates on $G$ at fixed $b$ and the flip exceptions. The test row is free before imposing the second triangle. Thus all errors descend in full mean. At a selected triangle, (1) at its hole gives (2) by the majority approximation. The mark has positive lower density, contradicting §1 and proving (6).

## 5. Arbitrary one-sided prediction and a local two-product alternative

Under exactly the assumptions of §3, let $Q_{b,t'}(a,p)$ be **any** signs. For $t,t'\in B_b$ put
$$
   e_b(t,t')=\frac1n\sum_{a\in I_b(t,t')}
                \Pr_p\{g(p,c_a(t))\ne Q_{b,t'}(a,p)\}.
$$
Then $e_b$ stays away from zero in probability as in (6), uniformly in the choice of these arrays. Otherwise a directed graph of low-error pairs has positive density in the $b,t,t'$ denominator. The graph observation applies to its outgoing rows. At a common neighbour $u$ the two column predictions both use the same $Q_{b,u}(a,p)$. Therefore exactly the argument for (7) gives vanishing $d_b$ in mean on a positive subfamily, contradicting (6). This argument also allows a bounded list of predictors with the best chosen on the whole pair, by retaining a positive-density choice. In particular one may predict the product of the two columns by any prescribed signs depending on $b,t',a,p$, by absorbing the second column into the predictor.

Even when the choice is made **separately at each common hole**, we have the following two-product exclusion. Write $\Delta$ for normalized Hamming distance in the row coordinate $p$ and $f_b=f(\cdot,b)$. Put
$$
       h_{b,t,t',a}(p)=g(p,c_a(t))g(p,c_a(t')) .
$$
Then the statistic
$$
 \boxed{\quad \frac1n\sum_{a\in I_b(t,t')}
        \min\{\Delta(h_{b,t,t',a},1),\Delta(h_{b,t,t',a},f_b)\}
                  \quad}                                        \tag{9}
$$
stays away from zero in probability in the same sense. Indeed suppose it tends to zero on a dense family of triples $b,t,t'$. Choose the minimizing bit at each $a$. By (8) at both letters, $h_{b,t,t',a}(p)=h_{b,t,t',p}(a)$ up to $o(n^5)$ errors for $a,p$ in the common set. Since both are holes, different minimizing bits force an approximation or symmetry error. The common set has size $n/8+o(n)$ in absolute mean on eligible triples by two cut estimates and the flip exceptions. Hence the minority bits have negligible total mass. Replace by a single bit on each triple. Along a subsequence one choice of bit gives positive density and vanishing mean error there, contrary to the preceding prediction result. This proof uses neither a prior global two-product dichotomy nor the positive lower bound on mean resampling distance.

## 6. Finite accounting

[DATA] [check_weighted_tests.py](check_weighted_tests.py) symbolically traces all 13 marked swaps and both scalar swaps, with exactly the two extra real incidences in (4) and no branch reset. It checks the recovery of $a,p,b$ from the four indices of (8) on 19,387 common-hole choices, relaxing the requirement of missing outer pairs since only injectivity and the two real crosses are needed for that calculation. The same script checks the pointwise cut error and the reindexings of [weighted tests §2](weighted-tests.md) at 4,544 positions. Seed 1157309. No formal certification.

