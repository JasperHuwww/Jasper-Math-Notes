# How a large nonconstant-frequency block forces a small field

[PROOF, provisional] Consider the affine pieces of [polynomial slopes §1](polynomial-slopes.md), in the same notation. Assume only that the largest slope atom is $o(1)$. If the norm of the single-move average $W$ on nonconstant starting-point frequencies stays positive, a positive fraction of the letters have slopes in one coset of a growing field $F\subseteq K$ and on that fraction the largest conditional slope probability is $O(|F|^{-1/2})$. Passing to a subsequence is understood for positive lower bounds. Thus [polynomial slopes](polynomial-slopes.md) gives cubic exact-seven count in this branch, by rescaling the output and expanding the dimension over $F$.

## 1. The block matrix and its mass

Identify the frequency space of $V$ with its $K$-linear dual using a fixed nontrivial additive character $\chi$. Put $m_0\gg n$ for the number of selected distinct maps and $p_a$ for their slope probabilities. Fix a frequency pair $(R,T)\ne(0,0)$. A single move sends input index $z\in K^\times$ with frequencies $(R/z,zT)$ to output index $w=1/(az)$ with frequencies $(T/w,wR)$. Its phase is
$$
                          \chi\big((zT-wR)(b_s)\big).
$$
This also holds if just one frequency is zero. On the input use difference coordinates $(U/z,zV')$ and on the output $(U/w,wV')$. The move on the auxiliary coordinates is just the interchange, since the argument of the input function is $(V'/a,aU)$. Thus the block up to a fixed unitary is
$$
 A_{wz}=m_0^{-1}\sum_{s:a_s=1/(zw)}
                         \chi\big((zT-wR)(b_s)\big),\quad z,w\ne0.       \tag{1}
$$
The orbits partition both sides with a bijection between the orbit sets. Each row or column has absolute sum at most one. For each slope separately,
$$
             \sum_{zw=1/a}|A_{wz}|^2\le 2n p_a/m_0 .                   \tag{2}
$$
Indeed $zT-R/(az)$ takes each vector value at most twice, by any nonzero scalar component. Parseval on the distinct intercepts at slope $a$ proves (2). In particular the entire block has bounded squared Hilbert-Schmidt norm independently of the slope histogram.

## 2. A dense rectangle with one mass scale

Take a block of norm at least $\delta>0$ and unit input and output vectors. In the absolute pairing discard zero components and pairs whose two component sizes differ by more than a factor $C$. Their cost is at most $2/C$ by the row and column sums, using the square of the larger component. Choose $C$ large in terms of $\delta$. Split both component lists into intervals $(2^{-l-1},2^{-l}]$. Only boundedly many relative indices remain. For each relative index the sum over levels of the products of the two restricted vector norms is at most one. Hence some pair of level sets $Z,W'$ has
$$
      \sum_{z\in Z,w\in W'} |A_{wz}|\gg\sqrt{|Z||W'|}.
$$
The smaller size bounds the sum, so both sizes are comparable to a common $k$, and the sum is $\gg k$. Necessarily $k\to\infty$ by $\max p_a=o(1)$.

Discard slopes $p_a<c/k$ at cost $O(ck)$ and $p_a>C'/k$ at cost $O(k/\sqrt{C'})$, the latter by (2), Cauchy and at most $O(k)$ entries of each slope. With fixed $c$ small and $C'$ large, there remain $\gg k^2$ pairs satisfying
$$
             c/k\le p_a\le C'/k,\qquad |A_{wz}|\gg 1/k .              \tag{3}
$$
Indeed one can first discard entries below a small fixed multiple of $1/k$. There are $O(k)$ products $zw$ on this graph. The three-step path argument of [field growth §3](field-growth.md) gives a subset $Z_1$ of size $\gg k$ with $|Z_1/Z_1|=O(k)$, all of whose vertices have degree $\gg k$ in (3). Use inverses on the left of the graph and its initial low-degree deletion. All constants here and below may depend on the norm and density lower bounds.

## 3. One slope gives many additive relations

Fix a slope $a$ incident to $\gg k$ of these vertices, possible by the degree bound and the $O(k)$ products. Let $D\subset Z_1$ be these vertices and write
$$
                      u(z)=zT-R/(az),\qquad z\in D .
