# Exact maximum regular density for a nonconstant saturating system

[PROOF, provisional hand proof] The finite optimization $D_*$ of [frame realization §3](frame-realization.md) is **two**. In the regular subcubic setting the one-test boundary for nonconstant equality is therefore **$1/4$**, attained by [frame examples](frame-examples.md). The proofs below exclude the three alternatives in [frame turns](frame-turns.md). All references to lengths, masses and readings below use its scale.

## 1. Parameters

Suppose a nonconstant system has original dot cap $T<1$. Write $r$ for its dimension. The second moments before scaling give $r\ge5$ and $r\le7$, since $1\le\|x\|^2<2$ then and rank four forces constant unsigned kernels. In the present scale the greatest squared length is two. Every marginal second moment matrix is $sI/4$ with $s>1$, and the mean absolute reading on each other part is $s/2$. Distinct representatives on any parts have absolute reading strictly below $s$. All readings against a maximal class on distinct classes are zero or one.

First suppose a double occurs at a maximal anchor $x$, so by the reduction every part has $a$ maximal classes of mass $p$ and $b$ shorter classes of mass $p/d$ and squared length $1+d$, where $d=1/2$ or $1/3$. The two counts are common across parts by the total mass and trace. Put $N=s/(2p)$. We have
$$
           a+b/d=2N/s<2N,\qquad
           rN/2=2a+(1+d)b/d.                                   \tag{1}
$$
Triples with a maximal letter have either three maximal letters or a maximal letter and two shorter ones. In the latter case the two shorter ones have absolute mutual reading $d$. In an all-short triple the readings are $(1+d)/2$. The support law gives **unique** completions for every nonzero cross reading.

## 2. A residue calculation

Write $m=1/d$. For all classes $u,v$, even on the same part, $m\,u\cdot v$ is integral. At $m=3$ this follows on cross pairs by the preceding list. Express a class as a signed sum of two on the other parts to cover the same-part pairs.

At $m=2$, twice every class vector is an integral sum of maximal vectors. Indeed at every double the two vectors $K\pm e_i$ are both maximal by (6) of [frame turns](frame-turns.md). Their sum and difference give $2K,2e_i$. Adding or subtracting $x$ gives doubles of the actual active vectors at all short indices on both lists. By §5 of that note each inactive class is itself a signed sum of active vectors. This proves the assertion and hence integrality, since maximal vectors have integer readings everywhere. In particular no all-short triple occurs at $m=2$, as its absolute readings would be $3/4$.

For any oriented vector $v$ in the system consider its list of residues
$$
                  \big(m\, v\cdot w\bmod m\big)_w
$$
against one representative of every class. These lists add on vector sums. Every maximal letter has zero list. Every short letter has nonzero list since $m(1+d)=m+1$. The short vectors on an actual triple with a maximal letter therefore have identical lists up to sign.

All short classes have the **same** list up to sign. Indeed at the chosen anchor each short $y_i,z_i$ pair has this property via $x$. Every short $k$ occurs on a triple with one of this pair and a maximal completion, for **every** short $i$, by the double readings in (6) of frame turns. Both short lists are nonempty. Every remaining short class is a signed sum of two classes already treated, by §5 of that note. Its list is nonzero and lies in the same one-dimensional space modulo the prime $m$. Every nonzero multiplier is $\pm1$.

Orient the short vectors to give identical lists. Thus the scaled inner products $m\,u\cdot v$ of **all** short vectors are one modulo $m$, by evaluation at $v$ and its self reading. Distinct short classes have absolute inner product strictly less than $1+d$ by Cauchy and distinctness modulo sign. Cross-part coincidence is impossible by strict completion. Consequently the following are the only readings on distinct short classes:
$$
        m=2:\quad \pm1/2,\qquad
        m=3:\quad 1/3,\ -2/3 .                                  \tag{2}
$$
In particular all short cross pairs are neighbours.

## 3. Counting short lines

