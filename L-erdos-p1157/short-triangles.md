# Loose triangles at bounded proof length without a name model

[PROOF, provisional hand proof] We work inside the original partial Latin table. The assumption on ordinary cube count is explicit. No hypothesis on the number of different output words, on any group quotient, or on uniformity of the shadows is used.

## 1. Statement

Use parts of size $n$ after padding. Write $T$ for the table, $d=|T|/n^2$, $F,G,H$ for its Boolean projections on $XY,XZ,YZ$, and $K=\mathcal N/n^4$ for the ordinary cube statistic of [eight count](eight-count.md), with repetitions included. Use the integral and group costs of [missing triples](missing-triples.md), with no pins.

Suppose $K=o(n)$ and
$$
      \liminf \big(d^2(1-d)^2-d(1-2d)\big)>0.                    \tag{1}
$$
In particular $d\ge .43016$ suffices. The exact threshold in this sufficient condition is the unique root of $d^3-2d^2+3d-1=0$ in $(0,1)$, with positive derivative throughout. We obtain $\Omega(n^3/K)$ distinct missing triples having all three pair owners and group cost at most **17**. Either a single shift suffices on a family of this order, with cost at most **9**, or the two shifts can be required to use the two *absent* sides of an induced matching of size two in $F$. One may prescribe which shadow plays the role of $F$ before taking the alternative.

More precisely, take any $\epsilon>0$. In a common subtable obtained by deleting at most $\epsilon n^2$ entries, there are $\Omega(n/K)$ vertex-disjoint loose triangles whose meeting triples $q$ have
$$
             7\le {\rm cost}_{\mathbb Z}(q)\le
                      {\rm cost}_{\rm group}(q)\le l,\qquad
                         l\in\{9,17\}.                            \tag{2}
$$
Here $l$ is common to the family and each target retains $\Omega(n^{(l-3)/2})$ concrete certificates of that length, with the three owners still present. The maximum degree lost can be at most $\epsilon n$ if $K=o(\sqrt n)$. The proof of the simultaneous statement is in [short triangle loads](short-triangle-loads.md). Constants may depend on the margin in (1) and on $\epsilon$.

For example this applies at the half cap with $K=o(n)$. The corresponding implication from $O(n^2)$ witnesses uses [ordinary scarcity §1](ordinary-scarcity.md) with its inputs. This replaces the double-negative alternative in [seven angles §2](seven-angles.md) in this density range at the price of allowing two shifts. The $l=17$ certificates can be nonminimal. For the existence of the short triangles there is no appeal to a removal lemma.

## 2. A finite inequality for two arbitrary mixtures

Draw a random law on $X$ and, conditionally, independent $x,s$ with that law. Assume the unconditional single draw is uniform. Independently do the same for $y,t$ on $Y$. Write $e=F(x,y)$ and, on this event, let $z$ be its actual output. All tests below involving $z$ are multiplied by $e$. Put
$$
      a=F(s,y),\quad b=G(s,z),\quad c=F(x,t),\quad h=H(t,z),
                 \quad r=F(s,t).
$$
Allow coincidences at this stage. Define
$$
      P_X=\mathbb E eab,\quad P_Y=\mathbb E ech,\qquad
      P_{XY}=\mathbb E er(1-a)(1-c)bh .
$$
Each term tests for a triple with its three owners. The respective targets are $(s,y,z),(x,t,z),(s,t,z)$. Then
$$
      \boxed{\quad P_X+P_Y+P_{XY}\ \ge\
                          d^2(1-d)^2-2d(1-2d).\quad}              \tag{3}
$$

To prove this put $A=\mathbb E ea$, $B=\mathbb E ec$, $u=(A+B)/2$ and $U=\mathbb E er(1-a)(1-c)$. We have
$$
      A,B\ge d^2,\qquad
      \mathbb E eb,\mathbb E eh\ge d^2.                            \tag{4}
$$
For instance, summing over $y$ at fixed $x,s$ in $\mathbb E eb$ yields the common-degree fraction on $Z$ of $x,s$. Thus it is a second moment of conditional densities in $G$. No assumption that $s$ is uniform given $x$ is needed. A point counted by $U$ is paid for by $P_{XY}$ or a failure of both $a,b$ or of both $c,h$. Hence
$$
             P_X+P_Y+P_{XY}\ge U+2u+2d^2-2d .                     \tag{5}
