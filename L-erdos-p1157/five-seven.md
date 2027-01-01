# Separating five and seven in the original entries

[PROOF, provisional hand proof] No layer substitution is used in this note. We use [eight count](eight-count.md) for a one-pair supply. The three-pair version uses the partite tetrahedron removal input of [five crosses §5](five-crosses.md). Finiteness of the two costs and their classification refer to [missing triples §1](missing-triples.md).

## 1. Statement

Let $T$ be a partial Latin table with parts of size at most $n$, at least $\delta n^2$ entries, and ordinary cube count $\mathcal N$ including repetitions. Set
$$
                  K=\mathcal N/n^4,\qquad \nu=K/n .
$$
We have $K\ge\delta^4$ by [eight fans §2](eight-fans.md). Suppose $K=o(n)$. Given any fixed $\epsilon>0$, there is a deletion of at most $\epsilon n^2$ entries leaving the following simultaneous conclusions.

* There are $\Omega_{\delta,\epsilon}(n/K)$ pairwise vertex-disjoint triples $q=(x,y,z)$ **missing already before deletion**, with any one prescribed pair, say $(y,z)$, still occupied in the shadow. The actual owners of these pairs may also be required disjoint across the list, including their third vertices and the $q$'s.
* For every listed target both the integral and the nonabelian costs are **exactly seven** in this one subtable. Each has $\Omega_\delta(n^2)$ injective seven-slot certificates in the subtable. Each certificate together with the actual owner of the prescribed pair can be required to give an injective split cube.
* If $K=o(\sqrt n)$ we can also require the maximum degree lost at **every** vertex to be at most $\epsilon n$.
* If $K=O(1)$ we can require **all three pairs** of every target to have surviving actual owners, and hence a loose triangle. Their six-point vertex sets are disjoint across the list. Constants here can depend on the bound for $K$. With $K=O(1)$ the three-pair conclusion also holds simultaneously with $\Omega(n^2)$ injective certificates for which **any** of the three owners completes the corresponding split cube.

In fact the first three conclusions apply to any list of missing targets carrying at least $\eta n^5$ injective punctured-cube diagrams with a fixed prescribed pair owner completing each to an injective split cube, with constants allowed to depend on $\eta$. We will give a more general statement allowing other owner tests. The proof with just one pair works whenever $\nu$ is below a sufficiently small constant depending on $\delta,\epsilon$. The $o(n)$ formulation ensures the list length tends to infinity.

This is a conclusion about original tables, including conditionally any hypothetical dense free sequence by [ordinary scarcity §1](ordinary-scarcity.md) with its cited inputs. Deletion preserves freeness. No existence of a fourth entry at the tips of a loose triangle is deduced.

## 2. Two punctured counts

Use the cubic graph on $0,\ldots,7$ with exclusive-or steps $1,2,4$ coloured $X,Y,Z$. Delete slot $0$, leaving the target $q$ on its three incident stubs. Let $G(q)$ count injective realizations of the other seven slots. Arbitrary restrictions are allowed. Each gives a group proof of $q$ of cost at most seven.

Write $W(q)$ for the number of ordered pairs of centres
$$
            (a,b,c),\ (d,e,f)\ \in T,\qquad
            (x,b,f),\ (d,y,c),\ (a,e,z)\ \in T .                    \tag{1}
$$
This is the punctured grid. Here allow repetitions. If $q$ is missing, every proof of integer cost five is of this form. In the $K_{3,3}$ drawing the two slots on the same side as the deleted one are the centres. Each of the other three joins a different coordinate from each centre. The pairing is a derangement of three axes, so ordering the two centres appropriately gives (1). If the centres agree on any one coordinate, two of the spokes are forced by pair uniqueness and the third gives $q\in T$. When the centres are disjoint, equality of a root with any coordinate of the two centres on its axis also forces them to meet by pair uniqueness. Consequently for missing $q$ the five entries are injective in all nine points.

For missing $q$ let $D_q$ consist of all first centres in (1). These avoid **all three** target vertices. Erasing $D_q$ kills every proof of cost five, while preserving all owners of target pairs. Some elementary moment bounds are
$$
 \sum_q G(q)^2\le n^3\mathcal N,\qquad
 \sum_q W(q)^2\le n\mathcal N,\qquad
 \sum_{q,a} W(q,a)^2\le\mathcal N .                                \tag{2}
