# An exponential gap in the binary exponent covering problem

[PROOF, provisional hand proof] This is a restriction on the method of [power stars §2](power-stars.md). It is independent of the Latin completion. A simple middle-layer count gives the base $8/5$. We show that this base is unattainable even up to subexponential factors. The extra cost comes from the two different digit changes giving the same integer difference. The upper base from power stars is $4(\sqrt2-1)$.

## 1. Statement

For a subset $P$ of the $d$ positions $0,\ldots,d-1$, put $[P]=\sum_{i\in P}2^i$. Suppose a set $C$ of at least $2^{d-o(d)}$ integers is given. For every $c\in C$ fix an arbitrary set $A_c$ of bit positions, not necessarily a submask of $c$. A set $E$ must contain
$$
          c-[P]\quad(P\subseteq A_c,\quad
                       |P|=\lceil |A_c|/2\rceil).                  \tag{1}
$$
There is an absolute $\eta>0$ such that
$$
                 \liminf |E|^{1/d}\ \ge\ 8/5+\eta.                \tag{2}
$$
The assertion also holds in any finite abelian group with steps $g_{i+1}=2g_i$ in place of $2^i$, allowing arbitrary coincidences and taking $C$ to be a set of distinct elements. The upper bound $|C|\le 2^d$ is unnecessary. Even retaining only a $2^{-o(d)}$ fraction of the prescribed subsets separately for every $c$ suffices.

For power stars take $A_c$ the support of $a$ in $c=b+a$, and $x=[A_c\setminus P]$. The required power $b+x$ is $c-[P]$. Thus (2) applies to that exponent cover, even if a different shift is used for every target. It does not bound the dimension of an unrelated space of binary functions satisfying compressed stars (1).

## 2. What near equality in the counting bound implies

It suffices to rule out a sequence with $|E|\le (8/5)^{d+o(d)}$ and $|C|\ge 2^{d-o(d)}$, since otherwise a diagonal choice would approach this bound. Restrict $C$ to a largest class of a single size $k=|A_c|$, losing a factor at most $d+1$. Put $j=\lceil k/2\rceil$, $\beta=j/d$. Count good pairs $(e,P)$ with $e\in E$, $|P|=j$, $c=e+[P]\in C$, $P\subseteq A_c$. Each determines $c$ even if the group has relations. Their number is at least $2^{d+k-o(d)}$, and at most $|E|\binom dj$. Hence
$$
             d^{-1}\log_2 |E|\ge 1+2\beta-H_2(\beta)-o(1).
$$
The unique minimum of the main term is $\log_2(8/5)$ at $\beta=1/5$, by differentiation. Consequently $\beta\to1/5$ and $k/d\to 2/5$.

Draw $e$ uniformly in $E$ and $P$ by independent Bernoulli bits of mean $\beta$. The good event $G$ has probability at least $2^{-o(d)}$, since every set of size $j$ has probability $2^{-dH_2(\beta)}$. Conditional on $G$, fixing $c$ gives the uniform law on an eligible subfamily of the $j$-subsets of $A_c$, of relative size at least $2^{-o(d)}$. In the version allowing omissions, define $G$ using only the required subsets. In particular any event exponentially unlikely for independent fair bits on $A_c$ is still exponentially unlikely in this conditional law, uniformly in $c$.

We use only elementary concentration. A sum of independent variables taking values in $[0,5]$, with at most $d$ summands, has a deviation of size $\xi d$ with probability at most $2\exp(-2\xi^2 d/25)$. This follows by the exponential moment argument of [circle stars §2](circle-stars.md), with the range changed to five.

## 3. Necessary adjacency

Group consecutive bits into disjoint blocks of five, with at most four leftover bits grouped separately. Let $H(S)$ be the number of ordered neighbouring positions $(i,i+1)$ within a block both belonging to $S$. Unconditionally
$$
                     \mathbb E H(P)=(4/125+o(1))d .
$$
Thus $H(P)\ge .031d$ except with exponentially small probability, also conditional on $G$ by its lower bound. But conditional on $c$ with independent fair bits on $A_c$ the expectation is $H(A_c)/4$. For $H(A_c)<.12d$ the event $H(P)\ge .031d$ is exponentially unlikely, still so after restriction to the eligible subsets by §2. Hence
$$
           \Pr\{H(A_c)<.12d\mid G\}\le\exp(-\Omega(d)).          \tag{3}
