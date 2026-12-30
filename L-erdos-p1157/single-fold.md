# A single transposition in a prescribed orientation

[PROOF, local draft, unrefereed] 2026-12-27. This treats the geometric question in [§12.94(d)](attack-log.md). It works directly at length ten. No count of the generic degree or classification of permutation groups is needed. The boundary argument uses the separation of the interior from the boundary in [the closing-ratio calculation](../arithmetic-tensor-geometry/twisted-degree.md), here applied at the generic point of a branch divisor rather than the generic word.

## 1. Statement and coordinates

Let $k$ be algebraically closed of odd characteristic $p$, $P=p^i$, $Q=p^j$, $1\le i<j$, $D=Q/P-1$, and $c\in k^\times$. Take a labelled bipartite cycle of length $N=2m$, $m\ge3$, with vertex variables $x_u,y_v$ and alternating edge signs $\epsilon_e$. The word map to $S=\mathbb G_m^N$ is
$$
\sigma_e=x_u y_v-c x_u^P y_v^Q \quad(e=uv).
$$
Take the open torus locus where all letters are nonzero. Call this orientation R and the one with the two vertex colours interchanged C. The projective fibre means geometric solutions modulo $(x,y)\mapsto(\zeta x,\zeta^{-1}y)$, $\zeta^D=1$. The separable models will be specified immediately.

**Claim.** There is an irreducible divisor $B$ of $S$ over whose geometric generic point the projective R map is finite locally on the base, with one double point and all other points simple. The C map is finite étale there. In particular joint geometric monodromy contains $(\tau,1)$, where $\tau$ is a transposition on projective R sheets. See [the characteristic-two argument](single-fold-char2.md) for a separate result at length ten. On the lifted sheets this element exchanges exactly two R blocks by an equivariant matching and fixes all other sheets, including all C lifts. The orientations can be reversed. Uniqueness refers to the ramified point over a generic word of $B$. We do not assert that the branch locus has only one divisor.

Put $z_e=x_u y_v$. These give a point of the torus
$H=\{\prod_+z_e=\prod_-z_e\}$.
Together with $x_0$ they are coordinates, by solving successively around the cycle. Write $\rho_u=x_u/x_0$ as a Laurent monomial in $z$ and put
$$
T=x_0^{P-Q},\qquad \psi_e=c z_e^Q\rho_u^{P-Q},\qquad
w_e=T\psi_e/z_e,\qquad \sigma_e=z_e-T\psi_e=z_e(1-w_e).
$$
The projective source is $(z,T)\in H\times\mathbb G_m$ with $w_e\ne1$, the lifted source uses $X=x_0^P$ and $T=X^{-D}$. From the original variables to the lifted source the map is purely inseparable and bijective on geometric points. The lifted-to-projective map is an étale cyclic cover of degree $D$. This distinction is essential for the ramification calculation. The map $(z,T)\mapsto w\in H$ before deleting $w_e=1$ is a smooth surjective torus homomorphism up to translation. Indeed $d\log w_e=d\log T-d\log z_e$ has full rank on the target tangent space, and the image is a subtorus of full dimension.

## 2. Critical points and their images

We have $d\psi_e=0$. Hence $d\sigma=dz-\psi\,dT$ is invertible except at
$$
R_0:\quad \sum_e\epsilon_e w_e=0.
$$
This proves dominance and generic separability. On $R_0$ the kernel is spanned by $(dz,dT)=(T\psi,T)$. A conormal to the differential image is
$$
n=(\epsilon_e/z_e)_e.
$$
The derivative of the critical equation in that kernel direction is $-\sum\epsilon_e w_e^2$.

Here are the genericity details. In $H$ the locus $V$ of equal sums of the two parity lists is irreducible of dimension $2m-2$. Prescribe $m-1$ entries of each list. The last two have prescribed difference and ratio and are uniquely determined on a dense open. If the ratio is one, equality of the two remaining sums is also necessary. These two equations on the prescribed entries are independent since $m-1\ge2$ (the equal-product torus is irreducible and the difference of sums is nonconstant there). Even with the last common entry free this has dimension at most $2m-3$. Every component of a hypersurface in $H$ has dimension $2m-2$. This also shows that any $m-1$ entries of each parity may vary independently at the generic point.

The sums of squares differ generically. For example take the two lists
$(1,1,a)$ and $(b,b,2/(b+1))$ with $a=2b^2/(b+1)$ and $b$ transcendental, appending equal entries for $m>3$. Their sums and products agree. If the sums of squares agreed the two triples would have all elementary symmetric functions equal, impossible. Common rescaling avoids entries equal to one. By smoothness and openness each component of $R_0$ dominates $V$.

Thus at the general point of **every** critical component the kernel is transverse to the critical divisor. In local coordinates using $N-1$ independent output coordinates $r$ the map is $(r,t)\mapsto(r,g(r,t))$, and its Jacobian is $g_t$ up to a unit. The critical equation above is the Jacobian up to a unit, by eliminating $dz$ using the single product constraint. Transversality gives $g_{tt}\ne0$. At a general closed point translate $t$ by the critical section over $r$ and subtract the critical value. In completed local rings the last map is $t\mapsto t^2$ times a unit, which can be absorbed by a square root since $p$ is odd. The critical component maps generically separably to a divisor. Its image has conormal $n$ at the generic smooth point.

