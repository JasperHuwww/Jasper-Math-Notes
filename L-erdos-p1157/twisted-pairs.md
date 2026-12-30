# Pair monodromy and independent lifts at length ten

[PROOF, local draft] Keep the notation of [single-fold.md](single-fold.md). Sections 1–3 work also in characteristic two. They replace the slice certificates and the subgroup-index step of §§12.83 and 12.95. All groups here are geometric. The only separability convention is to remove purely inseparable powers as in §1 of that note. These powers have no effect on geometric fibres or Galois actions.

## 1. Two equations

For two walks with the same word let $r_i=(a_i,a'_i)$ be their two $x$ coordinates at the $i$-th $x$ position. At the intervening $y$ position the vector $v=(u,u')^t$ satisfies
$$
Av=c A^{(P)} v^{(Q)},\qquad
A=\begin{pmatrix}a_i&-a'_i\\a_{i+1}&-a'_{i+1}\end{pmatrix}.
$$
Superscripts in parentheses denote entrywise powers. On $\det A\ne0$ this is a finite étale space of $Q^2$ vectors of dimension two over $\mathbb F_Q$. Indeed in the form $v^{(Q)}=M^{-1}v$ the two equations are monic with relatively prime leading monomials $u^Q,u'^Q$ and have invertible Jacobian. An $\mathbb F_Q$ basis is a geometric basis too, since proportional nonzero solutions have ratio fixed by the $Q$-power map.

For generic $A$ the action on the solution space contains $\mathrm{SL}_2(Q)$. Here are details avoiding a minimal-index bound. For variable $M$, $v=Mv^{(Q)}$ has basis torsor
$M=U(U^{(Q)})^{-1}$ with connected source $\mathrm{GL}_2$ and right group $\mathrm{GL}_2(Q)$. It is finite étale by the preceding calculation (independence is a union of components, tested by all nonzero $\mathbb F_Q$-linear combinations). The base change $M=c A^{-1} A^{(P)}$ is likewise a connected Galois cover with group $\mathrm{GL}_2(P)$, using $U=A^{-1}$ and scaling the target. Thus the group after base change is normal in $\mathrm{GL}_2(Q)$ and its quotient is a quotient of $\mathrm{GL}_2(P)$ by the intersection of splitting fields. The $p$-part of the latter group's order is $P<Q$. The subgroup of upper unitriangular matrices of order $Q$ therefore meets the normal subgroup nontrivially. Diagonal conjugation and swapping axes give both full root subgroups, which generate $\mathrm{SL}_2(Q)$.

## 2. One divisor isolates each factor

Take all $r_i$ independent. For each adjacent factor the divisor $\det A=0$ is distinct from all other adjacent determinants since $m\ge3$. At its generic point inertia is trivial in all other factors. We show its image in this factor has order divisible by $p$.

Write the two signed rows as $a$ and $t a+\delta(1,0)$ where $\delta$ is a uniformizer and $a,t$ are generic. Work over the Laurent series field with algebraically closed constant field containing the algebraic closure of $k(a,t,\text{other rows})$. This base change detects a subgroup of the generic group, and each other factor splits by étaleness. Put $s=a^{(P/Q)}v$ with the unique indicated inverse Frobenius powers. The first equation says $av=c s^Q$. These two linear forms are independent and $u=\alpha s+\beta s^Q$ with both coefficients nonzero by genericity. The second equation becomes
$$
c(t-t^P)s^Q+\delta u-c\delta^P u^Q=0.
$$
The three coefficients at degrees $1,Q,Q^2$ have valuations $1,0,P$. Thus a root has valuation $-P/(Q(Q-1))$ by the Newton polygon (the last edge has positive slope). Its reduced denominator is divisible by $p$ since $Q>P$. The splitting field has degree divisible by $p$, as the ramification index is a multiple of that denominator over this complete discretely valued field. Hence there is an element of order $p$ supported on this factor alone.

Such an element is a nonidentity unipotent in dimension two. Conjugate using the projection from §1, unchanged by adjoining other independent variables. The projection contains $\mathrm{SL}_2(Q)$, which can move the fixed line to the first axis. Conjugating by $\operatorname{diag}(b,b^{-1})$ and multiplying gives all translations because squares span $\mathbb F_Q$ additively (in odd characteristic use differences of squares). Thus the joint group contains a separate $\mathrm{SL}_2(Q)$ in **each** factor. In particular it acts transitively on the tuples of nonzero vectors.