$$

## 4. A second draw over the same element

Refresh each bit of $P$ independently with probability $1/10$, replacing a refreshed bit by a fresh Bernoulli of mean $\beta$. Write $P'$ for the resulting subset and $G'$ for the good event for $(e,P')$. The two events must coincide significantly often,
$$
                       \Pr(G'\mid G)\ \ge\ \Pr(G).
                                                                    \tag{4}
$$
Indeed, condition on $e$, on the refresh locations and on the common bits. The two sets are then conditionally independent and identically distributed. Apply Cauchy.

Fix $c$ satisfying (3)'s large adjacency condition. In estimating the conditional probability of $G'$ given $G,c$ we can go back to independent fair bits $P$ on $A=A_c$ and the same refresh rule, losing only $2^{o(d)}$. In this experiment use $e=c-[P]$, without imposing that $e$ belongs to $E$. Use lower case $p_i,p'_i$ for the individual bits, and put $D_i=p'_i-p_i$ as integers. In each block $J$ expose only
$$
                 \Delta_J=\sum_{i\in J}2^{i-\min J}D_i .
$$
These exposures determine $c'=c+[P']-[P]$ in the group by the doubling relations. Given the exposures the blocks are independent. If $c'\in C$ the set $A_{c'}$ of size $k$ is fixed. For $G'$ we need $P'\subseteq A_{c'}$.

Define $T_J$ to be the set of all positions in $J$ that can have $p'_i=1$ under the given value of $\Delta_J$ with positive conditional probability. Let $T$ be the union of the $T_J$. The following three disjoint types of positions always belong to $T$.

1. Positions of $A$ with $D_i\ne -1$. For $D_i=0$ we can put both bits equal to one.
2. Positions outside $A$ with $D_i=1$.
3. Positions $i$ with $i,i+1\in A$ in the same block, $D_i=-1$, $D_{i+1}=0$. Indeed the alternative pair of changes $1,-1$ is possible inside $A$ and has the same weighted difference as $-1,0$.

These statements need only separate possible outcomes for each position. The third type is exactly where a carry is used. Therefore
$$
 \begin{aligned}
 \mathbb E|T| \ \ge\ &
   k-\tfrac{1-\beta}{20}k+\tfrac{\beta}{10}(d-k)
                       +\tfrac{1-\beta}{20}\tfrac{19}{20}H(A)\\
 \ge\ & k+(.00056+o(1))d .                                    \tag{5}
 \end{aligned}
$$
In the third term of the first line we used the refresh probability outside $A$. At the next position inside $A$ the chance of no change is $19/20$. Numerically the three changes divided by $d$ tend to $-.016$, $+.012$, and at least $+.00456$.

The variables $|T_J|$ are independent and at most five. Except with exponentially small probability, $|T|\ge k+.0002d$. For every exposure with this property and $c'\in C$, at least $.0002d/5$ blocks have some possible one outside $A_{c'}$. In each such block the probability of violating containment is bounded below by an absolute positive constant. For example every possible assignment before conditioning on its difference has probability at least $.005^5$ for large $d$, and conditioning on that difference can only increase the probability of that particular assignment. Independence across blocks now bounds the conditional chance of containment by $\exp(-\Omega(d))$. This also bounds the probability of $G'$ if $c'\notin C$, when it is zero.

Restoring the $2^{o(d)}$ conditioning cost and using (3) gives $\Pr(G'\mid G)\le\exp(-\Omega(d))$. This contradicts (4), proving (2). The absolute improvement here is small. We do not obtain the optimal base.

## 5. Checks

[DATA] [Checker](code/check_codex_carry_obstruction.py) enumerated all 27990 assignments of 186 block laws of lengths one through five at refresh means $3/16,1/5,2/9$. It computed the possible one positions by grouping before testing the inclusion of the three types, the individual atom floor and the expectation in (5), using integers. It also checked the complete two-draw inequality on 72 finite systems including cyclic reductions. These are local tests, not verification of the asymptotic proof.
