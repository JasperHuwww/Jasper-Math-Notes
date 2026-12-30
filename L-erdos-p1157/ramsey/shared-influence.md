# A necessary overlap of three families of influences

[PROOF, provisional hand proof for priority review] Continue [singleton noise](singleton-noise.md). The fourth weight may be an arbitrary function of all singleton data if one outer field is sufficiently stable on each remaining set of positions. The two outer fields may cover different positions. This gives a necessary divergence criterion even after separately optimizing a character at each position.

## 1. The criterion

Keep $L_W(f,g,h)$ with tests bounded by one and $b_*\to\infty$ as in [singleton queries §1](singleton-queries.md). For $h(u,v)$ let $\Pi_i$ average the second letter at $i$ with the first fixed and the equality bit held fixed, as in fourth mask §1. Define
$$
     e_i(h)=\|(1-\Pi_i)h\|_2^2,\qquad
     e_i(g)=\|(1-\Pi_i)g\|_2^2,\qquad
     e_i(W)=\mathbb E_K\sum_{U\ni i}\|W_{K,U}\|_2^2 .
$$
For $g(x,y)$ we hold **$y$** fixed. For $W$ the letter variance already includes the probability $1/b_i$ of being observed. If $\tau_C(f)\to0$ for every fixed $C$, then
$$
 \boxed{\quad \sum_i\min\{e_i(g)/b_i,\ e_i(h)/b_i,\ e_i(W)\}=O(1)
                  \quad\Longrightarrow\quad L_W(f,g,h)=o(1).\quad} \tag{1}
$$
In particular this treats arbitrary $W$ when $g$ or $h$ has bounded weighted resampling energy, even with arbitrary dependence on the fixed vertex and on the complete equality mask.

More generally, partition the positions into $X,Y,Z$, which may vary with the example. Assume the fibre support decompositions of $h,g$ from fourth mask §1 and the letter decomposition of $W$ obey
$$
 \lim_{T\to\infty}\limsup_n
 \left(
 \sum_{S:c(S\cap X)>T}\|h_S\|_2^2+
 \sum_{S:c(S\cap Y)>T}\|g_S\|_2^2+
 \mathbb E_K\sum_{U:|U\cap Z|>T}\|W_{K,U}\|_2^2
 \right)=0.                                                       \tag{2}
$$
Then the same conclusion holds. Here $c(S)=\sum_{i\in S}1/b_i$. To obtain (1) assign each position to an attaining field and apply Markov on the corresponding squared components. All estimates use only a bounded reciprocal cost on the twists, with the allowed bound taken arbitrarily large **after fixing the accuracy**.

## 2. Bounded energy reductions and choice of the residual

Under (2) we may first assume the three energy sums on their assigned sets are each at most a fixed $M$. Indeed smooth $h$ on $X$ by averaging off-diagonal letters at fixed $u$ and fixed equality bit with independent probabilities $1-e^{-t/b_i}$. Its multiplier on support $S$ is $e^{-t c(S\cap X)}$. Smooth $g$ on $Y$ in the same manner and the observed letters of $W$ on $Z$ at probability $1-e^{-t}$. The fields remain bounded by one. The second-norm errors can be made arbitrarily small at fixed sufficiently small $t>0$ by (2), and the pairing errors are bounded by these using the original marginals. Each energy sum is at most $\sup_{v\ge0}v e^{-2tv}=1/(2et)$.

Fix $C\ge1$ and $\epsilon>0$. Apply the greedy construction of [fourth mask §4](fourth-mask.md) with cost cutoff $5C$ in place of its $C$ to the masses
$$
               w_U=\mathbb E_K\|W_{K,U}\|_2^2
$$
using zero if $U$ is not contained in $K$. Their total is at most one. For the resulting set $I$ of cost at most $10C/\epsilon$, put
$$
     r=W-\mathbb E[W\mid K,x_{K\cap I}],\qquad
     w'_U=w_U 1_{\{U\not\subseteq I\}} .
$$
The removed term contributes $o(1)$ at fixed parameters by singleton queries §2. For the independent mask $J$ with probabilities $1/b_i$ we have by fourth mask (8)
$$
       \mathbb E_J\max_{D:c(D)\le5C}\sum_{U\subseteq D\cup J} w'_U
              \le \sqrt{\epsilon+20C/b_*+2/b_*^2}.                \tag{3}
$$
This uses no restriction on the degree of the components outside $Z$.

## 3. Fibre variation of the doubled field