## 3. From row coordinates to words

Write $d$ for the projective degree. It is at least $Q$. On a cycle of length $2m-2\ge4$ choose a noncritical point with nonzero letters, possible since the two parity lists of $w$ with equal products need not have equal sums, also for lists of length two. Insert a repeated $x$ vertex joined through a new $y$ variable by a two-edge backtrack carrying a prescribed common nonzero letter. There are $Q$ distinct nonzero choices for $y$ by the separable equation of degree $Q$. They remain distinct projectively and the two new critical contributions cancel. These étale points imply generic degree at least $Q$ (pass to the strict henselization of the word at that point and lift the distinct étale branches).

Call a pair unrelated when the two projective sheets differ. We prove that **all ordered unrelated lifted pairs form one orbit** over the generic word. Over the open row base with invertible adjacent matrices, §2 gives an irreducible cover on taking a nonzero vector at each step. The extra conditions on nonzero coordinates and letters are open. We must rule out a different dominant component above exceptional row data.

If adjacent signed rows are proportional, say $b=t a$, the kernel equations reduce to $av=c a^{(P)}v^{(Q)}$ and $(t-t^P)av=0$. Their dimension is at most one. For $t\notin\mathbb F_P$ a positive-dimensional solution requires $a$ and $a^{(P/Q)}$ proportional, equivalently $a'_i/a_i\in\mu_D$, and then $av=0$. For invertible matrices the dimension is zero.

Mark the $h$ proportional adjacencies. If $0<h<m$, this pattern is a forest and costs $h$ independent ratio equalities on the base of dimension $2m$. To compensate all $h$ by fibre dimensions each such edge would require either $t\in\mathbb F_P$ or a prescribed ratio in $\mu_D$, at least one further condition. So the total dimension is $<2m$. For $h=m$ all ratios are the same $\lambda$, costing $m-1$. If $\lambda\notin\mu_D$, a nonzero vector at every edge forces all $t\in\mathbb F_P$ and costs another $m-1$, giving total dimension $\le m+2<2m$. If $\lambda\in\mu_D$, the cost is already $m$. Any $t\in\mathbb F_P$ gives a further loss. Otherwise $u'=\lambda^{-1}u$ at each step, precisely a deck pair. Thus no unrelated pair dominating word space is lost. For $h=0$ any proper closed condition on the row base lowers dimension by finiteness.

Unrelated pairs exist since $d\ge Q$. Over a generic word their locus therefore comes from the one irreducible open above. The same proof shows that at every $x$ position an unrelated pair has ratio outside $\mu_D$. At each $y$ position the analogous statement follows as well. If $u'=\lambda^{-1}u$ with $\lambda\in\mu_D$, replace $a_i',a_{i+1}'$ by $\lambda^{-1}a_i',\lambda^{-1}a_{i+1}'$ in the second walk and $u'$ by $u$. Both differences $b_i=a_i-\lambda^{-1}a_i'$ and $b_{i+1}$ are then nonzero at generic row data and satisfy $b u=c b^P u^Q$. Their ratio lies in $\mathbb F_P^\times$, contradicting independence of the row data. Rotation transfers the assertion to C.

## 4. Independent lifted actions (odd characteristic, also characteristic two at length ten for $P\ge4$)

Use a joint splitting field for R and C. Its projections onto the individual groups are surjective. By [the single fold](single-fold.md) in odd characteristic or [the double point](single-fold-char2.md) in characteristic two there is an involution supported on R alone that exchanges two projective blocks and matches their lifts equivariantly. By §3 conjugates give such a swap sending **any given lift to any prescribed lift in another block**. Indeed conjugate a matched ordered pair to the desired pair. They still fix all C lifts.

Choose origins in the cyclic torsors. We get every plain transposition and every swap with opposite shifts $s,-s$. Products give arbitrary opposite shifts on any two blocks, hence all tuples of shifts summing to zero. Since $d\ge3$, a spare block absorbs any imbalance when mapping an ordered pair of lifts in different blocks to another. This proves transitivity on unrelated R pairs while fixing all C lifts. Reversing orientations gives joint transitivity on the product of the two unrelated-pair sets. This bypasses both the alternating-group classification argument and the Kummer descent of §§12.85–12.97.
