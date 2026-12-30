# A half gap above the local intercalate threshold

[PROOF, provisional hand proof conditional on the cited inputs] This uses [marked Mantel](marked-mantel.md) and the earlier [group gap](group-gap.md). The group step invokes the full three-orientation half theorem on finite group tables. It is not a one-orientation colour theorem.

## 1. Statement

There are absolute $\epsilon,c>0$ with the following property for all sufficiently large $m$. Let $T$ be an arbitrary order-$m$ partial Latin table with $I$ intercalates. Suppose
$$
                       4I/m^3\ge 1/2-\epsilon .
$$
Every $E\subseteq T$ of size at least $(1/2-\epsilon)m^2$ has at least $cm^3$ unordered four-sets spanning at most seven points. The ambient table is not required to be full. This replaces the much higher intercalate requirement in [intercalate cube §1](intercalate-cube.md), at the price of qualitative constants and additional inputs.

Suppose otherwise. Choosing both constants tending to zero, we have a sequence with $N(E)=o(m^3)$ and $|E|/m^2\to1/2$ by [half cap §1](half-cap.md). By [marked Mantel §§1–5](marked-mantel.md) the ratio $4I/m^3$ tends to $1/2$ and the three bit partitions there exist. After discarding $o(m^2)$ cells, we have four almost full tables on the class triples of bit sum zero. Every block has three part sizes $(1/2+o(1))m$ and has marked density $1/2+o(1)$ in its own units, by the marked cut on rows and columns. In fact one block of marked density at least $1/2-o(1)$ suffices.

We show that each block embeds up to $o(m^2)$ errors in a group table of order $(1/2+o(1))m$. For convenience we give the full rounding argument, related to [domino groups §3](domino-groups.md) and [Pasch charts §2](ramsey/pasch-charts.md).

## 2. Two commuting families

Fix one row class $X_0$ and the chosen block on columns $Y_0$ with labels $A$. Denote the other column and label classes by $Y_1,B$. Pad each of these five sets separately to their maximum size $l$ with dummy vertices, so $l=(1/2+o(1))m$. Consider the two near-full blocks on $X_0$. For each $a\in A$ complete its matching $X_0\to Y_0$ to a bijection, using $P_a$ also for the inverse in the opposite direction. Do the same for $b\in B$ in $X_0\to Y_1$. For any given row only the original images are known to be pairwise distinct. Choose anchors $a_0\in A,b_0\in B$ and on $X_0$ set
$$
                    T_a=P_{a_0}P_a,\qquad S_b=P_{b_0}P_b .
$$
For suitable anchors the mean normalized Hamming distance satisfies
$$
                 \mathbb E_{a,b} d(T_a S_b,S_b T_a)=o(1).          \tag{1}
$$
In the original unpadded host, with uniform independent anchors and inputs, interchange each of the two $A$ letters with each of the two $B$ letters. For a fixed letter list the prefix permutes the starting part onto one part after arbitrary separate completions of the *whole* matchings. A uniform start in $X_0$ pays only a bounded factor compared with the whole part. Each of the four interchanges therefore fails with probability $o(1)$ by the cross-class conclusion of marked Mantel §4. On the two outer four-letter walks, the separate block completions differ from these actual moves with probability $o(1)$. Indeed each letter in each such walk occurs in a prescribed block, and each block has $o(l^2)$ missing incidences. Use the prefix bijections and average over the letters. Dummy starts and labels have negligible probability. Only the two outer walks have to use these particular blocks. The intermediate walks can use both row classes. Averaging proves (1).

## 3. Multiplication seen at one point

For uniform $o\in X_0$ the map $a\mapsto T_a o$ is injective on the original labels occurring at $o$ and misses only $o(l)$ points in mean. Similarly for $b\mapsto S_b o$. For uniform $a,c$ set $s$ by
$$
                         T_s o=T_a T_c o                         \tag{2}
$$
using only the original labels at $o$ to choose $s$. This is possible except with probability $o(1)$ over $o,a,c$. Indeed condition on $o,a$ and use the nearly uniform distribution of $T_c o$. More precisely, off the missing $c$ incidences the atom mass of $s$ conditional on $o,a$, without renormalization, is at most $1/l$ by injectivity.

For an additional independent $b$, commute $S_b$ past $T_s$ at $o$, and past $T_a,T_c$ at the corresponding inputs in (2). The first error is negligible by the preceding atom bound at each $o$ and (1). On the right one may discard the requirement of (2) to bound errors and use uniformity of $o$ and $T_c o$ for fixed letters. Hence
$$
                       T_s S_b o=T_a T_c S_b o
$$
with probability $1-o(1)$ including the domain exclusions. Replacing $S_b o$ by a uniform point costs $o(1)$ on average since the original $b$-images there were injective. Fix a single $o$ for which $a\mapsto T_a o$ misses $o(l)$ points on the original labels, and for all but $o(l^2)$ pairs $a,c$ the actual $s$ in (2) exists and $d(T_aT_c,T_s)=o(1)$ uniformly, with slow errors.

## 4. Rounding the translations

Keep a set $D\subseteq A$ of $l-o(l)$ original labels at $o$, each with $l-o(l)$ original incidences and each with the preceding product estimate for all but $o(l)$ right inputs $c$. Distinct kept permutations are at distance $1-o(1)$, by the original disjointness. For every $a\in D$, all but $o(l)$ choices $c\in D$ have
$$
                    d(T_a T_c,T_s)=o(1),\qquad s\in D .           \tag{3}
