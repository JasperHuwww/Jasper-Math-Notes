# Approximate products for a fractional matching

[PROOF, provisional, priority independent review] This is an elementary variant of the marking argument of [paired rounding §2](paired-rounding.md). It gives relative control on small disjoint lists even when the prescribed weights are extremely small. No novelty claim is made for this rounding statement.

## 1. Statement

Let $r\ge2$ and $k\ge1$ be fixed. Take a finite hypergraph with indexed edges of sizes from two through $r$, allowing parallel edges. Give the edges nonnegative weights $w_e$ with vertex sums at most one and distinct vertex pair sums at most $\xi$. There is a distribution on matchings $M$ with
$$
     \Pr(A\subseteq M)=(1+o_{\xi\to0}(1))\prod_{e\in A}w_e          \tag{1}
$$
uniformly on all vertex-disjoint lists $A$ of at most $k$ distinct edges. Every edge of zero weight is omitted. The relative error depends only on $r,k,\xi$. We do not require a minimum degree or a bound on the number of vertices. In particular one may arrange (1) with relative error tending to zero for every fixed list size along a sequence $\xi\to0$ by a slow diagonal.

## 2. Procedure

Fix $p>0$ and an integer $t\ge1$. Start with weights $u_e=w_e$. Repeat $t$ rounds, indexed from zero.

* At each live vertex $i$ add a temporary singleton of weight one minus its current degree. Mark each real edge and each temporary singleton independently with probability $1-\exp(-p u)$ for its weight $u$. Accept a marked real edge exactly if it meets no other mark. Remove all vertices of all marks, even in collisions. Discard all temporary singletons.
* Restrict to the surviving edges and boost each by $\exp(p(|e|-1))$. Let $d_i$ be the resulting real degree **before** trimming. Multiply the weight of each surviving edge by $\prod_{i\in e}1/\max(1,d_i)$.

The accepted edges form a matching. The degree cap is restored at each step, and every distinct pair sum is at most $\Xi=\exp(ptr)\xi$ throughout. A single real edge has weight at most $\Xi$. First keep $p,t$ fixed while $\xi\to0$.

## 3. A prescribed schedule and its likelihood

Fix a disjoint list $A$ of positive weights and prescribe the acceptance round $j_e$ of every member. In round $j$ let $B$ be the union of the edges with $j_e\ge j$. In an auxiliary process force all marks incident with $B$ to be absent except that every scheduled edge with $j_e=j$ is marked. All other marks have their original independent laws for the current weights. This keeps future scheduled edges alive. In the actual procedure the schedule event is exactly the intersection of these requirements, since even an unaccepted mark kills its vertices.

Write $D_B$ for the total weight of edges and temporary singletons meeting $B$ at the start of the round. The conditional probability of the requirement at this step, evaluated on the auxiliary history, is
$$
              \exp(-pD_B)\prod_{e:j_e=j}(\exp(pu_e)-1),\qquad
          |B|-\binom{|B|}{2}\Xi\le D_B\le |B|.                   \tag{2}
$$
The inequality follows by counting incidences with the pair correction. The probability of the entire schedule is the expectation in the auxiliary process of the product of (2) over the rounds. This follows by successively expanding the probabilities of the marks outside the forced stars. Conditioning on future requirements in a single step would generally change those probabilities.

## 4. Trimming at a protected vertex

Work in the auxiliary process conditional on the past. For $i$ in an edge scheduled strictly later, its expected positive excess $\mathbb E(d_i-1)_+$ is $O_{r,k,p}(\sqrt\Xi)$ for $\Xi\le1$.

Indeed the current weight through $i$ of real edges meeting $B\setminus\{i\}$ is at most $|B|\Xi$. Even after boosting it contributes at most $\exp(pr)|B|\Xi$. For every other edge $f$ through $i$, survival means no mark of a star outside the forced family meets $f\setminus\{i\}$. The weight of this forbidden union is $|f|-1+O_{r,k}(\Xi)$, by the singleton padding, subtracting pair intersections with $B$ and among these outside vertices. Its survival probability thus cancels the boost up to $1+O_{r,k,p}(\Xi)$. This gives the upper bound $1+O_{r,k,p}(\Xi)$ on the mean degree.

For the variance of the latter sum, ordered pairs of incident edges sharing a vertex other than $i$ have total product weight at most $\sum_{l\ne i}d_{il}^2\le r\Xi$, using the current real pair sums $d_{il}$ before this step. This includes equal edges. For two remaining edges disjoint off $i$, the two forbidden unions intersect in weight at most $r^2\Xi$. Their survival covariance is at most $\exp(pr^2\Xi)-1$, by independence of the marks outside the forced family. After the bounded boosts the variance is $O_{r,k,p}(\Xi)$. Cauchy and the deterministic bound for the excluded edges give the assertion. This argument also covers rounds with no scheduled mark.

