# A weighted nonplanar test and averaging on groups of rows

[PROOF, provisional hand proof] The argument below applies the mixed-table theorem of [grid transfer §4](grid-transfer.md) after random sampling. For the half-density application we assume $N=o(n^3)$. No rate from the removal lemma is needed.

## 1. A weighted test

Take a fixed connected linear triple pattern with $e$ nodes (triples) and $v$ variables, each variable belonging to one or two nodes, as in grid transfer §4. Use a separate finite probability space for each variable. The joint law is the product law, even when some of the spaces are identical. Each node $r$ carries its own nonnegative table $K_r$ in three variables. Suppose for $m\to\infty$ that
$$
          0\le K_r\le m,\qquad
          \int K_r\,d\mu_j\le1\quad(j\text{ at }r)                 \tag{1}
$$
where each integral is over one coordinate with the other two fixed. The integral of the product is at most $m$. Indeed bound the table at a chosen root by $m$, fix the variables outside a spanning tree and integrate out the adjacent tree variables, proceeding away from the deleted root. Equivalently, if the child has descendants, use the bound one on the entire descendant subtree conditional on its incoming variable by induction from the leaves.

Suppose the intersection graph contains a subdivision of $K_{3,3}$, with a branch table $F=K_{r_0}(x,y,z)$. Suppose for some sign function $f(x,y)$ that
$$
     \Delta_F=\mathbb E_{x,x',y,y',z}
             F(x,y,z) F(x',y',z)1_{\{f(x,y')=f(x',y)\}}=o(1).
                                                                    \tag{2}
$$
The two draws of each coordinate are independent with replacement. Then
$$
                          \mathbb E\prod_r K_r=o(m).             \tag{3}
$$
Only one specified branch needs (2).

**Proof.** Set $h=\lfloor m/(12e)\rfloor$. For each variable draw $h$ independent samples from its law, independently across variables. Treat the *indices* as the new domain. Conditional on the samples, independently put each triple of indices into its own node relation with probability $K_r/m$ at the sampled entries. Within each relation delete all entries sharing a pair of indices with another entry. This yields partial Latin tables.

For any prescribed assignment of one index to each variable, expose the chosen samples and the success of its $e$ entries. Each possible competitor of such an entry differs in only one index, using a fresh independent sample of that variable. Hence by (1) its conditional inclusion probability is at most $1/m$. No independence between competitors is needed. By the union bound all chosen entries survive with conditional probability at least $1-3e(h-1)/m\ge3/4$. Thus the expected number of surviving assignments is at least
$$
                    \tfrac34 h^v m^{-e}\mathbb E\prod_r K_r .
$$
If the product integral were $\Omega(m)$ on a subsequence, this would be $\Omega(h^{v-e+1})$. Every outcome is bounded above by $h^{v-e+1}$ by Latin propagation. With probability bounded below we would obtain a positive proportion of that bound. The mixed result of grid transfer §4 and its return to genuine grids in §3 then give $\Omega(h^4)$ nine-point grids **in the sampled table at $r_0$**, with probability bounded below.

On its first two coordinates use the sampled sign $f$. Every genuine tripartite grid has three angles at the third coordinate whose opposite crosses would require three signs to be pairwise opposite, as in [crossed spectrum §4](crossed-spectrum.md). One fails. A fixed failed angle has $O(h)$ completions by propagation on the remaining four-cycle. But the expected number of failed angles with distinct row indices and distinct column indices, even before deletion, is at most
$$
                         h^5 m^{-2}\Delta_F=o(h^3)
$$
by the independent sampling of those four indices, the common third index and the two entry coins. This contradicts the grid lower bound. Equality of sampled *values* at distinct indices causes no exception.

## 2. A smoothed Latin table

Write $E(x,i,z)$ for the edge indicator, $f$ for the $X,Y$ shadow sign, $P_i$ for the matching at $i$, and $M_i$ for its pullback. Fix a set $J\subseteq Y$. Group some of the rows into disjoint nonempty classes of sizes at least $n/m$. Write $\Pi$ for the orthogonal projection which averages in each class and vanishes on the remaining rows. Assume
$$
       \varepsilon=\mathbb E_{x,i}1_{\{i\in J\}}
             \sum_y\Pi_{xy}1_{\{f(x,i)\ne f(y,i)\}}=o(1).
                                                                    \tag{4}
$$
Here $\Pi_{xy}$ are ordinary matrix entries. All denominators outside the class averages are full. In particular no positive lower bound on $|J|/n$ is needed for the estimate. Define
$$
                  K(x,i,z)=n1_{\{i\in J\}}(\Pi M_i)_{xz}.
$$
By Latin uniqueness in each direction and the row and column sums of $\Pi$ being at most one, (1) holds. This includes the entry cap $n\max\Pi_{xy}\le m$.

