# Four edges from arbitrary dense pieces of affine matchings

[PROOF, local draft, unrefereed] This treats the four-edge problem directly. It includes a regime with a persistent bilinear phase and does not require the ten-letter hypothesis (H).

## 1. Main assertion

Let an order-$q$ partial Latin table have its two input alphabets identified with $\mathbb F_q$ by any two fixed bijections. Suppose at least $\delta q$ distinct letters have at least $\delta q$ of their actual cells on respective lines
$$
                  y=L_s x=a_s x+b_s,\qquad a_s\ne0,
$$
where the selected slopes are distinct and $\delta>0$ is fixed. Then there are $\Omega_\delta(q^3)$ ordered nontrivial boxes on those pieces alone. All four cells are actual and the two antidiagonal letters agree. In fact $\Omega_\delta(q^3)$ of these have exactly seven vertices.

One may allow bounded multiplicity of slopes by keeping one letter per slope. In particular every positive-density subtable of a table carried by such lines has this conclusion, by discarding letters of small degree. All three parts may first be permuted. Only the two input identifications must be common to the selected pieces.

More generally take distinct lines, one per selected letter. Use the slope count $M$ of [affine energy §1](affine-energy.md). The same conclusion holds when
$$
                              M=O(q^3).                         \tag{1}
$$
In §7 we allow further concentration. It suffices to prove a positive lower limit for every sequence satisfying the hypotheses with fixed constants. Delete all cells outside the pieces and keep the original three alphabets. If coincident lines were allowed, each has at most $1/\delta$ selected letters by cell disjointness, so one could thin to distinct lines first.

## 2. Pencils and intercalates

If $\Omega(q)$ lines go through one point, translate this point to the origin and remove the origin. On these lines take coordinates $u=-\log x,\ v=\log y$ in the cyclic group of order $N=q-1$, using a generator of $\mathbb F_q^\times$. The slope letters are distinct here and have coordinates $u+v$. There are $\Omega(N^2)$ occupied pairs. They contain $\Omega(N^3)$ squares with common nonzero step, hence give the required boxes.

For the last count use the finite multidimensional Szemerédi theorem in the form used in [QH counterexample §4](qh-counterexample.md), with the four corners of a unit square. Choose a fixed grid side $k$ for half the lower density bound. With $u,v,t$ independent uniform group elements, a positive fraction of the grids $(u+i t,v+j t)$, $1\le i,j\le k$, have at least this density, counting parameter positions. A positive integer step $l<k$ works on each such grid. The probability of any $lt=0$ is $O(k^2/N)$. For fixed $i,j,l$ the map $(u,v,t)\mapsto(u+it,v+jt,lt)$ has fibres of size at most $l$. This proves the claimed order with no restriction on the characteristic.

For distinct rows and columns the only other collision of letters possible is equality of the two diagonal letters. Their slope would have to be $-a_s$. A pair of prescribed lines gives at most $q$ such configurations, since the first row determines the second. With slope multiplicities $m_a$, this loses at most $q\sum_a m_a^2\le q\sqrt M$, using the quotient one term of $M$. This is $o(q^3)$ even under $M=o(q^4)$.

Hence in a putative countersequence we may assume no point contains a positive fraction of the lines. By [affine energy](affine-energy.md),
$$
               E=\#\{L_1^{-1}L_2=L_3^{-1}L_4\}=o(q^3).         \tag{2}
$$

## 3. A rectangle operator on the nonconstant frequencies

The full lines are auxiliary permutations. Their crossings at cells not in the partial table need not satisfy any Latin condition. Define
$$
 T_s(x,y)=((y-b_s)/a_s,a_s x+b_s).
$$
Write a rectangle as $(x,y,u,v)$ with rows $x,x+u$ and columns $y,y+v$. Let $W$ be the sum, divided by $q$, of the pullbacks by
$$
 (x,y,u,v)\mapsto((y-b_s)/a_s,a_s x+b_s,v/a_s,a_s u).
$$
It is self-adjoint on uniform probability space. Let $\Pi$ average in $x,y$ keeping $u,v$. It commutes with $W$. We prove
$$
 \|W(1-\Pi)\|_{\rm op}^4\le E/q^3+O(M/q^{13/4}).              \tag{3}
