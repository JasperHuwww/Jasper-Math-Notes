# A single active test, fixed-label returns and averaged returns

**Update.** The independent [uniform tip power §§2–5](../uniform-tip-power.md) supersedes the first-step consequence (2) below. I retain the short proof because it tests an arbitrary positive-density substrip in a possibly small class of rows. The new return results in §§4–6 instead use that paper's nested rectangles and conditional tail. They do not require a rate on missing angles.

[PROOF, provisional hand proof for independent audit] We combine the positive product of [tip innovations §§2–4](tip-innovations.md) and the six-cycle of [weighted glue §1](weighted-glue.md). The new step is to condition on a **whole class of prediction histories**. The second positive test is replaced by separation of a product on the uncertain part of each class. The angular defect of a shadow enters the scale, and includes both missing crosses.

## 1. Statement

Use the half regime of [half cap §7](../half-cap.md). In a partial Latin square on $X,Y,Z$ of common order $n$ there are $(1/2+o(1))n^2$ entries and $N=o(n^3)$ four-entry sets supported on at most seven points. Put
$$
      R=1+N/n^2,\qquad v=n/R .
$$
Write $F,G,H$ for the three shadows on $XY,XZ,YZ$, $g=2G-1$, $h=2H-1$, $P_b p=z,\ T_b z=p$ at a real entry and $B_b=\operatorname{im}P_b$. All three cuts tend to $1/2$. Define two angular defects with full denominators **including the diagonal** by
$$
 \begin{split}
 \Delta_X &=n^{-3}\#\{(x,s,j):P_s x,P_j x\text{ defined},
                                  \ h(s,P_j x)=h(j,P_s x)\},\\
 \Delta_Y &=n^{-3}\#\{(k,u,w):T_k u,T_k w\text{ defined},
                                  \ g(T_k u,w)=g(T_k w,u)\}.
 \end{split}
$$
Put $A_b=\operatorname{dom} P_b$. Write $\Delta_Z$ for the version at a common symbol using $F$. All are $o(1)$. For the one-test statement below use
$$
                B=\min(v,1/\min(\Delta_X,\Delta_Y))\longrightarrow\infty .
$$
The minimum of the two defects is intentional.

Take a list of distinct triangles
$$
              (a,s,t),\quad (x,b,t),\quad (x,s,c)
$$
with missing outer pairs as in [tip innovations §1](tip-innovations.md). Write $q(a,b,c)$ for list multiplicity and $W_\tau(z)=g(a,z)g(T_b z,c)$ on $z\in B_b$. Assume only
$$
 n^{-4}\sum_\tau\sum_{z\in B_b}H(s,z)1_{\{W_\tau(z)=-1\}}=o(1).             \tag{1}
$$
There is an **absolute** $c_0>0$ with
$$
                \boxed{\quad n^{-3}\#\{\tau:q(a,b,c)\le B^{c_0}\}
                                            =o(1).\quad}               \tag{2}
$$
The dual version with the single test $F(T_b z,s)$ uses $\Delta_Z,\Delta_Y$ by transposition. With both tests use the smallest of all three defects. Each assertion is hereditary under arbitrary sublists, using the new list multiplicity and the original full denominator. In fact only the two Latin keys $(a,b,s),(b,c,s)$ and (1) are needed for (2).

This gives a power on a different scale from [tip innovations (2)](tip-innovations.md). There the exponent depends on the allowed loss, the scale is $v$ and both tests are required. No bound $\Delta_X=O(1/v)$ is assumed here. The occupied-occupied part has this bound, but the missing-missing part need only tend to zero in the half regime.

## 2. A six-cycle with two possible choices of output

Fix $b$, a set $C\subseteq X$ of density $r>0$, and $U\subseteq B_b$ with $|U|\ge \kappa n$ for fixed $0<\kappa\le 1/4$. Use a list at $b$ with $a\in C$ and maximum multiplicity at most $Q\ge1$. Suppose
$$
                     Q\min(\Delta_X/r^2,\Delta_Y/r)=o(1).                 \tag{3}
