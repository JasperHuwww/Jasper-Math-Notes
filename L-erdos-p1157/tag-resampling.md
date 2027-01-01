# Preserving uniform marginals on subexponential lists under local prohibitions

[PROOF, provisional hand proof] A sufficient condition for two-sided comparison (including arbitrary signed tests) after imposing a family of rare local exclusions. We give the resampling estimates in full. The underlying resampling and witness trees are the Moser–Tardos method. The additional issue here is concentration of **one assignment** on a long list, when event degrees need not be bounded.

## 1. Hypotheses

Take $N\to\infty$ independent uniform variables on finite alphabets, with a group acting on the product coordinatewise, transitively on each individual alphabet. Each bad event $A$ has a specified nonempty support $S_A$, $s_A=|S_A|$, and is invariant under the group. Event lists are finite at each order. Assume
$$
 \max_i\sum_{A:i\in S_A} 8^{s_A}\Pr(A)\le 1/4 .                   \tag{1}
$$
Under the initial product law let $d_{i,L}$ count occurring events through $i$ of size at most $L$. Assume for every fixed $L$ that
$$
                  \sum_i\mathbb E d_{i,L}^2\le C_L N.             \tag{2}
$$
For any prescribed $\exp(o(N))$ lists of scores, each score a sum of real terms $\phi_i(X_i)$ with $|\phi_i|\le1$, we can simultaneously avoid all bad events and match every score to its original mean to $o(N)$. Here the number of scores is counted, and the functions can depend on the order.

In fact the construction below can use a fixed number of rounds on bounded events followed by unrestricted repair, with the two cutoffs chosen by slow diagonalization. Even if the scores do not have a symmetry, their individual expectations before repair are exact by the transitive group action.

## 2. Resampling estimates

Use a separate stream of independent uniform samples for each variable. Start at its first sample and advance every variable in $S_A$ one step when resampling an occurring event $A$. Choices may use extra randomness. A simultaneous disjoint batch is read in any fixed order. The following bounds hold for any such schedule, including one stopped at a random time or with a phase change.

For a resampling at an index in the log, build a rooted labelled tree. Start with that event, scan the preceding log backwards, and insert a node if its support meets any current support, attaching it to a deepest such node with fixed tie rules. Siblings have disjoint supports. Nodes sharing a variable have different depths, and the earlier occurrence has greater depth. For a fixed tree to arise, its tests must all hold on disjoint stream positions. At a node using $i$ take the sample numbered one plus the number of deeper nodes using $i$, since every earlier use of $i$ was inserted. Thus its occurrence probability is at most the product of its node probabilities. Trees for two resamplings of the same event differ in the total number of occurrences of the root label. The same construction with an arbitrary test $B$ of the present state as an extra root bounds the probability it ever occurs, now by a union bound. Children below this extra root are resampled bad events.

Weight each ordinary node by $2^{s_A}\Pr(A)$. The total product weight of trees rooted at $A$ is at most $8^{s_A}\Pr(A)$. Indeed induct on allowed tree height. Since children have distinct labels, the sum of child products is at most
$$
       \prod_{B:S_B\cap S_A\ne\varnothing}(1+8^{s_B}\Pr(B))
                   \le \exp(s_A/4).
$$
Use unordered children, which can be ordered canonically by their distinct labels. This majorization may include extra trees. Let $w$ be the sum of support sizes in a tree. We obtain
$$
 \mathbb E\sum_{\rm resamplings}2^w\le N/4,\qquad
 \Pr(B\text{ ever holds})\le e^{|S_B|/4}\Pr_{\rm product}(B).     \tag{3}
$$
For the second bound leave the arbitrary root unweighted. Both statements follow by finite truncation first. In particular unrestricted resampling until there is no bad event terminates almost surely. By (2) and the second estimate, at **any** observation time,
$$
       \mathbb E\sum_i d_{i,L}^2\le C'_L N,\qquad C'_L=e^{L/2}C_L, \tag{4}
$$
by applying it to each intersection of two size-at-most-$L$ events.

## 3. A bounded number of local rounds

