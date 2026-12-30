# Transfer of all palette counts on fixed sparse patterns

[PROOF, provisional hand proof for independent audit] This extends [independent profiles](independent-profiles.md) beyond squares on a uniform Latin table, using fixed-size containment and an entropy estimate. A small sample from each slot of the completion function suffices. The sample may depend on the entire marked table.

## 1. Statement

Let $\mathcal H$ be any **fixed finite** collection of tripartite linear triple patterns. Each pattern $H$ has one vertex in each part per edge, $k\ge1$ labelled edges and $v$ vertices. Require
$$
      |V(S)|\ge |S|+3\qquad (S\subseteq E(H),\ |S|\ge 2),         \tag{1}
$$
where $V(S)$ is the union. Fix a finite palette of size $q$. On an order-$n$ Latin table colour every cell. Include a spare colour for any unmarked portion if desired. Count part-preserving injections realizing each prescribed edge-colour word, in units of $n^{v-k}$. In particular include the one-edge densities and all three oriented squares if desired.

On a **uniform** Latin table, with probability tending to one the attainable joint vectors have distance $o(1)$ in both directions from the following set. Choose any three finite probability spaces and any probability vector $F(x,y,z)$ on the palette at each triple. Sample independent types at all the vertices of each pattern and draw the colours of all its edges conditionally independently according to $F$. Record their joint probabilities. Use the same spaces and kernel for all patterns. The set may equivalently be replaced by its closure.

The proof applies more generally to any law on full Latin squares with the following inputs.

* Its entropy in natural units is at least $n^2(\log n-2-o(1))$.
* For every partial Latin pattern $B$ of $h\le 2\max_{H\in\mathcal H} k(H)-1$ prescribed distinct triples, the containment probability is $(1+o(1))n^{-h}$, uniformly at each such $h$.

