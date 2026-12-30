# Crossed pairs at unbounded commutator exponent

[PROOF, provisional, using the elementary part of [horizontal match](horizontal-match.md) and abelian homomorphism counting.] This note concerns **two** positions. For four positions [integer charts](integer-charts.md) still requires elementary commutators. The argument here uses no inverse theorem on a ring or on a field.

## 1. Statement

Fix an odd prime $p$. For any finite $p$-group $G$ of class at most two and $0\le f\le1$ on $G^2$, put
$$
          \mathcal C(f)=\mathbb E_{x,y,g} f(x,y)f(xg,yg^{-1}).
$$
This is the two-crossed-position count for the table with symbol $xy^{-1}$. No upper bound is imposed on the exponents of $G$ or $G'$. We obtain
$$
  \mathcal C(f)=o(1)\quad\Longrightarrow\quad
   \limsup\mathbb E f\le\chi_p
                   <\frac1{2p-1}-\frac1{80p^3}.                    \tag{1}
$$
The number $\chi_p$ defined below is sharp as a limiting threshold for this assertion. The separate bounds $.19818$ for three and $.11101$ for five also hold. We do not prove $\chi_p=\lambda_p^\infty$. The gain in scope over [primitive pivots §2](../horizontal-primitive-pivots.md) comes at the cost of this unknown equality.

For $R=\mathbb Z/p^l$, $l\ge1$, let $V=R^m,Z=\bigwedge_R^2 V$. On $V\times Z$ use the group law
$$
              (r,z)(s,w)=(r+s,z+w+r\wedge s).
$$
Let $A$ be the average over right steps $(h,0)$ for uniform $h\in V$. Define $\chi_p$ as the supremum of limiting indicator densities over all sequences $m\to\infty$ with arbitrary $l=l(m)$ and
$$
                     \mathbb E fAf=o(1).
$$
Subsequences are allowed. There is a sequence attaining the supremum by diagonal selection. We require only vanishing density of adjacent pairs, even on this extremizing sequence.

## 2. Reduction of the group claim

Use the cover argument of [integer charts §9](integer-charts.md) with $V_0$ the untwisted abelian group of $G$, $Z_0=G'$ and $B(x,y)=[x,y]^{1/2}$. The commutator is biadditive and the square root is unique in the odd abelian group $Z_0$. No splitting or exponent assumption is needed. Write the two inputs as $(i,u),(k,v)$ and the step as $(h,t)$. In the crossed law the second pair is
$$
       (i+h,u+t+B(i,h)),\qquad (k-h,v-t-B(k,h)).
$$
Given $q=i+k$, $r=i-k$, $z=2(u+v)$ and $d=2h$, the pairs of central inputs at the two ends are independent uniform on their respective sum fibres by the independent $u,t$. The new readings are
$$
                    q,\quad r+d,\quad z+B(r,d).
$$
Thus the crossed count is exactly the mean over $q$ of horizontal pair counts for the conditional means given these readings. The starting variables and $d$ are independent uniform. Conversely any horizontal indicator on the free ring model is realized by reading $(i-k,2(u+v))$ on that group table. This proves sharpness once the upper implication to $\chi_p$ is shown.

For a proposed counterexample above $\chi_p$ by fixed slack, choose a slice $q$ still exceeding it by half that slack and having vanishing conditional count. Threshold its conditional means at a positive level tending to zero slowly to obtain an indicator of at least the same density up to $o(1)$ and vanishing horizontal count. Choose $l$ large enough to kill $V_0,Z_0$ by multiplication by $p^l$. Map $R^m$ to $V_0$ by a homomorphism $L$ with independent uniform basis images. The map
$$
              (r,z)\mapsto (Lr,(B\circ\textstyle\bigwedge^2 L)z)
$$
is a homomorphism to this cover. Left translate by an independent uniform element before testing the indicator. At each fixed $h\notin pR^m$, $Lh$ is uniform by a unit coefficient and independent of the translated start. The other steps have fraction $p^{-m}$. The expected density is the given density, and the expected count is at most the given count plus $p^{-m}$. Choose a pullback with vanishing count and density above $\chi_p$ by fixed slack, a contradiction. This proves the first inequality of (1). In particular the elementary case gives $\chi_p\ge\lambda_p^\infty$.

## 3. Spectral layers

