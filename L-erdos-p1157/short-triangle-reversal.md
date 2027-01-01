# Reversing the fourth test at a short triangle

[PROOF, provisional hand proof] Use [short triangles §§2–4](short-triangles.md). There are two independent laws on the row and column sides, each a mixture of two iid draws with uniform marginals. In the application these come from physical eight-slot diagrams. This test singles out an actual fourth entry. The conditions needed for a positive conclusion are not known to be automatic.

## 1. A forward and reverse comparison

Use the symmetric stochastic matrices $A(x,s)=\Pr(s\mid x)$ and $B(y,t)=\Pr(t\mid y)$, with the notation $e,a,b,c,h,r$ of short triangles. Here $A,B$ are matrices, not the two scalar second moments of that note. On the index set of the actual entries at a fixed $z$ let
$$
      A_z(i,j)=A(x_i,x_j),\qquad B_z(i,j)=B(y_i,y_j),
                \qquad D_z(i,j)=F(x_i,y_j).
$$
An index $i$ denotes $(x_i,y_i,z)$. These are restrictions, without row renormalization. Write $C_z=A_z B_z$ with ordinary matrix product. Let
$$
    M=\mathbb E ebh,\qquad R=\mathbb E ebhr,\qquad
    L=\frac1{n^2}\sum_{z,i,j}\big(C_z(i,j)-C_z(j,i)\big)D_z(i,j).
$$
Then $M=n^{-2}\sum C_z(i,j)$ and $R=n^{-2}\sum C_z(i,j)D_z(i,j)$, summing over all $z,i,j$. Indeed the intermediate index of the product is the base entry $(x,y,z)$. With $b=h=1$, the outer indices are $(s,p,z)$ and $(u,t,z)$, in that order. The reverse test has value $F(u,p)$.

Set
$$
    W=n^{-2}\sum_{z,i,j} C_z(i,j)D_z(i,j)D_z(j,i),\qquad
    D_0=n^{-2}\sum_{z,i} C_z(i,i).
$$
Writing $V$ for the same sum as $W$ with both $D$ factors complemented gives the exact identity
$$
                         W=2R-M-L+V .                             \tag{1}
$$
This follows by expanding the two complements and transposing the reverse term. The difference $C_z-C_z^\top$ is the commutator of the two restricted matrices. In particular with $Q_z^\circ$ denoting ordered nonrepeated positive crosses at that matching,
$$
      \frac{\min(\max A,\max B)}{n^2}\sum_z Q_z^\circ
            \ \ge\  W-D_0\ \ge\ 2R-M-L-D_0 .                      \tag{2}
$$
Here $\max A$ denotes the largest entry. Use the row and column sums at most one to bound $C_z(i,j)$. No asymptotics are used in (1)–(2).

## 2. At half and with few one-shift successes

Suppose $d\to1/2$ and $P_X+P_Y=o(1)$ in short triangles §2. Let
$$
 \mathcal B=\mathbb E
     (F(x,y)-1/2)(F(x,t)-1/2)(F(s,y)-1/2)(F(s,t)-1/2).
$$
This is the average of the box fourth powers on the pairs of conditional laws. It is nonnegative. Then
$$
       M=1/8+o(1),\qquad R=1/16+\mathcal B+o(1),\qquad
                    W=2\mathcal B-L+V+o(1).                      \tag{3}
$$
Here are the replacements. By short triangles (4) and nonnegativity,
$$
     \mathbb E e|a+b-1|=d-\mathbb E ea-\mathbb E eb+2P_X=o(1)
$$
and likewise for $c+h$. Also $\mathbb E ea,\mathbb E ec\to1/4$. Thus $F$ has conditional row and column degrees tending to half in mean square, averaged over both laws and the respective sampled vertex. It follows that
$$
                  M=\mathbb E e(1-a)(1-c)+o(1)=1/8+o(1)
$$
and $R=\mathbb E er(1-a)(1-c)+o(1)$. Expand those last four factors at half. In each nonconstant proper term some vertex has degree one in the chosen subgraph of the four-cycle. Integrate there first using its conditional law. The error is bounded by the mean absolute deviation of the corresponding conditional degree. This gives (3) and also $P_{XY}=R+o(1)$.

