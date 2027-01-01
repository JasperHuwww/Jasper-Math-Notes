# A common deletion at length fifteen

[PROOF, provisional hand proof] We add physical certificates to [fifteen power §7](fifteen-power.md). In this note $R=1+K$, $K=\mathcal N/n^4$, and $\Delta,\Delta_{\rm loc}$ are as there. Ordered diagrams allow repetitions. Counts refer to slot assignments, without identifying equal products of conjugates.

## 1. Statement

Use either of the following regimes, indexed by $p$ with the auxiliary exponent $b$.
$$
\begin{array}{c|c|c|c}
 p& b &\text{density condition}&\text{size condition}\\ \hline
 7&4&\Delta=o(R^{-2})& R^7=o(n)\\
 5&2&\Delta_{\rm loc}=o(R^{-2})& R^5=o(n).
\end{array}
$$
There is an $l\in\{9,11,13,15\}$, possibly depending on the table, and a list of $\Omega(n^3/R^p)$ distinct missing meeting triples with all three owners. For each triple $q$ we may separately erase all first centres $D_q$ of its five-term tests as in [five and seven §2](five-seven.md), preserving
$$
                       \Omega(n^{(l-3)/2}/R^b)                    \tag{1}
$$
length-$l$ certificates there. The three pair owners also survive. In particular these are all genuine loose triangles already in the original table.

For any fixed $\epsilon>0$, a **common** deletion of at most $\epsilon n^2$ entries achieves the same conclusion on
$$
                     \Omega_\epsilon(n/R^p)                     \tag{2}
$$
vertex-disjoint loose triangles, retaining the order in (1). Both minimum proof costs there are between seven and $l$, counting either signed incidence columns or conjugated cyclic words. Both size hypotheses here are stronger than the corresponding ones for existence without deletion.

## 2. Diagrams used

Take the actual diagrams underlying the tests in fifteen power, on the indicated orientations.

* For $l=9+2j$ with $0\le j\le2$, take two pages with common key, outputs $x_0,s_0$, and $j$ simultaneous transports of both endpoints by common letters, ending at $x_j,s_j$. Each step uses one actual entry per endpoint. In the application positive $j$ alternates between the same two parts via a fresh letter on the remaining part, as in (8) there. Add one entry on $x_j$, with other vertices $y,z$. The target has $s_j$ instead of $x_j$.
* For $l=15$, join a punctured cube at $(s,y,z)$ to two pages of common key comparing $y,t$. The target is $(s,t,z)$.

Allow all axis rotations and orders needed, a bounded list. In either case the cost bound follows by substitution. For the unnormalized tests with bounded weights in §§4–6 of fifteen power, each assignment has mass $O(n^{-(l+3)/2})$. In particular at fifteen the raw denominator is $n^9$ since the starting $y$ is shared. In the normalized test (3) there at nine the assignment bound on $b_D\ge\tau$ is $O_\gamma(1/(\tau n^6))$. This extra factor is used only there.

## 3. Own deletions for nine, eleven and thirteen

Count successful missing targets whose diagram contains some $E\in D_q$. Use the facts in [short triangle loads §2](short-triangle-loads.md) that $\sum_q|D_q|\le n^4$, that these centres avoid roots and tips, and that fixing $E$ leaves a partial Latin relation on $q$.

For an initial page slot write $L(s_0,x_0,E)$ for its load with those endpoints. By [short triangle loads (1)](short-triangle-loads.md),
$$
      \sum_{s_0,x_0,E} L^2
       \le
       \begin{cases}
           n^2\mathcal N&\text{at an internal slot},\\
           n^3\mathcal N&\text{at an endpoint slot}.
       \end{cases}
$$
Sum $L$ over $q,E\in D_q$ and the $j$ letters. For fixed $q$ the last entry is determined by the two unshifted target coordinates, hence also the final pair of endpoints. Given the letters both starting endpoints are recovered. There are at most $n^{4+j}$ terms. In the squared sum any $(s_0,x_0,E)$ occurs at most $n^{j+1}$ times by choosing the letters and the final entry through $x_j$. Thus at an internal slot the cost is at most
$$
                 \sqrt{n^{4+j}n^{j+1}n^2\mathcal N}
                       = n^{6+j}\sqrt{K/n}.                      \tag{3}
$$
At an endpoint slot $j=0$ gives no conflict. Otherwise $E$ specifies one starting endpoint. For fixed $q,E$ the first $j-1$ letters suffice since the last letter takes that side to the known final endpoint and is unique by pair uniqueness. Saving this factor of $n$ gives (3) again.

The final entry and the two entries of the last transport contain a root or a tip. For a transport slot at step $i<j$ use $J_{s_0x_0}$ instead of $L$, with $\sum J^2\le n^4\mathcal N$. Now $E$ specifies letter $i$ and an endpoint at that step, so the last letter is again omitted by forward recovery on that side. The first count is at most $n^{4+j-2}$. In the squared count $E$ is determined by the starting pair and the letters for this specified slot. The multiplicity stays at most $n^{j+1}$, proving (3).

