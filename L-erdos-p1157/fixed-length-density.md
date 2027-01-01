# A constant length for three owners at arbitrary positive density

[PROOF, provisional hand proof] This uses only density and a height
gap on one page matrix. There is no hypothesis on actual four-sets
or on shadow cuts. The length here is independent of the page norm.
The multiplicity bound deteriorates much faster with that norm than
in [owner words](owner-words.md) or
[matching partitions](ramsey/matching-partitions.md).

## 1. Statement

Let $E$ be any mark of at least $\delta n^2$ entries in an order-$n$
partial Latin table $T$. Take $A=A_X(E)$ as in
[negative capacity §1](negative-capacity.md). Fix $j=1$ or $2$ and set
$$
     B=A^j,\quad R=\max(2,\operatorname{tr} B),\quad b=8j+1.
$$
Assume
$$
                        \log^* n-\log^* R\longrightarrow\infty .    \tag{1}
$$
This suffices at length nine on the ordinary cube scale, or at length
seventeen on the squared Frobenius scale of a single page matrix.
There is an increasing function $M_\delta(R)$ with
$\log^* M_\delta(R)\le\log^*R+O_\delta(1)$ such that there are at
least $n^3/M_\delta(R)$ different targets $(s,y,z)$ originally missing
even in $T$, each with all three owners
$$
                 (x,y,z),\quad(s,p,z),\quad(s,y,u) \in E            \tag{2}
$$
and at least $n^{(b-3)/2}/M_\delta(R)$ injective ordered proofs in
$E$ at word cost at most $b$. Each proof uses (2)'s first entry
and $j$ consecutive comparisons by split cubes on $X$. All other
vertices of the comparisons are distinct and avoid all outside
letters of (2). In particular $M_\delta(R)=n^{o(1)}$ under (1).
The assertions remain true for all marks of the given density if
$R$ is taken in $T$, by entrywise domination.

A single deletion of at most $\epsilon n^2$ entries of $T$ achieves
the same bounds, allowing $M$ to depend on $\epsilon$, with both
minimum integral and minimum word costs equal to $b$ in the remaining
table. The surviving upper proofs still use only $E$. There is a
family of at least $n/M$ such targets with mutually disjoint sets of
six owner vertices. Both lengths can be protected simultaneously
when (1) holds for each. Section 5 adds length seven under a separate
condition.

## 2. A mass estimate before testing the symbol

Write $F,G$ for the $XY,XZ$ shadows of $E$. Factor $B=\sum_k w_k p_k
p_k^\top$ with nonnegative weights and probability vectors as in
[fixed-length replacements §2](fixed-length-replacements.md).
Set $a=B\mathbf1$, $d_x=\deg_E(x)/n$. Then
$$
  n^{-1}\sum_x a_x d_x\ge c,\qquad c=(\delta/2)^{17}.
$$
Indeed on $W=\{x:d_x\ge\delta/2\}$ there is density $\ge\delta/2$
in full units. The rectangle bound there gives
$\mathbf1_W^\top B\mathbf1_W/n\ge(\delta/2)^{8j}$.

For any row partition into $m$ classes independently split each
probability law into its conditional laws. More precisely, for each
$I$ with $p_k(I)\ge\tau/m$ replace the summand by a contribution
$$
       w_k p_k(I)\,p_{k\mid I}p_{k\mid I}^{\top},
                       \qquad \tau=c^2/8.
$$
Let $P$ be the sum of these contributions. Without the cutoff the
new row sums would be $a$. The loss in total mass is at most $\tau n$.
The uncut mass tested with $F(x,y)F(s,y)$, averaged over $y$ and
divided by $n$, is at least $c^2$ by Jensen on the conditional laws
and $y$, since $\sum w_k\le n$. Hence
$$
 \frac1{n^2}\sum_{(x,y,z)\in E,s}P(x,s)F(s,y)\ge c^2-\tau,\quad
 0\le P\le(m/\tau)B,\quad \|P\|_*=\operatorname{tr}P\le mR/\tau.     \tag{3}
$$
These are entrywise bounds. Both sums of $P$ are at most one.

## 3. Inserting the symbol

Use the coarse and fine partitions of
[fixed-length replacements §4](fixed-length-replacements.md) for
$G$ alone with $S=mR/\tau$ and $\gamma=c^4/128$. Perform (3) on
the coarse partition. As in that note, within each $y$ the map
$x\mapsto z$ on actual entries is injective. Testing the error
$G-G_1$ against $P(x,s)F(s,y)$ costs at most $\gamma$ in (3)
by trace duality. Changing $G_1$ to $G_0$ costs at most another
$\gamma$ since at fixed $s,z$ every $x$ gives at most one $y$.
On the support $G_0(s,z)=G_0(x,z)$, and fewer than $c^2 n^2/4$
entries have this value below $c^2/4$. Thus
$$
 \frac1{n^2}\sum_{(x,y,z)\in E,s}P(x,s)F(s,y)G(s,z)
       \ge(c^2/4)(c^2-\tau-c^2/4)-2\gamma\ge c^4/8 .
$$
By (3) the same sum with $B$ has lower bound
$\tau c^4/(8m)\ge1/M_0(R)$, where
$\log^*M_0\le\log^* R+O_\delta(1)$ by the class growth estimate.
Under (1) every such bound is $n^{o(1)}$. Indeed any fixed positive
power of $n$ differs from $n$ by bounded iterated logarithm.
This is the only scale restriction needed to make the lower bound
dominate the following losses.

