# Entry parity and positive rectangles in full Latin tables

[PROOF, provisional hand proof] We keep the notation of [three Gram matrices §§1–5](three-gram.md). Both colours are tested. In particular $B$ counts ordered same-sign matching pairs with two opposite crosses and $Q$ those with two same crosses, excluding repetitions, both in units of $n^2$. Only the latter give the desired actual four-sets directly. We study the case $B+Q$ small and the exact joint zero. This is a restriction on full two-colourings.

## 1. Parity at the individual entry

For each letter $x$ put $\lambda_x=\prod_{p\ni x}a_p=(-1)^{(n-d_x)/2}$ and similarly in the other parts. Let $b(p)=\sum_i(u_i+q_i)(p)$. Then
$$
          (-1)^{b(p)}=(-1)^{1-n}\lambda_x\lambda_y\lambda_z\, a_p^n
               \qquad(p=(x,y,z)).                                  \tag{1}
$$
Indeed $(gh^\top)_{xy}\equiv d_x+d_y-n\pmod4$ by expanding each summand in the two negative indicators. Now use $C_Z+a_p d_z=2(1-w_X-w_Y+w_Z)$ and $a_p d_z\equiv d_z-2n1_{a_p=-1}\pmod4$. An odd incident count in (1) is charged at least once in $n^2(B+Q)$. In each part, the product of its $\lambda$ values is the product over all entries, independent of the part.

In particular suppose $B+Q=o(1)$ as $n$ tends to infinity. By the three-Gram identities every sign board has fourth energy $1+o(1)$ and hence unnormalized operator norm $O(n^{3/4})$ by the fourth moment. On odd orders
$$
          a_p=\lambda_x\lambda_y\lambda_z
                \quad\text{outside }o(n^2)\text{ entries}.
$$
Each of the three letter signs is balanced up to $o(n)$. For instance the mean on $Z$ is the mean of $f_{xy}\lambda_x\lambda_y$ up to $o(1)$, which is $o(1)$ by the operator bound. More is true. In an arbitrary pair cut, the discrepancy from zero of the sign of the third letter, in units of $n^2$, is $O(n^{-1/4}+B+Q)$ when $B+Q\le1$. This follows by the same test using indicators and [three Gram matrices (7)](three-gram.md). Thus the sign classes of the actual outputs are cut-uniform in each orientation.

On even orders, $\lambda_x\lambda_y\lambda_z=-1$ outside $o(n^2)$ entries. Either the three signs are all close to constants of product $-1$ or all three are close to balanced. More precisely if $a,b,c$ denote the three means, pairwise independence of letters gives $|ab+c|,|bc+a|,|ca+b|\le2(B+Q)$. If e.g. $|a|\ge\tau>0$, substitution yields $|a|(1-b^2),|a|(1-c^2)\le4(B+Q)$ and gives the constant alternative. This dichotomy allows different alternatives along different subsequences. In the balanced case the signs give an approximate order-two Latin quotient.

## 2. A signed matrix along one matching

Fix $z$, with matching $x\mapsto P(x)$, and put
$$
 A_{it}=f_{i,P(t)},\qquad a_i=A_{ii},\qquad D=\operatorname{diag}(a),
 \qquad E=(AD+DA^\top)/2-I .
$$
Here $E$ has zero diagonal. At $i\ne t$ it has an edge precisely for a rectangle of **positive product** $a_i a_t A_{it}A_{ti}=1$, with $E_{it}=A_{it}a_t$ there. Positive rectangles can include opposite matched signs. In particular their total is not $n^2(B+Q)$.

The row sums have an exact formula. With $\mathbf1$ the constant vector and $p_i=(i,P(i),z)$,
$$
             (E\mathbf1)_i=w_Y(p_i)-w_X(p_i)-w_Z(p_i).             \tag{2}
$$
Indeed $AD\mathbf1$ is $C_Y$ on this list, while $DA^\top\mathbf1$ is $a_i d_{P(i)}$. On cyclically ordered parts the sum of the absolute row sums over all three families is at most $3n^2(B+Q)$. Moreover the number of ordered edges lying within a matched sign class is exactly the corresponding part of $n^2(B+Q)$. Thus when $B+Q=o(1)$, on most matchings one can delete $o(n)$ letters to make the support bipartite, and in the original matrix all but $o(n)$ row sums are exactly zero. We do not infer zero row sums on a principal restriction.

If $F$ denotes the board before matching, replace it by $F'_{ij}=r_i c_j F_{ij}$ for arbitrary signs $r,c$. The support of $E$ stays unchanged and $E'=\operatorname{diag}(r)E\operatorname{diag}(r)$. This is an identity for testing candidates. Independent switches of one board need not extend to an actual common colouring.

## 3. Spectral restrictions at the joint zero

Assume now that $B=Q=0$. All three boards are Hadamard by [three Gram matrices §5](three-gram.md). The support of $E$ is bipartite across the two signs of $a$, so $DED=-E$. Both $\mathbf1$ and $a$ are in its kernel by (2). Every vertex degree is even. The norm satisfies
$$
                     \|E\|_{\rm op}\le\sqrt n-1.                  \tag{3}
