# Four translated copies from partially shared Fourier spectra

[Proof modulo finite vector Ramsey, provisional, priority independent review]

## 1. Statement

Use the hypotheses of [raw slot count §1](raw-slot-count.md), allowing also the assignment law of §8 there. The conclusion through **63 colours** of §7 holds under the following alternative condition for unbounded abelian groups. For each fixed sufficiently small cutoff $\theta_T>0$ the difference supports on the lines have uniformly approximable Fourier expansions in $L^2$. Precisely, for each $\epsilon>0$ there is $r=r(\theta_T,\epsilon)$ such that for each of these supports $T$, for each ordered pair and colour, there is a list of at most $r$ characters satisfying
$$
          \sum_{\chi\ {\rm outside\ the\ list}}
                     |\widehat{1_T}(\chi)|^2\le\epsilon^2 .       \tag{1}
$$
Use normalized coefficients. The list can be entirely different on every line. For §8 require uniformity on the induced systems after fixing the assigned data. The constant in the cubic conclusion can depend on the bounds in (1). For example arbitrary preimages of sets in quotients of bounded order satisfy this condition without requiring common quotients. The bounded-list hypothesis of raw slot count §7 and (1) are separate sufficient conditions.

We give a packing lemma first. Its input consists only of one subset of $G$ at each nonzero direction of a large binary vector space, and four offsets per quotient line, with small signed intersections. All of these data can vary with the system.

## 2. Selecting three lists

Fix $0<\epsilon<1$, $r\ge1$ and a positive integer $m$ with $1/m\le\epsilon$. For every nonzero vector $s$ in a binary space $E$ choose a list of at most $r$ **distinct** characters containing all those used in (1) for $T_s$. Include their inverses, removing repetitions and increasing $r$ by at most a factor two. Use this new $r$ throughout and sort each list by any fixed rule. Put $f_s=1_{T_s}$. Record at each direction the list length, its complex Fourier coefficients rounded with complex error at most $\epsilon/\sqrt r$, and the truth values of all relations
$$
                \chi_{s,p}=\prod_q \chi_{s,q}^{e_q},
                         \qquad |e_q|\le m ,                     \tag{2}
$$
using integral exponents. On each line in reduced row order record these three records and all equalities of characters between positions on the three lists, including their two slot indices. Only boundedly many records occur. By finite vector Ramsey, if $\dim E$ is large in terms of these parameters there is a four-space with a common line record. Work in its reduced basis $a,b,c,d$.

The individual records are the same in all three roles. For instance $b$ is in roles 1 and 2 on different lines, and $a+b$ is in roles 1 and 3. Thus lengths and relation records agree on the whole four-space. Put $U=\langle b,c\rangle$, and let $C$ be the list positions constant as characters on $U\setminus\{0\}$. On its line let $i=b,j=c,k=b+c$ in roles 1, 2, 3 respectively.

For **each of the pairs $i,j$ and $j,k$** the only coincidences of characters are at identical indices in $C$. Indeed if position $p$ of role 1 equals position $q$ of role 2 throughout, take a variable $x\in U\setminus\{0\}$ and the line with reduced rows $x,d$. Then position $p$ is constant on $U\setminus\{0\}$. On the line of $U$, position $q$ at $j$ must equal this same character at position $p$ at $j$, so $q=p$. For a coincidence between roles 2 and 3 use the fixed vector $w=a+b+c+d$. For every such $x$, the line through $w,x$ has $x$ in role 2 and $w$ in role 3. In fact $w+x$ has first pivot and a zero in the pivot column of $x$. This again forces constancy and equality of the indices. It is important that **roles 1 and 3 may share other characters**. Equality of first pivot is an example of a relation special to that pair.

Write $\Gamma$ for the characters at indices in $C$. By (2), any character on one of our three lists that is a product of the elements of $\Gamma$ with all exponents of magnitude at most $m$ belongs to $\Gamma$. Indeed the corresponding relation holds with the same indices on the other two lists, so its value is constant. This deals with possible relations of small order in the ambient group.

## 3. One common positive convolution

There is a probability kernel on $G$ whose Fourier multiplier $\lambda$ takes values in $[0,1]$, is at least $1-1/m$ on $\Gamma$, and vanishes on the other listed characters in all three lists. Let $\mu$ on the dual group be the law of the product of the characters in $\Gamma$ to independent uniform exponents in $\{0,\ldots,m-1\}$. Use the kernel with density
$$
                      \left|\sum_\chi\sqrt{\mu(\chi)}\chi(x)\right|^2
$$
with respect to uniform measure. Its mean is one. Its multiplier at $\psi$ is the sum of $\sqrt{\mu(\chi)\mu(\chi\psi)}$ over $\chi$. This lies between zero and one and is invariant under inversion. Shifting one exponent by one changes the law by total variation at most $1/m$, so for a generator this sum is at least $1-1/m$ by comparison to the sum of minima. The support of the multiplier is contained in the products tested in (2). This construction includes the case of no generators, with the point mass on the trivial character in the dual.

Let $F_s$ be the convolution of $f_s$ with this kernel, $s=i,j,k$. These functions take values in $[0,1]$. They have pairwise $L^2$ distances at most $4\epsilon$ by Parseval. The common slots have total coefficient distance at most $2\epsilon$ by rounding and each off-list tail costs at most $\epsilon$. For either pair involving $j$, the mean of the product of any translates of the two functions, allowing reflections independently, differs from that before convolution by $O(\epsilon)$, as follows.

