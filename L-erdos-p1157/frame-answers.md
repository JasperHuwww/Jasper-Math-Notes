# Two different triangle answers at the energy bound

**Update, 2027-01-01.** [Frame exclusion](frame-exclusion.md) now gives the sharp regular subcubic threshold $d>1/4$ for a single real energy-saturating signing. The original argument below remains available.

[PROOF, provisional hand proof] The following uses neither a linear packing nor a diverging family of tests. Consider an asymptotically regular partial Latin sequence of density $d>1/4$ with $o(n^3)$ four-entry sets on at most seven letters. Use the normalization, subsequence and minimum degree convention of [frame gap §1](frame-gap.md). Suppose two real admissible pair signings each asymptotically attain (1) of [shadow frames](shadow-frames.md), and their answers differ on $\Omega(n^3)$ physical shadow triangles. Then all three shadows have constant cuts, and each signing obeys the four-class conclusion of [signed tip stability](signed-tip-stability.md). The class maps can differ between signings. The same holds for an energy-saturating distribution with two independent draws disagreeing in mean on a positive fraction of physical triples, counting only disagreements on shadow triangles.

## 1. Recovering a same-part dot magnitude

In **any** of the finite real systems, let $x,x'$ be distinct representatives modulo sign on the first part. Define
$$
     M(x,x')=\max_{(x,y,z)\ \mathrm{supported}}
                  \left||x'\cdot y|-|x'\cdot z|\right| .         \tag{1}
$$
This is a maximum over the actual class law, with no conditional averaging. Orient the two first-part representatives for $x\cdot x'=D\ge0$. At an incident triple orient the other vectors for $x=y+z$. The expression at that triple is at most $D$, and gives equality if either reading is zero or the two signs are opposite.

Suppose $M(x,x')$ and $M(x',x)$ are both strictly smaller than $D$. Then both readings of $x'$ are strictly positive at **every** such oriented triple, and likewise in reverse. Every $y$ with $x\cdot y>0$ has such a completion. Consequently $z=x-y$ satisfies $x'\cdot z>0$, so $y'=x'-z$ belongs to the second part. The reverse condition gives $x\cdot y'>0$. This iterates a nonzero translation $y\mapsto y+x'-x$ on a finite set, impossible. We have proved
$$
        D=\max\{M(x,x'),M(x',x)\},                               \tag{2}
$$
with no assertion about either directed maximum alone.

## 2. Reading a triangle

Suppose the three class maps of the finite system are known and the absolute cross readings and the support of the class triple law are known. At a class triangle $(x',y,z)$ let $x$ be the true class completing $y,z$. If $x'=x$ the answer is positive. Otherwise, orient for $x=y+z$. Then $y\cdot z<0$ and the product of the three minus signs at the pair readings gives a positive answer exactly when
$$
             |x\cdot x'|= |x'\cdot y|+|x'\cdot z| .              \tag{3}
$$
Both terms on the right are nonzero. By (2) this is determined by the stated data alone. In particular there is no sign choice in the predicted answer after the three unsigned arrays and the supported triples of **classes** are fixed. The same calculation works in any orientation.

## 3. Comparing two physical tests

On a joint subsequence take finite systems for both tests and joint limiting class frequencies on each part. The unsigned block kernels agree on the positive-mass joint classes by [frame probes §3](frame-probes.md). These kernels are bounded by $1/(2d)<2$ since the physical half cap applies to each of their fixed class rectangles. If the shadows fail to approach constant cuts, pass to a subsequence bounded away on some part. Both systems then have only singleton unsigned types by [two profile gap](two-profile-gap.md).

Consequently the two class partitions coincide up to relabelling and $o(n)$ letters. Indeed a class in one system cannot overlap two different classes in the other in positive limiting mass, because their two unsigned profiles would agree against all positive-mass classes of the other parts. Apply the same argument in reverse. The supported triple law is then common as well, since it is the image of the same uniform physical entry up to $o(1)$ in probability. Formula (2) and the triangle rule (3) give identical predicted answers on all common class triangles. Exceptional physical pairs affect $o(n^3)$ triangles. The exceptional letters and pairs with zero predicted kernel likewise cost $o(n^3)$ in total. This contradicts the assumed discrepancy.

For the distribution version, the uniform asymptotic lower bound implies that independent draws both achieve the bound within a vanishing tolerance with probability tending to one. A positive mean discrepancy then gives a pair as above. With constant cuts we may apply the four-class result to each near-saturating test. No hypothesis about the prevalence of such test pairs in a general BES-free table is inferred.

## 4. Sharp threshold for two answers

Under the regularity and subcubic hypotheses with $d>1/4$, any two energy-saturating tests have disagreement proportion on loose triangles in
$$
                          \{0,1/4,3/8\}+o(1).
$$
Indeed on every subsequence of positive limiting disagreement the cuts are constant by §3. Apply [signed tip probes §4](signed-tip-probes.md). Equivalently the two balanced four-class coordinates on actual entries concatenate to a uniform translate of a common binary subspace on each part. On a shadow triangle the sum is uniform on that subspace in the limit. A nonzero disagreement requires dimension three or four, giving the last two values. In particular there is then a joint balanced binary quotient of order eight or sixteen up to $o(n^2)$ exceptions. The statement about proportions is well defined since triangle removal gives $\Omega_d(n^3)$ shadow triangles from the edge-disjoint actual entries.

The threshold $1/4$ is sharp for this two-test conclusion. Take the equal two-index groups in [frame examples §§1–4](frame-examples.md), with all $h_i=1$ and binary tags under addition. Use the untwisted signs and the signs twisted by one nonzero binary functional on the tags. On an index triangle the answer changes exactly when the three tag bits have odd sum. On a star the three central index readings still occur twice, so the answer never changes. The tags on a uniform shadow triangle are independent and uniform since every compatible pair of classes is fully occupied. The proportion of index triangles is $(1/2)/(1/2+8/8)=1/3$, giving disagreement $1/6$. Both tests saturate the bound. Taking the product with one colour of three stars keeps this ratio on shadow triangles, and on loose triangles up to $o(1)$. The product has regular density $1/4$, nonconstant cuts and subcubic BES count. This example does not have zero BES count.