The original normalized failed angles at a common $z$ have mass $o(1)$ by [half cap §7](../half-cap.md). For $K$ their mass is at most that original mass plus $2\varepsilon$. Indeed expand the two row averages by first taking two original edges $(y,i,z),(y',i',z)$ with $i,i'\in J$, then independently drawing $x,x'$ by $\Pi$ from $y,y'$, discarding uncovered rows. For the first new error charge $f(x,i')\ne f(y,i')$. Fix $y,i'$ and the first resampling. At most $n$ choices of $z$ remain and each determines $i,y'$ if they exist. The second resampling has mass at most one. Divide by $n^3$ and sum, giving at most $\varepsilon$. The second error is symmetric. Thus (2) holds.

For $w$ with uniform label marginal $i$ and arbitrary matrices with $|B_w|\le M_i$ entrywise, set $C_w=1_{\{i\in J\}}\Pi B_w$. Then both crossed fourth traces of $C_w$ are $o(m)$. Take absolute values in the expansion, use the uniform marginal after replacing $|C_w|$ by $1_{\{i\in J\}}\Pi M_i$, and apply (3) to the graph in [crossed spectrum §1](crossed-spectrum.md). At word length one the graph has 16 nodes and 24 variables. The product integral with tables $K$ is exactly the unrestricted nonnegative trace, since $n^{16-24}=n^{-8}$. This calculation concerns ordinary matrix actions. It uses no estimate on the independence of the resampled rows after conditioning on a successful walk.

## 3. What is captured on the selected probes

Use the single-letter comparisons of [sparse columns §1](sparse-columns.md) with $u_k=f(\cdot,k)$, $v_k=h(k,\cdot)$, and $B_w=\operatorname{diag}(c_w)M_i$. Suppose the selected incidence mass of pairs with $i\in J$ is at least $\alpha>0$, with vanishing full mean squared error $\zeta$. Replace the selected probe sets $S_w$ by the empty set outside $J$. Then one subspace $W\subseteq\operatorname{im}\Pi$ of dimension $o(m)$ satisfies for each fixed $a\ge1$
$$
   \mathbb E_w n^{-a}\sum_{\mathbf k\in S_w^a}
      \operatorname{dist}^2\left(\Pi\prod_{l=1}^a u_{k_l}, W\right)
                    =o(1).                                        \tag{5}
$$
Indeed use [crossed spectrum §6](crossed-spectrum.md) on $C_w$ for odd degrees and on its unsigned counterpart for even degrees. Choose the output tests in the image of $\Pi$, so the two spaces there can be taken in that image. For a tuple normalize the residual of the displayed projected product to a unit vector $y$ when nonzero. On $i\in J$, $\langle y,C_w v\rangle=\langle y,B_w v\rangle$, and likewise in the unsigned case. Thus the original mask calculation (10) of that note applies unchanged with the projected distance on the left. Indeed $\langle y,u\rangle=\langle y,\Pi u\rangle$ for the product $u$. At test tolerance $\xi$ the sum of the two dimensions is at most $\xi^{-16}$ times the sum of the output traces. The left side of (5) is at most $2\xi+2\sqrt{a\zeta}+\|f/n\|_{\rm op}$. Take $\xi\downarrow0$ slowly using §2.

Suppose (4) also holds on a set $D$ of allowed probes and that the selected mass with $k\in D,i\in J$ is bounded below by $\alpha$. Restrict the sets $S_w$ accordingly. Let $X_0$ be the covered rows. In (5) one may replace $\Pi$ in the target by multiplication by $1_{X_0}$. Indeed the normalized squared error of that change is at most $4a$ times (4) on $D$, by Jensen and the union bound for sign products. Consequently for some common $S\subseteq D$ of size at least $\alpha n/2$ the tensor powers of $f(x,\cdot)|_S$ for $x\in X_0$ admit rank $o(m)$ approximation in every fixed degree, with vanishing squared error in the full row denominator and the probability measure on $S$. Use the positive mass of such $S_w$, a slow diagonal choice and the transpose argument of [tensor packing §5](../tensor-packing.md).

For any fixed $\delta,\beta>0$, after removing at most $\beta n$ rows from $X_0$, the restricted rows on $S$ can therefore be covered by $o(m)$ balls of radius $\delta$ in probability norm. To see this, [transport obstruction §§2–4](transport-obstruction.md) through the frame construction uses only the comparison, both half regimes and (1) of that note, with no restriction on the growth of $R$. Take a fixed-accuracy frame approximation on $S$ within $\delta/16$ in norm except for $\beta n/2$ rows, decreasing $\delta$ below one if necessary. Delete $o(n)$ rows of nonvanishing error in the finitely many tensor degrees up to the sparsity. Apply [tensor packing (3)](../tensor-packing.md) to a maximal $\delta$-separated family left in $X_0$. Its size is $o(m)$ by absorption of the vanishing per-vector errors, and its balls cover the remainder.

[OPEN] The important restriction is from $D$ to $S$. A packing on the full probe axis can collapse on a selected subset. Likewise a partition satisfying (4) only on the probe set need not preserve the angle test at all the matching labels. The argument does not in itself exclude arbitrary positive-density comparisons throughout the subcubic regime.


## 4. A necessary block decomposition for the selected matchings

[JOINT PROOF, provisional] This strengthens the empty rectangle in [comparison classes §§7–8](../comparison-classes.md) using the class sizes and local estimates in §§3–5 there. Keep the one-letter hypotheses of §3 here with the full matching label set $J=Y$, the full probes, $N=o(n^3)$ and positive lower comparison density. Let $I(w,k)=1_{\{k\in S_w\}}$, with $w$ projecting to a uniform label $i$. Use the actual selection, averaging any extra randomness at fixed $i$. Put
$$
 \begin{split}
 d_k&=\mathbb E_w I(w,k),\qquad \lambda_{ik}=\mathbb E(I(w,k)\mid i),\\
 J_k(x,z)&=\sum_i\lambda_{ik} E(x,i,z)\in[0,G(x,z)],\\
 D_t^S(x)&=G_S(x,t)=1_{\{N_t x\in S\}},
 \end{split}
$$
where $N_t$ is the partial matching from rows to labels at symbol $t$. Both margins of $J_k$ equal $d_k/2+o(1)$ in normalized $L^1$, uniformly in $k$, by the cuts of $F,H$. We view $J_k$ as an operator from functions on $Z$ to functions on $X$ by averaging, with adjoint $J_k^*$.

Here are precise quantifiers for the block conclusion. One can discard a set of pairs $(k,w)$ of product probability $o(1)$ such that the following holds for any sequences of remaining pairs with $d_k\to d>0$, $S=S_w$, $|S|/n\to s>0$. After passing to a subsequence there are fixed $r\ge2$ and partitions
$$
       X=\bigsqcup_{l=1}^r X_l,\qquad Z=\bigsqcup_{l=1}^r Z_l
$$
depending on $k$, with the following properties.
* $|X_l|/n,|Z_l|/n\to p_l\ge d$, so $r\le\lfloor1/d\rfloor$.
* $J_k$ has only $o(n^2)$ mass off the diagonal blocks. Inside each block no further pair of positive limiting pieces can be split off with vanishing crossing mass, even on a subsequence.
* In the full denominator, for almost every $t$, the set of rows matched into $S$ at $t$ misses essentially an entire block. Precisely,
$$
            \mathbb E_t \min_l\mathbb E_x
                                  1_{X_l}(x)D_t^S(x)=o(1).          \tag{6}
$$
Consequently $s+d\le1$. In particular the essential suprema of any two simultaneous limiting degree laws have this sum bound. The profiles are those of $k$ and $w$ under their respective original laws, not conditional degrees on a selected edge. In particular the limiting mean density is at most $1/2$.

### 4.1. A fixed number of steps

Let $m=n/a_n\to\infty$ be the common full row and column size parameter from comparison classes §5 for $f$. For any fixed $\beta,\delta,\gamma>0$, except on $o(1)$ mass of $w$ with $|S_w|\ge\gamma n$, all but $\beta n$ rows have a cover on $S_w$ by $o(m)$ Hamming balls of radius $\delta$ in the strip measure. Indeed take whole row classes of size at least $a_n/L$ for sufficiently large fixed $L$ to lose at most $\beta n/2$. Apply §3 at scale $Lm$, with $D=J=Y$. If the minimum ball count divided by $m$ were bounded below on positive mass, keep only those $w$ by setting all other $S_w$ empty. The proof of (5) gives one of the retained sets with a cover contradicting that bound. The frame on the entire probe axis may always be taken from the original comparisons. When the strip varies, the transpose argument is applied on the selected set itself, with the normalization loss bounded by the fixed lower bound on its density. Pass between probability norm and Hamming distance by the sign identity. Diagonalization gives the asserted vanishing ratio in probability for each fixed choice of parameters.

For any fixed integer $b\ge1$, threshold $h>0$ and small fixed $\theta>0$ define
$$
      v_{kt}^S=\left((\mathrm{Id}+J_k J_k^*)/2\right)^b D_t^S,\qquad
      A_{kt}^S=1_{\{\Pr_y[v_{kt}^S(y)<h]\le\theta\}}.
$$
We claim, for some $\theta>0$ independent of $b,h$, that on typical dense $S=S_w$,
$$
                       \mathbb E_{k,t} H(k,t) A_{kt}^S=o(1).      \tag{7}
$$
We use the consequence for typical independent pairs $(k,w)$ by Fubini and Markov.

For clarity fix $S$ with the covers above and a pivot $t$. Draw $L=2j$ with probability $2^{-b}\binom bj$, $0\le j\le b$. Conditional on $L$, use $L$ independent indices $w_1,\ldots,w_L$ to compose the forward, inverse, forward, and subsequent alternating partial maps starting at $X$ and ending at $X$. Write $Q$ for the resulting partial bijection and $c$ for the product of the actual row signs on the traversed edges. The unsigned probability of a defined backwards path from $y$ with all its steps selected at $k$ and start in the seed $D_t^S$ is exactly $v_{kt}^S(y)$. This follows by the binomial expansion and multiplication of the averaged step kernels, since each step $(x,z)$ has selected probability $J_k(x,z)/n$. Use the identity map and empty products for length zero.

Discard $o(n)$ probes to have uniformly vanishing original comparison error per probe. For any template $q$ of row-coordinate signs on $X$, form the operator from the probability space of words to that of $y$ with kernel
$$
              1_{\{Q^{-1}y\ \mathrm{defined}\}}\,
                       c(Q^{-1}y)q(Q^{-1}y)D_t^S(Q^{-1}y).
$$
It is independent of the probe and has Hilbert-Schmidt norm at most one. Test it against $\prod_{j=1}^L I(w_j,k)s_{w_j k}$ where $s_{wk}$ is the scalar comparison sign. If $f_k$ agrees with $q$ on $D_t^S$ up to $\xi n$ errors, the output is within $2\sqrt{\xi}+o_b(1)$ in norm of $v_{kt}^S f_k$. Indeed each individual transport error costs at most its original mass by partial injectivity of the remaining path at fixed other letters. Use the union bound and Jensen. This works even for template and seed chosen after the system is known.

Take the fixed full-column Hamming radius $\delta_0/2$ of comparison classes §5. Choose $\theta<\delta_0/16$, and for each $h$ choose a fixed net tolerance and $\xi$ with $(2\sqrt{\xi}+\text{tolerance})^2/h^2<\delta_0/16$. The operator image of the unit ball has a bounded net by Hilbert-Schmidt truncation. For $A_{kt}^S=1$ the sign of a net point thus agrees with $f_k$ except on fewer than $\delta_0 n/4$ positions.

Consequently for any fixed $t,q$ the probes in question occupy only boundedly many full column classes, up to the initially discarded exceptional probes and those outside the good vertices of comparison classes. We use **even** lengths to return to the same matrix. There is no comparison of the natural class sizes of $f$ and $h$.

Use the strip cover at radius $\xi/2$. For a ball with centre $p$ on $S$ take $q(x)=-p(N_t x)$ on the seed, extended arbitrarily. If $H(k,t)=1$ and the matched row $T_t k$ belongs to the ball, the angular transposition gives the required template agreement on the seed up to $\xi n$ errors, apart from $o(n^2)$ pairs $(k,t)$. This uses the fixed tolerance and injectivity of $N_t$. The uncovered rows cost at most $\beta n^2$ such pairs. Discard columns in classes larger than $L'a_n$ at cost at most $(O(1/L')+o(1))n^2$ pairs for fixed $L'$. At each $t$ all balls together now account for $o(m)O_{b,h}(1)L'a_n=o(n)$ good columns. First let $n$ grow, then $L'$ grow and $\beta$ decrease. This proves (7) in probability on dense $S_w$. By boundedness, diagonalize over $b$, positive rational $h$ and rational lower bounds on $|S_w|/n$, using the same fixed $\theta$. Outside a set of pairs of product probability $o(1)$ we have
$$
                   \mathbb E_t H(k,t) A^{S_w}_{kt}=o(1)          \tag{8}