Fix any such image $B$ for R. It cannot be a linear hyperplane, since the ratios of consecutive $z_e$ vary (a power of each is the corresponding ratio of $w_e$). It cannot be a translated codimension-one subtorus either. Its logarithmic conormal is
$$
[\sigma_e n_e]_e=[\epsilon_e(1-w_e)]_e,
$$
which varies since two entries vary independently on $V$. A reduced torus binomial divisor has constant logarithmic conormal, by taking a primitive character even if the original exponents had a common $p$-factor.

## 3. No sheets lost at the boundary

Take the closure of the graph of the original map in $(\mathbb P^1)^N\times S$, proper over $S$. We show for **both** orientations that every boundary image is contained in a finite union of translated subtorus divisors and linear hyperplanes. At a boundary specialization use a discrete valuation along a curve approaching the point from the open graph, extending the residue field if needed. Equivalently one can work at generic points of the boundary on the normalization, since the boundary is the support of the pullback of a Cartier divisor. All $\sigma_e$ are units. Write $a_u=v(x_u), b_v=v(y_v)$.

The minimum of $a+b,Pa+Qb,0$ must occur twice. A zero vertex valuation forces all valuations zero. Otherwise the signs propagate, giving the following possibilities.

* If the $x$ valuations are positive, all edges have $Pa+Qb=0$ and $a+b>0$. The initial letters are $-c A_u^P B_v^Q$ for leading coefficients $A_u,B_v$. Hence $\prod_+\bar\sigma=\prod_-\bar\sigma$.
* If the $x$ valuations are negative, each edge is either linear ($a+b=0$, initial letter $A_u B_v$) or cancelling ($(P-1)a+(Q-1)b=0$, $c A_u^{P-1}B_v^{Q-1}=1$). The $N$ rows of exponents of these initial equations have a nontrivial integer dependence because the valuation vector is a nonzero right kernel vector. If any edge is linear the dependence must involve a linear edge. Indeed the cancelling edges alone form a forest and their rows are independent by leaf elimination. Multiplying the equations with the integer exponents gives a nontrivial binomial constraint on the letters. One dependence per pattern suffices.
* If **all** edges cancel, all $a_u$ agree and all $b_v$ agree. Write $v(z_e)=-d<0$ and $Z_e=A_uB_v$. Consecutive $Z_e$ ratios are roots of unity of order dividing $P-1$ or $Q-1$. The identity $\prod_+ w_e=\prod_- w_e$, with $w_e=1-\sigma_e/z_e$, at order $d$ gives
$$
\sum_e\epsilon_e\bar\sigma_e/Z_e=0.
$$
Only finitely many projective coefficient vectors occur. This is the first nonconstant term, which cannot be discarded just because the two leading products both equal one.

These cases exhaust the boundary. Since $B$ is none of these divisors we can remove all their images while retaining its generic point. There the original graph is proper and affine over the base, hence finite. The same holds for the two intermediate models, for example by integrality of their coordinate rings as subrings of the finite algebra on affine opens. This proves finiteness at the chosen divisor without assumptions on ramification indices at infinity.

## 4. Recovering a chain and excluding the opposite orientation

At a geometric generic point of $B$ all critical preimages are generic on critical components mapping to $B$ by finiteness. Their conormals must agree projectively. In the same orientation this gives $z'_e=\lambda z_e$ for all edges. By connectivity the vertex ratios are constant separately on the two colours. Hence $w'_e=\nu w_e$ with common $\nu$. Equality of letters gives
$1-w_e=\lambda(1-\nu w_e)$.
Two distinct $w_e$ force $\lambda=\nu=1$. Then $T'=T$. This proves uniqueness on the projective model.

For C the conormal comparison still gives $z'_e=\lambda z_e$ (changing all signs is harmless). It forces $w'_e$ to be a common multiple of
$\widehat w_e=c x_u^{Q-1}y_v^{P-1}$.
Thus $1,w,\widehat w$ must be linearly dependent as vectors. Consider three consecutive edges $(x,y),(x,y'),(x',y')$ and put $r=y'/y,\ s=x'/x$. The two successive ratios for $w$ are $r^{Q-1},s^{P-1}$ and for $\widehat w$ they are $r^{P-1},s^{Q-1}$. These three $w$ entries are independent by §2, so $r,s$ are algebraically independent. Dependence would equate the slopes
$$
\frac{r^{P-1}-1}{r^{Q-1}-1}
= r^{P-Q}\frac{s^{Q-1}-1}{s^{P-1}-1}.
$$
The right side varies with $s$, a contradiction. Thus C has no critical point over the generic point of $B$.

## 5. Inertia

Over a strict henselian trait transverse at the generic point of $B$, the simple sheets split and the unique fold is tame quadratic. Equivalently take a general smooth closed point of $B$ where the preceding finite fibre description holds, and a transverse formal arc there. The same local computation gives one transposition and all simple sheets fixed. The resulting permutation belongs to geometric monodromy by restricting the finite étale cover of the common unbranched open to the punctured arc. The cyclic lift is étale over each local factor, so the double point splits into $D$ double points permuted regularly by the deck group. Inertia interchanges the two projective blocks by a matching commuting with that group and does nothing to every other lift. Interchanging R and C gives the opposite element. This proves the claim.