## 4. Injectivity and the number of targets

Write $K=\operatorname{tr}A$. We have $K/n\le\sqrt{R/n}$ in either
case by Cauchy and $A$ a contraction. Use units $n^{4j+2}$ for
diagrams. A comparison from $x$ to $s$ has $n^4 A(x,s)$ ordered
realizations with repetitions. Therefore the sum with $B$ counts
the indicated diagrams in these units. The two other owners are
determined if present.

A single comparison with equal endpoints or a repeated vertex
costs at most $(K+14)n^4$ choices by [eight count §3](eight-count.md).
There are at most $n^4$ choices for a further comparison starting
at a given vertex and at most $n$ choices of the base entry.
For two successive comparisons their two outer endpoints agree
on $n^8\operatorname{tr}A^2$ choices before the base. Every other
collision across the comparisons away from the common middle
letter has an internal vertex on at least one side. At a fixed
endpoint a prescribed internal vertex costs at most $n^3$ choices.
To see this, choose the entry at the endpoint in at most $n$ ways,
then the opposite row and column of its $YZ$ rectangle, then the
starting column of the other rectangle. Fixing an internal $Y,Z$
vertex in the first rectangle saves a choice, and in the second
rectangle fixes its starting column by path injectivity. Fixing
an internal $X$ letter prescribes an output at one of the three
other cells of the first rectangle. This saves one choice even
at the opposite corner by Latin uniqueness. This proves an
$O(1/n)$ loss for these collisions by freezing the other comparison.

Finally vary the base through $x$ with comparisons fixed. Avoiding
their bounded internal lists with $y,z,p,u$ loses $O(1)$ choices
by pair uniqueness at $x,s$. When $x\ne s$, (2) forces $y\ne p$,
$z\ne u$, and $syz$ is missing in $T$ by the actual owner $xyz$.
The total normalized loss is $O(\sqrt{R/n})=o(1/M_0)$.

Each target determines all its owners. Its unnormalized count in
the above units is bounded by $B(x,s)/n^2$, hence the squared sum
of its normalized diagram masses over targets is at most
$\operatorname{tr} B^2/n^3\le R/n^3$. Discard targets with fewer
than $n^{4j-1}/(4M_0)$ diagrams. This loses at most $1/(4M_0)$.
Cauchy gives $\gg n^3/(R M_0^2)$ remaining targets. Also each of
the six letters of (2) has marginal at most $1/n$ in diagram units.
For $x,s$ use the two matrix sums, for the other four letters use
the last base choice. Greedy selection gives $\gg n/M_0$ disjoint
owner sets. Enlarging $M$ by fixed products and powers suffices.

## 5. Exact costs and simultaneous lengths

Make one abstract pattern from the three owners and
$j$ comparisons (one or two), with
their slots prescribed in order. In an integral proof of the target
the private tips $p,u$ force the last two owner coefficients to be
zero. Then the first owner must have coefficient one. Every comparison
has the connected bipartite graph of a cube minus an edge, so all
its coefficients alternate with a single amplitude. The requirement
at $x$ and at each middle letter forces unit magnitude in every
comparison. This gives minimum integral cost $b$, also attained by
the word proof.

For length seven use instead the punctured cube and its three owners.
Each owner has a private tip, forcing coefficient zero. The remaining
connected bipartite graph of seven slots has unit alternating
coefficients by any one target coordinate. The supply is provided
by [seven-slot transfer §6](seven-slot-transfer.md) when
$\log(2+K)=o(\log^* n)$, or more generally when the bound $M$ in
that note is $n^{o(1)}$ and $K=n^{o(1)}$. Restoring each owner
separately as an injective split ensures all three private tips avoid
the proof, since they are on different axes. In units $n^5$ each
of these six letters has marginal at most $1/n$ by restoring its
own split, fixing a split endpoint, and using the $n^4$ bound.
Every proof vertex has the same marginal bound by the choice of
free coordinates of a split cube in §4. For length seven the
squared sum and the threshold argument use $K/n^3$ and $n^2/(4M)$
respectively as in seven-slot transfer.

Use [letter exact §3](letter-exact.md) with disjoint name alphabets
for any of the chosen lengths, mapping blanks and all other alphabets
to identity for the lower bound within one pattern. This gives
one deletion, of at most $\epsilon n^2$ entries, preserving a fixed
positive fraction of the eligible diagram mass for **each** pattern.
Indeed each injective diagram has a fixed positive probability of
receiving its prescribed labels. The variance in normalized mass
is $O(1/n)$ because disjoint diagrams are independent and every
slot vertex has marginal at most $1/n$ as above. The means are
$n^{-o(1)}$, so the simultaneous assertion follows by Chebyshev.
Apply the discarding and Cauchy argument **after** the labelling,
with constants adjusted. The patterns can use different marks in
the same $T$. When length seven is used take the maximum of the
separate loss bounds for simultaneous counts, retaining that note's
height dependence for seven.

No statement here implies that any of the three tip pairs belongs
to the shadow. The issue is precisely whether a fourth actual
entry can be found.

[DATA] [Rational incidence checks](code/check_codex_fixed_lengths.py)
give the unique coefficient vectors with absolute sums $7,9,17$
on the respective named patterns (15, 17, 29 vertices). There are
560 matrix checks of (3) and the target moment bound, with 25,355
supported missing records before any injectivity restriction. The
cyclic examples alone give no missing records, so the script also
uses partial tables built by greedy packing. These checks do not
formalize the word proofs or the asymptotic bounds.
