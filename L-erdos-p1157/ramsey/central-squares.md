# Common central translations in binary group tables

[PROOF, provisional hand proof, priority independent review] This is a fixed-pivot density theorem for marks that may depend arbitrarily on the **whole** central sum in each projected pair of fibres. It includes the [majority example](majority-interchange.md), but does not require bounded adaptive complexity. The ambient group need not be a direct product.

## 1. Statement

Let $Z$ be an elementary abelian central subgroup of a finite group $G$ with $V=G/Z$ elementary abelian, both over $\mathbb F_2$. Let $A\subseteq G^2$ be invariant under
$$
                      (x,y)\mapsto(xz,yz),\qquad z\in Z .
$$
For
$$
    d(A)\ge 1/3- 5\cdot10^{-12}
$$
the probability of a marked common-step square is bounded below by an absolute positive constant, including the identity step. In particular any three-colouring invariant under these translations has cubic supersaturation on distinct four-sets at the given pivot as $|G|\to\infty$. The binary endpoint groups in [word flows (6)](../word-flows.md) satisfy the group hypothesis. No conclusion for arbitrary three-colourings is claimed.

The proof uses a strict bound for differences from a quadratic graph and a selection argument that fixes one *actual* matched label coordinate throughout a grid. The linear part of the quadratic map need not vanish.

## 2. A strict estimate for quadratic differences

For binary vector spaces $U,Z$ let $q:U\to Z$ have $q(0)=0$ and bilinear polarization. On $D=U\times Z$ with its uniform probability measure write
$$
             M f(u,z)=\mathbb E_t f(u+t,z+q(t)).
$$
For every indicator $f$ of mean $p\ge1/3-10^{-11}$ we have
$$
                       \langle f,M f\rangle>10^{-11}.              \tag{1}
$$

The eigenvalues at the characters are the means of signs $(-1)^{Q(t)}$ with $Q(t)=\xi(t)+\lambda(q(t))$. The polarization is alternating of even rank $2j$ (split off nonsingular binary planes in succession). Squaring the mean and differencing with increment $h$ gives the average of $(-1)^{Q(h)}$ times the indicator that $h$ belongs to the radical, since the nontrivial linear characters average to zero. On the radical $Q$ is linear. Therefore the eigenvalues are $0,\pm 2^{-j}$, with only zero and $+1$ possible at rank zero.

The characters at eigenvalue $-1/2$ form a sum-free set. Each takes value $-1$ on three quarters of the steps, so the product of any two has nonnegative mean on the steps. Thus for the orthogonal projection $P$ onto this eigenspace,
$$
                              \mathbb E(Pg)^3=0                   \tag{2}
$$
for every real $g$, by character orthogonality.

Put $g=f-p$ and $r=\|g-Pg\|_2$. The remaining eigenvalues are at least $-1/4$, so
$$
         \langle f,M f\rangle\ge p(3p-1)/2+r^2/4 .                \tag{3}
$$
If (1) fails, then $p<0.34$ and $r^2\le6\cdot10^{-11}<10^{-10}$. Here $p(3p-1)/2$ is increasing in the relevant interval and its lower endpoint value exceeds $-5\cdot10^{-12}$.

It is important that (2) uses a third moment, whereas (3) gives only $L^2$ control. Set
$$
    C=(M-I)(M-I/2)/(3/2),\qquad T_j=C(-2M)^j .
$$
These operators fix the $-1/2$ eigenspace. They kill the eigenvalues $1,1/2$, and the remaining multipliers of $T_j$ have modulus at most $2^{-j}$ on the complement of $P$. Indeed $|C(t)|\le1$ for $|t|\le1/4$. Hence $T_jg\to Pg$, and
$$
 \|(T_{j+1}-T_j)g\|_2\le 3\cdot 2^{-j} r,\qquad
 \|(T_{j+1}-T_j)g\|_\infty\le6\cdot2^j .
