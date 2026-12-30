# Local packing on the components of a comparison

[JOINT PROOF, provisional hand proof for independent audit] This uses the finite tensor estimate of [tensor packing §2](../tensor-packing.md), the sparse frames in [transport obstruction §§2–4](transport-obstruction.md), and the smoothed trace in [weighted grid §§1–3](weighted-grid.md). We use the idea of the distance gap of [comparison classes §2](../comparison-classes.md) on a *restricted* pair of components. The selection can vary arbitrarily inside a class before the reverse test. The step approximation in [angular blocks §2](angular-blocks.md) allows one to fix the components before choosing the scales.

## 1. Claim

In the partial Latin half regime of [half cap §7](../half-cap.md), with $N=o(n^3)$, write $P_i:A_i\to B_i$ for the matching at $i\in Y$ from $X$ to $Z$. Use the three cuts and the angular flips there. Write $f=2F-1,h=2H-1$ and
$$
      u_{ik}(x)=f(x,k)h(k,P_i x)\quad(x\in A_i).
$$
Then
$$
    \lim_{\epsilon\downarrow0}\limsup_n
        \Pr_{i,k}\left[\min_{s=\pm1}
          n^{-1}|\{x\in A_i:u_{ik}(x)\ne s\}|\le\epsilon\right]=0. \tag{1}
$$
This removes the growth hypothesis (1) of tensor packing for **family 1** there. It also supersedes the global mean bound of angular blocks §6 for constant centres if the argument below checks out. All fractions on subsets in the proof divide by the **original** $n$ unless explicitly conditioned.

For every fixed set $U\subset X$, possibly varying with the system, put $w^U_{ik}=n^{-1}|\{x\in U\cap A_i:u_{ik}(x)=1\}|$. Then
$$
     w^U_{ik}+w^U_{ki}=|U|/(2n)+o_{L^1(i,k)}(1),\qquad
     |U\cap A_i|/n=|U|/(2n)+o_{L^1(i)}(1).                         \tag{2}
$$
Indeed on $U\cap A_i$ the two positive counts of $F(x,k),H(k,P_i x)$ are each $|U|/4+o(n)$ in absolute mean. Apply the two cuts at fixed $i$, testing the second with the set $P_i(U\cap A_i)$, and use the domain cut. Thus the 11 and 00 counts differ negligibly. The sum of the 11 counts in the two directions equals the common active count on $U$ up to the row flip errors. The common count is $|U|/4+o(n)$ in absolute mean by the same domain cut. This proves (2). In particular $P_i$ need **not** map $U$ to a prescribed part for (2).

Failure of (1) gives a symmetric selection $D(i,k)\in\{0,1\}$ with mean bounded below and signs $s_{ik}$ satisfying
$$
             \mathbb E_{i,k}D(i,k)n^{-1}
                    |\{x\in A_i:u_{ik}(x)\ne s_{ik}\}|=o(1).
                                                                    \tag{3}
$$
Take a decreasing tolerance on a subsequence and use (2) for $U=X$ to add reverse pairs with opposite signs at negligible cost. We work on this contrary sequence.

## 2. Two positive sets with fixed component partitions

Write $d_k=\mathbb E_i D(i,k)$. Fix a small constant $\delta>0$ so that the pairs of $D$ with both degrees at least $\delta$ still have positive lower mass. Use the approximation $P(i,k)$ of angular blocks §2, distinct from the maps $P_i$. Only $0\le P\le1$ is needed here, so one can omit clipping and the rectangle bound in that construction. In particular
$$
   \|D-P\|_\square=o(1),\qquad
   \lim_{j\to\infty}\limsup_n\|P-P^{[j]}\|_1=0                    \tag{4}
$$
where $P^{[j]}$ has boundedly many distinct columns at each fixed $j$. For $L=D,P$ set
$$
   J_k^L(x,z)=\sum_i E(x,i,z)L(i,k),\quad
   T_k^L=J_k^L(J_k^L)^*,\quad R_k^L=(\mathrm{Id}+T_k^L)/2
