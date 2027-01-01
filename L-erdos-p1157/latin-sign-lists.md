# A linear list of approximate sign characters on any Latin table

[PROOF, provisional hand proof] This finite lemma uses only
pairwise independence and the fact that each letter is determined
by the other two. It will be used before exposing any random
relabellings. All vector spaces below are real.

## 1. Statement

Let $T$ be a full Latin table on three sets of order $h$. Call
a triple of signs $p,q,r$ on the respective parts admissible if
$$
      \Pr_{(x,y,z)\in T}[p(x)q(y)r(z)\ne1]\le\delta,
                    \qquad 0\le\delta\le10^{-12}.
$$
There is a list of at most $4h/3$ admissible triples such that
every admissible triple is within Hamming fraction $8\delta$
in **each** component of one listed triple, up to three constant
signs with product one. The list depends just on $T,\delta$.
One can replace $4/3$ by $1+o_{\delta\to0}(1)$, uniformly in $h$.

In particular, suppose the first two functions $p,q$ are given
and one may choose the third freely, also after permuting the
third axis. The very same list projected to the first two parts
suffices. The permutation is absorbed in $r$.

## 2. A dichotomy for overlaps

All single-coordinate $L^2$ spaces have probability normalization.
For two admissible triples set
$a=\langle p,p'\rangle$, $b=\langle q,q'\rangle$,
$c=\langle r,r'\rangle$. Comparing on an actual entry and using
independence of two coordinates gives
$$
       |a-bc|,\, |b-ca|,\, |c-ab|\le4\delta.                     \tag{1}
$$
In particular $|a|(1-b^2)\le8\delta$, and the permuted versions
hold. If any absolute overlap is larger than $1/2$, the other
two have squares at least $1-16\delta$ and are larger than $1/2$
in absolute value. Thus the same square bound holds for all,
the three overlap signs multiply to one by (1), and the claimed
Hamming bound holds. Otherwise all absolute overlaps are at most
$8\delta$, by taking the largest in (1). Choose a maximal list
with pairwise first overlaps of absolute value at most $1/2$.
It suffices to bound its size.

## 3. Increasing the number of copies by an isometry

For each choice of a first part there is a fixed isometry
$U_X:L^2(X)\to L^2(Y)\otimes L^2(Z)$, given by
$(U_X p)(y,z)=p(x(y,z))$. It has
$\|U_X p-q\otimes r\|_2\le2\sqrt\delta$ for every admissible
triple. Follow it by $U_Y\otimes U_Z$ and reorder the factors.
The resulting fixed isometry has output within $6\sqrt\delta$
of $p\otimes p\otimes r\otimes q$ on input $p$. This follows
by the triangle inequality and the unit norms.

Apply the same map to one of the first-part factors repeatedly.
For any $k\ge1$ this gives a fixed isometry $V_k$ with
$$
      \|V_k p-p^{\otimes k}\otimes e_{p,q,r}\|
                        \le 6(k-1)\sqrt\delta,                    \tag{2}
$$
where $e_{p,q,r}$ is a unit vector on the unused factors. The
unused factors may depend on the input. No choice of map in (2)
depends on the list index.

## 4. A dimension bound

For a sublist of unit vectors $p_i$ call a family of positive
semidefinite matrices $M_i$ with $\sum_i M_i\preceq I$ a test.
Its success at $i$ is $p_i^\top M_i p_i$ in orthonormal coordinates.
For any sublist there is a test with success at least $3/4$ at
**every** index.

Suppose otherwise and take a smallest failing sublist. A singleton
succeeds. Omit one index, halve a successful test for the others
and give the omitted index $I/2$. This gives a test succeeding
with probability at least $3/8$ at each index of the failing list.
Use it on the first factor of $p_i\otimes p_i$ and check each
proposed index $j$ on the second factor by projecting onto $p_j$.
Precisely the accepted matrices are
$$
                     A_j=M_j\otimes(p_jp_j^\top).
$$
They sum to at most the identity. At the true index the success is
at least $3/8$ and the sum of all false acceptances is at most
$(8\delta)^2$ by §2, independent of the list length.

On eight pairs of copies accept the first proposal passing its
check. With $D=I-\sum_j A_j$, the test for $j$ is
$$
               \sum_{u=0}^7 D^{\otimes u}\otimes A_j
                                    \otimes I^{\otimes(7-u)} .
$$
The sum over $j$ telescopes to $I-D^{\otimes 8}$. On an exact
tensor power the success at each index is at least
$1-(5/8)^8-8(8\delta)^2$ by the scalar product rule and a union
bound. Tensor each test with the identity on the unused factors
and pull it back by $V_{16}$. By (2) its success drops by at most
$180\sqrt\delta$, since a positive contraction changes its quadratic
form on unit vectors by at most twice their distance. This is
still above $3/4$, a contradiction.

Finally sum $3/4\le \langle p_i,M_i p_i\rangle\le\operatorname{tr}M_i$
over the list. The total is at most $h$. For the asymptotic
refinement use the successful test, take any growing number $k$
of pairs with $k\sqrt\delta\to0$, and repeat the same amplification
and trace argument with $V_{2k}$. At $\delta=0$ orthogonality also
gives the exact bound $h$ directly.

This argument controls a list of all possible signs up to errors.
It does not assert that an individual approximate relation admits
repair to an exact character of the given table.
