# What must be known to use a frozen diagonal as a path prediction

[PROOF, provisional hand proof, 2026-12-29] This compares [local diagonals §5](local-diagonals.md) with [paired directions §9](paired-directions.md). The frozen data and the data given to a path predictor need not agree. We give bounds on the extra information needed and an example where it really is needed.

## 1. One coordinate versus a whole cell

In one fibre take a set of records as in [local diagonals (1)](local-diagonals.md), with every triple of inputs a key. For brevity write $E_0=(X,Y,Z)$ for the target cell and $V$ for any one of its coordinates. Write $m_e,m_v$ for the numbers of records in this fibre with a given target cell or coordinate, and $p_e=m_e/n^3,p_v=m_v/n^3$. For $M\ge1$ we have two bounds in the full denominator $n^3$,
$$
    \Pr_{\rm full}(p_{E_0}>M p_V^2)\le M^{-1/5},\qquad
    \Pr_{\rm full}(p_V^2>M p_{E_0})\le M^{-1/3}.                   \tag{1}
$$
In particular knowing one coordinate already confines the cell to a bounded list off any fixed small error if that coordinate itself has bounded list size.

Here is an entropy proof. Restrict to either event, of mass $u>0$, and use the uniform probability on its records. Each input triple has entropy $3\log n-\Delta$ with $\Delta=\log(1/u)$. Any two target coordinates have mutual information at most $2\Delta$. In fact, at the common input $A$ they use two different remaining inputs, giving conditional mutual information at most $\Delta$. At least one of the outputs has another description not using $A$, so its mutual information with $A$ is at most $\Delta$. These are the data processing tests of [diagonal spread §3](diagonal-spread.md). As any two outputs recover the third,
$$
 -2\Delta\le 2\mathsf H(V)-\mathsf H(E_0)
 =\mathsf I(V;V')+\mathsf I(V;V'')-\mathsf I(V';V'')\le4\Delta .   \tag{2}
$$
On the event the cell probability changes by the factor $1/u$. For the coordinate, the mean logarithm of the probability ratio lies between $0$ and $\Delta$ by relative entropy and the same cap. For the lower bound zero here compare with the original coordinate subprobability, whose total mass is at most one. Thus the middle quantity in (2) differs from the event mean of $\log(p_{E_0}/p_V^2)$ by at most $\Delta$. This proves both inequalities. The proof uses the event being determined by the cell in this fibre. The estimates hold afresh after any initial selection.

For example, if $V$ belongs to a prescribed list of size $L$ in each fibre, discard records with $p_V<\epsilon/L$, at cost at most $\epsilon n^3$ there. Using (1) with $M=\epsilon^{-3}$ costs a further $\epsilon n^3$. On the remainder $p_{E_0}\ge \epsilon^5/L^2$, hence at most $L^2/\epsilon^5$ cells are needed. This part needs no host sparsity.

## 2. A linear list bound at the degree scale

Let $D_e$ count the four-sets using $e$ and $O_e$ the ordered ordinary octahedra rooted at $e$ as in [local diagonals §7](local-diagonals.md). For every fixed $\epsilon>0$, outside at most $\epsilon n^3$ records,
$$
       (1+D_e)p_v\ge c_\epsilon,\qquad
       O_e p_v^3\ge c_\epsilon                                   \tag{3}
$$
simultaneously for all three coordinates. Indeed that note's (5) gives the assertions with $\sqrt{p_e}$ in place of $p_v$. Apply the first half of (1). The degree and octahedron counts can be taken on the target table of the particular fibre.

Now take at most $n^s$ such fibres and assume total load per cell at most $D_1n^{s+1}$. Write $R=1+N(E)/n^2$. Except for $\epsilon n^{s+3}$ records we may use lists of
$$
          O_{\epsilon,D_1}(R) \text{ values per coordinate},\qquad
          O_{\epsilon,D_1}(R^2) \text{ cells per fibre}.            \tag{4}
$$
The constants do not depend on $s$. Indeed $\sum_e D_e=4N(E)$, so remove all cells with $D_e>8D_1 R/\epsilon$ globally. This costs at most $\epsilon n^{s+3}/2$. On each fibre use (3) and its whole-cell version with the ambient degrees, splitting the remaining tolerance. This proves (4). In particular a lift with one prescribed target coordinate has a linear rather than quadratic list budget for that coordinate.

## 3. The path key and the additional information

