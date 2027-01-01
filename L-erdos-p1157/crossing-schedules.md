# Scheduling every original angle on a dense core

[PROOF, provisional hand proof] A deliberate choice of the shifts can preserve a **single** witness at either of the two remaining pivots. The [acyclic packing](crossing-layers.md) shows why an arbitrary choice need not do so. Here the number of tables needed to test all ordered directions in the core is linear in the order. The reduction includes a restriction on the tests still requiring proof in the zero-count problem.

## 1. Statement

Let $M$ be a partial Latin table with $|M|\ge\delta n^2$ on $X,Y,Z$ and $0<\delta\le1$. Use $Z$ as the pivot for constructing shifts. For any fixed $\epsilon>0$ there is a subtable $D\subset M$ of size at least $c_\delta n^2$, together with at most $C_{\delta,\epsilon}n$ systems of the following kind. Different systems reuse cells freely.

* In one system retain at least $|M|-\epsilon n^2$ original entries, giving $T_0$. Act at each $s\in Z$ by a permutation $\pi_s$ of the retained arms, consisting of five-cycles. All five shifts $T_{j,s}=M_s\pi_s^j$, $j\in\mathbb Z/5$, are partial Latin tables. The board of $A=T_1$ is contained in the original board. For $B=T_{-1}$, if the original table has **zero** nonloop crossings at $Z$, its board is disjoint from the original board. On the common domains
$$
          T_{0,s}=A_s B_s^{-1} A_s B_s^{-1} A_s
                        =A_s T_{2,s}^{-1} A_s .                   \tag{1}
$$
* The hereditary linear (H) estimate of [crossing integrals §4](crossing-integrals.md) holds on all four nonzero shifts and their union (on Latin sublists) at every orientation. The mixed estimate of §5 there holds at $Z$ for each two different shifts including zero. Constants depend only on $\delta,\epsilon$ and errors tend to zero uniformly in the system chosen.
* Assign **each** unordered pair of different entries of $D$ in one row to one system. The two entries are retained there. Use the partial map $X_A$ sending a retained arm $(x,y,s)$ to the retained original entry at the position of $A_s x$ in row $x$, when this exists. For the assigned pair $p=(x,y,s),q=(x,v,t)$ we have
$$
             X_A(p)=q \quad\Longleftrightarrow\quad
                    (v,s)\in\operatorname{proj}_{YZ}D,           \tag{2}
$$
and also the reverse equivalence with $p,q$ interchanged. The column version holds as well, using a possibly separate list of systems, with $Y_A^{-1}$ read from the same label at the same column. These maps are the good steps of [crossing audit §1](crossing-audit.md). No completion on the errors is used.

Writing $g_X(j),g_Y(j)$ for the numbers of transpositions on the **assigned pairs** in system $j$, the exact identities are
$$
    \sum_j g_X(j)=Q_X^\circ(D)/2,\qquad
    \sum_j g_Y(j)=Q_Y^\circ(D)/2 .                                \tag{3}
$$
Here $Q_i^\circ$ counts ordered successful pairs of distinct arms. When $Q_Z^\circ(M)=0$, all four-sets in $D$ use exactly seven vertices and their unordered count is the sum of both sides on the left of (3). Indeed a Pasch would be seen at $Z$, and the part of size three with its unique repeated vertex recovers the angle in a seven-point set. For either pivot at most $n^2$ directed steps can be tested by one system. Section 6 discusses the number of systems.

## 2. A dense core of arms with paths between any two endpoints

Use the occupied board $F$ of $M$ and the one-part partition proof of [crossing Hall §2](crossing-hall.md) with $S=F$, empty forbidden set, $h=\delta/2$, and a sufficiently small fixed $\tau>0$ in place of its displayed $\tau$. We recall what this gives. For a row class $U$ of size $r\gg_\delta n$ and a column set $V$ there are column means $P_y\ge h/2$ on $V$. Put $A_s=\{x\in U:M_s x\in V\}$, $d_s=|A_s|$, and
$$
                   J_s(x,u)=F(x,M_s u)\qquad(x,u\in A_s).
$$
Then
$$
 \sum_s d_s\ge hrn/2,\qquad
 \sum_s\max_{I,J\subseteq A_s}
     \left|\sum_{x\in I,u\in J}(J_s(x,u)-P_{M_s u})\right|
                                              \le 2\tau r^2 n .
$$
For the second inequality the fine cut error is used once per label, the coarse-to-fine absolute error at most $r$ times per column. All constants are chosen before the partition.

