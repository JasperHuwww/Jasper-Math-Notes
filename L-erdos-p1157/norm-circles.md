# A pencil after projection along a norm circle

[PROOF, provisional] Let $K=\mathbb F_q$ with $q=r^2\to\infty$, $\bar x=x^r$, $N=\{a:a\bar a=1\}$, and $V=K^d$ of order $n=q^d$. Use any dimension $d\ge1$. The two parts of this note treat the exceptional slopes in [reciprocal actions §1](reciprocal-actions.md).

## 1. Circle count

Suppose an order-$n$ partial Latin table contains $\Omega(n)$ distinct letters each agreeing on $\Omega(n)$ rows with distinct maps
$$
                       Y=a_s X+b_s,\qquad a_s\in N .
$$
Suppose also the largest slope probability on these letters is $o(1)$. Choose one nonzero $K$-linear coordinate on both sides, with scalar coordinates $x,y$ and projected intercept $d_s$. Assume for fixed $u,v\in K$, $\kappa\in N$,
$$
                     d_s-\kappa a_s\bar d_s=v-a_s u              \tag{1}
$$
on the selected letters. The parameters and coordinates may depend on the table. Then there are $\Omega(n^3)$ ordered boxes on exactly seven vertices on the selected pieces.

The left side of (1) is killed by $z\mapsto z+\kappa a_s\bar z$. Since at least two slopes occur, $v=\kappa\bar u$. For $O\in K$ put $O'=v-\kappa\bar O$. Each selected letter admits exactly $r$ centres $O$ such that
$$
                      a_s O+d_s=O'.                               \tag{2}
$$
Indeed $O\mapsto a_s O+\kappa\bar O$ is linear over $\mathbb F_r$ with kernel of order $r$, since $O/\bar O$ maps $K^\times$ onto $N$ with fibres of size $r-1$. Its image is precisely the line of $z$ with $z=\kappa a_s\bar z$. Equation (1) gives this condition for $v-d_s$.

At each centre partition by nonzero radii $t\in\mathbb F_r^\times$, imposing
$$
                  (x-O)\overline{(x-O)}
                    =(y-O')\overline{(y-O')}=t.
$$
Keep only the cells of letters satisfying (2) there. Each actual selected cell occurs $r$ times before omitting zero radii and at least $r-1$ times afterwards. Each of the $q(r-1)$ boards has side
$$
                       m=(r+1)q^{d-1}.
$$
Hence a positive fraction have density bounded below, since $q(r-1)m^2\asymp r n^2$.

