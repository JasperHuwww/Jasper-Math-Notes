# A negative obstruction orthogonal to all compatible circle colours

**Update.** [Coloured stars](coloured-stars.md) gives a conditional law on larger matching stars and simultaneous residual witnesses in several tensor powers.

[PROOF, local draft] This is a necessary condition on a hypothetical dense free sequence. The resulting inverse criterion is **conditional**. It works directly with partial Latin squares. In particular it allows infinitely many limiting colours, no uniformity of their value distributions, and asymptotically vanishing errors in their identities. It extends the idea of [closed masks](closed-mask-inverse.md) and [negative energy](negative-energy.md).

## 1. Statement

Use parts of size $n$, pad if necessary, and let $F(a,c)$ indicate that the row-column pair occurs. The two matched cells $(b,c,s),(a,d,s)$ must be edges. Number the four positions
$$
1=(a,c),\quad 2=(b,c),\quad 3=(a,d),\quad 4=(b,d).
$$
Use the subprobability box measure $\nu_n$ giving weight $n^{-3}$ to each such ordered choice. Each cell marginal is dominated by the uniform measure $\mu_n$ on all $n^2$ positions. Put
$$
B_G(Z,Z)=\int Z_1 G_2 G_3 Z_4\,d\nu_n.
$$
This notation includes the normalization. For a circle colour $q$ of **all cells** write $d$ for circle distance on $\mathbb T=\mathbb R/\mathbb Z$ and define
$$
\Delta_L(q)=\int\left(\left|d(q_1,q_2)-d(q_4,q_2)\right|-L d(q_2,q_3)\right)_+\,d\nu_n .
$$
Call a sequence of colours compatible if $\Delta_L(q)=o(1)$ for some fixed finite $L\ge1$. Examples are

* any bounded partition into closed masks, by injecting its classes into a fixed finite set on the circle, using the minimum separation,
* $q_1+q_4=q_2+q_3+o(1)$ in mean distance, by reflection about $q_2$,
* $q_4-q_1=k(q_2-q_3)+o(1)$ for a fixed integer $k$, including arbitrary invariants of the diagonal move.

Compatibility is always tested on the **original** matched pairs, not only on a subcollection chosen after seeing the residual.

**Theorem.** Suppose $\int F\,d\mu_n\ge\kappa>0$ and $\int F_1F_4\,d\nu_n=o(1)$. On a subsequence there are $0\le P_n,w_n\le1$, masks $0\le G_n\le F$, and $\xi>0$ such that
$$
Z_n=w_n(F-P_n),\qquad B_{G_n}(Z_n,Z_n)\le-\xi. \tag{1}
$$
Both $F-P_n$ and $Z_n$ are orthogonal to every bounded collection of compatible colours, even on arbitrary rectangles. Precisely, for either residual $R_n$, fixed $k,L$, and continuous $\psi$ on $\mathbb T^k$,
$$
\lim_{\eta\downarrow0}\limsup_n
\sup_{\substack{\Delta_L(q_j)\le\eta\ (1\le j\le k)\\ U,V}}
\left|\int 1_U(a)1_V(c) R_n(a,c)\psi(q_1(a,c),\ldots,q_k(a,c))\,d\mu_n\right|=0 . \tag{2}
$$
Here $q_j$ in (2) indexes colours, not corners. In particular both cut norms are $o(n^2)$. The predictor $P_n$ can be taken from a slowly increasing sequence of continuous finite-coordinate models in compatible colours and row and column bits. The weight $w_n$ can use a fixed finite list. These assertions can be obtained separately for all six orientations on a common subsequence.

Thus a one-sided inverse theorem forcing failure of (2) from the negative correlation (1) would suffice. The proof does **not** give that inverse theorem. It does show that a model using only such colours cannot itself be a dense free example, even with arbitrarily many successive refinements.

## 2. A separable limit with two maximality properties

Use compact countable products $X,Y$ of bits for rows and columns, and $K=\mathbb T^{\mathbb N}$ for cell colours. The maps from finite arrays will be denoted $x(a),y(c),t(a,c)$, with unused coordinates filled by constants. Work by successive subsequences, retaining the laws of every previously chosen finite family. All added colour sequences must be compatible along the current subsequence. A finite stage records a weak limit under $\mu_n$ of the coordinates so far together with the bit $F$. Existence of these weak limits follows from compact metrizability.

At every stage take a finite extension and subsequence making the limiting squared $L^2$ norm of the conditional expectation of $F$ on the recorded row, column and colour information within $1/j$ of its supremum over **all** finite extensions and further subsequences at this stage $j$. Allow arbitrary new row and column bits. Previous limiting laws are unchanged, so the energies only increase. Intersperse the following additional steps. For each member $H(t,F)$ of a countable dense list of continuous cylinder tests on the recorded colour coordinates and the bit, maximize in the same manner the energy of its conditional expectation on the **row and column bits alone**, by extending the vertex bits. Revisit each such test infinitely often with errors tending to zero. This uses a diagonal schedule over the finite lists already present. The $F$ steps also continue infinitely often.