## 5. Summation

At its prescribed round an edge has weight
$$
              u_e=w_e\exp(pj_e(|e|-1))\,Z_e
$$
where $Z_e$ is the product of its earlier trimming factors. Each factor is in $[0,1]$ with loss at most $(d_i-1)_+$. Thus $\mathbb E(1-\prod_{e\in A}Z_e)=O_{r,k,p,t}(\sqrt\Xi)$ by §4, with no division by a small edge weight. Use (2), $\exp(pu)-1=pu(1+O_p(\Xi))$ and $\sum_j|B_j|=\sum_e(j_e+1)|e|$. The schedule probability is
$$
 (1+O_{r,k,p,t}(\sqrt\Xi))\prod_{e\in A}
                    w_e p\exp(-p|e|)\exp(-pj_e).
$$
Different schedules are disjoint. Summing gives the factor
$$
             p\exp(-p|e|)\frac{1-\exp(-pt)}{1-\exp(-p)}
$$
per edge, in addition to $w_e$ and the uniform relative error. Take $p$ small, then $t$ large at this $p$, then $\xi$ small. This proves (1).

In fact for fixed $r,k$ the relative error can be taken $O_{r,k}(\eta)$ if $0<\eta<1/2$ and $\xi\le\eta^{r+6}$. Take $p=\eta$, $t=\lceil\log(1/\eta)/\eta\rceil$. Then $\Xi\le e^r\eta^6$, the constants in §4 are bounded for $p\le1$, and the losses in (2) and in trimming are $O_{r,k}(pt\Xi+p\Xi+t\sqrt\Xi)=O_{r,k}(\eta)$ for sufficiently small $\eta$. For the remaining compact range of $\eta$ the empty matching suffices on enlarging the constant.

This proof concerns selected bounded lists in the original hypergraph. An intersection of the prescribed edges may force probability zero. No independence for a growing list with fixed error is asserted.

## 6. Additive control for many linear tests

Suppose now that there are $O(n^2)$ vertices and $\xi=o(1)$. Choose in advance any $\exp(o(n^2))$ real tests $f$ on the indexed edges, bounded by one in absolute value. For the procedure in §2 with a slow choice of parameters, with probability tending to one
$$
          \sup_f \left|\sum_{e\in M} f(e)-\sum_e w_e f(e)\right|
                           =o(n^2).                              \tag{3}
$$
This is an additive estimate at the global scale. It does not assert relative concentration for small totals. One can retain (1) at the same time. Only (3) will be needed for [colour transfer](matching-colours.md).

To prove this fix $p,t$ first. For each round, condition on the past. Changing one mark changes the sum of any test on the real edges accepted in this round by at most $r+1$. Only the changed edge and other isolated marked edges meeting it can contribute to the change, with those other edges disjoint. The boosted surviving weighted test sum **before trimming** changes by at most $r\exp(pr)$, since each affected edge meets the changed mark. In both cases the sum of the marking probabilities is at most $p$ times the number of vertices.

Here is the conditional tail estimate. Expose the independent marks one by one in the Doob martingale of either sum. At a mark of probability $a$ the increment is a centered Bernoulli times a predictable difference of conditional means of modulus at most the corresponding bound $B$. For $|\lambda|B\le1$ its conditional exponential moment is at most $\exp(2\lambda^2 a B^2)$ by Taylor expansion. Iteration and the two signs of a sufficiently small fixed $\lambda$ give tail at most $2\exp(-c n^2)$ at any fixed positive error times $n^2$, uniformly in the history. This permits all tests, also split by edge size, at every one of the fixed rounds.

For a real edge of size $l$ the incident mark weight, including padding, is $l+O_r(\Xi)$. Its expected contribution to the boosted surviving weight is $(e^{-p}+O_{r,p}(\Xi))u_e$. Its acceptance probability is
$$
       \exp(-pl+O_{r,p}(\Xi))(\exp(pu_e)-1)
                          =(p e^{-pl}+O_{r,p}(\Xi))u_e.
$$
The total loss in trimming is at most the sum of the pretrim positive degree excesses on surviving vertices, by charging $d_i(1-1/\max(1,d_i))$ at each vertex. Conditional on survival at a single $i$ we force no marks meeting $i$. The proof of §4 with $B=\{i\}$ gives expected excess $O_{r,p}(\sqrt\Xi)$. Hence the total loss in all rounds is $o(n^2)$ in probability, common to every test.

It follows inductively that the size-$l$ weighted sum at the start of round $j$ is $e^{-pj}$ times its initial value up to $o(n^2)$ in probability uniformly over the tests. The total accepted sum on that size has the factor in §5 up to the same additive error. Choose parameters afterwards as in §5 and take a slow diagonal. This proves (3). No tail bound on the trimming loss was used in the union bound.
