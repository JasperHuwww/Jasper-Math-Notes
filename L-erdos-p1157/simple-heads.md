# Positive density via soluble kernels over individual simple quotients

[PROOF, provisional hand proof using local transfer lemmas] This addresses **arbitrary fixed density** on a subclass of the families in [seven images](seven-images.md). It uses the full low-representation transfer in [matched weights §§1–6](matched-weights.md). It has no degree-seven cutoff and does not use Schreier's theorem.

## 1. Hypotheses and result

Let $G_n$ be a sequence of finite perfect groups satisfying the uniform bounded-index abelianization condition [seven images (1)](seven-images.md). Say that a fixed finite group recurs if it is a quotient of infinitely many $G_n$. Recall that a finite group is monolithic if it has a unique minimal nontrivial normal subgroup.

Assume that every nontrivial **centreless monolithic** recurring quotient $P$ has a soluble normal subgroup with nonabelian simple quotient $S$. This normal subgroup is unique. Indeed $P$ is perfect and every simple quotient must kill the soluble subgroup, so has that same kernel.

For each fixed nonabelian simple $S$, assume at least one of the following.

1. The orders of the indicated recurring groups $P$ over this $S$ are bounded in terms of $S$.
2. The numbers of normal subgroups of $G_n$ with quotient isomorphic to $S$ are bounded in terms of $S$.

The choice is allowed to depend on $S$. The first condition is equivalent here to a bound on the derived lengths of the soluble kernels. A bound on length implies a bound on order because an index-$|S|$ subgroup of $G_n$ has each fixed derived subgroup of bounded index in $G_n$.

Then for every $\delta>0$ the multiplication tables of $G_n$ have a uniform square bound at density $\delta$, with any one prescribed pivot. In particular at growing order there are $\Omega_\delta(|G_n|^3)$ distinct matched four-sets in every such mark, with constants allowed to depend on the sequence. A bounded-index subgroup sequence satisfying the hypotheses suffices by restricting to a dense pair of its left cosets.

The first hypothesis permits noncentral soluble normal subgroups. The second permits an unbounded series of extensions over a fixed simple group provided the number of such simple kernels is bounded, and it also permits arbitrarily many independent simple kernels with bounded extensions. Multiplicity and extension size are controlled separately for each fixed simple group.

## 2. A slowly increasing cutoff

By [independent groups §2](independent-groups.md), for every fixed $d$ all representations of dimension at most $d$ have bounded image order, say at most $M(d)$. Choose $d_n\to\infty$ sufficiently slowly that **all** quotients of $G_n$ of order at most $M(d_n)$ recur, after finitely many terms. This follows by finiteness up to isomorphism at a fixed order bound. There is no uniformity requirement for the first index at which the cutoff can be used.

Let $E=E_n$ be the simultaneous image through degree $d_n$. It is perfect. For an individual irreducible image $J$ take $J/Z(J)$, which is centreless. Indeed if an element is central modulo the centre, its commutator with the whole group is a homomorphism to the centre, trivial by perfectness. This projective quotient detects the image up to scalars by irreducibility.

Each centreless group $B$ embeds subdirectly into centreless monolithic quotients. For each minimal normal subgroup $A$ take a normal subgroup $L$ maximal with $L\cap A=1$. Every nontrivial normal subgroup modulo $L$ then contains $AL/L$ by minimality of $A$. This image of $A$ is not central since $[A,B]=A$. Thus the quotient is monolithic and centreless. The intersection of the chosen $L$ is trivial, as it cannot contain a minimal normal subgroup. Apply this to each $J/Z(J)$. The resulting maps on $G_n$ have the form in §1 by the cutoff.

## 3. Grouping by the kernel on the original group

As in [seven images §3](seven-images.md), group these maps by the kernel $N\lhd G_n$ of their simple quotient. Let $B_N$ be their joint image within this group of maps. It is perfect and has a soluble normal subgroup with quotient $G_n/N$. This follows by embedding the kernel into the product of the soluble kernels. There is no uniform derived length asserted if $N$ varies. Each $B_N$ has a unique simple quotient in the sense of quotient maps, with composite kernel $N$. The full joint image is $\prod_N B_N$ by the subdirect product argument there, since distinct simple quotient kernels give the full two-factor simple image.

