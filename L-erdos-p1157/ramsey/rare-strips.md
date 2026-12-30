# Products on a small probe set and exclusion of three-score equality

[JOINT PROOF, provisional hand proof for independent audit] We use the sign parity of [weighted glue §1](weighted-glue.md) on a longer walk. The cost of the same error is estimated in two ways according to the separation of its positions. This gives a relative Hamming radius of order $d^{2/5}$ on a set of density $d$ for each fixed positive density of the second table. The power strictly below $1/2$ matters. In §4 this removes all order restrictions in the exclusion of [axis boundary](axis-boundary.md).

**Continuation.** [Ordered conflicts §§1–5](ordered-conflicts.md) gives a shorter walk argument for ordered errors, a stretched exponential minority bound, and stronger explicit powers using a second conditional projection.

## 1. Statements

Use the half regime with $N=o(n^3)$ as in [axis probes §1](axis-probes.md). In particular $E$ is partial Latin with parts $X,Y,Z$ each of size $n$. The shadows $F,G,H$ on $XY,XZ,YZ$ have cut density $1/2+o(1)$ and signs $f,g,h$. At a common letter $y$ two different cells $(p,y,t),(p',y,t')$ have $g(p,t')=-g(p',t)$ except on $o(n^3)$ ordered pairs including repeats.

**Small probe sets.** Fix $0<\delta\le1$ and put
$$
          c_\delta=\frac{\delta}{16\cdot 10^6}
                         \left(\frac{\delta}{32}\right)^{2/5}.
$$
Take any $D\subset X$ of density $d=|D|/n$ with $\liminf d>0$, any second partial Latin table $L:(b,s)\mapsto t$ with entries in $Z$ and at most $n$ rows and $n$ columns, any signs $u_b(p),v_s(p)$ and cell scalars $\alpha_{bs}\in\{\pm1\}$. Then for all large orders
$$
 \boxed{\quad
   \#\left\{(b,s,t)\in L:
       \frac1{|D|}\#\{p\in D:g(p,t)\ne\alpha_{bs}u_b(p)v_s(p)\}
                \le c_\delta d^{2/5}\right\}<\delta n^2 .
 \quad}                                                          \tag{1}
$$
This is uniform for each fixed lower bound on $d$. It does not impose a rate of convergence to the half regime. The arbitrary label sets for the two coordinates can coincide. The fixed radius of weighted glue §2 can still be preferable for large $d$ or very small $\delta$.

**Three scores.** Assume in addition $K_\sigma^Y=o(1)$ for either one fixed sign. Write $v_*=n/(1+N/n^2)$ and $S=|Q_X|+|Q_Y|+|Q_Z|$ at a tip as in axis probes. There is **no** list of triangles with all three outer pairs missing and weights in $[0,1]$ satisfying
$$
      \sum_\tau w_\tau=\Omega(n^3),\qquad
      \max_{a,b,c}m_w(a,b,c)\le v_*^{o(1)},\qquad
                         \mathbb E_w S\to1,                       \tag{2}
$$
where $m_w$ counts the remaining weight at the tip and $\mathbb E_w$ uses the normalized list law. The conclusion is invariant under permutation of the parts. In particular any lists satisfying (2) force **all six** signed centre counts to have positive lower limits. This improves the qualification on negative orders in [joint orders](joint-orders.md). It does not supply lists satisfying (2), a lower bound on the scores after arbitrary deletion or a strict half-density gap.

## 2. A closed walk with sparse ordered conflicts

Here is a finite walk estimate used for (1). In a simple undirected graph with at most $2n$ vertices and minimum degree at least $m>0$ let $P$ be its symmetric normalized adjacency, so $P_{ij}=1/\sqrt{d_i d_j}$ on edges for degrees $d_i$. For each undirected edge $e$ specify a set of supplying edges $B_e$ of maximum degree at most $\kappa m$. This is an ordered conflict relation. There is no condition on how many first edges can use the same supplier.