$$
for every fixed $b,h$ on sequences with $s>0$. We also discard probes with atypical $H$-degree. The assertion is for typical pairs and would not follow on a prescribed diagonal.

### 4.2. Components and propagation

Fix any remaining sequence of pairs as in §4 and write $J=J_k$. Maximize the number of positive limiting matched blocks with vanishing off-block mass, allowing subsequences. For each block the margins give equal limiting sizes and mass $d p_l/2+o(1)$ in full units. The cut of $G$ gives at most $p_l^2/2+o(1)$, proving $p_l\ge d$. The maximum therefore exists, starting with the entire graph, and every maximizing partition has the asserted indecomposability.

Here is a direct proof of the required spreading property. Write $T=JJ^*$ on $X$. It has a nonnegative symmetric kernel bounded by one and row sums $(d/2)^2+o(1)$ in normalized $L^1$, by the two margins. It has negligible off-block mass. For every fixed $\epsilon>0$ the $T$ mass across any cut of $X_l$ with both sides of size at least $\epsilon n$ is bounded below by a positive constant, uniformly for large orders. Otherwise take a subsequence and sides $A,B$ of such a cut. The two functions $a=J^*1_A,b'=J^*1_B$ have $\mathbb E ab'=o(1)$. Their smaller value has vanishing mean by Cauchy. Assign each point of $Z_l$ to the side with larger function. This splits the block with vanishing cross mass, and both new symbol sides have positive lower density by the row margins. Pass to limits for the sizes, contradicting maximality.

