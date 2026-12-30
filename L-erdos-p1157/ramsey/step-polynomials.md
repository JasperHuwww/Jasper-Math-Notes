# A parity prediction using only the step

[PROOF, provisional hand proof] This addresses a possible obstruction to the single-orientation group problem. We allow all finite groups, all signings and the identity step. The group may vary. For $f:G^2\to\{\pm1\}$ use $S,e,p$ as in [group crossing §1](group-crossing.md), in particular the matched cells are $(x,y)$ and $(xg,yg)$. All bit calculations use the field of two elements.

## 1. Statement

Suppose some function $\phi:G\to\mathbb F_2$ predicts the parity with error
$$
     \epsilon=\Pr_{x,y,g}[S(x,y;g)\ne(-1)^{\phi(g)}]\le1/80000.
$$
Then a bit polynomial $P$ of difference degree at most four, with $P(1)=0$, agrees with $\phi$ on all but a fraction $44\epsilon$ of the group. Also
$$
                    p\ge 1/768-45\epsilon/2>1/1000 .               \tag{1}
$$
In the exact case the original function itself has degree at most four. The positive probability in (1) is for monochromatic squares. A finite lower bound on even parity by itself would not suffice.

## 2. Difference facts on an arbitrary group

Write $L_a u(t)=u(a^{-1}t)$ and $R_b u(t)=u(tb)$. In this note $\Delta_a=L_a-I$ and $\nabla_b=R_b-I$. A function has degree at most $d$ if every product of $d+1$ left differences annihilates it. The order of multiplication matters. The following elementary facts are useful.

* Left and right translations preserve the degree, using conjugation for the left ones. Each difference lowers the degree by one. For a right difference note that any $d$ left differences on a degree-$d$ function give a constant, annihilated by the commuting right difference.
* The product of functions of degrees at most $d,d'$ has degree at most $d+d'$, by the translated product rule and induction. The support of a nonzero bit polynomial of degree at most $d$ has density at least $2^{-d}$. Indeed a nonconstant one has a nonzero left difference of degree at most $d-1$, supported on a union of two translates of the original support.
* The definition using right differences is equivalent, by repeated use of the degree drop and the same proof starting with right differences. Inversion exchanges the two versions.

Here is a repair lemma. If every fixed first left difference $\Delta_a u$ of a bit function is within $\beta$ of a bit polynomial $v_a$ of degree at most $d-1$, and $3\beta<2^{-(d-1)}$ for $d\ge1$, then $u$ is within $\beta$ of a polynomial of degree at most $d$. Indeed
$$
                            v_{ab}=v_a+L_a v_b
$$
exactly by the support bound, since the total comparison error is at most $3\beta$. The function $P(t)=v_{t^{-1}}(1)$ satisfies $\Delta_a P(t)=v_a(t)$ by this identity, so has degree at most $d$. All first differences of $u+P$ have support at most $\beta$. Compare with a random translate and take the majority constant. This gives distance at most $\beta$ to a constant. Adjust $P$ by that constant. The right version follows by inversion.

## 3. Approximate sign translations

Put $H=\{(u,v)\in G^2:\bar u\bar v=1\}$ using the abelianization. This group acts on the two base points by right multiplication. Write $h_t=(t,t^{-1})$. Suppose a sign $F(x,y)$ has error $\eta$ against
$$
                    F(xt,yt^{-1})=(-1)^{Q(t)} F(x,y)
$$
over independent uniform $x,y,t$. There is a homomorphism $\chi:H\to\mathbb F_2$ such that
$$
                      \Pr_t[Q(t)\ne\chi(h_t)]\le24\eta .           \tag{2}
$$

To see this take $D=F\otimes F$ on two independent copies of the base. Under simultaneous translation by $h_t$, disagreement of $D$ has mean at most $2\eta$. Thus its loss against the averaging operator is at most $4\eta$ in the unit-vector inner product. The projection onto $H$-invariants has squared residual at most $8\eta$. Indeed the operator has gap at least $1/2$ off this invariant space by the spectral computation in group crossing §2. For the two copies write the extra coordinates as $x'x^{-1},y'y^{-1}$, unchanged by simultaneous right multiplication. At fixed extra coordinates the operator is exactly the original one, with invariant space given by the abelianized product of the two first base points.