$$
Set $\alpha=\kappa/8$ and $\beta=\alpha^6/100$. Uniformly over such choices, only $o(|C|n)$ records can have
$$
       \#\{z\in U:g(a,z)g(T_b z,c)\ne h(s,z)\}\le\beta n.               \tag{4}
$$
Uniformity means that the same is true along every sequence with the indicated bound (3). No lower bound on $r$ apart from the displayed condition is used.

### 2.1. Using $s$ as output

First suppose $Q\Delta_X/r^2=o(1)$. At all but $o(n)$ values of $s$, the number of $z\in U$ with $H(s,z)=1$ is at least $\alpha n$, by cut uniformly in $U$. Delete the exceptions at cost $o(|C|n)$ by the first key. Retain the records satisfying (4). On $C\times Z$ put the matrix $M(a,c)$ equal to the number of retained $s$, at most $Q$. For each $s$ its positions form a partial matching by the two keys.

For independent uniform $a_i\in C$, $c_i\in Z$ use the six slots $(a_i,c_i),(a_{i+1},c_i)$ cyclically for $i=1,2,3$. Sum over one retained output per slot. The total mass $\mathcal C(M)$ is the six-cycle integral, at least $(\mathbb E M)^6$. For a uniform pivot $x\in X$ require every output $s$ to have $P_s x\in U$, obtaining matrix $M_x$. Then
$$
              \mathbb E_x\mathcal C(M_x)\ge\alpha^6\mathcal C(M).        \tag{5}
$$
Indeed the integral is the sixth power of the Schatten six-norm of the probability operator, hence convex, and it is monotone on nonnegative entries. We have $\mathbb E_x M_x\ge\alpha M$. See [weighted glue §1](weighted-glue.md) for a direct trace proof. This does not need $M\le1$.

Write $s_1,\ldots,s_6$ for the chosen outputs. Multiply $h(s_i,P_{s_j}x)$ over all 36 ordered tests. The diagonal is positive and the 15 unordered off-diagonal pairs give a negative product if all flips hold. If all approximations (4) hold at the six arguments, the factors from $a$ and $c$ each occur twice at every argument, giving a positive product. For fixed slots and outputs, a specified failed approximation costs at most $\beta$ in pivot probability by injectivity of $x\mapsto P_{s_j}x$. Thus the total approximation loss is at most $36\beta\mathcal C(M)$.

Fix two distinct formal slots and prescribe their two outputs. Delete an unspecified edge of the cycle at cost at most $Q$. Start at the row endpoint of the remaining path with $|C|$ choices. Traversing either prescribed edge allows at most one continuation, including the output. Each of the other three edges allows at most $n$ choices, since its output determines the next vertex by the keys. This counts at most $Q|C|n^3$ assignments in denominator $|C|^3 n^3$. Thus
$$
             (\alpha^6-36\beta)\mathcal C(M)
                                  \le 15 Q\Delta_X/r^2.                \tag{6}
$$
This proves the required estimate in the first case.

### 2.2. Using $c$ as output

For the second case use $C\times Y$ as inputs and $c$ as output. The list is now binary by the first key. Test the sign $g(p,c)$ on $U'=T_b U$. In (4) its approximation is $g(a,P_b p)h(s,P_b p)$. We must first justify the activation bound since the output distribution need not be uniform.

At any fixed $a$, a record passing (4) with fewer than $\alpha n$ occupied positions $G(p,c)=1$ in $U'$ must satisfy
$$
     \sum_{z\in U}g(a,z)h(s,z)\le -|U|+2(\alpha+\beta)n
                                          \le-\kappa n/2 .
$$
For each $a$ there are $o(n)$ such $s$, uniformly by the cut of $H$ tested against the bounded weight $1_U g(a,\cdot)$. Delete these records at cost $o(|C|n)$. Every remaining $c$ has $T_k c\in U'$ for at least $\alpha n$ pivots $k\in Y$.

