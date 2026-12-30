# Fixed separation for products of two sign families

[PROOF, provisional hand proof] This strengthens the approximation test of p1157 [rectangle labels §§1,2,6](../rectangle-labels.md). Use one six-cycle as in [product columns §1](../product-columns.md), keeping its unrestricted weight until the end. In particular the radius below does not depend on the density being tested. Section 4 gives a quantitative application to the joint prism estimate. No rate of convergence to the half regime is needed.

## 1. Finite statement

Use $n$ labels $s$, tests $z$ with a probability law, and at most $n$ row arguments $x$ in a set $D$. For each $z$ let $A_z$ be a set of active labels with an assigned row $T_zs\in D$ for each such label. For signs $f(x,s)$ assume
$$
   f(T_zs,s)=1,\qquad
   \Pr_z[s\in A_z,\ T_zs=x]\le 1/n
$$
for all $s,x$, the first condition on active positions. Count ordered pairs in
$$
 \Delta=\mathbb E_z n^{-2}
   \#\{s,t\in A_z:f(T_zs,t)=f(T_zt,s)\}.
$$
Include the diagonal. Let $P,R$ be arbitrary finite probability spaces. At each $(p,r)$ prescribe a subprobability distribution $b_{pr}(s)$ on the labels satisfying
$$
   \mathbb E_p b_{pr}(s)\le C/n,\qquad
   \mathbb E_r b_{pr}(s)\le C/n                                  \tag{1}
$$
for every fixed label and remaining coordinate. Take arbitrary sign families $u_p,v_r$ on $D$ and signs $\sigma_{prs}$. Assume on the support of $b$ that
$$
   \Pr_z[s\in A_z]\ge a,\qquad
   \#\{x\in D:f(x,s)\ne\sigma_{prs}u_p(x)v_r(x)\}\le \delta n.
$$
Write $B(p,r)=\sum_s b_{pr}(s)$ and $q=\mathbb E B$. Draw three independent $p_j$ and three independent $r_j$ using the two laws, with indices modulo three. Write
$$
   \mathcal C(B)=\mathbb E\prod_{j=1}^3 B(p_j,r_j)B(p_{j+1},r_j).
$$
Then
$$
        \boxed{\quad (a^6-36\delta)\mathcal C(B)
                    \ \le\ 15 C^2\Delta,\qquad
                         \mathcal C(B)\ge q^6 .\quad}              \tag{2}
$$

For a partial Latin table of order $n$ containing entry $s$ at $(p,r)$, take uniform spaces and $b_{pr}(s)$ the entry indicator. Then $C=1$. Both multiple labels per position and repetitions of sampled vertices are permitted in (2). The bound on atoms in (1) is only on the indicated conditional averages.

### Proof