Write $L_0=2n/m$ and $T_j=\sum_\ell |\lambda_\ell(P)|^j$ for $j>0$. Assume the graph is nonempty. The operator norm of $P$ is one by similarity to the simple random walk and symmetry. We have
$$
   T_2\le L_0,\quad T_{22}\ge1,\qquad
   T_j\le L_0^{(22-j)/20}T_{22}\quad (2\le j\le22),                \tag{3}
$$
by summing squared entries at each vertex and applying Hölder to the eigenvalues. For $j\ge22$ use $T_j\le T_{22}$. A closed walk of length 22 has weight the product of its 22 successive $P$ entries, and all indexed walks have weight $T_{22}$.

Fix two different slots in cyclic order, the first testing an argument supplied by the second. Reverse the walk if necessary so the forward distance from test to supplier is $1\le s\le11$. This reversal does not exchange the two roles. The total weight of walks with the indicated conflict is at most
$$
  T_{22}\begin{cases}
     \sqrt\kappa\,L_0^{1/5} & 1\le s\le3,\\
     \kappa\,L_0^{2/5} & 4\le s\le11.
  \end{cases}                                                     \tag{4}
$$

For the first bound let $B$ be the matrix of weighted paths of length $s+1$ with a conflict from their first to their last edge. It is entrywise bounded by $P^{s+1}$. With $a_i=\sqrt{d_i}$, we have $Ba\le\kappa a$ since in simple random walk the last step has at most $\kappa m$ bad choices after fixing the prefix. Also $B^\top a\le a$. Hence $\|B\|_{\rm op}\le\sqrt\kappa$ by weighted Cauchy, using
$(\sum_j B_{ij}x_j)^2\le (Ba)_i\sum_j B_{ij}x_j^2/a_j$.
Close with $21-s$ steps and use the eigenbasis of $P$ to bound $\operatorname{tr}(B P^{21-s})$ by $\sqrt\kappa T_{21-s}$. The exponent in (3) is at most $4/20$.

For the other bound fix the first oriented step $i,j$, set $e=\{i,j\}$, and write $P_e$ for $P$ with only edges in $B_e$ retained. This is symmetric with maximum row sum at most $\kappa$. Sum the remaining steps as
$$
   \sum_{ij}P_{ij}(P^{s-1} P_e P^{21-s})_{ji}
       \le\kappa\sum_{ij} P_{ij}
          \sqrt{(P^{2s-2})_{jj}}\sqrt{(P^{42-2s})_{ii}}
       \le\kappa\sqrt{T_{2s-2}T_{42-2s}} .
$$
The second bound uses $\|P\|_{\rm op}=1$ on the two square-root vectors. Now $2s-2\ge6$ and $42-2s\ge20$. At $s\le10$ the second trace is at most $T_{22}$ and the exponent from the first trace after taking square roots is at most $8/20$. At $s=11$ both traces are $T_{20}$ and the exponent is $2/20$. This proves (4).

## 3. Application to the activated table

Suppose (1) fails on a subsequence and restrict $L$ to the successful cells. Put $\varepsilon=c_\delta d^{2/5}$. For a test $y\in Y$ activate $t$ if a cell $(p,y,t)\in E$ exists with $p\in D$, and write $p_y(t)=p$ there. The table positions whose labels are active give a bipartite graph on its two input parts. Both degrees are at most $dn$ by Latin uniqueness. Its size averaged over $y$ is at least $(\delta d/2-o(1))n^2$ by the cut of $G$ on $D$ against the bounded label loads $\#L^{-1}(t)/n$.