$$
In fact the largest eigenvalue of $I+E$ is at most $\|AD\|_{\rm op}=\sqrt n$, and the spectrum of $E$ is symmetric. In particular every degree is at most $(\sqrt n-1)^2$.

Put $K=(AD-DA^\top)/2$. Normality of $AD$ gives $[K,E]=0$ and $K^2=(I+E)^2-nI$. On a negative eigenspace of $E$ with eigenvalue $-\mu<0$, the skew matrix $K$ has square $- (n-(1-\mu)^2)I$, strictly negative by (3). Thus each nonzero eigenvalue has even multiplicity, by $D$ also for $+\mu$. In particular the rank is divisible by four. Since $\mathbf1$ is in the zero eigenspace, so is $K\mathbf1$, and similarly for $a$. Equivalently $\ker E$ contains $D(d_{P(i)})_i$ and $(d_i)_i$ by applying $AD=I+E+K$ to $\mathbf1,a$.

The two matched sign classes give a rectangular block $V$ of $E$ with zero row and column sums. If all degrees are at most two the nonempty components are cycles. Section 5 deals with this restriction at arbitrary orders. At $n\le8$ it is automatic by (3).

## 4. The permutation sign and a rational obstruction

Still take $B=Q=0$. On a nonzero pair of opposite eigenspaces of $E$, the restriction of $AD$ has positive determinant. Indeed on a space for $\eta$ its form is $(1+\eta)I+K$, with $K$ either zero or an invertible skew matrix. The dimension is even also when the skew part vanishes. The zero eigenspace of $E$ also gives positive determinant by $I+K$. Thus
$$
          \operatorname{sgn}P=\operatorname{sgn}(\det f)\,\lambda_z .
                                                                    \tag{4}
$$
In a Hadamard matrix of order $n>2$ the order is divisible by four by the first three normalized rows. Two rows differ at $n/2$ positions. Hence $\lambda$ is constant on each of the three parts, with product $-1$ by (1). All matching permutations in any one orientation have the same parity. In particular every relative permutation in that family is even.

For a positive eigenvalue $\mu$ of multiplicity $2s$ the following square test holds:
$$
       \big((n-1-\mu^2)^2-4\mu^2\big)^s
                \quad\text{is a square in }\mathbb Q(\mu).         \tag{5}
$$
Choose a basis matrix $U$ for the $\mu$-space over this field. The opposite space has basis $DU$ with the identical Gram matrix. For $V=U,DU$ and the respective $\eta=\mu,-\mu$, one has
$$
    \det(V^\top K V)=\det(V^\top V)\,(n-(1+\eta)^2)^s.
$$
This follows by the skew square in §3 and holds also in the singular case. Both determinants on the left are squares by skewness, for instance by simultaneous row and column elimination into alternating planes. Multiply and cancel the squared Gram determinant. In fact (5) holds in the smaller field $\mathbb Q(\mu^2)$ if the positive and negative eigenspaces are compared via one bipartition block. To see the precise descent, write $E$ in off-diagonal blocks $V,V^\top$. With $U$ a basis of the $\mu^2$-space of $VV^\top$ over $\mathbb Q(\mu^2)$, take the paired bases
$$
           U_\pm=\binom{U}{\pm V^\top U/\mu}.
$$
Their Gram is $2U^\top U$. The product of the two Pfaffians of $U_\pm^\top K U_\pm$ lies in $\mathbb Q(\mu^2)$, as changing the sign of $\mu$ exchanges them. This proves the claimed descent.

## 5. Spectral support and cycles

Let $\mathcal L$ be a direct sum of whole eigenspaces of $E$, of total dimension $r$, supported on $v$ vertices. Then
$$
                              nr\le v^2.                           \tag{6}
$$
Indeed $AD$ preserves $\mathcal L$ and scales norms by $\sqrt n$. The principal restriction to the support has Frobenius square $v^2$. Apply this to all nonzero eigenvalues. If the maximum ordinary support degree is $\Delta>0$ and $v$ counts nonisolated vertices, then $r\ge 2v/\Delta^2$ since $\operatorname{tr} E^2\ge 2v$ and $\|E\|_{\rm op}\le\Delta$. Thus $v\ge 2n/\Delta^2$.

Now suppose $\Delta=2$. Write the nonempty components as cycles of lengths $2l$ with multiplicities $m_l$. At any one the edges alternate in sign by the zero sums, so its rectangular block is $I-S$ up to ordering and an overall sign, with $S$ a cyclic shift of order $l$. Its null spaces on each side consist just of constants. Each $l$ must be odd. In fact the part $(K+DKD)/2$ commutes with $E$, and on each side it is a skew matrix with every off-diagonal entry equal to $1$ or $-1$. Restrict the commutation to one component. On each side the skew matrix must carry the constant kernel line into itself, hence kill it. Its row lengths off the diagonal are even. Also both $d_i$ and $d_{P(i)}$ are constant separately on each side of the cycle by the last kernel observation of §3.

