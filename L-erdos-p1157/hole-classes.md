# Equality at fixed density forces an integer alphabet

[PROOF, provisional hand proof] This completes [the exact sign envelope](exact-half-signs.md). Use its notation. Throughout $0<\delta\le\delta_0$ is fixed, decreasing the absolute $\delta_0$ there as necessary. Write
$$
      v=\delta/\rho,\quad L=1/v,\quad
      \beta=\begin{cases}
         1/2 &\text{in the subcubic regime},\\
         1 &\text{with no bound on four-entry counts}.
      \end{cases}
      \qquad d=\beta(1-v).
$$
A hole in the following **limiting kernel** is a missing rectangle. In the subcubic case the permitted rectangles have cut density $1/2$ and themselves contain many individual missing pairs.

## 1. A three-part saturation lemma

Use three probability spaces, with kernels $f,g,h$ on $XY,YZ,ZX$ in $[0,1]$. Suppose that each one-sided degree tends in $L^1$ to the same fixed $v>0$ and $\int fgh\to v^2$. Then $1/v$ is an integer. In each part there is a partition into $1/v$ cells of measure $v+o(1)$ such that each kernel differs by $o(1)$ in $L^1$ from equality of cell names. This applies to sequences of atomic spaces too.

First $\int fg(1-h)=o(1)$ and cyclically by the degrees. The kernels can be rounded to indicators. Indeed
$$
  \int f(1-f)h\le\int f h(1-g)+\int (1-f)gh=o(1).
$$
Integrating $h$ at fixed $x$ gives $v\int f(1-f)=o(1)$ up to $o(1)$. Now use threshold $1/2$ and rotate. All three conditions persist.

For a typical $x$ its neighborhoods $Y_1,Z_1$ have masses $v+o(1)$ and only $o(1)$ missing $g$-edges between them. The degree hypotheses give $o(1)$ leakage from either neighborhood to the opposite complement. Choose $y\in Y_1$ having neighborhood $X_1$ of measure $v+o(1)$ and $Z$-neighborhood differing from $Z_1$ by $o(1)$. Also require that its two neighborhoods have only $o(1)$ missing $h$-edges between them. Such a choice follows by the integrated losses since $v$ is fixed. Now $X_1,Z_1$ are almost complete with $o(1)$ leakage. The same holds for $X_1,Y_1$ by integrating $gh(1-f)$ on $X_1\times Y_1\times Z_1$, using the two almost complete pairs.

Remove the three cells. In the original measures on the remainders the degree conditions persist with the same $v$, and the nonnegative open-triangle losses are still $o(1)$. One can repeat whenever the remaining limiting measure is positive. A remainder strictly between zero and $v$ contradicts the degrees. This proves integrality and the claimed partitions, assigning any final $o(1)$ remainders arbitrarily.

## 2. Necessity and strictness

In the finite laws of [exact signs (9)](exact-half-signs.md), consider each triple of labels $i+j+k=0$ separately. Condition the independent vertex measures on the three labels. The kernels are now $f=W_{XY}/\rho$, $g=W_{YZ}/\rho$, $h=W_{ZX}/\rho$. The vanishing $H_*$ and uniform limiting label laws give all six degrees tending to $v$ in $L^1$. Each triple therefore contributes at most $(1/64+o(1))\rho^3 v^2$ to $J_c$. There are sixteen triples and $J_c\to\rho\delta^2/4$, so each attains the upper bound in the limit. The lemma gives $L\in\mathbb N$. This proves a strict positive gap for each fixed nonintegral $L$ even in the finite laws. Otherwise one could apply this reasoning to a sequence approaching the proposed lower bound. Compression transfers that gap to both physical problems.

The resulting data for integer $L$ have the following finite description. Use the first index $i,j,k$ in $V=\mathbb F_2^2$ as before.

* Each class has measure $1/4$. Each vertex has **four** readings, one in an $L$-letter alphabet for each compatible triple containing its class. Within its class, each reading is uniform. Their joint distribution may depend on the class.
* For every pair of classes there is a unique compatible completion. In the pair kernel, the forbidden pairs are precisely equality of the two readings for that completion. The allowed indicator is denoted by $U$. In the density normalization $P,Q,R$ the limits are $\rho U$.
* For three classes with $i+j+k\ne0$, **no three supported vertex types** have all three pairs forbidden. This follows from $J_a-J_c\to0$, taking the limits of the finitely many type frequencies. A vertex type records the primary class and all four readings.
* Actual triples have $i+j+k=0$ almost surely. On these triples the three readings for that completion are pairwise distinct. Pair signs agree with the canonical readings up to vertex gauges.