$$

Fix any nontrivial additive character $\chi$. Input frequency $(r,t)$ in $x,y$ maps to $(R,T)=(a_s t,r/a_s)$ with multiplier $\chi((t-r/a_s)b_s)$. The product $k=rt$ is preserved. For $k\ne0$ use the auxiliary variables $(ru,tv)$ at each frequency. The pullback carries these variables to the swap of $(Ru,Tv)$, independently of the line. The operator norm in this block is that of the matrix
$$
 A_k(R,r)=q^{-1}\sum_{a_s=Rr/k}\chi((k/r-k/R)b_s),\quad R,r\ne0 .
$$
For the two axes excluding the origin, the block exchanges axes and is self-adjoint. From $(0,t)$ to $(R,0)$ use $(tv,u/t)$ at the input and $(Ru,v/R)$ at the output, giving identical auxiliary variables under the pullback. The matrix in that direction is
$$
 A_0(R,t)=q^{-1}\sum_{a_s=R/t}\chi(t b_s),\quad R,t\ne0 .
$$
The norm of the joint axes block is its norm. These changes of variables are permutations and the frequency decomposition uses normalized characters.

Expand $\operatorname{tr}((A_k A_k^*)^2)$. Take the rows $R,hR$ and columns $r,wr$ for $k\ne0$, or columns $t,t/w$ on the axes. The slopes in positions $11,21,12,22$ are $a,ha,wa,hwa$. The intercepts $b_{ij}$ may be chosen independently from their respective slope lists. Put
$$
 D_1=b_{11}-b_{21}-(b_{12}-b_{22})/w,\qquad
 D_2=b_{11}-b_{12}-(b_{21}-b_{22})/h .
$$
With signs $+,-,-,+$ the phase argument is $kD_1/r-(r/a)D_2$ for $k\ne0$, and $tD_1$ on the axes. For each of the $M$ ordered line tuples with the slope relation there is exactly one free nonzero frequency $r$ or $t$. The condition $D_1=0$ is exactly $L_{11}^{-1}L_{21}=L_{12}^{-1}L_{22}$. These tuples cost at most $E/q^3$ after the factor $q^{-4}$.

For $D_1\ne0$ the sum on the axes is $-1$. The other sums are $O(q^{3/4})$ by the following elementary estimate. Write $K(A,B)=\sum_{x\ne0}\chi(Ax+B/x)$. By orthogonality $\sum_{A,B}|K(A,B)|^4$ is $q^2$ times the additive energy of $\{(x,1/x)\}$. There are at most $q^2$ solutions with first-coordinate sum zero. Otherwise the two sums determine the product of the summands in the first coordinate, hence the unordered pair, giving at most another $2q^2$ solutions. For $(A,B)\ne(0,0)$ the $q-1$ distinct pairs $(\lambda A,B/\lambda)$ give identical sums. This proves the estimate, including characteristic two. The fourth trace bounds the fourth power of the matrix norm, proving (3).

## 4. The remaining frequencies and bilinear phases

For a complex array write
$$
 \Box f=f(x,y)\overline{f(x+u,y)f(x,y+v)}f(x+u,y+v),
 \qquad b(f)=\mathbb E\Box f .
$$
Use real $|f|,|g|\le1$ below and write $K_f=\Pi\Box f$. Set
$$
 \Delta(f)=\sup_{\lambda\in\mathbb F_q,\ |U|,|V|\le1}
 |\mathbb E_{x,y} f(x,y)\chi(\lambda xy)U(x)V(y)| .
$$
For every nonzero $a$ the quantity
$$
 I_a(f,g)=\mathbb E_{u,v} K_f(u,v)K_g(v/a,au)
$$
is nonnegative. It is the average, over independent translations $B,C$, of $b(f(x,y)g(y/a+B,ax+C))$. Similarly $\langle K_f,K_g(hu,v/h)\rangle\ge0$ for every $h\ne0$, using independent translations in the map $(x,y)\mapsto(hx,y/h)$.

Here is a bound for uniformly distributed slopes:
$$
           q^{-1}\sum_{a\ne0} I_a(f,g)\le 2/q+2\Delta(f).      \tag{4}
