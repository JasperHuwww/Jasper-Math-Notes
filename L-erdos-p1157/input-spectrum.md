# Input pivots. A sharp alternative for the rectangular walk

[PROOF, provisional hand proof] The inputs are [the ten-letter boundary](input-boundary.md), [linear monodromy](input-monodromy.md), and uniform Lang–Weil as in [fixed exponents §2](fixed-exponents.md). In particular the proof for either input pivot does not use a fold or a permutation group classification.

## 1. Statement

Let $F=\mathbb F_{p^k}$, $n=|F|-1\to\infty$, $P=p^i,Q=p^j$ with fixed distinct positive indices. Write
$$
 M_a(y)=ay-ca^P y^Q,\qquad
 c\in F^\times\setminus (F^\times)^{P-1}(F^\times)^{Q-1}.
$$
Choose $a$ as the pivot, so the two remaining parts are $y$ and the output $v$. Interchange $P,Q$ to test the other input as pivot. All matchings are invertible on $F^\times$, by additivity and the exclusion on $c$.

Put $E=\mathbb F_Q\cap F$. On ordered rectangles $(y_1,y_2,v_1,v_2)$ let $\mathcal U$ be the set where neither within-side ratio belongs to $E$. Use the self-adjoint walk
$$
 W=\mathbb E_{a\in F^\times} T_a^{\otimes 2},\qquad
 T_a(y,v)=(M_a^{-1}v,M_a y).
$$
Each move preserves $\mathcal U$ by $E$-linearity. Its complement has mass $O_Q(n^{-1})$.

There is just one exceptional case
$$
                   Q=P^2,\qquad -c\in(F^\times)^{P-1}.             \tag{1}
$$
Off (1) use the constant tag $T=0$, with alphabet size $d=1$. In (1), $p$ is odd, $E=\mathbb F_P\cap F$, and, choosing $t^{P-1}=-c$, use
$$
         T(y,v)=\operatorname{Tr}_{F/E}(t y^P v),\qquad d=|E| .
$$
On $\mathcal U$ the space of functions of the four tags $T(y_i,v_j)$ has dimension $d^4$ for large $n$. The walk acts on this space by transposing the matrix of tags. On its orthogonal complement,
$$
                     \|W\|_{\rm op}\ll_{P,Q} n^{-1/20}.             \tag{2}
$$
Thus the only possible obstruction to the ordinary contraction is explicit and bounded in size.

## 2. Arithmetic of the exceptional case

At $Q=P^2$ put $h=p^{\gcd(i,k)}$, $s=k/\gcd(i,k)$ and $u=i/\gcd(i,k)$. Here $P=h^u$ and $c$ is excluded from $(F^\times)^{h-1}$. A nonzero rational value of the pairing in [input monodromy §3](input-monodromy.md) exists exactly when $c^{P+1}$ is a $(Q-1)$-st power in $F^\times$. If $s$ is even then $u$ is odd and $|E|=h^2$. Writing $c$ as a generator to exponent $a$, we would need $(h^2-1)\mid a(P+1)$. But $(P+1)/(h+1)$ is $1\bmod(h-1)$ by the alternating sum. This contradicts $(h-1)\nmid a$. Also $-1$ is an $(h-1)$-st power here, so (1) is impossible.

If $s$ is odd, $|E|=h$, and the criterion becomes $(h-1)\mid 2a$. Thus $c$ has order exactly two in the quotient by $(F^\times)^{h-1}$. This requires odd characteristic and is precisely (1), since $-1$ represents the unique class of order two by oddness of $s$. Whenever a nonzero value exists all rational pairing values form a line over $E$, of size $d$. Otherwise there is just zero.

## 3. Trace and exact subspace

The trace of $W^{10}$ on $\mathcal U$ is the return count divided by $n^{10}$. Its words in successive pairs give exactly (1) in [input boundary](input-boundary.md), with two tracks of each orientation. The invertibility of $M_a$ over $F$ makes the auxiliary preimages unique. Independence on each side is imposed on the two starting points by excluding the ratios in $\mathbb F_Q$ over the algebraic closure, which has exactly the desired effect on rational points. Require all word and walk vertices nonzero. The equations, inequations and degrees are uniformly bounded in terms of $P,Q$.

