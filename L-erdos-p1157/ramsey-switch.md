# Two-colour Latin Ramsey via three adjacent boxes and a walk on a line

**Update.** [Line powers](line-powers.md) removes the one-cell hypothesis when a suitable average of several powers has a gap. [The cube test](intercalate-cube.md) handles near-saturation of intercalates.

[PROOF, local draft] No four-linear counting assumption. The estimates here are finite and allow unbalanced colours. This is a sufficient criterion for a full Latin square, not a proof for all hosts. Compare the single-colour density bound in [half-cap.md](half-cap.md) and the historical identity in [§7.3](attack-log.md).

## 1. Three opposite cells

Let $L:X\times Y\to Z$ be a full Latin square of order $n$, with a sign $f=\pm1$ on every edge $(x,y,L(x,y))$. Write $f_{XY},f_{YZ},f_{XZ}$ for its three projections, so for example $f_{YZ}(y,z)$ is the colour of the unique edge containing $y,z$. Sample $x,y,z$ independently uniformly, and let
$$
L(x',y)=L(x,y')=z,\qquad z'=L(x,y).
$$
Use the six signs
$$
\begin{aligned}
a&=f_{YZ}(y,z), & b&=f_{XZ}(x,z), & c&=f_{XY}(x,y),\\
A&=f_{YZ}(y',z'), & B&=f_{XZ}(x',z'), & C&=f_{XY}(x',y').
\end{aligned}
$$
In the box at pivot $x$ the matched signs are $b,c$ and the remaining signs are $a,A$. The other two boxes follow by permutation. Let $m_X=\Pr(a=b=c=A)$ and define $m_Y,m_Z$ similarly. Each includes the $1/n$ trivial probability. In any one orientation a fixed four-edge configuration has bounded multiplicity, since specifying two ordered matched edges recovers the sample.

Write $\ell_X=\mathbb E bc\ge0$, the mean squared line bias at $x$, and similarly for $\ell_Y,\ell_Z$. Let
$$
r_X=\mathbb E aA=\langle f_{YZ},A_X f_{YZ}\rangle,
\qquad d_Z=\mathbb E AB .
$$
Here $A_X$ averages the unweighted involutions $(y,z)\mapsto(y',z')$ over $x$. Inner products are normalized. The line operator representing $d_Z$ is different and is given in §3.

## 2. A finite inequality

Put $g=abc$, $e_X=\Pr(A=g)$ and similarly for $B,C$. The event in $e_X$ is even sign parity of the four-cell box, including all $2+2$ splits. Then
$$
2e_X=8m_X-r_X-\ell_X-2\ell_Y-2\ell_Z . \tag{1}
$$
For example expand the monochromatic indicator as $(1+\sum_{i<j}f_i f_j+abcA)/8$. The six pair expectations are $r_X,\ell_X$ and two copies each of $\ell_Y,\ell_Z$, since the involution at $x$ replaces $a$ by $A$ and interchanges $b,c$. The quartic expectation is $2e_X-1$, giving (1).

