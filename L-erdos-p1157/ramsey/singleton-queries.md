# Reading letters adaptively in the fourth mask

[PROOF, provisional hand proof for priority audit] This continues [fourth mask](fourth-mask.md). Assume binary projective factors of arbitrary multiplicities with minimum order $b_*\to\infty$. The tests $f(u,y),g(x,y),h(u,v)$ and a fourth weight $W(K,x_K)$ have absolute value at most one. Here $K=\{i:x_i=v_i\}$, $s=B(u,y)=B(x,v)$, $v=R_s x$. Thus $x_K=v_K=s_K$. The law of this data is a mask of independent probabilities $1/b_i$ and then independent uniform letters on the mask. Write $L_W$ for the four-factor integral in this experiment.

## 1. Statement

Suppose a rule sees the entire fourth mask for free, then reads at most $d$ actual letters in it, adaptively, and returns a bounded number. For each fixed $d$,
$$
        \sup_{W,g,h}|L_W(f,g,h)|\to0
    \quad\Longleftrightarrow\quad
            \tau_C(f)\to0\ \text{for every fixed } C,             \tag{1}
$$
where $\tau_C$ is the operator norm test of [binary cubic §5](binary-cubic.md) twisted by entry characters of reciprocal support cost at most $C$. The same vanishing holds for any class with uniformly tight query count under the true mask and letter law, by truncating the rules. Private randomization independent of the experiment is allowed. Necessity follows from fourth mask §6.

The proof of sufficiency also permits unrestricted access to the actual letters in a **prescribed** set of bounded reciprocal cost, in addition to the stated number of adaptive inspections. Its actual number of available letters is tight by Markov. The constant cost bound is arbitrary, fixed before passing to the limit. The high-cost character example in fourth mask §7 rules out unrestricted access everywhere.

## 2. First allow all the actual letters in a fixed set of bounded cost

Let $I$ have $c(I)=\sum_{i\in I}1/b_i\le W_0$, and let $W$ depend on all mask bits and just the actual letters in $I$. Put $O=I^c$. Freeze the full experiment on $I$ and apply fourth mask (1) on $O$. Its error is uniform and zero for empty $O$. Thus, to within $o(1)$, the integral is the sum over outer fibre supports $S\subseteq O$ of
$$
 \mathbb E W_S(K_I,x_{K_I}) f(u,y)g_S(x,y)h_S(u,v),
 \quad W_S(K_I,x_{K_I})=
    \mathbb E_{A\sim\mu_O}W(K_I\cup(A\setminus S),x_{K_I}).        \tag{2}
$$
These are projections just on $O$. For $c(S)>C$, freeze $I$ again. On each support use the unweighted high-cost bound of binary cubic §7 for the frozen bounded $f$. Cauchy and orthogonality bound their **total** absolute contribution by $2/R+R e^{-C/32}$ for $R>1$.

For $c(S)\le C$ use the expansion on $I\cup S$ with weight $W_S$ and unit second-norm outer fields, allowing arbitrary sizes of the private variables in $O\setminus S$. More precisely, off $I\cup S$ expand the two fields in the common orthonormal basis of the equality bits as in binary cubic §5.1. These bits pass unchanged, and the remaining $u,y$ arguments are independent private variables. For each coefficient the bound after omitting common diagonal positions in $I$ is
$$
       \big(e^{W_0+C}\tau_{W_0+C}(f)+o_{W_0,C}(1)\big)
                                      \|g_{S,\ell}\|_2\|h_{S,\ell}\|_2.
                                                                    \tag{3}
$$
Here and below the bound is on the integral in absolute value. To detail the inputs, the exact expansion (3) of binary cubic excludes common diagonals, which already vanish on $S$. Use the unit-vector replacement of [copied coordinate §6](copied-coordinate.md) with the actual-letter factor transferred to the fresh letters as in binary cubic §9. Its norm is at most one on both sets of letters, so the exceptional-slice bounds are unchanged. The bounded density and the change-of-law estimates in binary cubic §5.1 use no centering. After extending to collisions with the indicated correction there, Fourier matching gives coefficients bounded by $\prod_{i\in I\cup S}(1+1/(b_i+1))$. All twists are supported on $I\cup S$. Parseval and Cauchy give (3), without needing to remove any zero frequencies in $I$.

To pay for omitted common diagonals on $I$ **before** unit normalization, put $E=\{\exists i\in I:x_i=y_i=u_i\}$. In (2) the sum of absolute contributions from this event is at most
$$
  \mathbb E 1_E
        \left(\sum_S |g_S(x,y)|^2\right)^{1/2}
        \left(\sum_S |h_S(u,v)|^2\right)^{1/2}
       \le \Pr(E)\le W_0/b_* .
$$
Indeed at each frozen experiment in $I$ the mean squares over $O$ sum to at most one on each side. This avoids applying an estimate for bounded fields to an individual normalized projection. Sum (3) by orthogonality, then take $C$ large and the minimum order sufficiently large at fixed $W_0,C$. This establishes the required vanishing on such $I$.

