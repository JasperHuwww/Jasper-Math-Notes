# A converse for the sampled triangle-law colourings

[Provisional hand proof for independent audit.] In the eight- and sixteen-colour schemes of [triangle law](triangle-law.md) the ratio of the two orders must diverge for the sampled colouring to have subcubic output count. For the sixteen-colour scheme the corrected upper bound there has the right order with the displayed choice of bucket size. This concerns the actual sampled colours. A different colouring of the same exposed Latin square might behave differently.

## 1. A rank bound using the excess dimension

Take $m$ distinct vectors $\lambda_i\in\mathbb F_2^L$ and arbitrary $z_i\in\mathbb F_2^L$. Put $\sigma=2^L/m\ge1$ and
$$
          D_{ij}=z_i\cdot\lambda_j+z_j\cdot\lambda_i .
$$
For an arbitrary set $S$ of density $\alpha$ in these indices, let $P(S)$ count ordered pairs in $S^2$ with $D_{ij}=0$, divided by $m^2$, including the diagonal. For every integer $d\ge1$,
$$
                  P(S)\ \ge\ \frac{\alpha^2}{2d+3}
                                          -\frac{\alpha\sigma}{2^d}.          \tag{1}
$$
This strengthens the global rank test of triangle law §7 when $L$ is close to $\log_2 m$.

Sample a uniform affine map $L_0:\mathbb F_2^d\to\mathbb F_2^L$. Retain each input $a$ with $L_0(a)=\lambda_i$ for some $i\in S$, writing $i(a)=i$. The index is unique, but different inputs can give the same index. On retained inputs the matrix with entries $z_{i(a)}\cdot L_0(b)$ has rank at most $d+1$ since its rows are affine in $b$. Thus the symmetric zero-bit indicator matrix, the all-ones matrix plus this matrix and its transpose over $\mathbb F_2$, has rank at most $2d+3$ and diagonal one. By the support bound in [affine shadow §2](affine-shadow.md) it has at least $t^2/(2d+3)$ ones for $t$ retained inputs. Since different inputs have independent uniform images, the expected fraction of ones in the full denominator $2^{2d}$ is
$$
           2^{-d}\alpha/\sigma+(1-2^{-d})P(S)/\sigma^2 .
$$
Also $\mathbb E t/2^d=\alpha/\sigma$. This proves (1).

Summing (1) over a partition into $2q$ classes gives a fraction of same-class pairs of bit zero at least
$$
   \frac{1}{2q(2d+3)}-\frac{\sigma}{2^d}
          \ \ge\ a_q(\sigma):=\frac{1}{4q(2d+3)},\qquad
           d=\lceil 2\log_2(64q\sigma)\rceil .                    \tag{2}
$$
Indeed $2^d\ge(64q\sigma)^2\ge4q\sigma(2d+3)$. There is also a vector version. For $b$ simultaneous bit equations admitting such representations on the same $\lambda_i$, use $(2d+3)^b$ in place of $2d+3$ in (1), by entrywise multiplication of the indicators.

## 2. Conditions for actual counts

Use the Boolean base $G=\mathbb F_2^p$ and addition fillings $H=\mathbb F_2^r$, of orders $m,h$. Assume $m,h\to\infty$. Use an injective map $\lambda:G\to\mathbb F_2^L\setminus\{0\}$, $L\le r$, with
$$
                \lambda(t+v)=T_v\lambda(t)
$$
for linear maps $T_v$. Write $\pi:H\to\mathbb F_2^L$ for a fixed linear surjection. At a base output $s$, cell $i$ and actual output $a$, let $B_{i,s}(a)$ be the old letter and let $C_i(s,a)\in[q]$ be an auxiliary colour, with $q$ fixed. The full colour is
$$
                 \big(C_i(s,a),\ \pi(B_{i,s}(a))\cdot\lambda(s)\big).
$$
We assume the following.

1. The experiments at different $s$ are independent.
2. At a fixed $s$ and distinct rows $i,k$, the two permutations $B_{i,s},B_{k,s}$ are independent full uniform.
3. For each such pair there is a conditioning including the two permutations, using data from this $s$ alone, under which the pairs $(C_i(s,a),C_k(s,a))$ are independent **across** $a$, and each coordinate is marginally uniform on $[q]$. The two colours at one $a$ need not be independent.

These hold for both balanced constructions of triangle law, as checked in §4. Let $Z$ be the normalized monochromatic count in this orientation with denominator $(mh)^3$, including repeats. Let $Z_7$ use just different base rows and distinct actual crossed outputs, hence exactly seven vertices. With $\sigma=2^L/m$,
$$
 Z_7\ \ge\ \frac{a_q(\sigma)-1/m}{2q^2}-E,\qquad
 Z\ \ge\ \frac{a_q(\sigma)}{2q^2}-E,\qquad
                         \mathbb E E=O(h^{-1/2}),\quad E\ge0.     \tag{3}
$$
The second bound uses the within-base-cell count explicitly. In particular with high probability
$$
          Z\ \gg_q\ \frac1m+\frac{1}{1+L-p}
                    \ \ge\ \frac1m+\frac{1}{1+\log_2(h/m)} .      \tag{4}
$$
Here and below the comparison constant applies to the whole sum. If $1+L-p=o(m)$, the second term alone is obtained on exactly seven vertices. Thus a bounded positive ratio $h/m$ within this scheme gives a cubic lower bound already on seven vertices.

