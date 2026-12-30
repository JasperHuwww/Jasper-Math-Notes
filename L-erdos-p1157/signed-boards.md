# Signed steps and all fixed (k+3,k) configurations

[PROOF, provisional hand proof] Suppose a partial Latin table of order
$n$ has at least $\delta n^2$ cells with a separated product chart of
error at most $10^{-15}$ in a group with bi-invariant metric, as in
[rounded directions (1)](rounded-directions.md). Work within those
cells. For each fixed $k\ge4$, all but $o(n^2)$ of them belong to
arbitrarily many distinct sets of $k$ cells on at most $k+3$ vertices,
in the sense of exceeding every fixed count outside a negligible set.
In fact the sets through a typical root can be taken pairwise
vertex-disjoint outside that cell. The conclusion persists in the
root's own colour under any fixed finite colouring.

In particular $\Omega(n^5)$ ordinary Latin octahedra suffice for
$\omega(n^2)$ monochromatic configurations at every fixed $k\ge4$,
in the **same** colour. No grid hypothesis is used.

## 1. Subset products

Use the direction result of [diagonal boards §1](diagonal-boards.md)
and [rounded directions §3](rounded-directions.md). For each fixed
$p$ sample two distinct letters per slot and use the resulting terminal
head $H$ on binary strings. Write $H(U)$ for the value with ones
precisely on $U\subseteq[p]$ and
$$
          D(U)=H(\varnothing)^{-1}H(U)\in B^4,\qquad
          \rho=10^{-7}.
$$
By property 2, for disjoint $U,V$,
$$
                 d(D(U\cup V),D(U)D(V))\le\rho .                 \tag{1}
$$
Indeed $H(U\cup V)H(V)^{-1}$ and $H(U)H(\varnothing)^{-1}$
are within $\rho$, changing the shared letters on $V$. In particular
$D(U),D(V)$ commute to error at most $2\rho$. Every nonempty $U$
has $d(D(U),1)>1/4$ by property 3.

For a signed string $u\in\{-1,0,1\}^p$ let
$$
                  J(u)=D(U_+)D(U_-)^{-1}\in B^8,
            \qquad U_\pm=\{i:u_i=\pm1\}.
$$
If the string is fixed outside a nonempty variable set $W$ and
constant $i$ there, denote it by $u_i$. Put $d_0=D(W)$. Then
$$
                   d(J(u_i),J(u_0)d_0^i)\le3\rho .                \tag{2}
$$
For $i=1$ expand $D(U_+\cup W)$ and commute $d_0$ past
$D(U_-)^{-1}$, where $U_\pm$ refer to the outside signs. For
$i=-1$ expand $D(U_-\cup W)$ in the order $W,U_-$ and invert.
All errors are independent of the number of slots. No powers of
one ambient element over a long interval are needed.

## 2. A three-by-three array or an intercalate

As in [rounded directions §4](rounded-directions.md), use deterministic
centre assignments for
$$
                     rJ(u)^{-1},\qquad J(v)z