$$
with probability averages. For every fixed positive integer $b$,
$$
  \sup_{0\le q\le1}\mathbb E_k
      \|(R_k^D)^b q-(R_k^P)^b q\|_1=o(1),                        \tag{5}
$$
where the input $q$ is independent of $k$. This is precisely angular blocks (2), using a coarser fixed partition for each prefix before testing the cut error. It applies also to a family $q_t$ averaged over an independent $t$.

We prove the following reduction. On a subsequence there are two sets $A,B\subset Y$ of positive lower density with at least $cn$ selected neighbours on the other side at every member, for some constant $c>0$. They may be treated as two copies if they overlap. For each side $C=A,B$ there is one partition
$$
            (U^C_a,V^C_a)_{1\le a\le r_C}
                    \quad\text{of the two parts }X,Z
$$
with corresponding sizes equal up to $o(n)$, all of density at least $\delta/2$, and the following properties.

* For $k\in C$, $J_k^P$ has negligible off-block mass uniformly. There are constants $\sigma=\delta^2/64,\ \gamma>0$ such that in each $U=U^C_a$,
$$
      \langle 1_L,T_k^P 1_{U\setminus L}\rangle\ge\gamma
          \quad\text{if }L\subset U,\quad
          |L|,|U\setminus L|\ge\sigma n.                          \tag{6}
$$
* For **each matching label on the other side**, its actual edges respect this partition up to $o(n)$ errors uniformly. Thus at $k\in B$, the map $P_k$ respects the $A$ partition, and conversely. This assertion only concerns the retained opposite set.

### 2.1. Expansion before fixing the partitions

Discard $o(n)$ probes to have both margins of $J_k^P$ within $o(1)$ in normalized $L^1$ of $d_k/2$, uniformly. This uses (4) for the degrees and the $F,H$ cuts for each column as a fixed test. The row sums of $T_k^P$ are then $d_k^2/4+o_{L^1}(1)$ uniformly, and $0\le T_k^P\le1$ in kernel units. Keep $d_k\ge\delta$.

Allowing subsequences, maximize $r_A+r_B$ for sets of probes on the two sides with positive lower $D$ mass between them, admitting for each probe $k$ on side $C$ a paired partition of $J_k^P$ into $r_C$ components, of sizes at least $\delta n/2$ and with vanishing off-block mass uniformly. The one-part partitions are available, and the integers are bounded. The margins imply that paired proportions agree up to $o(1)$. In fact **every** paired cell of positive limiting size $p$ in any such splitting must have $p\ge\lim d_k$ along convergent subsequences, since its mass is $p d_k/2+o(1)$ and is bounded by the $G$ cut by $p^2/2+o(1)$.

For some fixed positive lower bound in (6) we may keep positive $D$ mass with both endpoints satisfying that bound for their own partitions. Otherwise, taking the lower bound decreasing to zero sufficiently slowly, there would be a side with a positive mass of incident selected pairs whose probes have a violating cut of crossing mass $o(1)$. For each of these probes split the indicated row block at the cut into $L,L'$. The two functions $(J_k^P)^*1_L,(J_k^P)^*1_{L'}$ have product of mean $o(1)$, hence their minimum has mean $o(1)$. Split the paired symbol block by the larger of the two, breaking ties arbitrarily. This adds only $o(1)$ off-block mass. Both new symbol sides have positive lower density by the row margins, and by the preceding cell bound all new sizes are at least $\delta n/2$ for large orders. This contradicts maximality. All uniform claims here follow by choosing a contrary sequence if necessary.

### 2.2. Aligning the partitions

