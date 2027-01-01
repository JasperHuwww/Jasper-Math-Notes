# Taking a diagonal through two compact kernels

[PROOF, provisional hand proof] The application is the [phase transport test](phase-transport.md). This is a diagonal argument on actual partial Latin matchings. The tensors being compared need only be compact under approximation by rectangle steps. There is no assumed rate for that approximation.

## 1. Statement

Use parts $X,Y,Z$ of common size $n$ and partial bijections $P_z:X_z\to Y_z$ whose graphs are disjoint. Denote the two incidences by $G(x,z),H(y,z)$. Assume that both are $a+o_{\rm cut}(1)$ for some fixed $a>0$. All averages use the full part sizes and undefined summands vanish. Write $y=P_z x,v=P_z u$ on active pairs.

Call a sequence of kernels compact if for every $\epsilon>0$ it is within $\epsilon$ in normalized $L^2$ of steps on a product of two partitions with bounded numbers of parts. The partitions can depend on the order. Suppose $c,d:X\times Y\to\mathbb C$ are compact and bounded in modulus by one. For each $z$ in a subset $I$ give its active indices $x$ one of at most $k$ types $i_z(x)$, for a fixed $k$. Let
$$
 \gamma_z(x,u)=\alpha_z(x)\beta_z(u)\omega_z(i_z(x),i_z(u))
$$
with all three factors of modulus one. Write $1_I$ for the indicator at $z$. Then
$$
 \mathbb E_{z,x,u}1_I G(x,z)G(u,z)
    |c(x,v)-\gamma_z(x,u)d(u,y)|=o(1)
 \quad\Longrightarrow\quad
 \mathbb E_{z,x}1_I G(x,z)
    |c(x,y)-\gamma_z(x,x)d(x,y)|=o(1).                   \tag{1}
$$
In particular the masks may move with the matching. The implication still holds when for every fixed $\epsilon$ one can omit at most $\epsilon n$ pivots and use a bound $k(\epsilon)$ on the rest, with vanishing off-diagonal error there and the same diagonal values of $\gamma$. Apply the assertion on the retained pivots before sending $\epsilon$ to zero.

## 2. A symmetric averaging kernel

For a finite uniform list $(r_i)$ of vectors of norm at most one in a real Hilbert space, and $t>0$, set
$$
 B(i,j)=\exp(-t\|r_i-r_j\|^2),\qquad
 L(i,j)=s(i) B(i,j) s(j),\qquad \mathbb E_j L(i,j)=1.    \tag{2}
$$
Existence and uniqueness of positive scalings follow by minimizing
$\mathbb E_{i,j}B(i,j)e^{h_i+h_j}-2\mathbb E_i h_i$ and putting $s=e^h$.
At each finite size the diagonal exponential terms control the positive maximum and the linear term then controls the negative minimum. The diagonal terms also give strict convexity. Since $e^{-4t}\le B\le1$, we have $1\le\mathbb E s\le e^{2t}$ and $e^{-2t}\le s\le e^{4t}$. The kernel $B$ is positive semidefinite by the tensor power series of $\exp(2t\langle r_i,r_j\rangle)$ and two separate factors. Consequently $L$ is positive semidefinite and bistochastic, so
$$
                 \mathbb E_{i,j\in\text{full list}}
         1_A(i)1_A(j)L(i,j)\ \ge\ \Pr(A)^2.              \tag{3}
$$

For any other bistochastic density $D$, the entropy inequality $\mathbb E D\log(D/L)\ge0$ and cancellation of the two log scalings give
$$
       \mathbb E L\|r_i-r_j\|^2
       \le \mathbb E D\|r_i-r_j\|^2 + t^{-1}\mathbb E D\log D .
$$
For the coupling independently resampling within each of $m$ classes the last entropy is at most $\log m$ and the squared distance term is twice the mean squared distance to class means. Thus if the lists can be approximated in mean square by boundedly many vectors at each fixed tolerance, the left side tends to zero as $t\to\infty$ after the order limit. This argument has no dimension dependence.

## 3. Comparing distances

First take $\alpha=\beta=1$. Apply (2) to $r_x=c(x,\cdot)$ and $r'_y=d(\cdot,y)$ with the real metric on complex $L^2$. Use subscripts $c,d$ on the resulting objects. Compactness gives the approximation required in §2 by taking the rows or columns of the approximating steps.

On active $x,u$ at $z\in I$ of the same type,
$$
                B_c(x,u)=B_d(y,v)+o_{L^1}(1)                  \tag{4}
$$
at fixed $t$, with the full $n^3$ denominator. Indeed average the squared row difference over the active columns with denominator $n$. The first hypothesis in (1), applied with a third index $l$, replaces both values at $P_z l$ by the same phase times $d(l,y),d(l,v)$ with vanishing mean error. Thus the active row distance squared equals the active column distance squared in mean. Each active expression may be replaced by $a$ times its global version. For the first replacement hold $x,u$ fixed and apply the cut bound of $H$ to the function of the column and the sign of the error at $z$, discarding the active restrictions when bounding the absolute error. For the second first change $x,u$ to $y,v$ and use $G$. Divide by $a$ and use the fixed Lipschitz bound of the exponential. This proves (4).

## 4. Taking the trace

Fix $\rho>0$. At each $z\in I$ partition the active indices where the diagonal discrepancy exceeds $\rho$ by type and by the comparison $s_c(x)\le s_d(y)$ or its complement. For each part use the weight $L_c(x,u)$ on the square of that part in the first case, $L_d(y,v)$ in the second. By (3) and Cauchy the total weight averaged over $z$ is at least the square of the bad diagonal mass divided by $2k$. Here the bad mass uses the full $n^2$ denominator.

