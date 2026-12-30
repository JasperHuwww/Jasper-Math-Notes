# A bound on the number of directions used per label

[PROOF, provisional hand proof] Use [sparse columns §§1–3](sparse-columns.md) in the single-scale setting, with either of the two signs as input $v_k$ and the other as output $u_k$. This section uses **only** the subcubic half regime. It gives an explicit exponent in the direction of [band quotient §9](../band-quotient.md). In the narrower trace regime (2) of [transport obstruction](transport-obstruction.md) the examples are excluded altogether.

## 1. Claim

Suppose the mean selected density has lower limit at least $\alpha>0$. Write $d_k$ for the selected mass of $w$ at fixed $k$, $\pi(w,k)=s_{wk}\in\{\pm1\}$ for the scalar sign, and $B_w=\operatorname{diag}(c_w)M_i$ as in sparse columns (1). The index $w$ projects to a uniform single letter $i$. Put
$$
     q=\lfloor 1/\alpha\rfloor,\quad R=1+N/n^2,\quad v=n/R .
$$
Choose $d_0$ strictly between $1/(q+1)$ and $\alpha$ and let $K=\{k:d_k\ge d_0\}$. This set has positive lower density. For each fixed $\eta>0$ there is a dictionary of $O_\eta(s)$ bounded vectors such that, except for at most $\eta n$ labels of $K$, each $v_k$ is within probability norm $\eta$ of a linear combination of **at most $q$** entries with bounded coefficients. All bounds may depend on the tightness of the spectral scale $s$ and on $\alpha,d_0,\eta$. In particular
$$
                         s^q\gg v .                               \tag{1}
$$
This exponent bound concerns the one-scale examples. The group mean vectors in this proof need not be original columns.

## 2. Capacity at a fixed probe

Consider $b$ pairs of vectors $u_j,v_j$ on $X,Z$ of entry bound $M$ with the $v_j$ orthonormal in probability norm. Suppose for a given $k\in K$ each pair has small error in the relation
$$
      1_{A_i}u_j\simeq \pi(w,k) B_w v_j\quad
                  \text{on the selected }w\text{ at }k.           \tag{2}
$$
Measure the error by the root mean square over $w,x$, multiplied inside by the selection indicator. Write $e$ for the maximum of these errors. The cut estimates on $F,H$ applied to products of two vectors show
$$
       \langle u_j,u_l\rangle=1_{j=l}+O_{b,M,d_0}(e)+o(1).
$$
Indeed the unnormalized selected average over the active rows on either side is $d_k/2$ times the full inner product up to $o(1)$, by the uniform label marginal. The signs in (2) cancel. All $o(1)$ here are uniform at fixed $M,b,d_0$.

Put $J(x,z)=\sum_j u_j(x)v_j(z)$. By cut of $G$ applied to each term of $J^2$,
$$
      \mathbb E_{x,z}G(x,z)J(x,z)^2
                  = b/2+O_{b,M,d_0}(e)+o(1).
$$
This bounds the selected integral along $(x,P_i x)$ from above since each such pair uses one label. But on the selected edges $J(x,P_i x)^2$ is within $O_{b,M}(e)$ in integrated absolute error of $(\sum_j v_j(P_i x)^2)^2$. By cut of $H$ again this contributes at least $d_k b^2/2-o(1)$ by Jensen. Hence
$$
                      b d_k\le 1+O_{b,M,d_0}(e)+o(1).             \tag{3}
$$
For $b=q+1$ and any fixed $M$, $e$ has a uniform positive lower bound for large $n$. Common entry signs and the same scalar sign across all directions at a probe are essential.

## 3. Mean directions preserving the comparisons

Start with empty orthonormal lists on the input side. Each direction $y_{kj}$ has a companion $x_{kj}$ on the output side. Define residuals
$$
   r_k=v_k-\sum_j a_{kj}y_{kj},\qquad
   p_k=u_k-\sum_j a_{kj}x_{kj},\qquad a_{kj}=\langle v_k,y_{kj}\rangle.
$$
Only the input list is orthonormal. The companion uses exactly the same coefficients. Carry out $q$ rounds. Set aside as finished labels with $\|r_k\|<\eta$. In each round allow a fixed small exceptional set of size $\beta n$ to be dropped. The other unfinished labels will each get one new direction. All numerical lower bounds on gains can be chosen independently of the accuracy required of (2).

To make this precise, use [sparse columns (4)](sparse-columns.md) on any subset of at least $\beta n/2$ unfinished labels, discarding the initial $o(n)$ bad probes of that proof. There are constants $\gamma,c>0$ such that one can take a group of at least $c n/s$ labels with
$$
                         \langle r_k,z\rangle\ge\gamma             \tag{4}
$$
for a common unit-ball vector $z$. To fix the sign retain a larger sign class and use the centre residual or its negative. This holds for arbitrary earlier subspaces. In a pass, take disjoint such groups until fewer than $\beta n/2$ labels are left. There are $O(s)$ groups in a pass.