## 3. Crossing the two real inputs

Fix $s,a$ and expose their base output group, meaning the experiment at $s$. Partition the rows by full colour and put
$$
              z_i=T_{s+i}^{\mathsf T}\pi(B_{i,s}(a)),\qquad
              \lambda_i=\lambda(i).
$$
At two matched rows $i,k$ put $t=s+i+k$ and $\Delta=B_{i,s}(a)+B_{k,s}(a)$. Then
$$
                      D_{ik}=\lambda(t)\cdot\pi(\Delta).
$$
This holds on the actual permutations, including all edited positions. By (2) at least $a_q(\sigma)-1/m$ of all row pairs are distinct, of equal full colour and with $D_{ik}=0$. This lower bound is deterministic.

For such a pair the old crossed letters are $w,w+\Delta$ with $w$ uniform in $H$, as the two matched physical row coordinates are independent uniform. The crossed bits agree, and exactly half the $w$ give the common matched bit since $\lambda(t)\ne0$. At this point $t\ne s$. For those $w$ we require two distinct physical outputs
$$
                b_w=B_{i,t}^{-1}(w),\qquad
                c_w=B_{k,t}^{-1}(w+\Delta)
$$
and two auxiliary colours equal to the specified target. Each of the two lists is a bijection. The expected fraction with $b_w=c_w$ is $1/h$ by condition 2 and independence from $s$.

Condition now as in 3 at $t$, retaining the data at $s$. Discard the equal outputs. On the other eligible $w$ the probability of the two auxiliary hits is $1/q^2$. Two indicators for $w,w'$ are conditionally independent if the sets $\{b_w,c_w\},\{b_{w'},c_{w'}\}$ are disjoint. Each such pair meets at most two other pairs by the bijections. Thus the conditional variance of the count divided by $h$ is at most $3/h$. In mean absolute error the normalized success mass differs from $1/(2q^2)$ by at most $\sqrt{3/h}+1/h$. Average the absolute errors over the eligible $(s,a,i,k)$ with the full denominator and set them to zero elsewhere to obtain $E$. There is no assumption of independence between tests for different row pairs or between reversed uses of $s,t$.

This gives the first assertion of (3). At $i=k$ the matched colours are identical. The two crossed old letters also coincide, and the common one is uniform independently of the matched old letter after averaging the latter over $a$. The colour is a function of the old letter in this one cell. The probability of equality is at least $1/(2q)$ by Cauchy. These cases therefore add at least $1/(2qm)$ to $Z$. This proves the second assertion and supplies a separate deterministic lower bound on $Z$. Since $(1+L-p)/\sqrt h=o(1)$, Markov gives (4). Removing the repeated physical triples costs at most $1/(mh)$. The contribution at $i=k$ after that removal is on six vertices.

## 4. Checking the conditional law in the two constructions

In [triangle law §§3–4,6](triangle-law.md) the feature spaces are invariant under translations, and the evaluation vectors are nonzero and distinct. The bit uses a coordinate projection. At a fixed $s$ and pair $i,k$, condition on their two entire provisional lists and the independent randomness used in balancing and completing these two lists. This includes the two actual permutations. The samples across physical letters were initially independent. Conditioning first on the two provisional values at every letter preserves that product structure, and the balancing randomness adds no information about the colours given the lists.

For a single letter before balancing, conditional on the tag data and the directed readings, the symmetric random matrix makes the two vectors uniform on the coset specified by their one graph bit. This is the two-column version of triangle law §3, and invertible translations of coefficients preserve the assertion. Thus the conditional law of one auxiliary colour given the two provisional values is uniform provided it is independent of the graph bit.

* In the eight-colour construction, across different buckets the edge probability is $1/2$ given either tag, since the other tag is uniform independent and the rule accepts four of its eight values even at fixed displacement. In a common bucket the graph bit uses private randomness. Each auxiliary colour is uniform on four values and independent of the bit.
* In the sixteen-colour construction $X_i,X_k$ are independent uniform, so their difference is independent of either endpoint. The coin and deterministic bucket correction preserve this independence. The quotient colour is uniform on eight values.

This verifies condition 3. Conditioning on **all** rows' permutations instead is not justified by this proof.

## 5. The rate in the sixteen-colour construction

Put $u=r-p=\log_2(h/m)\to\infty$. Choose the comparison bucket number as the largest power of two at most $\min(m,u/2)$, as in triangle law §6. The expected edited fraction is $O(2^{-u/4})$, so with high probability it is $o(1/u)$. The upper bound from that construction and (4) yield
$$
                         Z=\Theta\left(\frac1m+\frac1u\right)
$$
with high probability, also after removing repeated physical triples. When $u=o(m)$, $Z_7=\Theta(1/u)$ as well. This identifies the order of the corrected construction under the specified sampling. It does not bound the best colouring chosen after the table is exposed, or rule out a different scheme with correlated auxiliary colours.

## 6. Finite checks

[Integer checker](check_triangle_converse.py), seed 11571373. The single-letter checks include 704 tag pairs and 258 two-column images of the symmetric pad. The rank checks use 750 sampled affine restrictions. On four balanced tables the checker compares the actual condition of seven vertices and equal colours with the separate crossed-bit and auxiliary tests. There are 14,724 equal-colour matched inputs at distinct rows and 330,454 eligible old crossed letter choices. The two counts agree on 12,544 successes with one free letter suppressed. The two bijections give degrees at most two on the physical letters after discarding loops.