Each cycle contributes rank $2(l-1)$. Therefore the total number of nonisolated vertices is at least $2n/3$ by (6). In particular $n=8$ permits only one six-cycle when $E\ne0$, while at $n\le4$ the support is empty. More generally
$$
    \sum_{l:\ d\mid l} 2l m_l\ \ge\
       \sqrt{2n\,\varphi(d)\sum_{l:\ d\mid l} m_l}
               \qquad(d>1).                                       \tag{7}
$$
Indeed the squared block has eigenvalues $2-2\cos(2\pi j/l)$. Keep both sides and just the frequencies of exact order $d$. These give whole eigenspaces of $E^2$ and hence of $E$. Formula (6) applies.

At $n>8$ the number of cycles with $3\mid l$ is even. Each contributes multiplicity two at $\mu=\sqrt3$, and there are no other contributions. If their number were odd, (5) with descent would make $(n-4)^2-12$ a rational square. At $n\ge12$ this integer lies strictly between consecutive squares.

Finally if there is just one cycle then $n=2l+2$ at $n\ge8$, since $2l\le n\le 2l^2/(l-1)$ by (6), and $4\mid n$ with $l$ odd. This uses $l\ge3$. At every divisor $d>1$ of $l$, (5) requires
$$
       (n-1-\alpha)^2-4\alpha\ \text{ a square in }\mathbb Q(\alpha),
          \qquad\alpha=2-2\cos(2\pi/d).
$$
All these tests are for a single pivot letter. Multiple components of unbounded degree and matchings with only odd rectangles are allowed.

## 6. Multiplicity four up to logarithmic degree

For a nonzero eigenvalue $\mu$ of $E$, let $d$ be the degree over $\mathbb Q$ of $\alpha=\mu^2$. Suppose its conjugates are at most $b^2$, for example take $b=\Delta$. Then
$$
      \boxed{\quad n>(256(1+b)^4)^d
         \quad\Longrightarrow\quad 4\mid\operatorname{mult}_E(\mu).\quad}    \tag{8}
$$
This uses only one list with the hypotheses of [single cycle §1](single-cycle-defect.md), without any restriction on the support. All conjugates $\alpha_i$ are positive since $E^2$ is integral positive semidefinite and $\alpha\ne0$.

By §3 and the descent in (5), failure of the multiplicity conclusion would require that
$$
       F(n)=\prod_{i=1}^d \big((n-1-\alpha_i)^2-4\alpha_i\big)
$$
be a square in $\mathbb Z$. The polynomial $F$ is monic integral of degree $2d$. It is not a square polynomial since its largest root $(1+\sqrt{\max\alpha_i})^2$ is simple.

Put $M=(1+b)^2$. Write $\prod_i\sqrt{(1-(1+\alpha_i)t)^2-4\alpha_i t^2}=\sum_j c_j t^j$ with constant coefficient one. Every $c_j$ is a rational integer. Indeed the solution $C$ of $C=1+uC^2$ with constant one has integer coefficients by recursion and $\sqrt{1-4u}=1-2uC$. For a single factor take $u=\alpha_i t^2/(1-(1+\alpha_i)t)^2$, then multiply by $1-(1+\alpha_i)t$. The product gives symmetric integer polynomials in the conjugates.

Each of the $2d$ single-root factors $\sqrt{1-rt}$ has coefficients bounded in absolute value by $M^j$ at degree $j$, by the binomial recursion and $0\le r\le M$. Counting compositions gives $|c_j|\le 2^{2d+j}M^j$. Put $P(X)=\sum_{j=0}^d c_j X^{d-j}$. For $n>(256M^2)^d$ the remaining tail gives
$$
              |\sqrt{F(n)}-P(n)|\le 2^{3d+2}M^{d+1}/n<1 .
$$
But $F-P^2$ is a nonzero integer polynomial of degree at most $d-1$. Its coefficients are bounded by $2(64M^2)^d$, since even in the squared truncation at index $j\le2d$ the absolute coefficient is bounded by the compositions into $4d$ factors, at most $2^{4d+j}M^j$. Beyond one plus the coefficient bound the leading term dominates by the geometric series. Thus $\sqrt{F(n)}$ cannot be an integer. This proves (8).

For a union of cycles as in §5 the count $\sum_{l:\ d\mid l}m_l$ must be even whenever $d>1$ is odd and $144^{\varphi(d)}<n$. Indeed the corresponding positive eigenvalue has twice this multiplicity and its square has degree at most $\varphi(d)/2$ by the conjugate pairs of primitive roots, with $b=2$. In particular if **all** half-lengths are below $\log_{144}n$, every length occurs an even number of times, by descending induction on the half-length. The simultaneous upper bound on the lengths matters to this last deduction.

A sharper small case uses $5\mid l$. For $n>12$ the number of such cycles is even. Otherwise (5) at $\alpha^2-5\alpha+5=0$ requires the rational norm
$$
             (n^2-7n+1)^2-20n
$$
to be a square. At sixteen the value $20705$ is strictly between $143^2$ and $144^2$. For $n\ge20$ it lies strictly between $(n^2-7n)^2$ and $(n^2-7n+1)^2$. This gives the claimed parity since $4\mid n$.
