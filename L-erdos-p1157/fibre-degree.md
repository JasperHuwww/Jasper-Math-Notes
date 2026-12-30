# Fixed coordinate degree on one axis of a Latin product

[PROOF, provisional hand proof for independent audit] We continue [product probes](product-probes.md) with the same marked product, pivot $X$, pair $Y,Z$, signs and connectivity hypothesis (2). The number of factors has no upper bound. The aim is to bound the part of the mark which has low degree on just $Y$ when the **entire** $Z$ is given.

## 1. Statement

On $Y=\prod_iY_i$ write $\Pi_{\le k}$ for the orthogonal projection onto functions of coordinate degree at most $k$. In the tensor product of constants and local mean-zero spaces, keep the summands using at most $k$ mean-zero spaces. For each fixed $k$ we have
$$
          \boxed{\quad\mathbb E_w
                \|\Pi_{\le k}a(\cdot,w)\|_2^2=o(1).\quad}           \tag{1}
$$
This also holds exchanging $Y,Z$. Projecting in (1) can use a different coefficient tensor at every $w\in Z$. The condition on the $K_i$ is imposed at the one transverse axis $X$.

Test against a real $D(y,w)$ with $L^2$ norm at most one, of degree at most $k$ in $y$. For $k=0$ the assertion follows from the cut of $a$, by truncation. For a fixed positive degree, colour the coordinates independently uniformly with that many colours. A support of that degree is separated into singleton colours with probability $k!/k^k$ when the degree is $k$. By linearity and the norm bound for the retained tensor it suffices to treat the following case, relabelling the degree as $k$. The positions are split into disjoint groups $I_1,\ldots,I_k$. Write
$$
     \mathcal H_j^Y=\bigoplus_{i\in I_j} L^2_0(Y_i),\qquad
                  V(w)\in\bigotimes_{j=1}^k\mathcal H_j^Y ,
$$
so $D(y,w)=V(w)(y)$. Its mean squared norm over $w$ is at most one. Truncate to $\|V(w)\|\le B$ by setting the larger vectors to zero. This costs at most $1/B$ in the pairing with $a$. Work first at fixed $B$.

By (1) of product probes and the change of variables under $U_x$, the pairing with $a$ is, up to $o(1)$,
$$
             -4\mathbb E_{x,y,z} F(x,y)G(x,z)a(y,z)
                               D(P_x^{-1}z,P_x y).                 \tag{2}
$$
The proof of (1) will separate out tensors whose contribution here is small against **all** three pair tests, then apply product probes to the other tensors in the **original** pairing. The flip (2) is needed only for the residual.

## 2. A test of matricizations

Write $\mathcal H_j^Z$ with $Z$ in place of $Y$. Let $R_x$ be composition with $P_x^{-1}$ from the $Y$ spaces to the $Z$ spaces. It acts by separate orthogonal maps on the individual positions. Use the same notation on a group or a tensor product and specify a subset of the groups by a superscript when needed. Write
$$
                     V_{xy}= R_x V(P_x y).
$$
For each nonempty subset $S\subseteq [k]$ let $V(w)_{[S]}$ denote the matrix whose row space uses the groups in $S$ and whose columns use the other groups, in orthonormal coordinates. Thus the product with its transpose is a positive operator on the tensor product over $S$. Use the following family of orthogonal maps on the row space:
* the identity,
* for each fixed $y_0\in Y$, $R_{x(w,y_0)}^S$ with $P_{x(w,y_0)} y_0=w$.

They are denoted by $L(w)$, with the same choice of family member at all $w$. Suppose that for some $0<\eta<1$ all these tests satisfy
$$
  \left\|\mathbb E_w L(w)V(w)_{[S]}V(w)_{[S]}^\top L(w)^\top
             \right\|_{\rm op}\le\eta .                            \tag{3}
$$
Then for any three real functions bounded by one,
$$
     \left|\mathbb E_{x,y,z} b(x,y)c(x,z)e(y,z)V_{xy}(z)\right|
                    \le C_{b_0,k,B}\eta^{1/4},                     \tag{4}
$$
where $b_0$ denotes the bound on factor orders, to avoid a clash with the pair test.