$$
The last refinement fixes the first coordinate $a$ of the first centre. It works for all three coordinates by rotation.

For the first bound, take the three internal $X$-variables as a word. The opposite square on $YZ$ has a number $H_x(\mathrm{word})$ of completions with fourth output $x$, whose squared sum is $\mathcal N$. On the punctured side the three matchings of the word have to carry $y$ to $z$. For fixed $y,z$ at most $n^2$ words do this, by the two intermediate vertices. For a fixed word at most $n$ pairs $y,z$ work. Apply Cauchy and sum.

For the last bound, $a,z$ determine $e$. For fixed $a,x,y,e$ the count in (1) is the inner product on $(c,f)$ of
$$
        U_{a,x}(c,f)=\sum_b T(a,b,c)T(x,b,f),\qquad
        V_{y,e}(c,f)=\sum_d T(d,y,c)T(d,e,f).
$$
The two matrices indexed by $(a,x)$ or $(y,e)$ against $(c,f)$ have fourth Schatten powers $\mathcal N$, by expanding the two squares of their Gram matrices. This expansion is the ordinary eight-slot cube with axes permuted. Hence the squared Hilbert–Schmidt norm of $UV^\top$ is at most $\mathcal N$. Dropping the requirement of a defined $z$ gives the assertion as each $a,e$ determines at most one $z$. The middle assertion follows by Cauchy over $a$.

Two elementary marginal bounds will also be useful. For fixed $q$ the first centre determines the second, by following the three root matchings. A fixed actual first centre belongs to at most $n^2$ sets $D_q$, since the two centres determine $q$. Therefore
$$
 \sum_{q\notin T}|D_q|\le n^4,\qquad
 \sum_{q\notin T}d_{D_q}(v)\le n^3\quad\text{for every }v.            \tag{3}
$$

## 3. The conflict with the seven slots at the very same target

For $j=3,5,6,7$ let $L_j(q,E)$ count punctured cubes at $q$ with actual entry $E$ at slot $j$. Allow repetitions for upper bounds. We claim
$$
 \sum_q\sum_{E\in T} L_j(q,E)^2\le
 \begin{cases}
     n\mathcal N,&j=3,5,6,\\
     n^{7/2}\sqrt{\mathcal N},&j=7 .
 \end{cases}                                                       \tag{4}
$$
Here and below the outer $q$ ranges over the full Cartesian product, only $E$ has to be in $T$.

For $j=3$, write $E=(d,e,f)$. Slots $1,2$ give respectively the two $Z$-values from $(x,e)$ and $(d,y)$. The opposite face is now a square with these outputs and $z,f$. Given those four ordered outputs we have at most $n$ choices of $q,E$. Indeed $f$ is specified, choose $E$ in its matching, and recover $x,y$. The ordinary cube identity proves the first bound, with two other choices by rotation.

For $j=7$ only a six-cycle remains. In cyclic order the six prescribed stubs alternate between coordinates of $q$ and of $E$. Fix $E$. On a doubled axis use ordered pairs, allowing equality. At each slot the matching on the other two axes transports the two copies with the **same** prescribed stub. For stubs from $E$ this is a contraction. Summing a stub from $q$ gives, up to orientation, the matrix
$$
              A_{(b,b'),(c,c')}=\sum_a T(a,b,c)T(a,b',c').
$$
It is zero-one, with squared Hilbert–Schmidt norm at most $n^3$ and fourth Schatten power $\mathcal N$. The doubled cycle sum over $q$ is the trace around the six matrices. Grouping each contraction with a neighbour, bound the trace by the product of the Schatten norms of orders $2,4,4$. This follows also by Cauchy against the product of the last two matrices and Cauchy on their Gram matrices. Thus the bound at one $E$ is $n^{3/2}\sqrt{\mathcal N}$. There are at most $n^2$ choices for $E$. This proves (4).