Let $B_z(p,r)=\sum_{s\in A_z} b_{pr}(s)$. For any real matrix $B$ put $M_{pr}=B(p,r)\sqrt{\Pr(p)\Pr(r)}$. Then $\mathcal C(B)=\operatorname{tr} (M^\top M)^3$. This is convex in $B$. Indeed along $M+tH$, with $J=(M+tH)^\top(M+tH)$, the second derivative is
$$
              6\operatorname{tr}(J(J')^2)
                  +6\operatorname{tr}(J^2 H^\top H)\ge0 .
$$
Each trace of a product of two positive semidefinite matrices is nonnegative. The formula as a cycle product shows monotonicity on nonnegative entries. Consequently
$$
             \mathbb E_z\mathcal C(B_z)\ge
             \mathcal C(\mathbb E_z B_z)\ge a^6\mathcal C(B).
$$
Also $\mathcal C(B)$ dominates the sixth power of the operator norm of $M$, hence $q^6$ by the two square-root probability vectors.

At the six successive positions of the cycle sample a label independently given the vertices, omitting the sample on any failure of the subprobability distributions. This has total mass $\mathcal C(B)$ before any activation, and $\mathbb E_z\mathcal C(B_z)$ for joint activation. Denote the six labels by $s_j$ in cyclic order for the next argument. If all 15 flip tests are good on an activated sample, then
$$
             \prod_{i,j=1}^6 f(T_zs_i,s_j)=(-1)^{15}=-1
$$
because the six diagonal factors equal one. On the other hand, if all 36 product approximations are correct, for each fixed argument the six factors multiply to the product of the six scalars, by cancellation at the three $p$ and three $r$ vertices. Raising to the sixth power gives $+1$. Thus some test must fail.

Ignoring the other four positions for an upper bound, any specified pair of labels at two distinct slots has mass at most $C^2/n^2$. For adjacent slots condition on their common vertex and use (1) on the other two vertices. For disjoint slots use independence. These are formal positions, so coincidences of sampled values require no deletion. Therefore the 15 flips cost at most $15C^2\Delta$.

For an approximation error, first fix **all six** vertices and labels. As $z$ varies, the label supplying the row argument hits any one of the at most $\delta n$ bad arguments with mass at most $1/n$. This includes the six diagonal tests. The cost of the 36 tests is at most $36\delta\mathcal C(B)$. Retaining this last factor is essential. Subtraction proves (2).

## 2. Consequences in the half regime

Use a partial Latin square $E$ at half density with $N=o(n^3)$ as in [half cap §7](../half-cap.md). Here $f=2F-1$ is its row-label shadow sign. Use as tests the uniform symbols $z$, with $T_zs$ the actual row at $(s,z)$, active only for a defined row in $D$. Then $\Delta=o(1)$ and the two finite test assumptions hold by the flip and Latin uniqueness. For $|D|\ge d n$, activation is at least $d/2-o(1)$ except on $o(n)$ labels by the cut of $F$. For fixed $C$, deleting them from $b$ costs $o(1)$ total mass by (1).

It follows that for each fixed
$$
                    \delta<\frac{(d/2)^6}{36},                   \tag{3}
$$
the mass admitting the indicated approximation up to $\delta n$ mistakes is $o(1)$, **uniformly** over $D$, the signs, and the distributions with a fixed atom constant. The conclusion follows by restricting $b$ to good entries, retaining its original normalization. Thus it applies to a distribution with no prior approximation hypothesis. For the untrimmed mass $q$ we get
$$
 \mathbb E_{p,r}\sum_s b_{pr}(s)
  \frac1n\#\{x\in D:f(x,s)\ne\sigma_{prs}u_p(x)v_r(x)\}
                       \ \ge\ \frac{(d/2)^6}{36}\,q-o(1).
$$
Take any fixed radius strictly below the threshold and finally let that radius increase to the threshold. In particular the conclusion is linear in the selected mass. The finite estimate also permits growing $C$ if $C^2\Delta=o(1)$ and the mass on labels of insufficient activation is negligible.

For comparison, a second proof using rectangles would average their fourth-order counts before gluing. Weight pairs with the same first label $s$ by $1/R_s$, where $R_s$ counts all first-slot-$s$ rectangles. The activated mass then has lower bound $a^8\sum R_s$ by Cauchy. Dropping $R_s<\tau n^3$ costs at most $\tau n^4$ in the Latin case. The one-cycle proof avoids this truncation and gives the better power in (3).

## 3. Weighted pairs of profiles

Let $L$ be any second partial Latin table on triples $(p,s,t)$. On a common strip $D$ of size at least $dn$ use $U_{ps}(x)=f(x,s)v_t(x)$, with arbitrary $v_t$. For any list of ordered pairs of cells at a common $p$, assigning weights in $[0,1]$ to the pairs, let $q$ be their mass divided by $n^3$. Let $A$ be their weighted total number of mismatches between the profiles, allowing an arbitrary sign for each comparison, divided by $n^4$. Then
$$
                  A\ge ((d/2)^6/36) q-o(1).                      \tag{4}
$$
Indeed if a positive mass of pairs has distance at most $\delta n$ after reorientation for $\delta$ as in (3), choose at each $p$ a single reference cell maximizing its number of such partners. This retains a positive density of cells since there are at most $n$ references per pivot. Take $u_p$ to be the reference profile. This contradicts §2. The same proof applies to a list with arbitrary weights, since its near part is bounded by the unweighted count. No common choice of test signs between different pivots is required.

## 4. An explicit prism gap

[JOINT PROOF, provisional] In the notation and under the assumptions of [strict prism](../strict-prism.md), the argument allows
$$
                 \limsup P\le 1/128-2^{-320}.                     \tag{5}
$$
The inputs here are the error budgets of [prism constant §§1–4](../prism-constant.md), initially giving $2^{-6144}$, and the new linear estimate (4). All losses below are in full denominators up to an additive $o(1)$, with constants fixed as $n$ increases.

Use $d_0=2^{-160}$ in place of the scalar deficit parameter there and $\epsilon=2^{60}d_0=2^{-100}$. Under $P\ge1/128-d_0^2$, the scalar and completion bounds in its §§1–2 hold with these constants. In particular the vertex halves are within $2^{35}d_0$ of $1/2$, the uncovered mass in each projection and the mixed entry error are at most $\epsilon$, and the mixed-transfer and mixed-skew errors used there are at most $2^4\epsilon,2^5\epsilon$ respectively. The skew bound here requires an actual member of the pair. The numerical cutoffs $1/10$ and $3/20$ are unchanged since the half-size errors still give fewer than $3n/20$ candidates at typical outer pairs.

Every opposite strip in the two profile arguments has size at least $0.49 n$. As $(0.49/2)^6>36\cdot 2^{-18}$, (4) gives
$$
                           q\le 2^{18}A+o(1).
$$
For each of at most eight same-class skew failure lists in prism constant §3 the mismatch mass is at most $2^{15}\epsilon$. The bound for each list is now $2^{33}\epsilon$. Allowing the uncovered positions, one can take
$$
                           \beta=2^{37}\epsilon=2^{-63}
$$
for the same-class skew error. In §4 there, for each of the two row signs and the two orientations of a same-block angle, the weighted mismatch mass in the second lift is at most $2^{15}\beta$. Thus the eligible centre failures in this piece have mass at most $2^{33}\beta$. Incorporating the two original skews, uncovered cells, the mixed entry errors and the opposite-half lift as in that section gives a total at most
$$
       4\cdot 2^{33}\beta+4\beta+7\epsilon+2^6\beta
                    \ \le\ 2^{36}\beta=2^{-27}.
$$
Finally the two orientations of each arc pair, the three arc placements and the factor sixteen from simultaneous activation in [strict prism §2](../strict-prism.md) give $P^2\le96\cdot 2^{-27}+o(1)$. This contradicts $P>2^{-8}$. This calculation concerns the second moment. It does not give an occupancy gap, nor an explicit order threshold.

## 5. Checks and scope

[DATA] [Finite checks](check_weighted_glue.py), seed 1157288. On 24 Latin tests, direct enumeration gave 55,828 cycles and 133,078 jointly activated samples. The script checked 4,707 slot loads, every activated sign product with all errors retained, the unrestricted and activated traces and the final finite bound. Fifty-six fractional examples with nonuniform vertex laws gave 3,248 adjacent two-label load tests. The last comparisons in §4 passed in exact rational arithmetic. The numerical tests do not certify the limiting hypotheses or the earlier parameter deductions. The script also checks the fixed-fibre cancellation of [reverse transpose §1](reverse-transpose.md).

## 6. Any fixed number of factors with only one-coordinate atom bounds

[PROOF, provisional hand proof] The same type of **density-independent** separation holds for $k\ge2$ factors. The hypotheses on the distribution of the label need only refer to **one** free coordinate at a time. This is stronger than asking for estimates conditional on all other coordinates and freezing $k-2$ of them. The price is a smaller radius.

Let $P_1,\ldots,P_k$ be arbitrary finite probability spaces in product measure. For each $\mathbf p$ prescribe a subprobability distribution $b_{\mathbf p}$ on the $n$ labels. Assume for every $j$, each fixed $p_j$ of positive mass, and each $s$,
$$
             \mathbb E_{\mathbf p\setminus p_j} b_{\mathbf p}(s)
                                   \le C/n .                      \tag{6}
$$
Keep $\Delta=o(1)$ and the two finite test assumptions of §1. Suppose all supported positions have activation at least $a>0$. Let $m$ be the least odd integer at least $k$, put $h=2m$ and
$$
          \gamma=(a/8)^{m^k},\qquad \delta_*=\gamma/(2h^2).
$$
For arbitrary signs $\sigma_{\mathbf p,s}$ and $u_{j,p_j}(x)$ the total mass on which
$$
      f(x,s)=\sigma_{\mathbf p,s}\prod_{j=1}^k u_{j,p_j}(x)
                   \quad\text{off at most }\delta_* n
                   \text{ arguments in }D                        \tag{7}
$$
is $o(1)$, for fixed $k,C,a$. The statement is uniform over the free spaces and the sign choices. As before the half regime permits $a$ arbitrarily close to $d/2$ from below by deleting negligible label mass. Use §1 for a better radius when $k=2$.

### 6.1. Choice of a pattern

Take $m$ independent variables $p_{j,i}$ from $P_j$ for each $j$, with $i$ modulo $m$. Use these $h$ slots as $i$ ranges over the residues.
$$
          (p_{j,i})_{j=1}^k,\qquad
          (p_{j,i+j-1})_{j=1}^k .
$$
Each variable occurs twice. Two distinct slots share at most one variable, since the shifts are different modulo $m$. For a function $B$ of $k$ variables let $t(B)$ be the expectation of the product of its values at the slots. Write $\|\cdot\|_\square$ for the supremum of absolute integrals on coordinate boxes. If $B,B'$ take values in $[0,1]$ then
$$
                  |t(B)-t(B')|\le h\|B-B'\|_\square .            \tag{8}
$$
Indeed, telescope and in each term fix the variables outside the distinguished slot. Every other slot contributes a constant or a one-variable function in $[0,1]$. Write these as averages of indicators. Also
$$
                        t(B)\ge(\mathbb E B)^{m^k}.                \tag{9}
$$
One may insert all missing factors of the complete $k$-partite box with $m$ vertices per side, since every factor belongs to $[0,1]$. Its density is at least the displayed power by duplicating each vertex to $m$ copies in turn and using Jensen conditional on the other variables at that step.

### 6.2. Relative activation on a product subspace

Suppose towards contradiction that (7) holds on mass at least $q>0$ along a subsequence. Restrict $b$ to that mass. Put $B=\sum_s b_{\mathbf p}(s)$, $B_z=\sum_{s\in A_z} b_{\mathbf p}(s)$. Thus $0\le B_z\le B\le1$ and $\mathbb E_z B_z\ge aB$ pointwise.

For any fixed $\lambda>0$ there is a product subspace (a coordinate box with normalized restrictions) of measure at least a constant depending only on $q,k,\lambda$, on which
$$
                  \rho=\mathbb E B\ge q,\qquad
                  \|B-\rho\|_\square\le\lambda .
$$
Indeed if the cut estimate fails on the current box, split each side by a witnessing set. A positive deviation gives a positive integral greater than $\lambda$ on one cell. A negative deviation yields a positive integral at least $\lambda/2^k$ on some other cell. Its relative size and the increase in density are both at least $\lambda/2^k$. This iteration has bounded length. On restricting the free variables to this subspace (6) persists with a larger fixed constant, at most $C$ divided by the measure of the subspace. Below use only the restricted product law.

For fixed $\xi>0$, any $U\in[0,1]$ on this product has a conditional expectation $V$ on a product partition with at most $L=2^{k\lceil 1/\xi^2\rceil}$ cells and $\|U-V\|_\square\le\xi$. Start with the one-cell partition. Any witnessing box for a larger error increases squared $L^2$ energy by more than $\xi^2$ on refining all coordinates by its sets, by orthogonal projection and Cauchy. The energy is at most one. For each $z$ separately apply this to $U=B_z$ with the same bound $L$. Clip $V$ above at $\rho$ to obtain $V_z$. The total clipping loss is at most $L\lambda$, since $B_z\le B$ and on each cell the positive integral excess of $B$ over $\rho$ is at most $\lambda$. Thus
$$
              \|B_z-V_z\|_\square\le \xi+L\lambda,\qquad
                      0\le V_z\le\rho .
$$
Choose $\xi$ small enough and then $\lambda$ small enough, using only $q,k,a$, that
$$
  L\lambda\le aq/4,\qquad
  h(\xi+L\lambda)\le (a/2)^{m^k} q^h/2,
   \qquad h\lambda\le q^h .
$$
The choice of the subspace is made **after** these parameters.

By (8) we have $t(B)\le2\rho^h$. Also $\mathbb E_z\mathbb E V_z\ge a\rho-L\lambda\ge 3a\rho/4$. Directly averaging (8) and (9) gives
$$
       \mathbb E_z t(B_z)
       \ge \rho^h(3a/4)^{m^k}-h(\xi+L\lambda)
       \ge \tfrac12\rho^h(a/2)^{m^k}
       \ge \gamma\,t(B).                                      \tag{10}
$$
This proves the assertion for every $0<a\le1$.

### 6.3. Parity and error costs

Sample a label at every slot, independently given the variables. By the linear intersections in §6.1 and (6) after restriction, the probability of any specified two labels in two distinct slots is $O(n^{-2})$. The constant can depend on $q$ because this term will multiply $\Delta=o(1)$. On joint activation the $\binom h2=m(2m-1)$ negative comparisons give a negative total sign as this number is odd. The product predictions give a positive total by even occurrence of every variable at each test row, then the even number $h$ of test rows. As in §1 a union bound after fixing all variables and labels charges at most $h^2\delta_* t(B)$ to the approximation tests. Therefore
$$
           \gamma\,t(B)\le O(\Delta)+h^2\delta_* t(B).
$$
This is impossible by $t(B)\ge q^{m^k}>0$. All regularity parameters are fixed before the limit in $n$. The contradiction does not need a rate in the host angles.

An example of the scope of (6) uses three independent uniform pairs $p_j=(a_j,b_j)$ over a cyclic group of order $l$ and the label
$$
                   (a_1+b_2,\ a_2+b_3,\ a_3+b_1).
$$
Here $n=l^3$. Conditional on any single pair the label is uniform, but fixing two pairs fixes one component. The remaining atom bound is only $1/l^2$. No partition of the three coordinates into two groups therefore satisfies both one-sided bounds of §1 with a fixed constant for these same labels.

[DATA] [Multiple-factor checks](check_multi_glue.py), seed 1157289. The incidence and parity scan through $k=33$, including repeated tests at $k=3$, checked 25,630 pair intersections. On all 256 binary tables with two choices per coordinate at $k=3$, the box lower bound, cut estimate with a comparison table and clipping estimate on a product partition passed. The cyclic example passed 74,814 conditional atom counts for $2\le l\le5$. For $l=2$ all 15 distinct slot pairs had the uniform joint label law. The asymptotic density increment and partition argument remain hand proofs.