$$
The second bound uses $\|C\|_{\infty\to\infty}\le2$ and $\|g\|_\infty\le1$. Also $\|T_0g-g\|_2\le2r$ and $\|T_0g-g\|_\infty\le3$. Interpolate by $\|v\|_3^3\le\|v\|_2^2\|v\|_\infty$ and sum the differences to get
$$
          \|g-Pg\|_3
             \le\left(12^{1/3}+\frac{54^{1/3}}{1-2^{-1/3}}\right)r^{2/3}
             < 22 r^{2/3}\quad (r>0).
$$
For $r=0$ the difference vanishes. Thus $\|g-Pg\|_3<0.011$. By Hölder, (2) and $\|g\|_3\le1$,
$$
 |\mathbb E g^3|\le0.011(1+1.011+1.011^2)<0.034 .
$$
But $p(1-p)(1-2p)>0.06$ in the indicated range, proving (1).

## 3. The law of the two label pairs

Fix a section of $V$ in $G$. For the table $xy^{-1}$ write $a=\overline x$, $d=\overline{xy^{-1}}$, and denote the central coordinate of the **actual** label by $z$. The hypotheses say exactly that the mark is a binary function $F_{a,d}(z)$. Indeed fixing $a$ and the label leaves a single simultaneous $Z$-orbit. Put $p_{a,d}=\mathbb E_z F_{a,d}(z)$.

The square of a lift of $h\in V$ belongs to $Z$ and is independent of the lift. Call it $q(h)$ in additive central notation. Since commutators are central, the polarization of $q$ is the commutator of the two lifts, hence bilinear. In a square with step $g$ projecting to $h$, the two actual cross labels are $xg^{-1}y^{-1}$ and $xgy^{-1}$. They both project to $d+h$ and differ by $q(h)$.

For independent uniform starts and step, $a,d,h,z$ are independent uniform on their spaces. Given $x,y,h$, the central coordinate $w$ of the first cross label is uniform by the central choice of $g$. Consequently the exact marked probability is
$$
 Q=\mathbb E_{a,d,h,z}
       F_{a,d}(z)F_{a+h,d}(z)\, U(a,h,d+h),                       \tag{4}
$$
where
$$
       U(a,h,b)=\mathbb E_w F_{a,b}(w)F_{a+h,b}(w+q(h)).
$$
The use of $d+h$ instead of $d$ in (4) matters. One cannot apply (1) directly to the four factors at fixed $d$.

## 4. Pinning the matched coordinate and changing the projected label

Write $\sigma=10^{-11}$ and
$$
          E_z=\{(a,d): p_{a,d}\ge1/3-\sigma,\quad F_{a,d}(z)=1\}.
$$
The mean density of $E_z$ is at least $\sigma/2$ by the hypothesis, since the discarded pairs contribute at most $1/3-\sigma$ to $d(A)$.

Fix $k=38$ so $2^{-k}<\sigma/2$. Draw independent uniform $z,a_0,d_0$ and a uniform linear map $\theta:\mathbb F_2^k\to V$. The event
$$
       \mathcal E=\{(a_0+\theta u,d_0+\theta v)\in E_z
                          \quad\text{for all }u,v\in\mathbb F_2^k\}
$$
has probability at least a constant $\gamma>0$ depending only on the displayed fixed parameters. This follows from the abelian homomorphism counting lemma of [adaptive fibres §2](adaptive-fibres.md), using the maps from $V^k$ to $V^2$ given by the coefficient lists $(u,v)$, then Jensen or a density threshold in $z$. It uses [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6). The map need not be injective.

On $\mathcal E$ fix any $v'$ and set $b=d_0+\theta v'$. Apply (1) to the function $(u,w)\mapsto F_{a_0+\theta u,b}(w)$ and the map $q\circ\theta$. Every slice has density at least $1/3-\sigma$. Dropping $t=0$ costs at most $2^{-k}$ in the full denominator. Therefore
$$
 \mathbb E_{u,t}1_{\{t\ne0\}} U(a_0+\theta u,\theta t,b)>\sigma/2.
