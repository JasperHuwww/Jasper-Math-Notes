# Why an exact digit at one prime is different from a common test on many primes

Local companion to [the moving-window bound](sidon-lift-windows.md) and [the marked-walk bound](sidon-marked-walks.md).

## 1. Singleton cells

Consider a fixed odd $p$ and a population $A$ occupying its classes modulo $p^2$ with at most one element each. For any prescribed digit $t_r$ in each first residue, the bipartite graph
$$
 E=\{(x,z)\in A^2:x+z\equiv p\,t_{x\bmod p}\bmod p^2\}
$$
is a partial matching. Both sides have degree at most one, since a partner determines the first residue on the other side and then the whole class. For **every** complex matrix $U$ on this graph,
$$
 \sup_{|\alpha|,|\beta|\le1}\Big|\sum_E\alpha(x)\beta(z)U(x,z)\Big|
      =\sum_E |U(x,z)|.
$$
One may set $\beta=1$ and choose $\alpha$ to align the unique incident entry. Thus for $U=\chi_q(x+z)$ and $Q/L\to\infty$ the average of this supremum over primes $q\asymp Q$ is $(1-o(1))|E|$ by the divisibility budget on the nonzero sum. If both sides have at most $C$ elements per class the graph is a disjoint union of complete bipartite graphs of side sizes at most $C$. Choosing one maximal entry per component gives the same lower bound up to $C^{-2}$.

For a window of fixed length $H$ a general elementary lower bound is useful. If row degrees are $\le d_0$, take independent fair signs on the columns and align the rows afterwards. For real entries of absolute value zero or one, a row with $m$ nonzeros has second moment $m$ and fourth moment $\le3m^2$. Thus its expected absolute value is $\ge\sqrt{m/3}$ by interpolation. The expected total is at least the number of nonzeros divided by $\sqrt{3d_0}$. This applies with $d_0=CH$. In particular the loss in passing to a growing window in the earlier upper bound cannot in general be replaced by a fixed length. This does not establish that $H\gg\log N$ is necessary.

## 2. A realization by integers with the original diagonal

Write $L=\log(2N)$, take a fixed $k>2$ and $p\asymp L^k$. For large $N$ there exists a Sidon population $A\subseteq[1,N]$ of $(p-1)^2/2$ elements with:

* true squarefree doubles and a single class $1\bmod4$,
* no pair sum divisible by $p^2$, by any prime square up to base $c L$, or by any prime square of base $>p^2$,
* distinct classes modulo $p^2$ and a **perfect** matching for $x+z\equiv p\bmod p^2$ between two copies of $A$.

For each $r=1,\ldots,(p-1)/2$ use classes $r+p i$ and $-r+p j$ with
$$
 i\in U=\{0,2,\ldots,p-3\},\qquad j\in 1-U\bmod p .
$$
No difference of two members of $U$ is $-1\bmod p$ (the integer difference is even of magnitude at most $p-3$), so $i+j\ne0$. Matching $j=1-i$ gives the perfect matching. Different $r$ cannot contribute an opposite pair even at the first digit.

Here are details of choosing the integers, including all the square restrictions claimed above. Set $W=4\prod_{3\le\ell\le c L,\ \ell\ {\rm prime}}\ell$, with $c>0$ small enough to have $Wp^2\le N^{1/4}$ eventually by the prime number theorem. In each prescribed class require the integer to be $1\bmod W$. There are $T\asymp N/(Wp^2)$ candidates per slot by CRT. Choose successively. Every earlier vertex $z$ forbids at most
$$
 O\left(T\sum_{\ell>p^2,\ \ell\ {\rm prime}}\ell^{-2}+\sqrt N\right)
 =O(T/(p^2\log p)+\sqrt N)
$$
candidates via $\ell^2\mid x+z$, by invertibility and partial summation of the prime number bound. This is $o(T)$ in total over $O(p^2)$ vertices. To make $2x$ squarefree also exclude the multiples of $\ell^2$ for $\ell>c L$, $\ell\ne p$, at cost $O(T/L+\sqrt N)=o(T)$. The prime $p$ cannot divide $x$. To maintain the Sidon property exclude $x$ for which $x+z$ or $2x$ equals an earlier sum, at cost $O(p^6)=o(T)$. All other conditions on sums involving the new vertex follow from the fixed residues, so the construction succeeds.

One may instead prescribe any size between $(p-1)^2/2$ and $3(p-1)^2/2$ by adding up to two further vertices to each occupied class. The same selection works and the bounded-component conclusion of §1 then applies. In particular $M=p^2$ is included.

This construction does not impose the full small-prime condition through $p$ on the bases in $(cL,p^2]$ other than $p$. It illustrates a limitation of a **single selected lift and arbitrary vertex weights**. On a single graph, even if every displayed edge has an odd-valuation mark, there is no cancellation against freely chosen endpoint signs. The many-prime result restricts the weights to the same functions on the actual vertices across all the marks.