Repeat the cycle with $(a_i,s_i),(a_{i+1},s_i)$ and arguments $T_k c_j$. At any fixed $a$ the fraction of $s$ giving a prescribed $c$ is at most $Q/n$, by the multiplicity bound. At fixed $s$ the fraction of $a$ is at most $1/|C|$ by the second key. A single prescribed output has probability at most $1/|C|$ by conditioning on the column. For two slots sharing $s$, pay $Q/n$ for the first output then $1/|C|$ for the second. For slots sharing $a$ or disjoint, pay $1/|C|$ for the first then $Q/n$ for the second. The remaining slots cost at most one. Hence the analogue of (6) is
$$
            (\alpha^6-36\beta)\mathcal C(M)\le
                      15(Q/r)\Delta_Y.                               \tag{7}
$$
This proves the other case of (3). The two cases can be chosen separately at each order.

## 3. Conditioning on a history class

Set $\lambda=1/3200$, $\kappa=\lambda/2$, $\alpha=\kappa/8$, $\beta=\alpha^6/100$, $\gamma=\kappa\beta$, $c_0=\gamma^2/128$. Suppose a sublist of mass at least a fixed $\delta>0$ has $q\le Q=B^{c_0}$. Take $m=\lfloor(\log B)/4\rfloor$ independent uniform symbols $z_j$ with replacement. For fixed probe symbols define
$$
 X_j=g(a,z_j),\qquad b_j=X_j-\mathbb E_a[X_j\mid X_{<j}],
        \qquad Y_j=H(b,z_j)g(T_b z_j,c)
$$
using a uniform row for prediction, with zero padding for $Y_j$. At any fixed prefix of probe symbols partition the rows into at most $2^m$ history classes $C$ by the earlier signs. Let $\mu_C(z)$ be the mean sign on a class at $z$.

Outside $o(n)$ values of $b$, $|B_b|\ge n/4$. For each such $b$ the predictions $\operatorname{sign}\mu_C$ on this strip are a list of at most $2^m$ strings. By [innovation walks §2](innovation-walks.md) all but $o(n)$ rows have more than $\lambda n$ mistakes against each string, uniformly since $2^m/v=o(1)$. Discard classes with more than half their rows exceptional, and those of size less than $n B^{-1/3}$. They cost $o(n)$ rows since $2^m B^{-1/3}=o(1)$. For every remaining class,
$$
  \sum_{z\in B_b}(1-|\mu_C(z)|)
      =2\mathbb E_{a\in C}\#\{\text{mistakes against the class prediction}\}
      \ge\lambda n .
$$
Thus $U=\{z\in B_b:1-|\mu_C(z)|\ge\kappa\}$ has at least $\kappa n$ elements. On $U$ we have $b_j X_j\ge\kappa$ at the current probe, and everywhere $0\le b_j X_j\le2$. Now (3) holds since $Q B^{2/3}/B=o(1)$. By §2 and summation over $C,b$, off $o(n^3)$ records there are more than $\beta n$ disagreements $W_\tau\ne h(s,\cdot)$ on this very strip. This estimate is uniform over the index and probe prefix. Discarded rows cost at most $n$ records per $(a,b)$.

On $B_b$ use
$$
 W_\tau=h(s,z)+2\,1_{\{W_\tau\ne h(s,z)\}}
                -4\,1_{\{H(s,z)=1,\, W_\tau=-1\}}.
$$
After multiplying by $b_j X_j$, the signed term has mean $o(1)$ by cut at fixed $a,b$ and prefix, since the records then form a subset of $s$ and the weight depends only on $z$. The last term costs $o(1)$ by (1). Under the uniform law of the sublist and the probes we obtain $\mathbb E b_jY_j\ge\gamma$ for all large orders. Take $t=\gamma/8$. By log Jensen and $\log(1+u)\ge u-u^2$ for $|u|\le1/2$,
$$
     \delta\exp(m\gamma^2/16)
           \le\delta\,\mathbb E\prod_{j=1}^m(1+t b_jY_j)
           \le Q .
$$
Indeed at fixed $b,c$ and probes the positive product has mean one over all rows by successively removing its last factor. Sum with the sublist multiplicities in the full denominator. This is impossible for the stated $c_0$, proving (2).