For any short class the $b$ short neighbours on each other part are partitioned into triples with a maximal letter and all-short triples. Let $j$ be the number of the former on each side, equal since the all-short triples pair the two short lists bijectively on their used subsets. There are also $j$ maximal neighbours per other part. At $m=2$ we have $j=b$. Summing the absolute readings with masses on one part gives
$$
                   N=2j+(b-j)(1+d)/(2d)=2b                     \tag{3}
$$
in both cases.

At $m=2$, the $3b$ unit-normalized short lines have mutual absolute reading $1/3$. At $m=3$, append a common coordinate $1/\sqrt6$ to the oriented short vectors and normalize. Their squared norms before normalization are now $3/2$, and the two readings become $\pm1/2$. In either case, in dimension $l=r$ or $l=r+1$ respectively we have
$$
                 3b\le \frac{8l}{9-l}                           \tag{4}
$$
for $l<9$. Indeed the Gram matrix of $n_0=3b$ unit vectors has trace $n_0$ and squared Frobenius norm $n_0+n_0(n_0-1)/9$. Apply Cauchy on at most $l$ eigenvalues.

At $m=3$, (1),(3) imply $a<b$ and $r=4+2a/b$, so $r=5$ and $b=2a$ is even. By (4), $3b\le16$, hence $b\le4$. But in the second moment in the direction of a short vector on its own part, the short classes alone cost
$$
                  3p(16+b-1)/9\ \le\ s(4/3)/4=4bp/3 .
$$
Thus $b\ge5$, a contradiction.

At $m=2$, similarly $a<2b$ and $r=3+2a/b$, so $r=5$ or $6$. Let $h,l_0$ count the maximal and short neighbours of any maximal class on one other part. They are the same on both sides by the matching. For the chosen anchor we have $h+2l_0=N=2b$. We will only use their averages and a pointwise upper bound on $l_0$.

Fix a part for the maximal anchor. Each of the $b$ short classes on another part meets $b$ maximal letters on the fixed part by $j=b$. Thus the average of $l_0$ over maximal anchors on the fixed part is $b^2/a$. At every anchor with $l_0>0$ the short $e_i$ are orthogonal of squared length one. Indeed on a distinct short pair $y_i,y_j$ the reading $1/2+e_i\cdot e_j$ is $\pm1/2$ by (2). The minus sign would give $e_i=-e_j$ and hence $y_i=z_j$, impossible. Their mass at each $y_i$ is $2p$. Each maximal $e_j$ has $|e_i\cdot e_j|=1/2$ against a short $e_i$, since the cross reading $y_j\cdot z_i=1/2-e_i\cdot e_j$ is zero or one. Dotting the zero mean in (3) of frame turns with a short $e_i$ now requires $h\ge4$. Thus $l_0\le b-2$, a bound also valid at $l_0=0$ since a double exists somewhere. In particular
$$
                        b^2/a\le b-2 .
$$
At $r=5$ we have $a=b$, impossible. At $r=6$, $a=3b/2$ gives $b\ge6$ whereas (4) gives $3b\le16$. This excludes both mixed-length cases.

## 4. All letters maximal

It remains to consider a system with all squared lengths two. Masses agree across every incident pair by (2) in frame turns, and any two same-part classes have a common neighbour. Thus each part has $L$ classes of mass $1/L$, with $s=8/r$. Put $c=2L/r$. Each class has $2c$ cross neighbours on each other part by (1) of frame turns. Within a part the Gram matrix satisfies $G^2=cG$, with diagonal two and all other entries $0,\pm1$. The graph on that part joining nonorthogonal pairs therefore has degree $2c-4$.