Suppose along a subsequence a positive fraction of $t$ with $H(k,t)=1$ have seed mass at least $\epsilon$ in **each** block, measured in the full denominator. Fix $\theta$ as above. Write $U_j=((\mathrm{Id}+T)/2)^j D_t^S$ and $R_j=\{U_j\ge h_j\}$, starting at $h_0=1/2$. There are a fixed $b\ge1$ and fixed $h_b>0$ for which $R_b$ covers all but $\theta$ of $X$ for every such $t$. To see this choose a number $\sigma>0$ smaller than $\epsilon/2$ and $\theta/(4r)$. If a block has $|R_j\cap X_l|/n\ge\sigma$ and complement within the block of normalized size at least $\sigma$, the preceding cut bound gives a constant $c>0$ of $T$ mass from this set into its complement.

We spell out why the old set can also be retained. Use the identity term in the lazy kernel for the growth step. At a threshold $h_j$ the old set survives at $h_j/2$ and at least $c/2$ new mass enters a growing block at $c h_j/4$, since the kernel of $T$ is bounded by one. After a fixed number of steps all complements have mass below $\sigma$.

Taking $h$ rational below the resulting fixed threshold contradicts (8). This proves the version of (6) weighted by $H(k,t)$. We next remove that weight. For each fixed $r$ the quantity
$$
 \sup_{A_1,\ldots,A_r\subseteq X}
 \left|\mathbb E_t (H(k,t)-1/2)\prod_{l=1}^r
            \mathbb E_x 1_{A_l}(x)D_t^S(x)\right|
$$
has mean $o(1)$ over $k$, uniformly for every **fixed strip** $S$. Expand the product using independent $x_1,\ldots,x_r$. Drop their set indicators after taking the absolute value of the inner $t$ average. For fixed rows the remaining test on $t$ is independent of $k$, so the cut of $H$ gives the assertion. Average this estimate over $w$ with $S=S_w$ and add the exceptions to the discarded set of pairs by a slow diagonal in $r$. The product of block masses is at most the minimum, so its weighted mean vanishes. The estimate just proved removes the weight even for the chosen blocks. The minimum to the power $r$ is at most the product, proving (6) by Jensen. The argument requires the original product sampling of $k,w$.

The seed size is $s/2+o(1)$ in mean over $t$ by the cut of $H$ and injectivity. Thus $r\ne1$, since $H(k,\cdot)$ has density tending to $1/2$. For each of the fixed blocks the mass of $G(\cdot,t)$ outside $X_l$ is $(1-p_l)/2+o(1)$ in mean over $t$, by cut. The seed lies in that active domain, so (6) implies $s\le1-\min_l p_l\le1-d$. In particular two sets of positive lower probability on the respective axes with lower degree bounds whose sum exceeds one are impossible. A positive limiting mean $\alpha$ forces both profiles to have positive mass above $\alpha-\epsilon$ for every $\epsilon>0$, giving $2\alpha\le1$.

The maximum partition can be selected **before** choosing $S$ if desired. Namely choose a sequence of probes for which (8) and the additional cut test hold in probability over $w$ on dense strips for every fixed parameter, by Fubini, discarding a vanishing fraction of probes. Fix its maximum partition on a subsequence. Then (6) holds in probability over $w$ there, since a further subsequence violating this would permit picking $w$ with (8) and the violation simultaneously. This does not imply the existence of one partition shared by all probes.


### 4.3. Simultaneous cuts for two components

If $d>1/3$ then $r=2$. Take any fixed finite list of such probe sequences satisfying the preceding typicality conditions over $w$. Choose their partitions successively on subsequences. For any typical common $S=S_w$ of limiting density $s>0$ the seed $D_t^S$ lies essentially in one cell of the common refinement of the row partitions for almost every $t$. Indeed at each split choose the larger side in seed mass, then the uncovered mass is at most the sum of the minima in (6). The removal of $H(k,t)$ is useful here.

