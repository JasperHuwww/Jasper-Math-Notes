# Exceptional ten-letter words by one boundary test

**Shorter alternative.** [Path differentials](path-differentials.md) gives the same dimension bound in every characteristic, with no case split at three and no boundary specialization. It also treats arbitrary even length.

[PROOF, local draft] For $P=p^i<Q=p^j$, $i\ge1$, $P\ge3$, in the notation of [single-fold.md](single-fold.md), the set of words with a positive-dimensional torus fibre has dimension at most five in either orientation. All torus fibres have dimension at most one. This includes characteristic two for $P\ge4$. The proof uses the place from §12.98 and removes both finite searches (scalar ranks and root orderings).

## 1. Normalization at a pole

Work over an algebraically closed field with all ten letters nonzero. Every vertex individually determines finitely many choices for its neighbours, so the dimension bound one is immediate and every vertex is nonconstant on a fibre curve. Pass to the original variables (a finite pullback), take a smooth projective model of such a curve and a zero of $x_0$. Write $\varepsilon=x_0$. The valuation rule in §3 of the single-fold note forces all $x$ to have valuation $v(\varepsilon)$ and all $y$ valuation $-P v(\varepsilon)/Q$. In the algebraic closure of the local field write
$$
x_u=\varepsilon X_u A_u,\quad y_v=\varepsilon^{-P/Q}Y_v B_v,\qquad
X_0=A_0=1,\quad A_u,B_v\equiv1\pmod{\mathfrak m}.
$$
The normalized leading coefficients solve $-cX_u^P Y_v^Q=\sigma_e$. In particular the parity products of letters agree. Set
$$
\lambda_e=X_uY_v/\sigma_e,\qquad
\delta_e=z_e/\sigma_e=\varepsilon^{1-P/Q}\lambda_e A_u B_v.
$$
Dimension bounds on $\lambda$ transfer to the word. Indeed the nine-dimensional normalized leading-coefficient torus maps finitely onto the torus of equal parity products via either $\sigma$ or $\lambda$. The exponent systems are respectively $(P,Q)$ and $(1-P,1-Q)$ on adjacent vertices. Fixing $X_0$ and following a spanning tree gives finite choices by nonzero powers. Write $\Delta e_j$ for even minus odd elementary symmetric functions of the two five-term lists.

## 2. Frobenius depth

In the function field $L$ of the **projective** image of the curve, $z_e=\sigma_e+T\psi_e$ with $\psi_e\in L^P$. Also $T\notin L^p$, since otherwise all generators $z_e,T$ would lie in $L^p$ and a function field of one variable over a perfect field has $[L:L^p]=p$. Thus $T$ has degree $P$ over $L^P$: a smaller degree would give $T^{P/p}\in L^P$, hence $T\in L^p$.

Put $h_e=\psi_e/\sigma_e$. The polynomial
$$
F(Z)=\prod_+(1+h_e Z)-\prod_-(1+h_e Z)
$$
over $L^P$ vanishes at $T$ by the equal parity products for $z$ and $\sigma$. Its constant and leading (degree five) coefficients vanish, the latter by the monomial formula for $\psi$. Hence $F/Z$ has degree at most three. For $P\ge4$ this gives $F=0$, so the parity multisets of $\delta_e=1+h_e T$ agree. Taking leading terms gives $\Delta e_1=\cdots=\Delta e_5=0$ on $\lambda$. This locus has dimension five by the finite root-to-coefficient map.

## 3. The only remaining case $P=p=3$

We have $\Delta e_5(\delta)=0$. With the derivation $\partial_T$ on $L$, $T\partial_T\delta_e=\delta_e-1$, whence
$$
T\partial_T\Delta e_j(\delta)=j\Delta e_j(\delta)-(6-j)\Delta e_{j-1}(\delta).
$$
This gives $\Delta e_4(\delta)=\Delta e_3(\delta)=0$. Taking leading terms gives the same three equalities on $\lambda$.

Label edges $2i=(x_i,y_i),\ 2i+1=(x_{i+1},y_i)$ cyclically. Set $\theta=\varepsilon^{(1-P/Q)/P}$, $\ell_e=\lambda_e^{1/P}$, $a_u=A_u-1$ and $\beta_v=B_v^{Q/P}-1$. Normalize the valuation by $v(\theta)=1$. Taking $P$-th roots of the letter equations gives
$$
(1+a_u)(1+\beta_v)
=1-\theta\ell_e(1+a_u^{1/P})(1+\beta_v^{1/Q}).
$$
Starting with $a_0=0$ and solving successively for the next unit on the left shows that all $a,\beta$ have order at least one. At first order $a_u+\beta_v=-\theta\ell_e+o(\theta)$, so
$\beta_i=-\theta\sum_{j\le2i}(-1)^j\ell_j+o(\theta)$.
The alternating sum of the left sides has order at least two by cancellation. On the right compare orders $1$ and $1+1/Q<1+1/P$. After raising the resulting equations to the powers $P$ and $PQ$ respectively we get
$$
\Delta e_1(\lambda)=0,\qquad
C(\lambda)=\sum_{i=0}^4(\lambda_{2i}-\lambda_{2i+1})^Q
\sum_{j\le 2i}(-1)^j\lambda_j=0.
$$
Only leading terms of positive valuation are used, so no convergence of an infinite fractional power series is needed.

## 4. A single specialization for all orderings

In **affine** ten-space let $V$ be defined by $\Delta e_j=0$ for $j=1,3,4,5$. The map to pairs of monic quintics with these ordered roots is finite onto the affine six-space of pairs differing by a multiple of $Z^3$. Every component of $V$ has dimension at least six by the four equations and at most six by finiteness. Its closed image therefore fills the whole six-space.

Specialize to the pair
$$
Z^5,\qquad Z^5-Z^3.
$$
All even roots are zero. The odd roots are $0,0,0,1,-1$ in any order. If the first nonzero odd root is $b$, its prefix is zero, while the second nonzero odd root is $-b$ and its prefix is $-b$. Thus $C=-b^{Q+1}=-1$ in **every** ordering. This affine boundary point is only a test of polynomial nonvanishing on each component, never an assertion of a torus solution there. Consequently $V\cap\{C=0\}$ has dimension at most five, also after restriction to the torus. This completes the proof.

## 5. Consequence for the joint trace

For four walks with the same ten letters, two of each orientation, a component over a proper word subvariety has dimension at most nine. Away from the exceptional loci all four fibre dimensions are zero. Over their union the bound is $5+4\cdot1=9$. Open unrelatedness conditions can only decrease this bound.