$$
For each $u,t$ here take the **matched** projected label $d=b+\theta t=d_0+\theta(v'+t)$. Both matched factors in (4) are one by $\mathcal E$ at the same $z$. For fixed $u,v',t$ with $t\ne0$, before imposing $\mathcal E$ the triple $(a_0+\theta u,b+\theta t,\theta t)$ has the independent uniform law, also independent of $z$. Thus the expectation of the last display multiplied by $1_{\mathcal E}$ is bounded above by $Q$, by nonnegativity in (4). This proves $Q\ge\gamma\sigma/2$. No step was asserted uniform after conditioning.

Finally exclude the identity step at cost $1/|G|$. Every four distinct cells have at most four ordered descriptions and span at most seven points, so the count is $\Omega(|G|^3)$. This proves §1.

## 5. Exact relation with quadratic graph differences

For any fixed density threshold $\alpha\in[0,1)$ compare the following properties. In both of them a positive bound is required at every fixed $\delta>\alpha$, uniformly in the dimensions.

1. For the invariant marks in §1 of density at least $\delta$, the common-step probability has a positive lower bound.
2. On the additive group $U\times Z$, every indicator of density at least $\delta$ has $\langle f,M f\rangle$ bounded below for all maps $q$ of §2.

They are equivalent. Given 2 take a density strictly between $\alpha$ and $\delta$, let $\sigma$ now be its positive lower bound, and take $k$ so large that $2^{-k}<\sigma/2$. Apply §4 with the intermediate threshold in $E_z$ and the new $k$. The mass of $E_z$ averaged in $z$ is at least the difference of the two density thresholds. This yields 1. In the converse direction choose a bilinear map $B:U^2\to Z$ with $B(t,t)=q(t)$, assigning all mixed terms to the upper triangular positions and all linear terms to the diagonal in binary coordinates. Existence also follows by expanding $q$ successively using its polarization. Make the group
$$
      (a,z)(b,w)=(a+b,z+w+B(a,b)).
$$
Bilinearity gives associativity, squaring gives $q$, and the central kernel and quotient have the required exponents. Set $F_{a,d}(z)=f(a,z)$ for every $d$. This preserves density. Dropping the matched factors from (4) gives $Q\le\langle f,M f\rangle$, proving 2.

There is a single sequence for 2. Take $U=\mathbb F_2^m$, $Z_0=\mathbb F_2^{\binom m2}$ and $q_0(t)=(t_i t_j)_{i<j}$. Identify the first coordinates with the diagonal of a symmetric binary matrix. A step is now addition of $tt^{\mathsf T}$. For any $q$ the map $t\mapsto(t,q(t))$ is the image of this universal step by a linear map $L:U\times Z_0\to U\times Z$. If $L$ is not onto, restrict $f$ to a densest coset for the existence assertion. For uniform positive probability, use all cosets of density at least $(\alpha+\delta)/2$. Their total mass is at least $(\delta-\alpha)/2$, and the uniform step stays in each coset. Pulling back from any such coset by the affine version of $L$ preserves that conditional probability. The reverse implication uses the universal instance. The same threshold applies to differences $S\times S$ of arbitrary binary matrices via the inclusion of symmetric matrices in all matrices and its linear retraction, using the same coset argument.

For the universal additive sequence the positive probability assertion above $\alpha$ is also equivalent to **existence** of a nonzero step above $\alpha$ for all sufficiently large $m$. In one direction discard $t=0$. In the other choose a fixed dimension $k$ forcing existence at the intermediate density. Pull back to the symmetric $k$-by-$k$ matrices by $X\mapsto Y+L X L^{\mathsf T}$ with independent uniform symmetric $Y$ and independent uniform rectangular binary matrix $L$ of size $m$ by $k$. The expected density is the original density. With probability at least $(\delta-\alpha)/2$ the intermediate threshold holds, so some pair $X,X+tt^{\mathsf T}$ works for $0\ne t\in\mathbb F_2^k$. For each fixed pair the first image is uniform independently of $L$, and $Lt$ is uniform. Sum over the bounded list of pairs. No injectivity of $L$ is needed.

## 6. Consequences and literature boundaries

* In a family of subsets of $[m]^2$ of density at least $1/3-10^{-11}$, a uniform member of the ambient cube and a uniform subset $S\subseteq[m]$ give two members related by symmetric difference $S\times S$ with probability greater than $10^{-11}$. This follows directly by applying (1) on the cosets of symmetric matrices, with a threshold adjustment if needed. More directly, pass to the product with an auxiliary uniform unused coordinate for the nonsymmetric complement and use the exact same spectral proof of §2. The operator is $M$ tensored with identity. Its eigenvalue set and the sum-free statement are unchanged.
* For simple graphs on $[m]$ at the same density threshold, uniform symmetric difference with the complete graph on a uniform $S$ gives two members with probability greater than $10^{-11}$. Use a mark ignoring the diagonal coordinates in §2. The empty difference has probability $(m+1)2^{-m}$, so for large $m$ there is a nonempty clique difference. We do not infer a converse from the loopless graph assertion to the version including the diagonal.
* [Alon, Graph-Codes, §§1.1–1.2](https://web.math.princeton.edu/~nalon/PDFS/graphcodes5.pdf#page=2) discusses the family of cliques and gives a sharp codimension result for **linear** families in Theorem 1.6. [Karam, §§1–2](https://arxiv.org/pdf/2408.15144#page=3) studies powers of sets and obstructions when the support is restricted to few intervals. The present argument uses all subsets and arbitrary families. The pair satisfies a symmetric difference condition, without requiring inclusion of one member in the other. We have no priority claim, no conclusion at arbitrary positive density, and no implication for a prescribed fixed clique size.

[DATA] [Checker](check_central_squares.py), seed 11571015, verified the numerical estimates by exact rational arithmetic. It enumerated all 33,866 binary quadratic forms with zero constant term in dimensions one through five, including their linear terms. All 25,300 ordered pairs of forms at mean $-1/2$ passed the nonnegative product-mean test. It compared (4) to direct group multiplication on 160 random bilinear instances with 2,260,992 ordered samples. Replacing the crossed projected label $d+h$ by $d$ gave incorrect totals on 147 instances.

## 7. A noisy reading and the link conclusion

The orbit condition in §1 can be weakened pointwise. Mark an orbit if a specified colour occupies at least $3/4+\epsilon$ of its cells under simultaneous central translation, for fixed $\epsilon>0$. If the marked orbits have density at least $1/3-5\cdot10^{-12}$, apply §1 to their union. For every successful square choose a further uniform simultaneous central shift of both starts, keeping the step. Centrality makes this the same shift of all four cells. Each cell now has the specified colour with probability at least $3/4+\epsilon$, so their intersection has probability at least $4\epsilon$. The overall starting law is unchanged. This costs a factor depending on $\epsilon$, with no smallness requirement relative to the constant obtained by removal.

In a three-colouring, it suffices that at least $1-15\cdot10^{-12}$ of all orbits have **some** colour at this occupancy. Choose a colour by averaging the marked orbit densities. This condition allows up to nearly a quarter of the input cells on every good orbit to vary, with arbitrary correlations. It imposes a restriction on the colouring, even on a full group table.

For a partial $S(t,r,n)$ under the group chart and link multiplicity assumptions of [adaptive words §7](adaptive-words.md), suppose on $\Omega(n^{t-2})$ links the chart group has the central extension form, and the preceding orbit supply holds on the chart with unselected cells counted as missing. Both starts in the group table are separate roles and the third role reads the actual group label. After selecting one common colour on a positive fraction of links, the same count gives $\Omega(n^{t+1})$ monochromatic four-block sets of span at most $4(r-t)+t+1$. The argument uses the one-to-one selection of cells and blocks and the bounded number of possible link roots. In particular it does not assert such an orbit supply on arbitrary Steiner designs.
