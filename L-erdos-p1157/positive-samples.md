# Reconstructing a scarce half-density table from positive samples

[PROOF, provisional hand proof] The observations in this note are independent uniform **actual triples** of an unknown partial Latin table $E$, with replacement. No input gives a nonedge, matching, or degree. The observer knows the three labelled parts of size $n$. The algorithms can search very large finite sets. Throughout use the half-regime hypotheses of [half records](half-records.md), in particular density tending to $1/2$ and $N=o(n^3)$. Set $R=1+N/n^2$.

## 1. Statements

For each fixed $\gamma>0$, from $\lceil n\log^{1+\gamma}(2n)\rceil$ observations the following hold with errors tending to zero in probability.

1. If $N=o(n^2)$ we can recover a partial Latin table within $o(n^2)$ edits.
2. If $N=O(n^2)$ the procedure gives a partial Latin table $D$ with all three shadows within $o(n^2)$ disagreements. On each common occupied pair the two outputs have respective shadow neighbourhoods within $o(n)$ symmetric difference in the true table, apart from $o(n^2)$ exceptions. They may also be compared using the reconstructed shadows. Consequently the first conclusion still holds if on just **one** axis only $o(n)$ vertices belong to near-identical pairs as in [class records §1](class-records.md).
3. More generally, if $R$ is bounded above by a given polylogarithm, the same sample size suffices to recover the three shadows and, in each direction, lists of length $\lceil R_0 h_n\rceil$ containing the truth on all but $o(n^2)$ actual cells. Here $R_0$ is any known polylogarithmic upper bound on $R$ and $h_n\to\infty$ can grow arbitrarily slowly.

These statements are sequential, with no specified rates of convergence to the half regime. All sample draws use only the positive law. The records in the proof are witnesses to the size of certain families. They are never supplied to the observer.

## 2. A restricted dictionary from imperfect lists

Suppose first that some lists of at most $\lceil e^t\rceil$ candidate symbols per row-column position are supplied in **all three orientations**, where $1\le t\le \log n+1$. Suppose the total number of actual triples missed in at least one orientation is $o(n^2)$. There is a dictionary depending only on these lists and $n$, with
$$
                     \log|\mathcal D|\le C n\log(2n)(1+t),         \tag{1}
$$
that realizes all of the outputs of half records §§1–6, with the same error conclusions. Also include, when desired, a single canonical filling from [class records](class-records.md) per record. Such a filling realizes the approximation of item 2 under $N=O(n^2)$, since on correct blocks all three pair sets are unchanged and any changed label stays within its class. No multiplicative factor for the different fillings is needed.

For (1) use the encoder of half records with the following changes. For each of the $O(\log n)$ sampled full matchings in each orientation, record the **full** domain and image as bit vectors. On each input in the domain record the list index of its output if available, or an erasure. This costs $O(n(1+t))$ bits per matching. The expected total number of erased entries divided by $n$ times the sample length tends to zero, by the list hypothesis. We can assume it tends to zero simultaneously in the three orientations with all the original high probability events.

