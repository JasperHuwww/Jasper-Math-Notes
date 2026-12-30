# Erdős #1109 · Partial prime information in squarefree sums

**Research handoff for independent review.** This package contains mathematical drafts, finite Lean checks and reproducible numerical tests. The main question remains open. The arguments have received partial AI review. They have no claim of external certification or priority.

## Problem and scope

Let $A\subseteq\{1,\ldots,N\}$ and assume that $x+z$ is squarefree for every $x,z\in A$, including $x=z$. The objective is a polylogarithmic upper bound for $|A|$. The present work concerns sparse sets, including the Sidon case. It does not require the Sidon property. A separate general upper-bound draft, outside this package, gives
$$
 \frac{\log|A|}{\log N}\le \frac8{11}
 -\frac{4\log(3\sqrt3/4)/121+\zeta'}{\log\log(2N)}
$$
for some absolute $\zeta'>0$ and sufficiently large $N$. The arguments below do not change that bound or rely on it.

Start with [Partial prime projections](sidon-partial-projections.md). Sections 1–5 are self-contained. Section 6 uses [Multiplicative cubes and anchor fibres](sidon-multiplicative-cubes.md), §15. All logarithms are natural unless indicated.

## What survives when primes are omitted

Choose any set $P$ of tested odd primes. Let $Q$ consist of the other odd primes dividing at least one sum from $A+A$. Write
$$
 v(x,z)=(1_{p\mid x+z})_{p\in P},\quad
 H=\sum_{p\in Q}\log p,\quad
 k=\max(2,\lfloor H/\log 2\rfloor+1),\quad h=2k-1.
$$
Only finitely many tested primes matter. Addition of the vectors is over $\mathbb F_2$.

**Simultaneous equality.** If $X,Z\subseteq A$ both have at least $h$ elements, some $x\in X$ distinguishes two columns $a,b\in Z$ through $v(x,a)\ne v(x,b)$. The threshold drops to $k$ when the populations are ordered, meaning that every element on one side is at most every element on the other. The sides can overlap.

Here is the key comparison. For ordered sides of size $m$, let $S_p$ count the cross sums divisible by $p$ and let $D_{X,p},D_{Z,p}$ count unordered distinct pairs with equal residues within each side. Then
$$
 \sum_{p\ \mathrm{odd}}\left((1-1/m)S_p-D_{X,p}-D_{Z,p}\right)\log p
 >m(m-1)\log 2.
$$
Pair the populations by a bijection. For two matched pairs, the product of the two crossed sums exceeds the product of the two absolute differences. Sum logarithms and average over bijections. All elements of $A$ are odd and congruent modulo 4, so removing the factors at 2 gains at least $2\log 2$ per pair of indices. Replacing odd valuations of differences by indicators only increases the surplus. **The termwise comparison can fail for interleaved populations.** Comparing medians first supplies ordered subsets of size $m$ from arbitrary sides of size $2m-1$.

Each local coefficient is at most $m-1$ by residue counting. If every row has one tested vector across the columns, each tested coefficient is nonpositive. This forces $H>m\log 2$, giving the assertion. Consequently any $h$ row anchors leave at most $h-1$ candidate columns per joint response. Section 3 gives the near-agreement bound and a common finite list of actual primes preserving the row partitions.

**Zero on four-edge rectangles.** This weaker condition allows a row bit XOR a column bit at each prime. Include 2 for free. Let $r$ be the real rank of the tested log-sum matrix after subtracting a base row and column and adding the base corner. A covered entry has every prime factor tested. The covered graph contains no complete $(r+2)$ by $(r+2)$ rectangle. On $r+2$ rows, a linear relation killing the row features and the constant produces a linear combination of shifted logarithms vanishing at every common covered column, up to a constant. Its derivative has distinct poles and numerator degree at most $r$. Rolle's theorem gives the obstruction. Section 4 converts this into a lower bound for the fraction of edges carrying omitted factors.

## What remains for two fixed anchors

For $a>b$ put $\Delta=a-b$. The companion note, §§15–19, bounds a fibre of the **complete** parity vector of $(x+a)(x+b)$ by
$$
 2^{(.375218+o(1))\log\Delta/\log\log\Delta}
 \quad\text{and}\quad
 2^{(.540+o(1))\omega(\Delta)}
$$
as the respective parameters tend to infinity. Here $\omega$ counts distinct prime divisors. Partial information can merge many such fibres.

For the projected equality $v(x,a)=v(x,b)$, put $G=\sum_{p\mid\Delta}\log p$ and $C=\sum_{p\in Q,\ p\nmid\Delta}\log p$. If both sums are at least $cN$ with $c>0$ fixed and $G+C/2\le(1-\varepsilon)\log N$, equation (11) gives $O_\varepsilon(1)$ rows for sufficiently large $N$. It follows by applying Cauchy–Schwarz to weighted divisibility indicators whose pairwise inner products are bounded by $\log|x-y|$. The large-gap regime can escape this criterion. Equation (13) treats certain nonzero prescriptions under an explicit positivity condition.

The main unresolved step is to control **one fixed pair** without the extra restrictions. The simultaneous argument needs many columns. For review, check the exact quantifiers in §§2–4 and the use of repeated projected words in §6. The latter requires the spectral estimate to hold on the rows with their multiplicities.

## Checks and provenance

The independent AI collaborator supplied the log-matrix obstruction and the elimination argument for omitted factors. The latest draft combines these with the ordered comparison, counting bounds and single-pair estimate. The companion note identifies earlier contributions and literature inputs.

With Lean 4.36.0 and compatible Mathlib on the import path, run Lean separately on [SidonPartialProjections.lean](SidonPartialProjections.lean), [SidonAnchorFibres.lean](SidonAnchorFibres.lean) and [SidonMultiplicativeCubes.lean](SidonMultiplicativeCubes.lean). These files check 9, 9 and 8 finite lemmas respectively. The axiom reports use only propext, Classical.choice and Quot.sound. Run the finite regressions from the package root with standard-library Python 3.

~~~sh
python3 -I -B code/check_sidon_projections.py
python3 -I -B code/check_sidon_cubes.py
~~~

The projection regression covers 1,440 surplus cases, 6,120 grouping checks and 23,731 pairs in the omitted-factor test. The complete counting, analytic and asymptotic arguments remain paper proofs.
