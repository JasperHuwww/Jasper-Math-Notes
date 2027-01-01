# A gap before nonconstant equality in the signed test

**Update, 2027-01-01.** [Frame exclusion](frame-exclusion.md) now gives the sharp regular subcubic threshold $d>1/4$ for a single real energy-saturating signing. The original argument below remains available.

[PROOF, provisional hand proof] The endpoint is included. This note uses the finite real systems of [shadow frames](shadow-frames.md). No classification of root systems or literature on spherical codes is needed.

## 1. The conclusion

If every cross-part absolute dot product in such a system is at most $T=3/4$, then the rank is four and the three unsigned pair kernels are identically one. Equivalently, every nonconstant equality system has at least one pair density **strictly greater than $3/2$** relative to the product of the actual entry marginals. The connected constructions in [frame examples](frame-examples.md) with $M=2$ have maximum pair density two.

Consequently suppose a partial Latin table sequence is asymptotically regular at density $d\ge1/3$, has $o(n^3)$ four-entry sets on at most seven vertices, and attains (1) of the frame note asymptotically with real signs. Then the shadows are cut-uniform at $d$ and [signed tip stability](signed-tip-stability.md) applies, giving the balanced four-class quotient. Here use the minimum positive degree condition of the frame note, with $o(n)$ isolates allowed. Equivalently, one can test on the regular core after discarding exceptional letters on all three sides. At regularity in mean the discarded sets can have size $o(n)$ and each other degree changes by $o(n)$ by Latin uniqueness. The energy hypothesis in this latter version refers to the core.

Indeed [half cap §1](half-cap.md) bounds every shadow rectangle by half its area plus $o(n^2)$, uniformly. The approximations (3) of the frame note, tested on each positive-mass class rectangle, bound the unsigned kernels there by $1/(2d)\le3/2$. This gives the asserted dot bound. The minimum degree translates cut and operator approximations to unweighted cuts, using the asymptotic regularity. At rank four the signed trace tends to $-1/2$, so the positive proportion is $1/4+o(1)$. Without a BES count assumption the same proof works at regular density $d\ge2/3$, using the trivial rectangle bound. Neither statement guarantees saturation.

## 2. A restriction on two rows

Use the symmetrized vector supports with masses on representatives modulo sign. Write $a_x=\|x\|^2$. Recall
$$
       \mathbb E yy^\top=I/4,\qquad
       \mathbb E_y |x\cdot y|=1/2,\qquad
       1\le a_x=4\mathbb E_y|x\cdot y|^2\le 2T=3/2 .             \tag{1}
$$
Call $x$ maximal if $a_x=3/2$. This is equivalent to all readings on either other part taking absolute values in $\{0,T\}$. In that case the neighbour mass on each is $2/3$, where adjacency means nonorthogonality. Every vertex has neighbour mass at least $2/3$. A supported triple can be written $x=y+z$ with $x\cdot y,x\cdot z>0$ and $y\cdot z<0$. If $x\cdot y\ne0$ then
$$
             |x\cdot y|\ge a_x-T>1/4
$$
when $a_x>1$. At $a_x=1$ all readings are $1/2$ in absolute value by (1).

For distinct rows modulo sign, orient them with $D=x\cdot x'\ge0$. If $D>1/2$ then for **every** $x=y+z$ as above the readings of $x'$ on $y,z$ are nonnegative. One negative reading would make their sum strictly less than $T-1/4$. Thus $x,x'$ have aligned signs at every common neighbour on each other part. Also $D\le T$. Otherwise both readings are always strictly positive and the moves $y\mapsto x-y\mapsto y+x'-x$ could be iterated forever. Indeed on the second part the translated vector still has positive reading against $x$ since $x\cdot(x-y)\le T<D$. More explicitly, on the third part every $z$ with $x\cdot z>0$ satisfies $x'\cdot z>0$, and $x\cdot(x'-z)>0$ as well. Finiteness excludes a nonzero translation.

With $t=|x\cdot y|$ and $t'=|x'\cdot y|$, therefore
$$
      T\ge D=4\mathbb E tt'\ge 4(T-T^2)=T.                      \tag{2}