For every fixed $h\in H$ the squared distance between $D$ and its translate is consequently at most $32\eta$, by the triangle inequality. If $r_h$ is the correlation of $F$ with its translate this gives $1-r_h^2\le16\eta$. Thus the better of the two sign predictions has error at most $8\eta$ for each $h$. When $24\eta<1$, comparison at $h,k,hk$ makes these signs multiplicative by a union bound. The chosen exponent $\chi(h_t)$ differs from $Q(t)$ with probability at most $\eta+8\eta$. When $24\eta\ge1$ the trivial character suffices for (2).

The function $t\mapsto\chi(h_t)$ has degree at most two and is zero at the identity. Indeed
$$
       h_s h_t h_{st}^{-1}=(1,s^{-1}t^{-1}st).
$$
The restriction of $\chi$ to $1\times [G,G]$ is invariant under conjugation by every element of $G$ on that coordinate, since $H$ projects onto it. Thus the image of the commutator on the right is additive in each argument, by the commutator product identities. It follows that the first differences of $\chi(h_t)$ are affine characters.

## 4. Recovering a fourth-degree bit polynomial

Use $R(x,y;i,j)$ for the rectangle sign of group crossing, with the two directions written explicitly to distinguish it from a translation operator. For fixed $i,j$ take $F(x,y)=R(x,y;j,i)$. Multiply the four-square identity of [odd group words (3)](../odd-group-words.md) at $t$ and at $1$. Their common $R(x,y;i,j)$ cancels. In the first identity replace the four square signs with predictions at $t,tj,i^{-1}t,i^{-1}tj$. In the second one replace the three nonconstant steps by predictions at $j,i^{-1},i^{-1}j$ and keep the identity step exactly. Each of the seven readings has a uniform step independent of its own uniform starting cell before conditioning on $i,j$. Thus the mean error $\eta_{ij}$ for §3 is at most $7\epsilon$, with
$$
       Q_{ij}(t)=\Delta_i\nabla_j\phi(t)
                           +\phi(j)+\phi(i^{-1})+\phi(i^{-1}j).
$$
By (2) these functions agree with degree-two polynomials vanishing at $1$ up to mean error $168\epsilon$. Thus $\Delta_i\nabla_j\phi$ is close on average to a degree-two polynomial. For any **fixed** $i,j$, split $i=a(a^{-1}i)$ and $j=b(b^{-1}j)$ with $a,b$ independent uniform. Expand using $\Delta_i=\Delta_a+L_a\Delta_{a^{-1}i}$ and the corresponding right identity. Left and right operators commute, so each of the four terms is a translate of a mixed second difference with uniform independent directions. Translations preserve degree and error, even if they depend on the directions. For some choice of $a,b$ the four approximations therefore give total error at most $\beta=672\epsilon$. This holds separately at every $i,j$.

Apply the repair lemma of §2 with $d=3$ to each $\nabla_j\phi$, then with $d=4$ on the right to $\phi$. We have $3\beta<1/8$. This gives a degree-four polynomial $P$ at distance $\delta\le\beta$. Replacing $\phi$ by $P$ in $Q_{ij}$ gives a degree-two polynomial of $t$ with value $P(1)$ at $1$. Its mean distance from the approximants in (2) is at most $168\epsilon+7\beta<1/4$. Thus at some directions they are identical by the support bound, and $P(1)=0$.

For a sharper distance let $u=P+\phi$. At fixed $i,j$ the sum of the **four** $t$-dependent evaluations of $u$ is within $4\delta$ of zero. It is also within the error of (2) of a degree-two polynomial, by adding the two approximants and absorbing the three endpoint errors as constants. If this last polynomial is nonzero its distance from the sum is at least $1/4-4\delta\ge4\delta$. Hence the density of ones in this four-term sum never exceeds the error in (2). Averaging over $i,j$ bounds that density by $168\epsilon$. The four arguments $t,tj,i^{-1}t,i^{-1}tj$ are pairwise independent uniform before fixing the directions. The probability of exactly one error is therefore at least $4\delta-12\delta^2$ by a union bound on the other three errors at each of the four positions. Since $\delta\le\beta\le0.0084$,
$$
                 3.89\delta\le4\delta-12\delta^2\le168\epsilon,
                 \qquad \delta\le44\epsilon .