$$
Indeed expand
$$
 K_f(u,v)=\sum_\eta c_f(u,\eta)\chi(\eta v),\qquad
 c_f(u,\eta)=\mathbb E_x\left|\mathbb E_y
 f(x,y)f(x+u,y)\overline{\chi(\eta y)}\right|^2 .
$$
These coefficients are nonnegative, symmetric in $\eta$, and sum to at most one for each $u$. Put
$$
 B_f(\lambda)=\mathbb E_u c_f(u,\lambda u)
              =b(f(x,y)\chi(\lambda xy)).
$$
The last equality follows by expanding the box, with the sign immaterial by symmetry. Thus $B_f(\lambda)\le\Delta(f)$ by fixing the other row and column in the box. Also $\sum_\lambda B_g(\lambda)\le2$, paying at most one for $u=0$. Substitute $v=az$ in the slope sum. The term obtained by extending the sum to $a=0$ is nonnegative, since it uses $K_f(u,0)K_g(z,0)$. Orthogonality bounds the result by
$$
 \mathbb E_{u,z}\sum_{\eta z+\eta' u=0} c_f(u,\eta)c_g(z,\eta')
 \le 2/q+\sum_\lambda B_f(\lambda)B_g(-\lambda).
$$
This gives (4).

If multiplicities are bounded, positivity and (4) suffice. For (1) write $S_a K(u,v)=K(v/a,au)$ and $W_0=q^{-1}\sum_s S_{a_s}$. Then
$$
 \|W_0 K_f\|_2^2=\sum_{h\ne0} p(h)\langle K_f,K_f(hu,v/h)\rangle ,
 \qquad
 p(h)=q^{-2}\#\{(s,l):a_s/a_l=h\}.
$$
The uniform mean over $h$ of the inner products is $O(\Delta(f)+1/q)$ by (4). Indeed at $uv\ne0$ the two uniform actions visit the same orbit, and the axes have measure at most $2/q$. All inner products lie in $[0,1]$. Since $\sum p(h)^2=M/q^4$, Cauchy gives
$$
              \|W_0 K_f\|_2^2\ll (M/q^3)^{1/2}
                                (\Delta(f)+1/q)^{1/2}.          \tag{5}
$$
This also describes why estimating all frequencies by an ordinary spectral gap would fail. Every function of $uv$ is invariant under every individual difference move.

## 5. Returning to the partial table

Assume $\Delta(f)=o(1)$. By (1)–(5),
$$
 q^{-1}\sum_s b(f\cdot(g\circ T_s))
   =\langle \Box f,W\Box g\rangle=o(1)
$$
uniformly for real unit-bounded $g$. For each term the only rectangle change is a transposition of the two directions. Write $D_s$ for the rows of the retained matching. The integral in [tagged phases (2)](tagged-phases.md) is exactly
$$
 q^{-1}\sum_s \mathbb E_{x,y}1_{D_s}(x)1_{L_s D_s}(y)
                         f(x,y) g(T_s(x,y)).
$$
Two Cauchy inequalities at fixed $s$ bound the absolute inner average by $b(f\cdot(g\circ T_s))^{1/4}$. Averaging proves (2) there. No mask was inserted into the Fourier calculation.

Use the phase group $e(t_\lambda(x,y))=\chi(\lambda xy)$. Every nonzero phase has cut norm at most $q^{-1/2}$ by orthogonality. For the edge $(x,L_s x,s)$ take $e(r_\lambda)=\chi(\lambda b_s x)$. The exact identity
$$
                 x L_s X-X L_s x=b_s(x-X)
$$
verifies the matching tag condition. The criterion proves the result, completing §1.

## 6. Example with no large pencil

For every nonzero $a$ use $y=ax+a^2$. No point lies on more than two such lines, since a monic quadratic has at most two roots. At every covered cell keep just one line, chosen arbitrarily. This is partial Latin and retains at least $q(q-1)/2$ cells. Every fixed positive-density subset has $\Omega(q^3)$ boxes with exactly seven vertices by §1. Neither a concurrent family of linear size nor a class of parallel lines of linear size exists in this presentation.

## 7. A longer multiplicative walk