$$
Indeed, for fixed $a$, (2) makes the output $s$ injective on the successful $c$'s, so unkept outputs cost $o(l)$. By inversion we also have the partial injection $s\mapsto c$ with $d(T_a^{-1}T_s,T_c)=o(1)$ on $l-o(l)$ inputs.

Consequently any word $W$ of length at most four in kept permutations and their inverses sends all but $o(l)$ translates $T_c$ by left multiplication to within $o(1)$ of a kept translate. This follows by composing at most four partial injections in (3) and using bi-invariance. All errors are uniform over these words. For two such words, use a common successful input to see that their distance is $o(1)$ or $1-o(1)$. Thus distance less than $1/2$ is an equivalence on these words for large $l$. Also each word shortens to a word $T_sT_c^{-1}$ up to $o(1)$, using any successful input.

Take classes represented by words of length at most two and multiply by concatenating and shortening. This is well-defined by the distance gap and bi-invariance, and associative by comparing either bracketing to the same unshortened product of three representatives, with $o(1)$ total distance. The empty word and inversion give the identity and inverses. Write $L$ for this finite group and $D'$ for the image of $D$ under $a\mapsto[T_a]$. These images are distinct. For each $g\in L$, $|gD'\cap D'|\ge l-o(l)$ uniformly by the partial injections. Summing this bound gives
$$
                 l-o(l)\le |L|\le |D'|^2/(l-o(l))=l+o(l).
$$

## 5. Actual entries

Map a retained label $a$ to $[T_a]$, a row $T_c o$ to $[T_c]$ and a column $P_{a_0}T_s o$ to $[T_s]$, for kept indices on the respective axes. The maps are injective. By (2)–(3) the table entry at row $T_c o$ with label $a$ has column image $[T_a][T_c]$ for all but $o(l^2)$ pairs, after also discarding the missing actual positions. This is a group table with permuted parts, on the **original** incidence triples. Restricting to the marked set retains at least $(1/2-o(1))|L|^2$ triples. By [group gap §1](group-gap.md) this gives $\Omega(m^3)$ four-sets as claimed.

The construction in §§2–5 up to the application of the group theorem also applies to the whole-host fixed-palette statement at the end of marked Mantel §5. It yields an almost full coloured group table. A palette conclusion there still needs the corresponding result on groups. In particular we make no such deduction here for arbitrary fixed palettes or for arbitrary positive marking densities.

## 6. An equivalence for all fixed palettes

For either convention below, the following statements are equivalent.

1. For every fixed $q$ every $q$-colouring of every sufficiently large finite group table of order $l$ has $\Omega_q(l^3)$ monochromatic configurations.
2. For every fixed $q$ there exist $\epsilon_q,c_q>0$ such that in every sufficiently large partial Latin table with $4I/m^3\ge 1/2-\epsilon_q$, each $q$-colouring of the occupied cells gives at least $c_qm^3$ monochromatic configurations.

Use the same convention in both statements, either four distinct triples on at most seven points, or nontrivial matched rectangles in a prescribed projection. In the first convention the forward implication is §§1–5 using the whole-host variant. In the second it is [odd paths §§1–5](odd-paths.md). Both use a contradicting sequence with $q$ fixed.

Conversely, double a group $L$ of order $l$, with each part indexed by $(i,x)\in\mathbb F_2\times L$. The matching of label $(0,a)$ sends rows $(0,x),(1,x)$ to columns $(0,xa),(1,xa^{-1})$. The matching of label $(1,b)$ sends them to $(1,bx),(0,b^{-1}x)$. These form a Latin square of order $m=2l$. Every two labels from opposite classes interchange on every row by associativity. For example from $(0,x)$ both orders lead to $(1,bxa)$. Inside either class a pair interchanges on every row or none, according to whether the relative translation is a nonidentity involution. Hence
$$
                  4I/m^3=\frac12+\frac{|\{g\ne1:g^2=1\}|}{2l}.    \tag{4}
$$
In each of the four blocks the table is a group isotope even with the three roles fixed. The label is one of $x^{-1}y,y^{-1}x,yx^{-1},xy^{-1}$ in local coordinates, and inversion of the output if required suffices to put row first. Pull a bad $q$-colouring back in each block using **disjoint** palettes there. Every monochromatic configuration lies in one block, giving failure with $4q$ colours. This proves the equivalence, with no assertion for the same fixed $q$ in the reverse implication.

One unconditional consequence is that a positive fraction of involutions in a finite group forces cubic monochromatic rectangles for every fixed palette in its table, in a single projection. Indeed (4) has a fixed surplus over half, so [local triangles §§1–5](local-triangles.md) applies with $4q$ colours. Equivalently any failing sequence of group tables in this palette problem must have $o(l)$ involutions.

[Finite tests](code/check_codex_four_charts.py) cover 6,181 admissible marked graphs through six vertices with a prescribed half marked, including 14 equality cases, and 5,280 anchor charts on seven doubled groups in all axis orders. The groups include a noncommutative odd example of order 21. There are also 110 regular binary support tests and 134,184 closing-step recoveries in cyclic tables for the one-projection argument. These are checks of finite identities only.