Fix a representative $z_t$ of norm $t$. Write $x=O+z_t h$, $y=O'+z_t k$, so $h,k\in N$. In the remaining coordinates $X',Y'\in K^{d-1}$ the equations on this board read
$$
              (k,Y')=(a_s,b'_s)(h,X')\quad
                    \text{in }K^{d-1}\rtimes N.
$$
At a fixed centre the slope determines $d_s$, so distinct letters give distinct group elements. Apply [abelian steps §§1–2](abelian-steps.md) with $N$ in place of the full multiplicative group. The same proof works since every nonidentity scalar has no nonzero fixed vector, $|N|=r+1$ and at most two of its elements square to one. Thus each dense board supplies $\Omega(m^3)$ exact-seven boxes, totalling $\Omega(n^3)$ with repetitions.

To remove repetitions fix the repeated letter $s$ and its first row. Fix also any two distinct solutions $O_1,O_2$ of (2) for this letter. If a box is counted at two distinct centres, the squared norms of its two projected rows about those centres coincide. The difference of the two squared norms is affine over $\mathbb F_r$ as a function of the centre, so it vanishes on the whole line of solutions of (2), in particular at $O_1,O_2$. Thus the second projected row has prescribed norm about $O_1$ and prescribed trace pairing with the nonzero $O_2-O_1$. There are at most two possibilities. The trace pairing is nondegenerate, and the norm on any affine line has nonzero quadratic coefficient, also in characteristic two. This includes coinciding projected rows. The total contributions from such boxes, even allowing $r$ repetitions, are at most
$$
                         n\cdot n\cdot 2q^{d-1}\cdot r=o(n^3).
$$
The ordered rows and repeated letter already determine both columns, and the radius is unique for each centre. This proves the count.

## 2. Two-step projection

Use a nontrivial additive character $\chi$ of $K$ invariant under $z\mapsto\bar z$, for instance one obtained by composing a nontrivial character of $\mathbb F_r$ with trace. Let the independent uniform letters be numbered 1 and 2. The two successive rectangle moves of [affine lines §3](affine-lines.md) compose on the starting points to
$$
 (X,Y)\mapsto(hX+B,Y/h+C),\qquad h=a_1/a_2,\quad
 B=(b_1-b_2)/a_2,\quad C=b_2-b_1/h .
$$
The differences transform by $(U,V')\mapsto(hU,V'/h)$. Take a nonzero pair of $K$-linear frequencies $(R,T)$ and its orbit $(zR,T/z)$, $z\in N$. As in [projected lines §2](projected-lines.md), storing the differences in the coordinates $(zU,V'/z)$ leaves a scalar matrix tensored with the identity. Its phase at index $z$ is
$$
 \chi\big(z R(B)+T(C)/z\big)
       =\chi\big(z(D_1-D_2)/a_2\big),\qquad
                  D_s=R(b_s)-a_s\overline{T(b_s)} .                 \tag{3}
$$
Here we used $1/z=\bar z$ and $1/h=\bar h$. Thus this block is the restriction to indices $N$ of the one-coordinate matrix in [reciprocal actions (1)](reciprocal-actions.md) for the symmetric law of $g_2^{-1}g_1$, $g_s(t)=a_s t+D_s$. This is an invariant block as $h\in N$.

Suppose the slope law has the polynomial spread of [product characters (1)](product-characters.md). No condition on norm cosets is imposed here. If the probability of $D_s=v-a_s u$ tends to zero uniformly in $u,v$, then the matrix norm tends to zero by [reciprocal actions §4](reciprocal-actions.md), fixing the second letter to transfer pencil escape. If $R,T$ are independent over $K$, each slope permits at most $q^{d-1}$ intercepts satisfying this pencil equation, by surjectivity of the pair. The same upper bound holds if one frequency vanishes, or if $T=\lambda R$ with $R\ne0$, $\lambda\bar\lambda\ne1$, since $z\mapsto z-a_s\bar\lambda\bar z$ is then invertible. Altogether these cases have pencil mass $O((r+1)/q)$. In the only remaining case $T=\lambda R$ with $\lambda\in N$, a pencil of positive probability gives precisely (1) with projected coordinate $R$ and $\kappa=\bar\lambda$, on a positive proportion of the letters. Section 1 applies to that subfamily. In particular every failure of uniform decay of the nonconstant-frequency norm along a subsequence supplies the asserted cubic count along a further subsequence.

## 3. Combining different norm cosets

For general nonzero slopes in $K$, let $W_c$ be the single-move average restricted and normalized on one coset $cN$ having probability at least $q^{-\alpha/4}$, for slopes originally satisfying [product characters (1)](product-characters.md) with exponent $0<\alpha\le1/4$. Rescale $Y$ by $1/c$ so §2 applies with exponent $\alpha/2$. For the nonexceptional frequency pairs the pencil estimate there is now $O(q^{\alpha/4}(r+1)/q)=o(1)$, since fewer letters may be used. Thus on the orthogonal complement of the constant frequencies and the following exceptional subspace, $\|W_c\|=o(1)$ uniformly, by applying §2 to $W_c^2$ and using self-adjointness.

In the original coordinates the exceptional subspace consists of the pairs
$$
                T=\lambda R,\quad R\ne0,\quad c\lambda\in N.        \tag{4}
$$
Indeed a column frequency $T$ becomes $cT$ after rescaling. The subspace is invariant under the single move since $(R,T)$ becomes $(a_s T,R/a_s)$ and $a_s/c\in N$. For distinct cosets the subspaces in (4) are mutually orthogonal. If the largest coset probability tends to zero, the weighted sum of the exceptional restrictions has operator norm at most that largest probability. All other nonconstant restrictions together cost $o(1)$ by the uniform estimate. If some coset instead has positive limiting mass, one may retain just that coset and use §2, including the count of §1 if decay fails. This last thinning is only by a fixed positive proportion.