Here is the proof. Apply Cauchy twice, first fixing $y,z$ to remove $e$ and then fixing $x_1,x_2,z$ to remove the two factors $c$. The fourth power is bounded by
$$
     \mathbb E_{x_1,x_2,y_1,y_2}
                   \left|\mathbb E_z\prod_{p,q=1}^2 V_{x_p y_q}(z)\right|. \tag{5}
$$
The $b$ factors have simply been dropped after taking the inner absolute value. Abbreviate these four tensors as $V_1,\ldots,V_4$, indexed by the four corners.

For **each group** the fourth moment of evaluating four vectors in $\mathcal H_j^Z$ is the sum of the three products of pairwise inner products and a remainder supported on all four positions being the same coordinate $i\in I_j$. Indeed in the expansion a singleton position has mean zero, and two different pairs integrate independently. At a single $i$ subtract the three pair products from the actual fourth moment. As a matrix from two local spaces to two local spaces this remainder has operator norm bounded by a constant depending only on $b_0$, in any of the three ways of making the split. This follows by the bounded dimensions and bounded orthonormal basis entries. On the whole group it is block diagonal, zero unless the two inputs lie at the same coordinate. Consequently its norm stays bounded independently of the size of the group.

Expand the inner expectation in (5) with these four choices independently at the groups. First consider a term using at least one pair product. Choose one occurring pairing, say $(1,2),(3,4)$ after renaming, and let $S$ comprise **all** groups using that pairing. The internal contraction of $V_1,V_2$ over these common indices has matrix $V_{1,[S]}^\top V_{2,[S]}$ and similarly for $3,4$. The whole term is bounded by
$$
       C_{b_0,k}
         \| V_{1,[S]}^\top V_{2,[S]}\|_{\rm HS}
         \| V_{3,[S]}^\top V_{4,[S]}\|_{\rm HS}.                  \tag{6}
$$
In fact every remaining pairing connects across the split and is a permutation matrix between the two remaining double spaces. The remaining fourth moment remainders are bounded operators between those spaces. Tensor these maps and use Cauchy. Choosing just one of the groups of the given pairing in $S$ would leave another internal trace, without this bound.

For each of the two pairs in (6) the expected **square** of its norm is at most $B^2\eta$. With a common $x$ condition on $x$. Then the two tensors are independent, and their mean row covariance is an orthogonal conjugate of (3) for the identity choice, since $P_xy$ is uniform. With a common $y$ condition on $y$. Again they are independent, and the covariance is (3) with $y_0=y$ by Latin uniqueness. The rotations on the column spaces disappear when forming the covariance. With opposite corners the tensors are independent and the covariance is an average of the ones for fixed $x$. In each case use
$$
 \mathbb E\|V_{1,[S]}^\top V_{2,[S]}\|_{\rm HS}^2
             =\operatorname{tr}(\Sigma^2)
             \le\|\Sigma\|_{\rm op}\operatorname{tr}\Sigma
$$
under the indicated conditioning. No independence between the two pairs is used. Cauchy thus bounds the expectation of (6) by $O_{b_0,k,B}(\eta)$.

For the term with only remainders, group opposite corners into each of the two pairs. On one fixed group $j$ each pair must project onto the subspace with the two coordinate positions equal. For an independent pair the squared norm after this projection has expectation $\sum_{i\in I_j} e_i^2$, where $e_i$ is the expected squared norm of the component of a single tensor using $i$. We have $\sum e_i\le B^2$ and $\max e_i\le b_0\eta$ by taking the trace on that local space in (3) with $S=\{j\}$. This works before or after rotation since no positions are mixed. Apply the bounded operator estimate and Cauchy again. This bounds (5) by $O_{b_0,k,B}(\eta)$, proving (4).

## 3. Decomposing the coefficient tensors

When (3) fails, choose the witnessing set of groups, rotation and a unit vector $q$ with quadratic form greater than $\eta$. At each $w$ project the row indices of $V(w)_{[S]}$ onto $L(w)^\top q$. Subtract this projection from $V$, keeping the orthogonal residual. The extracted tensor has the form
$$
                 (L(w)^\top q)\otimes V'(w)                      \tag{7}
$$
where $V'$ is on the other groups, with pointwise norm at most $B$. Each subtraction decreases the mean squared residual norm by more than $\eta$ and does not increase its pointwise norm. Thus there are at most $B^2/\eta$ such extractions. The terminal residual satisfies (4), which bounds its pairing through (2).