Use a sequence attaining $x=\chi_p$ with indicators $f$, means $x_m$. At a central character $\xi$ the walk kernel on $V$ is the alternating bicharacter $\xi(r\wedge s)$ with uniform averaging. Its square is the projection onto functions constant on radical cosets divided by $|V/\operatorname{rad}\xi|$. Here the radical is for that bicharacter. The quotient has order $p^{2a}$ for an integer $a$. Indeed on the nondegenerate quotient, take an element of maximal order $p^b$. Its character under the pairing has the same order. Pair it with an element giving a primitive $p^b$th root. The two generate a nonsingular plane of size $p^{2b}$ by testing both pairings. Each element can be corrected by a unique vector of this plane to become orthogonal to the plane. Iterate on its orthogonal complement.

Hence the nonzero walk eigenvalues have magnitude $p^{-a}$. The constant block has just the constant eigenfunction of nonzero eigenvalue. At $a=1$ the bicharacter factors through $V/pV$ and $\xi$ through $Z/pZ$, since the basis wedges generate $Z$. The associated nonzero eigenfunctions factor through the same reductions by the radical projection. Thus the **entire** pair of first projections $F=P_2^- f,G=P_2^+ f$ for eigenvalues $-1/p,1/p$ are pullbacks of the corresponding projections of
$$
               \bar f=\mathbb E(f\mid \bar r,\bar z)
$$
on the field graph, bars denoting reduction modulo $p$. Their products are field functions too. The walk on this factor is exactly the field walk. New eigenmodes at magnitude $p^{-2}$ can occur, but are orthogonal to products carried by the field factor. On all other nonconstant modes after removing the first pair the magnitude is at most $p^{-2}$. After the modes of that magnitude are removed the bound is $p^{-3}$.

## 4. Diffuseness on the reduced pencils

For each line $\ell=\langle l_0\rangle$ in the dual of $V/pV$ put $H=\ker l_0$ and let $P$ denote the inverse image of $H$ in $V$. We claim uniformly in $\ell$ that
$$
       \big\|\mathbb E(f\mid\bar r,\bar z\bmod\bigwedge^2 H)-x\big\|_2=o(1).
                                                                    \tag{2}
$$
We do not know that $\bar f$ has a small horizontal count. In particular we cannot apply the field extremality argument to $\bar f$.

Partition the reduced group into left cosets of $H\oplus\bigwedge^2 H$. In each coset index its rows by the reduced first coordinate. A row is precisely a fibre of the data in (2). If (2) fails along a choice of lines, boundedness and $x_m\to x$ give a fixed positive fraction of rows with conditional density at least $x+\delta$ for some fixed $\delta>0$. Thus in a positive fraction of cosets a positive fraction of rows are high.

Fix $j$. Choose a uniform ambient left translate $g_0$ in the ring model and independently a map $L:R^j\to V$ with basis images independent uniform in $P$. Require that every reduced row reached by
$$
               g_0\,(Lr,(\textstyle\bigwedge^2 L)z)
$$
be high in the reduced coset containing $\bar g_0$. This event has probability bounded below for fixed $j$, by [abelian homomorphism counting](../central-sampling.md) on $H$ with the $p^j$ shifts indexed by coefficient vectors in $\mathbb F_p^j$. The assertion uses only the reduced coset, the starting reduced row, and the reduced basis images. Conditional on these data and the event, the translated image at each fixed $(r,z)$ is uniform on the full corresponding row fibre. Indeed $g_0$ is uniform on the starting fibre and right multiplication by a fixed image permutes it onto the destination fibre. This remains true fixing the entire $L$. Consequently the expected pulled-back density on the event is at least $x+\delta$.

Before conditioning, the expected pulled-back pair count, restricted to steps primitive modulo $p$ with full denominator, is at most $p\,\mathbb E fAf$. Indeed each primitive difference maps uniformly to $P$, an index-$p$ subgroup, and the fresh left translate gives the independent uniform start. For fixed $j$ this term is still $o(1)$ after conditioning. The nonprimitive fraction $p^{-j}$ is deterministic on the **source** and needs no conditioning loss. Increase $j$ slowly. A choice now has vanishing count and density at least $x+\delta/2$, contrary to the definition of $\chi_p$. This proves (2). The projection of $\bar f$ to all central planes containing a given line has squared norm $o(1)$ by Parseval as in [horizontal match §2](horizontal-match.md). This is sufficient for the two-factor product rule there.

## 5. Vanishing pair errors in the mixed argument

The scalar estimates of [horizontal match §§4–12](horizontal-match.md) and [horizontal margin §§2–3](../horizontal-margin.md) now apply with the following changes. They use the actual ring walk and the original $g=f-x_m,D=-pAg$, without projecting either to the field model. We give details of the error controls, including for the integrated cubic estimate.

