# Rounding with a prescribed family of observables

[PROOF, provisional hand proof] We refine [crossing trades §6](crossing-trades.md) and [crossing cycles §5](crossing-cycles.md). In addition to cardinality we preserve fractional predictions simultaneously on any family of $\exp(o(N))$ bounded linear tests. We only need the small pair-load regime. No enumeration theorem on random designs is used.

## 1. Statement

Let $N\to\infty$ be a scale. Consider $d$-uniform multihypergraphs on $O(N)$ vertices, with $d\ge2$ fixed. The weights $w_e\ge0$ obey
$$
      \sum_{e\ni v}w_e\le1,\qquad
      \xi=\max_{v\ne u}\sum_{e\supset\{v,u\}}w_e=o(1).
$$
Parallel edges are counted separately. In particular every weight is at most $\xi$. For any prescribed $\exp(o(N))$ functions $a(e)$ of absolute value at most one there is a matching $\mathcal M$ with
$$
 \boxed{\quad\sup_a\left|\sum_{e\in\mathcal M}a(e)
                  -\sum_e w_e a(e)\right|=o(N).\quad}              \tag{1}
$$
Always include the constant one. Functions can depend on the input multihypergraph and its weights. A constant bound in place of one is harmless, as are complex tests by taking two real components.

## 2. A concentration estimate

For independent Bernoulli variables of parameters $p_i$ with $\sum_i p_i\le K N$, let $Z$ be a function changing by at most $L$ when any one variable is toggled. For each fixed $\eta>0$ the chance that $|Z-\mathbb E Z|>\eta N$ is at most $2\exp(-c_{\eta,K,L}N)$. Indeed reveal the variables in order. A difference of successive conditional expectations is $(X_i-p_i)b_i$ where $|b_i|\le L$ is determined by the past. Thus for $0<t\le1/L$ its conditional exponential moment at either sign of $t$ is at most $\exp(t^2L^2 p_i)$ by $\exp(u)\le1+u+u^2$ on $[-1,1]$. Iterate and choose a sufficiently small fixed $t$. In particular the deviations are $o(N)$ simultaneously for all the tests by the union bound and a slow diagonal. This conditional argument also works after any fixed preceding history with the same uniform bounds.

## 3. One round

Fix $0<\alpha<1/(2d)$ and $q=1-\alpha$. In a round propose edges independently with probabilities $\alpha w_e$, and add every isolated proposal to the matching. Remove all vertices of proposals, with independent extra vertex coins chosen to make each survival probability exactly $q$. Multiply surviving weights by $q^{1-d}$ and trim excess loads as in [crossing trades §6](crossing-trades.md).

For $|S|\le 2d$, the conditional probability of joint survival given the state at the beginning of the round is
$$
       q^{|S|}\prod_{e:\,|e\cap S|\ge2}
           (1-\alpha w_e)^{1-|e\cap S|}=q^{|S|}(1+O_d(\xi)).
$$
The sum of the weights in the product is at most $\binom{2d}2\xi$. As in [crossing cycles §5](crossing-cycles.md), the conditional variance of a rescaled vertex load, given that the vertex survives, is $O_d(\xi)$. Indeed pairs of edges meeting only at this vertex have conditional survival covariance $O_d(\xi)$, and for each edge the total weight of exceptions sharing another vertex is at most $(d-1)\xi$. The conditional expected load is at most $1+O_d(\xi)$. Trimming therefore costs $o(N)$ in probability by the sum of expected overloads, and this one bound works for every test.

For $W(a)=\sum_e w_e a(e)$ let $\widetilde W(a)$ be the surviving rescaled sum before trimming. The displayed probability gives $\mathbb E\widetilde W(a)=qW(a)+O_d(N\xi)$. A proposal toggle changes survival only at the vertices of a single edge, affecting $\widetilde W(a)$ by at most $d q^{1-d}$ by the load bound. A vertex coin toggle costs at most $q^{1-d}$. For the removal coins take their values independently of the proposals, using them only when the vertex survived the proposals. There are $O(N)$ total Bernoulli parameters in the sense of §2. Hence after trimming
$$
                W_{\rm new}(a)=q W(a)+o_{\mathbb P}(N)
$$
uniformly on the family. The untrimmed **proposal** sum on test $a$ likewise equals $\alpha W(a)+o_{\mathbb P}(N)$ uniformly. The number of proposals that are not isolated is bounded in expectation by $d\alpha^2 W(1)$ by conditioning on each individual proposal. This last total controls the difference between the proposal and matching sums on every test at once.

## 4. Iteration

For a fixed $T$ rounds the pair-load upper bound grows by at most $q^{(1-d)T}$, so the preceding estimates hold throughout. Uniformly the cumulative proposal sums equal
$$
                   (1-q^T) W_{\rm initial}(a)+o_{\mathbb P}(N).
$$
The expected cumulative conflict cost is at most $d\alpha W_{\rm initial}(1)+o(N)$ by summing the geometric estimates on the actual total weights. The latter are bounded by $O(N)$ deterministically, so their errors also converge in mean. With probability at least $1/2-o(1)$ the conflict cost is at most $2d\alpha W_{\rm initial}(1)+o(N)$ while the uniform concentration holds. Equivalently one can add any fixed positive multiple of $N$ to this cost bound before applying Markov. Choose $\alpha$ small and then $T$ large, for each fixed target error tolerance, and diagonalize. This proves (1).

## 5. Consequence for simultaneous relabellings

For a star packing with $k$ arms as in [crossing cycles](crossing-cycles.md) take $N=n^2$. For any prescribed output slot family, let $K(x,y,s)$ be $n$ times the sum of the fractional weights of copies supplying that output triple. If the family has a bounded number of slots and the weights are $O(n^{1-k})$, then $K=O(1)$ for nonzero shifts since each such triple pins two arms at a fixed label. With $\nu=n1_T$ on the resulting output $T$, applying (1) to the sum of the slot tests per copy gives
$$
      \sup_{a\in\mathscr D_n}
                |\mathbb E_{x,y,s}(\nu-K)a|=o(1)                  \tag{2}
$$
for any prescribed catalogue of size $\exp(o(n^2))$ of unit-bounded tests. One can include each of a fixed number of different output maps and permutations of axes. The vertices enforcing disjointness need only be imposed on the slots where disjointness is desired. For a multiset output, use the actual multiplicity function in place of $1_T$.

This gives a single choice of outputs with vanishing **test error** even in the fixed-loss construction of [crossing composition §3](crossing-composition.md). Its **coverage loss** is still governed by the fractional solution, and need not vanish there. See [the variance obstruction](crossing-variance.md).
