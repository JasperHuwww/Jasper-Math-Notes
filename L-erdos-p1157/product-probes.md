# Moving a low-degree test through activated matchings in a product

[PROOF, provisional hand proof for independent audit] We study the strict half-gap question on full direct products of Latin tables. The marked set need not factorize. The first step treats simultaneous variation in both coordinates, allowing a third group of positions remembered on one axis. [Fibre degree](fibre-degree.md) uses this step to allow arbitrary variation on one axis. [Product gap](product-gap.md) gives the finite host criteria and examples.

## 1. Set-up

Take a full product of Latin tables, of orders between $2$ and a fixed $b$, with parts $X,Y,Z$ each of size $n\to\infty$. Write $P_x:Y\to Z$ for the bijection at $x$. Each coordinate map acts on its own factor. Mark a subset of cells of density $1/2+o(1)$ with $o(n^3)$ four-cell sets on at most seven points. Denote the marked pair indicators on $XY,XZ,YZ$ by $F,G,H$ and put $a=2H-1$. Uniform probabilities are used. From [half cap §7](half-cap.md) all three shadows converge to half in rectangle cut norm. Define
$$
 U_x(y,z)=(P_x^{-1}z,P_x y),\quad
 W(x,y,z)=4F(x,y)G(x,z),\qquad
 T h(y,z)=\mathbb E_x W(x,y,z) h(U_x(y,z)).
$$
The involution $U_x$ preserves $W$ since $F(x,y)=G(x,P_xy)$. Thus $T$ is self-adjoint. We have
$$
  T1=1+o_{L^2}(1),\qquad
     \mathbb E_{x,y,z} W(x,y,z)|a(y,z)+a(U_x(y,z))|=o(1).          \tag{1}
$$
For the first identity expand the first two moments, counting single edges and two-edge stars in the two shadows and the four-edge cycle across $X,Y,X,Z$. Each cut replacement fixes the other variables. The second follows from the condition of exactly one occupied cross at almost every marked angle. The proof below needs only (1), the vanishing cut norm of $a$, and the displayed product structure of $W$.

Define the **unweighted** operator on a single factor $i$ by
$$
                   K_i h=\mathbb E_{x_i} h\circ U_{x_i}.
$$
It is real symmetric and stochastic. It preserves the subspace $\mathcal J_i$ of functions of $y_i,z_i$ with both separate means zero and annihilates centred one-variable functions. We assume
$$
                     \|K_i\vert_{\mathcal J_i}\|\le\rho<1            \tag{2}
$$
for all factors. Indeed each state has a loop since exactly one letter $x_i$ matches $y_i$ to $z_i$. Connectivity suffices by finiteness of the list of possible factors. For a finite uniform set $V$ write $L_0^2(V)$ for the mean-zero real functions with probability norm.

## 2. Tests

Split some coordinate indices into disjoint nonempty groups $I_1,\ldots,I_k$, where $k$ is fixed, allowing unused indices. On a group choose one of the spaces
$$
   \bigoplus_{i\in I_j} \mathcal J_i,\qquad
   \bigoplus_{i\in I_j} L_0^2(Y_i).
$$
Use the word joint for the first choice, single for the second. Let $D$ be in the tensor product of the $k$ chosen spaces, with $\|D\|_2\le1$. In particular the coefficients over different groups can be arbitrary, with sum of squares at most one in orthonormal bases. We claim uniformly
$$
 \boxed{\quad \sup_{|\alpha|,|\beta|\le1}
      \left|\mathbb E_{y,z}a(y,z)\alpha(y)\beta(z)D(y,z)\right|=o(1).\quad} \tag{3}
$$
It also holds with all single groups in $Z$ instead of $Y$. We do not allow both types of singles at once in this statement. The distinction will matter for the one-axis information kept in §5.