Take a diagonal subsequence realizing all recorded finite laws and compatibility bounds, then pass to a weak limit $\nu$ of the four-cell records under $\nu_n$. Write $\mu$ for the limiting single-cell probability, with variables $(x,y,t,F)$, and
$$
p(x,y,t)=\mathbb E_\mu[F\mid x,y,t].
$$
The $(x,y)$ marginal is a product $\alpha\times\beta$. All four box marginals are dominated by $\mu$. Every finite extension of the **final** array along any further subsequence by additional compatible colours and vertex bits has
$$
\mathbb E[F\mid x,y,t,\text{new data}]=p .
\tag{3}
$$
Indeed, project first onto finitely many old coordinates and the new data. At each sufficiently late maximizing step the projection energy is bounded by the supremum at that step, since all coordinates in this finite projection can be adjoined on a further subsequence. These suprema tend to $\|p\|_2^2$ by increasing projections and the vanishing optimization errors. Take increasing finite projections and use equality of energies. The same argument for $H$ gives
$$
\mathbb E[H\mid x,y,\text{new vertex bits}]=\mathbb E_\mu[H\mid x,y] .
\tag{4}
$$
Here and below joint extensions are considered after extracting convergent joint laws. Constant dummy coordinates can be appended if the lists are finite.

Approximate $p$ in $L^1(\mu)$ by continuous cylinder functions $p_j(x,y,t)$ in $[0,1]$. Choose $P_n=p_{j(n)}$ with $j(n)$ tending to infinity so slowly that for every fixed $i$
$$
\limsup_n\|P_n-p_i\|_{L^1(\mu_n)}\le \|p-p_i\|_{L^1(\mu)} .
$$
This follows by diagonalizing the finite lists of pairwise distances. In every joint extension $P_n$ then represents $p$ in the limit. Formula (3) implies (2) for $F-P_n$, also after multiplication by any fixed continuous cylinder weight in the old data. Otherwise take a further subsequence with the defects tending to zero and add the offending colours and rectangle bits. A nonzero limit contradicts (3).

## 3. Crossing the two sampled cells

Let $\lambda_{xy}$ be the conditional law of $(t,F,p)$ under $\mu$ given $x,y$. Under $\nu$ condition on the **two entire antidiagonal records** at 2 and 3. Write them as $(x',y',t_2,1)$ and $(x,y,t_3,1)$ respectively. The two diagonal records $(t_i,F_i,p_i)$ have conditional marginal laws
$$
\lambda_{xy'}\quad\text{at 1},\qquad \lambda_{x'y}\quad\text{at 4}. \tag{5}
$$
No conditional independence of these two diagonals is asserted.

To verify (5), take a continuous cylinder test $H(t,F)$ and approximate $h=\mathbb E_\mu[H\mid x,y]$ in $L^1$ by continuous vertex cylinder functions $h_j$. By (4) the limsup normalized cut norm of $H-h_j$ on the finite arrays is at most $\|h-h_j\|_1$. Otherwise add the two bits of a witnessing rectangle to (4). For fixed $s$, a product of two bounded antidiagonal tests, one at each edge, is a product of a function of $a$ and a function of $c$ when testing cell 1, with absent edges assigned zero. This is exactly the matching property. The cut estimate, with an absolute constant for signed tests, bounds the integral against this product after summing over $s$. Pass to the limit then let $j$ grow, using domination of the marginal. Products determine the law of the two antidiagonal records. Density and conditioning give (5) for $(t,F)$, and $p$ is a measurable function of the full single-cell record. The other diagonal is symmetric.

For every recorded colour coordinate $\ell$ there is a fixed $L_\ell$ such that almost surely
$$
\left|d(t_{1,\ell},t_{2,\ell})-d(t_{4,\ell},t_{2,\ell})\right|
\le L_\ell d(t_{2,\ell},t_{3,\ell}). \tag{6}
$$
This follows by continuity from the defect. Also $F_1F_4=0$ almost surely.

The law of the two matched records is a mixture $\int \eta\otimes\eta\,d\tau(\eta)$ of squares of subprobabilities. Indeed for each symbol use mass $1/n$ per edge on that matching and take a weak limit of the empirical laws of these measures, recording the edge data. Each $\eta$ has vertex marginals dominated by $\alpha,\beta$, and $\int\eta\,d\tau=F\mu$ on the single-cell records. These facts pass to the limit by continuity of integration of continuous tests.

