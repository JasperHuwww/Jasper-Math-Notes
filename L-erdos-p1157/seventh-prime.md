# Dropping the seventh prime from the one-pivot test

[PROOF, provisional hand proof] The argument uses the two different spectral tests of [group crossing](ramsey/group-crossing.md). A large value in the second test forces a row and column approximation on cosets. This rules out the diffuse degree-seven mass that would otherwise be possible in the first test.

## 1. Statement

Both of the following conclusions hold on the family described below, uniformly at any one prescribed pivot in a finite group table.

* Any two-colouring has a positive proportion of ordered monochromatic matched squares.
* Marks of density at least $1/2-\epsilon$ contain a positive proportion of ordered matched squares for some fixed $\epsilon>0$.

The family assumption is that at each of the **three primes $2,3,5$** a Sylow subgroup has a bounded-index subgroup $P$ with a bounded number of generators of $\gamma_3 P/\gamma_4 P$. Bounds are fixed over the family. There is no condition on the Sylow subgroups at seven or above.

More generally it suffices to have the uniform comparison (L) of [adjacent transfer](adjacent-transfer.md) on the $2,3,5$-subgroups of the simultaneous image in degrees through seven. In particular for the universal problem it suffices to treat the three sequences of [four primes §4](four-primes.md) at $2,3,5$, with permutation bases $D_8,C_3,C_5$ respectively. This does not claim (L) on those three sequences, or even at seven. The replacement is specific to the one-pivot application.

## 2. A normal subgroup and a pair of coset projections

Write $G$ for a finite group, $K\lhd G$ for a subgroup with no nontrivial homomorphism to $\{1,-1\}$. Suppose $K$ acts trivially in every irreducible complex representation of $G$ of dimension less than seven. All measures are uniform probability, including on each coset separately. Put $f:G^2\to\{1,-1\}$ and
$$
     R(x,y;i,j)=f(x,y)f(xi,y)f(x,yj)f(xi,yj).
$$
Let $P_x,P_y$ average left multiplication by $K$ in the two starts respectively, keeping $i,j$ fixed. Define
$$
               u=\|P_xP_y R\|_2^2.
$$
Write $a,b$ for cosets of $K$. For each $a$, form the positive trace-one row covariance
$$
           C_a=\mathbb E_y f(\cdot,y)|_a\otimes f(\cdot,y)|_a
                          \quad\text{on }L^2(a).
$$
Use the analogous column covariance $D_b$ on $L^2(b)$. Here a real vector $v$ gives the operator $v\otimes v$ sending $w$ to $\langle w,v\rangle v$. We have
$$
      m_x=\mathbb E_a\operatorname{tr} C_a^2\ge 2u-1,\qquad
      m_y=\mathbb E_b\operatorname{tr} D_b^2\ge 2u-1.             \tag{1}
$$