For a fixed $q$ the $L^q$ norm of such a test is bounded in terms of $b,k,q$. Here and below the same bound works for sums of one centred local function per position, on any independent finite coordinates with atom lower bound fixed, and their multilinear tensor products on disjoint groups. For one group use an even integer moment at least $q$. Every surviving index occurs at least twice and each pointwise local term is bounded by a fixed constant times its local $L^2$ norm. For each equality pattern the sum is bounded by a constant times the total squared norm to half the moment power. For the induction over groups condition on the other groups, apply the one-group bound, then use the triangle inequality in $L^{q/2}$ for the sum of squared coefficient functions with $q\ge2$. This argument works also with centred functions on a group related by a coordinatewise rotation depending on variables in other, frozen groups.

## 3. Removing a fully centred coordinate

For $h\in\mathcal J_i$ the remainder
$$
 R_i h(x_i,y_i,z_i)=h(U_{x_i}(y_i,z_i))-(K_i h)(y_i,z_i)
$$
has mean zero in **each** argument with the other two fixed. It is an $L^2$ contraction and has sup norm at most $2b\|h\|_2$. For a sum $V=\sum_{i\in I}R_i h_i$, on independent triples in a group $I$, put $d_i=\|h_i\|_2$. For any three functions bounded by one on the three pairs of vector arguments,
$$
  |\mathbb E V B(x,y)C(x,z)A(y,z)|^8
     \le \mathbb E\prod_{\lambda,\mu,\nu\in\{0,1\}}
                      V(x^\lambda,y^\mu,z^\nu)
     \le C_b\left(\sum_i d_i^4\right)^2 .                          \tag{4}
$$
The first bound is successive Cauchy in the variables missing from the three tests, doubling each variable once. For the second, for any index occurring in the expansion, neither value of any one of the three superscripts can occur just once among its slots. Otherwise integration of that variable gives zero. A set of two or three distinct cube points always has such a coordinate, so at most two indices survive and each occurs at least four times. Sum the resulting bounds and include the pattern using a single index.

Write $w_i$ for the sum of the squared coefficients of $D$ using position $i$ in a joint group $I$. If $\max_{i\in I} w_i\le\theta$, replacing $h\circ U$ by $K_i h$ on that group, within a test as in (4), costs at most $C_{b,k}\theta^{1/4}$. More explicitly, freeze all variables outside $I$. The coefficient functions on the remaining groups give random vectors $h_i$ with
$\mathbb E\|h_i\|_2^4\le C_{b,k}w_i^2$ by §2. Average the eighth-root bound from (4) by Jensen, using $\sum w_i^2\le\theta$. This also works if other joint groups have already been acted on by one or more $K_i$'s or a fixed-coordinate permutation, since the maps do not mix positions and are contractions. For the other groups we require independent uniform input pairs on the different coordinates, or their images under the fixed permutations. In §4 this calculation is made with the weights kept in the three bounded tests.

## 4. Iteration before taking absolute values

Let $U$ denote the index set of **single** groups and $J$ that of joint groups, each now viewed as a union of positions. Write $D(s;p)$ with $s=y_U$ and $p=(y_J,z_J)$. Write $D_r$ for the result of applying $r$ powers of the unweighted product operator on the joint groups alone. If at least one group is joint,
$$
                          \|D_r\|_2\le \rho^r .                   \tag{5}
$$
Each summand in the orthogonal expansion uses one nonconstant joint component per joint group. We first prove (3) when the largest joint $w_i$ is at most $\theta$, up to an error tending to zero with $\theta$.

Start from uniform $p_0=(y_0,z_0)$ on the **full** pair space, and take independent uniform $x_1,\ldots,x_m$ with $p_j=U_{x_j}p_{j-1}$. Write $W_j=W(x_j,p_{j-1})$. For fixed $m$ and $\alpha,\beta$ as in (3),
$$
 \begin{split}
 \mathbb E a(p_0)\alpha(y_0)\beta(z_0)D(y_0,z_0)
   &=(-1)^m \mathbb E\left[\left(\prod_{j=1}^m W_j\right)
          a(p_m)\alpha(y_0)\beta(z_0)
          D_m((y_0)_U;(p_m)_J)\right]\\
   &\hspace{9mm}+O_{b,k,m}(\theta^{1/4})+o(1).                    \tag{6}
 \end{split}
