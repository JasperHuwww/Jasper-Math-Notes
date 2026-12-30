# Arbitrary bounded factors and a multiplier on the other axis

[PROOF, provisional hand proof for independent audit] We remove the connectivity hypothesis in [product probes](product-probes.md) and [fibre degree](fibre-degree.md) for the application below. A useful point is that the active skew relation itself forces cut cancellation, even after multiplication by an arbitrary bounded invariant of the full matching moves. We then allow an arbitrary scalar multiplier on the degree-restricted side. [Product phases](product-phases.md) uses both improvements.

## 1. Cutting an arbitrary skew matrix

For this section no product structure is required. In a full Latin table with parts $X,Y,Z$ let $P_x:Y\to Z$ be its matching at $x$. Suppose the three marked pair indicators $F(x,y),G(x,z),H(y,z)$ all tend to $1/2$ in cut norm. These are projections of the same mark. Suppose $|d(y,z)|\le 1$ and
$$
 \mathbb E F(x,y)F(x,i)|d(y,P_x i)+d(i,P_x y)|=o(1).             \tag{1}
$$
Then $\|d\|_\square=o(1)$. It suffices to prove this for a real matrix.

Put $D=dd^*d$ in probability units. At a marked pair at $x,y$ write $z=P_x y$ and consider
$$
    D_x(y,z)=4\mathbb E_{i,j}F(x,i)G(x,j)d(y,j)d(i,j)d(i,z)
       \qquad(i\in Y,\ j\in Z).
$$
We have $\mathbb E_{x,y} F(x,y)|D_x(y,P_xy)|=o(1)$. Indeed write $j=P_x l$. The three factors use the ordered pairs $(y,l),(i,l),(i,y)$ at $x$. Apply (1) at each and exchange $i,l$. The three minus signs negate the original average with an error bounded in the weighted absolute mean by twelve times (1).

Also
$$
        \mathbb E_{x,y}|D_x(y,P_xy)-D(y,P_xy)|=o(1).              \tag{2}
$$
Test by any bounded sign of $x,y$. To remove $2G(x,j)$ fix $y,i$. All other factors separate on $x$ and $j$, including $d(i,P_xy)$ on $x$. Then to remove $2F(x,i)$ change variables from $x,y$ to $x,z$ and fix $z,j$. Now $y=P_x^{-1}z$ and all other factors separate on $x$ and $i$. The cuts apply directly. This proves (2) along the actual diagonal.

Changing $x,y$ to $y,z$ gives $\mathbb E H|D|=o(1)$. Since $|D|\le1$ and $D$ is an average of bounded separated products, the same is true of $D^2$. The cut of $H-1/2$ gives $\mathbb E D^2=o(1)$. This is the sum of the sixth powers of the singular values of $d$, so its operator norm tends to zero, as required.

In particular for the marked sign $a=2H-1$ satisfying (1), any $L^2$-unit test $D_0$ invariant under **every** $U_x(y,z)=(P_x^{-1}z,P_x y)$ satisfies
$$
 \sup_{|\alpha|,|\beta|\le1}
       |\mathbb E a(y,z) D_0(y,z)\alpha(y)\beta(z)|=o(1).         \tag{3}
$$
Truncate $D_0$ at any fixed large height, preserving invariance, and apply (1)–(2) to $a$ times the truncated invariant, rescaled. The discarded part costs at most the reciprocal height. This uses all three cuts. The constants are uniform along every sequence with the stated errors tending to zero.

## 2. Arbitrary joint groups

In a full direct product of Latin tables of orders bounded by $b$ assume the three cuts and (1) for $a$. We claim [product probes (3)](product-probes.md) for **all joint groups**, without the connectivity requirement. Recall that $K_i=\mathbb E_{x_i}U_{x_i}$ acts by pullback. Split the doubly centred local space into the invariant subspace for all the moves and its orthogonal complement. Both are preserved by every move. On the complement the norm of $K_i$ is at most a common $\rho_b<1$. Indeed the graph has a loop at every state and equality in the averaging contraction forces constancy across each move. There are finitely many local tables.

Split a test with $k$ groups into at most $2^k$ tensors, specifying invariant or complementary at each group, retaining arbitrary coefficients. In [product probes §§3–5](product-probes.md) iterate on the complementary groups alone. The invariant groups pass through each substitution unchanged, including when a coefficient couples both types. The fully centred calculation (4) there freezes their coordinates just as for other disjoint groups. If there is a complementary group, (5) there still holds. In (7) there all groups are evaluated at the terminal pair, so Cauchy with $T^m1$ suffices without the factor four. Split off heavy positions only on complementary groups. Induct on the number of these groups, with (3) above as the base case. This proves the claim without any restriction on the number of invariant positions per factor list.

An additional multiplier which is a fixed tensor of single $Y$ groups of unit norm, multiplied **as a separate factor** on disjoint positions, is allowed. Truncate it at height $R$ and absorb into $\alpha$. The loss is at most $1/R$ by independence from the joint groups. This observation does not require the extension of (3) to arbitrary tensors whose coefficients entangle singles with invariant groups.

## 3. Weighted conditional degree

Let $\Pi_{\le k}$ act on $Y$ by retaining at most $k$ nonconstant coordinates. Under the hypotheses of §2, for every fixed $k$,
$$
  \boxed{\quad \sup_{|\lambda|\le1}\ 
     \mathbb E_{w\in Z}
       \big\|\Pi_{\le k}\big(\lambda(\cdot)a(\cdot,w)\big)\big\|_2^2
       =o(1).\quad}                                                \tag{4}
$$
The variable of $\lambda$ is the **whole** vector in $Y$. The estimate holds also with the axes exchanged. Neither the projection choices nor the weights have to be fixed in advance of the marks.

We give the changes to [fibre degree §§1–4](fibre-degree.md). In the initial pairing include $\lambda(y)$. The degree-zero assertion now follows by testing the cut against $\lambda$ and a truncated function of $w$. In the residual term after the flip, $\lambda(P_x^{-1}z)$ is simply part of the bounded test on $x,z$. This remains the case after the freezing of earlier $z$ groups. The matricization estimate there is unchanged.

At every extraction (7) there keep the direction unsplit. For the identity rotation it is a separate tensor on single $Y$ groups. For the other rotation, the local basis function is
$$
                        h(P_{x_i(w_i,(y_0)_i)} y_i).
$$
It is centred in $y_i$ by permutation and also in $w_i$ at each $y_i$, since varying $w_i$ runs through all pivot letters, and their images of $y_i$ are uniform. It therefore uses **only** joint components. In particular at the terminal step the product of the extracted directions consists of one tensor on the joint groups times one tensor on disjoint single groups. The remaining scalar is a bounded function of $w$, and $\lambda(y)$ is bounded. Section 2 applies exactly. This closes the induction and proves (4). Complex weights and coefficient functions are allowed by splitting real and imaginary parts.

For use below, the dual formulation of (4) is that
$$
 \mathbb E_{y,w}a(y,w)\lambda(y)D_w(y)=o(1)                        \tag{5}
$$
uniformly when $D_w$ has degree at most $k$ in $y$ and $\mathbb E_w\|D_w\|_2^2\le1$. Independent changes of letters in each coordinate of $y$ preserve this degree bound. In particular one may freeze parameters first, choose a separate bounded $\lambda$ for each parameter, and integrate the resulting bounds.