The geometric top components fixed by field Frobenius number $d^4$ by [input monodromy §4](input-monodromy.md) and §2 above. Every component over a proper word subvariety has dimension at most nine. Rational points on a nonfixed top component belong to its intersection with a distinct conjugate, also of dimension at most nine. Use the affine bound in [Ghorpade–Lachaud, Remark 11.3](https://arxiv.org/pdf/0808.2169#page=36) on the fixed components. Here the number and degrees of defining equations can be bounded uniformly. For instance a projective variety of dimension $u$ and degree $D$ in fixed projective space is cut out set-theoretically by equations of degrees at most $D$. To separate an outside point, take a general codimension $u+1$ linear space through it avoiding the variety, then project from a hyperplane of that space missing the point to dimension $u+1$. The projection on the variety is finite, since a positive-dimensional projective fibre would meet the centre, and the image hypersurface of degree at most $D$ avoids the projected point. In codimension one just use the defining hypersurface. Pull back, homogenize degrees to $D$ and take a basis. For a fixed component this space of equations descends by taking reduced row echelon form, invariant under Frobenius. The same argument applies via projective closure on the affine chart with the nonvanishings inverted. Together with the elementary degree bounds on all overlaps this gives
$$
                   \operatorname{tr}(W^{10}|_{\mathcal U})
                        =d^4+O_{P,Q}(n^{-1/2}).                   \tag{3}
$$

In (1) the trace to $E$ is invariant under the $P$-power. Therefore
$$
 T(y,M_a z)=\operatorname{Tr}_{F/E}\big(t a(y^P z+y z^P)\big)
            =T(z,M_a y).
$$
This gives the exact transpose action on tags. The pairing $T$ on $F$ is nondegenerate over $E$. For any two independent $y_i$, each column of tag values is uniform in $E^2$ on sampling a uniform $v\in F$. Excluding zero and dependent columns costs $O_Q(n^{-1})$ in probability. Hence each matrix has frequency $d^{-4}+O_Q(n^{-1})$ on $\mathcal U$. In the constant case the space just consists of constants. In either case these functions contribute exactly $d^4$ to (3). All remaining eigenvalues have nonnegative tenth powers, proving (2).

## 4. The diagonal test

Write
$$
 \delta_T(f)=\max_e\sup_{X,Y}
       |\mathbb E_{y,v}1_X(y)1_Y(v)1_{T(y,v)=e} f(y,v)|
$$
on nonzero inputs. For real tests of absolute value at most one, the normalized count
$$
 \mathcal N(f,g,h,k)=
 \mathbb E_{y,z,a} f(y,M_a z)g(z,M_a z)h(y,M_a y)k(z,M_a y)
$$
satisfies
$$
 |\mathcal N(f,g,h,k)|^8\ll_{P,Q}\delta_T(f)^2+n^{-1/10}.           \tag{4}
$$
Indeed the Cauchy–Schwarz calculation of [Theorem Q](theorem-Q.md) bounds the left side by $\|W\Box f\|_2^2$ with probability measure, where $\Box f$ is the fourfold product on a rectangle. Its correlation with any tag matrix indicator on all rectangles is at most $4\delta_T(f)$ by fixing the second row and column, leaving a row and a column test against the first entry. Passing to $\mathcal U$ costs $O_Q(n^{-1})$. Now use the matrix frequencies, (2), and contraction on the complement of $\mathcal U$. The same bound holds on $k$.

For $d=1$ the proof in fact gives (H) with the ordinary rectangular fourth moment, exactly as in [fixed exponents §3](fixed-exponents.md). When $d>1$ even ordinary (C) fails. Use a fixed nontrivial additive character of $E$ evaluated at $T$, and its conjugate on the other diagonal. The diagonal product is identically 1, but the normalized cut norm tends to zero by orthogonality of the nondegenerate pairing. For real tests use the real part on both diagonals, giving limiting mean $1/2$. For the original box-norm version of (H) the character's rectangular product is itself a function of the four tags, and has modulus one. Its ordinary rectangular average tends to zero by the same orthogonality. See [tag counting](input-counting.md) for positive-density counting also in this case.