$$

## 5. A triangle forces a monochromatic square

Let $A=\{g:P(g)=0\}$, of density $\alpha\ge1/16$ by §2. For each fixed $g\in A$ the indicator of $h,gh\in A$ is
$$
                  (1+P(h))(1+\Delta_{g^{-1}}P(h))
$$
as a bit. Its degree is at most seven and it is one at $h=1$. Thus independent uniform $g,h$ have $g,h,gh\in A$ with probability at least $\alpha/128$.

At any base the three cells $(x,y),(xg,yg),(xgh,ygh)$ have a same-colour pair. Charge the corresponding matched pair in its square of step $g,h$ or $gh$. On $g,h,gh\in A$ each charge has probability at most
$$
               \alpha\Pr_{x,y,g}[g\in A,\ f(x,y)=f(xg,yg)].
$$
Indeed retain just one other step in $A$, using its independence of the charged step. For the second pair the translated starting point is uniform even given the steps. When a matched pair agrees and the parity is positive the square is monochromatic or alternating. Their combined probability is at most $2p$ by [group crossing §7](group-crossing.md). The error of the repaired prediction is at most $\epsilon+\delta$. Thus $\alpha/128\le3\alpha(2p+\epsilon+\delta)$, proving (1).

In a sequence with $p=o(1)$, even the best step-only predictor therefore makes more than $1/80000$ error eventually. For the conditional positive-parity probabilities $e_g$, this implies $\mathbb E_g e_g(1-e_g)>1/160000$. The theorem allows arbitrary dependence on the two base points outside the stated prediction hypothesis.

## 6. The step prediction below one eighth

There are stronger constraints on the same polynomial $P$ under the same hypothesis on $\epsilon$. Write $\eta=45\epsilon$ and $\alpha=\Pr[P(g)=0]$, so that $|e-\alpha|\le\eta$. Then

* If $\alpha<1/8$, $P$ factors through the largest elementary abelian two-quotient $V=G/G^2$ and has a nonzero quartic part there. Here $G^2$ is the subgroup generated by squares.
* In this case $|G/[G,G]|$ is divisible by 16, $|[G,G]/[[G,G],G]|$ is divisible by 64, and $[[G,G],G]$ is nontrivial. Thus on groups of nilpotency class at most two we obtain $e\ge1/8-45\epsilon$ for such predictors, with sharp constant at $\epsilon=0$.
* If $\alpha<3/32$, then $\alpha=1/16$ and the zero set is exactly a normal subgroup of index 16 with elementary abelian quotient.

For the first assertion $\Delta_{h^2}P=\Delta_h^2 P$ in characteristic two. Its degree is at most two, and its support has density at most $2\alpha<1/4$. Thus $P$ is invariant under every square. On the quotient it is a multilinear polynomial in binary coordinates of total degree at most four. Indeed expand a Boolean function in square-free monomials by induction on the number of bits. Any monomial on more than four bits has zero coefficient by taking differences in those coordinate directions and evaluating at zero. If the degree were at most three then $1+P$, nonzero at the origin, would give $\alpha\ge1/8$.

For the second assertion pull the quartic construction back along the individual coordinate projections of $V$ associated with monomials of degree four. More precisely form a group $L$ consisting of $g\in G$ and one element of the fourteen-bit group for each such monomial. Require the singleton projection of that element to be the indicated four bits of the image of $g$. This is a subgroup of a direct product and projects onto $G$. On $L^2$ multiply the pulled-back $f$ by the quartic signs of [quarter words §3](quarter-words.md), using only $F_4$ there, and the degree at most three terms on $V$ for the remaining monomials. Each linear, quadratic or cubic monomial can be supplied separately by the corresponding formula of quarter words §4. There is no constant term. The new signing has negative square probability at most $\eta$.

Here are finite error bounds for [parity rigidity §§5–7](parity-rigidity.md). For the new signing, the failure of symmetry of its rectangle is at most $3\eta$. Failure under a random inverse translation of the base has probability at most $7\eta$ using the crossing identity and symmetry. The squared residual from averaging the rectangular sign over the base abelianized product is at most $28\eta$ by the operator gap of $1/2$. Symmetrizing the directions adds at most $3\eta$ to that squared residual since the projections commute. Rounding the conditional mean to a sign by majority gives error at most $31\eta/2$, using $4u(1-u)\ge2\min(u,1-u)$ at each conditional sign fraction $u$.