## 3. A smoothing estimate for rules with a bounded number of queries

Use the doubled walk in fourth mask (4), now with weight $r(K,s_K)r(K',s_{K'})$ for any rule $r$ of absolute value at most two reading at most $d$ letters per copy. A randomized rule denotes its mean output, and the two copies use independent coins. On each local triple $(u_i,v_i,v'_i)$ condition on the equality pattern. Use supports $D$ of the centered spaces on these patterns, as in fourth mask §3. They are **not** invariant under the new walk. For $t>0$ define $A_t$ by averaging the triple within its pattern independently with probability $1-e^{-t/b_i}$ at each position. This positive averaging operator acts by $e^{-t c(D)}$ on support $D$.

Let $H=h^{[2]},G=g^{[2]}$ as in fourth mask (4), and use $N_r$ for the new weighted walk. We have, uniformly over rules and fields,
$$
    \lim_{t\downarrow0}\limsup_{b_*\to\infty}
    |\langle G,N_r H\rangle-\langle A_tG,N_r A_tH\rangle|=0.       \tag{4}
$$
To prove this, choose a random red set independently with probability $1/2$ per position and call the other positions blue. For each path of the two rules let $U$ be the union of **distinct** actual positions read. Insert $2^{|U|}1_{\{U\text{ all red}\}}$ in the walk, averaging over these colors. The result is exact, even for adaptive rules by freezing the whole path before averaging. For fixed colors, stop with zero when a blue request is made. The remaining scalar uses just flags everywhere and the red experiment, and has absolute value at most $B_d=4\cdot 2^{2d}$.

Conditional on patterns and the whole red experiment, this is a scalar-weighted walk on blue triples. On blue supports of cost above $C$ its norm is at most $B_d e^{-C/16}$ by fourth mask (5), which allows any bounded scalar function of the two flag words. The same bound in the full pairing follows by Cauchy on the red experiment since each side has its ordinary red marginal. On other blue supports the bound is $B_d$. The estimate works on either input or output. For fixed $D$ of cost above $4C$ the blue cost has mean $c(D)/2$ and variance at most $c(D)/(4b_*)$. Its probability of being at most $C$ is at most $1/(C b_*)$. Thus for any unit field supported above $4C$ the mean norm of its low-blue projection is at most $(C b_*)^{-1/2}$ by orthogonality and Cauchy. The colors were sampled independently of this field. Consequently the pairing with one such field and any unit field on the other side is at most
$$
                     B_d(e^{-C/16}+(C b_*)^{-1/2}).
$$
On supports of cost at most $4C$ the smoothing error in norm is at most $4Ct$. The uncolored walk has norm at most four by the ordinary marginals. Telescope on the two fields, then take $C$ large and $t$ small. This proves (4). In particular the approximating fields are pointwise bounded by one, and for either $Z=A_t H,A_t G$,
$$
     \sum_i b_i^{-1}\mathbb E |Z(z)-Z(z^{(i)})|^2
       = 2\sum_D c(D)e^{-2t c(D)}\|\text{original field}_D\|^2
       \le 1/(e t).                                               \tag{5}
$$
Here $z^{(i)}$ independently refreshes position $i$ within its pattern.


## 4. Which positions need their actual letters?

Let $p_i$ be the probability that the original rule for $W$ queries $i$, repetitions counted only once. This includes the probability that $i$ belongs to the mask. For $0<\alpha<1$ put
$$
     I=\{i:b_i p_i>\alpha\},\qquad c(I)\le d/\alpha,
 \qquad W_I=\mathbb E[W\mid K,x_{K\cap I}].
$$
Call other positions light. Apply §§3–5 to $r=W-W_I$, using a fair choice between twice the ordinary answer and minus twice the answer with fresh independent letters simulated at every light query. Cache simulated letters. The second branch never needs to see any true light letter. In particular its inclusion cannot increase the actual light query probabilities. The residual has mean zero over all light letters given the mask and all allowed letters in $I$.

Fix the pattern word and generate the doubled walk by choosing flags, then a state pair at each position from the conditional transition with its uniform input. Both the input and output states have the ordinary product law within patterns conditional on all flags, and conditional on either state the flags still have their original law. A queried letter is the flagged second or third entry of the local state at **either** end.

If a light position is actually queried, refresh the entire local state pair by an independent copy conditional on its flags and pattern, doing this just once at its first actual query. Store the original answer for later requests. The algorithms use only the original answers. The change concerns the arguments of the two smoothed fields in the pairing. After all requests, conditional on the flags, on the state pairs in $I$ and on the transcripts, the light state pairs in the fields have their original product law conditional on the flags. Indeed unqueried pairs are still fresh and the queried pairs are independent replacements. The same holds at any stopping prefix of the transcripts.

We bound the cost of this change for either smoothed field $Z$. At fixed patterns let $z$ denote its ordinary one-end state and put
$$
    D_i(z)=\mathbb E[|Z(z)-Z(z^{(i)})|^2\mid z],\qquad 0\le D_i\le4 .
$$
For each of the two rules $j$ and light $i$, define $P_{ji}(z)$ as follows. Force $i$ into that rule's mask, sample the rest of **its own** mask normally, answer all requests in $I$ using the corresponding second or third coordinates of $z$, and supply light letters by independent uniform samples. Take the probability that the rule requests the actual light letter at $i$. The decision to make this first request uses no letter at $i$. Thus
$$
             \mathbb E_z P_{ji}(z)\le b_i p_i\le\alpha,\qquad
             \operatorname{Var}_z P_{ji}\le b_*^{-1} b_i p_i.     \tag{6}
$$
For the variance, given the rest of the mask $A$ this decision probability is a $[0,1]$ function $q_A$ of the state only on $I\cap A$. In the product support decomposition the squared norm on each nonempty support $D\subseteq I$ of its average is at most
$$
       \Pr(D\subseteq A)\,\mathbb E_A\|(q_A)_D\|^2
                      \le b_*^{-1}\mathbb E_A\|(q_A)_D\|^2
$$
by Cauchy. Sum and use $q_A^2\le q_A$. Uniformity of the queried coordinate of a state within any pattern ensures the first bound of (6), without a loss from the pattern conditioning.

The expected **sum** of squared changes along all steps for $Z$ is at most
$$
                \sum_{j=1}^2\sum_{i\notin I}
                     b_i^{-1}\mathbb E_z[P_{ji}(z)D_i(z)].         \tag{7}
$$
Here is a justification of the law in this estimate. Fix both flag words, the states on $I$ and the path just up to a first request at a light $i$, excluding its answer. At that time the light state pairs in the fields are still a product with their given flags. The replacement at $i$ therefore costs the integral of $D_i$ over ordinary light states at the specified end, conditional on the states on $I$. This integral does not depend on either flag word. Sum over paths, bounding the probability of a request in the union by the two individual request probabilities. For either path separately the earlier original light answers have independent uniform letter law on distinct queried coordinates, with repeats cached. The states on $I$ at the specified end are independent of the flags. Their relevant entries supply the exact answers at that end, including for the output since a flagged letter stays fixed. Integrating over the flags gives $b_i^{-1}P_{ji}$ for the individual probability. This proves (7) without asserting independence of the two paths or of their masks conditional on the patterns.

At fixed patterns (5) holds with the same bound, since the original fields are bounded by one there. The mean parts of (7) contribute at most $2\alpha/(e t)$. For the centered parts use (6), $\sum_i p_i\le d$, $D_i^2\le4D_i$ and weighted Cauchy. The total in (7) is at most
$$
                2\alpha/(e t) + 4\sqrt{d/(b_* e t)} .             \tag{8}
$$
There are at most $2d$ refreshes. The expected absolute difference between the initial and final smoothed field is at most the square root of $2d$ times (8) under the radical, by telescoping and Cauchy. Apply the estimate on both ends, paying a factor four for the product of rule outputs. No query limit is placed on the **mask bits**.

## 5. Decoupling the remaining answers

After the refreshes the expectation of the product of the fields conditional on both masks, the state pairs in $I$ and the transcripts is bounded by one and is independent of the transcripts given these masks and pairs. In the two rules replace the light answers used by the second rule by a new independent list. Given those same masks and pairs, each residual has conditional mean zero, and their product now has mean zero.

For the cost couple the independent answers to the original ones up to the first light request common to the two rules. One may run the first rule to completion and resample only its queried light letters for use by the second, keeping the other letters unchanged. Unqueried letters are fresh given the first transcript. The expected absolute error is at most eight times the probability that some true light query of the first rule is in the **entire** second mask. For this estimate remove pattern conditioning. Under the original independent $u,v,v',s$ law the second mask $[v'=s]$ is independent of $(u,v,s)$ and the first rule's coins, since $v'$ is uniform independent. Each bit has probability $1/b_i$. Thus the cost is at most $8d/b_*$, irrespective of how large the intersection of the complete masks typically is.

Combining this with (8), (4) and Cauchy in the original bounded $f$ proves
$$
              \lim_{\alpha\downarrow0}\limsup_{b_*\to\infty}
                         |L_{W-W_I}|=0.                           \tag{9}
$$
Explicitly, first choose the smoothing accuracy, fixing $t>0$ depending on $d$ and this accuracy. Then take $\alpha$ small at fixed $t$, and pass to sufficiently large minimum order at fixed $d,t,\alpha$. Section 2 applies with $W_0=d/\alpha$. This proves (1).

The replacement in (9) is in the tested integral only. It does not approximate the rule in its own second norm. No uniformity for arbitrary unbounded query budgets is inferred.