Each list is symmetric, as is the common spectrum $\Gamma$ by the coincidence result for $i,j$. Thus Fourier products with or without reflections use only common frequencies or at least one off-list coefficient. For the common terms $1-\lambda^2\le2/m$, giving an error at most $2/m$ by Cauchy. The other terms cost at most $2\epsilon$ by Cauchy on the two tails. This proves the claimed product comparison.

For pairs not involving $j$ we retain a different inequality. If two translated or reflected indicators have intersection measure at most $\zeta$, then after the common convolution the integral of the positive part of their sum minus one is at most $\zeta$. This is Jensen, since the nonnegative kernel has mass one and commutes with translations and reflection. This step requires no comparison of products.

## 4. Four functions in two pairs

Suppose on every line the signed translated sets in [four lift spectrum (1)–(2)](four-lift-spectrum.md) have pairwise intersection measures at most $\zeta$, for a single choice of offsets $\beta_0,\beta_i,\beta_j,\beta_k$ per line. Apply §§2–3 to the selected line and replace the three smoothed functions by $F=F_j$ at $O(\epsilon)$ cost in product means and in positive-part estimates. Define
$$
         V_s(x)=F(x-\beta_s)\quad(s=i,j,k),\qquad
         V_0(x)=F(-x+\beta_0).
$$
For each of the six pairs the integral of the positive excess of the sum over one is $O(\epsilon+\zeta)$. For the four **cross pairs** between $\{i,k\}$ and $\{j,0\}$, the product mean is also $O(\epsilon+\zeta)$.

To check the indices, for $s,t$ both nonzero, the unflipped triangle gives $F(x+\beta_s),F(x+\beta_t)$. Replacing $x$ by $x-\beta_s-\beta_t$ yields the desired unordered pair. For $s,0$, the triangle omitting one of the other directions, say $t$, gives $F(x+\beta_0),F(-x-\beta_s)$, using the original lists **at the two directions different from $s$**. Replace $x$ by $x-\beta_0-\beta_s$. Thus the two estimates that might use the extra coincidences of $i,k$ occur precisely at pairs $i,k$ and $j,0$.

Put $A=V_i+V_k$, $B=V_j+V_0$. Then $\mathbb E AB=O(\epsilon+\zeta)$ and
$\mathbb E[(A-1)_++(B-1)_+]=O(\epsilon+\zeta)$. For $A,B\in[0,2]$,
$$
          A+B\le1+AB+(A-1)_++(B-1)_+ .
$$
This follows by considering the sign of $(1-A)(1-B)$. Consequently
$$
                   4|T_j|_G=\mathbb E(A+B)
                                      \le 1+O(\epsilon+\zeta).    \tag{3}
$$
All implicit constants in this section are absolute. No use was made of uniform approximation of the individual functions by a common translate.

## 5. Transfer to the role estimate

In [raw slot count §2](raw-slot-count.md) choose the dimension of $W$ large enough for §2 above on the quotient by the selected target, in place of nine. For each fixed stage use the list bound for $\theta_T$ and the desired $\epsilon$ before choosing the dimension and the larger vector Ramsey number for the line records. The same double counting works in any fixed dimension $d$ since a three-space lies in $O_d(M^{d-3})$ of the $\Theta_d(M^d)$ such spaces. Require the total errors across this fixed list as small as needed, including a uniform $o(\theta_T)$ normalized loss under directed-support removal. Then send $\epsilon,\theta_T\to0$ by diagonal selection. All sizes and joint probabilities in that argument are uniform over their roles since their rounded records coincide. No estimate uniform in a growing number of tests is invoked.

In the original group (3) gives $t\le1/4$. The small-index argument of raw slot count §4 still applies. In the index-two case translate the letters and offsets into the subgroup as in §5 there, using the original difference supports on each spoke with their own translations, and restrict to the subgroup. Condition (1) survives translation and restriction to a coset of index two. Indeed the restriction of the approximating Fourier polynomial has at most the original number of characters, and the $L^2$ error increases by at most $\sqrt2$. Orthogonal projection onto their span can only improve the approximation. Choose the initial dimension large enough to cover this case as well. Applying (3) inside the subgroup gives $2t\le1/4$. Hence all three numerical bounds of raw slot count §7 apply, proving §1.

This leaves open the case of many varying supports with diffuse Fourier expansions. The small-error assumption in (1) is on the total squared tail, not on the maximum coefficient outside the list.

## 6. A tight local example and tests

Over $G=\mathbb F_2^3$ with coordinates $(x,y,z)$ take
$$
      T_i=\{x=y=0\},\qquad T_j=\{x=z=0\},\qquad
      T_k=\{x=0,\ y=1\}.
$$
Use offsets $\beta_i=\beta_k=0$ and $\beta_0=\beta_j=(1,0,0)$. All signed intersections vanish. Projecting each function to $x$ gives $F=\tfrac12 1_{\{x=0\}}$. The two exceptional products in §4 both have mean $1/8$ after smoothing. Thus their product comparison can fail even in a tight example. The inequalities involving the positive parts still hold with zero error. This example only concerns one line.

[Finite checker](check_shared_frequencies.py) tests the forced equality patterns on all 35 lines of a binary four-space, 3,780 cyclic multipliers with relations, the tight example and 1,680 integral comparisons on groups $C_q\times C_r^2$ allowing the two outside directions to share an additional component. The product and positive-part checks use the group-size denominator throughout.