On each of these squares the chosen weight is bounded by **both** $L_c(x,u)$ and $L_d(y,v)$ up to $o_{L^1}(1)$ at fixed $t$, by (4) and the uniform scaling bounds. For each bad $x$ compare $c(x,y)$ to $c(u,y)$, use the off-diagonal comparison at $(u,x)$, then compare $d(x,v)$ to $d(x,y)$. The phases at $(u,x)$ and $(x,x)$ agree. The middle error tends to zero at fixed $t$. The first error after weighting is bounded by
$$
         \mathbb E_{x,y,u} L_c(x,u)|c(x,y)-c(u,y)|
         \ \le\ (\mathbb E_{x,u}L_c(x,u)\|r_x-r_u\|^2)^{1/2}
$$
up to a vanishing error. To see the first bound, drop restrictions and use that $(x,P_zx)$ determines $z$. For the last error change $u$ to $v$ and likewise use $L_d(y,v)$. By §2 these bounds go to zero with $t$. This proves (1) with trivial unary phases.

## 5. Arbitrary unary phases

Here are details to avoid requiring bounded order. Enlarge each list by a common finite cyclic grid of phases of order $m_n\to\infty$. Use the vectors $\lambda r_x$ on the first list and $\mu r'_y$ on the second, for independent grid phases in their respective lists. Their compactness is unchanged, using a fixed net for the circle. The scalings in (2) depend only on $x$ or $y$ by uniqueness and simultaneous rotation.

At each matched pair couple the two grid coordinates by $\mu=\lambda\widetilde\alpha_z(x)$ where the tilde is a nearest grid phase. This gives a bijection of the two active enlarged lists at $z$. In the distance comparison for $(x,\lambda),(u,\lambda')$ of the same type, multiplication by $\lambda,\lambda'$ absorbs $\alpha$, while $\beta_z(l)$ is common to the two values at the third index. The rounding error is $O(1/m_n)$. The cut replacements still hold with the two grid coordinates fixed on the side where the distance is being measured. In particular on the second side sum over the two independent $\mu,\mu'$ after the bijective change. Thus (4) holds in the enlarged lists.

Repeat §4 with the original types and scaling comparisons. The total bad mass is unchanged. Compare
$$
 \lambda c(x,y),\quad \lambda' c(u,y),\quad
 \mu'\beta_z(x)\omega_z(i_z(x),i_z(x))d(x,v),\quad
 \mu\beta_z(x)\omega_z(i_z(x),i_z(x))d(x,y).
$$
The second step costs the original error at $(u,x)$ and $O(1/m_n)$. The first and last costs are controlled by the enlarged versions of (2) exactly as before. In the first sum discard restrictions before changing $z$ to $y$. In the last use the coupled grid bijections before dropping restrictions and changing $z$ to $y$. No density factor is lost in the phase coordinates. This proves (1) in full.

## 6. Row restrictions and a typical pivot

The implication (1) holds with any extra restriction $x\in A_z\subseteq X_z$ imposed on **both** averages, leaving $u$ unrestricted on $X_z$ on the left. In §3 we only use (4) for $x,u\in A_z$, so that both comparisons with the third index are available. In §4 the bad sets are subsets of $A_z$, and the off-diagonal comparison is applied with first index $u\in A_z$. No cut hypothesis is needed on $A_z$.

Here is a precise way to use this version at one pivot. Fix a nonprincipal ultrafilter on orders with the assumptions of §1 and a countable list of ordered pairs of compact kernels. One can choose a sequence $z$ of pivots with the following property, even within any prescribed sets of pivots of density bounded below. For **every** pair in the list, every fixed budget, and **every sequence** of subsets $A_z$ and phases of that budget, vanishing restricted off-diagonal error at these pivots implies vanishing restricted diagonal error. Both errors now average only over the active variables with the full denominators. One can simultaneously satisfy any countable list of further requirements that nonnegative errors with vanishing pivot averages tend to zero.

Indeed, for each pair and budget let $D_\delta(z)$ be the supremum diagonal error among these tests with off-diagonal error at most $\delta$, allowing the empty set. Then
$$
          \lim_{\delta\downarrow0}\lim_{\mathcal U}\mathbb E_z D_\delta(z)=0 .
$$
Otherwise take a tolerance tending to zero sufficiently slowly along the ultrafilter and choose near-maximizers independently at each pivot, contradicting the row-restricted assertion. For each pair, budget and positive integer $l$ require $D_\delta(z)\le1/l$, with a separate sufficiently small fixed $\delta$ for each requirement. By Markov the limiting excluded fractions can be made summable with sum less than half the prescribed lower density. Add the further requirements at tolerances $1/l$ as well. Each finite initial list holds simultaneously somewhere inside the prescribed sets on an ultrafilter-large set of orders. Choose a pivot meeting as long an initial list as possible up to the order. The list length tends to infinity along the ultrafilter, proving the assertion.

## 7. A vector form

For fixed $k$ one can also take compact kernels $c,d$ in the unit ball of a fixed Euclidean space and use an orthogonal matrix $\gamma_z(x,u)$ depending just on the two types. In (1) use Euclidean discrepancies. The proofs of §§2–4 and §6 are unchanged. The two comparisons with the third index in §3 multiply the two vectors by the same orthogonal matrix because the first indices have the same type. In §4 the matrix at $(u,x)$ equals the one at $(x,x)$, and Euclidean errors are unchanged by that matrix. In this version the types may include any fixed, possibly very large, finite permutation of the vector coordinates. This is used in [finite readings](finite-reading-transport.md).