For the uniform law the first assertion is the classical enumeration estimate recorded in [Kopfová–Kwan–Montgomery–Petrova §1.4.1](https://arxiv.org/pdf/2611.24564v2#page=3), and the second is [their Theorem 1.1](https://arxiv.org/pdf/2611.24564v2#page=1). We use those statements without auditing their proofs. No assumption of independence of the cells of a Latin square is made. For the entire $(7,4)$ profile these hypotheses use only $h\le7$. Section 6 below reduces the requirements further on those patterns.

## 2. Simultaneous linear tests at small description length

Work on the uniform measure on $\Omega=[n]^3$, writing $\nu=n1_L$ for the Latin density. For **any** family of $\exp(o(n^2))$ deterministic real functions $g$ of magnitude at most one, the entropy hypothesis gives
$$
             \sup_g|\mathbb E_\Omega(\nu-1)g|=o(1)                \tag{2}
$$
in probability. The family can vary with $n$. We give the entropy calculation to keep the size of the allowed family explicit.

For a distribution on Latin squares write $p_{ij}(a)$ for the probability of symbol $a$ at position $i,j$ and $H_{ij}$ for the entropy there. Independently give the $n^2$ positions uniform times on $[0,1]$ and expose in decreasing order. Conditional on the times and earlier entries let $R$ be the set of symbols not already ruled out by the row or column. The conditional entropy at $i,j$ is at most the conditional expectation of
$$
                -\log p_{ij}(L_{ij})+\log p_{ij}(R).
$$
Indeed compare the conditional distribution with the original one renormalized on $R$, using nonnegative relative entropy. Conditional instead on the full table and the time $t$ at this position, each alternative symbol remains available with probability $t^2$, since the two blocking positions are distinct. The actual symbol always remains. By the entropy chain rule and concavity of log,
$$
 H(L)\le\sum_{ij} H_{ij}+
        \sum_{ij}\mathbb E\int_0^1
          \log\big(p_{ij}(L_{ij})+(1-p_{ij}(L_{ij}))t^2\big)\,dt.  \tag{3}
$$
If the entropy lower bound of §1 holds, already $\sum H_{ij}\ge H(L)$ gives mean entropy deficit at most $2+o(1)$ per position. For a uniform position the mass of probabilities $p_{ij}(a)\ge n^{-1/2}$ thus averages $O(1/\log n)$. Indeed each such term in the deficit sum $\sum_a p\log(np)$ pays at least $p(\log n)/2$ and the negative terms total at worst $-1/\mathrm e$. The integral in (3) is between $-2$ and zero and tends to $-2$ as its probability parameter tends to zero. Consequently (3) implies
$$
       \frac1{n^2}\sum_{ij}(\log n-H_{ij})=o(1),\qquad
       \frac1{n^2}\sum_{ij}\sum_a |p_{ij}(a)-1/n|=o(1)            \tag{4}
$$
by the relative entropy inequality for total variation and Cauchy. The same calculation shows that **any** distribution has entropy at most $n^2(\log n-2+o(1))$, since distributions below the lower threshold already satisfy this upper bound.

If (2) fails with probability bounded below and a fixed gap, reveal one signed witnessing test from the family, or a null message on success. This costs $o(n^2)$ entropy. By the preceding universal upper bound, some conditional distribution at a non-null message still satisfies the entropy lower bound of §1 along that subsequence. Its fixed witness contradicts (4). This proves (2). For the uniform law, fixed-gap failure in fact has probability at most $\exp(-\Omega(n^2))$ by the same argument conditioned first on failure.

## 3. Completing all but the root

Fix a pattern and one distinguished edge $e$. For $t\in\Omega$ and nonnegative arrays $f_i$ on the other slots define
$$
 D(t)=n^{3-v}\!\!\!\sum_{\phi\ {\rm injective},\ \phi(e)=t}
                        \ \prod_{i\ne e} f_i(\phi(i)).              \tag{5}
$$
The injections are within parts. Each slot independently has a bound $w_i$ which is either $\nu$ or $1$, and $0\le f_i\le w_i$. The root measure $\omega$ in the following estimates can independently be either $\nu$ or $1$. Denote by $D_w$ the result with all upper bounds as inputs. With high probability, simultaneously for these finitely many choices,
$$
                  \mathbb E_\Omega\omega(D_w-1)^2=o(1).           \tag{6}
$$
Also, in $\mathbb E_\Omega\omega D_w^2$ the contribution of terms where the two maps share **any** nonroot vertex image within a part is $o(1)$, with expectation $O_H(1/n)$.

Here are the details. For the first moment every injective placement has the distinct required sparse slots forming a partial Latin table. Thus the expected first moment is $1+o(1)$. For the second moment align two copies exactly on the root and consider all further identifications between their free vertices within each part. There are finitely many schemes. Without any additional identification the union is still linear, since no other edge meets the root twice. Its expected contribution is $1+o(1)$, including a possible single root requirement. With $b>0$ further identifications and $d$ nonroot sparse edges repeated across the two copies the expected contribution is $O_H(n^{d-b})$ by the upper containment input, or zero for an inconsistent union. Here $d$ counts equal triples even if they arise in **different** labelled slots. The $d$ repeated edges of the second copy together with its root use at least $d+4$ vertices when $d\ge1$. All nonroot vertices in this union have to be identified. Hence $b\ge d+1$. The same exponent bound is immediate if $d=0$. This proves both estimates. The maximum number of prescribed distinct triples needed is $2k-1$.

## 4. A deterministic dictionary of sampled tests

Put $K=\max_H k(H)$ and $p=n^{-1/(2K)}$. Conditional on a realized table and **any** inputs to (5), independently in every nonroot slot and at every triple replace $f_i(t)$ by $n/p$ with probability $pf_i(t)/n$, and by zero otherwise. Call the sampled test $\widehat D$. It is unbiased. The expected number of sampled positions in each list is at most $pn^2$, for dense and sparse inputs alike.

In the conditional second moment, two completions have zero covariance unless a triple occurs in the same slot in both. Let $S$ be the nonempty set of such repeated slots. Bound their squared factors by taking the conditional second moments $(n/p)f_i$, and bound the other entries by their original upper bounds. The resulting sum is dominated by a sum depending only on the host and the choices of sparse slots. For root weight $\omega$ its expectation over the host is $O_H(p^{-(k-1)}/n)$. To check the exponent, use the same schemes as in §3. Every repeated **dense** slot in $S$ costs an extra $n$. For a repeated **sparse** slot in $S$ the new factor $n w_i$ equals $w_i^2$, so the lost power of $n$ has already been counted among the $d$ repeated sparse edges. If $b$ counts further identified vertices then
$$
                  b\ge d+|S_{\rm dense}|+1
$$
by (1) on the root, all repeated sparse edges of the second copy and all repeated dense slots in $S$. They are distinct in that copy, including when a repeated sparse edge comes from a different first slot. This proves the claimed bound, including the factor $p^{-|S|}$. Inconsistent sparse requirements contribute zero. For $k=1$ the variance is zero.

By Markov, outside a set of hosts of probability $o(1)$ these conditional variance bounds are $o(1)$ **uniformly** over the possible inputs. We used one common dominating random variable per choice of pattern, root and slot bounds. Hence for each such input there exist samples with at most $\lceil 4Kpn^2\rceil$ entries in total and integrated squared error $o(1)$ under both root measures, using Markov again. Since $0\le D\le D_w$, (6) also bounds the $L^1$ error of clipping $D$ at one. Thus $D$ is approximable to $o(1)$ in both $L^1$ norms by a test from the following **deterministic** dictionary $\mathcal D_n$:
take the constant one and all the functions $\min(1,\widehat D)$ from lists of the stated size, allowing arbitrary triples and applying (5). In particular
$$
                   \log|\mathcal D_n|=O_H(1+pn^2\log n)=o(n^2).    \tag{7}
$$
The existence of a sample is asserted separately for every input on one good host. There is no union bound over colourings or over real-valued arrays.

## 5. All colours and all mixed inputs

Apply (2) to all products of up to any fixed number of dictionary elements. Their logarithmic family size is still $o(n^2)$. With probability tending to one the following comparison works to every fixed accuracy $\eta>0$. For any splitting $f_1+\cdots+f_q=\nu$ into nonnegative arrays there is a nonnegative splitting $g_1+\cdots+g_q=1$ with
$$
           \max_{c,\psi\in\mathcal D_n}
                   |\mathbb E_\Omega(f_c-g_c)\psi|\le\eta .        \tag{8}
$$
This notation maximizes over colours $c$ and dictionary tests $\psi$. It holds in the reverse direction as well. Indeed if it fails, separation of the product of simplices as in [compact profiles §3](compact-profiles.md) gives $q$ combinations of dictionary functions, with sum of absolute coefficients at most one, whose pointwise maximum pairs with $\nu-1$ above $\eta$ in absolute value. A polynomial approximating the maximum to $\eta/4$ on $[-1,1]^q$ uses only bounded products and bounded sum of absolute coefficients, giving a contradiction by (2). All cutoffs are fixed before $n$ tends to infinity.

By §4 the comparison (8) holds with error $\eta+o(1)$ against **every** mixed completion test (5). Indeed approximate the test by its dictionary member against $\nu+1$. Telescope the colour factors on each injective pattern placement one slot at a time. The coefficient at that slot is exactly (5) with some previous factors dense and the remaining factors sparse. Consequently, simultaneously on all patterns and words,
$$
  \left|n^{-v}\sum_{\phi\ {\rm injective}}
        \left(\prod_i f_{c_i}(\phi(i))-\prod_i g_{c_i}(\phi(i))\right)\right|
                       \le k(\eta+o(1)).                           \tag{9}
$$
For an actual colouring use $f_c=n1_{\{\text{colour }c\}}$. The expression with $g$ differs by $O_H(1/n)$ from the model with uniform independent types in $[n]$, by allowing collisions. This proves one direction.

For the converse, (9) with $q=1$ gives $1+o(1)$ for the total normalized injective counts. For any fixed model sample independent vertex types on the actual table and then cell colours from the kernel. Every actual injection has exactly the model colour law. Disjoint copies give independent tests. To bound the normalized number of pairs of copies meeting in a vertex, it suffices to bound the maximum vertex load in the normalized copy measure. This avoids applying containment to $2k$ distinct triples. For any fixed occupied root cell $t$, its contribution with a given edge at $t$ is $D_w(t)/n^2$ with the other factors sparse. By (6), the extra mass from $D_w>2$ is $o(1)$ in total. On the remaining cells each vertex belongs to only $n$ cells, so its load in that role is at most $2/n$. Sum over the edge roles and treat isolated vertices by free choices, contributing $O_H(1/n)$ after normalization. Thus the maximum vertex load tends to zero and the claimed variance follows without any further containment assumption. The estimates are uniform in the model. Chebyshev and the bounded number of coordinates in the output vector give the converse, as required.

## 6. Only entropy for the four-cell pattern

For the three oriented squares the whole proof of (9) and the profile theorem works with the entropy assumption **alone**. The estimates needed in §§3–4 are deterministic for every full Latin table. In particular any family of Latin squares with a fixed discrepancy from the independent profile set occupies at most an $\exp(-\Omega(n^2))$ fraction of the uniform law. Otherwise the uniform distribution on the family along a subsequence would have asymptotically maximal entropy as in §1.

To check the deterministic estimates, for every choice $w_i\in\{1,\nu\}$ in the three other slots the completion measure at a fixed root $t$ has mass at most one. Moreover in any one of the three slots the mass giving that slot a specified triple is at most $1/n$. To see this, drop the injectivity restrictions in constructing the following probability experiments, then restrict to the injective outcomes.

* If the root is a matched arm, it fixes the pivot. Choose the endpoints of the other arm from that matching if sparse, or independently uniformly if dense. Each endpoint has a uniform marginal either way. Now choose the two crossed symbols, determined by the Latin entries if sparse and fresh uniform if dense. Every other slot uses at least one of the two uniform endpoints.
* If the root is a cross, draw the pivot uniformly. Each arm has one fixed endpoint and one new endpoint. Given the pivot, choose these new endpoints separately, using the matching if sparse and fresh uniform choices if dense. Before conditioning on the pivot each endpoint is uniform by the Latin property. Finally choose the other crossed symbol as above. Both arms use the uniform pivot and the other cross uses a uniform endpoint.

These are precisely the measures (5) with the upper bounds as weights. In each case $D_w\le1$ so clipping causes no loss. Two independent completions share the triple in a specified nonroot slot with probability at most $1/n$, and if they agree in **two** nonroot slots they need not have probability $O(n^{-2})$ when both are sparse. In (the proof of) §4 same-slot repetitions in sparse positions cost only $p^{-1}$ apiece. For dense positions we need the extra $n^{-1}$ each. The following verifies the joint saving.

In the matched-root case suppose $j$ of the two crossed slots repeat with dense bound. Their fresh symbols give $n^{-j}$ independently of the endpoints. If the opposite arm also repeats with dense bound, its two endpoints are independent uniform, giving $n^{-2}$, so the total is at most $n^{-|S_{\rm dense}|-1}$. Otherwise any nonempty repetition list forces at least one endpoint coincidence, supplying another $1/n$ independently of the counted symbols.

In the crossed-root case a repeated dense opposite cross pays $1/n$ for its symbol. If an arm repeats, the two pivots must coincide, at cost $1/n$. Given the common pivot, each repeated dense arm further pays $1/n$ for its independent endpoint. If no arm repeats then a repetition of the opposite cross still forces one uniform endpoint coincidence independently of a fresh crossed symbol. Again the bound is $n^{-|S_{\rm dense}|-1}$, irrespective of the presence of other sparse repetitions. These bounds are conditional only on the fixed root, which may be off the table. They give a uniform conditional variance $O(p^{-3}/n)$ as required.

Hence (8)–(9) apply. The maximum vertex load in the converse is now $O(1/n)$ directly. In particular the unmarked number of injective ordered squares is $(1-o(1))n^3$ in each orientation, so the cost of allowing repeated vertices is negligible. This proves the claimed entropy-only case.