Suppose two adjacent representatives $x,x'$ are oriented for $x\cdot x'=1$. Then $x-x'$ is absent from the entire system up to sign. If present on another part it would complete with $x$ to $x'$ on the wrong part. If present on this part, choose a common cross neighbour $y$ with $x\cdot y=x'\cdot y=1$. The signs agree after orientation since opposite signs would make $y-x$ read with magnitude two against $x'$. Now $y-x$ meets $x-x'$ with reading one, forcing $y-x'$ in the same part as $y$, whereas completion with $x'$ puts it in the third part. This also shows that each common same-part neighbour of $x,x'$ has product of its two readings positive, since otherwise it is the line $x-x'$ by equality in Cauchy. The off-diagonal Gram identity gives exactly $c-4$ such common neighbours. Thus $c$ is integral and at least four if any edge exists.

Normalize the full set of $n_0=3L$ representatives to unit vectors $v$. The fourth tensor moment gives
$$
 \left\|n_0^{-1}\sum_v v^{\otimes4}\right\|^2
       =\frac{1+(n_0/r-1)/4}{n_0}\ \ge\ \frac{3}{r(r+2)} .
$$
The equality on the left uses isotropy and absolute readings $0,1/2$ off the diagonal. The lower bound follows by subtracting the tensor with entries
$(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/(r(r+2))$
and squaring. Thus $c\le2(r+2)/(10-r)$. If equality holds and there is a graph edge, the additional unit direction along $x-x'$ would have fourth moment $1/(4r)$ against the list, by its integral readings before normalization and its absence. This contradicts the required $3/(r(r+2))$.

For $r=5,6,7$, the only remaining case with a graph edge is $r=7,c=4$, since $rc$ is even. We reduce this case below. If there are no graph edges then $c=2$, each part is an orthogonal basis, and the argument of [frame gap §6](frame-gap.md) works verbatim in dimensions five through seven. Namely the other vectors have four coefficients $\pm1/2$ on the first basis and no other nonzero coefficients. Flipping one such sign exchanges their parts. Two different four-element supports from opposite parts would have to be orthogonal since a signed sum giving a single basis vector is impossible. Flip one common coordinate and one outside the other support, staying in the same part and destroying orthogonality. Thus all supports coincide, impossible by isotropy for $r>4$.

## 5. The remaining graph with fourteen classes

At $r=7,c=4$, a fixed maximal row $x$ has **eight** neighbours in each other part. Write $y_i=x/2+e_i$, $z_i=x/2-e_i$ as in frame turns. For $i\ne j$ the value $e_i\cdot e_j$ is $1/2$ or $-1/2$, since $y_i\cdot z_j=1/2-e_i\cdot e_j$ is zero or one. A negative reading there would force $y_i+z_j$ to be the original row by its reading two against $x$, contradicting distinctness of the indices. Also $\|e_i\|^2=3/2$ and $\sum e_i=0$. The graph on these eight indices joining the $+1/2$ pairs has degree two by dotting the sum with each $e_i$. It is a subgraph of the same-part graph on $Y$, which has no triangles by $c-4=0$.

Take any path $i,l,j$ of length two on distinct indices. The endpoints have dot product $-1/2$ between their residuals, and hence $u=y_i-z_j=e_i+e_j$ is a row. Its reading at $y_l$ is one, so $y_l-u$ belongs to the third part. Its reading against $x$ is one, so it equals $z_k$ for some $k$, giving
$$
                        e_k=e_i+e_j-e_l .
$$
Dotting with $e_i,e_j$ gives $1/2$ at both, and dotting with $e_l$ gives $-1/2$. Thus $k$ is a second common neighbour of $i,j$ and the four vertices form an entire cycle component. The row $u$ reads with magnitude one against all eight second-part neighbours of $x$. Indeed its dot with $e_i,e_j,e_l,e_k$ is one, and with each of the four remaining vectors it is minus one. The same holds in absolute value against the eight third-part neighbours. Since this exhausts both neighbourhoods, $u$ repeats the unsigned profile of $x$. These two are distinct as $u\perp x$. This contradicts [two profile gap](two-profile-gap.md).

Together with [frame maxima](frame-maxima.md) and [frame turns](frame-turns.md) this excludes every nonconstant real system under original cross cap strictly less than one. The boundary examples with two indices per group have cap exactly one. Thus $D_*=2$.

## 6. Consequence for one signed test on a physical table

Take the minimum-degree convention and macroscopic energies of [shadow frames §§1–3](shadow-frames.md), on any subsequence with the requisite limits. For a regular or asymptotically regular table with $o(n^3)$ four-entry sets on at most seven letters, suppose a **single** real sign test compatible with the actual entries asymptotically attains the energy lower bound. If $d>1/4$, all shadows have constant cuts and the sign rule and the actual entries have the balanced four-class structure of [signed tip stability](signed-tip-stability.md). Indeed the physical half cap applied to each fixed class rectangle bounds the finite system's relative pair densities by $1/(2d)<2$, which now forces rank four. No disagreement assumption is needed. The same conclusion holds above density $1/2$ without any BES count assumption by the trivial rectangle bound. Both thresholds are sharp for these implications by [frame examples](frame-examples.md) with and without the three-stars factor.

For irregular degrees there is an immediate sufficient condition. Put $m_U$ equal to a uniform asymptotic lower bound for the nonzero normalized degrees on part $U$. In the subcubic case the same transfer works whenever $m_Um_V>d/4$ on all pairs. Indeed the finite relative pair densities are at most $d/(2m_Um_V)$. Here the uniform-entry marginals of any class are at least its physical proportion times $m_U/d$, and its joint mass on a pair rectangle is at most the product of those physical proportions divided by $2d$ up to $o(1)$. This gives rank four and the four-class conclusion **in the entry marginals**. In physical coordinates the unsigned model is then the product of the degree weights, which need not be constant. The sign conclusion follows from the rank-four frame with independent pair marginals by §§4–5 of the stability note. No source of a saturating test in a general BES-free table is assumed.

## 7. A finite alternative using only leading singular values

Fix $\eta,\gamma,\kappa>0$. There are a finite integer $J$, a tolerance $\xi>0$ and an order threshold such that the following holds for all larger orders. Assume the three parts have size $n$, $d=|T|/n^2\ge1/4+\eta$, every normalized degree is at least $\kappa$ and differs from $d$ by at most $\xi$, and at most $\xi n^3$ four-entry sets use at most seven letters. Give the shadows real signs whose product fails on at most $\xi n^2$ actual entries. Compute
$$
      E_J=\sum_{i=1}^{J}\big(\sigma_i(P)^2+\sigma_i(Q)^2+
                                      \sigma_i(R)^2\big).
$$
If $\operatorname{tr} ABC\le-E_J/6+\xi$, all the following hold.

* Each shadow has cut discrepancy at most $\gamma n^2$ from $d$.
* There are four-class maps with class sizes within $\gamma n$ of $n/4$, at most $\gamma n^2$ violations of the binary sum equation on actual entries and at most $\gamma n^2$ wrong shadow signs per part pair after vertex gauges.
* On every part pair the tail squared energy **through $J$**, starting at index two, is at most $\gamma$.

With $d\ge1/2+\eta$ one can omit the four-entry count assumption. No explicit value of $J$ or $\xi$ is given.

Indeed, if the conclusion fails, take $J\to\infty$, $\xi=1/J$ and violating orders at least $J$. Make $d$, all fixed-index singular values, the truncated energies and the trace converge on a subsequence. The limiting energy $E$ of shadow frames is at most $\lim E_J$ by testing every fixed prefix. The trace lower bound there and the assumed upper bound then force
$$
            -E/6\le\lim\operatorname{tr} ABC\le
                        -\lim E_J/6\le-E/6 .
$$
Thus the hypotheses of §6 hold, and no energy is lost between the fixed-index limits and these prefixes. The first two conclusions follow from §6. The third follows since $E=3$ and the leading unsigned singular values are one by the marginals. This proves the alternative.