## 4. A localization lemma for the crossed vertex information

Suppose an edge event $H$ has mass $h=\int\eta(H)\,d\tau>0$ and implies $(x,y)\in A$ for a measurable vertex-pair event $A$. For any $\epsilon>0$ one may shrink $H$ to a single edge event $G$ of positive mass so that, given both matched edges in $G$, the two crossed vertex pairs belong to $A$ except with conditional probability at most $\epsilon$.

Here is a proof that avoids any absolute continuity assumption on individual matchings. Set $e=\min(1,\epsilon)h/32$. Take a finite row partition into $X_i$ so that the conditional expectation $a_i(y)$ of $1_A$ given the part and the whole column coordinate has $L^1$ error less than $eh/4$. This is possible by increasing finite row bit partitions. Retain the edges of $H$ with $a_i(y)\ge 1-e$. Fewer than $h/4$ are lost by domination. For some part of measure $r>0$ the retained event $G$ there has mass $g\ge hr/2$. Write $\lambda=\eta(G)$. The paired mass $b=\int\lambda^2\,d\tau\ge g^2$ is positive. For fixed $\eta$ and a retained column the other row falls in the part but outside $A$ with unnormalized mass at most $er$ by marginal domination. Either failure therefore costs at most $2er g\le(4e/h)b$ in total. This proves the lemma with room.

## 5. Finding a common small cylinder without a dimensional loss

Fix the conditional probability $\sigma_{xy}$ of $t$ under $\lambda_{xy}$. For $\mu$-almost every marked record $(x,y,t,1)$ put $u=p(x,y,t)>0$. For any prescribed $\zeta>0$ there is an open cylinder $D$ about $t$ in finitely many first coordinates, a product of arcs of a common radius about those coordinates of $t$, such that
$$
m=\sigma_{xy}(D)>0,\qquad \sigma_{xy}(\partial D)=0,\qquad
\int_D |p(x,y,z)-u|\,d\sigma_{xy}(z)<\zeta m . \tag{7}
$$
This is valid for arbitrary, possibly singular, conditional measures. To see it, project $p$ onto $x,y$ and the first $k$ circle coordinates. As $k$ grows the projections converge in $L^1$. For fixed $k$, the local averages of any integrable function of these coordinates and $x,y$ over centred radius-$1/J$ cubes in the projected fibre measure converge in $L^1$ as $J\to\infty$. The averaging operators have norms bounded by $3^k$ for $J\ge4$. For each fixed input point, possible centres lie in at most $3^k$ grid cubes of side $1/J$, and the denominator for each centre is at least the mass of its own grid cube. Use half-open grid cubes. The same estimate holds for radii in $[1/J,2/J]$ with $5^k$ in place of $3^k$. Approximate by continuous functions to obtain the asserted convergence. For fixed $k$, one may thus average the **original** functions $p$ and $p^2$ over these cylinders, since their averages use exactly their projections. Choose radii with zero boundary mass at almost every centre by Fubini, and successively choose $k,J$ so the two averages converge almost everywhere to $p,p^2$ along a common subsequence by summable $L^1$ errors. The conditional mean square deviation then tends to zero. This proves (7). No error chosen before $k$ has to beat a constant depending on $k$.

We use (7) to select **fixed** data on a positive mass of edges. For the moment take one typical marked record, choose $\zeta<u^2/1000$, and let $D$ have centre $v$ and radius $r<1/4$. Write $D^-,D^+$ for the cylinders of radii $r-\rho,r+\rho$ at that centre. By choosing $\rho>0$ small, the annulus $D^+\setminus D^-$ has arbitrarily small conditional mass. We can choose all of $u,m,r,\rho,v$ rational (circle coordinates taken modulo one), perturbing slightly, keeping $0<u,m\le1$ and the following strict inequalities for the vertex pair:
$$
\begin{aligned}
\sigma_{xy}(D)&<1.1m,\qquad
\int 1_D F\,d\lambda_{xy}>0.9um,\\
\int 1_D|p-u|\,d\lambda_{xy}&<u^2m/100,\qquad
\sigma_{xy}(D^+\setminus D^-)<u^2m/100 .
\end{aligned} \tag{8}
$$
Indeed at the original centre the mean of $F$ over $D$ is the mean of $p$ there, and zero boundary mass allows all perturbations after choosing an annulus with slack. The marked colour can be kept within
$\rho/(10+10\max_{\ell\le k}L_\ell)$
of $v$ in each of the $k$ coordinates. Hence a countable union of edge events of this kind covers almost all marked records. Fix one of positive mass. Denote the vertex event (8) by $A$, and impose the displayed closeness to $v$ on the two antidiagonal colours by retaining only edges in this event.