For a sequence of physical tables attaining the bound, take the partitions used in [exact signs §5](exact-half-signs.md) with tolerance tending slowly to zero along a subsequence. The class averages approach the finite laws there to arbitrarily small error at each fixed tolerance, since one can take a subsequential limit of the finite frequencies first. The above data then pull back to physical vertices. The sign and compatibility assertions have $o(n^2)$ exceptions. The physical shadows differ from $\beta U$ in cut norm by $o(n^2)$, with counting measure here. Indeed the partition approximation has vanishing operator error in marginal measure, the finite averaged kernels differ from $\rho U$ in $L^1$ by $o(1)$, and after trimming the entry marginals are uniformly $(1+o(1))/n$ on the retained letters. Isolates of vanishing mass can be assigned arbitrarily. This same argument works for any fixed finite list of attaining tests by including every signed pair kernel in the common compression. One can first remove the union of the sign exceptions, or repair each test separately.

Conversely these descriptions with the stated errors suffice for equality. Counts of each type triple on shadow triangles are computed from the cut approximations by telescoping one edge at a time, keeping the third letter fixed. In independent marginal measure the forbidden indicators have degrees $v$, all forbidden triangles have compatible indices, and at compatible indices the forbidden triangle probability is $v^2$. Thus $J_c=J_a=\rho\delta^2/4$, and the class-averaged one-sided deficits are $\delta/4$. The canonical signs and the expansion in [exact signs §4](exact-half-signs.md) give precisely $p_*$. Equivalently, on compatible indices the three readings are all distinct with probability $1-3v+2v^2$. On incompatible indices the corresponding probability of three allowed pairs is $1-3v+3v^2$ by inclusion-exclusion. Each two forbidden tests share one vertex and the other two readings are independently uniform.

## 3. Realization

Every such system of reading distributions satisfying the first three bullets is realizable at the level of shadow kernels and signs. Approximate the masses in each class by rational probabilities on the same support with each reading exactly uniform. This is possible by rational elimination in the affine constraints and positivity on the retained support. Realize these distributions by equal-size classes, clearing denominators. For each compatible triple use an idempotent Latin square of order $L$ with the diagonal deleted on its three readings. For each surviving reading triple use a full Latin equation on the three equally large fibres. Different class triples do not compete for any pair. This has shadow indicator exactly $U$, and degree $(1-1/L)n$ at every vertex.

For odd $L$ use the average in $\mathbb Z/L$. For even $L\ge4$, start with the idempotent square of odd order $L-1$. Replace the entries $(a,a+1)$ by a new letter, put their displaced values into the new column at $a$ and the new row at $a+1$, and the new letter at the new corner. These displaced values form a permutation, so this preserves Latin uniqueness and the old diagonal. Thus either parity is available.

Grow the order by repeating each vertex equally and using full Latin fillings on the added tags. Give each letter the vertex sign $(-1)^{Q_0(i)}$ in its own primary class. This induces the canonical edge signs by [signed tip stability §6](signed-tip-stability.md). For $\beta=1/2$ take a direct product with one colour of a growing [three stars](three-stars.md) instance. Its ordered reciprocal counts including repetitions are subcubic, so the same holds on the product by multiplication. Its three shadows are cut-half by [half cap §1](half-cap.md) and their total size. At a fixed first factor this gives the desired cut limits on the product. Equivalently use multiplicativity of all shadow triangle counts, since the sorting signs ignore this additional factor. Rational approximation and the order limits can be taken successively.

## 4. A single auxiliary coordinate is enough

For every $L\ge4$, inject the four elements of $V$ into $\mathbb Z/L$ by $\lambda$. Use one uniform auxiliary value $u,v',w$ on each of $X,Y,Z$ respectively. On the compatible block $(i,j,i+j)$ use the three readings
$$
                       u+\lambda(j),\qquad v',\qquad w .           \tag{3}
$$
In a general triangle all three forbidden tests require
$u+\lambda(j)=v'=w=u+\lambda(i+k)$. Consequently the indices are compatible. This proves attainability in (1), with the construction already on order $4L$ before growing the order. The independent four-slot construction in [near-half signs §7](near-half-signs.md) allowed incompatible forbidden triangles with probability $1/L^3$ conditional on their indices. Eliminating exactly that contribution accounts for the higher-order gain here. These are subcubic examples after taking the product. They give no example avoiding all four-entry sets.
