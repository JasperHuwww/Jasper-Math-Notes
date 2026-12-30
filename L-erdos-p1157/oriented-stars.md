# Prescribing one cross per pair of arms of a star

[PROOF, local draft] No freeness or mixing hypothesis. This is a separate consequence of the predictor used in [pattern-compression.md](pattern-compression.md). The two-cross step is still missing.

## 1. Statement

Let $H$ be a partial Latin square with parts of size $n$. An ordered $k$-star in the symbol orientation consists of an ordered list of $k$ distinct triples $(i_u,j_u,s)$ with one common symbol $s$. For an oriented simple graph $D$ on $[k]$ (at most one arc per unordered pair, no loops), require that every arc $u\to v$ has an occupied cross $(i_u,j_v)$. No restriction is imposed on the reverse cross or on other pairs.

**Theorem.** For fixed $k,\kappa>0$, any such $H$ with at least $\kappa n^2$ edges has at least $c(k,\kappa)n^{k+1}$ such labelled stars for every $D$ and all sufficiently large $n$. One may require that the symbols completing all the prescribed crosses be distinct from each other and from $s$.

For a tournament $D$ the result gives a prescribed linear configuration of $k+\binom k2$ triples on $1+2k+\binom k2$ vertices. It works also when the arms and all the completing edges have to be in the **same** given dense subfamily of the square. A random tripartition gives the corresponding labelled containment with a cubic or higher count in arbitrary dense linear triple systems. With $o(n^3)$ boxes in this orientation one can, in addition, require that all reverse crosses of prescribed arcs be absent.

## 2. Vertex prediction and telescoping

It suffices to obtain a positive lower bound along a subsequence of every sequence of density at least $\kappa$, since the set of possible $D$ at fixed $k$ is finite. Use the notation $F,M_s,P_j,P$ and (2) of [pattern-compression §2](pattern-compression.md). This choice of $P$ did not use few boxes.

For a fixed $s$ integrate over independent uniform rows $i_1,\ldots,i_k$ and require each $M_s i_u$ to exist. The product
$$
\prod_{u\to v\in D} F(i_u,M_s i_v)
$$
may be replaced in the integral by the same product with $P$ in place of $F$, at cost at most $4|D|\|F-P\|_{\rm cut}$. In fact for a given arc, fix all rows except its two endpoints. The other factors and domains split into bounded single-endpoint tests since **the reverse arc is absent from the prescription**. Change the second endpoint by the injective matching $M_s$. This proves the estimate uniformly in $s$, and arbitrary further single-arm indicator restrictions are allowed. Coincidences between sampled rows cost $O_k(1/n)$.

## 3. A region where all crosses have large predicted occupancy

Write $b=\kappa/2$ and $t=b/2$. Choose a small $\epsilon>0$ depending only on $t,k$, with
$$
\epsilon\le t^4/(128(k+1)^2).
$$
Choose a fixed stage $j$ so that eventually $\|P-P_j\|_1<\kappa\epsilon/8$. As in (4) of the pattern note there is a row part $X$ of size $r\ge\kappa n/(4K_j)$ with actual row-set density at least $b$ and
$$
\sum_{i\in X,h}|P(i,h)-p_X(h)|\le \epsilon r n,
\qquad P_j(i,h)=p_X(h)\quad (i\in X).
$$
Let $C=\{h:p_X(h)\ge t\}$. This is a union of column parts, so the number of actual edges on $X\times C$ is at least $(b-t)rn=trn$. Set $A_s=\{i\in X:M_s i\in C\}$, excluding undefined values. At least $tn/2$ symbols have $|A_s|\ge tr/2$.

Let $N_s$ count ordered pairs $i,i'\in A_s$ with $P(i,M_s i')<t/2$. Each such pair uses a cell of $X\times C$ with $|P-p_X|>t/2$. Any given cell has multiplicity at most $r$ across all such pairs and all symbols, since specifying $i'\in X$ fixes $s$. Therefore
$$
\sum_s N_s\le 2\epsilon r^2 n/t .
$$
Among the symbols of size at least $tr/2$, the number with $N_s>|A_s|^2/(2(k+1)^2)$ is at most $16(k+1)^2\epsilon n/t^3\le tn/8$. On each remaining large symbol a uniform sample of $k$ rows in $A_s$ has probability at least $1/2$ of satisfying all the prescribed lower bounds $P(i_u,M_s i_v)\ge t/2$ by the union bound. The contribution with replacement to the predicted density is thus at least
$$
\frac{t}{4}\cdot\frac12\left(\frac{tr}{2n}\right)^k
 \left(\frac{t}{2}\right)^{|D|}.
$$
This has a positive lower bound along the chosen subsequence. Section 2 proves the unlabelled-symbol version.

## 4. Distinct completing symbols and reverse crosses

A prescribed cross never has symbol $s$ for distinct arms by linearity. Two different prescribed arcs cannot have the same completing symbol if they have the same tail or the same head. Otherwise, since the unordered endpoint pairs are different, choose a vertex belonging to only one of the two arcs. With the other arms and $s$ fixed, the other arc determines its symbol. In the first arc the one remaining row or column is now uniquely determined if it exists. Accordingly there are at most $n^k$ stars for this collision. The finite union of these exceptions is negligible.

If there are $o(n^3)$ boxes, the number of stars having any prescribed arc and its reverse occupied is at most $|D|\,o(n^3)n^{k-2}=o(n^{k+1})$ for $k\ge2$. This gives the last assertion of §1.

## 5. A hereditary form on individual matchings

For every fixed $\alpha,\delta>0$ and $k$ there is $c>0$ such that in **any** order-$n$ partial square, all but at most $\alpha n$ symbols have the following property. Every subset of at least $\delta n$ of their matching edges contains at least $cn^k$ ordered copies of each $D$ with all its required crosses in the original square and distinct completing symbols. No density condition is needed for this conditional statement.

If this failed, take a violating subset of arms for each of at least $\alpha n$ symbols, and pass to at least $\alpha n/3^{\binom k2}$ of the symbols with the same failing $D$. Their union forms a subfamily of density at least $\alpha\delta/3^{\binom k2}$. Apply §1 to this subfamily, requiring even the completing edges to lie inside the union. Taking $c$ smaller than that theorem's constant gives a contradiction. When the original square has few boxes one can likewise require all specified reverse crosses to be absent in the original square by the final count of §4.

In particular a typical large matching cannot have a linear-sized acyclic subset of arms in the directed graph defined by the occupied crosses. This follows by requiring a directed triangle. A directed triangle on three arms uses six edges on ten vertices and is compatible with the elementary four-edge exclusion. The argument does not force both crosses on an individual pair.