$$

To pass from step $r$ to $r+1$, insert $W_{r+1}$ and flip the sign by (1). The old pair is uniform before weighting. The other weights are at most $4^r$. The test has $L^2$ norm at most one before weighting since the two retained groups of input positions are disjoint and independent. Thus Cauchy controls both the insertion error and the flip error. Change the uniform integration variable to $p_{r+1}=(y,z)$, keeping all letters. Then $p_r=U_{x_{r+1}}(y,z)$. Fix the first $r$ letters only. Every earlier pair is obtained from $p_r$ by fixed permutations on its two components with a possible exchange. Thus every earlier weight and the two initial multipliers separate into functions of the pairs $(x_{r+1},y)$ and $(x_{r+1},z)$, up to fixed powers of four. The new weight has the same property by invariance. The terminal sign is on $(y,z)$. The single input $(y_0)_U$ uses only coordinates outside any joint group. These facts allow (4) on each joint group in turn with the new letter still random. Before testing, for fixed earlier letters the remaining group coordinates are independent with the stated uniform marginals, including the single inputs. This gives exactly the next operator in $D_{r+1}$ and the error in (6). In particular there is no assumption that the past letters are independent under the weighted measure.

## 5. The weight does not undo the spectral gain

For $m\ge1$ integrate first in the initial letter, with $p_1$ uniform in the unweighted measure. Given $p_1=(y_1,z_1)$ the initial $y_0=P_{x_1}^{-1}z_1$ is uniform by the Latin property. Drop $W_1$ at cost four. The rest of the path has no dependence on that letter. Hence the absolute main term on the right of (6) is bounded by
$$
 4\mathbb E_{s,p}\,(T^{m-1}1)(p)\,|D_m(s;p_J)|
                         \le 4(1+o(1))\|D_m\|_2 .                \tag{7}
$$
Here $s$ is independent uniform on the single inputs, $p$ uniform on the full pair space. Self-adjointness, (1) and $\|T\|_{2\to2}\le4$ give $T^{m-1}1=1+o_{L^2}(1)$ for fixed $m$. This step uses only one old axis. Bounding the weights pointwise for the main term would instead introduce an exponential factor.

To complete the proof use induction on the number of joint groups. With none, absorb the single input into $\alpha$, truncating its $L^2$-bounded value at a large fixed height to apply the cut bound on $a$. Otherwise fix $m$, then $\theta>0$. There are at most $k/\theta$ positions above the threshold in all joint groups. Split off summands using any such position according to their first such group and the position and basis vector there. Each fixed local function is a bounded sum of bounded products on $y_i,z_i$, with constants depending on $b$. Absorb these in $\alpha,\beta$ and use the induction on the remaining joint groups. The resulting total tends to zero for fixed $\theta$. The remainder has all joint weights at most $\theta$, so (5)–(7) bound its limsup by $4\rho^m+C_{b,k,m}\theta^{1/4}$. Let $\theta$ decrease to zero and then let $m$ increase. This proves (3). All the supremums may vary with the table.

## 6. Consequence for simpler tests

Every test of bounded total coordinate degree on the pair space decomposes by **local types** into joint, $Y$-only and $Z$-only positions. Equation (3) covers the terms with only one type of single. To put the active positions into distinct groups, randomly colour coordinates with as many colours as active positions and keep those with one of each prescribed type in each prescribed group. The survival probability is a positive constant for each fixed profile of types. Take expectations to restore the original sum. No assertion about terms mixing both kinds of single is needed in this note. The stronger one-axis result of [fibre degree](fibre-degree.md) will cover all bounded total degrees without the separate multipliers.