Denote the current expansion bound by $\gamma_0$. Choose a fixed $\rho>0$ smaller than both $\delta/4$ and $\gamma_0/8$. By (4) fix one coarse level so that deleting probes at column $L^1$ distance greater than $\rho/2$ from their coarse column loses less than half the retained $D$ mass. Keep one coarse cell per side with positive lower $D$ mass between the two cells, by boundedness and extraction. On each side,
$$
               \|P(\cdot,k)-P(\cdot,k')\|_1\le\rho .
$$

Take any pair of probes there. Their pointwise minimum weight has mean at least $\delta-\rho-o(1)$. The corresponding $J$ respects the joint refinement of the two partitions, indexed by ordered pairs of names. The same margin and $G$ cut argument shows that each joint cell on either axis has either vanishing size or limiting proportion at least $\delta-\rho$, with the sizes on the two axes agreeing. Also $\|T_k^P-T_{k'}^P\|_1\le2\rho$ by telescoping the two kernels and Latin uniqueness. The second probe's $T$ has negligible crossing between its own row blocks by the off-block property of its $J$. If a block of the first had two nonnegligible intersections with the second partition, one of these intersections and its complement in the first block would contradict (6) for the first probe. This proves that the two partitions agree, up to simultaneous permutation and negligible symmetric differences on the two axes. The conclusion is uniform over pairs, by extracting limits of the bounded list of intersection sizes in a contrary sequence.

Take one representative partition per side. All the off-block bounds persist uniformly. The cut lower bound persists too, for example with $\gamma=\min(\gamma_0/2,\sigma\delta^2/32)$. Indeed sets whose two sizes are at least $2\sigma n$ can be intersected with the original block at negligible cost. For smaller cuts with one side of size in $[\sigma n,2\sigma n]$, the margin $d_k^2/4$ of $T_k^P$, the kernel bound one and the negligible off-block mass give at least $\sigma(\delta^2/4-2\sigma)-o(1)$. The same small-set argument gives a fixed positive lower bound in (6) for **each** smaller fixed positive cutoff in place of $\sigma$, with the constant allowed to depend on the cutoff.

### 2.3. Returning to the actual selected pairs

For the common partition on side $A$, let $e_i$ be the number of off-block edges at label $i$ divided by $n$. Then
$$
        \mathbb E_{i,k} 1_A(k) D(i,k)e_i
          =\mathbb E_{i,k} 1_A(k) P(i,k)e_i+o(1)=o(1)
$$
by (4). The analogous estimate holds on the other side. First prune the positive-density bipartite graph between the sets, deleting vertices of current cross degree below $2cn$ until none remain, with $4c$ smaller than half the lower mass bound. At most $4cn^2$ edges are lost. By symmetry of $D$ and the estimates just proved, the mean off-block error on either side for the opposite partition tends to zero. Discard $o(n)$ more vertices for uniform convergence there and for uniformly vanishing incoming and outgoing errors per vertex in (3). The degrees are still at least $cn$. We keep the original global $D,P,J$ for propagation. This completes the reduction.


## 3. Minimizing a covering number

Choose a fixed $\lambda>0$ with $\lambda<\delta/32$. For any side $C$ and one of its row blocks $U$ measure column distance by
$$
          p_U(i,i')=\mathbb E_x1_U(x)1_{\{f(x,i)\ne f(x,i')\}},
$$
and similarly use $q_V$ for $h$ on the paired symbol block. Set $\theta=c^2/2$ and fix $0<r<\min(\theta/16,\delta/32)$. Let $M$ be the **least** number of sign balls of radius $r$ needed to cover at least $\lambda |C|$ labels of $C$ in this distance, minimizing over both sides and all their row blocks. Centres may be arbitrary sign vectors on the block. The number tends to infinity since every ball has $o(n)$ labels by the $F$ cut, testing against its centre extended by zero. Pass to a subsequence and exchange the sides if necessary, so the minimum is attained for $A$ and $U=U^A_a$, paired with $V=V^A_a$. Write $p=|U|/n\ge\delta/2$.

### 3.1. Restricted distance gap