When removing $D_q$ at a missing $q$, none of the three slots $1,2,4$ can be affected, since they contain roots. By (3), (4) and Cauchy the total loss over all these separate experiments is at most
$$
       \sum_{q\notin T}\sum_{E\in D_q}\sum_{j=3,5,6,7} L_j(q,E)
                 \ \le\ (3\sqrt\nu+\nu^{1/4})n^5 .                \tag{5}
$$
The exponent $1/4$ comes from the antipodal slot. In particular independence of the two proofs at the same target is not required.

## 4. A single deletion for many distinct targets

Allow any supply of at least $\eta n^5$ diagrams counted by $G$ at missing targets. At each target we may protect a specified subset of the three pair owners already present in $T$, including all of them. First remove the diagrams lost to the target's own $D_q$, using (5). Then discard targets whose remaining count is below $\eta n^2/8$ or whose original count exceeds $8Kn^2/\eta$. By (2) this last loss is at most $\eta n^5/8$. Thus at least $\eta n^5/2$ remain for large $n$. Sample a target with probability proportional to the remaining counts. Its point masses are at most $C_\eta K/n^3$.

Draw $m=\lfloor\kappa n/K\rfloor$ independent samples, with $\kappa$ sufficiently small in terms of $\eta,\epsilon$. A fixed entry is erased by one sample with probability at most $C_\eta K/n$, by (3) and its proof. The expected total size of the union erased is at most $C_\eta\kappa n^2$. A fixed vertex occurs among the three roots and their owners at at most $6n^2$ possible targets, by the matching property. Thus for each sample the chance its vertices meet those of another sample is $O_\eta(\kappa)$. Given the target of one sample, the probability of losing any protected owner to other deletions is $O_\eta(\kappa)$. The expected fraction of its remaining diagrams lost to other deletions is also $O_\eta(\kappa)$, by the seven entry tests. By Markov the chance of losing half is $O_\eta(\kappa)$.

Choose $\kappa$ so the expected sum of the fraction of bad samples and the total size of the deletions divided by $\epsilon n^2$ is below $1/4$. Some realization keeps at least half the samples with none of the failures and within the budget. Retain the deletions only for these samples. Each surviving target has group cost at most seven. Its integral cost is odd by summing on any one axis, it was missing, and all five-slot certificates have been destroyed. The lower bounds of missing triples §1 give both costs exactly seven.

For the supply with one prescribed pair, take the injective split cubes of [eight count §1](eight-count.md) at the opposite axis. Drop one of the two endpoint slots. The dropped slot is uniquely recovered by the prescribed pair. The resulting target was missing by pair uniqueness and distinct endpoints. Thus one may take $\eta=\delta^8/2$ for large $n$. This proves the basic assertion.

## 5. Maximum lost degree

Suppose $K=o(\sqrt n)$. The sampling law of §4 and the last bound of (2) imply
$$
        \mathbb E\sum_v \big(d_{D_q}(v)/n\big)^2
                              \le 3 C_\eta K^2/n=o(1).
$$
Before the independent sampling condition the law on maximum normalized degree at most $1/t_0$, where $t_0\to\infty$ sufficiently slowly. This costs $o(1)$ in probability. All upper bounds of §4 still hold with twice the constants. We give the alteration to avoid any logarithmic loss in the assumption.

At each vertex divide positive normalized contributions $l_v(q)=d_{D_q}(v)/n$ into bands $1/(2t)< l_v(q)\le1/t$ for $t=t_0,2t_0,4t_0,\ldots$. Let $B_{v,t}$ be their sum over samples and $\mu_{v,t}$ its expectation. By (3), $\sum_t\mu_{v,t}\le 2C_\eta\kappa$. Mark a band at a vertex if $B_{v,t}>2\mu_{v,t}+1/\sqrt t$. Discard every sample contributing to a marked band anywhere. The remaining maximum degree divided by $n$ is at most $4C_\eta\kappa+\sum_t t^{-1/2}\le\epsilon$ for large $n$ and small enough $\kappa$.

