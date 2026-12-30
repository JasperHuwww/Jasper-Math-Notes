# A finite graph test for the adjacent comparison

[PROOF, provisional hand proof] For observations taking finitely many values, the adjacent comparison of [adjacent transfer](adjacent-transfer.md) can be tested by one mark and one partial signing of cells. For general tight fields, the exact version uses odd walks with a budget for changing the observations between moves. Both endpoints must be in the mark. The walk need not be closed. The tests also make sense for arbitrary partial Latin tables.

## 1. The graph

Use a partial Latin table on three sets of order $n$, padding with unused vertices. Let $\Omega$ be the full row-column board with its uniform probability. For $E$ a subset of the filled cells, take a label and two ordered rows, with full denominator $n^3$. If the two corresponding cells $A=(x,y)$ and $B=(x',y')$ both exist and are in $E$, put a move from
$$
                       D=(x,y')\quad\text{to}\quad D'=(x',y).
$$
Allow loops and do not require these crosses to be filled. This defines a symmetric nonnegative matrix $T_E$ with row sums at most one by putting weight $1/n$ on each move. In fact given $D$ and the label there is at most one move. For the group convention $xy^{-1}$ the proposed move from $(x,v)$ with parameter $g$ goes to $(xg,vg^{-1})$. It is accepted for $(x,vg^{-1}),(xg,v)\in E$.

Define
$$
 \begin{split}
 \beta(E)&=\min_{S:\Omega\to\{0,1,-1\},\ S|_E=1}
       \mathbb E_{D}\sum_{D'} T_E(D,D')1_{S(D)+S(D')\ne0},\\
 w_j(E)&=\langle 1_E,T_E^j 1_E\rangle.
 \end{split}                                                     \tag{1}
$$
In a fixed board, $\beta(E)=0$ exactly when there is no odd walk with both endpoints in $E$. In a component meeting $E$, colour by the parity of a path from any marked vertex. Two choices giving different parity would give a forbidden walk by reversal and concatenation. Set $S=0$ on components missing $E$. The converse follows by sign alternation.

## 2. Robust equivalence

For every odd $j$, $w_j(E)\le j\beta(E)$, by the union bound on a bad move and the two substochastic bounds. Conversely for $b=\beta(E)>0$ set $a=b/16$ and $J=\lceil 8/b\rceil$. Then
$$
      \max_{j\le J,\ j\ {\rm odd}} w_j(E)
                          \ \ge\ 2a^{J+1}/(J+1).                 \tag{2}
$$

Use the double cover $\Omega\times\{+,-\}$ with uniform probability $\mu$, every transition of $\widetilde T$ changing layer with the same weight $T_E$. Put $A_+=E\times\{+\}$ and $A_-=E\times\{-\}$. Every set $U$ containing $A_+$ and avoiding $A_-$ has
$$
                      \langle 1_U,\widetilde T1_{U^c}\rangle
                                   \ge b/4 .
$$
Indeed use $S(z)=1_U(z,+)-1_U(z,-)$. For a bad move one of its two lifts has different endpoint indicators. The two orientations cost equal mass by symmetry and the two layers have probability $1/2$ each.

Let $U_i$ be the set where $\sum_{t=0}^i\widetilde T^t1_{A_+}\ge a^i$. These are increasing and contain $A_+$. If $\mu(U_i\cap A_-)<a$, the outgoing flow from $U_i$ is at least $b/4-a$ by applying the cut to $U_i\setminus A_-$. At any vertex outside $U_{i+1}$ we have $\widetilde T1_{U_i}<a$, so by symmetry the flow to that exterior costs at most $a$. Hence $\mu(U_{i+1}\setminus U_i)\ge b/8$. This cannot continue through $J$ increments since $\mu(U_0)>0$. For a successful $i$, integrating the sum over $A_-$ gives at least $a^{i+1}$. Each odd summand contributes $w_t(E)/2$ and the even ones vanish, proving (2).

One may also force positivity of $\beta$ by a different sampling law. It suffices to obtain positive mass of marked-to-marked odd walks of bounded length, with each individual edge law dominated by a fixed multiple of the move law. Indeed the sign argument needs only one bad edge. In particular no joint independence of the steps is required in such a construction.

## 3. Finite observations

For partial Latin tables define the identity version of (L) by evaluating
$$
       P(a(A),b(B),d(D))+R(a(A),b(B),d'(D'))
$$
on the ordered squares, omitting unavailable matched cells but allowing any crosses. Keep full denominators. The four fields, with the tightness and continuity assumptions in [adjacent transfer §1](adjacent-transfer.md), live on the whole board. Ask that vanishing absolute mean imply vanishing absolute mean when all four arguments are evaluated at a single uniform filled position, again with full denominator $n^2$. On groups this suffices for the full step comparison by right translation of the fields.

The restriction of this property to fixed finite alphabets is equivalent to the following requirement for every fixed $\delta>0$.
$$
            |E|\ge\delta n^2\quad\Longrightarrow\quad
                      \beta(E)\ge b(\delta)>0 .                 \tag{3}
$$
By §2 it is also equivalent to a lower bound for some $w_j(E)$ with $j$ odd and bounded in terms of $\delta$. For necessity take the two matched tests to be $1_E$ and the two cross readings to be $S$. Use the sum $1_E(A)1_E(B)(S(D)+S(D'))$ on these finite alphabets. If (3) fails its absolute mean vanishes while the identity mean is at least $2\delta$.

Conversely in a violating sequence with fixed finite alphabets there is a positive-density set $E$ on which the matched readings are constant and the identity sum has a fixed nonzero value $h$. Freeze the matched readings there and let $H(D)$ be the sum of the two frozen functions at the same cross $D$. Reading both orders of the same matched pair gives $H(D)+H(D')=0$ on all but a vanishing mass of accepted moves. Indeed the range is fixed and finite. Take $S(D)=\operatorname{sign}(h H(D))$, including zero. This contradicts (3).

If the odd walk length in §2 can be bounded independently of $\delta$, the same argument with sufficiently small bins and the triangle inequality gives full (L). A length depending on $\delta$ creates a potential dependence on the bin diameter. We give an exact formulation that handles that issue.

## 4. A budget for changes of the matched readings

Fix a compact metric space $(C,d)$, a marking $E$ as before and any assignment $q:E\to C$. Use the sum metric on $C^2$. A move with matched ends $A,B$ as in §1 carries the state
$$
          (D,\ (q(A),q(B)))\quad\longleftrightarrow\quad
          (D',\ (q(B),q(A))) .                                  \tag{4}
$$
This has zero cost. At a fixed vertex $D$ one may change the state in $C^2$ for the distance between old and new states. Start at $(D_0,(q(D_0),q(D_0)))$ with $D_0\in E$. End in the corresponding diagonal state at some $D_j\in E$. The total cost is the sum of the changes, including at the first and last vertices. The length counts only moves. The swap in (4) matters.

**Budget criterion.** The full identity version of (L) is equivalent to the following requirement. For every $C$, every $\delta,\rho>0$, there are $J<\infty$ and $\eta>0$ such that, for every $E$ of density at least $\delta$ and every $q$, even after suppressing at most $\eta$ mass of directed moves, there exists a walk as above of odd length at most $J$ and cost less than $\rho$. Suppressions are symmetric and use the full $n^3$ denominator. It suffices to test each fixed compact space, with constants allowed to depend on that space.

First assume the criterion. In a violation of the identity comparison choose a mark $E$ of positive density on which the identity values have one sign and magnitude at least $\alpha>0$. By tightness one may restrict its matched readings $q=(a,b)$ to a common compact set losing at most half the density. Write
$$
       H_D(u,v)=P(a_u,b_v,d(D))+R(a_v,b_u,d'(D)),
$$
where $u=(a_u,b_u), v=(a_v,b_v)$. Use a compatible metric on the compact set under which all these $H_D$ are uniformly Lipschitz with constant one in the sum metric. For example add to the original distance between $u,u'$ the suprema of the changes of each term in each argument slot containing that reading, over all admissible values of the other arguments. These pseudometrics are uniformly small at small original distance by uniform continuity.

The error $|H_D(q(A),q(B))+H_{D'}(q(B),q(A))|$ is bounded by the sum of the original absolute errors for the two orders. Apply the criterion at $\rho=\alpha$ and discard moves of this new error above $\alpha/(2J)$, losing $o(1)$ mass. On the resulting odd walk the sum of the two endpoint values has magnitude at most the total variation cost plus the sum of move errors, by alternating signs. This is less than $2\alpha$, a contradiction.

For the converse suppose there is a failure at fixed $C,\delta,\rho$, with lengths $J\to\infty$ and suppressed masses tending to zero. Double the states using two layers as in §2. Keep the cost of state changes. A nonsuppressed move costs $\rho/J$ and changes layer. Measure distance from the set of all marked initial states in the positive layer, taking the infimum and clipping at $\rho$, including for inaccessible states. Write $d_+,d_-$ for these two distances at the same board vertex and same state. At a marked diagonal state $d_+=0$ and $d_-=\rho$ by the failure assumption. Thus
$$
             H_D(u,v)=(d_--d_+)(D,u,v)
$$
is $2$-Lipschitz in the state, bounded by $\rho$, and has sum with its transported partner at most $2\rho/J$ in absolute value on every retained move. This last assertion uses reversibility, including the swap in (4).

Take matched fields $(1_E,q)$, using any fixed default reading off $E$. Use $H_D$ itself as cross field, with the uniform metric. The closed ball of such bounded Lipschitz functions is compact by finite nets on $C^2$ and completeness. The two fixed tests are evaluation at $(u,v)$ and at $(v,u)$ respectively, multiplied by both membership bits. They are uniformly continuous on these compact domains. One common compact field space can be used by disjoint union. The comparison error tends to zero, while the identity sum equals $2\rho$ on $E$. This proves the equivalence.

The same argument permits one to restrict to assignments taking finitely many values **after** $J$ has been fixed. For example moving every value of $q$ by at most $\epsilon$ changes the minimum cost of a prescribed $j$-move walk by at most $4(j+1)\epsilon$. This observation does not require the length bound for a single fixed finite alphabet to be uniform in the size of that alphabet.

## 5. Half-density marks on a partial table

There is also a direct application of §2 on a single board. Suppose a partial mark $E$ of density $1/2+o(1)$ has $o(n^3)$ matched squares in the given direction. The half-cap result [half cap §1](half-cap.md) gives cut discrepancy $o(1)$ from density $1/2$ on the whole board. Thus
$$
                        \beta(E)=o(1).
$$
Indeed use $S=2\,1_E-1$. Given each label take the rectangle of its occupied rows and columns. The cross sign sum over the moves averages to $o(1)$ by the cut, since at a fixed label each cross runs over this rectangle once. The double-positive mass is negligible by assumption. Hence the double-negative mass is negligible as well. This works without a group, an ambient completion, or an assumption at the other two pivots. A positive uniform lower bound for one of the bounded odd walk masses in this regime would rule out such a sequence. At densities below half the argument does not assign signs on the unmarked cells in this way.