* The spectral budget uses $\mathbb E Dg=px_m^2-o(1)$. Both product identities before (5) of horizontal match hold by §§3–4. In particular $\|F\|_4,\|G\|_4=O_p(1)$ and $\mathbb E F^3=o(1)$. The only products tested against the walk are field functions. Higher-order characters at the second magnitude do not change their signs.
* Put $h=1/(p-1)$. We have $\mathbb E fAf=o(1)$ and
$$
                       \|(Af-h)_+\|_2=o(1).
$$
Indeed at a fixed root take the $p-1$ translates by $(tv,0)$ for $1\le t\le p-1$ with $v$ uniform. The sum of marks is at most one plus the number of marked pairs among them. Each single translate has average $Af$ at the root by invertibility of $t$. After averaging over the root each pair has mean $\mathbb E fAf$ since its difference is a unit multiple of $v$ and the wedge of proportional increments is zero. This proves vanishing positive excess in $L^1$, hence also in $L^2$. Likewise $\|fAf\|_2=o(1)$. Thus $W=C-pAf$ can be clipped to $[0,C]$ and set to $C$ on the mark at $o(1)$ cost in $L^2$. Products with at most two factors from $F,G$ retain their identities up to $o(1)$ by Hölder. This proves the Cauchy and variance estimates with the same limits.
* Keep the **unclipped** $Y=(pD-g)/(p-1)$ and residual $Z_*=F-Y$. We have $Y=L(x)+o_{L^2}(1)$ on the mark, and $\|(|Y|-M)_+\|_2=o(1)$ for either bound $M$ used in that note, at the relevant trial. In (20) one can use the clipped $W$ and this approximation for $Y$ on the mark by the bounded fourth norms and the absolute pointwise bound on $Y$ depending only on $p$. All bounds in (9), (18), (19) are spectral, with $o(1)$ errors. The multipliers off $1,-1,\pm1/p$ for $-pA$ have magnitude at most $p^{-2}$ by §3.
* At the first improved envelope use $Af\le h(1-f)+o_{L^2}(1)$ in the sense of positive excess, whence $A^2 f\le h(1-Af)+o_{L^2}(1)$ by positivity and contraction. This gives (21) as an upper envelope up to vanishing positive excess in $L^2$. At each other **fixed** knot the same interpretation of the original envelope holds by contraction, since $Y$ is within $o(1)$ in $L^2$ of its clipping. For any fixed finite sequence of knots interpolate linearly. On every interval the positive part of the excess of the interpolated approximant over the interpolated bound still has norm $o(1)$ uniformly, so the squared tail is bounded by the original squared interpolation error plus $o(1)$. To pass to all knots, $\|Z_*\|_4=O_p(1)$ gives
$$
                3\int_R^\infty \mathbb E(Z_*-t)_+^2\,dt
                 =\mathbb E(Z_*-R)_+^3\le\mathbb E|Z_*|^4/R .
$$
Take the dimension limit first and then let the terminal knot tend to infinity. The nonnegative spectral error sums for the finite interpolants are bounded above by the same full geometric bounds as in (11) and (22). No rate uniform in the number of knots or in $p$ is used.

Consequently all the necessary scalar comparisons at the trial density transfer unchanged. The rational checks including the margin are described in [horizontal match §13](horizontal-match.md). This gives (1).

## 6. Scope

For crossed pairs the conclusion is a cubic lower bound at fixed density at least the indicated trial. A crossed pair need not have both matching positions marked. Neither (1) nor a lower bound at every pivot separately suffices to deduce the four-mark assertion. In particular the change of rings in this proof is confined to the horizontal pair walk. No bounded-complexity inverse theorem for the central coordinates over rings of growing exponent is assumed.

## 7. Exact small checks and a warning about reduction

[Finite checker](check_horizontal_rings.py). On the two-dimensional projected module over the rings of orders $9,25,27$ it verified 36,037 character and radical tests by counting phase residues. At modulus nine the 81 two-generator coefficient pairs all passed the primitive versus nonprimitive distinction on the inverse image of a hyperplane. Each of 729 translated reduced fibres mapped bijectively to the prescribed new fibre.

The walk count can **increase** under conditional expectation to the residue field. At modulus nine in dimension two, take the mark equal to one if and only if $r=0$ and $z\in\{0,1,2,7,8\}$ have the same truth value. Exhausting the 59,049 ordered choices gives
$$
          \mathbb E f=325/729,\quad
          \mathbb E fAf=1261/6561
                 <11827/59049=\mathbb E\bar f A\bar f.
$$
This disproves a putative monotonicity shortcut. It gives no counterexample to transfer of vanishing counts. The proof of (2) uses the actual count on the full ring.