$$
at each actual cell of $A_0$ with row and symbol coordinates $r,z$.
The two covers at radius $\rho$ now use $B^9$ and $(B^{10}P)_{2\epsilon}$
and still have $O_\delta(n)$ centres each, uniformly before choosing
$p$. Take $p$ for [density Hales–Jewett](https://arxiv.org/pdf/0910.3926#page=2)
on the nine-letter alphabet $\{-1,0,1\}^2$ at the corresponding
positive board density. As before each sample gives $\gg_\delta n^2$
incidences of a centre pair and a fully occupied word line.

Write the centres as $L,R'$. At the nine positions $(u_i,v_j)$
the actual row depends only on $i$ and the actual symbol only on $j$,
by one-separation. By (2) these coordinates are within $4\rho$ of
$$
                 r_* d_0^i,\qquad d_0^{-j} z_*,
       \qquad r_*=LJ(u_0),\quad z_*=J(v_0)^{-1}R' .
$$
Each actual label is within $8\rho+\epsilon$ of
$r_* d_0^{i-j} z_*$. Thus equal differences give identical labels
since $16\rho+2\epsilon<1$. Both neighbours on either axis differ
from the central vertex, since $d(d_0,1)>1/4$.

If the two outside rows coincide, their two diagonal entries have
the central label and hence their columns coincide by Latin uniqueness.
The converse holds as well. In this case the two-by-two array on
indices $0,1$ is an intercalate. Indeed $(1,0)$ and $(0,-1)$ have
the same difference and the latter is also $(0,1)$. Otherwise all
three rows and all three symbols are distinct. In the latter case
delete the two corners of differences $2,-2$. The remaining seven
cells use exactly nine vertices, since the labels for $-1,0,1$
are different by the central column. We call these seven cells the
core of the array. For the intercalate case take all four cells as
the core.

## 3. Avoiding vertices at the central cell

For each cell $e$ prescribe any bounded number of forbidden vertices
outside $e$. Some incidence from §2 has its core avoiding the
forbidden set of its central cell $(0,0)$. Here $(0,0)$ refers to
the variable bits on the line. Outside letters are arbitrary.

Fix the line of words and this actual central cell. Expose all
choices except the bit-one letter in one wildcard slot. The two
central strings are zero at this slot, so the two centre assignments
and $r_*,z_*$ are fixed. In particular $H(\varnothing)$ is fixed.
As the remaining letter varies, the possible $d_0$ are separated by
more than $1/4$ by property 3 of the rounded heads. The possible
$d_0^{-1}$ have the same separation. Each prescribed exterior row
or symbol therefore excludes at most one choice at each of its
two possible indices. Each forbidden label in the core would occur
in the central column, so the known symbol of that column determines
a forbidden row by Latin uniqueness. Its cost is the same. We have
made no restriction on the two corner labels of differences $\pm2$.

Consequently the expected number of invalid incidences is at most
$O_{\delta,p,k'}(n^2)/(\min_j |S_j|-1)=o(n^2)$ for a fixed bound
$k'$ on the forbidden sets. This proves the claim.

For every fixed $m$, almost every chart cell roots $m$ cores of
the **same** type, pairwise vertex-disjoint outside that cell. If
a fixed positive fraction of cells failed, use the failing set as
the chart in §§1–3. At each of its cells take a maximal collection
of cores in the original chart rooted there and otherwise disjoint.
There are fewer than $2m$ by pigeonhole. Forbid all their vertices
outside the root. The preceding argument then gives a further core
at one of those cells, a contradiction.

## 4. Counting cells and vertices

Start with the central cell. Append the other cells of one core
in the following order, then use a fresh core, repeating as necessary.
Use just a prefix at the last core.

| Type | Positions in order | Cumulative new vertices |
|---|---|---|
| Intercalate | $(1,0),(1,1),(0,1)$ | $2,3,3$ |
| Seven cells | $(1,0),(1,1),(0,1),(0,-1),(-1,0),(-1,-1)$ | $2,3,4,5,6,6$ |

Indeed on the second line the labels after the central cell have
differences $1,0,-1,1,-1,0$. In the first line the two noncentral
differences give the same label. Each full core adds as many vertices
as cells and a proper nonempty prefix adds one more vertex than cells.
Thus the first $k$ cells use at most $3+(k-1)+1=k+3$ vertices.
No label of difference $2$ or $-2$ is needed. The count is exactly
$k+2$ at complete core boundaries.

Using disjoint batches of cores gives arbitrarily many such $k$-sets
through the same root, pairwise disjoint outside its three vertices.
This proves the assertion in the chart. Apply it separately to
positive-density colour classes, or pass to a subsequence and select
one such class if a positive mass of exceptional cells were to remain.
In the original octahedron hypothesis take the fixed-accuracy chart
given by [ordinary scarcity §1](ordinary-scarcity.md), then its largest
colour class. For each fixed $k$ there are $\gg n^2$ available roots
and the rooted count diverges in probability on these cells. A single
$k$-set can be counted at most $k$ times as a rooted set. This gives
$\omega(n^2)$ distinct monochromatic sets with the colour chosen
before $k$. Taking disjoint batches also permits a prescribed finite
list of sizes at one root.

## 5. Scope

If the input has $\Omega(n^5)$ ordinary octahedra, retaining a fixed
positive proportion of the selected chart suffices for the same
conclusion. In particular one may greedily pack $\Omega(n^2)$
cell-disjoint configurations of any fixed requested size in the
chosen colour. More generally one may prescribe any sequence of
sizes in a fixed finite set with total at most a sufficiently small
fixed multiple of $n^2$. The remaining colour class on the chart
still has positive density at each choice, and all thresholds are
uniform over subtables of that density by the sequence formulation.
This proves a Ramsey conclusion in the octahedron-rich case. It does
not supply that hypothesis at general positive density or imply the
cubic count for four-sets.

## 6. Checks

[DATA] [Finite tests](code/check_codex_signed_boards.py) verified
1,200 prefix counts, including both types and label coincidences
outside the core. The multidimensional version is in
[small difference tables](small-difference-tables.md).