Write $\Omega(a,b,c,d)$ for the sum of determinants from the quartic monomials on $V$. This is a nonzero alternating multilinear form, as is seen on any four basis vectors belonging to a monomial. In (11) of parity rigidity the right side is now $\Omega$ on the projected arguments. The error is at most $30\cdot31\eta/2=465\eta$. Indeed each of the three double commutator words uses ten letters, each with its original uniform direction after reversing inverse steps. Linear, quadratic and cubic correction terms on $V$ vanish in the double commutator test. A nonzero alternating $r$-form contracts to a nonzero $(r-1)$-form with probability at least $1-2^{-r}$, since its radical has codimension at least $r$. Iterating gives
$$
      \Pr[\Omega=1]\ \ge\ (15/16)(7/8)(3/4)(1/2)
                 =315/1024\ >\ 465\cdot45/80000 .
$$
Thus the third layer cannot vanish.

For the middle layer use (12) of parity rigidity summed over all monomials. For each element of $[L,L]$ this sum is a bilinear form in the projected directions in $V$. If the element projects trivially to $G$, its form can be nonzero on at most a fraction $31\eta$ of pairs, by the rounded base invariance twice. This is less than $1/4$, so the form vanishes identically. Hence the assignment descends to a homomorphism on $[G,G]$, killing triple commutators. On a commutator of lifts of $a,b\in V$ the assigned form is precisely $\Omega(a,b,\cdot,\cdot)$, by the two ordered pair bits of a commutator. On any four-dimensional coordinate subspace where $\Omega$ is nonzero, the six contractions by pairs of basis vectors are independent after restriction. This supplies the six-dimensional quotient. The first-layer bound follows from $\dim V\ge4$.

## 7. A short weight argument for the last assertion of §6

For completeness the following special gap for Boolean polynomials suffices. For a nonzero polynomial of degree at most $d\ge1$ on a binary vector space, density of ones strictly below $3\cdot2^{-d-1}$ forces density $2^{-d}$ and affine subspace support. This is the first weight gap for binary Reed-Muller codes. Here is a direct proof. At $d=1$ the result holds by the linear case. For $d\ge2$ write $a$ for the density and $m$ for the index of the translation stabilizer, so that $am$ is an integer and $m\ge2^d$. Indeed $am\ge1$ and $m$ is a power of two. Each nonzero derivative has density at most $2a$, so by induction has density $2^{1-d}$. Averaging over the direction gives
$$
                 2a(1-a)=(1-1/m)2^{1-d}.
$$
Thus $m(1-2a)$ is an integer whose square is $(m/2^{d-2})((2^{d-2}-1)m+1)$. The second factor is odd, so it must itself be an odd square $r^2$. Now $r^2\equiv1\bmod m$ implies $r\equiv\pm1\bmod(m/2)$ because one of $r-1,r+1$ has two-adic valuation one unless $r=1$, which also satisfies the conclusion. At $d=2$ the equation for $a$ gives $m(1-2a)^2=1$. The hypothesis $a<3/8$ then forces $m<16$, and the square condition forces $m=4$. For $d>2$ we have $r>1$ and $r\ge m/2-1$. Squaring and using the formula for $r^2$ gives $m\le2^d$. Thus $m=2^d$ in all cases and $am=1$. The support is a single coset. Apply this to $1+P$ with $d=4$. Its support contains the origin.

[LITERATURE] The weight gap is a classical special case. See Kasami and Tokura, “On the weight structure of Reed-Muller codes”, IEEE Transactions on Information Theory 16 (1970), 752–759, and the background in [Rolland, p. 2](https://arxiv.org/pdf/0902.0058#page=2). Section 7 only needs the displayed special case, which was derived above without an external classification.

[LEAN, local] [StepPolynomials.lean](StepPolynomials.lean) checks nine scalar statements in §§1–6 and [parity rigidity §9](parity-rigidity.md). All ran under Lean 4.36 with the permitted axiom dependencies. They do not check the translation or repair arguments.