If $i,i'\in A$ in the same ball have at least $\theta n$ common selected neighbours in $B$, then uniformly
$$
        p_U(i,i')=o(1),\qquad
        \min_{\nu=\pm1}\mathbb E_z1_V(z)
                   1_{\{h(i,z)\ne\nu h(i',z)\}}=o(1).             \tag{7}
$$
In fact keep a subset of common neighbours of size at least $\theta n/2$ on which $s_{ki}s_{ki'}=\nu$ is fixed. Write $a=p_U(i,i')\le2r$ and $b$ for the symbol discrepancy in this orientation. At these $k$, multiply the two reverse tests of (3) and use §2.3. On $U\cap A_k$ the row discrepancy indicator is carried to the oriented symbol discrepancy in $V$ up to vanishing full mean error. Conversely the range in $V$ misses only $o(n)$ of $V\cap B_k$ by the same off-block estimate. By the cuts $F,H$ the two discrepancy counts divided by $n$ are $a/2+o(1),b/2+o(1)$ in absolute mean over this subset. The tests for fixed $i,i'$ do not depend on $k$, and the subset has fixed positive lower size. Thus $b=a+o(1)$. By Latin uniqueness, there are at most $ab n^2$ edges between the two discrepancies over **all** labels, giving
$$
                         \theta a/4\le ab+o(1).
$$
Since $2r<\theta/4$ this proves (7). No comparison is needed between arbitrary labels in the original ball.

Assign each covered label to one ball. In each, take a maximal family with mutual selected-neighbour overlaps below $\theta n$ in $B$. Its size is at most $2/c^2$, by squaring the sum of its neighbourhood indicators using the full denominator. Assign every label to a family member with overlap at least $\theta n$, using itself for representatives. Thus there are $O(M)$ disjoint groups, each with a reference $i_0$ satisfying (7) for all its members $i$. Use signs $\nu_i$ for the corresponding $h$ orientations relative to $i_0$. Delete groups smaller than $n/(L M)$ for sufficiently large fixed $L$. A positive lower fraction of all labels remains since $\lambda |A|/n$ is bounded below. Denote the retained union by $J$.

### 3.2. Extending through the reverse comparison

For each retained group $g$ set $S_g=\{k\in B:D(i_0,k)=1\}$ using its reference. Thus $|S_g|\ge cn$. On $U\cap A_k$, for $k\in S_g$, the reverse comparison at $k$ first gives
$$
          u_{ki}(x)=\nu_i s_{ki_0}
$$
up to negligible errors in the full mean over $i,k,x$ with the indicators included. Indeed the error of the reference is uniformly negligible on average over $k$ by trimming the incoming errors in (3). The two discrepancies of (7) cost $o(n)$ positions at each $k$ by injectivity and the opposite-partition assertion of §2.3. Now (2), with the **same fixed $U$**, gives
$$
    f(x,k)=\nu_i\,s_g(k)\,h(k,P_i x)
         \quad(i\in g,\ k\in S_g,\ x\in U\cap A_i),\qquad
                    s_g(k)=-s_{ki_0},                             \tag{8}
$$
up to $o(n^3)$ errors. To see the cost, the number of forward errors with target sign $-s$, divided by $n$, differs from the number of reverse errors at sign $s$ by at most the absolute sum error of (2) plus the two absolute domain-size errors there. This is valid for either sign chosen separately on each pair. The test in (2) applies to $i,k$ themselves, without a change of measure onto the references. For the reverse comparison the uniform trimming was important because the reference distribution need not have bounded density.

In (8) both the selected set and the scalar row are common in the group after a single change of orientation at each label. There is no assumption that $i$ and $i_0$ had nearly the same neighbourhood.

## 4. A row cover on a new strip

For $i\in g$ retained average the original restricted matching matrices over $g$,
$$
  C_i=\frac1{|g|}\sum_{j\in g}\nu_j1_U M_j,\qquad
  C_i^0=\frac1{|g|}\sum_{j\in g}1_U M_j,\qquad
  \bar a_i=\frac1{|g|}\sum_{j\in g}1_{A_j},
$$
where $M_j$ is pullback along $P_j$ and $1_U$ multiplies the output. Use zero outside $J$. Their output crossed fourth traces are $o(M)$ for the uniform law of $i$.

Indeed apply [weighted grid §§1–2](weighted-grid.md) with the averaging coordinate switched to matching labels. For $n C_i^0$ all three line integrals are at most one by the partial Latin property and the doubly substochastic class projection. Its entry cap is $LM$. On the re-averaged labels $f$ changes by $o(1)$ in mean over the allowed rows $U$, by (7). In the failed-angle test both sampled edges have rows in $U$, so both cross signs are compared only there. More explicitly, on two actual edges $(x,j,z),(x',j',z)$ resample $i$ from the group of $j$, and likewise independently on $j'$. For the change $f(x',i)\ne f(x',j)$ fix $j,x',i$. There are at most $n$ choices of $z$, and at most one $x,j'$ for each. The other resampling weighs at most one. Sum with the resampling law and use the uniform discrepancy on $U$ to get $o(n^3)$ in unnormalized angle units. The other change is identical. The original failed angles also cost $o(n^3)$. This verifies the weighted grid hypothesis (2) with scale $LM$, giving the trace assertion by domination.

By [crossed spectrum §6](crossed-spectrum.md) there is a common output subspace $W$ supported on $U$, of dimension $o(M)$, such that for each of the two families $C'_i$ the mean square of $\langle y,C'_i v\rangle$ over $i$ is $o(1)$ uniformly for unit $y\perp W$ and unit $v$. Use the greedy choice within $U$ and a slowly vanishing tolerance. For a fixed degree $b\ge1$ and ordered tuple $\mathbf k$ of probes put
$$
             u=1_U\prod_l f(\cdot,k_l),\qquad
             v=\prod_l h(k_l,\cdot).
$$
Let $J_{\mathbf k}$ be the union of retained groups selecting every entry of the tuple. Multiply (8) before averaging the matchings. The product error is bounded by the sum of individual errors, and Jensen gives
$$
   \mathbb E_{\mathbf k,i}1_{J_{\mathbf k}}(i)
     \|\bar a_i u-(\textstyle\prod_l s_g(k_l)) C_i'v\|_2^2=o(1),  \tag{9}
$$
using $C_i$ for odd $b$ and $C_i^0$ for even $b$.

Test against the normalized residual of $u$ on $W^\perp$, using zero if needed. The selected average of the second term is $o(1)$ uniformly by the crossed bound. In the first term $\sum_{i\in J_{\mathbf k}}\bar a_i=\sum_{i\in J_{\mathbf k}}1_{A_i}$ exactly. The $F$ cut in operator form replaces the mask in the normalized sum by $|J_{\mathbf k}|/(2n)$ uniformly, since the residual test multiplied by $u$ has norm at most one. Equivalently truncate this product at fixed height with $L^1$ tail bounded by the reciprocal height and then use the cut. Thus
$$
   \mathbb E_{\mathbf k}\frac{|J_{\mathbf k}|}{n}
                    \operatorname{dist}(u,W)^2=o(1).
$$
Here the first power of the distance already tends to zero with the same weight. By the positive mass of retained labels and $|S_g|\ge cn$ we may choose one $S=S_g\subset B$ on which the uniform tuple errors vanish in each fixed degree, using slow diagonalization. Transposing the rank approximation gives for the rows $f(x,\cdot)|_S$, $x\in U$, subspaces of dimension $o(M)$ approximating their tensor powers in each fixed degree, in mean square over $U$ and with probability norm on $S$.

Consequently, for **any fixed** $\xi,\beta>0$, all but $\beta n$ rows of $U$ have a cover on $S$ by $o(M)$ sign balls at Hamming radius $\xi$ in the strip norm. This is the last step of weighted grid §3. For clarity the frame uses (3) on the **original whole host**, prior to any restriction or extension, which supplies the hypotheses of [transport obstruction §§2–4](transport-obstruction.md) through the frame construction. Restrict its row dictionary approximations to $S$ and trim per band as there. This works for every set $S$ of density at least $c$, since restriction costs a norm factor at most $1/\sqrt c$. Remove at most $\beta n$ rows for the chosen approximation accuracy and the vanishing errors in the finitely many tensor degrees up to the sparsity. On a maximal separated family of remaining rows apply [tensor packing (3)](../tensor-packing.md). Its cardinality is $o(M)$ by absorption of the vanishing per-vector errors. Use the rows of this family as sign centres. There is no invocation of the frame construction on an incomplete induced host.


## 5. Returning to the other side at the same radius

For a uniform angular symbol $t$ let $N_t:X\to Y$ be its partial matching and $Q_t=N_t^{-1}(S)$ the subset of rows going into $S$. We have
$$
          |Q_t|/n\ge c/3\quad\text{for all but }o(n)\text{ symbols},
       \qquad
          \mathbb E_t |N_t(U)\cap B|/n
                     =p\,|B|/(2n)+o(1)                             \tag{10}
$$
by the $H,F$ cuts and Latin uniqueness. At each good $t$ choose a row block $W_t=U^B_a$ of the $B$ partition with $|Q_t\cap W_t|/n\ge c/(3r_B)$. Its index can depend on $t$, and **does not depend on $k$**.

There are fixed $b\ge1,h>0$ such that, apart from $o(n^2)$ pairs $(t,k)$ with $k\in B$ and $t$ good,
$$
       \Pr_x[x\in W_t,\ ((R_k^D)^b1_{Q_t})(x)<h]\le r/4 .        \tag{11}
$$
First use $P$ instead of $D$. Start with threshold $1/2$ on the seed. At each step with current superlevel mass in $W_t$ at least $c/(3r_B)$ and complementary mass at least $r/8$, the crossing of $T_k^P$ is at least a constant $\gamma'>0$ by (6) and its small-cut extension. Since its kernel is at most one, a set of mass at least $\gamma'/2$ in the complement receives at least $\gamma'/2$ from the current set. The lazy term retains the old set at half the threshold, so use a factor $\min(1/2,\gamma'/4)$ for each new threshold. After boundedly many steps the complement is smaller than $r/8$, and remains so with the same threshold recursion. Take $2h$ at most the resulting threshold. Use (5) with $q=1_{Q_t}$, average over $t$ and apply Markov. This proves (11).

Now use the actual comparisons (3), independently of the comparison extension (8). Fix $t$ and a template $q$ of signs on $Q_t$. Write $v_k=(R_k^D)^b1_{Q_t}$. There is a bounded list of sign columns such that any $k\in B$ satisfying (11) and
$$
                \Pr_x[x\in Q_t,\ f(x,k)\ne q(x)]\le 2\xi          \tag{12}
$$
is at distance at most $r$ on $W_t$ from one of them, if $\xi>0$ is fixed sufficiently small. The bound is uniform over $t,q,n$.

Here is the operator argument from [weighted grid §4.1](weighted-grid.md). Draw $j$ with probability $2^{-b}\binom bj$, then $2j$ independent uniform labels, composing alternating $P_i,P_{i'}^{-1}$ from $X$ back to $X$. Call the partial map $Q_\omega'$. Use the operator from words to final positions $y$ with kernel
$$
       1_{\{(Q_\omega')^{-1}y\in Q_t\}}q((Q_\omega')^{-1}y)
$$
zero when undefined. Its Hilbert-Schmidt norm is at most one. Test by the product of $D(i,k)s_{ik}$ along the word, with empty product one. The unsigned defined probability with all selections and start in $Q_t$ is precisely $v_k(y)$, by the lazy binomial expansion and independent letters. The output differs from $v_k f(\cdot,k)$ in probability norm by at most $2\sqrt{2\xi}+o(1)$ uniformly, by (12), (3) after trimming, and partial injectivity at each step. For each fixed other choice of letters the number of final points affected by one error cannot exceed the number of bad positions at that step. This argument uses full denominators and no conditioning on success of the path.

At any fixed tolerance $\tau>0$ the unit-ball image has a bounded net by truncating the singular values at $\tau/2$ and using a Euclidean net in the resulting dimension at most $4/\tau^2$. Choose $\tau,\xi$ with $(2\sqrt{2\xi}+\tau)^2/h^2<r/2$. Round each net point to its sign, with a fixed tie rule. Outside the exceptional part in (11), a wrong sign costs at least $h^2$ in squared error. This gives the asserted column balls with radius measured in the full denominator.

Take $0<\beta<(\delta/32)\liminf_n(|B|/n)$. Use the row cover of §4 with these $\beta,\xi$. For every retained row $x\in U$ at $t$ with $k=N_t x\in B$, the angular flip gives (12) with template
$$
                    q(y)=-p_0(N_t y)\quad(y\in Q_t),
$$
where $p_0$ is its row centre on $S$, except on $o(n^2)$ pairs $(t,x)$. Indeed at most $\xi |S|\le\xi n$ discrepancies come from the row approximation by injectivity at $t$, and more than $\xi n$ additional flip errors occur on $o(n^2)$ pairs. The exceptions in (11) cost $o(n^2)$ by the same injectivity. Thus at every good $t$ the resulting probes in $B$ are covered on the **one block $W_t$** by $o(M)$ balls of radius $r$. By (10), after all losses there is a good $t$ with at least $\lambda |B|$ such probes, since $p\ge\delta/2$ and $\lambda<\delta/32$. This contradicts the definition of $M$ and proves (1).

## 6. Scope

By (2) with $U=X$ this also excludes a positive proportion of ordered pairs with $\min(w_{ik},w_{ki})\to0$, in the iterated lower-tail sense of (1). The three choices of label part are equivalent. There is no uniform bound for each prescribed exceptional pair. The proof above concerns **constant** centres. For arbitrary shared row signs, (2) does not give (8) from reverse comparisons. The parallel argument below supplies a different completion on symmetric selections. It also does not by itself control small unsigned reversal counts, prove a strict gap for the original host occupancy, or settle BES(7,4).

### 6.1. Independent check of the extension in the parallel session

[JOINT CONSEQUENCE, provisional] The completion in [symmetric centres §3](../symmetric-centres.md) of the parallel p1157 session extends this argument to
$$
      u_{ik}(x)=c_i(x)s_{ik}\qquad(D(i,k)=1)
$$
whenever the selection is symmetric. We checked the following points.

* In §3.1 the factors $c_k(x)$ cancel at the common reverse pivot $k$, so (7) survives.
* For group reference $i_0$ and member $i$, take $k\in S_g$ and $x\in U\cap A_{i_0}\cap A_i$. If $x\in A_k$ the row flip twice gives $h(k,P_i x)=\nu_i h(k,P_{i_0}x)$ in aggregate, since $P_k x$ lies in $V$ apart from the off-block errors, and (7) applies there. Before choosing balls, also trim $o(n)$ labels to have uniform row flip errors per label in either position. Each positive-mass cross degree decreases by only $o(n)$. This trimming controls the reference even if it is repeated very often.
* On these rows put $b(x,k)=\nu_i c_{i_0}(x)s_{i_0 k}h(k,P_i x)$. For any row of signs $f,b$ indexed by $S_g$ let $E$ be the number of discrepancies and $E_+$ those with $f=1$. Then exactly $2E=4E_++\sum_{S_g}b-\sum_{S_g} f$. The active argument controls $E_+$. The two sums cost $o(n^2)$ in absolute value summed over rows, uniformly at fixed group and member, by the cuts and injectivity of $P_i$. The signs $s_{i_0 k}$ are independent of $x$. This completes every selected comparison on $U\cap A_i$, losing only the negligible domain difference. It uses no information about the old $c_i$ on that group.
* The new signs $\nu_i c_{i_0}(x)$ multiply the restricted matrices in §4. Absolute domination still holds. In §5 insert the original row signs along the alternating path, evaluated at the domain row in both directions. The operator remains independent of $k$ with kernel bounded by one.

This also gives the second family of [tensor packing §1](../tensor-packing.md) by choosing one label $j$ so the pairs $i,k$ of the slice still have positive density and vanishing normalized error. Use $c_i=u_{ij}$ on $A_i$. Both directions are required in that slice. The conclusion for graphs with the two first-load assumptions follows from [triangle overlays §1](../triangle-overlays.md). Deriving those assumptions from small unsigned reversal counts at general subcubic count remains open.

[DATA] [check_component_packing.py](check_component_packing.py), seed 1157263, checked 48,362 restricted reversal identities and the corresponding two error conversions per identity with actual flip and degree defects, 87,380 active-completion balance identities, 350 two-step kernel difference bounds and 49,964 positive superlevel gains. The script also checks [one-way masks](one-way-masks.md). The component choice, spectral inputs and limiting argument require hand review.