## 4. A single active test at every fixed return length

Here and below **the base is $v$**, with no rate on either $\Delta$. Use probability operators, including on product spaces, and let
$$
     T(a,(b,c))=q(a,b,c),\qquad M_b(a,c)=q(a,b,c),\qquad
     P=TT^*=\mathbb E_b M_b M_b^*.
$$
To avoid confusion with the original matchings, denote $M_b M_b^*$ by $L_b$. Both $T$ and each $M_b$ have row and column means at most one by the keys. Write $T_{[l]}=TT^*T\cdots$ with $l$ alternating factors, analogously $M_{b,[l]}$.

**Return conclusions.** Suppose (1) holds and the list has mass at least $\delta>0$. For every fixed $l\ge1$ there are $c,\eta>0$ depending only on $\delta,l$ with the following properties for all sufficiently large orders, in the sequential sense of the half regime.

* With $N=o(n^{5/2})$,
$$
        \int T_{[l]}1_{\{T_{[l]}\ge v^c\}}\ge\eta .                    \tag{8}
$$
* With just $N=o(n^3)$,
$$
        \mathbb E_b\int M_{b,[l]}1_{\{M_{b,[l]}\ge v^c\}}\ge\eta .       \tag{9}
$$

The latter walks keep $b$ fixed throughout, and all integrals have the original probability denominator. The dual test gives the transposed statements. For (8) the previous [return powers §1](../return-powers.md) at general subcubic count used **two** active tests. We only claim an absolute power, without the effective-rank factor. The alternative in §5 below also covers mixed prescribed labels in a specific branch. For several synchronized starting rows see [shared probes](shared-probes.md).

### 4.1. A gain at the first step

For a uniform occurrence define
$$
 e_\tau=n^{-1}\#\{z\in B_b: W_\tau(z)\ne h(s,z)\}.
$$
If $\mathbb E e_\tau\ge\epsilon>0$ on a subsequence, both (8) and (9) hold there at $N=o(n^3)$ with constants also allowed to depend on $\epsilon$. Use $m=\lfloor\log v\rfloor$ independent uniform probes. Define $X_j,Y_j$ as in §3. Use the row law $\pi=(\mu+\mathrm{Unif}(X))/2$, where $\mu$ is the row marginal of the uniform list. Let $d_j=X_j-\mathbb E_\pi[X_j\mid X_{<j}]$ for fixed probes. We do not scale these differences.