For the page laws of short triangles with any fixed positive private-key threshold and $K=o(n)$, if
$$
                    \liminf(2\mathcal B-L)>0,                     \tag{4}
$$
we therefore have $\sum_z Q_z^\circ=\Omega(n^3/K)$. To justify the scale despite possible large individual kernel entries, trim both branches as in short triangles §3 with a sufficiently small fixed loss relative to (4). When the $X$ key is private and $e=1$, the test $eab$ succeeds with certainty, and likewise on $Y$. Thus the private keys in $W$ cost $o(1)$ by the one-shift hypotheses. Keep the private-key threshold fixed while taking the small-key cutoff sufficiently small and the diagonal bound sufficiently large. In (1) first infer positive $W$ for the original laws. Then use only the retained nonnegative mass in (2), where both maxima are $O(K/n)$ by (7) of short triangles. The retained diagonal costs $O(K/n)$ since there are at most $n^2$ indices in total. The same proof works with any positive lower bound on $W$.

In particular it suffices to have a positive limiting lower bound on $\mathcal B$ and $L=o(1)$. One sufficient condition for the latter is $n^{-2}\sum_z\|A_z B_z-B_z A_z\|_{\ell^1}=o(1)$ with entrywise unhalved norm. Conversely at $N=o(n^3/K)$ under the one-shift hypothesis we have $L=2\mathcal B+V+o(1)$. Vanishing $L$ then forces both conditional box uniformity and vanishing mass of the double negatives under this very sampling law. The one-shift hypothesis concerns a count, not the absence of all proofs of length nine. For instance, with cut-uniform shadows and a fixed threshold below $1/16$, if no missing triple with three owners has a nine-slot certificate of the indicated form, the one-shift hypothesis follows. Private keys have mass $o(1)$ by [short triangle parity §3](short-triangle-parity.md), whose estimate of the page marginal uses just the cut assumptions. For the other keys use the same trimming and actual-target bound, letting the fixed trimming loss decrease.

## 3. Two simultaneous loose triangles

Under $d\to1/2$, $P_X+P_Y=o(1)$ the following event has probability $1/16+\mathcal B+o(1)$:
$$
 e=r=1,\quad a=c=0,\qquad
           G(s,z)=H(t,z)=G(x,w)=H(y,w)=1,\quad w=T(s,t).          \tag{5}
$$
Indeed the two extra hits at $w$ use exactly the same vanishing errors as the hits at $z$, with the sampled rows and columns both interchanged. The two crosses $a,c$ exchange roles. Here $w=T(s,t)$ means the unique output.

For the page laws with $K=o(n)$ there is positive retained mass in (5) with $z\ne w$ by the actual-target estimate. The two meeting triples are $(s,t,z)$ and $(x,y,w)$. The same pair of branches works in either direction. In particular $z,w$ are at group distance at most eighteen in the original presentation, using both base entries. There are $\Omega(n^4/K^2)$ distinct pairs of base entries of this type by the two individual bounds (7) in short triangles. No count is asserted here for the number of short proofs in a prescribed minimal form.

For an exactly free table the two triples give six entries
$$
     (x,y,z),\ (s,p,z),\ (u,t,z),\qquad
     (s,t,w),\ (x,p',w),\ (u',y,w).
$$
The two occupied crossings linking the first three to the second three are $(s,t)$ and $(x,y)$. In the overlay of the two labels these six entries form two **different** three-edge path components with opposite middle labels. Indeed the middle edges have the two neighbours stated. A path of length four in the overlay or an alternating four-cycle would give a witness at one of its two middle vertices. Thus both paths are whole components, and the six entries use exactly ten vertices. The same conclusion holds after discarding $o(1)$ mass if $N=o(n^3/K)$ and the page hypotheses hold. For each of the two meeting triples the target mass is $O(K/n^3)$ after trimming. Any extension of its three-edge path uses a pair of its tips, and one four-set gives only boundedly many descriptions. The trimming loss can be arbitrarily small.

The last conclusion, including the two different middle labels, is only in the regime of negligible one-shift success mass. In particular (4) is a sufficient test for the fourth entry, not a proof of a strict half gap.