Remove any edge whose own approximation is wrong at $p_y(t)$. Over $y$ each position loses at most $\varepsilon d n$ activations by injectivity at $t$, costing at most $\varepsilon d n^2$ edges on average. For all but $o(n)$ letters the number of ordered active label pairs violating the flip, including repeats, is $o(n^2)$ with a common error bound. Choose such a $y$ with at least $\delta d n^2/4$ edges left. This uses $d$ bounded below and $\varepsilon\le\delta/16$. Prune vertices of degree less than $m=\delta dn/16$, removing at most $2nm$ edges. The remaining graph is nonempty.

For each remaining edge $e$ take as $B_e$ those supplying edges whose label $t'$ has $p_y(t')$ in the error set of $e$. Its degree at either side is at most $\varepsilon d n$ by the two injections, first from incident edges to labels and then to probe arguments. Use (4) with
$$
     \kappa=16\varepsilon/\delta,\qquad L_0=32/(\delta d),
                    \qquad \kappa L_0^{2/5}=10^{-6}.
$$
All $22\cdot21$ ordered off-diagonal comparisons together cost at most $.462 T_{22}$. All diagonal comparisons are correct by the deletion before pruning.

For each pair of distinct slots the flip exceptions cost $o(1)$ in walk weight. For two prescribed labels there are $O(n^{20})$ indexed walks before weighting. If adjacent, choose the common vertex, forcing both other endpoints by Latin uniqueness, and choose the other 19 vertices. If disjoint, choose one endpoint per slot and the remaining 18 vertices. These counts include repetitions. Multiply by $o(n^2)$ exceptional label pairs and $m^{-22}$ per walk. Thus some walk has all comparisons correct and all flips valid.

For its 22 successive edges with labels $t_i$, the product of $g(p_y(t_i),t_j)$ over all $i,j$ is $(-1)^{231}=-1$ by the flips and the positive diagonal. For each fixed argument all vertex sign factors in the predictions cancel around the closed walk. The remaining product of the cell scalars is raised to the even power 22. This gives $+1$, a contradiction proving (1).


## 4. A fixed outer symbol and a rare minority event

We first give a row-wise consequence that does not require the entropy estimates. Assume $K_\sigma^Y=o(1)$ and take any weighted list of original occurrences
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all three outer pairs missing and with weights between zero and one. For each outer symbol $c$ of positive weight $W_c=\sum_{\tau:\,c_\tau=c}w_\tau$, take the conditional law proportional to these weights. Write $P_b p=z$ when $(p,b,z)\in E$. For an independent uniform probe $p$ set
$$
  y(c,p)=\mathbb E_{\tau\mid c}2F(p,b)g(a,P_b p),\qquad
  D_c(\eta)=\{p:g(p,c)y(c,p)<-1+\eta\},\qquad d_c=|D_c(\eta)|/n .
$$
Terms at undefined values are zero. Given $0<\rho\le1$ and fixed $0<\eta<1$, for every sequence of such lists,
$$
  \boxed{\quad
     \limsup_n\max_{c:\ W_c\ge\rho n^2}d_c
              \le (2\eta/c_{\rho/2})^{5/2}
       \quad\text{after discarding }o(n)\text{ symbols}. \quad}  \tag{5}
$$
The discarded symbols can depend on the weights. Equivalently any fixed positive excess occurs on only $o(n)$ of these symbols. This is a density-dependent estimate for the actual terminal mean, in the unconditioned probe measure.

At a fixed $c$, the records give a partial Latin table $(b,s)\mapsto t$. Indeed $s,c$ give $r$, then $r,b$ give $t$. Given $b,t$ we recover $r$, then $s$. Given $s,t$ we recover $r$ from $s,c$ and then $b$ from $r,t$. Finally $a$ is recovered from $s,t$. In particular **any two** of $b,s,t$ determine the record, even on an arbitrarily selected sublist.

For $W_c\ge\rho n^2$, put $\chi=F(p,b)$ and $W=g(p,c)g(a,P_b p)$ on activation. Each $b$ occurs at most $n$ times, so $\mathbb E_{\tau\mid c}2\chi=1+o_{L^1(p)}(1)$ uniformly by the cut of $F$. Thus
$$
 \mathbb E_{\tau\mid c,p} 1_{D_c} 2\chi(1+W)
           \le \eta d_c+o(1),                                    \tag{6}