$$
This charge keeps the two original vertices and the two sampled vertices in the very same rectangle.

For the other direction freeze both sampling laws and the two rows. Let $v$ be the conditional column mass adjacent to $x$ but not $s$, and $w$ the mass adjacent to $s$ but not $x$. Write $\rho_x$ for the conditional degree of $x$ in this column law. Then
$$
 U=\mathbb E vw\ \ge\
      (d-A)^2-\tfrac14\mathbb E(\rho_x-\rho_s)^2
 \ \ge\ (d-A)^2-\tfrac12(B-d^2).
$$
Indeed $v-w=\rho_x-\rho_s$, $\mathbb E v=\mathbb E w=d-A$, $\mathbb E\rho_x^2=B$, and conditional independence gives $\mathbb E\rho_x\rho_s\ge d^2$. Exchange rows and columns and average to obtain
$$
                   U\ge (d-u)^2-(u-d^2)/2 .                       \tag{6}
$$
The resulting lower bound in (5) is increasing for $u\ge d^2$ since $3/2-2(d-u)\ge1$. Its value at $u=d^2$ gives (3). The sharper inequality below will supply the full range of (1).

In particular, at half, if the one-shift costs in (3) both vanish asymptotically then the two-shift test has mass at least $1/16-o(1)$. A failure is literal. In the two-shift case the two original opposite positions $(x,y)$ and $(s,t)$ are occupied and the other two positions are absent. The sampling lets the two new endpoints separately access the *original* output $z$.

### 2.1. Charge only the part of a row that can be lost

In the same finite setup,
$$
        \boxed{\quad \frac{P_X+P_Y}{2}+P_{XY}
                    \ge d^2(1-d)^2-d(1-2d).\quad}               \tag{7a}
$$
This time, condition on both laws, $x,s$ and $y$. For the loss $e(1-a)(1-b)$, the remaining mass of columns with $r=1,c=0$ is exactly $w$. Charge this by $1/2+(w-1/2)_+$. The first term contributes half the old loss. In the second term we may drop $1-b$ and integrate in $y$, paying $\mathbb E v(w-1/2)_+$. Use the transposed rule at $e(1-c)(1-h)$. For clarity, write $\mathbb E_{\rm row}$ for the average with the row pair used to define $v,w$, and $\mathbb E_{\rm col}$ for its transpose. Both $\mathbb E vw$ equal $U$. By exchangeability of each pair the result is
$$
 \frac{P_X+P_Y}{2}+P_{XY}
   \ \ge\ \tfrac12(\mathbb E_{\rm row}+\mathbb E_{\rm col})S(v,w)
                +u+\tfrac12(\mathbb E eb+\mathbb E eh)-d ,
 \quad S(v,w)=vw-v(w-1/2)_+-w(v-1/2)_+ .                         \tag{7b}
$$
Put $m=d(1-d)$ and $j=(v+w)/2$. For $v,w\ge0$, $v+w\le1$,
$$
              S(v,w)+\frac{(v-w)^2}{4}\ \ge\ 2mj-m^2 .           \tag{7c}
$$
When both are at most half the left side is $j^2$. If $v>1/2$ then $S=w/2$ and the left side equals
$$
                    j/2-1/16+(v-w-1/2)^2/4.
$$
Since $j\ge1/4\ge m$, the tangent at $1/4$ dominates the tangent at $m$. The other case is symmetric.

The mean $j$ across the two orientations is $d-u$, and the averaged cost of $(v-w)^2/4$ is at most $(u-d^2)/2$ as in (6). Thus the right side of (7b) is at least
$$
     m^2-d(1-2d)+(1/2-2m)(u-d^2)
           +\tfrac12(\mathbb E eb+\mathbb E eh-2d^2).
$$
All the extra terms are nonnegative. At half, (7a) still gives $1/16$ even with half the price on either one-shift success.

## 3. Obtaining the laws from eight actual slots

Take pages on the $X$ axis with key $D=(a_0,b_0,c_0)$,
$$
        (x,p,w),\quad(a_0,p,v),\quad(b_0,l,v),\quad(c_0,l,w).