Fix $L$. At each round every variable chooses uniformly one of its presently occurring events of size at most $L$, abstaining if there is none. Use an independent uniform random seed per variable per round and a fixed ordering of its incident events. Resample an event when **all** its variables choose it. This is a disjoint batch. At a state with $d_{i,L}\le D$ on its support, an occurring short event is chosen with probability at least $D^{-L}$. The expected number touching any variable of larger degree is bounded by $C'_L N/D$ by (4). Over $T$ rounds the expected total number of selected events is at most $N/4$ by (3). There exists a deterministic prefix of $t<T$ rounds such that the expected number of occurring short events just after the prefix is at most
$$
                      (C'_L/D+D^L/(4T))N .                        \tag{5}
$$
One may choose the first such $t$ by expectation. No stopping based on scores is needed. The probability law of this state is invariant under the group by using the same seeds and applying the group element to the sample streams. Invariance of each event keeps the voting lists unchanged.

From this state finish by unrestricted resampling. Every resampling with tree weight $w\le L$ descends from a short event occurring at the end of the prefix. Indeed the earliest post-prefix node in its tree has this property. An earlier post-prefix change touching that node would also be in the tree. Draw arrows in the post-prefix log to the next use of each variable. From the earliest node to the root there is a directed path in these arrows, since one can insert intermediate uses on each parent link. All intermediate uses are themselves in the tree. The path length is at most $L$ and the outdegree along it is at most $L$. The starting event is the first post-prefix use on its entire support. Each such event at the prefix therefore accounts for at most $1+L+\cdots+L^L$ possible small-tree resamplings. By (3) and (5) the expected total number of variable updates in the repair is bounded by
$$
   N\left[\tfrac14\sup_{w>L} w2^{-w}
       + L(1+L+\cdots+L^L)(C'_L/D+D^L/(4T))\right].              \tag{6}
$$
First take $L$ large, then $D$, finally $T$. This makes the fraction arbitrarily small. A bound on the number of overlapping *potential* events at a variable would not give (5) with these constants. Only the occurring events enter (4).

## 4. Concentration of the prefix on a common event

For fixed parameters group together all samples and votes at each variable up to the prefix. These are $N$ independent inputs. By (4) and Markov there is a constant $B$ such that with probability at least $3/4$, every round up to the prefix starts with
$$
                            \sum_i d_{i,L}^2\le BN .
$$
Call this common, invariant event $\mathcal G$. On it, every individual output variable is uniform under the conditional law.

Consider two inputs in $\mathcal G$ differing at $aN$ places. If immediately before a round their states differ at $bN$ places, the sets of active short events differ in at most $2\sqrt{B b}\,N$ events, by Cauchy on the two states at the changed variables. Consequently votes can differ at no more than $(a+2L\sqrt{B b})N$ variables. Each difference in selected events requires a different vote somewhere on that event, and each variable votes for at most two events across the copies. Track disagreements of stream indices as well as of values, starting with the input differences. Thus after a round the fraction of tracked positions is bounded by
$$
                        b+2L(a+2L\sqrt{B b}) .
$$
Here $b$ can be the tracked fraction before the round. After the fixed number of rounds this gives a modulus tending to zero with $a$, independent of $N$. It applies simultaneously to every output score divided by $N$, with a factor two.

For completeness take a median of such a normalized score conditional on $\mathcal G$. The two subsets of $\mathcal G$ on opposite weak sides of the median each have unconditional probability at least $3/8$. The Hamming distance to either set is one-Lipschitz in the independent inputs, and has expectation $O(\sqrt N)$ by the bounded differences lower tail and its probability at zero. Its upper tail beyond any fixed positive multiple of $N$ is exponentially small. Thus within $\mathcal G$, at any fixed tolerance, the normalized score differs from its median with probability $\exp(-\Omega(N))$ or less, by the common modulus. Finite-valued votes suffice by subdividing the unit interval at the finitely many decision thresholds. The conditional mean differs from the median by $o(1)$ uniformly, and the conditional mean is the original product mean by invariance.

A union bound now works for the prescribed number of scores, paying the complement of $\mathcal G$ only once. By (6) and Markov the total repair cost can simultaneously be made smaller than any fixed positive tolerance times $N$ with probability at least $3/4$. Each updated variable changes each score by at most two. Let the tolerance decrease sufficiently slowly. This proves §1. By choosing $B$ and the accuracy in (6) for arbitrarily small exceptional probabilities the success probability can also tend to one.