The resulting surjection $E\to\prod_N B_N$ has central kernel $Z$, as the elements in the kernel act by scalars in each irreducible image. For each $N$ let $D_N$ be the derived group of the preimage of the single factor $B_N$. By [seven images §4](seven-images.md), the $D_N$ are perfect central extensions of $B_N$, commute pairwise and map jointly onto $E$ by multiplication. Each $D_N$ also has a soluble normal subgroup with simple quotient $G_n/N$. In particular **any** nontrivial image of $D_N$ has a quotient isomorphic to $G_n/N$. To see this take a simple quotient of that image and use perfectness.

## 4. A compact family among the factors

Assign each simple type satisfying alternative 1 to the first list, and all others to the second. For each fixed simple type $S$ in the first list, all $D_N$ of this type have bounded order. The corresponding kernel of $B_N\to S$ has bounded derived length by the hypotheses and the direct product embedding. Apply (1) of seven images to $N$ and its derived steps, then the elementary central bound there to $D_N$.

We need a different fact for the second list. For **each fixed** $d$ and any $N$, the joint image of $D_N$ through dimension $d$ has bounded order uniformly in $N,n$. Here is a verification that does not assume the bounded-index condition on these subgroups.

For each irreducible of $D_N$ of dimension at most $d$, conjugation on its endomorphisms descends to a representation of $B_N$ of degree at most $d^2$. Pull back to $G_n$. It has order of image at most $M=M(d^2)$. If one such image is nontrivial, $[G_n:N]\le M$ by the last statement of §3. Every such map kills $N^{(M)}$ since the image of $N$ is soluble of order at most $M$. Consequently the simultaneous conjugation image has bounded order by the bounded-index condition on $G_n$. If all the conjugations are trivial its order is one. The joint image of the original small representations of $D_N$ is perfect and is a central extension of this bounded group, since the kernel acts by scalars on each summand. The same central bound now proves the fact.

Let $D_*$ be the direct product of the $D_N$ on the second list. For fixed $d$, only a bounded number of these factors can have a nontrivial representation of degree at most $d$. Indeed its conjugation action on a nontrivial irreducible constituent is nontrivial by perfectness. Hence the simple type has order at most $M(d^2)$, leaving finitely many types, and for each such type alternative 2 bounds the number of factors. By the preceding paragraph the joint degree-$d$ image of $D_*$ therefore has bounded order. This implies in particular a uniform bound on the number of irreducibles through every fixed degree.

## 5. Choosing the order cutoff before any loss of density

Fix $0<\delta\le1$. For some **fixed** $T$ there is a uniform positive lower bound at density $\delta/2$ on the following products, taken over all $n$ and all sublists indicated:
$$
              D_* \ \times\!
              \prod_{\substack{N\text{ in a sublist of the first list}\\
                                [G_n:N]>T}}D_N .
$$
Otherwise take $T\to\infty$ and a sequence of counterexamples with square probability tending to zero. At each fixed degree $d$ the added factors eventually have no nontrivial representation through that degree by §4, since $T>M(d^2)$ eventually. Thus the product sequence has a bounded number of irreducibles through each fixed degree. If the orders stay bounded the identity step already contradicts vanishing. Otherwise [trilinear compactness §7](trilinear-compactness.md) gives (H) on a growing subsequence and [one-part counting](one-part-counting.md) gives the contradiction.

The remaining first-list factors have uniformly bounded order, since there are finitely many simple types up to $T$. In the whole direct product take a set of density at least $\delta$. Suppose its square probability can tend to zero. By [product steps §§2–3](ramsey/product-steps.md) that probability still vanishes on replacing all remaining first-list steps by the identity. This uses the abelian comparison via [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6). At least a $\delta/2$ fraction of the starting pairs on those factors have a section of density at least $\delta/2$ on the displayed product. Each of these has a uniform positive lower bound there, a contradiction. This order of choice of $T$ only requires a bound at density $\delta/2$ on the displayed products.

The resulting bound holds on $E_n$ by pulling back the set under the multiplication surjection of §3. Indicator bounds imply the weighted ones in [matched weights (2)](matched-weights.md) by restricting a $[0,1]$ weight of mean at least $\delta$ to values at least $\delta/2$. Apply §§1–6 there to $G_n\to E_n$. Every fixed degree is included eventually by §2. This proves §1. All pivots admit the same argument because solving the product identity for any of the three letters gives a group table up to bijections and transposition.