As in fourth mask (4), $|L_r|^2$ is bounded above by the doubled pairing on triples $(u,v,v')$ and $(y,x,x')$ with $H=h(u,v)h(u,v')$, $G=g(x,y)g(x',y)$, and weight $r(K,s_K)r(K',s_{K'})$. Work conditionally on equality patterns unless specified otherwise. At each position split the input triple space into three orthogonal subspaces

* constants on the pattern,
* centered functions of the first letter $u_i$ alone, with projection $U_i$,
* the complement of functions of $u_i$, with projection $V_i$.

On the output use $y_i$ as the first letter. The decomposition refines the centered supports $D$ of singleton noise §3. Write $A\subseteq D$ for the positions in the last subspace. By the energy assumption
$$
             \sum_{i\in X} b_i^{-1}\|V_i H\|_2^2\le4 M             \tag{4}
$$
in the original law, averaging over patterns. In fact replace $h$ in both copies by $\Pi_i h$. The product so obtained is a function of $u_i$, the pattern and the other positions, so its $V_i$ projection vanishes. The norm error is at most $2\|(1-\Pi_i)h\|_2$ by telescoping with bounded factors and using the single-copy marginals. The same estimate holds for $G$ on $Y$. Variation of the first letter itself is unrestricted.

There is a stronger estimate on the **middle subspace** when no flag occurs. Write $T_0$ for that conditional local move. Then on every pattern
$$
                  \|T_0 U_i\|=\|U_i T_0\|\le2/(b_i-2).           \tag{5}
$$
Indeed, the unrestricted average over $s_i$ kills centered functions of $u_i$ since $R_{s_i}u_i$ is uniform. At most two exceptional involutions are removed to get the zero flag. Divide their sum by the remaining number of choices. The conditional kernel is self-adjoint.

## 4. Cutting off high costs on $X$

The following estimate is uniform for **any** weight of absolute value at most four depending on the two flags and their distinguished letters. In particular it works after the letter erasures used in §5. For fixed patterns write $B=K\cup K'$. Conditional on flags the operator is a tensor of the $T_0$ on $B^c$ with a weighted transition on $B$ of norm at most four. The flags have probabilities $\Pr(i\in B)\le2/b_i$ and their law is independent of either endpoint state conditional on the patterns.

Discard from $H$ its supports with $c(D\cap X)>C$. We bound the pairing on this discarded part by splitting it further.

1. The part with $c(A\cap X)>C/4$ has original norm at most $4\sqrt{M/C}$ by (4). It costs at most $16\sqrt{M/C}$.
2. On the other part, terms with $c(D\cap X\cap B)>c(D\cap X)/4$ have expected norm at most $\sqrt{8/b_*}$, by Markov on each fixed support and orthogonality. They cost at most $4\sqrt{8/b_*}$.
3. For each of the remaining supports, $D_0=D\cap(X\setminus B)$ satisfies $c(D_0)>3C/4$. The positions using $U_i$ in $D_0$ have cost at least $c(D_0)-C/4>c(D_0)/2$. For fixed flags the operator preserves $D_0$. On that block the projection to inputs having at least half the cost in middle subspaces is majorized in positive operator order by
$$
                   \frac{2}{c(D_0)}\sum_{i\in D_0} b_i^{-1}U_i .
$$
This follows on the joint eigenspaces of the commuting projections. Apply the majorant to the adjoint acting on any unit output. Each $U_i$ projects its image to norm at most $4\cdot2/(b_i-2)$ by (5) and the other contractions. The projected adjoint therefore has norm at most $8\sqrt 2/(b_*-2)$, uniformly in $D_0$. Take the maximum over the mutually orthogonal unflagged blocks. This avoids summing errors over a support of unbounded cost.

We can now restrict $G$ to $c(D\cap X)\le2C$ as well. If the output support has greater cost, its cost on $B\cap X$ must be at least half of its cost on $X$ to match an unflagged input support. That part costs at most $4\sqrt{4/b_*}$ by the same averaging argument. Apply the reversed calculation on $Y$ to restrict $G$ to cost $C$ there and $H$ to cost $2C$. All restrictions are orthogonal projections commuting with the three-way split, so (4) and the original norm bounds still apply. The roles of the input and output can be exchanged because the flags and their letters are preserved under reversal.

## 5. The remaining estimates