$$
where throughout this section the notation means a conditional draw at $c$ and an independent uniform $p$. By the first equality of [centre split (3)](../centre-split.md) the pattern
$$
                    F(p,b)=F(p,s)=1,\qquad g(p,t)=\sigma
$$
forces $W=1$ up to $o(n^4)$ exceptions in total. Each costs at most one unit of list weight. Hence, after excluding $o(n)$ symbols with more than $o(n^3)$ exceptions, the conditional mass of this pattern with $p\in D_c$ is at most $\eta d_c/4+o(1)$ by (6). The sign $\sigma$ is used only in this test.

Expand eight times this mass as the expectation of
$$
             1_{D_c}(p)(1+f(p,b))(1+f(p,s))(1+\sigma g(p,t)).
$$
The six terms with one or two signs are negligible uniformly at the chosen symbols. For instance for $f(p,b)g(p,t)$ sum at fixed $t$ using the cut of $F$ with $p$-weight $1_{D_c}g(p,t)$ and $b$-weight the record weight at $b,t$, putting zero for missing entries. There are $n$ choices of $t$ and the denominator is $nW_c\ge\rho n^3$. All other terms use the same pair injectivity or the one-index load bound. This yields
$$
  \mathbb E_{\tau\mid c,p}1_{D_c}
        1_{\{g(p,t)\ne-\sigma f(p,b)f(p,s)\}}
                 \le \eta d_c+o(1).                              \tag{7}
$$
Indeed the constant and cubic terms sum to twice this error indicator on the strip. Pairwise replacement alone would not have controlled the cubic term without the forced pattern.

On any contrary subsequence in (5), pick one remaining $c$ at each order with $d_c$ above the bound by a fixed amount. In particular $d_c$ stays bounded below. Choose fixed $\zeta>0$ small enough that $2\eta+\zeta<c_{\rho/2}d_c^{2/5}$ throughout the remaining subsequence. By (7) the fraction with relative error greater than $2\eta+\zeta$ is at most $(\eta+o(1))/(2\eta+\zeta)<1/2$ for all large orders. The other entries therefore number at least $(\rho/2)n^2$ since weights are at most one, contradicting (1). This strict buffer accounts for the averaging error noted in the [round 3 audit §3](../literature/round3/rare-strips-audit.md). This proves (5).

## 5. Excluding the boundary

Assume (2). By [axis probes (1)](axis-probes.md) at exponent zero, each absolute score tends to $1/3$ in list probability. In fact the positive excess of $S$ over one tends to zero in mean, then so does the opposite excess, and equality of the ordered tests forces the three moduli to coincide. These conclusions pass to every sublist of positive original mass. The baseline in [centre split §2](../centre-split.md) gives $Q_Y\ge0$ up to vanishing mean negative part. Keep a fixed sign pattern with $Q_Y>0$ on a positive part of the list. Choose $\rho>0$ small enough and discard all $c$ with $W_c<\rho n^2$ on that sublist, losing at most $\rho n^3$ weight. The new list still has positive original mass, (2) and $W_c\ge\rho n^2$ on its support. Use this new list for both $y$ and the following posterior argument.

For specificity, the transfer from the private history is as follows. Apply [axis saturation (4)–(6)](axis-saturation.md) at zero limiting exponent and zero mean deficit with the parts $X,Z$ interchanged. The bin can be trivial, as no cap estimate is needed. The history $U$ is generated privately from the outer symbol $C$. Its prediction $u(p)=\mathbb E[g(p,C)\mid U]$ at a fresh independent uniform row $p$ satisfies
$$
        \|y(C,p)-u(p)\|_2=o(1),\qquad
                        u(p)\ \Longrightarrow\ {\rm Unif}[-1,1]. \tag{8}