Every cell of positive limiting density $p$ has $p\ge s$. In fact it receives seed mass $ps/2+o(1)$ averaged over $t$ by cut of $F$ on the cell times $S$. Thus on a positive proportion of $t$ it contains all but negligible mass of the seed. But its available $G$-mass there is at most $p/2+o(1)$ by cut of $G$, and the seed has mass $s/2+o(1)$ by cut of $H$. This proves the assertion. Consequently the common refinement has at most $\lfloor 1/s\rfloor$ cells of positive limiting density. The choice of the strip can be made from any subfamily of indices $w$ of probability bounded below and with $|S_w|/n$ bounded below, via (8) and the additional cut test used for (6). The same statement holds on $Z$ by taking inverse matchings with their transported signs. To use the same components in both orientations, note that the proof applies to **any** maximal partition, and transpose preserves maximality.

In particular, if both degree profiles exceed $1/3+\epsilon$ on sets of probability bounded below, all such typical high probes have the **same binary cut** on $X$ up to complement and vanishing fraction, and likewise on $Z$. Here is a precise sequential formulation. Fix one typical high probe sequence and extract its partitions on a subsequence. Every other typical high probe sequence on that subsequence has vanishing off-block mass in one of the two ways of pairing those fixed partitions. Otherwise extract its maximum partition on a contrary subsequence. Applying the common refinement argument with $s>1/3$ leaves just two nonnegligible cells on each axis, so the two partitions agree up to complements there. This is a contradiction. Both blocks on each side must then be balanced if both ways of pairing occur at positive density. A single pairing only requires the corresponding proportions to agree.

[OPEN] Block decomposition is a restriction on the selected matching graph $J_k$. It does not show that the entire host splits along these blocks. The density of a selected block relative to the ambient shadow can be strictly less than one. The argument does not exclude comparisons at smaller positive densities.


## 5. A strict gap at half of the comparisons

[JOINT PROOF, provisional hand proof for independent audit] Under the one-letter hypotheses of §4, some absolute $\eta>0$ satisfies
$$
                       \limsup\mathbb E_{w,k}I(w,k)
                            \le 1/2-\eta .                         \tag{9}
$$
This is a gap for the **comparison density**. The host still has density tending to $1/2$ throughout and no contradiction to the half regime itself is derived.

### 5.1. The equality case gives four actual half-regime hosts

Suppose the mean tends to $1/2$. We can first reduce to deterministic choices at each matching label. If the full mean squared error is $\zeta=o(1)$, choose $w$ in each conditional fibre maximizing the selected density there minus $(\zeta+1/n)^{-1/2}$ times its full error there. The resulting mean density is at least $1/2-o(1)$ and the mean error still vanishes. By §4 the density must tend to $1/2$. Denote the selected relation by $I(i,k)$, without assuming symmetry.

Both degree profiles concentrate at $1/2$. Indeed an excess by a fixed amount on positive mass on one side would contradict the sum bound of §4 against the other side, whose mean tends to $1/2$. The lower tails now follow by the means. By §§4.2–4.3 there are common partitions $X_0,X_1$ and $Z_0,Z_1$ into asymptotic halves, and for almost every probe $k$ a bit $b(k)$, such that $J_k$ is supported up to negligible mass on the two rectangles
$$
                          X_a\times Z_{a\oplus b(k)}
                          \qquad(a=0,1).
$$
All bit operations use addition modulo two. The conclusion can be taken in mean error over $k$ by the sequential formulation of §4.3. We may also take (6) for the fixed base probe of that argument and its chosen partition, in probability over all $i$ with $S=S_i$.

A typical matching label $i$ itself implements one bit $b_i$, meaning that all but $o(n)$ of its edges have that bit between row and symbol. Indeed write $e_i(b)$ for the fraction in units of $n$ outside the two rectangles of bit $b$. We have $\mathbb E_{i,k} I(i,k)e_i(b(k))=o(1)$. Since typical row degree of $I$ tends to $1/2$, the mean of $\min_b e_i(b)$ vanishes. Assign $i$ the minimizing bit. As $e_i(0)+e_i(1)=|A_i|/n=1/2+o(1)$ in mean, $b_i=b(k)$ on selected pairs up to negligible mass. Write $Y_b=\{i:b_i=b\}$. By cut of $G$ the two rectangles of each bit have total host mass $1/4+o(1)$, so $|Y_b|/n=1/2+o(1)$ for both bits. For each probe $k$ its selected column is thus contained up to negligible mean error in $Y_{b(k)}$, and has the same size in mean absolute error. Hence
$$
                     I(i,k)=1_{\{b_i=b(k)\}}
                      \quad\text{off }o(n^2)\text{ pairs}.          \tag{10}
$$
The two sets $K_b=\{k:b(k)=b\}$ are asymptotic halves by the other degree profile.

Each $K_b$ must coincide up to $o(n)$ positions with one $Y$-class. Indeed take a typical $i\in Y_b$ so $S_i$ differs negligibly from $K_b$ and (6) holds with the base partition. Changing the strip by $o(n)$ positions changes every seed by at most $o(n)$ positions by injectivity. If both $K_b\cap Y_0$ and $K_b\cap Y_1$ had positive lower density, at almost every $t$ each would have linearly many active members by the cut of $H$. Their images under $T_t$ would lie in opposite row blocks up to $o(n)$ errors, by the bit assignment on actual edges. This contradicts (6). Thus, passing to a subsequence, for one permutation $\pi$ of the two bits all comparisons with $i\in Y_b,\ k\in Y_{\pi(b)}$ hold up to vanishing full error, in both directions. Fill in the missing scalar signs arbitrarily.

For each $a,b$ restrict to
$$
                         X_a,\quad Y_b,\quad Z_{a\oplus b}.        \tag{11}
$$
Pad all sets by isolated points to a common order $n'=n/2+o(n)$. Every shadow differs on only $o(n^2)$ entries from the restriction of the original shadow. This follows for $F,H$ from the bit of the incident matching label, and for $G$ because the two endpoint bits determine that label bit. Thus these are half-regime hosts by cut and inheritance of the subcubic count. Changing the signs at the exceptional entries costs $o(n^3)$ comparison errors by injectivity. The extra isolated probe or pivot indices change the full averages by $o(1)$.