Choose uniformly from at least $\delta n^{s+3}$ records satisfying the conditions of §2. Let $F_0$ denote the frozen index. Each record selects an actual two-move path of [matched paths §1](matched-paths.md). Assume the path law gives at most $C/n^4$ to each individual path, with letter choices retained. Write
$$
         K=(r,s',c),\qquad Y_*=y,\qquad
         \nu^\top=n^{-5}\sum_{r,s',c,y}m(r,s',c,y)^2
$$
where $s'$ is the first endpoint, not the number $s$ of frozen inputs. Use $\nu^\top$ of the actual path table. We need an explicit decoding hypothesis. Suppose that **given $K,F_0$ and one specified target coordinate**, there are at most $L$ allowed values of $Y_*$. The designated coordinate may depend on $K,F_0$. Then outside probability $\epsilon$,
$$
   \frac{\Pr(Y_*=y\mid K,F_0)}{\Pr(Y_*=y\mid K)}
                       \ \ge\ \frac{c_{\epsilon,\delta,C,D_1}}{L R\nu^\top}
                    \quad\text{at the sampled value }y .          \tag{5}
$$
If the whole cell is needed to decode, replace $R$ by $R^2$. A bounded list for any one coordinate from $F_0$ alone lets us replace $R^2$ by a constant in the whole-cell version, by §1.

To see (5), the squared mass of the joint law of $K,Y_*$ is at most $C^2\nu^\top/n^3$ by the load bound. On a sample, except with probability $2a$, the probability of its key is at least $a/n^3$ and the joint point probability is at most $C^2\nu^\top/(an^3)$. This follows by counting keys and applying Markov to the joint point probability. Hence the denominator in (5) is at most $C^2\nu^\top/a^2$. Meanwhile (4) and the decoder confine $Y_*$ given $K,F_0$ to $O_{a,\delta,D_1}(LR)$ values off probability $a$. The conditional probability of landing on one of these values of probability less than $a$ divided by the list length is at most $a$. Set $a=\epsilon/4$.

Consequences include the following.

* If the number of possible frozen indices given $K$ is at most $B$, then $BLR\nu^\top\gtrsim_{\delta,C,D_1}1$ under the one-coordinate hypothesis. Indeed the conditional probability of the sampled frozen index is at least $1/(4B)$ off probability $1/4$. The likelihood ratio in (5) cannot exceed its reciprocal. The same proof works with a list of indices missing a fixed proportion strictly below one, with constants adjusted.
* More generally, if $LR\nu^\top\to0$, then
$$
 \mathsf I(Y_*;F_0\mid K)\ge(1-o(1))\log(1/(LR\nu^\top)).
$$
The negative part of the logarithm in (5) has mean at most one since the reciprocal likelihood ratio has mean at most one. First use a fixed $\epsilon$ in (5), then decrease it. This excludes conditional independence even with an arbitrarily large frozen alphabet.
* Suppose instead the decoder gives at most $L$ possibilities for an individual letter $x,b$, intermediate coordinate $t,d$, or **any one path cell**. Replace $\nu^\top$ throughout (5) by $1/n$. Indeed at fixed $K$ any such datum recovers the path. For example $x$ gives $t$ using $r$, hence $b$ using $s'$. And $d$ gives $x$ via $c$. Each of the four cells supplies a letter. The joint squared mass in this case is at most $C/n^4$. Thus even at subcubic count one coordinate of the frozen target cannot specify such a datum with $BL=O(1)$ and bounded frozen ambiguity, since $R=o(n)$.

In the last bullet the likelihood ratio and mutual information refer to the datum decoded. In particular decoding the entire target and then learning a path letter uses the whole-cell cost unless an extra coordinate prediction is known.

For fixed lengths $l\ge2$ the endpoint version holds unchanged if the complete path atoms are at most $C/n^{l+2}$. The squared mass of the two grid endpoints is at most $C^2 n^{-4}\operatorname{tr} A^{2l}\le C^2\nu^\top/n^3$ by symmetry and contraction, with $A$ as in [long dispersion](long-dispersion.md). There is no analogous assertion here that one letter specifies a longer path.

## 4. A limitation already at two moves

For a fixed-density path table satisfying $\nu^\top=o(1)$, a positive fraction of the $n^4$ two-step paths cannot be captured by fixed-size lists at $K$ alone. The maximum captured fraction in these units is at most $\sqrt{K_0\nu^\top}$ for list size $K_0$, by Cauchy. At $N=O(n^2)$ the vanishing follows subject to the [local metric argument](metric-roadmap.md) since $\nu^\top\le\nu$. This implication does not need the near-total success premise in [paired directions §9](paired-directions.md).

One cannot in general drop $F_0$ from the decoder in (5). To illustrate the key mismatch, on any positive-density table take one fibre per cell $(x,t,r)$, indexed by $F_0=(x,t)$. In each fibre use all $n^3$ inputs $a,b',c',d'$ satisfying $d'=a+b'+c'$ modulo $n$, with the five functions constant giving this target cell. The global cell load is $n^3$ as allowed for $s=2$. Retain only fibres serving at least $\lambda n^2$ paths in the first position and assign their records to these paths as evenly as possible. At fixed positive density there are $\Omega(n^4)$ paths by the average two-step degree, so small fixed $\lambda>0$ leaves $\Omega(n^2)$ fibres. Each path gets $O_\lambda(n)$ records. Thus all path and record loads are as above. The target cell is known exactly in the fibre, and together with $K$ decodes the path, but the fibre is giving the unknown letter $x$. Even without sparsity assumptions no bounded list at $K$ can recover this letter on a positive proportion of the paths. When $\nu^\top=o(1)$ the same is true of $y$.

The example is about the hypotheses on records and freezing. It does not construct sparse dense hosts. To use these results on an additional diagram one must still verify the law of the path, the decoder, and the information or list budget for the frozen inputs.

## 5. Finite checks

[Finite audit](code/check_codex_frozen_predictions.py) compares the tails in (1) at 5,028 exact rational breakpoints on 123 lists and checks 50,260 path recoveries at the key. It also checks the joint probability bounds and the information in the example of §4. It does not provide asymptotic constants for four-face removal.