$$
Indeed at zero exponent the normalized terminal informations vanish by the tip atom bound, so the two informative residuals at either fixed choice of admissible probe parameters vanish. In axis saturation (5) all three energy deficits and alignment errors vanish because the signed mean score sum tends to one. The sign for the matching at $Y$ is positive, as needed in (6). For the second assertion use both incident energies at $C$ in [axis boundary §2](axis-boundary.md) after the likelihood trimming of [private probes §2](private-probes.md). That argument is independent of the order bias and of the choice of a representation. The conditional expectation here is the original untrimmed one. Trimming costs $o(1)$ in the averaged norms and laws. These uses of the estimates allow mean deficit in (2), since only the expected sum enters the projection identity. Alternatively one can first restrict to $S\ge1-o(1)$ by convergence in probability.

Conditional on $U,p$, the true sign $g(p,C)$ has mean $u(p)$. Therefore, for every fixed $0<\eta<1$, (8) gives
$$
    \mathbb E_{C}d_C
      =\Pr\{g(p,C)y(C,p)<-1+\eta\}
            \ \longrightarrow\ \int_{1-\eta}^1 (1-x)/2\,dx
            =\eta^2/4 .                                           \tag{9}
$$
First use the prediction in place of $y$, then use (8) and the absence of an atom at the threshold. On the other hand $W_c\le n^2$ and the total mass is $\Omega(n^3)$, so the exceptional symbols of (5) have negligible probability. Thus (9) is bounded above in the limit by $(2\eta/c_{\rho/2})^{5/2}$. This fails for sufficiently small **fixed** $\eta$ after $\rho$ is fixed, proving the exclusion in §1. No test on a fresh probe was transferred to a single probe selected by an actual representation.

## 6. A positive exponent at fixed density

For every $\xi>0$ there is some $\epsilon>0$ such that under the same half and single-bit hypotheses, after arbitrary fractional occurrence deletion,
$$
 \limsup_n n^{-3}\sum_\tau w_\tau
       1_{\{ S\ge1-\epsilon,\ m_w\le v_*^\epsilon\}}\le\xi .       \tag{10}
$$
If this fails choose contrary lists for $\epsilon=1/j$ and successively large orders with mass on this event at least $\xi/2$ in $n^3$ units and all half, configuration and signed errors tending to zero. Retain the event, which cannot increase tip weights. The zero-exponent estimate of axis probes gives (2) on this diagonal sequence, impossible. A fixed multiplier on the threshold is allowed by slightly decreasing the exponent. The argument gives no effective exponent in (10). It also does not give a single positive exponent valid for arbitrarily small exception densities.


## 7. Explicit powers in the fixed-density version

[JOINT PROOF, provisional hand proof] The following parameters can replace the compactness step in §6. For $0<\xi\le1$ let
$$
   \rho=\xi/16,\quad c_*=c_{\rho/2},\quad
   r=c_*^5/2^{40},\quad b_*=r^4/2^{20},\quad \gamma=b_*^2.
$$
Here $r$ is a scalar independent of the inner row in the earlier notation. Under the assumptions of §4, in the half regime, for every fixed $C_0>0$,
$$
  \boxed{\quad\limsup_n n^{-3}\sum_\tau w_\tau
       1_{\{S\ge1-b_*,\ m_w\le C_0 v_*^\gamma\}}\le\xi.\quad}    \tag{11}
$$
In particular the exponent can be taken proportional to $\xi^{56}$. The small prefactor is explicit and is not optimized.

**A one-sided lower tail from the inverse moment.** Use the vertex law $\mu$ of a posterior occupation probability $x$ and its size-biased law $\nu=2x\mu$ from [axis stability §§2–3](axis-stability.md). If the incident energy deficit is $\lambda\le(r/80)^3$, then
$$
                         \nu([0,r))\ge r^2/24.                    \tag{12}
