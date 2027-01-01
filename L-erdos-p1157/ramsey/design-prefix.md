# A short-prefix transfer for extremal questions on uniform Steiner systems

[PROOF, provisional, priority independent review] This is a second route to [typical paths](typical-paths.md), with broader patterns but without the colour-profile equivalence. It uses two literature inputs. The comparison below is related to the ordered triple-system transfer of [Kwan, Theorem 2.4](https://arxiv.org/pdf/1611.02246#page=5), which compares with the triangle removal process. Here the reference is an unrestricted uniform set of blocks, and the loss in the exponent is quadratic in the exposed fraction. The argument below proves the comparison used here. No priority claim is intended.

## 1. Statement

Use $q,D,M$ as in [design entropy](design-entropy.md), $l=r-t$ and $U=\binom nr=MD$. Fix an $r$-uniform hypergraph $F$ with $k\ge2$ different edges, no isolated vertices and $v$ vertices. Suppose every subcollection of $j\ge2$ edges spans at least
$$
                          lj+t+1                                  \tag{1}
$$
points. Let $\pi(F)$ be its ordinary dense Turán density. With probability tending to one along admissible orders, **every** subset of at least $(\pi(F)+\delta)M$ blocks of a uniform labelled $S(t,r,n)$ contains
$$
                     \Omega_{\delta,F}(n^{v-lk})                   \tag{2}
$$
unordered copies of $F$, for any fixed $\delta>0$. In fact failure has probability at most $\exp(-\Omega_{\delta,F}(M))$. The limiting threshold $\pi(F)$ is best possible, since a uniformly relabelled dense $F$-free graph intersects any given host in at least its average size for some relabelling. An $r$-partite $F$ has threshold zero by the ordinary complete multipartite blow-up argument, also proved below.

This includes every $r$-partite configuration with equality for the full edge set in (1), at the scale $n^{t+1}$. In particular use the template of typical paths §1. A sublist of $j$ spokes without the central block uses at least $j+1$ path vertices and at least two centres if consecutive spokes occur. If no consecutive spokes occur, there are $2j$ path points and at least one centre. In either case there are at least $j+3$ points before expanding. With the central block, $j-1$ spokes use at least $j$ path vertices and there are three centre points. Adding $t-2$ common points and $j(l-1)$ private points gives (1). For $r$-partiteness give the core $t-2$ extra parts and the private points $l-1$ extra parts, in addition to the three indicated parts. This recovers the qualitative typical result at arbitrary fixed $k$ independently of the visible-interval argument.

## 2. A prefix comparison

Take a fixed $0<a<1$ and expose a uniformly chosen $m=\lfloor aM\rfloor$-subset $R$ of a uniform design. Call a possible prefix good if its uncovered $t$-sets support at most $((1-a)^q+o(1))U$ candidate blocks, meaning $r$-sets all of whose $t$-sets are uncovered. The vanishing error can be taken uniformly so that **in each fixed design** a random prefix is good with probability $1-o(1)$. Indeed all but $O(U/n)$ potential blocks have their $q$ different $t$-sets in distinct actual blocks. The exceptions meet an actual block in at least $t+1$ points and are bounded by $O(M n^{r-t-1})$. For every other candidate the chance of remaining uncovered is $\binom{M-q}{m}/\binom Mm=(1-a)^q+O(1/M)$. Replacing one prefix block by another changes the count by at most $2qD$. Exposure in a random ordering thus gives variance at most $m(2qD)^2$, by pairing the remaining permutations by a transposition at each choice. Chebyshev gives the uniform claim, for example with positive tolerance $n^{-1/4}$ up to a fixed factor.

Let $R_0$ be a uniform $m$-subset of **all** $U$ blocks. For every good $R'$ we have
$$
   \frac{\Pr(R=R')}{\Pr(R_0=R')}
     \ \le\ \exp\left(M\left[q\big(a+(1-a)\log(1-a)\big)+o(1)\right]\right).
                                                                    \tag{3}
$$
Prefixes without completions cost zero. For any other prefix there are $q(M-m)$ uncovered $t$-sets. Denote by $D_x$ the number of residual candidates containing such a set $x$. The average of $D_x$ is at most $((1-a)^{q-1}+o(1))D$ by goodness.

Apply the free-step entropy argument of [design entropy §2](design-entropy.md) to a uniform completion of the fixed prefix, with priorities on **uncovered** $t$-sets only and zero tilt. At a free $x$ of priority $p$, the conditional expected available count for a fixed completion is at most $p^{q(q-1)}D_x+O(D/n)$ by the same exceptional-intersection estimate, since every residual candidate uses only uncovered sets. Apply Jensen first over the priorities given freedom and then over $x$. Thus the log number of completions is at most
$$
 q(M-m)\int_0^1 p^{q-1}\log\left(
       p^{q(q-1)}((1-a)^{q-1}+o(1))D+O(D/n)\right)dp
 \ \le\ (M-m)(\log D+(q-1)\log(1-a)-(q-1)+o(1)).
$$
The errors inside the upper estimate can be positive. After extracting $\log D$, domination near zero is as in design entropy. Individual $D_x$ need no positive uniform lower bound.

By [Keevash, Counting designs, Theorem 6.1](https://people.maths.ox.ac.uk/keevash/papers/count-designs-final.pdf#page=21) the total log number of designs is $M(\log D-(q-1)+o(1))$. For the ratio in (3) subtract this, and add
$$
          \log\binom Um-\log\binom Mm
             =m\log D+M(a+(1-a)\log(1-a)+o(1)).
$$
This gives (3) with the stated coefficient. In particular the cost per prefix block tends to zero as $a\downarrow0$ after taking order limits.

## 3. The unrestricted sparse input

We use [Schacht, Extremal results for random discrete structures, Definitions 3.1–3.2 and Lemma 3.4, pp. 9–11](https://arxiv.org/pdf/1603.00894#page=11). We need the quantitative induction lemma at its last step, including its **exponential** failure bound and its **number** of edges. The existence-only conclusion of Theorem 3.3 would not suffice.

Make the $U$ possible blocks the vertices of a $k$-uniform hypergraph, with edges the copies of $F$ as unordered block sets. There are $\Theta_F(n^v)$ edges. Its dense threshold is $\pi(F)$ in the sense required there. Indeed for any fixed positive excess choose a large fixed order with extremal density less than $\pi(F)$ plus half that excess. A positive fraction of subsets of that order then contain a copy, by averaging the density. A copy has only $O(n^{s-v})$ extensions to $s$ points, giving the required dense bound. The limit defining $\pi(F)$ exists by averaging on subsets. For an $r$-partite $F$, use the ordered indicator of a dense $r$-graph with zero on repeated points. Duplicating the $r$ variables to the part sizes one by one and applying Jensen gives a lower bound equal to the density in ordered sampling to the power given by the product of those sizes. The $O(1/n)$ loss for repetitions is negligible. This proves $\pi(F)=0$.

Take $p_0=n^{-l-1/(2k)}$. Then $p_0^k n^v\to\infty$. To verify boundedness, for each $1\le i<k$ sum over a common root block and two copies through it with $j$ common blocks in total. For $j=1$ the number of choices is $O(n^{2v-r})$. For $2\le j\le k$ it is $O(n^{2v-lj-t-1})$ by (1). This includes coincident copies. To have at least $i$ additional selected blocks in each copy at sampling probability $p\ge p_0$, the probability is at most
$$
                       O_k(p^{2i}p^{-(j-1)}).
$$
Indeed choose $i$ blocks separately in each and use at most $j-1$ shared choices. Relative to $n^{2v-r}p^{2i}$ the additional terms are bounded by $O(n^{-1+(j-1)/(2k)})$. This verifies exactly the required second-moment bound for all $i$.

Use the lemma with $i=k$, the whole vertex set, density threshold $\pi(F)+\delta/2$, and $p=m/U$. We can assume $0<\delta<1-\pi(F)$ by decreasing $\delta$. For **any fixed** $a>0$, eventually $p\ge C p_0$ and $p\le1/\omega_n$ with for instance $\omega_n=n^{l/2}$. The constants of the lemma are independent of $a$. It gives, except with probability $\exp(-c m)$, at least $\xi p^k\Theta_F(n^v)$ copies in every subset occupying that fraction of the binomial sample. Conditioning on exactly $m$ blocks costs at most $U+1$ since $m$ is a mode. Thus for $R_0$ the failure probability is at most $\exp(-c' m)$ with $c'>0$ independent of fixed $a$ for large orders.

## 4. Return to the exact host

Choose $a>0$ small enough that $q(a+(1-a)\log(1-a))<c'a/2$. By (3) the probability of a good failing prefix is at most $\exp(-\Omega(M))$. If a full design has a set violating (2) at a sufficiently small fixed constant, choose one such set before taking the prefix. Its relative size in the prefix is at least $\pi(F)+\delta/2$ with probability $1-o(1)$ by the variance bound for sampling without replacement. It cannot gain copies on restriction. The prefix lower bound of §3 is at least $c_{a,F,\delta} n^{v-lk}$, a fixed positive multiple, so choose the full-host constant below that value. By §2 this prefix is also good with probability $1-o(1)$ uniformly in the full design. Thus each failing design produces a good failing prefix with probability at least $1/2$ for large orders. This proves (2) and the exponential assertion. It would be insufficient to add an unconditional $o(1)$ estimate for a bad prefix when claiming that exponent.

This route makes no comparison of colour vectors on individual candidates, and it does not yield the numerical four-block lower bound in typical four. The proof uses the published counting input and the stated quantitative sparse lemma, without a new proof of either.
