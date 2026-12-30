# Quadratic logarithmic range by a block moment comparison

[PROOF, local draft] This strengthens [transitive-lifts.md](transitive-lifts.md). Keep all its hypotheses except replace the aspect ratio condition by
$$
\boxed{\log r=o(m^2).}
\tag{1}
$$
In fact, for each fixed input density and supersaturation function, $\log r\le c(\kappa,b)m^2$ suffices for a sufficiently small positive constant. The same improvement holds for the relative operator in [central-lifts.md](central-lifts.md) with full Latin blocks randomly relabelled as in the transitive-lifts theorem. Section 5 gives a limitation for this operator. Section 6 relates a completely unrestricted shift theorem to general BES supersaturation.

## 1. Independent rectangular blocks

Let $\mathcal H_i,\mathcal K_j$ for $1\le i,j\le m$ be real finite-dimensional Hilbert spaces, with $\sum_i\dim\mathcal H_i\le D$. Let $B_{ji}:\mathcal H_i\to\mathcal K_j$ be independent mean-zero random operators of norm at most one. Zero blocks are allowed. Set $T=m^{-1}[B_{ji}]$, with orthogonal direct sums as source and target. For every integer $p\ge1$,
$$
\mathbb E\|T\|^{2p}
\le Dm\left(C\left(\frac1{\sqrt m}+\frac{\sqrt p}{m}\right)\right)^{2p}
\tag{2}
$$
for an absolute constant $C$.

Indeed expand $\mathbb E\operatorname{tr}(T^*T)^p$ as a sum over closed alternating walks on the two index sets. A block visited once gives zero, by conditioning on the others, including if it occurs as an adjoint. Every other trace in the expansion has absolute value at most $D$, since the product is a contraction on one starting space. Compare to the scalar matrix $S=m^{-1}[\zeta_{ji}]$, where the independent real entries before normalization are $2$ with probability $1/3$ and $-1$ with probability $2/3$. They have mean zero, and every moment of order at least two is at least one, including odd orders. Thus each surviving walk contributes at least $m^{-2p}$ to the expected scalar trace. Consequently
$$
\mathbb E\|T\|^{2p}\le D\,\mathbb E\operatorname{tr}(S^*S)^p
\le Dm\,\mathbb E\|S\|^{2p}.
$$
No commutation or independence of entries within a block is used.

For unit real vectors $u,v$, the chord bound for a centred variable of absolute value at most two gives
$\Pr(|u^t S v|>s)\le2\exp(-m^2s^2/8)$
by multiplying the individual exponential moments. Take a Euclidean $1/4$-net on each unit sphere of size at most $9^m$, by disjoint balls of radius $1/8$ around a maximal separated set. Approximating each test vector costs at most $\|S\|/4$, so
$$
\Pr(\|S\|>s)\le 2\cdot 9^{2m}\exp(-m^2s^2/32).
$$
For $s\ge s_0=C_0/\sqrt m$ with $C_0$ sufficiently large this is at most $\exp(-m^2s^2/64)$. Thus $\mathbb E\|S\|^{2p}\le s_0^{2p}+p!(64/m^2)^p$ by tail integration. This proves (2).

## 2. Selecting one random block in every move