$$
Indeed, for $t\in[r/2,r]$ the contrary implies that the lower hinge difference from the law of density $2x$ is
$$
         \Delta(t)=t^3/3-\nu((t-x)_+)\ge t^3/3-tr^2/24\ge t^3/6.
$$
The integral of $2t^{-3}\Delta(t)_+$ is at least $r/6$, contrary to the upper bound $\lambda+8\lambda^{1/3}<r/6$ in axis stability (4). This uses only $0<r\le1$ and the given deficit bound.

**Application.** Suppose the left side in (11) exceeds $\xi$. Retain the indicated event along a subsequence of mass greater than $\xi n^3$. By axis probes (1), the sum of any two moduli is at most $.8$ outside negligible mass at this exponent. Thus the vanishing-bit baseline makes the sign at $Y$ positive except on negligible mass. Fix one of the four other sign patterns of weight at least $\xi n^3/8$ and discard $c$ of weight below $\rho n^2$. The remaining mass is at least $\rho n^3$ and all used symbols meet (5).

As in §5, take the transpose of axis saturation §§2–3. In the limiting estimates (5)–(6) there, the deficit at $C$ and the error of the terminal prediction satisfy
$$
       \lambda\le G_*=26b_*\le(r/80)^3,\qquad
       \mathbb E|y(C,p)-u(p)|^2
                 \le(\sqrt{26b_*}+2b_*)^2\le64b_* .              \tag{13}
$$
For clarity these limit statements can be read by first taking convergent subsequences at fixed probe parameters and then sending the parameters to the indicated endpoints. The trimmed posterior laws have the same limits as the untrimmed ones for continuous bounded tests at fixed parameters. The estimates of axis stability (2),(4) pass to a further weak limit of these vertex laws by continuity of each hinge and Fatou for its integrated positive part. The joint law of $(u,g(p,C))$ still samples a sign of conditional mean $u$ since this identity against every continuous test passes to the limit. The $(C,p)$-averaged law of $(y,g(p,C))$ is independent of the probe parameters. One may therefore use (12) in this joint limiting law.

With $x=(1+u)/2$, the probability of $x<r$ and $g(p,C)=+1$ is $\nu([0,r))/2\ge r^2/48$. On this event $g(p,C)y(C,p)<-1+4r$ unless $|y-u|\ge2r$. By (13) the latter exceptional probability is at most $16b_*/r^2$. This gives a limiting open-event probability greater than $r^2/64$. Hence the lower limit of the original probabilities along the chosen subsequence is at least this large. In contrast (5) at $\eta=4r$ bounds the upper limit by
$$
             (8r/c_*)^{5/2}<r^2/192,
$$
since $8^5r/c_*^5=2^{-25}<1/192^2$. This contradiction proves (11). Using only the positive true sign avoids any need for symmetry of the two tails.

## 8. Finite checks and scope

[DATA] [Checks](check_rare_strips.py) use integer-scaled powers of the simple random walk, which is diagonally similar to $P$. The exact trace calculations on 45 bipartite graphs include 135 short and 360 long bounds, 484 nonzero conflict counts, and reversal of the slot order without reversing the ordered error relation. There were 1,000 parity tests. On 114 partial Latin boards, 363 fixed-symbol tables and 5,112 signed probe expansions tested the three keys, the mixed-product error accounting and the activation identity in (6). In 525 expansions a baseline failure contributes and 4,102 have nonzero lower-order terms. The parameter inequalities passed 80 rational choices. The script does not check the asymptotic posterior argument, cut hypotheses or emergence of score saturation.

The principal inputs for (11) are the single signed baseline, the private prediction and energy bounds, and the inverse-moment comparison. No triangle-density lower bound is inferred from the test. In particular (11) only limits the simultaneous occurrence of high scores and low remaining multiplicity. Applying it to a quarter deletion would still need an independent lower bound on high scores, or an alternative bound away from saturation.