By [uniform tip power (8)](../uniform-tip-power.md) we have under the list law and probes
$$
        \Pr[d_j X_j<2\lambda']\le128\lambda'+o(1)
                    \quad(0<\lambda'\le1/64).
$$
Indeed discard histories of $\pi$-mass below $v^{-4/5}$, losing $o(1)$, since $2^m\le v^{\log 2}$. The conditional atoms on the others are $O_\delta(v^{4/5}/n)=o(1/R)$ and their retained marginal has atoms $O_\delta(1/n)$. A small $d_jX_j$ requires the smaller sign probability to be below $\lambda'$. The cost of returning from $\pi$ to $\mu$ is a factor two. This estimate is uniform in the probe index and fixed prefix of symbols.

Use $\lambda'=\epsilon/512$. The same signed identity and cut as in §3 now give, with full integral on $a,b,c$,
$$
               \mathbb E_{\mathbf z}\langle d_j,T Y_j\rangle
                       \ge\delta\lambda'\epsilon=:\xi>0.              \tag{10}
$$
The bounded centering law depends on the list and is common to all $b$. There is no conditioning of the predictor on an endpoint or on a path.


### 4.2. Converting (10) to the two returns

Choose $2h\ge l$. By Cauchy applied to (10),
$\mathbb E_{\mathbf z}\langle d_j,P d_j\rangle\ge\xi^2$.
Since $\mathbb E_{\mathbf z}\|d_j\|^2\le4$, Jensen on the spectral measure gives
$$
     \mathbb E_{\mathbf z}\langle d_j,A d_j\rangle
                       \ge\xi^{2h}/4^{h-1}=:\rho
       \qquad(A=P^h \ \text{or}\ A=\mathbb E_b L_b^h).
$$
For the second choice take the spectral measure of $L_b$ mixed over $b$ before applying scalar Jensen. No matrix convexity in the exponent $h$ is needed.

For either choice, discard the paths whose first $l$-step endpoint density is at least $v^c$, using the corresponding density in (8) or (9). If the discarded mass at step $l$ is below $\rho/8$, at most that mass is lost in the full return. The remaining return kernel $A_0$ is bounded by $v^c$ by the column bounds of the suffix, also after the final average over $b$. Thus $\mathbb E_{\mathbf z}\langle d_j,A_0d_j\rangle\ge\rho/2$ and $\int A_0\ge\rho/8$. Use the positive product with factors $1+t d_j(a)d_j(a')$, $t=\rho/64$. Log Jensen gives
$$
  (\rho/8)\exp(m\rho^2/256)
       \le \mathbb E_{\mathbf z}\int A_0(a,a')
                \prod_j(1+t d_j(a)d_j(a'))\le 2v^c .
$$
For the lower bound normalize by $\int A_0\le1$ and use $|d_j d'_j|\le4$. For the upper bound integrate in $a$ at fixed $a'$ and probes as in §3, using $\mathrm{Unif}\le2\pi$. Choosing $c=\rho^2/512$ gives a contradiction. This is the absolute version of [return powers §5](../return-powers.md) with a different first pairing.

### 4.3. The range $R=o(\sqrt n)$

Suppose $N=o(n^{5/2})$, equivalently $R=o(\sqrt n)$, so $\sqrt n=o(v)$. Split at $q=\sqrt n$. On the low part, [uniform tip power §2](../uniform-tip-power.md) implies $e_\tau>2^{-44}$ except on $o(n^3)$ occurrences. On the high part use [fresh flip (4)–(5)](../fresh-flip.md) with the tip as parameter, $s$ uniform on that tip and the set of tests where $W_\tau=-1$ inside $B_b$. The maximum conditional atom is at most $1/\sqrt n$ and the marginal atoms are $O(1/n)$ on every subsequence of positive high mass. By (1) the unmasked disagreement on this part is negligible. Thus $e_\tau=1/4+o(1)$ in occurrence measure there, since $|B_b\setminus B_s|/n=1/4+o(1)$ in mean over $(b,s)$ by cut, and the pair marginal is bounded in the full denominator. This proves (8) and (9) in this range by §§4.1–2.

## 5. The remaining branch and a prescribed sequence of outer labels

It suffices for (9) at general subcubic count to consider $\mathbb E e_\tau=o(1)$. Indeed a counterexample to uniform positive constants would allow a diagonal sequence with negligible mass above $v^{o(1)}$ for some exponent tending to zero. A subsequence with mean error bounded below is impossible by §§4.1–2. In the remaining branch we prove a stronger conclusion for each fixed number $h$ of paired steps.

Allow two lists per step, possibly different, each with $n^{-3}\sum_\tau e_\tau=o(1)$. At step $j$ use $b_j$ for both lists. The vector $\mathbf b$ is drawn independently of the initial row with an arbitrary joint law having single-coordinate atoms $O(1/n)$. Suppose for some $\kappa>0$ the common strip $D=\bigcap_j B_{b_j}$ has size at least $\kappa n$ with probability $1-o(1)$. This includes identical uniform labels and independent uniform labels, the latter by the cut estimate on $H$ and a second moment. Use independent uniform inner labels $s_1,\ldots,s_{2h}$ and a uniform initial row $a$. At step $j$ go forward from the current row on the first list by $(b_j,s_{2j-1})$ to a symbol, then backwards from that symbol by $(b_j,s_{2j})$ on the second list to the next row. Undefined evaluations discard the path. Write $a'$ for the final row and $D_{\mathbf b}(a,a')$ for the conditional endpoint density relative to uniform pairs, equivalently $n$ times the successful word probability at fixed $a,\mathbf b$ for that $a'$.

Then for any $Q=o(v)$,
$$
     \boxed{\quad\mathbb E_{\mathbf b}
       \int D_{\mathbf b}1_{\{D_{\mathbf b}\le Q\}}=o(1).\quad}         \tag{11}
$$
This is tightness of $v/D_{\mathbf b}$ in path mass. The assertion includes the case of vanishing total mass.

**Proof.** Each fixed path word acts by a partial injection by the two keys. Thus at each half-step the incoming state is subuniform even conditional on all letters. In charging an exception, omit all restrictions on the other steps. Each prescribed record at this step has mass $O(1/n^3)$ by the outer marginal and the fresh inner letter. Hence on $D$,
$$
             g(a',z)=g(a,z)\prod_{k=1}^{2h}h(s_k,z)                 \tag{12}
$$
up to $o(1)$ error in the original path and test law. In fact the two copies of $g(T_{b_j}z,c_j)$ at every paired step cancel, as do the intermediate row signs.

If (11) fails, restrict to its light endpoints and fix $\mathbf b$ retaining positive path mass, a dense strip and vanishing mean error in (12). Consider the table with rows $a$, columns $\mathbf s$ and output $a'$. Every column is injective, and the frequency of each output in any one row is at most $Q/n$. Apply the following version of [uniform tip power §2](../uniform-tip-power.md) with the shadow transposed. A positive density of positions satisfying (12) in mean is impossible.

**Details of the table reduction.** To reduce to $n$ columns, draw $n$ independent words with replacement, retaining each occurrence as a separate column. For a fixed row-output pair of prior frequency $p$, its count $L$ has $\mathbb E L^2\le(1+Q)\mathbb E L$. Delete pairs of count greater than $\sqrt{(1+Q)v}=o(v)$, losing $o(n^2)$ occupied positions in expectation. The expected total normalized comparison error tends to zero as well. Choose an outcome with positive density and vanishing error by Markov and averaging. Delete positions with more than a slowly vanishing fraction of errors. The resulting table has the needed column uniqueness and row repetition bound $o(v)$. In the cited proof replace the activation threshold $249/1000$ by $\kappa/4$, deleting $o(n)$ exceptional outputs by cut. Take $\zeta=(\kappa/4)^4/4$ and fixed comparison tolerance $\zeta^4/200$. Then (5)–(6) there and the parity contradiction still apply, since $100\zeta^4/200<\zeta^4$. This proves (11).

For the same list and one repeated uniform $b$, $D_{\mathbf b}=L_b^h$ and $\mathbb E_b\int L_b^h\ge\delta^{2h}$ by scalar spectral Jensen and the list mass. If the light part of $M_{b,[l]}$ at threshold $v^{1/2}$ is extended to $2h\ge l$, it is still bounded by $v^{1/2}$ in each fibre. Its integral on $\{L_b^h>v^{3/4}\}$ is at most $v^{-1/4}$, and on the complement use (11). The heavy part must therefore have positive mass at step $l$. This completes (9). In fact in this branch one can take any light threshold $Q=o(v)$ and then an intermediate threshold between $Q$ and $v$.

**Limit.** In (11) $D_{\mathbf b}$ is measured before averaging over the outer labels. Being heavy there does not by itself make a pair heavy in $\mathbb E_{\mathbf b} D_{\mathbf b}$. For example, averaging all translations of a cyclic group sends the permutation densities to the constant one. This illustrates the issue with the inference only.


## 6. One pair of small sets for all path lengths at a smaller count

[JOINT CONSEQUENCE, provisional] Write $\gamma_*=2^{-105}$ as in [power mask removal](../power-mask-removal.md). Suppose
$$
                      R=O(v^{\gamma_*}).                              \tag{13}
$$
In particular this holds at $N=O(n^{2+2^{-106}})$. Use any fixed number of lists satisfying just (1), with a possibly different list at each half-step. Use the sampling in §5, now **without** the common-strip hypothesis. For an odd length append one forward step with the same single-coordinate bound on the new outer label. The endpoint after an even length is $a'$, and after an odd length is $(b,c)$ including the last outer label. Write $\nu_l$ for the resulting subprobability law on the initial row and endpoint, in either case averaged over the labels.

There exist sets depending only on the host such that
$$
 \begin{split}
 J_{\rm even}&\subset X^2,\quad |J_{\rm even}|=O(nR)=O(n^2/v),\\
 J_{\rm odd}&\subset X\times Y\times Z,\quad |J_{\rm odd}|=O(n^2R)=O(n^3/v),\\
                 &\nu_l(J_{\rm parity(l)}^c)=o(1)
                  \qquad\text{for every fixed }l\ge1 .                \tag{14}
 \end{split}
$$
They work for heterogeneous products, for independent outer labels and for repeated outer labels. The constants in the cardinalities are absolute. No lower bound on the list mass is required. The conclusion persists under arbitrary thinning of the paths with their original normalization. For independent uniform outer labels and one list, the densities of the measures are exactly $T_{[l]}$. At length one this includes $q$ itself.

### 6.1. Removing two different restrictions

By [uniform tip power (2), (11)–(12)](../uniform-tip-power.md) each half-step has $g(a,z)=g(T_b z,c)$ in mean on $z\in B_b$ with the whole list denominator. Here is the boundary detail for (13). The lower exponent in (11) there is $2^{-104}$. One may therefore replace the exponent in (2) there by any fixed number strictly between $\gamma_*$ and $2^{-104}$, so the resulting threshold dominates $R$. Apply fresh flip to remove $H(s,z)$ after this trimming. Every single record still has mass $O(n^{-3})$ at its half-step by the injection argument in §5.

At a paired step let $u,w$ be its input and output rows. The middle comparison through $c$ gives
$$
           \int H(b,z)1_{\{g(u,z)\ne g(w,z)\}}=o(1)
$$
in the step and fresh-symbol law. Both $(b,u)$ and $(b,w)$ have atoms $O(1/n^2)$ even if some outer labels coincide, since each fixed word acts by a partial injection and the starting row is uniform. Apply [power mask removal (3)](../power-mask-removal.md) with $X,Z$ interchanged, activation label $b$, sign $+1$ and the entire test set $Z$. This yields
$$
             \int n^{-1}\#\{z:g(u,z)\ne g(w,z)\}=o(1).
$$
Summing over paired steps gives the same estimate for $a,a'$ at any fixed even length. At odd length use the last half-step once more, getting
$$
        \int n^{-1}\#\{z\in B_b:g(a,z)\ne g(T_b z,c)\}=o(1).          \tag{15}
$$
This argument does not require independent resampling of the outer labels. The two applications eliminate restrictions with different labels.

### 6.2. Counting all close pairs at once

Here is a finite packing detail. On a strip $S$ of size at least $n/4$, retain rows having at least $n/12$ occupied places there, and take distance to be the number of differing signs on $S$ divided by $n$. Let $r_0=1/3200$. For any disjoint classes of retained rows, each of diameter at most $2r_0$, the class sizes $u_i$ satisfy
$$
              (1/144-4r_0)n\sum_i u_i^2\le12N+n^2.                    \tag{16}
$$
Indeed at each class count common labels mapping into the strip by Cauchy. Every ordered pair loses at most $4r_0 n$ labels to a missing opposite sign by injectivity. Sum the double-positive charges including diagonals as in [innovation walks §2](innovation-walks.md). The same holds for columns on a row strip, including after a common reindexing or sign change for computing distances, with occupancy measured before the change.

Take two such families on a common index set of test positions, with two disjoint copies if necessary. Join vectors at cross-distance at most $r_0$. Repeatedly take a vertex of maximum positive current degree $d$ and remove its **neighbours** as one class. They have diameter at most $2r_0$ and the number of edges lost is at most $d^2$. The deleted classes are disjoint on each side. Thus the entire initial graph has $O(nR)$ edges by (16) on the two sides. This argument avoids any disjointness assumption on the original balls.

Use two copies of the rows on $Z$ for $J_{\rm even}$. For $J_{\rm odd}$ take each $b$ with $|B_b|\ge n/4$, using the rows on $B_b$ and the columns on $A_b$ reindexed by $T_b$. Use the above edges after the occupancy trims. Cut of $G$ gives $o(n)$ exceptions in each family uniformly per strip. The single endpoint marginals at even length are subuniform, and $(a,b),(b,c)$ at odd length have atoms $O(1/n^2)$. Thus the trims and the atypical $b$ cost $o(1)$. The distance estimates of §6.1 prove (14) by Markov.

### 6.3. Consequences and limits

For the uniform products and any threshold $Q\ge0$, (14) gives
$$
               \int T_{[l]}1_{\{T_{[l]}\le Q\}}\le C Q/v+o(1) .       \tag{17}
$$
The error is uniform in $Q$. For each fixed $p>0$ and a list of mass at least $\delta>0$,
$$
                      \sum_j \sigma_j(T)^p\gg_{\delta,p} v .          \tag{18}
$$
Indeed take $4h\ge p$. The total mass of $P^h$ is at least $\delta^{2h}$ by Jensen, and Cauchy on $J_{\rm even}$ gives $\int (P^h)^2\gg_{\delta,h} v$ where the square is entrywise. This integral is $\sum_j \sigma_j(T)^{4h}$, and $T$ is contractive. The same argument for $M_b$ gives the averaged analogue over $b$. These estimates survive deletion of any fixed number of singular values. They give no fixed positive threshold for a linear-in-$v$ number of singular values when $n/v$ can grow.

More generally the same greedy argument gives an $O(nR)$ set for the signed pair law in [power mask removal (3)](../power-mask-removal.md) after splitting by sign. Outside that set the original mass is $o(1)$ by uniform integrability on the trimmed-out vertices. This also applies fibre by fibre with the common parameter of that note, with a uniform cardinality constant and integrated error.

All assertions here concern endpoint statistics. The implication for a negligible unsigned reversal selector uses [tip innovations §5](tip-innovations.md) only to supply (1). There is no exclusion of an arbitrary such selector, no lower bound for either individual centre bit and no strict half-density gap.

### 6.4. Updated range after the relative activation refinement

[JOINT CONSEQUENCE, provisional] In (13) one may use $\gamma_1=6\cdot10^{-20}$ in place of $\gamma_*$ by [relative activation §§2–5](../relative-activation.md). In particular $N=O(n^{2+2^{-64}})$ suffices. In §6.1 use the two unmaskings with the improved thresholds. There are no further uses of $R$ in the substitutions. For the boundary, the product lower exponent there is $6.6276\cdot10^{-20}>\gamma_1$.

I checked the new change of measure. Only the bottom rows involved in an individual evaluation have to be changed, at most two of them, with density at most $1/\theta$ per row including its factor. The color sum at an active top array costs at most one. For the angle errors discard the four small-overlap column pairs using the prior top array, before applying the fixed-cost estimate. The two sides of the comparison of constants in (5) there are $0.0000253924<0.00002607575617$ to the shown precision. In the nearly-negative tail calculation the second factor from the pushed subprobability gives the needed $b_y$ on the lost-test side before division by $b_y$. At $\lambda=1/100$ the sum of coefficients is $2/(1-\lambda)^2+1/(1/4-\lambda)^2<21$, and both are increasing. The integrated second moment bound before rounding to $560$ is less than $518$. This check uses the previous angular and fresh-flip estimates as inputs.

## 7. Finite checks

[DATA] [Integer checks](check_one_test_powers.py), seed 1157377, enumerated 8,042 six-cycles before activation, 15,399 cycle-pivot pairs after activation, 2,031 prescribed-slot counts and 821 sign cancellation samples. They include 26 repeated-output tables among 28 tables. For four steps they gave 78,497 tests of (12) with the exact error parity, 40 direct endpoint laws and 160 prefix clipping checks. The packing tests charged 2,380 pairs to 1,303 disjoint classes and recorded 19,020 occupied angles including diagonals. The script uses synthetic two-key tables and small partial cyclic boards. [Tip checks](check_tip_innovations.py) also passed unchanged. These calculations do not certify the limiting claims.