The extracted direction $L(w)^\top q$ is a fixed tensor in the following direct sums of spaces of functions on the original pair $(y,w)$. In the identity case it uses $L^2_0(Y_i)$ at the chosen positions. For the other choices, a local function $h\in L^2_0(Z_i)$ becomes
$$
                 h\big(P_{x_i(w_i,(y_0)_i)} y_i\big).
$$
This is a fixed function of $(y_i,w_i)$, with mean zero in $y_i$ for each $w_i$. The dependence only on $w_i$ at that position follows from the coordinatewise Latin operation. It is an isometry on this local space and its image lies in $L_0^2(Y_i)\oplus\mathcal J_i$. Different positions stay orthogonal. Split (7)'s first factor according to whether each group uses the single or the joint space. There are at most $2^{|S|}$ resulting fixed tensors, each of norm at most one. A fixed tensor can still have unbounded ordinary matrix rank. No decomposition into a bounded number of pure vectors within such a tensor is used.

For precision about iteration, prove by induction on the number of groups left in $V$ that the original pairing tends to zero even with an additional multiplier $D_0(y,w)$ which is a fixed tensor of the indicated single and joint types on disjoint, previously used groups, with norm at most one. Here fixed means independent of the sampled pair, allowing the coefficient arrays and the positions to change with the host. The residual estimate (4) has to be justified with this multiplier present. We give that justification next.

## 4. A residual in the presence of earlier directions

Let $U$ be the set of indices in the already used groups. Given $w$, $D_0(y,w)$ has norm in $y$ depending in general on $w_U$. For the multiplier application one can and will keep each previously extracted tensor **unsplit** as $L(w)^\top q$ until all extractions finish. These tensors have norm one in the $y$ variables at every $w$. However they can be functions of all the $y$ variables on their own groups. The following argument handles this dependence directly.

More generally take the split $D_0$ in §3. Since the remaining groups are disjoint from $U$, at fixed $w$ the squared $y$ norm of the product with the residual is bounded by $B^2$ times that of $D_0$. Thus the full norm is at most $B$. Transfer the **product** by (2). In the new variables truncate $D_0(P_x^{-1}z,P_x y)$ at height $R$. In absolute expectation before multiplying by the factor four, the loss is at most $B/R$. Indeed condition on $x,y$ and integrate in the remaining $z$ groups to bound the absolute residual mean by $B$. The multiplier uses no such $z$ group. Its unconditional second moment is at most one by the uniform pair law. After truncation freeze the unused $z$ groups, including $z_U$. The multiplier is now just a bounded test on $x,y$ and can be absorbed in $b$ in (4). The other two functions remain tests on $x,z$ and $y,z$ for the remaining $z$ groups. The covariance tests (3) still average the **full** $x,y$ variables. Hence the residual costs at most
$$
                   4B/R+4R C_{b_0,k,B}\eta^{1/4}+o(1).            \tag{8}
$$

With no group left in $V$, its value is a bounded function of $w$ alone, so [product probes (3)](product-probes.md) applies with that function as one multiplier. Otherwise do §3 at fixed $\eta$. Every extracted direction, after splitting, joins $D_0$ on disjoint groups, and the original pairing with the extracted term vanishes by the induction with fewer groups remaining. The count of terms is bounded once $\eta,B,k$ are fixed. Apply (8) to the residual. Let $\eta$ decrease to zero, then let $R$ tend to infinity. This completes the induction. Finally let $B$ tend to infinity and restore all support sizes to obtain (1) by duality.

The limit in (1) is uniform for each fixed degree. There is no assertion here about a growing cutoff. The one-coordinate matrix assumption enters through product probes on the extracted directions, not through the moment calculation (5).

## 5. Checks and subsequent extension

[DATA] [Local tensor checker](code/check_codex_fibre_degree.py), seed 620483. The script checks 92 small cube patterns, 556 sets of separate centring sums, 18,700 local basis rotations, 116,028 path evaluations after removing the initial weight, 12,800 rotated fourth moments and 300 contractions with their norm inequalities. This does not certify the dimension-free estimates or the limits.

[Skew products](skew-products.md) removes connectivity and allows a bounded scalar weight on the degree-restricted side. In particular the rotated functions in §3 are centred in both arguments, so no direction with entangled single and joint groups is needed.
