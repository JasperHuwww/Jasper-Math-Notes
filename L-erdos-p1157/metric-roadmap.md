# From octahedra to rooted four-sets in partial Latin tables

[PROOF GUIDE, provisional hand proof, 2026-12-29] This gives a short
route through the local drafts and a variant of the stable step.
The argument is independent of the twisted-field theorem.

## Statement and boundary

Write $\nu_E$ for the ordered ordinary Latin octahedron count divided
by $n^5$. An octahedron is a pair of rectangles with entrywise equal
labels, including repetitions. If $\liminf\nu_E>0$, any fixed finite
colouring has **one colour**, chosen independently of $k$, with
$\omega(n^2)$ sets of $k$ distinct cells using at most $k+3$ vertices
for every fixed $k\ge4$. For $k=4$ one can demand a rectangle with
one repeated diagonal label. For any fixed number of copies a
positive proportion of cells can serve as roots with the copies
disjoint outside the root. All constants allow arbitrary fixed
positive input density. No effective rate of divergence is asserted.

In particular $O(n^2)$ four-sets force $\nu_E=o(1)$.
[Face triangles §§1–2](face-triangles.md) gives equivalent tests for
a positive lower limit. These include the existence of three auxiliary
partial Latin tables giving $\Omega(n^3)$ successes with $E$ in a
mixed four-table equation. [Distinguished node](distinguished-node.md)
extends the equivalence to any planar cubic diagram at a specified
branch of a subdivision of $K_4$ with arbitrary auxiliary tables.

## Short proof route

1. Apply [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9)
   at $b=10^{15}$ and keep a largest colour class of the chart.
   The proof only needs the resulting fixed positive density $\delta$,
   internal separation one and bi-invariant product error $\le10^{-15}$.
   [Ordinary scarcity §1](ordinary-scarcity.md) explains the orientation.
2. [Rounded directions §1](rounded-directions.md) reduces to rows $R$
   and $B=R\cup R^{-1}\cup\{1\}$. Each $B^j$ through $40001$ is
   covered by $O_\delta(n)$ balls of radius $48j\epsilon$. Multiplication
   by the separated set $R$ bounds the packing in each radius-$1/4$
   ball. Also $B^{4002}$ lies within $10^{-7}$ of boundedly many
   left translates of $B^2$. No word length for density Hales–Jewett
   has been chosen.
3. [Bounded kernel §§1–2](bounded-kernel.md) either builds a growing
   list of separated approximately commuting elements or gives a
   local approximate group. Use the short variant below in the latter
   case. It gives the same direction hypothesis. This route skips
   bounded kernel §§3–4 and the long-power lifting argument.
4. [Rounded directions §§2–3](rounded-directions.md) rounds each
   prefix back into $B^2$ with a common left translator. Finite
   product Ramsey restores the same error after **each** prefix,
   including the change of common letters on any set of slots.
   In particular the terminal bounds and the centre counts below
   are independent of word length.
5. For four-sets alone apply [rounded directions §4](rounded-directions.md)
   with [density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2)
   at alphabet size four. For all $k$ use [signed boards](signed-boards.md)
   with alphabet size nine instead. The normalized subset products
   multiply on disjoint supports to error $10^{-7}$ with no cost
   proportional to support size. Signed indices give intercalates
   or seven-cell cores. To require rooted disjointness, expose one
   random letter at a variable slot, excluding a bounded set of
   vertices per root. Apply the result to any dense exceptional set
   of roots. All uses of a line or an extraction have fixed parameters
   as $n$ tends to infinity.

## The stable step using only short products of lifts

Suppose the direction lists are bounded on a subsequence. In the
notation of bounded kernel §§1–2 there are a bounded list $S$, a
relative kernel $K\subseteq D^{2000}$ contained in $|S|$ balls of
radius $a=10^{-3}$, and a local approximate group
$\mathcal A=[D^2]$ of order comparable to $n$ with bounded doubling
constant. Products of at most 200 elements of $\mathcal A$ are
well-defined by literal representatives. The kernel contains every
element of $D^{2000}$ within distance $a$ of the identity.

Use [Breuillard–Green–Tao, Theorem 2.10 and Definition 2.9](https://arxiv.org/pdf/1110.5008#page=13).
In $\mathcal A^4$ there is a coset nilprogression of size $\gg n$
with bounded rank and normal-form constant. Write it as
$\pi^{-1}(Q)$ in their notation, with finite genuine subgroup $H$.
After passage to a subsequence there are growing lists of distinct
elements of this progression whose pairwise commutators take only
boundedly many values in the local group.

* If $|H|\to\infty$, the elementary Sylow argument in
  [local discretization §5](local-discretization.md) supplies a growing
  abelian subgroup of $H$.
* Otherwise take $|H|$ bounded. The volume bound and local properness
  in [Definition 2.6](https://arxiv.org/pdf/1110.5008#page=12) give
  a single direction with distinct quotient powers $u^i$ through
  $2m$ for some $m\to\infty$. Pick **arbitrary** lifts $x_i$ of
  $u^i$ for $0\le i\le m$ in the progression. The quotient products
  $u^i u^j$ and $u^j u^i$ exist and agree. Their representative
  products $x_i x_j,x_j x_i$ belong to the quotient domain $W$.
  Indeed, by [Lemma B.12](https://arxiv.org/pdf/1110.5008#page=83)
  some representatives multiply into $W$. Every choice differs
  by left multiplication on the first input and right multiplication
  on the second by elements of $H$, using normalisation. Now
  $HW=WH=W$ and $W^6$ is well-defined. Consequently
  $(x_i x_j)(x_j x_i)^{-1}\in H$. Only products of two arbitrary
  lifts and division of the answers were used.

Choose ambient representatives $r_i\in D^8$ of these distinct
elements. They are at mutual distance greater than $a$. The ambient
forward commutators lie in boundedly many translates of $K$, using
one representative in $D^8$ per commutator class in $H$ (only the
identity in the first case). This follows by the length-32 product
in $D$ and the definition of equality of classes. Thus they lie
in boundedly many balls of radius $a$. Finite Ramsey yields a
growing ordered sublist with all forward commutators within $2a$
of each other. [Diagonal boards §1](diagonal-boards.md) now gives
arbitrarily long $>a/3$ separated lists in $D^{16}$ with commutation
errors at most $4a$. This contradicts the assumed bound. There was
no passage to an exact global group model for the chart.

## Remaining question

For general BES(7,4) the missing case is a dense table with both
negligible ordinary octahedron density and too few four-sets. The
first property by itself is possible by [distinguished node §4](distinguished-node.md).
[Ordinary scarcity §§3–7](ordinary-scarcity.md) and
[outer strip tests](outer-strip-tests.md) give additional constraints
at half density. Neither proves a strict improvement of that density
bound. The separate [fixed exponent theorem](fixed-exponents.md)
uses the ten-letter trace and does not rely on ordinary octahedron
abundance.

## Finite accounting

[DATA] [Short-product checks](code/check_codex_metric_roadmap.py)
passed on 49,284 pairs of arbitrary representatives, including 24,642
nonidentity commutators, and on 16,848 assignments of face points.
Among 98,496 corner checks, 41,472 fail when multiplication order
is reversed. These examples use a noncommutative group and include
a local dual loop. They do not prove the limit assertions.