$$
For each such $z$ the average of $\chi(u(z)(b_s))$ on the slope has modulus bounded below. Align those averages by phases $\xi_z$. Since the slope contains $\gg n/k$ distinct intercepts, the normalized fourth moment over all $b\in V$ of
$$
                         \sum_{z\in D}\xi_z\chi(u(z)(b))
$$
is $\gg k^3$ by Jensen on the intercepts. Orthogonality therefore gives $\gg k^3$ ordered additive quadruples among these frequencies. Passing to the set of values costs at most $2^4$ by (2)'s fibre argument. The popular-difference and three-step selection of [field growth §3](field-growth.md), with constant losses and no dyadic split, now gives $Z_2\subset D$ of size $\gg k$ with
$$
       U=u(Z_2),\qquad |U-U|\ll k,\qquad |U|\gg k .                  \tag{4}
$$
The ambient group size need not be polynomial in $k$ for this set argument. We may choose $u$ injective on the subset by taking representatives.

## 4. A trace from multiplicative progressions

We use the same triangle removal input as elsewhere in the notes. There are $\gg k^2$ pairs $(x,t)$ with $x,tx,x/t\in Z_2$. Here are details for the possible sign ambiguity. Retain one point per antipodal pair in $Z_2$ to obtain $A_0$. All its fixed-order products and quotients have size $O(k)$ by multiplicative small growth from $Z_1$. On three parts of variables $b,c,d$ put edges for
$$
      bc^2\in A_0,\qquad d/c^2\in A_0,\qquad bd\in\{x^2:x\in A_0\}.
$$
Take $c\in A_0$, $b\in A_0/A_0^2$, $d\in A_0 A_0^2$, using pointwise squares in these domain expressions. For each $x,c\in A_0$, $b=x/c^2,d=xc^2$ give a triangle. Any first or second edge recovers both parameters, and a third edge admits at most two choices because $bd=x^2$ determines $x$. Thus there are $\gg k^2$ edge-disjoint triangles. Removal gives $\gg k^3$ triangles on these parts. They supply the progressions with $x^2=bd$, $tx=bc^2$, $x/t=d/c^2$, with multiplicity at most $|A_0|$ by fixing $c$.

Consequently $\gg k$ distinct $t$ each give $\gg k$ such triples, since the number of ratios is $O(k)$. On them
$$
                  u(tx)+u(x/t)=(t+1/t)u(x).
$$
For every nonzero scalar $h=t+1/t$ so obtained, $hU$ has intersection of size $\gg k$ with $U+U$ by injectivity. Thus $|U+hU|=O(k)$ by the difference triangle inequality and (4). There are $\gg k$ such scalars since a trace has at most two preimages.

## 5. The field size is comparable to the frequency scale

Let $S$ be the set of traces just obtained, adjoining zero and one. For every scalar obtained from $S$ in any fixed number of field operations we have $|U+hU|\ll k$ by [field growth §2](field-growth.md) with constant losses. There can be only $O(k)$ such scalars at each fixed depth. Indeed each produces $\gg k^3$ additive collisions and all but $O(k^2)$ of those have unequal second inputs. At most $O(k^4)$ such tuples exist and each determines the scalar, even for vector inputs. It follows that
$$
                    F_0=(S-S)/(S-S)
$$
with nonzero denominators is a subfield of order $\asymp k$. Otherwise a further operation gives $h\notin F_0$, and $S+hS$ has $|S|^2$ elements of bounded depth, impossible.

All the selected ratios $t$ with traces in $F_0$ belong to a common field $F$ of order between $|F_0|$ and $|F_0|^2$ contained in $K$, since the equation for $t$ has degree two over $F_0$. Among the $\gg k^2$ selected progression pairs, fix $x$ with $\gg k$ partners. This yields $\gg k$ vertices of $Z_1$ in the single coset $x F^\times$. Each has degree $\gg k$ in (3). Hence some $w$ has $\gg k$ neighbours among them. Their slopes $1/(zw)$ are distinct and in one coset of $F^\times$. By (3) they carry positive mass, each with probability $O(1/k)=O(|F|^{-1/2})$. This completes the proof.

Using the small field only at this final step is important. A proof that treats $K$ as having order polynomial in $k$ from the outset would not cover sparse slope supports.