### 5.2. Comparing across two blocks

Fix the row side $X_0$. Write $A=Y_b$ and $B=Y_{\pi(b)}$ for two label sets (possibly equal), and $Z_A,Z_B$ for their respective symbol sides on these rows. Use the padded system and write $n$ again for the common order. For $i\in A,k\in B$, on the actual $i$-matching we have
$$
       f_k(x)=s_{ik}c_i(x)h_k(P_i x)
                          \quad (x\in A_i),                       \tag{12}
$$
with vanishing averaged error, and likewise in reverse. Here $f_k$ belongs to the $X_0,B,Z_B$ host, and $h_k$ on $Z_A$ belongs to the **other row side** of (11) if $A\ne B$. The comparison law is the uniform matching in the $X_0,A,Z_A$ host. It satisfies both mask and point conditions of [transport obstruction (1)](transport-obstruction.md). In particular [comparison classes §§1–6](../comparison-classes.md) applies to $f|_{X_0\times B}$, and by reversal to $f|_{X_0\times A}$. Let $m_B,m_A$ be their respective class parameters $n/a_n$. If the sets coincide use the same choice. Both tend to infinity.

For the matching labels $i\in A$ take the full-column classes for $f|_{X_0\times A}$ of size at least $n/(L m_A)$ with $L$ a sufficiently large fixed constant. Their union $J$ has density at least $1/2$, with uniform vanishing full diameter. Write $\Pi$ for the averaging projection in this **label** axis, zero off $J$. We claim that after multiplying each scalar row $(s_{ik})_{k\in B}$ by one sign, and compensating in $c_i$, those scalar rows can be taken constant as vectors within each retained class, at vanishing comparison cost.

In the following estimates draw $i$ uniformly in $J$ and $i'$ uniformly in its class, so the two marginals agree and are bounded by $2/n$. Take $k$ uniform in $B$ independently. In the reverse direction multiply the two comparisons at pivot $k$. The row multipliers cancel and the $f_i,f_{i'}$ columns are close, yielding
$$
             s_{ki}s_{ki'}=h_i(z)h_{i'}(z)
                         \quad (z\in B_k)
$$
in vanishing aggregate error, where $B_k$ is the range of $P_k$ in $Z_B$. For fixed $i,i'$ the right side is a fixed test on $Z_B$. The cut of the range mask removes it at factor $1/2$ in mean over $k$, also allowing the scalar test on $k$. Hence $s_{ki}s_{ki'}$ is a sign depending only on $i,i'$ up to vanishing error. Explicitly choose the sign of the unrestricted average of $h_i h_{i'}$, with an arbitrary tie rule. The normalized unrestricted mismatch averaged over $i,i',k$ vanishes by that cut estimate.

Now on common rows of $i,k$ the flip gives
$$
                    s_{ik}s_{ki}c_i(x)c_k(x)=-1.
