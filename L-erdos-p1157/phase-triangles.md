# A trace bound for phases on the actual triangles

[PROOF, provisional hand proof] Suppose a partial Latin table on three classes of size $n$ has shadow indicators $F,H,G$ on $XY,YZ,XZ$ respectively, all at cut discrepancy $o(1)$ from the same **fixed** $d>0$. Put complex numbers of modulus one on the three shadows, read cyclically as $a(x,y),b(y,z),c(z,x)$. Suppose
$$
                  a(x,y)b(y,z)c(z,x)=1
                  \qquad ((x,y,z)\in T).                          \tag{1}
$$
Under just these hypotheses, on **all shadow triangles** the mean real part of this product is at least $-1/2-o(1)$. Here we use uniform counting. The input equality is on $O(n^2)$ generating triangles and the conclusion concerns $(d^3+o(1))n^3$ triangles. Requiring (1) off $o(n^2)$ actual entries suffices, by deleting those entries and using pair uniqueness.

## 1. Three contractions

Suppose $A:\mathcal Y\to\mathcal X$, $B:\mathcal Z\to\mathcal Y$, $C:\mathcal X\to\mathcal Z$ are finite matrices and
$$
              \begin{pmatrix} I&A&C^*\\ A^*&I&B\\ C&B^*&I\end{pmatrix}
                  \succeq 0 .
$$
Then
$$
     -\operatorname{Re}\operatorname{tr} ABC
        \le \frac16\big(\|A\|_F^2+\|B\|_F^2+\|C\|_F^2\big).          \tag{2}
$$
Take singular pairs $Av_i=s_i u_i$ for positive singular values. The two diagonal blocks imply $s_i\le1$. Put
$t_i=(\|B^*v_i\|^2+\|Cu_i\|^2)/2$.
The Schur complement of the third diagonal block at $(u_i,-v_i)$ gives
$$
 \|Cu_i-B^*v_i\|^2\le2(1-s_i),\qquad
 -\operatorname{Re}\langle v_i,BCu_i\rangle
      \le\min(t_i,1-s_i-t_i)\le\min(t_i,(1-s_i)/2).
$$
For $s\in[0,1]$ and $t\ge0$,
$$
            s\min(t,(1-s)/2)\le s^2/6+t/3.                        \tag{3}
$$
For $s\le1/3$ drop the first term on the right. Otherwise test $t=(1-s)/2$, where six times the slack is $(2s-1)^2$. Sum over the orthonormal pairs to get (2). The matrix constant is sharp already for three scalars all equal to $-1/2$. This gives no assertion of sharpness for a table.

## 2. Bounded-rank compression on a shadow

Use the matrices
$$
             A=(Fa)/(dn),\quad B=(Hb)/(dn),\quad C=(G^{\mathsf T} c)/(dn),
$$
with pointwise products, and put the corresponding degrees divided by $dn$ on the three diagonal blocks. This block matrix is positive semidefinite. Each actual triangle contributes its rank-one Hermitian correlation matrix divided by $dn$, since the three phase entries around it have product one. Every shadow pair occurs once. The trace of $ABC$ is the product sum normalized by $d^3n^3$.

The three full squared Frobenius norms are $1/d+o(1)$, but at any fixed singular threshold $\rho>0$ the squared sum of the singular values above $\rho$ of **each** matrix is at most $1+o_\rho(1)$. To see this for $A$, let $L$ be its singular truncation. There are boundedly many terms, and each left and right singular vector above threshold has maximum coordinate at most $1/(d\rho\sqrt n)$ by the row and column norms. Thus $n|L_{xy}|$ is uniformly approximable in sup norm by bounded step functions on a bounded number of row and column classes at any fixed precision. Quantize the real and imaginary parts of the scaled singular vectors separately. The cut estimate therefore gives
$$
     \|L\|_F^2=\operatorname{Re}\operatorname{tr}(L^*A)
          \le\frac{1}{dn}\sum_{xy} F(x,y)|L_{xy}|
          =\frac1n\sum_{xy}|L_{xy}|+o_\rho(1)
          \le\|L\|_F+o_\rho(1).                                   \tag{4}
$$
The same argument applies to the other two matrices.

## 3. Passing to the trace

On each part select the span of both incident lists of above-threshold singular vectors. Its dimension is bounded for fixed $\rho$. A span of two almost dependent lists need not itself have a uniformly bounded scaled basis. We handle the diagonal blocks **before** compression. Remove from each part the $o(n)$ vertices with degree differing from $dn$ by more than $\epsilon_n n$, where $\epsilon_n\downarrow0$ sufficiently slowly. This is possible by the cuts. Take principal restrictions and pad the off-diagonal matrices with zeros, retaining the notation above. The normalized triangle count changes by $o(1)$. The proof of (4) applies unchanged to these restricted matrices. Take the spans just described for the restricted matrices.

Increase each diagonal block to $(1+\epsilon_n/d)I$ and compress by the three orthogonal projections. Write primes for the compressed matrices, extended by zero as needed. Each preserves the entire high singular truncation, so $\|A-A'\|_{\mathrm{op}}\le 2\rho$ and similarly for the other two. For fixed $\rho$ the rank bound $M=M(d,\rho)$ is independent of $n$. For any fixed $\eta>0$ the squared Frobenius norm is at most the sum of the $M$ largest squared singular values of the original matrix, hence at most
$$
                 1+o_\eta(1)+M\eta^2
$$
by (4) at threshold $\eta$. Indeed, expand the trace of $AA^*$ against the range projection in a left singular basis. Its diagonal weights lie in $[0,1]$ and sum to at most $M$. The domain projection can only decrease this trace. Taking $n$ to infinity and then $\eta$ to zero gives $\limsup\|A'\|_F^2\le1$, and similarly for the other two matrices.

The trace changes by $O_d(\rho)$ by telescoping with one operator norm and two Frobenius norms. Apply (2) to the compression divided by $1+\epsilon_n/d$ and then let $n$ tend to infinity and $\rho$ to zero in that order. This proves
$$
                         \operatorname{Re}\operatorname{tr}ABC
                                      \ \ge\ -1/2-o(1).            \tag{5}
$$
Finally the ordinary triangle count follows by telescoping the three indicators with their constant cut predictors, fixing one vertex for each replacement. This finishes the assertion.