Indeed $x,xi,y,yj$ are four independent uniform elements. For independent columns $y,y'$ put $F(x)=f(x,y)f(x,y')$. Then
$$
   \|P_xR\|_2^2
       =\mathbb E_{y,y',s\in K} |\mathbb E_x F(x)F(sx)|^2 ,
$$
where only $s$ is drawn from $K$. For fixed $y,y'$ let $z$ be the mass of $F$ on the $K$-invariants under these translations, namely the squared norm of its coset averages. The last second moment over $s$ is at most
$$
                        z^2+(1-z)^2/2\le(1+z)/2.                \tag{2}
$$
In the isotypic decomposition a block of dimension $d$ and squared vector mass $w$ contributes at most $w^2/d$ by Schur orthogonality. Explicitly its coefficient uses a positive matrix of trace $w$ after summing multiplicities, with squared Hilbert-Schmidt norm at most $w^2$. Distinct irreducibles have orthogonal coefficients. Each nontrivial one-dimensional block comes with its distinct conjugate of the same mass because $F$ is real and $K$ has no sign character. The two together cost half the square of their combined mass. This proves (2). Finally
$$
             \mathbb E_{y,y'} z
              =\mathbb E_a\mathbb E_{x,x'\in a}
                       (\mathbb E_y f(x,y) f(x',y))^2=m_x .
$$
Use $\|P_xR\|_2^2\ge u$ and transpose to get (1).

Choose real unit top eigenvectors $v_a,w_b$ of $C_a,D_b$. On each $a\times b$ project $f$ onto $v_a\otimes w_b$ as a function of the two inputs. Write $f_0(x,y)=c_{ab}v_a(x)w_b(y)$ for the result, with $|c_{ab}|\le1$. The row and column projections commute on this rectangle. Each top eigenvalue dominates the sum of squares of all eigenvalues of the covariance because the trace is one. Consequently
$$
               \|f-f_0\|_2^2\le 2-m_x-m_y\le4(1-u).            \tag{3}
$$
No boundedness assertion on the individual vectors is required.

## 3. Dispersion over the normal subgroup

Use the interchange operator
$$
          Mf(x,y)=\mathbb E_t f(xt,yt^{-1}).
$$
On irreducible right factors $\pi,\rho$ this is zero unless they are identical in fixed unitary models, in which case it is interchange divided by their dimension. Let $h$ be the orthogonal projection of $f$ onto the negative summands of dimensions two through seven, and $W=\|h\|_2^2$. Group the summands of $h$ by the conjugation orbit $o$ of irreducibles of $K$ occurring in $\pi|_K$. This is a single orbit since the sum of its isotypic spaces is $G$-invariant. Denote the grouped vectors by $h_o$.

Put
$$
                         z_*=\max_o\|h_o\|_2                     \tag{4}
$$
with empty maximum zero. We claim the finite estimate
$$
                       W\le 4(1-u)+2z_* .                        \tag{5}
$$
For each coset $a$ let $\alpha_a(o)$ be the sum of squared norms of the projections of $v_a$ onto the right $K$-types in $o$. Define $\beta_b(o)$ from $w_b$ in the same way. These are probability vectors. Each $h_o$ restricted to $a\times b$ uses only types in $o$ in **both** variables, since restriction to these cosets intertwines right $K$-translations. The projection of $f_0$ onto the tensor product of the two orbit spaces there has squared norm $|c_{ab}|^2\alpha_a(o)\beta_b(o)$.

Consequently, by independence of the two cosets and Cauchy,
$$
  |\langle f_0,h\rangle|
       \le \sum_o \|h_o\|_2
              \sqrt{(\mathbb E_a\alpha_a(o))(\mathbb E_b\beta_b(o))}
       \le z_* .
$$
Here no uniform bound on the number of types in either top eigenvector is needed. By (3),
$$
      W=\langle f,h\rangle\le\sqrt{4(1-u)W}+z_*
                      \le 2(1-u)+W/2+z_* ,
$$
giving (5).

## 4. Spectral contradiction

Write $p$ for the probability of a monochromatic square for independent uniform $x,y,g$ and the positions $(x,y),(xg,yg),(x,yg),(xg,y)$. Write $e$ for the probability of positive sign product. By expanding the monochromatic indicator, the four adjacent correlations and matched correlation are nonnegative in mean. The remaining correlation is $\langle f,Mf\rangle$. Therefore
$$
              2e\le 8p-\langle f,Mf\rangle
                    \le 8p+1/8+W/56+(5/14)z_*^2 .               \tag{6}
$$
Indeed all the dimensions below seven in $h$ have the trivial $K$-type, and their squared mass is at most $z_*^2$. Charge their excess over $1/7$ at most $1/2-1/7=5/14$. At dimension seven use $1/7=1/8+1/56$.

For $UR(x,y;i,j)=R(x,y;j,i)$ put $R_\pm=(R\pm UR)/2$. The identities in [group crossing §§2,7](ramsey/group-crossing.md) give
$$
    (1-2e)^4\le\langle R,MUR\rangle,\qquad
                  \|R_+\|_2^2\le3e-6e^2+24p .                   \tag{7}
$$
Here $M$ acts on starts alone. In detail the first form is the fourth trace moment of the square sign at a fixed matched label, averaged over that label, and the second norm is the probability of a positive product on a triangle in the same sign matrix. The positive edges of that matrix with equal matched colours cost at most $2p$ since the alternating probability is at most $p$ by the adjacent correlations. Its positive triangle density is at most $6p$, giving the second bound by inclusion-exclusion.

The projection $P_xP_y$ commutes with $M,U$. On its range the upper spectral bounds for $M,-M$ are $1,1/2$. Off its range both are at most $1/7$ because all smaller-dimensional representations are trivial on $K$ and $K$ is normal. Applying the first range bounds to $R_+,R_-$ respectively gives
$$
 \langle R,MUR\rangle
      \le \tfrac12u+\tfrac12\|R_+\|_2^2+\tfrac17(1-u)
      \le \tfrac12+\tfrac12(3e-6e^2)-\tfrac5{56}W+\tfrac5{28}z_*+12p, \tag{8}
$$
using (5). This improvement costs no extra factor for the direction variables.

Set $F(e)=(1-2e)^4-\tfrac12-(3e-6e^2)/2$. This convex polynomial has value $17/4096$ and derivative $-415/64$ at $e=1/16$. By (6), $e-1/16\le W/112+(5/28)z_*^2+4p$. Substitute this into the tangent lower bound for $F(e)$ and use (7)–(8) for the upper bound. This gives
$$
       \boxed{\quad \frac{17}{4096}+\frac{225}{7168}W
              \le \frac{607}{16}p+\frac5{28}z_*+
                                   \frac{2075}{1792}z_*^2 .\quad} \tag{9}
$$
In particular $p\le 3\cdot10^{-6}$ implies $z_*>1/50$, for every choice of $K$ satisfying §2. The difference between $17/4096$ and the two orbit terms at $1/50$ is $83/716800$.

## 5. The seventh Sylow subgroup

Take a Sylow seven-subgroup $S\le G$ and let $K$ be the normal closure of $[S,S]$. It is generated by elements of odd order and has no nontrivial sign character. Every representation of degree less than seven restricts to a sum of linear characters on $S$, by the elementary $p$-group degree argument in [four primes §4](four-primes.md). Thus $K$ meets all requirements in §2.

Suppose now that $p=o(1)$. Choose one orbit $o$ maximizing $\|h_o\|_2$. We can assume it occurs, and take a representative $\pi$ of degree at most seven with that orbit. Put $N=K\cap\ker\pi$. Every irreducible $\sigma$ used in $h_o$ kills $N$ since its restriction to $K$ has the same set of types as $\pi|_K$. Let $B$ be the simultaneous image of $G$ in the representations of degrees through seven killing $N$. The function $h_o$ is a function of the two $B$-coordinates. This follows also by averaging the right action of $\ker(G\to B)$ on each variable.

The image of $S$ in $B$ has an abelian subgroup of bounded index. In $\pi(S)$ choose an abelian subgroup of bounded index by the monomial description, using diagonal matrices. Let $S_0$ be its preimage in $S$. Then
$$
             [S_0,S_0]\ \le\ [S,S]\cap\ker\pi\ \le\ N.
$$
This single representation suffices even if there are arbitrarily many representations with orbit $o$. Intersecting with conjugates of the image of $S_0$ gives the same bounded-index conclusion in every seven-subgroup of $B$.

Under the comparison hypothesis of §1, all $2,3,5$-subgroups of $B$ have (L) since $B$ is a quotient of the simultaneous image and (L) descends to quotients. One takes Sylow subgroups of preimages. We include degree one in the simultaneous image throughout. Under the concrete layer hypothesis of §1 one gets the same conclusion directly by [third layer §§3–4](third-layer.md), applied only at these three primes. Thus [adjacent transfer §§3–5](adjacent-transfer.md) gives (L) on $B$ and
$$
                      \|\mathbb E(f\mid B^2)\|_2=o(1).
$$
The complete group table is a full Latin lift of $B$. In particular the maximizing $\|h_o\|_2$ tends to zero, contradicting (9). If $h=0$ on a subsequence then (9) already contradicts $p=o(1)$.

This proves the two-colour assertion. For the strict half bound use [local flips §5](local-flips.md) on any contrary sequence. Reordering the axes of a group table gives the same convention after inversions and relabelling. The at most $|G|^2$ trivial ordered squares and multiplicity at most four on the other four-sets give the cubic assertions on distinct sets spanning at most seven points.

## 6. Scope

The argument requires conditional balance on a quotient which can depend on the colouring. It never uses conditional balance on the full joint image through degree seven. In particular it does not yield a positive-density square theorem or (L) for general seven-groups. The local spectral argument of §§2–4 works without any hypothesis on how $K$ is constructed.

## 7. Local checks

[DATA] [Checker](code/check_codex_seventh_prime.py) verified the finite covariance and moment bounds on 39998 ordered column or row pairs in Heisenberg groups over the fields of three and five elements. It computed the joint projection independently by averaging four-cycle sums for simultaneous translations. It also checked the product-vector estimate on 9321 coset pairs in three, five and seven, using central characters. The latter checks use complex arithmetic at tolerance $10^{-10}$. The tangent and coefficients of (9) use exact rational arithmetic, including 1001 tangent tests. The nontrivial sign on $C_2$ fails (2), a negative control for the no-sign hypothesis. The spectral contradiction and the uniform transfer remain hand proofs.