On $Z$ choose blue positions independently with probability $q>0$ and average $r$ over the observed blue letters, calling the result $a$. Do this to both weights, using the same coloring, **before** any projections are applied to the fields. The error in the original doubled pairing is at most $4\sqrt{q M}$ by the energy on $Z$, as in singleton noise (3). Apply §4 to the new pairing at each coloring. Then singleton noise (4) on $Z$ alone restricts both fields to cost $C$ on $Z$ with loss at most $8 e^{-q C/32}+16/\sqrt{q C b_*}$. The restrictions from §4 depend only on $X,Y$ and are fixed independently of the colors.

The remaining fields have cost at most $4C$ each on their full triple supports, so the common upper bound $5C$ suffices. Apply singleton noise §§3–4 to project to the differences and remove distinct supports, with a cutoff $L$ on the number of flagged active positions. This costs $8\sqrt{10C/L}+o_{C,L}(1)$. In singleton noise §5 replace (6) there by
$$
 \mathbb E_K\|\mathbb E[a(K,s_K)\mid K,s_{K\cap(D\cup J)}]\|_{2\mid K}^2
                           \le \sum_{U\subseteq D\cup J}w'_U .
$$
Indeed the color averaging only deletes components. The same agreement set $J=\{i:v_i=v'_i\}$ has the law required by (3) after removing pattern conditioning. The diagonal terms therefore cost at most twice the right hand side of (3).

First take $q$ small at fixed $M$, then $C$ large, $L$ large, $\epsilon$ small and finally $b_*$ sufficiently large at these fixed parameters. This proves (1) and (2).

## 6. Local choice of character

If $\tau(f)\to0$ with **no** cost restriction, use the identity at the end of singleton noise §6 to replace $g,h,W$ by
$$
         g\chi_\eta(x),\quad h\chi_\eta(v),\quad W\chi_\eta(e(x,v))
$$
and $f$ by $f\chi_\eta(B(u,y))$. The full product is unchanged. For each $i$, multiplying by the character at positions other than $i$ has no effect on any of its three influences. Thus each local frequency $\eta_i$ can be optimized separately. In particular if the four-factor integral stays bounded away from zero under vanishing unrestricted twists, necessarily
$$
 \sum_i\min_{\eta_i}
  \min\left\{ \frac{e_i(g\chi_{\eta_i}(x_i))}{b_i},
              \frac{e_i(h\chi_{\eta_i}(v_i))}{b_i},
              e_i(W\chi_{\eta_i}(e_i^{\rm corr}))\right\}
                         \longrightarrow\infty,                  \tag{6}
$$
where $e_i^{\rm corr}=x_i$ on $i\in K$ and zero otherwise. Otherwise a bounded subsequence violates (1) after twisting. This is a necessary condition on a possible obstruction, not evidence that an obstruction exists.


## 7. A separation from the three individual tests

Use three disjoint sets $X,Y,Z$ each of size $b^2$ with order $b=2^m-1\to\infty$ in all positions. Put $\phi(z)=(-1)^{z_1 z_2}$ with binary coordinates. Then take
$$
      h=\prod_{i\notin X}\phi(v_i),\qquad
      g=\prod_{i\notin Y}\phi(x_i),\qquad
      W=\prod_{i\in K\setminus Z}\phi(s_i).
$$
The sum of the minima in (1) is zero. Nevertheless none of the individual fields has tight spectral costs, even after any single character modulation as in §6.

Indeed all absolute Fourier coefficients of $\phi$ on the full binary group are at most $1/2$ by the two-bit sum. On a nonzero alphabet with one further letter forbidden the absolute mean of $\phi\chi$ is at most $((b+1)/2+2)/(b-1)$ for every character. Thus on every active position of either outer field the energy $e_i$ is bounded below by an absolute positive constant for large $b$, using the probability $1-1/b$ of being off-diagonal. On every active position of $W$ the corresponding energy is at least a constant times $1/b$. In each case squared spectral mass is a product probability on supports by the product form, including the averaging over masks. For the outer fields the mean cost grows at least linearly in $b$ with variance $O(1)$. For the fourth field the mean degree grows at least linearly in $b$ with variance $O(b)$ since both active and inactive contributions have probability at most $1/b$ of a nonconstant letter. Chebyshev proves escape in all three cases.

One explicit compatible first test is $f(u,y)=(-1)^{u_j\cdot y_j}$ at any one position $j$. For any twist, at $j$ the additional character factors into two unary signs off the diagonal, leaving a diagonal perturbation of norm at most $2/b$. The untwisted normalized kernel there has norm at most $\sqrt{b+1}/b$ by extending the Walsh matrix to the zero letter. All other factors have norm at most one, so even $\tau(f)\to0$. More generally (1) applies to these three fields for every first test passing the bounded-cost condition.