## 6. The negative quadratic form

Apply §4 with $\epsilon=u^2m/10$ and the chosen edge event. On both retained matched edges in $G$ with both crossed pairs in $A$, condition on those matched records. Put $I_i=1_D(t_i)$ for $i=1,4$. By (6), the two distances to $v$ in the maximum metric on the first $k$ coordinates differ by less than $\rho$. Thus if $I_1\ne I_4$ a diagonal colour lies in the annulus. By (5) and (8) the mismatch probability is at most $2u^2m/100$.

The conditional expectation of $I_1 I_4 (F_1-u)(F_4-u)$ is at most
$$
-2u(0.9um-2u^2m/100)+1.1u^2m
\le -0.66u^2m ,
$$
since $F_1F_4=0$. Replacing the two copies of $u$ by $p_1,p_4$ costs at most $2u^2m/100$ by (8). On the exceptional matched pairs the integrand is bounded by one. With $b>0$ from §4, the integral of
$$
1_G(2)1_G(3) I_1 I_4 (F_1-p_1)(F_4-p_4)
$$
is consequently at most $-b u^2m/3$. In particular the *same* edge event is used in both slots.

Approximate $1_D$ by a continuous $[0,1]$ function of the fixed finite colour coordinates, and $1_G$ on marked cells by a continuous $[0,1]$ cylinder test times $F$. Take the errors in $L^1(\mu)$ small compared with $b u^2m$. Marginal domination and telescoping preserve strict negativity. Transfer to the finite arrays by weak convergence and the slow approximation of $p$ in §2. These are $w_n,G_n$ in (1). If an actual indicator for $G_n$ is desired, sample independently with these probabilities. The expected change in the form is at most $1/n$ from pairs using the same edge, and some outcome retains the bound after shrinking $\xi$. Formula (2) follows from §2. This completes the proof.

## 7. Consequences and limits

* If the marked incidence can be approximated arbitrarily closely in $L^1$ by continuous functions of finitely many compatible colours and vertex bits, in the sequential sense that these models work along every further subsequence, a free limit is impossible. Indeed (2) pairs the residual against every such fixed model and against its own predictor by approximation. Then $\int(F-P_n)^2\,d\mu_n\to0$, contradicting (1) by marginal domination. The assertion uses models fixed to the desired accuracy before $n\to\infty$, with compatibility defects tending to zero.
* A sufficient inverse statement would say that $B_G(Z,Z)\le-\xi$ for the actual localized residuals here forces a correlation as in (2) with boundedly many compatible coordinates. It would also suffice to control just this negative form using the original square and some additional structure. No such general statement is established. An arbitrary negative eigenmode unrelated to $F$ need not be informative.
* The proof only uses the two **marginal** laws in (5), together with equality of distances at matching centres as in (6). In particular it never assumes conditional independence of the crossed colours. The same proof works with a fixed continuous modulus tending to zero instead of the linear bound at each coordinate, by using a correspondingly smaller antidiagonal neighbourhood.

## 8. The half bound survives all compatible colours

[PROOF] In the limit of §2,
$$
p(x,y,t)\le 1/2\quad\text{almost surely}.
$$
If not, there is some $0<\gamma<1/8$ with positive mass of marked records at $p>1/2+2\gamma$. Apply §5 there with enough accuracy that the conditional mean of $F$ on the resulting cylinder is $>1/2+3\gamma/2$. Shrinking the annulus and perturbing rationally as in §5, take a fixed choice on a positive mass of edges so that both crossed vertex pairs are required to satisfy
$$
\sigma_{xy}(D)\ge m>0,\quad
\int F1_D\,d\lambda_{xy}>(1/2+\gamma)\sigma_{xy}(D),\quad
\sigma_{xy}(D^+\setminus D^-)<\gamma m/4.
$$
By §4 there is a positive mass of matched records with both crossed pairs satisfying these conditions and both matched colours as close to the common centre as in §5. Condition on these records. The probability that the two cylinder memberships differ is at most $\gamma m/2$. Since $F_1F_4=0$ almost surely,
$$
F_1 I_1+F_4 I_4\le (I_1+I_4)/2+1_{\{I_1\ne I_4\}}/2 .
$$
Taking expectations contradicts the strict lower bounds on the two marginals. This proves the claim.

The conclusion applies with any prescribed finite or countable list of compatible colours present at the outset of the construction. At density tending to $1/2$ it forces $p=1/2$ almost surely. Thus (2) holds for the **unweighted sign** $2F-1$ at the half-density borderline of [half-cap.md](half-cap.md). There is no need to find a structured predictor or take a residual there. If a sequence violates (2), extract a further subsequence with defects tending to zero, include those colours and rectangle bits initially, and apply the conclusion to that subsequence.