For the special normalized nine-slot test on $b_D\ge\tau$, the **weighted** cost is $O_\gamma(\sqrt{K/(n\tau)})$. Here only internal slots require a check. On the side of the specified slot, for fixed output and entry there are at most $n$ pages. Weight a page of key $D$ by the opposite multiplicity divided by $b_D$, restricting both outputs to active ones. Cauchy over the at most $n$ choices, then summing as in the load bound, gives
$$
        \sum L_\tau^2\ \le\
              n\sum_{D:b_D\ge\tau} (n b_D)
                         \frac{\sum_x H_x(D)^2}{b_D^2}
                   \le n^2\mathcal N/\tau .
$$
Indeed at most $n b_D$ active pages occur on that side by (2) of fifteen power and $a_s\le1$. The remaining divisors $a_s,a_x$ cost a bounded factor. Apply (3) with this squared sum and divide by $n^6$.

## 4. Own deletions for fifteen

For a fixed slot on the punctured side, freeze the whole seven-slot diagram. Its $s,z$ and the specified $E$ allow at most one $t$ by the partial Latin property of $D_q$. At fixed $y$ at most $n^4$ diagrams occur by summing $G_7(s,y,z)$ over the two free coordinates. Thus the loss before normalization is at most
$$
              n^4\sum_y\max_t J^Y_{yt}
                    \le n^4\sqrt{n\cdot n^4\mathcal N}
                    = n^9\sqrt{K/n}.                             \tag{4}
$$
For a slot on the other side freeze the two pages. Now $t,E$ allow at most $n$ pairs $s,z$, and at most $n^4$ page pairs occur per $y$. This time use
$$
         n^4\sum_y\sqrt{n\sum_{s,z}G_7(s,y,z)^2}
                 \le n^5\sqrt{n^3\mathcal N}
                 = n^9\sqrt{K/n}.                                \tag{5}
$$
These arguments require no hypothesis about independence conditional on a meeting triple.

## 5. Rerunning the sign argument

Suppose along a subsequence that every listed shape has only $o(n^3/R^p)$ three-owner missing targets retaining at least $\eta n^{(l-3)/2}/R^b$ diagrams after their own deletions, with $\eta\to0$. This is the negation needed by diagonal selection if no positive constants work. Use the union of those exceptional target lists as the missing part of $\mathcal U$ in fifteen power. Thus $u_0=o(R^{1-p})$. We explain the extra charges at **every** place the success bound is used.

In the $p=7$ case the normalized test on ordinary keys now costs at most a constant depending on $\gamma$ times
$$
        \tau+\sqrt{u_0/\tau}+\sqrt{K/n}
                  +\sqrt{K/(n\tau)}+\eta/(R^4\tau).
$$
These terms are for small keys, the exceptional list, the true diagonal, own deletions, and the targets retaining too few certificates, respectively. The last bound sums the assignment estimate of §2 on at most $n^3$ targets. Choose $\tau=\beta/R^2$ for $\beta\to0$ sufficiently slowly. Since $R^7/n\to0$, all terms are $o(R^{-2})$. The same expression with $R^b$ instead of $R^4$ in the last denominator and a slowly vanishing $\tau$ is $o(1)$ for $p=5$, which is all that is needed for qualitative cut convergence there. The private-row argument is unchanged.

At zero moves in the raw $p=5$ case the missing-target costs beyond the exceptional list are $O(\sqrt{K/n}+\eta/R^2)$ by (3). This is $o(R^{-2})$ by $R^5=o(n)$. This extra charge is why we use the more restrictive size condition for deletion. The unaltered count (12) of fifteen power retains its $R^3=o(n)$ range.

For both regimes all transported tests and the fifteen-slot test have added errors $O(\sqrt{K/n}+\eta/R^b)=o(R^{-1})$ by (3)–(5). The sign and overlap contradiction now proves the individual list conclusion in those regimes.

## 6. Simultaneous protection

Use the list from §5 and take $m=\lfloor\kappa n/R^p\rfloor$ independent uniform samples. The probability of any fixed vertex in any of the six roles of a sample is $O(R^p/n)$, since each role has at most $n^2$ choices for a prescribed value. For a tip prescribe its incident entry in at most $n$ ways and choose the remaining root. Likewise a prescribed entry belongs to a sample deletion set with probability $O(R^p/n)$ by partial Latin uniqueness. The expected size of the union of deletions is $O(\kappa n^2)$. The expected fraction of samples meeting another sample at a protected vertex is $O(\kappa)$. The three owners survive their own test, and the expected fraction of samples with one of those owners erased elsewhere is $O(\kappa)$.

For each sample fix a list of the surviving diagrams of §5 after its own deletion. Conditional on it, any one such diagram meets the other deletion sets with probability $O(15\kappa)$. The expected fraction of samples losing more than half of their list is $O(\kappa)$. These statements only use the single-entry bound. Taking $\kappa$ sufficiently small in terms of $\epsilon$ and applying Markov gives a realization within budget retaining at least half the samples with none of the failures. The size assumptions ensure $m\to\infty$.

The missing targets stay missing. Each surviving certificate proves the upper bound in the remaining table. Every integral proof of cost five used one of the removed first centres by [five and seven §2](five-seven.md). There is no smaller cost by [missing triples §1](missing-triples.md), and integral cost is odd by summing on any axis. Thus it is at least seven. This also bounds the group cost from below. No independence of surviving certificates at a fixed target is claimed.