Given a group, partition its pairs $(p_k,r_k)$ into a bounded number of pieces with centred covariance on the direct sum of operator norm at most $\xi$, on pieces covering at least half the group. The vectors have a fixed norm bound $M_0$ from earlier rounds. For the partition, split each piece violating the bound in intervals of length $\sqrt{\xi/2}$ in a unit direction of variance greater than $\xi$. Conditional mean-square energy increases by at least $\xi/2$ times the split mass. Stop when at most half the mass remains bad. The number of rounds is bounded by $4M_0^2/\xi+1$ and the number of children per split is bounded. This is the variance refinement of [band quotient §8.2](../band-quotient.md). The parameter $\xi$ is fixed, however small, before taking $n$ large.

On each retained piece write $(\bar p,\bar r)$ for the mean pair. By (4), $\|\bar r\|\ge\gamma$. At least a fraction $\gamma^2/2$ of the piece has $\langle r_k,\bar r\rangle\ge\gamma^2/2$ since the mean is $\|\bar r\|^2$ and the individual upper bound is one. Serve those labels with this pair. Repeat the pass on the still unserved labels until at most $\beta n$ remain. This takes boundedly many passes, independently of $\xi$, since each pass serves at least a fraction $\gamma^2/8$ as long as more than $\beta n$ remain. Within a round keep residuals fixed until all passes are complete. Each label is in at most one group per pass.

We check the errors on these new means, using the original pieces **before** keeping the labels to serve. For each $w$ split the selected labels in a piece according to $\pi(w,k)$. Ignore a sign class of relative size below $\theta$ in that piece at this $w$. The total ignored mass per pass is at most $2\theta$. In any remaining class its average pair differs from the piece mean in norm by at most $\sqrt{\xi/\theta}$ by the covariance bound and duality. Hence the selected squared transport errors of the mean pairs summed in the full denominator per pass are at most
$$
         O_{M_0}\left(\theta+\xi/\theta+
          \mathbb E_{w,k}I(w,k)\|1_{A_i}p_k-\pi(w,k)B_w r_k\|^2\right). \tag{5}
$$
Indeed for a class use Jensen on the individual residual errors with the same scalar sign. Multiply by its mass, and use the uniform norm bound on the ignored classes. One can now restrict the error sum to the served labels. The error on the right is bounded by a constant times the sum of the initial and earlier direction errors.

For each served label subtract the projection of $\bar r$ onto its current list, and divide by the norm of the result. Apply the same linear combination, with the same divisor, to $\bar p$ and the companion list. The divisor is at least $\gamma^2/2$ by the service criterion and $r_k\perp y_{kj}$. The resulting new directions therefore have entry bounds depending only on the previous entry bounds, $q$ and $\gamma$. Their squared errors are bounded in aggregate by a fixed multiple of the mean-pair and earlier errors by linearity. In particular these bounds on entries and on the error multipliers are independent of $\theta,\xi$. The only cost growing with the number of pieces is the size constant of the dictionary.

After $q$ rounds the sum of all direction errors squared, averaged over probes with the full denominator, is at most $C'(\theta+\xi/\theta)+o(1)$ for a fixed $C'$. We may take the same parameters for all rounds. If an undropped probe is still unfinished, append its normalized residual with the companion divided by the same norm, at least $\eta$. This also has a fixed entry bound and the same error estimate with a changed constant. Equation (3) at $q+1$ bounds the mass of such probes by $O(\theta+\xi/\theta)+o(1)$. Choose $\beta$ small first, then $\theta$ and finally $\xi$. The dropped and unfinished mass together is below $\eta$.

Each probe uses one dictionary entry $\bar r$ per update. All its orthonormal directions are combinations of its own chosen entries by triangular elimination, with coefficients bounded recursively using the lower bound on each divisor. The final approximation is the projection onto their span. The number of entries over all pieces and passes is $O_\eta(s)$, proving §1.

## 4. Consequence for the ranks

Take $\eta$ sufficiently small relative to the density of $K$ and to the desired fixed Hamming radius $1/100$. Round coefficients on a fixed mesh. The number of rounded approximants is $O(s^q)$ since there are at most $q$ choices of entries per probe. Taking signs of the approximants costs at most their squared errors in normalized Hamming distance. Thus a linear-sized set of columns has a cover by $O(s^q)$ balls. The common-input argument [band quotient §9.1](../band-quotient.md) requires $\Omega(n/R)$ balls. This proves (1).

In either symmetric application of [band quotient §1](../band-quotient.md), every positive separated band of the original system can be realized in the one-scale reduction at selected lower density at least $\alpha$, with order comparable to $n$ and $R'\le O(R)$. Hence each such scale is $\Omega(v^{1/q})$. It follows that in those two applications the squared singular mass of both original signs on any rank $o(v^{1/q})$ vanishes. Otherwise on a subsequence take a maximal list of separated bands. A positive band carrying positive energy there would have a scale $o(v^{1/q})$ by tightness, impossible. No assertion of vanishing head at a fixed positive multiple of that power is used.


[DATA] [Finite checks](check_transport_obstruction.py), seed 1157251, tested 448 choices of bounded orthogonal sign directions on Hadamard orders 2, 4 and 8. The square expansion with the exact shadow bias and the capacity charge on the matching entries having a perfect multiplier both held. The grouping, variance refinement and limiting direction bound are hand arguments.