We treat both walks from [transitive-lifts §§6–7](transitive-lifts.md). Use pushforward from source to target, so the real matrices act on column vectors. For the four-coordinate walk discard the repeated-side quotient rectangles, and for either walk skip the moves with a repeated block. As there, this costs at most $4/m$ in operator norm on the remaining region. For the one-cell walk arbitrary **fixed** weights $\psi_e\psi_{e'}$ of absolute value at most one are allowed. Write $q=4$ or $2$ for the number of internal coordinates. At each quotient state the internal space is the tensor product of $q$ copies of $\mathbb R^r$.

On the orthogonal complement of the internally constant functions, split the source into at most $2^q-1$ orthogonal tensor types. Each coordinate factor is constant or mean-zero, with at least one mean-zero factor. Every move maps each type to the swapped type by the matching permutations, even before averaging over the common internal pivot. Fix one type and **choose one mean-zero coordinate** in it. Each of the $q$ coordinates has a corresponding quotient block in the move. For the chosen coordinate, if it starts at quotient row $y$ it ends at quotient column $z=Q_x(y)$. If it starts at a quotient column it ends at the inverse row. In either case its starting and ending vertices specify the block, hence the quotient pivot $x$.

Temporarily assign each occupied quotient block independently a uniform colour from $[q]$, independently of the relabellings. Keep a move only if each of its $q$ blocks has the prescribed distinct colour of its source coordinate. For every previously retained move this happens with probability $q^{-q}$. Let $T_{\rm col}$ denote the resulting operator on this type, still normalized by $m$ and with the internal pivot averaged as before. The original restricted operator is $q^q\mathbb E_{\rm col}T_{\rm col}$, identically for each realization of the relabellings.

Fix colours and condition on all relabellings **except** those with the colour of the chosen coordinate. Group the source by the quotient vertex $i$ of that coordinate and the target by its quotient vertex $j$ after the swap. We claim the conditional matrix of $T_{\rm col}$ has exactly the block form in §1.

* For each $(i,j)$ there is at most one pivot $x$ and one block $e$ for the chosen coordinate. A nonzero matrix block depends only on the remaining independent random permutation at $e$. All other factors have been fixed by the distinct colours. Different $(i,j)$ have different $e$.
* Before division by $m$ each such matrix block is a contraction. For fixed $x$ the map on quotient states is an injective partial permutation. The colour selections and the exceptional-state restrictions only discard transitions. On internal coordinates there is an average of tensor permutation isometries, with a possible scalar of absolute value at most one.
* The conditional expectation of each block is zero. At each fixed internal pivot value the permutation on the chosen coordinate has the uniform averaging matrix as expectation, by (1) of the transitive-lifts note. It kills the mean-zero factor of that source type. The other coordinates involve no remaining random permutation. This argument also applies to an inverse matching.

The normalizations of the full spaces agree since corresponding source and target point masses are identical. We can use $D=(mr)^q$ in (2). The bound is uniform in the colours and the conditioned data. Jensen for the $2p$-th power of the norm in the colour average costs a factor $q^{2pq}$. Taking the maximum over types costs at most $2^q$ in the moment bound because their target types are also mutually orthogonal. Thus the skipped, internally centred walk $R$ satisfies
$$
\mathbb E\|R\|^{2p}\le
2^q(mr)^q m
\left(C q^q\left(m^{-1/2}+\sqrt p/m\right)\right)^{2p}.
\tag{3}
$$
The choice of a nonconstant coordinate before conditioning is essential. The full internally centred space need not have zero expectation when just one specified block is randomized.

## 3. Tails and transfer

For each fixed $0<\rho<1$ take $p=\lfloor c_q\rho^2 m^2\rfloor$ with $c_q>0$ sufficiently small. For large $m$ the expression inside parentheses in (3) is at most $\rho/2$. Consequently
$$
\Pr(\|R\|>\rho)\le 2^q(mr)^q m\, 4^{-p}.
\tag{4}
$$
This has an exponential saving on the scale $m^2$ under (1), uniform in the input blocks and all fixed quotient weights. The finitely many orientations in the diagonal estimate and the deterministic $\exp(o(m^2))$-sized nets for each fixed tolerance in [transitive-lifts §8](transitive-lifts.md) can be handled directly by a union bound. In the one-cell estimate use $Z_\psi^2\le\|R\|+1/m$. No further bounded-differences step is needed. The remainder of that proof, including the independent coupling of partial blocks, applies without change. For fixed $\kappa,b$ only finitely many fixed tolerances are used, so (4) also gives the small constant version following (1).

The $q=4$ estimate also proves the relative operator bound in [central-lifts §1](central-lifts.md) under (1) for the full lifts considered there. In particular (H) is inherited for any full blocks and independent one-point uniform relabellings with this growth condition if the quotient satisfies (H).

## 4. Deterministic scope of the operator test

For the one-cell argument only weights on a prescribed small list approximating the quotient box tests are needed. For both operators the proof allows an arbitrary fixed bounded scalar per allowed quotient transition, given before the random permutations. Such scalars do not affect the mean-zero or contraction argument. The same union bound works for any prescribed $\exp(o(m^2))$-sized list of such weights at fixed tolerance. This does not allow simultaneous arbitrary weights on the $m^2$ edges.

## 5. A limitation already at quadratic logarithmic size

Take full quotient squares and the common additive internal group $G=\mathbb F_2^d$ with $d>m^2$. Use $H_{x,y,a}(b)=a+b+e_{x,y}$, for **any** offsets. There is a nonzero linear functional $\ell$ on $G$ annihilating all offsets. The sign $\chi=(-1)^\ell$ satisfies $\chi(a)\chi(b)\chi(t)=1$ on every actual edge. Hence even the constant-weight discrepancy in (4) of the transitive-lifts note equals one for these tests, while the independent model gives zero. In (1) of the mixed-lifts note the function
$$
h(b_1,b_2,t_1,t_2)=\chi(b_1+b_2+t_1+t_2)
$$
is fixed under every simultaneous move. It has zero internal mean, so the relative operator norm is exactly one even after restricting to quotient rectangles with distinct sides. These statements also hold for independent uniform group shifts.

Thus the logarithmic range in (1) is correct up to constants **for these tests**. This example does not disprove supersaturation. The obstruction comes from a surviving additive factor.


## 6. No growth restriction for cyclic shifts would imply general supersaturation

Here is a reduction in the opposite direction. Fix **any** sequence of full quotient Latin squares with $m\to\infty$ and a common supersaturation bound for the sum of orientations. For example prime-order cyclic tables suffice by the grid argument in [extension-counting §6](extension-counting.md), using the finite multidimensional Szemerédi theorem cited there. Consider these two assertions.

1. For each fixed $\kappa>0$ every sufficiently large partial Latin square of order $s$ with at least $\kappa s^2$ edges has $\Omega_\kappa(s^3)$ nontrivial ordered boxes summed over the three orientations.
2. For the one fixed sequence of quotients, for arbitrary block orders with **no** growth restriction, full Latin blocks and one independent uniform **cyclic shift of the symbol labels** per block, with high probability every positive fixed density subset has a positive normalized box count as in the transitive-lifts theorem.

These assertions are equivalent. The first implies the second even without randomization. To prove the converse suppose there are order-$s$ partial squares of fixed density at least $\kappa$ with $o(s^3)$ boxes, along $s\to\infty$. Embed each into a full order-$k$ square $P$, $k=2s$, as in [mixed-lifts §7](mixed-lifts.md), marking only the original edges $S$. We have density at least $\kappa/4$ and the normalized sum of ordered counts **including trivial boxes** is $o(1)$ in $P$. Pair these inputs with successive orders of the fixed quotient sequence.

Take $D$ even and very large, for instance $D=2\lceil m k^{2m^2}\rceil$, and $r=k^D$. In every block use the same direct power $P^D$ of the full table, identifying all three vertex lists with base-$k$ digits numbered from zero at the least significant digit. Independently add a uniform element of $\mathbb Z/r$ to the symbol **integer** in each block. This distribution uses a single uniform cyclic shift, including carries. For any one of the $D/2$ disjoint consecutive digit pairs the chance that the two shift digits vanish simultaneously across all $m^2$ blocks is $k^{-2m^2}$. These events are independent over pairs. With probability at least $1-e^{-m}$ one succeeds.

Choose such a pair $j-1,j$ as a function of the shifts. In each block retain the edges whose original digit-$j$ triple belongs to $S$ and whose output symbol digit at $j$ is unchanged by the shift. Both chosen shift digits are zero. A carry into digit $j$ is possible only when the original output digit at $j-1$ is $k-1$, even allowing carries from lower places. For a uniform original edge in $P^D$, this digit is uniform independently of the entire triple at $j$. Thus the retained density is at least $(1-1/k)\kappa/4\ge\kappa/8$. Every retained edge projects at digit $j$ to an edge of $S$ in the actual shifted coordinates.

For any orientation, take the three independent parameters of an ordered box in the full lift, namely the common pivot vertex and the two vertices on one other side. Their digit-$j$ coordinates are independent uniform on $[k]$. If all four lifted edges are retained, the four projected triples must form the corresponding ordered box in $S$, possibly trivial. Indeed the two matched edges specify their remaining coordinates by the Latin property of $P$, and the diagonals also project to actual edges of $S$. This works even when the shifted symbols are on a side instead of the pivot. Thus each normalized marked count upstairs is bounded above by the corresponding normalized count in $S$ including trivial boxes. Their sum is $o(1)$ with probability tending to one, contradicting assertion 2.

Assertion 1 is also equivalent to positive-density supersaturation for arbitrary **linear** triple systems. A uniform random assignment to three parts preserves a proportion $2/9$ of the edges in expectation. Take one such assignment and pad the three parts to the original vertex count. Each nontrivial ordered box witnesses a four-edge configuration on at most seven vertices with bounded multiplicity. Conversely any such tripartite configuration gives a box, as proved at the end of [mixed-lifts §10](mixed-lifts.md). This is an equivalence with the cubic counting problem. It does not assert that the qualitative BES existence conjecture alone already gives that count.

The reduction uses very large $D$. It leaves a gap between the quadratic logarithmic scale of the relative operator obstruction and the unrestricted counting problem.