**Update.** The short-trace bound on $M$ in (6) is removed in [affine products](affine-products.md) by working with powers before taking the fourth trace.

Condition (1) can be replaced by the two requirements
$$
 M=o(q^{13/4}),\qquad
 \sum_{h\ne0} (p^{*j}(h))^2=O(1/q)                           \tag{6}
$$
for some fixed $j\ge1$. Here $*$ is ordinary convolution of masses on $\mathbb F_q^\times$. Indeed (2) and (3) still give decay on all nonconstant frequencies. Since $W_0$ is self-adjoint and its square averages the dilations with masses $p$, the proof of (5) with $p^{*j}$ gives $\|W_0^jK_f\|_2^2=o(1)$ whenever $\Delta(f)=o(1)$. Hölder on the spectral measure gives $\|W_0 K_f\|_2=o(1)$. This proves the extension.

For example, (6) also suffices with the second condition weakened to uniform integrability of $(q-1)p^{*j}$ under the uniform probability on nonzero elements. Truncate this density at a fixed constant before using the uniform mean in §4 and then let the constant grow. More generally the same proof works if
$$
 \lim_{j\to\infty}\lim_{A\to\infty}\limsup_q
 \left(\sum_{h:(q-1)p^{*j}(h)>A}p^{*j}(h)\right)^{1/(2j)}=0 .
$$
Here first fix $j,A$, use $\|K_f\|_2\le1$ in Hölder and the bound one on the correlations at heavy dilations, and take limits in the displayed order.

A different sufficient input is $\sup_{\theta\ne1}|q^{-1}\sum_s\theta(a_s)|=o(1)$ over multiplicative characters, together with the same bound on $M$ as in (6). In that case $W_0^2$ is within $o(1)$ in operator norm of its total mass times uniform dilation averaging, by diagonalizing the unitary dilation action. This gives the conclusion directly from (4). These tests concern the slopes only. The intercepts remain arbitrary.

## 8. Why the earlier small budgets need not exist

In this aligned orientation a positive fraction of long affine pieces actually **precludes** the small-error overlap in [centred packets §5](centred-packets.md) and [partial packets §1](partial-packets.md) if the matches are required on the pieces themselves. This fact needs neither (1) nor distinct slopes.

Use $f(x,y)=\chi(xy)$ and $g=\overline f$. Then $b(f)=1/q$ by orthogonality. When a full or partial auxiliary letter $P$ agrees with $L_s$ on a row set $U$ of density at least $d>0$, the array
$$
       f(x,y)g(P^{-1}y,Px)
$$
extended by zero off its domain restricts on $U\times L_s U$ to a product of two unit phases. Indeed for $y=L_s X$ it is $\chi(b_s(x-X))$. Its normalized box fourth power is at least $d^4$, by testing with the corresponding row and column vectors supported on this rectangle, or by restriction of the Schatten four norm.

For a real-test budget take the four choices of real or imaginary parts of $f,g$. Each individual part has box norm at most $q^{-1/4}$ by the triangle inequality. For each such auxiliary letter one of the four products has box norm at least $d/4$, again by the triangle inequality. If a positive fraction of the actual letters had this agreement for fixed $d$, choose one auxiliary letter for each. Each auxiliary letter is used at most $1/d$ times by disjointness of the actual cells. One real pair works on a positive fraction. The sum divided by $q$ of its box fourth powers there must tend to zero by [centred packets (3)](centred-packets.md) or [partial packets §§2–3](partial-packets.md) under the respective small budgets, a contradiction. Thus for tables supported on these lines the sum of maximum overlaps in that direction is $o(q^2)$ for every such family. The statement says nothing about a different permutation of the three parts that changes which part supplies the matchings.

In particular the example of §6 is dense, avoids those overlap hypotheses and admits the counting theorem above. Another illustration is a full abelian difference table $y=x+s$, where one uses the character of a nondegenerate bicharacter symmetric in its two variables in place of $\chi(xy)$. Over a cyclic group of order $n$ one can take $\exp(2\pi\mathrm i xy/n)$, with the same proof and box fourth power $1/n$. This last obstruction concerns the proposed overlap implication from density. It is consistent with the many squares in §2.
