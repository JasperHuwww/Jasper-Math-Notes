# Prescribing different Latin blocks by tests of one matched coordinate

[PROOF, provisional] This is a deterministic application of [separated weights](separated-weights.md). It allows arbitrary internal tables, with a price depending either on the number of possible tables or on the number of possible targets of **one vertex**. In the first case there is no restriction on the internal order. In the second case the tables can be different at every position.

## 1. Hypotheses

Use a Latin base $B$ of order $m\to\infty$ with just the doubled bounded-test discrepancy $\eta=o(1)$ in [separated weights (1)](separated-weights.md). Write $\theta$ for its (Q) error, on unit-bounded complex tests. In fact $\theta\le 2\sqrt\eta$ by ignoring coordinates, centring the row test and squaring at a fixed letter. Let $L_e$ be the actual Latin table of order $r$ at base cell $e=(i,j)$, with $K^e_t$ sending an internal row to its column under internal letter $t$. All internal tables use the same three label sets. The full square is
$$
          ((i,x),(j,y))\mapsto (B(i,j),L_{ij}(x,y)).
$$

Use either of the following specifications, with discrepancy $\mathcal D$ of separated weights §1.

* There is a common list of $h$ possible Latin tables. At each letter $s$ give probabilities $p_s(d)$ on this list. For the index $d_e$ of the actual table put
$$
        \delta=\max_d\mathcal D(1_{d_e=d}-p_{B(e)}(d)).
$$
* At each $s,t$ prescribe a doubly stochastic transition $M_{st}(x,y)$ with average in $t$ equal to the uniform transition. For each fixed $x,t$ require at most $h$ possible targets over **all** the cells $e$, including the support of every $M_{st}(x,\cdot)$. Impose the corresponding condition at $y,t$ for the inverse moves. Put
$$
       \delta=\max_{t,x,y}\mathcal D(1_{K^e_t x=y}-M_{B(e),t}(x,y)).
$$
In this version $h=r$ is always available. In the list version use $M_{st}$ equal to the mean of the corresponding permutations under $p_s$.

Assume $h(\theta+\delta)=o(1)$ and, for some $0<\lambda\le1$,
$$
  h^4\left(\sqrt\lambda+\eta^{1/4}\lambda^{-2}
                          +\delta\lambda^{-4}\right)=o(1).          \tag{1}
$$
In particular at bounded $h$ it suffices to have $\delta=o(1)$.

If the individual tables have a common dense box lower bound including repetitions outside a negligible fraction of cells, the full square has cubic supersaturation on exactly seven vertices in the specified orientation. Alternatively, if the reference operator in §2 below satisfies (H) on the internal square as in §4, the same full conclusion holds even without any lower bounds on the individual tables. Uniform $M_{st}(x,y)=1/r$ is one such example. These are deterministic implications and allow the marks to depend on every table.

## 2. Bounded rectangle comparison

Let $U$ on internal rectangles average over $s,t$ the product of two independent forward transitions $M_{st}$ and two independent backward transitions $M_{st}^{\mathsf T}$ with the usual coordinate swap. All four use the common $s,t$. This is a contraction by double stochasticity and is self-adjoint. Let $W$ be the actual simultaneous crossing on full rectangles and $\Pi$ the averaging projection in the base rectangle variables. For arbitrary unit-bounded functions $X,Y$ on full rectangles,
$$
                |\langle X,(W-\Pi\otimes U)Y\rangle|=o(1).         \tag{2}
$$
Only a bounded pairing is asserted.

For the first specification freeze the internal source tuple and $t$. Expand over the four indices of the actual tables, at most $h^4$ possibilities. Given these indices, the internal target tuple is fixed. The remaining pairing is exactly [separated weights §2](separated-weights.md), with the four indicators as weights. In the second specification expand instead over the four internal target values. These again give at most $h^4$ terms. For an inverse slot the weight $1_{(K_t^e)^{-1}y=x}$ is just $1_{K_t^e x=y}$. These identities hold even at a repeated base block.

Telescope the four weights into their profiles. The price per term is at most an absolute multiple of the parenthesis in (1) by separated weights (2), dividing each designated difference by two. With the profiles in place take the product as a letter weight and apply separated weights (3) at additional cost $2\sqrt\eta$ per term. The means of the first and second base rectangles are now independent, while $s,t$ still index the product of profiles. Summation gives exactly $\Pi\otimes U$. This proves (2). In the second case there is no need to realize a joint law of hypothetical tables with the stated one-point transitions.

## 3. Row test and counting