$$
Let $H_x(D)$ count the pages and $h_x=\sum_D H_x(D)$. This use of $H_x$ differs from the Boolean shadow $H$. Write $J_{xs}=\sum_D H_x(D)H_s(D)$. The identities
$$
       h_x\le n^3,\quad\sum_x J_{xx}=\mathcal N,\quad
       \sum_s J_{xs}\le n^4
$$
follow from Latin uniqueness and the rectangle formula. In particular at fixed $D$ there are at most $n$ pages, by choosing $v$ and recovering the other entries. These statements also hold on $Y$ using the cyclic rotation. Two pages at a common key give a proof of $sx^{-1}$ of cost at most eight, by the three-corner identity in [eight-ten §2](eight-ten.md).

Start with a uniform $x$. For $h_x\ge\gamma n^3$ choose a page at $x$ uniformly and record just its key. Otherwise record a private key dedicated to $x$. Given the key sample $s$ from the posterior of $x$, independently of the first page, then take a uniform page there on that key when it is not private. This realizes the law of §2 exactly. Do this independently on $Y$.

In the tests using this shift, discard private keys, keys with unconditional probability below $\tau/n^3$, or either endpoint with $J_{xx}>L K n^3$. For private keys only the losses on $e=1$ are needed. All entries on the low rows taken as a subtable have at most $\gamma n^4$ ordered rectangles on $YZ$ since each such rectangle has a first output among these rows. Their density is at most $\gamma^{1/4}$ by Cauchy twice. Thus the loss per axis per test is at most $\gamma^{1/4}+\tau+2/L$. In the single-axis tests the unused second shift is integrated out before discarding anything.

On the retained part, each specific ordered pair of pages before the independent choice on the other axis has probability at most
$$
               \frac{1}{n^2 h_x h_s\Pr(D)}
                      \le \frac{1}{\gamma^2\tau n^5}.
$$
By the Gram bound the mass at any endpoint pair is at most
$$
                \frac{J_{xs}}{\gamma^2\tau n^5}
                       \le C K/n^2 .                              \tag{7}
$$
All single-endpoint marginals remain dominated by uniform. We can retain injective eight-slot diagrams within each branch at additional loss $O_{\gamma,\tau}((1+K)/n)$ by [eight count §3](eight-count.md). Choose fixed $\gamma,\tau$ small and $L$ large for the margin in (1).

## 4. Physical targets

There is positive remaining mass in at least one of the three tests. In all three, the joint mass of any prescribed target is at most $CK/n^3$. In the first, $y,z$ recover $x$, and (7) applies with the additional factor $1/n$ for $y$. In the last, fix $s,t,z$. Bound the joint mass on $x,s$ by (7), then use the fact that as $x$ varies at fixed $z$ the valid $y$ are distinct. Their summed joint mass with $t$ is at most $1/n$. This use of the actual $z$ matching saves a factor $K$.

An actual target therefore costs $O(K/n)$ in total. Every remaining success gives a loose triangle. Each prescribed pair of target vertices on different parts has mass at most $1/n^2$. For the pair $s,z$, for example, sum the joint mass on $x,s$ and use the uniform $y$ marginal with $y$ determined by $x,z$. Thus the three completing vertices separately have point masses at most $1/n$ too.

To make the proof, take the actual entry $(x,y,z)$ and substitute $s$ for $x$ on a shifted axis and $t$ for $y$ on the other if used. Bi-invariance gives cost at most $1+8$ or $1+8+8$. At length nine the actual entry is one of the three owners. At length seventeen the base entry differs from every owner by the two negative crosses. The point mass of any specified diagram including the base entry is $O(n^{-6})$ or $O(n^{-10})$ respectively. This proves the undeleted assertion. No target is itself added to the table.

## 5. The remaining test

For the length-seventeen alternative write the owners as
$$
             (s,t,w),\qquad (s,p,z),\qquad (u,t,z).
$$
Here $p\ne y$ and $u\ne x$ by the negative crosses. Freeness would require all of $F(u,p),G(u,w),H(p,w)$ to be zero. It also requires $F(x,p)=F(u,y)=0$, by comparing each of the last two owners with $(x,y,z)$ in the matching at $z$. The rectangle argument does not prove a hit on any of these five positions. In particular, proving the existence of the three owners is only an intermediate step toward BES(7,4).