Both $A$ and $B$ equal $-g$ unless their respective parity tests fail. Thus $1-d_Z\le2e_X+2e_Y$. Equivalently
$$
\boxed{8(m_X+m_Y)\ge
1-d_Z+r_X+r_Y+3\ell_X+3\ell_Y+4\ell_Z.} \tag{2}
$$
The exact slack of (2) is $4\Pr(A=B=g)$. Also summing the three pairwise disagreements among $A,B,C$ gives at most two, and
$$
\Pr(A=B=C)\ge1-e_X-e_Y-e_Z. \tag{3}
$$
If the three $r_i$ are bounded below by $-o(1)$ and the colouring has few monochromatic boxes, the map $(x,y,z)\mapsto(x',y',z')$ must therefore send almost every independent triple to a triple with monochromatic projected pairs. Under independent uniform sampling that target has mass $(1+\ell_X+\ell_Y+\ell_Z)/4$. Here all three $\ell_i=o(1)$ by (1). Thus the output distribution must be far from uniform.

## 3. Averaging the squares of relative permutations

Let $H_z:X\to Y$ give the matching of $z$, with signs $f_z(x)=f_{XZ}(x,z)$. For a fixed $w$ set
$$
D_w h(u)=\mathbb E_z h((H_z^{-1}H_w)^2 u).
$$
This doubly stochastic operator need not be symmetric. Only its symmetric part enters the quadratic form. There is an exact identity
$$
d_Z=\mathbb E_w\langle f_w,D_w f_w\rangle. \tag{4}
$$
Indeed condition on $z'=w$ and the original $z$. Then $x$ is uniform, $y=H_w x$, $y'=H_z x$, and $x'=p x$ with $p=H_z^{-1}H_w$. Thus $A=f_w(p^{-1}x)$ and $B=f_w(p x)$. Changing variables proves (4).

**Criterion.** Suppose $r_X\ge-\alpha_X$, $r_Y\ge-\alpha_Y$ for the signs being tested, and for all but a proportion $\theta$ of the $w$ the symmetric part of $D_w$ has largest eigenvalue off constants at most $1-\gamma$ with $0\le\gamma\le2$. Then
$$
m_X+m_Y\ \ge\
\frac{\gamma(1-\theta)-\alpha_X-\alpha_Y}{8}. \tag{5}
$$
By projecting off the line mean, (4) gives $d_Z\le1-\gamma(1-\theta)+\gamma\ell_Z$. Insert into (2) and discard nonnegative terms. In particular uniform lower spectral bounds on **two** one-cell operators suffice if the gap in (5) beats their total negative part. Subtract $2/n$ to remove trivial samples. A fixed positive right side implies $\Omega(n^3)$ monochromatic configurations in that family. The sign of the eigenvalues on the one-cell side matters, so large positive eigenvalues are allowed.

More generally if a bounded number of steps of the line walk have a gap, one can bound the one-step error without a reversibility assumption. For a stationary chain and real $h$ the mean squared displacement after $k$ steps is at most $k^2$ times that after one step, by telescoping and Cauchy–Schwarz. Thus a gap for the symmetric part of $D_w^k$ gives at least that gap divided by $k^2$ here.

## 4. Examples and a sharp failure of this criterion

For an abelian sum table $L(x,y)=x+y$ the walk $A_X$ is a projection. Indeed the diagonal move on $(y,z)$ has output $(z-x,x+y)$, uniformly distributed on the level of $y+z$ as $x$ varies. Likewise for $A_Y$. In (4) the permutation square is translation by $2(w-z)$, so for odd order $D_w$ is the constant projection. Thus $m_X+m_Y\ge1/8$ for every sign colouring in odd order, an elementary quantitative Ramsey bound. If the group has exponent two then $D_w=I$. Formula (5) loses everything there. In particular one may not infer the line gap just from positivity of the other walks.

For a finite group product table $xy$, still writing $H_z x=x^{-1}z$, the relative permutation is $x\mapsto zw^{-1}x$. Thus $D_w$ averages left translation by the square of a uniform element, independently of $w$. In any nontrivial irreducible unitary representation $\pi$ of dimension $d_\pi$ this average is scalar by centrality, with absolute value at most $1/d_\pi$. To see this without a sign convention on the Frobenius–Schur indicator, its trace is
$$
\mathbb E_g\operatorname{tr}(\pi(g)^2)
=\operatorname{tr}\big(\mathrm{flip}\ \mathbb E_g[\pi(g)\otimes\pi(g)]\big).
$$
The average in brackets projects onto the invariant tensors, of dimension at most one by Schur's lemma. The other two one-cell operators are isomorphic to the group one-cell operator up to inverting and permuting coordinates. Its norm off constants is at most $1/D$ for minimal nontrivial representation dimension $D$ by the two-step computation in [the skew note §5](qh-counterexample.md). Hence (5) gives $(1-3/D)/8$ if $D>3$. The purpose is to illustrate the criterion, not to improve known existence theorems for groups.

## 5. A combinatorial version for an arbitrary host

For fixed $z,w$ overlay their matchings and put $p=H_z^{-1}H_w$. The box parity conditions in the two other orientations say for almost all $u,z,w$ in the small-error case that
$$
f_w(u)f_z(u)f_w(pu)f_z(pu)=-1,\qquad
f_w(u)f_z(pu)f_w(pu)f_z(p^2u)=-1 . \tag{6}
$$
The first box has a common column between the edges $(u,w),(pu,z)$ in the row-symbol projection. The second uses a common row between the two middle edges, with outer endpoints taken in the column-symbol projection. Each samples the corresponding ordered boxes uniformly. Dividing the two equalities gives $f_z(u)=f_z(p^2u)$. The same applies to $f_w$ by reversing the pair of symbols. Equivalently, on any error-free cycle of $p$ both colour strings have period dividing two, and one is constant and the other alternating. There are no error-free odd cycles.

In particular, for each fixed $K$, if a proportion $\eta$ of the uniform $(u,z,w)$ have $u$ on an odd cycle of $p$ of length at most $K$, the first equality alone forces $e_Y\ge\eta/K$. The first test is the column-pivot test. By (1),
$$
8m_Y\ge 2\eta/K+r_Y .
$$
This is useful even when there is no line gap. The cyclic version works in all orderings of the parts. Long cycles might have very few exceptions, so dividing a qualitative error bound by a growing cycle length is not legitimate.