For [varying column model (1)](varying-column-model.md), fix a row $x$, a centred unit-bounded $u$ on base rows and a unit-bounded $v$ on full columns. In the list case, at each $t$ expand over table indices $d$. In each term the column test is $j\mapsto v(j,K_t^d x)$ independent of $s$. In the second case expand over the at most $h$ possible $y$ and use $v(j,y)$. Replacing each indicator by its profile costs $\delta$ in absolute mean over $s$ by testing with a letter phase, and the profiled term costs at most $\theta$ by (Q). This proves the required $o(1)$.

For the diagonal test use (2) with the two rectangle products. The base mean of the first product tends to zero in $L^2$ when the first cell input has vanishing relative cut norm, by [letter profiles §2](letter-profiles.md). Contraction of $U$ then gives the diagonal test. The internal count hypothesis allows varying column model to conclude. Base coincidences have density $o(1)$ by using one slot of each side in (1) of separated weights with a random sign on base letters. Thus all but negligible lifted boxes have exactly seven vertices.

## 4. A reference test needing no internal count

For a complex internal cell function $f$ put $B_f(x,X,y,Y)=f(x,y)\overline{f(x,Y) f(X,y)} f(X,Y)$. Suppose for $|f|\le1$
$$
                \|U B_f\|_2^2\le\Gamma(\mathbb E B_f)+o(1),
                      \qquad\Gamma(v)\to0\ \text{as }v\to0,       \tag{3}
$$
with increasing $\Gamma$. Then the full square has (H). In fact take a unit-bounded full input $k$. The vector $(W-\Pi\otimes U)B_k$ has sup norm at most two, so (2) with this vector divided by two shows that its $L^2$ norm tends to zero. Sample independently one base row for each internal row and one base column for each internal column, and form $f$ by evaluating $k$ at these vertices. The mean of $B_f$ over the sampling agrees with the full base mean of $B_k$ except at repeated internal coordinates of total measure at most $2/r$. Thus, when $r\to\infty$ and $\mathbb E B_k\to0$, the nonnegative random variable $\mathbb E B_f$ tends to zero in mean. Jensen, (3) and contraction give $\|W B_k\|_2=o(1)$.

For bounded $r$ a separate argument gives the same conclusion without (3). Vanishing box fourth power implies vanishing full cut norm. Expand the factor on the internal cell in the relative cut test into its at most $r^2$ singleton terms. Each singleton is a product of row and column indicators. Hence the relative cut also vanishes, and the projected rectangle mean tends to zero as in §3. These two cases suffice by subsequences. The unit bound rescales to the convention of [Theorem Q](theorem-Q.md). This proves (H) in the sequential sense, giving the count by [one part counting](one-part-counting.md). For uniform $M_{st}$, $U$ is projection onto constants and (3) holds with $\Gamma(v)=v^2$.

A sufficient check of (3) is the eigenvalue tail test in [averaged matching Grams (5)](averaged-matching-grams.md). It uses the averaged Gram on just one internal vertex.

## 5. Examples from the twisted base

Here $\eta=O_{P,Q}(q^{-1/36})$ by [many tracks](many-tracks.md), $l=9$, and $m=q-1$. Take $\lambda=q^{-1/360}$. The first two costs in (1) are $O(q^{-1/720})$. Thus it is sufficient that
$$
              h=o(q^{1/2880}),\qquad h^4\delta=o(q^{-1/90}).       \tag{4}
$$
The row condition then follows as well.

* Take the seed $\lambda_0(ij)$ of [letter profiles §5](letter-profiles.md) in an additive quotient of order $b\le q^{1/100}$. At any letter use **any** function of the seed to choose among $h=o(q^{1/2880})$ prescribed Latin squares of common order $r$ with a common dense box bound. Use their selection probabilities on a uniform seed. Then $\delta\ll\sqrt b\,q^{-1/40}$ by that note, enough for (4). In particular $r$ can be arbitrarily large and all $h$ isotopes and output labellings of abelian tables can be unrelated. No commutation assumption is used.
* Let $r=o(q^{1/2880})$ and let a seed of size $b\le q^{1/100}$ select from arbitrary tables, even with separate lists at every $s$. Assume only that the uniform seed gives a uniform matched column at every $s,t,x$. Again $\delta\ll\sqrt b\,q^{-1/40}$, now using the second specification separately at each $t,x,y$. Section 4 applies without assumptions on those tables. For example take $r=b$ a power of $p$ in this range, choose a separate arbitrary Latin table at each letter, and use the seed to shift its output by a uniform element of the cyclic group of order $r$ via a fixed bijection. This gives a fully deterministic family.
* More generally one may use any prescribed array of tables passing the indicated tests, without a common seed. The test on the transitions in §1 concerns a single $t,x,y$ and three base vertices. It avoids testing all four matching slots jointly.

The exponents in (4) are only sufficient. The second version cannot charge by the number of probable targets separately at each $s$. The union over $s$ was used to keep the tested base functions fixed.
