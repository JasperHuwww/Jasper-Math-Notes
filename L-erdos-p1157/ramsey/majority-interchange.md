# Conditional balance does not exclude large negative interchange mass

[COUNTEREXAMPLE to an inference, provisional hand proof] The positive result is the relative half cap in [adaptive cap §8](adaptive-cap.md) and [the BES session's version §5](../adaptive-cap.md). Here the rectangles are even allowed to depend on the pair of full abelianization readings. The example is a sign on an actual group table. It has many monochromatic squares. In particular it is **not** a counterexample to the desired strict half gap.

## 1. Signs on a direct power

Let $D$ be the eight real $2\times2$ signed permutation matrices. This is the dihedral group of order eight, with centre and derived group both $\{\pm I\}$. In fact the quotient by these scalars has order four and is elementary abelian, and two reflections have commutator $-I$. For row vectors $u=(1,0)$ and $v=(1,1)$ let
$$
           b(x,y)=\det\begin{pmatrix}u x\\ v y\end{pmatrix}.
$$
This takes values $\pm1$ since $u x$ has just one nonzero entry and $v y$ has both entries in $\{\pm1\}$. It changes sign on multiplying either argument by $-I$.

Use the inverse translation operator
$$
         M f(x,y)=\mathbb E_t f(xt,yt^{-1}).
$$
Then $M b=-b/2$. Indeed $\mathbb E t_{ij}(t^{-1})_{kl}=\delta_{il}\delta_{jk}/2$ by randomizing the permutation and the two signs. This interchanges the right indices of the determinant with factor $1/2$, changing its sign. The defining representation is complex irreducible since its invariant lines under the diagonal signs would be coordinate axes and the permutation exchanges them.

For odd $m$ take $G=D^m$ and
$$
           f(x,y)=\operatorname{sgn}\sum_{a=1}^m b(x_a,y_a).
$$
Every row, column and matched label has exactly balanced signs. For the label use $b(xt,yt)=b(x,y)\det t$ and independent uniform determinants. The same holds for any subproduct of the $b$ signs in nonempty coordinates in place of majority.

Let $c_S$ be the Boolean Fourier coefficients of majority, with normalized counting measure on the sign cube. Each nonempty monomial on the $b$ signs is an eigenfunction of $M$ with eigenvalue $(-1/2)^{|S|}$ by independence of the steps in the factors. The monomials are orthonormal by uniformity of the signs. Even levels vanish by oddness of majority. For every $i$ the first coefficient is
$$
            c_{\{i\}}=\gamma_m=
           2^{1-m}\binom{m-1}{(m-1)/2}.
$$
Indeed the discrete derivative in $i$ is the indicator that the other coordinates tie. The same derivative gives $|c_S|\le\gamma_m$ for every $S$ containing $i$. Thus $\gamma_m=O(m^{-1/2})$ and $m\gamma_m^2\to2/\pi$ by the central binomial estimate. In the notation of [group crossing §§5–7](group-crossing.md),
$$
        W_2(f)=m\gamma_m^2,\qquad
        -1/2\le\langle f,M f\rangle
                =\sum_S c_S^2(-1/2)^{|S|}
                     \le -m\gamma_m^2/2 .                         \tag{1}
$$
In the first equality the remaining odd levels have eigenvalues different from $-1/2$. The full sign is bounded and deterministic.

## 2. What a bounded number of adaptive readings can see

Use exactly the transcript class of [the BES adaptive cap §1](../adaptive-cap.md) with $r$ rounds after the initial abelianization and bound $C$ on the index and derived order of the indicated subgroup of each target. Write $Z=G'=\mathbb F_2^m$ and $V=G/Z=(\mathbb F_2^2)^m$.

For any one query $\theta:G\to F$,
$$
                            |\theta(Z)|\le C^2 .                   \tag{2}
$$
In fact let $L$ be the preimage of the indicated subgroup and $U$ its projection into $V$, of codimension $c\le\log_2 C$. The commutator of two elements in $G$ is the vector of their local alternating pairings on the planes. Each local pairing is nonzero and nondegenerate by the reflection test. If a form $\lambda$ on $Z$ kills $L'$, then the pairing selected by $\lambda$ has $U$ totally isotropic. Its rank is twice the weight of $\lambda$, so the weight is at most $c$ (factor out the radical). A linear subspace of the binary cube whose vectors all have weight at most $c$ has dimension at most $c$, by prescribing ones in independent information coordinates. Consequently $[Z:L']\le2^c$, and $|\theta(L')|\le C$, proving (2).

Fix a pair of initial readings in $V$. At these readings each adaptive node has at most $C^4$ possible pairs of answers. Each leaf in the remaining two central coordinates is a rectangle, since the maps queried on that path are fixed and each answer constrains the inputs separately. There are at most $C^{4r}$ leaves. The same argument applies to two distinct maps per node with the same bound. In particular the total number of homomorphisms used on other branches is immaterial.

## 3. Uniform cut estimate on these transcripts

At any pair of initial readings write the remaining coordinates as $z,w\in Z$ by choosing arbitrary lifts. Then $f$ is majority applied to the signs $(-1)^{z_i+w_i+\epsilon_i}$ for some fixed bits $\epsilon_i$. As an operator from functions of $w$ to functions of $z$ with normalized measure its eigenbasis is the Walsh basis, and all eigenvalues have magnitude at most $\gamma_m$. Its integral against a rectangle $R\times S$ therefore has absolute value at most
$$
                     \gamma_m\sqrt{\Pr(R)\Pr(S)}.
$$
This bound also holds when the rectangle is intersected with any one transcript leaf. More precisely use the probabilities of the resulting sides. Since the leaf rectangles partition the entire fibre pair, Cauchy over the leaves gives
$$
 \mathbb E\left|
    \mathbb E\left[f(x,y)1_R(x)1_S(y)\mid\mathcal T\right]\right|
                         \le C^{2r}\gamma_m .                     \tag{3}
$$
One may choose a new pair of masks for each initial reading or even for each leaf. In the latter case the masked rectangles are still disjoint. The same estimate follows for products of real bounded factors of magnitude at most one by the same norm argument. Equations (1) and (3) separate the full relative rectangle conclusion from vanishing negative spectral mass. The example even tolerates growing $r,C$ if $C^{2r}=o(\sqrt m)$.

## 4. Checking the actual square law

The example fails the required near-avoidance hypothesis by a fixed amount. In one coordinate write $a,b_1,c,d$ for the signs at $(x,y),(xt,y),(x,yt),(xt,yt)$. Odd product moments vanish by flipping the sign of the first input in all cells. Among distinct pairs only $b_1,c$ have nonzero moment, namely $-1/2$ by the interchange computation and the three balanced line laws. Moreover
$$
                  \mathbb E a b_1 c d=1/2 .
$$
For fixed $t$ we have $a d=\det t$. The mean of $b_1c$ given $t$ is $\det(t)\operatorname{tr}(t^2)/2$. To see this, write $b_1=\det(t)\det(u x,v y t^{-1})$ and $c=\det(u x,v y t)$. Average the product of the last two determinants over the independent signed coordinate vector and the independent signed two-entry vector. Their covariance matrices are $I/2$ and $I$. Thus the fourfold mean is $\mathbb E_t\operatorname{tr}(t^2)/2=1/2$, since six elements square to $I$ and two to $-I$.

For the product sign, a nonzero term in the fourfold moment expansion must use the same set $S$ on the matched pair, and the same set $T\supseteq S$ on the other pair. Thus this moment equals
$$
                \sum_{S\subseteq T} c_S^2 c_T^2
                         (1/2)^{|S|}(-1/2)^{|T|-|S|}.
$$
Its absolute value is at most $\gamma_m^2$ by summing first over $S\subseteq T$ and using Parseval. In fact it is nonnegative since only odd levels survive. Expanding the equality indicator of all four signs gives monochromatic probability at least $(1-1/2)/8=1/16$ by (1). Both colour classes contribute equally by global sign reversal. This also shows why the example does not address the full conjunction of the square constraints with the spectral lower bound.

[DATA] [Checker](check_adaptive_cap.py) evaluated all 512 one-factor ordered squares, the 64 pointwise interchange identities and all sixteen moments. An exact integer convolution then tested every odd $m$ through 13. At $m=13$ the negative degree-two mass was $693693/1048576$, the fourfold sign moment was $87034103279/4398046511104$ and the monochromatic probability was $2954118288367/35184372088832$. The general transcript estimate is a hand proof.