$$
This uses the original angular transposition at a row and (12) in both directions. All changed block entries and excluded edges have negligible cost as above. Multiply by the same identity for $i',k$ on common rows of all three labels. It follows that
$$
                s_{ik}s_{i'k}s_{ki}s_{ki'}=c_i(x)c_{i'}(x)
                              \quad (x\in A_i\cap A_{i'}\cap A_k)
$$
up to vanishing aggregate error. The pair $i,i'$ need not be independent. Each error before multiplication uses only one of its two marginals. Remove $1_{A_k}(x)$ by cut of the $X_0,B$ shadow for each fixed $i,i'$, testing with the scalar product on $k$ and the masked row signs on $x$. The domain $A_i\cap A_{i'}$ has size $(1/2+o(1))n$ in mean by column closeness and the half degrees. Thus the product on the left again agrees in mean with a sign depending only on $i,i'$. Combining the two assertions gives this property for $s_{ik}s_{i'k}$.

In each class choose a reference $i'$ so the mean error there is at most the class average. Use the pair sign just found to reorient each $i$ and use the reference scalar vector throughout the class. This proves the claim. It is crucial here that the reverse comparison is available and the actual scalar signs on the two directions need not have been prescribed to be opposite.


### 5.3. Averaging the matching labels

For $i\in J$ average $\operatorname{diag}(c_j)M_j$ over $j$ in its class, obtaining $C_i$, and set $C_i=0$ outside $J$. Define $C_i^0$ likewise for the unsigned matchings. The nonnegative tables $n(C_i^0)_{xz}$ satisfy (1) at scale $L m_A$ and (2) for the $f$ sign of the $X_0,A,Z_A$ host. This is exactly §2 with the averaging coordinate switched from rows to labels. In particular both output fourth traces are $o(m_A)$ by domination.

For an ordered tuple $\mathbf k$ of length $p\ge1$ in $B$, write $u=\prod f_{k_l}$ on $X_0$ and $v=\prod h_{k_l}$ on $Z_A$. Let $s_i$ be the product of the adjusted scalar signs at $i$, and $C_i'$ denote $C_i$ for odd $p$ and $C_i^0$ for even $p$. Put $\bar a_i=\sum_j\Pi_{ij}1_{A_j}$. For every fixed $p$,
$$
          \mathbb E_{\mathbf k,i}
                   \|\bar a_i u-s_i C_i'v\|^2=o(1).               \tag{13}
$$
This follows by the sign-product union bound and Jensen over $j$ **after** aligning the scalar rows. We do not multiply averaged matching matrices entrywise.

By [crossed spectrum §6](crossed-spectrum.md) take a common output space $W$ of dimension $o(m_A)$ for the two averaged families at tolerance tending slowly to zero. For each tuple use the unit residual $y$ of $u$ perpendicular to $W$ if nonzero. The mean over $i$ of $s_i\langle y,C_i' v\rangle$ has absolute value $o(1)$ uniformly, and
$$
      \mathbb E_i\langle y,\bar a_i u\rangle
           = \frac{|J|}{2n}\operatorname{dist}(u,W)+o(1)
$$
uniformly by cut in operator form applied to $yu$ of norm one, since $\mathbb E_i\bar a_i=n^{-1}\sum_{j\in J}1_{A_j}$. Therefore the mean squared distances vanish by (13) for every fixed degree, on the **whole** probe axis $B$.

The frame part of transport obstruction §§2–4 applies to (12) in the stated three hosts before label averaging. It only uses (1) there and the subcubic hypotheses, with $R$ absent up to that point. The transpose and tensor argument in §3 here now covers all but $n/10$ rows of $f|_{X_0\times B}$ by $o(m_A)$ balls at any fixed positive radius. By the full packing of comparison classes §6, this implies $m_B=o(m_A)$. Indeed a fixed large size cutoff retains at least $9n/10$ good rows in classes of size $O(n/m_B)$ and every sufficiently small ball meets only a bounded number of these classes. Reversing $A,B$ gives $m_A=o(m_B)$, a contradiction also when $A=B$.

This excludes limiting density $1/2$. If no absolute gap existed, choose one sufficiently large instance per tolerance with the half-density error, normalized witness count and comparison error tending to zero and the selected density at least $1/2-o(1)$. Section 4 would force equality on this diagonal sequence, which we have excluded. This proves (9).

### 5.4. Interpretation

Equivalently, on each matching choose an arbitrary centre sign vector on its domain. In the iterated limit of vanishing projective Hamming tolerance, the maximum mean fraction of probes close to those centres is at most $1/2-\eta$. To see this take maximizing centres separately at the pivots and let the tolerance decrease slowly on any contrary sequence. This applies to constant centres in particular. In the narrower trace regime including $N=O(n^2)$, [transport obstruction (4)](transport-obstruction.md) already gives zero. The new feature of (9) is the entire range $N=o(n^3)$. No rate or explicit value of $\eta$ is given. This still permits a positive exceptional fraction at subcubic count.


## 6. Finite checks

[DATA] [check_transport_obstruction.py](check_transport_obstruction.py), seed 1157251, used Python 3.9.6 with exact integers and fractions. For randomly permuted and thinned cyclic tables of orders 2 through 7 with arbitrary averaging classes it checked 13,344 one-coordinate bounds, 192 angle charges and 256 crossed trace caps and domination tests (the latter on orders up to 5). It compared the even lazy powers with 41,085 defined selected paths on 96 tests, retaining the original errors. There were 432 expansions of a product mask against the signed range cut, 192 finite scalar error calculations and 384 Jensen tests after aligning a class. These check arithmetic and error accounting. The extraction of components, asymptotic packing and exclusion of equality are hand arguments.


## 7. A one-third obstruction for high degrees in the constant-centre case

[JOINT PROOF, provisional] Suppose the centres are constant on the individual matchings, so they can be absorbed in the scalar signs. At subcubic count there is **no** family of near-perfect comparisons for which all but $o(n)$ pivot labels have selected degree at least $(1/3+\epsilon)n$ for some fixed $\epsilon>0$. This is a condition on most individual degrees. We do not obtain a one-third upper bound on the mean by this argument.

### 7.1. Reduction to a pair of blocks

Use deterministic selections and symmetrize by union with their reverses. This preserves vanishing mean errors by [link matchings (1)](../link-matchings.md), which exchanges agreement and opposition. Arbitrarily marking a negligible number of additional pairs is harmless, as is deleting the exceptional vertices and their incident pairs, with a small decrease of $\epsilon$. Degrees on both sides are now above the threshold up to those exceptions.

The common partitions of §4.3 apply to almost every probe. As in §5.1 the positive lower degree on the pivot side assigns almost every matching its own bit. Every selected pair has the pivot bit prescribed by its probe outside a negligible set. Both matching bit classes must be nonnegligible. Otherwise one way of pairing the two fixed partitions would capture all but $o(n^2)$ edges, impossible by cut of $G$ on an omitted positive rectangle. The two positive classes both implement their respective pairings up to negligible errors. For a class $Y_b$, count its edges incident with $X_a$ by cut of $F$, and those incident with $Z_{a\oplus b}$ by cut of $H$. These counts agree up to $o(n^2)$, forcing $|X_a|-|Z_{a\oplus b}|=o(n)$ for both bits. This balances both partitions. Now the two label classes are halves by cut of $G$ as before.

By symmetry the subrelation between $Y_b$ and $Y_c$ runs, up to negligible errors, between
$$
          \{i\in Y_b:b(i)=c\},\qquad \{k\in Y_c:b(k)=b\},
$$
where $b(i)$ is the probe bit, distinguished from the matching bit $b_i$. Any such set of positive limiting density forces the opposite set to have density at least $1/3+\epsilon$ by degree, and then has that lower bound itself. Pass to limits for these finitely many sizes. Within each half only one subset can have positive limiting density. Thus the relation runs inside one permutation of the two halves, possibly with missing pairs. The four hosts (11) are available, and in each matched pair $A,B$ of §5.2 almost all labels have degree at least $2/3+\epsilon$ in the new normalization, allowing for the negligible editing. Restrict to a common row side as in (12). The resulting comparisons have $c_i=1$.

We record the local reverse rule. For $i\in A,k\in B$, let $w_{ik}'$ measure the agreement of $f_k(x)$ and $h_k(P_i x)$ on the restricted matching at $i$, divided by the common new order. Then
$$
                       w_{ik}'+w_{ki}'=1/2+o(1)                  \tag{14}
$$
in mean absolute error over the full $A\times B$. Indeed in each order the two occupied tests on that matching have mass $1/4+o(1)$ each in absolute mean. The common-row estimate uses the cut of $f|_{X_0\times B}$ for fixed $i$ and the symbol test uses the cut of $h|_{B\times Z_A}$ against the range of $i$. Use the appropriate other blocks for the reverse order. Thus the 11 and 00 masses are equal up to vanishing errors. On common rows one direction has 11 by the original row flip, outside the usual errors. This proves (14) also for two distinct label classes. No claim that all three signs in (12) live in a single block is needed.

### 7.2. Completing comparisons inside a label class

Let $m_A,m_B$ be as in §5.2 using the actual partial comparisons in the restricted systems. Keep $A$-labels of degree at least $2/3+\epsilon$ and take classes of vanishing $f_i$ diameter and size at least $n/(L m_A)$ covering at least half the labels. To do this, start with the good column classes there of size at least $2n/(L m_A)$ for $L$ large, delete the exceptional labels and discard classes losing more than half their members. Take $i$ uniform in the retained union and $i'$ uniform in its class. As before both marginals are bounded by $2/n$.

For a uniform $k\in B$, the event that **both** $i,i'$ are selected at $k$ has probability at least $1/3$ for each such pair by symmetry and degree. On this event the first comparison in §5.2 gives $s_{ki}s_{ki'}=h_i h_{i'}$ on the range at $k$ up to vanishing mean error. Cut removes the range mask for each $i,i'$ with the extra selection test on $k$ retained. It follows that for some sign $a_{ii'}$ the full distance in $Z_B$ between $h_i$ and $a_{ii'}h_{i'}$ vanishes in mean over the chosen pairs. Indeed the restricted average of the unrestricted mismatch costs at least $1/3$ times the smaller of the two distances.

Consequently wherever $k$ is selected at $i$, even if it is **not** selected at $i'$, its reverse comparison at $k$ transfers from probe $i$ to $i'$ at scalar $a_{ii'}s_{ki}$, at vanishing mean cost. Use the full closeness on the two axes and injectivity of $P_k$. By (14) this gives the comparison at $i'$ on probe $k$ at scalar $-a_{ii'}s_{ki}$, which may be replaced by $a_{ii'}s_{ik}$ at vanishing mean cost by (14) again. The absolute-mean errors in (14) remain negligible under either marginal even after applying the selection test. This extension is the step using constant centres.

Choose a reference $i$ in each class by the same averaging argument as in §5.2. Give the entire class its reference probe set and reference scalars, using $a_{ii'}$ as a constant multiplier on the matching at $i'$. This keeps a positive selected density and gives vanishing aggregate error. In particular selection as well as scalar signs are now constant within each retained class.

### 7.3. The smaller class parameter suffices

Choose the order so $m_A\le m_B$, passing to a subsequence. Average the $A$-label classes as in §5.3. Equation (13) now includes the indicator that all $p$ probes belong to the common reference set. The averaged residual test still works. For a fixed tuple, if $R$ is the union of classes selecting the tuple, then
$$
            n^{-1}\sum_{i\in R}\bar a_i
                          =n^{-1}\sum_{j\in R}1_{A_j}.
$$
Cut in operator form therefore replaces the mask by $|R|/(2n)$, uniformly for each tuple and its residual. As in (5), average over tuples using Cauchy on the errors. There is one common reference set $S\subseteq B$ of density at least $2/3$ on which the full row tensor powers of $f|_{X_0\times B}$ have approximating ranks $o(m_A)$ at every fixed degree. Use slow diagonal selection over the degrees.

The frame and tensor argument in §3 gives covers on this same $S$ by $o(m_B)$ balls at every fixed radius after arbitrarily small fixed losses of rows. The frames can use the original restricted comparisons before extension. This contradicts §4.1–4.2 as follows. In (7) take this one deterministic $S$, the angular transposition in the $X_0,B,Z_B$ host, and the original selected graph $J_k$ of $A$-matchings on $X_0\times Z_A$ for probes $k\in B$. The seed is a row set from a symbol $t\in Z_B$. The even paths start and end on the same row side, so the intervening $Z_A$ may differ from $Z_B$. All operator, column-size and cut estimates hold with these choices. In particular (7) follows just from the covers on $S$, without requiring that $S$ arose from the original selection. Hence the selected graph at a typical probe must have at least two blocks, each of proportion at least its limiting degree by the ambient $X_0,Z_A$ cut. That degree is at least $2/3$, impossible. This proves the claimed obstruction.

For arbitrary row-dependent centres (14) need not transfer the comparison at a new pivot. Also the proof needs almost all labels above the degree threshold to secure the four complete half-regime hosts. These are separate limitations.


[DATA] The final run of [check_transport_obstruction.py](check_transport_obstruction.py) also checked 21,504 finite reversal identities in four-block systems of orders 2, 4 and 8 per block, of which 10,752 used different label halves. Each of the four partial Latin tables was sampled separately. The actual flip defects and both marginal imbalances were retained. These tests use no assumption of exact finite equality in (14).

## 8. A single dense strip when there are two components

A smaller conclusion survives even when only some degrees are large. Use a fixed typical probe sequence with $d>1/3$ and its two matched components, and a typical strip $S$ of density tending to $s>1/3$. By (6), for almost every $t$ all but negligible mass of $G_S(\cdot,t)$ lies in $X_{a(t)}$ for some bit $a(t)$. By the inverse result almost every $x$ sends the same strip into $Z_{b(x)}$ up to negligible mass. Give exceptional vertices arbitrary bits. Form
$$
          X_{ij}=\{x\in X_i:b(x)=j\},\qquad
          Z_{ij}=\{t\in Z_j:a(t)=i\}.
$$
The strip edges run inside corresponding cells up to $o(n^2)$ exceptions. The $F,H$ cuts give strip degrees $s/2+o(1)$ in mean on each side, so corresponding cells have equal limiting densities after passing to limits. By the cut of $G$, every positive cell has density at least $s$. Thus there are only two such cells. Each original part on either side was positive, so these two cells pair the two row blocks with the two symbol blocks by a permutation. Almost all labels in the strip implement this one pairing up to vanishing matching error. This gives no control by itself over all labels outside the strip.