$$
The second inequality integrates $(T-t)(T-t')\ge0$. Consequently $D=T$ and at least one of $t,t'$ is $T$ at **every** letter of either other part.

Here are all possibilities in (2). At least one of the two rows is maximal. Indeed if $x'$ is nonmaximal take a completion $x'=y+z$. At least one of its two readings is below $T$, so one reading of $x$ is $T$ by (2). The readings of $x$ sum to $T$ and are nonnegative. The other reading of $x$ vanishes. By (2) at that position the reading of $x'$ is $T$. Thus on the neighbours of $x'$ the readings of $x$ are zero or $T$. Away from those neighbours they are $T$ by (2).

In this case $x'$ is universal on both opposite parts. On an $x'$-entry the two $x'$ readings are $T$ at the nonneighbour of $x$ and $a_{x'}-T<T$ at the neighbour. If $x'$ missed $y$, then $x$ meets $y$ and completes it by $z=x-y$ with $x'\cdot z=T$. But $z$ meets $x$, a contradiction. The same holds on the other part. Averaging the two values with weights $1/3,2/3$ gives $a_{x'}=9/8$ and low reading $3/8$.

## 3. If there are no maximal letters

Suppose no maximal letter exists. By §2 every same-part absolute inner product on distinct lines is at most $1/2$. Any pair $x,y$ with $|x\cdot y|>1/2$ must have **identical neighbourhoods on the third part**. Indeed if $y$ meets $z$ missed by $x$, then the completing row $x'$ at $y,z$ satisfies $|x\cdot x'|=|x\cdot y|>1/2$. The reverse direction follows by exchange.

Let $h$ be the greatest missing mass of any letter on either other part. If $h>0$, take a realizing $x$ missing mass $h$ on the third part. Then $a_x\ge1/(1-h)$ by (1) on the third part and Cauchy. On the second part put $t=|x\cdot y|$. We have
$$
   \frac{h}{4(1-h)}\le \mathbb E[t(t-1/2)]
              \le \frac3{16}\Pr(t>1/2).
$$
Thus a set of mass strictly greater than $h$ shares the neighbourhood of $x$ on the third part. A letter missed there misses all of this set, impossible.

All pairs now interact, so the supported triples form a full Latin table of classes of some common order $L$. For $x=y+z$ and another row $x'$, its readings on $y,z$ must have opposite signs, since their absolute values are both strictly above $1/4$ and $|x\cdot x'|\le1/2$. Hence the product of the three signed tests is positive exactly on the class table. For two distinct columns the ratio of the two triangle answers, as a function of the symbol, is independent of the row up to an overall sign. Its negative set comprises the two output symbols at those columns. If $L>4$ it cannot switch to the complement, so that pair is fixed for all rows, contradicting Latin uniqueness. Thus $r\le L\le4$ by isotropy, and $r\ge4$ forces equality. The three unsigned costs are one and each unsigned kernel has mean one, proving constancy.

## 4. Excluding a mixed pair in (2)

We have $r/4=\mathbb E a_x\le3/2$. At rank four every $a_x=1$, and at rank six every letter is maximal. Suppose a maximal $x$ and nonmaximal $x'$ have $x\cdot x'=T$. We are at rank five. Write $p$ for the mass of $x$. For any cross pair $x,y$ the identity (8) of the frame note gives, when $t=|x\cdot y|>0$,
$$
                   p_x(a_x-t)=p_y(a_y-t).                       \tag{3}
$$
For each $y$ meeting $x$, applying this twice gives
$$
                 \frac{p_{x'}}p=\frac{a_y-3/8}{a_y-3/4}.
$$
Thus all neighbours on either part have the same squared norm $b$. On any supported triple through $x'$ the neighbour and nonneighbour of $x$ read $3/8,T$ against $x'$ respectively. The squared norm of the nonneighbour is $b+3/8$ by the sum relation. Every nonneighbour occurs since $x'$ is universal. The mean is $5/4=b+1/8$, so $b=9/8$. The two axes each have mass $2/3$ at squared norm $9/8$ with individual masses $2p$, and $1/3$ at squared norm $3/2$ with individual masses $p$, by (3). Also $p_{x'}=2p$.

Any other row with absolute dot product $T$ against $x$ must be nonmaximal. On each of its entries one endpoint meets $x$ and one does not, since their oriented readings sum to $T$ and belong to $\{0,\pm T\}$. Their squared norms are different, impossible at a maximal row, which has both readings $T$ on its own entry. All such rows therefore have the identical unsigned profiles specified in §2. There are at most two of them by [four per profile §1](four-per-profile.md), since their two readings on a completion are unequal. All remaining rows except $x$ itself are orthogonal to $x$, as their readings summed against $x$ are in $T\mathbb Z$ and absolute $2T$ forces the same line. There must be two such nonorthogonal rows. With only one, the frame identity $\sum_u p_u (u\cdot x)u=x/4$ would put that row on the line of $x$, impossible for the stated lengths and inner product. Now
$$
                       (2T)^2 p+T^2(4p)=2T/4
$$
gives $p=1/12$.

On the second part there are consequently four maximal and four nonmaximal letters modulo sign. Each maximal letter must have a nonmaximal same-part neighbour, since besides itself its frame sum of squared dot products needs mass $1/3$ at absolute value $T$, and only three other maximal letters are available. The argument just given then requires two nonmaximal neighbours for each maximal letter. Yet a nonmaximal letter can have at most one maximal neighbour, since
$$
            (9/8)^2/6+2T^2/12> (9/8)/4 .
$$
Counting the incidences gives a contradiction.

## 5. Maximal letters with no mixed pair

Assume a maximal letter exists. By §§2,4 each maximal letter on its own part is orthogonal to every nonmaximal letter, and has dot products $0,\pm T$ with other maximal representatives. Indeed every same-part vector decomposes as a signed sum of two cross vectors, each with reading $0,\pm T$ at the maximal letter. Consider one connected component of maximal lines for the same-part nonorthogonality graph. Its masses are constant, say $p$. For adjacent $x,x'$ choose a common neighbour $y$ on the second part by the two masses $2/3$, and apply (3) at both pairs.

Rescale all vectors in this calculation by $1/\sqrt T$. Maximal vectors now have squared norm two. The Gram $G$ of the component satisfies $G^2=cG$ with $c=1/(3p)$ by the frame identity and orthogonality outside the component on this part. Its diagonal gives degree $2c-4$. For an adjacent pair oriented to have dot product one, **every** common neighbour gives product of the two readings $+1$. Otherwise the three lines include $x-x'$ by equality in Cauchy. But $x-x'$ cannot be on this part. Indeed take a common cross neighbour $y$ with both readings one by the alignment in (2). Then $y-x$ is in the third part and has dot product one with $x-x'$. Completion puts $y-x'$ in the second part, whereas completion of $y,x'$ already puts it in the third. The same calculation shows $x-x'$ cannot lie on **either** other part, since completion with $x$ would put $x'$ on the remaining part.

The off-diagonal identity now gives exactly $c-4$ common neighbours at each adjacent pair. If the component is nontrivial, $c\ge4$. For span dimension $s$ it has $sc/2$ members by the trace. Their total mass is $s/6$. At rank five the other letters on that part have mass $1-s/6$, and contribute $(5-s)/4$ to the trace of the second moment. Each squared norm is at least one, so $s\le3$. The two neighbour lists of an adjacent pair intersect in at least
$$
                  2(2c-4)-sc/2\ \ge\ 5c/2-8>c-4 ,
$$
a contradiction.

A singleton component has $c=2$ and $p=1/6$. By (3) each of its cross neighbours $y$ satisfies $p_y(a_y-T)=1/8$. Isotropy gives $p_ya_y\le1/4$, so $a_y\ge2T$. Thus each neighbour is maximal and has mass $1/6$, hence is itself isolated on its part. Any other row has a common cross neighbour with the initial row. Applying the same argument there forces that row maximal too. This excludes rank five with a singleton.

## 6. Rank six

Here every vector is maximal. The masses agree across every incident pair by (3), and any two rows have a common neighbour. Thus each part has $L=1/p$ representatives and $2L/3$ neighbours per letter on the other parts. In the scale of §5, absolute dot products of distinct lines across all three parts are zero or one. There are exactly $3L$ distinct lines since no two parts share one.

We give the fourth moment calculation. Normalize these vectors to unit length and write $N=3L$. They have second moment $I_6/6$ in aggregate. The fourth moment tensor $M=N^{-1}\sum_v v^{\otimes4}$ has
$$
    \|M\|^2=\frac{1+(N/6-1)/4}{N}\ \ge\ \frac{3}{6(6+2)} .
$$
For the inequality pair $M$ with the tensor
$H_{ijkl}=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/48$.
The inner product and $\|H\|^2$ are both $1/16$, so the inequality follows by squaring $M-H$. This gives $N\le36$ with equality only if $M=H$.

If there is a nontrivial component, $c=L/3\ge4$, forcing $N=36$. Return to squared lengths two. An adjacent pair with dot product one gives a further squared-length-two vector $x-x'$ on none of the lines by §5. It has integral dot products with the whole list, necessarily in $\{0,\pm1\}$. In unit scale its average fourth power against the list is thus one quarter of its average square, or $1/24$, contradicting $M=H$.

If all components are singletons then $L=6$ and a part consists of six orthogonal axes. In their basis every second-part vector has four nonzero coefficients $\pm1/2$. Reversing any one of these coefficients sends it to the third part by completion, and conversely. Two such four-element supports, one from each of the other two parts, cannot differ. Indeed if they differ the two vectors must be orthogonal, since otherwise their signed sum would have to be a single axis, impossible on the symmetric difference. But the supports meet, and flipping one common coordinate and one outside the other support stays in the same part and destroys orthogonality. Thus all supports coincide, contradicting isotropy on six axes. This finishes the endpoint proof.

## 7. A strict gap independent of the order

For each fixed minimum-degree parameter $\kappa$ there is some $\epsilon_\kappa>0$ such that the same constant-kernel conclusion holds for cross dot products at most $3/4+\epsilon_\kappa$ in systems arising as in [shadow frames](shadow-frames.md). Otherwise take limits of violating systems with fixed $r\ge5$ on their common bounded balls, using compactness of the joint laws with the three pair signs. The second moment identities, (5) there and the zero-sum relation pass to limits. The dot bound passes on all pairs of marginal support points, by taking product measures. On actual limit triples the nonzero readings are automatic by the pair law, and the signs are forced there by continuity away from zero. The finite-support proof therefore applies and §§2–6 contradict $r\ge5$. One may similarly use the universal rank bound $r\le8\max|x\cdot y|$ and norm bound $a_x\le2\max|x\cdot y|$ from (1), with the maximum over all axes. Thus the gap for the finite systems is absolute.

In particular the regular subcubic conclusion extends a fixed distance below $1/3$. This is an existence assertion about the signed equality diagnostic. It gives no numerical shift of the unrestricted BES density threshold.