Set $\beta=h/4$, $\zeta=\beta^4/100$. Keep labels with $d_s\ge\beta r$ and individual maximum at most $\zeta d_s^2$. The loss in total size is at most $(\beta+2\tau/(\zeta\beta^2))rn$ since $d_s\le r$. Take $2\tau/(\zeta\beta^2)<\beta/2$. In each retained $A_s$ take $D_s$ to consist of those vertices with both in- and out-degree at least $\beta d_s$ within $A_s$, counting the loop for this definition only. At most $2\zeta d_s/\beta$ vertices fail, by applying the displayed cut bound to their rows or columns against the full other side. The original arms indexed by the $D_s$ form $D$ of the claimed size.

For any distinct $a,b\in D_s$, the number of injective paths
$$
                         b\to i\to j\to l\to a
$$
in $J_s$ is $\Omega_\delta(n^3)$. Indeed restrict $i$ to the outgoing set of $b$ and $l$ to the incoming set of $a$. Except for at most $2\zeta d_s/\beta^2$ middle vertices $j$, at least $\beta^2 d_s$ choices on each side meet the other two arc tests, by the cut bound on those sets. Repetitions cost $O(d_s^2)$. In particular an occupied arc $a\to b$ with these endpoints belongs to $\Omega_\delta(n^3)$ directed simple five-cycles. A single pinned arm $a\in D_s$ lies in $\Omega_\delta(n^4)$ such cycles, since at least $(\beta-2\zeta/\beta)d_s-1$ outgoing neighbours lie in $D_s$ and are distinct from $a$. Cycles may use auxiliary arms of $M$ outside $D$. This argument avoids imposing a common two-edge path on two exceptional endpoints.

## 3. Two cycles per query

For each row pair in §1 prescribe one five-cycle at $s$ through $p$ and a second at $t$ through $q$. If $D$ has the label $s$ at column $v$, prescribe the arc out of $p$ to that arm at $s$. This is an occupied arc since $q$ is present. If not, require the cycle to avoid the arm at column $v$ at $s$, if such an arm exists in $M$. Excluding it removes only $O(n^3)$ of the $\Omega_\delta(n^4)$ possibilities with one pin. Use the reverse prescription at $t$. At a column query prescribe instead the arc **into** the pinned arm from the requested row, with the same exclusion when unavailable. The path argument also gives the one-pin estimate in this reading by using the incoming neighbours.

Use capacities for all five shifts separately, each a copy of the $XY$ board. In a cycle at $s$ reserve all 25 positions with their shift roles, including the five arms. Each position is a cell $(x_i,M_s x_j)$ at relative shift $j-i$ in cyclic indexing. The two cycles in a query can be made disjoint in these capacities. The predetermined positions at each label are the pinned arms and, with two pins, the forward source and its reverse target in roles $1,-1$. Between labels the pinned arms are disjoint by Latinness. The two prescribed sources are distinct, and the two prescribed reverse targets lie in different columns for a row query or different rows for a column query. Thus there is no predetermined conflict.

Choose one cycle independently at each label uniformly under its prescription, conditioning the pair on having no capacity conflict. A position involving at least one free arm hits any fixed cell with probability $O_\delta(1/n)$ by fixing that arm and using §2. Hence the conditioning event has probability $1-O_\delta(1/n)$. Every particular cycle with one pin now has marginal probability $O_\delta(n^{-4})$ and with two pins $O_\delta(n^{-3})$. Sample these pairs independently over queries. Each system containing the two cycles will satisfy (2) for the corresponding pair.

## 4. Controlling all four nonidentity shifts

Fix a nonzero shift. A specified ordered five-tuple at a specified label can arise with a given one-pin placement from at most $O(n)$ requests, by choosing the other entry in the row or column. At a given two-pin placement the other entry is determined by the source position, using the original Latin table. Thus the sum of the probabilities for a fixed tuple over the requests is $O_\delta(n^{-3})$. Consequently the **total expected multiplicity** of any shifted triple over all the requests is $O_\delta(1)$, since two distinct arms are fixed and there are at most $5n^3$ remaining choices. Exactly the same argument works for each nonzero row rotation and its column conjugate. For an original arm, fixing one index and summing gives $O_\delta(n)$ instead.

In particular the expected load per capacity is $O_\delta(n)$, after summing the shifted triple estimate over labels. With probability tending to one the maximum actual load is at most $C_\delta n$ by the independent Bernoulli exponential estimate and a union bound (a request uses each capacity at most once). For any predeclared $\exp(o(n^2))$ nonnegative unit tests $f$ on triples the total score over all requests on each nonidentity map is simultaneously at most
$$
                          C_\delta\sum f +o(n^3).                 \tag{4}
