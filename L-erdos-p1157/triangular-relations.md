# Positive triangular matrix relations on the diffuse extremum

[PROOF, provisional hand proof] The target $G$ is the group of real upper triangular matrices of a fixed size $m$ with positive diagonal. We use its ordinary topology, including continuity of inversion. The central example is the unitriangular group. The result uses [conditional relations](conditional-relations.md).

## 1. Statement

Assume $d_*>0$ in [diffuse extremum](diffuse-extremum.md). On an attaining sequence take vertex labels $A_x,B_y,C_z\in G$ tight in $G$ under their respective vertex laws. Assume
$$
                      A_x B_y C_z\longrightarrow I                  \tag{1}
$$
in probability on the actual entry law. For $A_xB_y\simeq C_z$ one should use the inverse third label in (1). Every joint limiting law has the following form, with deterministic $R_0,R_1,R_2\in G$ and an injective homomorphism $\Psi:(\mathbb R^d,+)\to G$:
$$
         A=R_0\Psi(x)R_1^{-1},\quad
         B=R_1\Psi(y)R_2^{-1},\quad
         C=R_2\Psi(z)R_0^{-1}.                                     \tag{2}
$$
The variables $x,y,z$ have centered jointly Gaussian law with common covariance $I_d$, cross-covariance $-I_d/2$ and $x+y+z=0$. One has $2d_*\le(\sqrt3/2)^d$. The homomorphism is the exponential of a linear map with commuting image. Dimension zero means a deterministic triple.

In particular labels in a common compact subset must concentrate to constants on the three axes. Indeed the diagonal of $\Psi$ is the exponential of a linear function and, if constant, the logarithm of its unipotent part is linear. Either nontrivial case gives noncompact support. Tightness permits taking a subsequence for any failure of concentration. On unitriangular targets the $R_i$ can be taken unitriangular.

## 2. Passing through the diagonals

Work throughout in one joint limit. Equation (1) is exact there. The test (1) in conditional relations holds on all continuous bounded nonnegative functions of the individual matrices. We may make cyclic changes
$$
                   A\mapsto S_0^{-1}A S_1,\quad
                   B\mapsto S_1^{-1}B S_2,\quad
                   C\mapsto S_2^{-1}C S_0                            \tag{3}
$$
with fixed matrices. These preserve both the product equation and the test. Write a matrix as $N D$ with $N$ unitriangular and $D$ diagonal. Use as coordinates $\log D$ and $L=\log N$ via the finite nilpotent series. The three vector log diagonals add to zero. Apply [Gaussian relations](gaussian-relations.md) and make them centered by (3) with diagonal matrices, possible since their means sum to zero. Restrict to the covariance range and whiten, so the common linear expression for the diagonal logs is $d(x)$ in the first position and $d(y),d(z)$ in the other two. Use lower-case $d(\cdot)$ for a linear list, distinguished from the integer dimension $d$.

Induct on the distance $h=1,\ldots,m-1$ above the main diagonal. Before step $h$, the diagonal logs and all coordinates of $L$ of distance less than $h$ are centered linear functions of the current Gaussian variables, the same maps on all axes. The combined map is injective on their parameter space. Denote the lower-distance strictly triangular linear map by $M(x)$, filling all other positions with zeros. Maintain the two properties
* $M_{ij}$ is zero unless $d_i=d_j$ as linear functionals.
* $[M(x),M(y)]$ vanishes in distances less than $h$ for every $x,y$, with bracket $UV-VU$.

They hold initially with $M=0$. In particular diagonal actions on all retained unipotent coordinates are trivial.

## 3. One new distance

Compute modulo matrix entries of distance greater than $h$. Move the diagonal factors to the right in the product. The three unipotent logarithms become the original first, the second conjugated by $D_A$, and the third conjugated by $D_A D_B$. Their lower parts are unchanged. All their brackets are now central in the strictly upper triangular Lie algebra under consideration, by the induction hypothesis. For central brackets the log of a product of exponentials is the sum plus half the sum of ordered pair brackets. For two inputs this follows by differentiating $e^{tU}e^{tV}$ on the right by its inverse, giving $U+V+t[U,V]$, then repeat. Since $M(z)=-M(x)-M(y)$ the sum of the three brackets is $[M(x),M(y)]$.

For $j-i=h$ put $\ell=d_i-d_j$ and write $u,v,w$ for the three new log entries at $ij$. Thus
$$
  u+\exp(\ell(x))v+\exp(-\ell(z))w+\tfrac12[M(x),M(y)]_{ij}=0.       \tag{4}
$$
If $\ell\ne0$, the bracket entry is identically zero by the first induction property, since any contributing path of two steps has both endpoint functionals equal to the intermediate one. Apply (5) of conditional relations. If $\ell=0$, apply (3) there to conclude that the bracket is identically zero. The remaining three coordinates then sum to zero, so have Gaussian marginals with means adding to zero.

For every new entry choose constants $a,b,c$ from (5) there in the first case, and choose $a-b,b-c,c-a$ equal to the means in the second. Use (3) with $S_0,S_1,S_2$ equal to identity plus these respective lists in distance $h$ only. This changes $u$ to $u-a+\exp(\ell(x)) b$ in the working quotient, and cyclically. Indeed entries of distance $h$ are central in the unipotent quotient and the diagonal acts by that displayed factor. It preserves all earlier coordinates. This simultaneously kills the nonconstant-dilation entries and centers the others.

The enlarged coordinate lists now add exactly to zero. Apply Gaussian relations to the **whole** vector, obtaining a common centered Gaussian parameter after whitening on the new covariance range. The previous parameter is a linear function of the new one by the injectivity maintained above. The two induction properties follow in the enlarged range. For the bracket through distance $h$ only the older entries matter, and (4) has just shown its vanishing. A linear identity holding almost surely on the whitened parameter holds everywhere.

## 4. End of the induction

The final linear maps $M(x)$ and $\operatorname{diag}(d(x))$ commute with one another for all inputs, and all values of $M$ commute pairwise. Hence $\Psi(x)=\exp(M(x)+\operatorname{diag}(d(x)))$ is a homomorphism with the specified coordinates, injective by their combined map. Undoing the cyclic changes gives (2). The bound on $d$ follows by applying the information estimate to the final parameter. These parameters are given by fixed continuous operations on the original labels in the limit, so the finite rectangular quantizations in [diffuse extremum §4](diffuse-extremum.md) apply.

This classification concerns tight labels on extremizing sequences. It gives no conclusion for arbitrary sequences of dense free tables or growing triangular dimension. It leaves open whether a nonconstant Gaussian parameter can occur in an actual extremizer.