For one fixed sample, conditional on its target, at any vertex and band where it contributes the probability of marking is at most $\exp(1-\sqrt t)$. Indeed multiply the other summands by $t$ so they lie in $[0,1]$. Their exponential moment at one is bounded by $\exp((\mathrm e-1)t\mu_{v,t})$, whereas marking requires a sum exceeding $2t\mu_{v,t}+\sqrt t-1$. The expected number of vertices where this sample contributes in band $t$ is at most $4t^2\mathbb E\sum_v l_v(q)^2\le 4t^2$ for large $n$, by the second moment above, also after conditioning. The sum of $4t^2\exp(1-\sqrt t)$ over the dyadic bands is $o(1)$. Thus this alteration discards an expected $o(1)$ fraction of the samples and fits the argument of §4. Using the first moment here instead would leave a spurious factor $K$.

## 6. Prescribing all three shadow pairs

Here is the extra supply argument. Write a page in the form
$$
     (s,p,w),\quad (a,p,t),\quad (b,l,t),\quad (c,l,w).              \tag{6}
$$
Call $(s,a,b,c)$ its output word and let $H_s(a,b,c)$ count the pages on this word. Suppose a family of $\alpha n^4$ or more pages has **bounded multiplicity** $L$ in each word, where $\alpha>0,L<\infty$ are fixed. It is enough to take a subfamily with this property. If $K\le K_0$ it exists, since the total is at least $\delta^4 n^4$ by shadow rectangles and the sum of squares is $\mathcal N$. Discard words of multiplicity larger than $2K_0/\delta^4$.

For each $b$ separately use the four free variables $(s,a,c,t')$. Write $l'$ for the partner of $t'$ under $b$, and let $p',w'$ be determined by $(a,p',t')$ and $(c,l',w')$. Impose the following projections, each asking for membership in the indicated projection of the retained pages at $b$.

| Face | Consequence |
|---|---|
| $s,a,c$ | A full page (6) on this word is available |
| $a,c,t'$ | $l',p',w'$ are defined and $(p',w')$ is occupied |
| $s,a,t'$ | $(s,p')$ is occupied |
| $s,c,t'$ | $(s,w')$ is occupied |

Every retained page with $t'=t$ supplies a diagonal tetrahedron. Each face other than the first is used by at most one such page, since the two known successive matches and pair uniqueness recover the missing output. Each first face is used at most $L$ times. At least $\alpha n/2$ choices of $b$ therefore have at least $\alpha n^3/2$ diagonal tetrahedra with face loads at most $L$. By the fixed partite tetrahedron removal statement used in [five crosses §5](five-crosses.md), the total number of passing tuples including $b$ is $\Omega_{\alpha,L}(n^5)$. This uses removal on the four ordinary variables, with no density premise on a new Latin relation.

Choose one page of the first face. Together with the three primed entries this is a punctured cube at $(s,p',w')$ with all pairs occupied. The data of the diagram with its slot ordering recover the tuple, so there is no multiplicity loss. Targets actually present give at most $\mathcal N$ choices by restoring the slot. For a missing target restore any one owner, splitting the remaining axis at the puncture. A noninjective result costs $O(n^4)$ choices in that orientation by [eight count §3](eight-count.md), since the ends differ. After the three exclusions all three owners can be used, one at a time, and their additional tip names are on different axes. This proves the claimed supply for §4. In particular the three-pair assertion only needs $K=o(n)$ and a **positive mass of bounded-load pages**, with the additional maximum-degree assertion under the separate condition of §5.

A hereditary version follows from the same argument. With at most $L$ retained pages per word, all but $o(n^4)$ pages admit $\Omega(n)$ alternative $t'$ in the following quantified sense. For each $\beta>0$ the lower coefficient can be chosen in terms of $\beta,L$ outside at most $\beta n^4$ exceptions. Otherwise start the face argument with those exceptions, whose first-face words have too few alternatives even in the original family. One can first subtract the $o(n^5)$ degeneracies and charge them to at most $L$ pages per word.

## 7. A boundary of the argument

The single-target conflict bound (5) depends on the physical arrangement, even when the total estimates in (2) look adequate. The upper thresholds $o(n)$ and $o(\sqrt n)$ on $K$ enter different steps. Section 6 can fail to supply its bounded multiplicity assumption when $K$ grows, and the proof gives no polynomial dependence in the removal input. A loose triangle with all three pair owners surviving is consistent with the absence of all four-sets on seven points. The missing information is whether at least one pair of its **tips** is occupied. No conclusion to that effect follows from the word length alone.