Here is the effect on the eigenspaces of half records §2. Use $A',D'$ for the sampled operators before erasure, $A_0,D_0$ for the ones on the surviving submatchings. The matrix $A'-A_0$ is symmetric and entrywise nonnegative with row sums $D'-D_0$ known to the decoder by the bit vectors. Their mean is $o(1)$ as erasing one entry costs at most $2n$ ordered pairs per matching. Let $J$ be the diagonal projection keeping rows where $D'-D_0\le1/64$. Its complement has relative size $o(1)$, and
$$
                   \|J(A'-A_0)J\|\le1/64
$$
by the row sum bound. On the range of $J$ take the eigenspace at eigenvalues at most $1/16$ of
$$
                  J(\max(D_0,1/8)+A_0)J .
$$
This compressed matrix is positive semidefinite. The energy of $Jf$ is $o(1)$, since before compression the squared-flip sum can only decrease on removal of entries, the diagonal floor costs $o(1)$ and the operator norm is at most two. The last compression costs $o(1)$ by $\|(1-J)f\|_2=o(1)$. On this low eigenspace the original mean $A$ has quadratic form at most $-1/32$ times the squared norm, using also $\|A'-A\|\le1/64$. Hence the dimension is at most $1024n$ by the trace bound on $A$. Net coding therefore still costs $O(n\log(2n))$ bits, with vanishing shadow error. Disallow records whose computed dimensions exceed the bound.

For the tests of half records §3 use an independent list of $O(\log n)$ random inputs **common to all matchings** of that orientation. Each individual estimate has exactly the required marginal, which suffices for the uniform union bound and the summed expected errors in §6 there. Only $O(\log^2(2n))$ bits are needed to record these inputs per orientation. Record the outputs as list indices, erasures or nulls, using the same input convention as in the list hypothesis. The expected erased fraction tends to zero here as well. On each matching use zero for erased contributions in the test averages. Flag the $o(n)$ pivots with erased fraction above a sufficiently slowly vanishing level. Thus the change on unflagged triples is uniformly $o(1)$. To allow this extra error use initial uniform tolerance $\tau/2$ in sampling and at most $\tau/2$ in erasures. All other flags, budgets, net data and the three optional partitions and class cutoff fit in $O(n\log(2n))$ bits. This proves (1).

In particular, taking the full lists at $t=\log n$ gives a starting dictionary. Throughout, pad ranks to full permutations and allow arbitrary fixed defaults on malformed codes. The dictionary size bound counts possible **bit strings**, including the possible matchings and the partition information. The observer need not know which of them are accurate.

## 3. Shortening lists using only positive samples

Let the present dictionary of rankings have log cardinality at most $B$. Suppose a member puts the true symbol among its first $d$ values at all but an $\eta$ fraction of the actual triples. Fix the output orientation and a real $t'>0$. Use $m$ fresh samples. At an input $x,y$ let expert $j$ predict the probability vector $p_j$ uniform on its first $d$ entries. Start the experts with uniform weights. Before each observation use the current convex mixture $p$ of these vectors at every input. After observing the actual answer $z$ at $x,y$, multiply the weight of expert $j$ by
$$
                  \frac{p_j(z)+e^{-t'}}{p(z)+e^{-t'}}.
$$
This preserves the sum exactly, even if $n e^{-t'}$ is large. For the indicated expert, its final weight is at most one. Taking logs gives
$$
 \sum_{i=1}^m -\log(p^{(i)}(z_i)+e^{-t'})
               \le B+m\log d+t'\#\{\text{expert misses}\}.       \tag{2}
$$
Every term is at least $-\log 2$. At each time use as list the letters with probability at least $e^{-t'}$. It has size at most $e^{t'}$ and on its misses the term is at least $t'-\log 2$. Return one of the pre-observation rules at a uniformly random time. By independence of each new sample its expected missed fraction on the positive law is at most
$$
              \eta+\frac{B/m+\log d+\log 2}{t'}.                  \tag{3}
$$
The same observations may be reused across the three orientations of this stage. All estimates are conditional on the previous stages. The additive floor in (2) is needed here. Paying $\eta\log n$ for unknown exceptions could invalidate the iteration when the rate of $\eta=o(1)$ is unspecified.

## 4. A fixed number of stages

It suffices to take $0<\gamma<1$. Choose a fixed integer $s$ with $1/(s+1)<\gamma$ and put
$$
       t_i=(\log n)^{1-i/(s+1)},\qquad 0\le i\le s .
$$
Use $s+1$ disjoint sample batches of comparable sizes. In round $i=1,\ldots,s$ use (1) constructed from lists at $t_{i-1}$, and apply (3) at $t_i$. For the bounded-$R$ conclusions one may use $d=\lceil\log^2(2n)\rceil$ at every round. For item 3 take $d=\lceil R_0\log(2n)\rceil$. Truncate at $n$ if needed. The rank sum guarantees a member with $\eta=o(1)$ when the preceding lists have vanishing missed fraction. Since $\log d=O(\log\log n)$ and
$$
                 \frac{B}{m t_i}=O((\log n)^{1/(s+1)-\gamma})=o(1),
$$
each new list has vanishing missed fraction in probability. For rigor, a deterministic sequential implication for the best dictionary error applies also to random lists with error tending to zero in probability. Otherwise a subsequence of realizations with vanishing input error and fixed positive output error would contradict §2. Bound all fractions by one to pass to expectations and use (3). Only finitely many rounds occur.

Finally (1) at $t_s$ has log cardinality $o(m)$. The last batch gives uniform $o(1)$ errors on all bounded loss functions indexed by this dictionary, by the bounded sum tail. For item 3 minimize empirical list misses at the desired final length in each direction. The existence of a dictionary member with vanishing missed fraction follows again from the rank sum. To estimate a shadow use also the loss in §5 below on that projection. This gives item 3.

## 5. Selecting a single table

Under $N=O(n^2)$ take the canonical partial Latin outputs $D$ of the final dictionary, with empty lists on unrealizable blocks as in class records §3. For each oriented shadow $S$ penalize
$$
     \frac{|S(D)|}{n^2}-
                   \Pr_{\rm sample}\{ \text{pair lies in } S(D)\}.          \tag{4}
$$
The analogous individual rule applies directly to the hat shadows in item 3. Its population value differs from $|S(D)\triangle S(E)|/n^2-|E|/n^2$ by $o(1)$ uniformly, since the observed pairs are uniform on the true projection and $|E|/n^2\to1/2$.

At each sampled triple $(x,y,z)$ also charge one on an absent $x,y$ position of $D$. Otherwise write $z'$ for its answer there and charge the sum of the two normalized symmetric differences of the $z,z'$ neighbourhoods **inside $D$**. Use all three orientations. All the charges are bounded. For the canonical filling of a good record the population charges tend to zero by §2. In passing from true to candidate neighbourhoods the integrated change is bounded by a constant times the normalized errors in the shadows. Indeed the true label $z$ occurs at most $n$ times in $E$, and the selected label $z'$ at most $n$ times in $D$, including after restriction to the common domain. This is the reason to use actual Latin outputs in the last step.

Minimize the sum of (4) and all the additional charges on the last batch. By uniform approximation, all three normalized shadow errors and all additional population charges tend to zero. The same marginal argument now works in reverse to compare neighbourhoods in $E$. This proves item 2. If $N=o(n^2)$, distinct typical outputs with such close neighbourhoods belong to only $o(n)$ exceptional ordered pairs by [class records (2)](class-records.md). The true label marginal and the degree bounds remove these cases. Hence item 1 follows.

No assumption is made that the answer is unique among tables agreeing with the observed cells. Nor is the sample size asserted to be minimal.
