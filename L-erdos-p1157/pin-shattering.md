# Many sign patterns at a small average distance

[PROOF, provisional hand proof] The query test for a fourth entry also has a version using the dimension of a family of sign words. The proof uses the elementary edge count for the one-inclusion graph, included below. One application gives many different answers to a **common** list of pairs of columns from the original partition. The pairs can be made disjoint.

## 1. Sampling the last query

Use the notation of [pin collisions](pin-collisions.md), in particular the averaged transport $A$, query law $\nu$, distance $D$, moment $\rho_l$ and weighted hit count $H_B$. Here $E_l$ denotes the error of the uniform representative on a fresh query **without** a mass cutoff. We have
$$
                        \rho_l\le2H_B+4E_l                         \tag{1}
$$
by the same proof at this one length, keeping every word.

Draw $s=l+1$ iid queries and form all sign words of length $s$ on the $n$ rows. Give a word its actual probability $p_w$ under the uniform row. For $b>0$ let $d_b$ be the largest size of a set of positions on which the words of mass at least $b$ realize all possible restrictions. Set the dimension of an empty family to zero, and let $d_0$ refer to the support of the words. These dimensions depend on the sampled queries. Then
$$
           E_l\le \frac{2}{s}\mathbb E d_0,\qquad
           E_l\le \frac{2}{s}\mathbb E d_b+2b\,2^s.               \tag{2}
$$

To see this omit a uniform one of the $s$ queries for the prediction. By exchangeability the error is the same. Conditional on the queries, each undirected edge $w,w'$ of the binary cube between occurring words contributes, for omission of its differing position, $2p_wp_{w'}/(p_w+p_{w'})\le 2\min(p_w,p_{w'})$. Sum these contributions and divide by $s$. For the second version delete the words of mass less than $b$ at cost at most twice their mass since each has at most $s$ incident edges. On the surviving words integrate the number of edges at each weight threshold to sum the minima. The number of edges at any threshold is at most the dimension times the number of words there. Integration of the latter number gives at most one. This proves (2).

For completeness, in a family of dimension at most $d$, split on the final bit. Let $U,V$ be the union and intersection of the two projected families. Their internal edge counts together dominate the sum for the two projections separately. The edges between projections number $|V|$. The dimensions of $U,V$ are at most $d,d-1$ respectively when $V$ is nonempty, since shattering in $V$ extends by one bit. Induction on word length gives at most $d|U|+(d-1)|V|+|V|=d(|U|+|V|)$ edges. For empty $V$ the same conclusion uses only $U$. This also covers dimension zero.

## 2. A dimension-dependent fourth-entry criterion

Let $d_{\rm pair}$ be the dimension of all row answers to the queries of positive $\nu$ mass. In particular it uses only pairs in the support of $B$ and ignores a constant query. For $0<\epsilon\le1/2$ take $l=\lfloor1/\epsilon\rfloor$. With the same localization as in pin collisions we have
$$
      \frac1n\sum_{D(x,u)\le\epsilon} A(x,u)
           \le 8 H_B+32\,\epsilon\,d_{\rm pair}.                 \tag{3}
$$
Indeed use (1),(2) and $(1-\epsilon)^l\ge1/4$. Thus at fixed positive density with a stochastic $B$, $k=\operatorname{tr}B=o(n)$ and $\eta(1+d_{\rm pair})=o(1)$ there are $\Omega(n^3/k)$ distinct ordered hits supported by $B$. Here $\eta=\sum A(x,u)D(x,u)/n$. Take $\epsilon$ a small constant times $1/(1+d_{\rm pair})$ and apply Markov to the complementary pairs. The argument works with a sufficiently small fixed multiple in each hypothesis. For instance, if all row signs on the permitted query pairs have the form $(-1)^{a(x)\cdot c(y,t)}$ for binary vectors in dimension $r_0$, the dimension is at most $r_0$ by linear dependence.

## 3. Multiplicities and physical columns

Suppose along a sequence that $\beta>0$ is fixed, $H_B=o(1)$ and the mass on the left of (3) is at least $\beta$ for some $\epsilon=\epsilon_n\to0$. Take
$$
 l=\min\left(\lfloor1/\epsilon\rfloor,\lfloor(\log_2 n)/2\rfloor\right),
 \quad s=l+1,\qquad b=\beta 2^{-s}/256
$$
with the first term infinite for zero error. Then with probability at least $\beta/256$ for large orders a sample of $s$ queries contains at least $\beta s/256$ disjoint pairs of different physical columns on which **every** sign pattern occurs at least $bn$ times. In particular the multiplicities are $\Omega_\beta(\sqrt n)$.

Indeed $\rho_l\ge\beta/4$, so (1) gives $E_l\ge\beta/32$ eventually. By (2), $\mathbb E d_b\ge3\beta s/256$. Since $d_b\le s$ the probability of $d_b\ge\beta s/256$ is at least $2\beta/256$. Queries that are diagonal or dummy have a constant answer and cannot occur in a shattered sublist. A collision of any two physical columns in different queries has probability $O(s^2/n)$ by the two coordinate marginal bounds $1/n$ and independent sampling. This gives the claim. In a partition each chosen pair must come from a single class, with the classes allowed to vary across pairs.

For a concrete consequence at positive density, let $B$ be stochastic, $k\to\infty$, $k=o(n)$ and $q_B=o(n^3/k)$. Here $q_B$ counts the ordered distinct hits at positive $B$ weight without incorporating the weights. If $\eta=O(1/\log k)$, a positive fraction of samples of $O(\log k)$ queries contain $\Omega(\log k)$ such pairs with $\Omega(\sqrt n)$ copies of every pattern. In fact $H_B=o(1)$, $\alpha\ge d^2$ with $d$ the density, and Markov gives a fixed positive mass at $\epsilon=C/\log k$ for a large fixed $C$. This applies at the order of the logarithmic test. It is a necessary complexity conclusion under a local count assumption. It gives no unconditional witness in a general partial Latin table.