$$
Indeed the per-request score is bounded by ten, there are $O(n^3)$ independent requests, and a fixed additive tolerance times $n^3$ has failure probability $\exp(-\Omega(n^3))$. Fix a realization satisfying both conclusions.

Schedule the requests in an arbitrary order, assigning a uniformly random available index from a list of $K n$ indices, rounding up. A conflict at any of the at most 50 capacities forbids reuse of an index. Also forbid any index already containing $\lfloor\gamma n^2\rfloor$ requests, for a small fixed $\gamma>0$. At most $50C_\delta n+O(n/\gamma)$ indices are forbidden. Choose $K$ so at least half the indices remain at every step. For each fixed index and test the conditional expected score at a request is then at most $2/(Kn)$ times its predetermined score. The sum of these conditional means is bounded by a fixed multiple of $n^2$. For clarity, if $0\le Z_i\le10$ is the random contribution and $b_i$ the deterministic upper bound on its conditional mean, iteration gives
$$
 \mathbb E\exp(\lambda\sum Z_i)\le
             \exp\left((e^{10\lambda}-1)\sum b_i/10\right)
                    \quad(\lambda>0).
$$
Choosing $\lambda$ small at fixed tolerance gives $\exp(-\Omega(n^2))$ tails above $\sum b_i$ plus that tolerance times $n^2$. From (4), for **every** index and every listed test, the resulting sparse density $\nu$ of each nonidentity map satisfies
$$
                      \mathbb E\nu f\le C'\mathbb E f+o(1)          \tag{5}
$$
for a fixed $C'$. The list can include all orientations of the shifted tables. These estimates concern the entire request schedule, even if a given index receives very few entries.

## 5. Filling the unused part of each system

Use a single background packing from [crossing groups](crossing-groups.md) with group $\mathbb Z/5$ and directions $1,2$, at loss at most $\epsilon n^2/2$, and the negative-hole requirement when $Q_Z^\circ(M)=0$. At an index discard any background orbit conflicting at any capacity with the requests of that index. At most $50\gamma n^2$ orbits are lost, costing at most $250\gamma n^2$ original entries. Take $250\gamma<\epsilon/2$. Add the requested cycles. All five shifts are Latin by capacity, and shift one is occupied throughout. At zero nonloop count the reverse shift is outside the original board on every new cycle too. Nothing requires shift two to be occupied on the planted cycles. Equation (1) follows from $\pi_s^5=1$.

The surviving background obeys (5) with another fixed constant because the tests are nonnegative and the original background has bounded comparison densities. Thus every full system obeys (5) for each shifted map, with one constant throughout. To see the asserted (H) bounds, in [crossing integrals §3](crossing-integrals.md) use the positive part of the maximum of the colour coordinates for the tests of (5). Allow a bounded comparison splitting with **sum at most** the constant instead of equality. Its support function at the vector $J$ is the constant times $(\max_c J_c)_+$. The gap is at most
$$
                \mathbb E(\nu-C)(\max_c J_c)_+
$$
when (5) has constant $C$. The empirical approximation and separation there apply unchanged, since taking positive parts is also Lipschitz. This proves the integral comparison in the direction needed for (H). Summing (5) over any bounded number of maps deals with their union. The proof of the mixed bound uses the two separate nonidentity rotations and requires only the prescribed-pivot matching property on those maps. All the lists are fixed before the choice in §4 and the background packing, and their sizes are $\exp(o(n^2))$.

The two query cycles remain present after filling, so the pinned tests are exact. In the case of a zero answer there is no chance for another orbit to supply the output at the same arm because the arm capacity is already occupied. This proves (2)–(3).

## 6. What remains

At any fixed positive density the number of systems for the prescription (2) has order $n$, up to constants. There are $\Omega_\delta(n^3)$ positive individual directions in $D$ by triangle removal on its three shadows. Indeed the original triples supply edge-disjoint triangles. Each other triangle determines the ordered row pair and one occupied cross, and conversely. Each system supplies at most $n^2$ positive row steps. The upper construction through §5 needs no removal input.

If $Q_Z^\circ(M)=0$ and $N(D)$ counts the actual four-sets, some index displays at least $N(D)/(C_{\delta,\epsilon}n)$ good transpositions. This gives another equivalent existence question for BES. Among tables with zero $Z$ count and fixed positive density, with a scheduled core of fixed positive density as above, must **some** system have a good transposition on an assigned row or column pair for all sufficiently large orders? A positive answer would rule out a dense free sequence by the construction. Conversely the BES assertion applied to the core gives the positive answer via (3). For this implication approximate counts with errors $o(n^3)$ on all the assignments, or even $o(n^2)$ per system, are insufficient. No positive lower bound for the left side of (3) is established here.
