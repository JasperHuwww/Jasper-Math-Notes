# A spectral bound from crossing two directions

[JOINT PROOF, provisional hand proof] The four-square identity and the interchange spectrum are from the BES session's [odd group words §§3–4](../odd-group-words.md). The argument here replaces the word estimate for this application by a symmetric matrix at each label and a squared norm. There is only one matched orientation throughout.

## 1. Statements

On a finite group $G$ of order $n$ use a sign $f$ on the table $L(x,y)=xy^{-1}$ and independent uniform $x,y,g$. Put
$$
 S(x,y;g)=f(x,y)f(xg,y)f(x,yg)f(xg,yg),
 \qquad e=\Pr[S=+1].
$$
Write $p$ for the probability of four equal signs. Let $\kappa=1/D$, where $D$ is the smallest dimension of a nonlinear complex irreducible representation, taking $\kappa=0$ in the abelian case. Including the identity step, we have
$$
                       e\ge(1-\kappa)/8\ge1/16 .                  \tag{1}
$$
Under $D\ge5$ we have $p\ge11/25840$ by §7. In particular the monochromatic conclusion is cubic in this prescribed direction at large orders. By [local flips §5](../local-flips.md) it also gives a strict half gap in the same orientation for these groups. This last assertion depends on the one-pivot transfer in that note. The parity bound by itself is unconditional, and positive parity also includes two signs of each colour.

## 2. Two moments at a label

Use the real Hilbert space of functions of independent uniform $x,y,i,j$. Set
$$
 \begin{split}
 R(x,y;i,j)&=f(x,y)f(xi,y)f(x,yj)f(xi,yj),\\
 U R(x,y;i,j)&=R(x,y;j,i),\\
 M R(x,y;i,j)&=\mathbb E_t R(xt,yt^{-1};i,j).
 \end{split}
$$
The final two formulas define operators on arbitrary functions by the same substitutions. At label $s$ put
$$
 A_s(p,q)=f(sp,p)f(sq,q)f(sp,q)f(sq,p).
$$
This is a symmetric real kernel acting with uniform averaging on $G$. Its squared Hilbert-Schmidt norm is one. We use ordinary operator traces with this normalization. Then
$$
 \langle R,MUR\rangle=\mathbb E_s\operatorname{tr} A_s^4,\qquad
 \langle R,UR\rangle=\mathbb E_s\operatorname{tr} A_s^3,\qquad
 \mathbb E_{s,p,q} A_s(p,q)=2e-1.                                 \tag{2}
$$

To see the first identity fix $t$ in the inverse translation of the base, and use $v=yt^{-1}$ and $s=xv^{-1}$. In the table $f(sp,q)$ take the two pairs of indices $(v,vi)$ and $(vt,vtj)$. The product of the four $A_s$ joining the two pairs is $R(x,y;i,j)R(xt,yt^{-1};j,i)$. The diagonal entries cancel twice, leaving the two off-diagonal rectangles. For independent uniform $x,y,i,j,t$ the coordinate change to $s,v,vi,vt,vtj$ is bijective, so these five variables are independent uniform. At $t=1$ the first entry of each pair agrees, its loop contributes one, and the remaining product is the triangle on $v,vi,vj$. The last identity uses $g=p^{-1}q$.

The operator $M$ is self-adjoint with spectrum in $[-\kappa,1]$. For completeness, on the two right translation factors the average is $\mathbb E_t\pi(t)\otimes\rho(t^{-1})$. Schur orthogonality makes this zero for inequivalent irreducibles, and the two-factor interchange divided by their dimension in identical unitary models. Indeed the matrix entry at $(a,b),(c,d)$ averages $\pi(t)_{ac}\overline{\rho(t)_{db}}$, giving $\delta_{ad}\delta_{cb}/\dim\pi$ in the identical case. In dimension one the interchange is positive. Multiplicities and the two untouched direction coordinates only replicate the blocks.

## 3. Complete the square

The involution $U$ commutes with $M$. Write $R=R_++R_-$ for its two orthogonal projections. Then
$$
 \mathbb E_s\operatorname{tr} A_s^4
   \le \|R_+\|^2+\kappa\|R_-\|^2
   = (1+\kappa)/2+(1-\kappa)\mathbb E_s\operatorname{tr} A_s^3/2.
                                                                    \tag{3}
$$
With $\lambda=(1-\kappa)/4$ this is exactly
$$
              \mathbb E_s\|A_s^2-\lambda A_s\|_{\rm HS}^2
                              \le(1-\lambda)^2.                   \tag{4}
$$
Test against the constant rank-one projection. By Cauchy and (2), writing $b=1-2e$,
$$
 b^2+\lambda b
       \le\mathbb E_s\langle 1,(A_s^2-\lambda A_s)1\rangle
       \le1-\lambda.
$$
This says $(b+1)(b-1+\lambda)\le0$, proving (1).

If signs are specified except on a fraction $h$ of cells, extend by independent fair signs on the holes. At each nonidentity step the four positions are distinct, so a square meeting a hole has expected positive-parity indicator $1/2$. For the unconditional probability $e_0$ of a fully present positive-parity square with nonidentity step, (1) gives
$$
                        e_0+2h+1/n\ge(1-\kappa)/8.                \tag{5}
$$
In particular $e_0=o(1)$ implies $\liminf h\ge1/32$ at growing orders. No monochromatic event is inferred from this partial-colouring estimate.

## 4. A two-colour consequence at dimension five

Suppose $p=o(1)$ along a sequence with $\kappa\le1/5$. Necessarily $n\to\infty$ by trivial steps. Expansion into pairs as in odd group words (4) gives
$$
               8p=2e+\langle f,M f\rangle+2\ell_X+2\ell_Y+\ell_Z,
$$
where the $\ell$ are mean squares of the respective line means and $M$ acts on the two base variables. In fact the four adjacent pairs and the matched diagonal give the five nonnegative terms with multiplicity. On the other diagonal change the starting position to $(x,yg)$. Thus $e\le1/10+o(1)$.

For the needed improvement over (1), put $B_s=(1+A_s)/2$. At almost every positive edge the two diagonal colours $f(sp,p),f(sq,q)$ are different, in the sense that the total mass of exceptions is $o(1)$. Indeed both colour classes have vanishing matched counts. By [half cap §1](../half-cap.md), each has density $1/2+o(1)$ with cut discrepancy $o(1)$ on the row-column board. At each $s$ restrict $p,q$ to the same specified diagonal colour. The conditional rectangle in the original board has cross sign sum $o(1)$ in full units, uniformly in $s$. Both crosses in that colour cost $o(1)$ in mean by $p=o(1)$, so both in the other colour cost $o(1)$ too. This proves the assertion. Consequently $\mathbb E_s\operatorname{tr}B_s^3=o(1)$ since any triangle needs a same-colour pair.

At $t=1$ in (2), $\|R_+\|^2$ is the probability that the three $A_s$ signs have positive product. This requires an odd number of $B_s$ edges. Thus
$$
 \|R_+\|^2
   =3e-6\mathbb E_{s,u}\big(\mathbb E_v B_s(u,v)\big)^2
                  +4\mathbb E_s\operatorname{tr}B_s^3
   \le 3e-6e^2+o(1).
$$
By (2)–(3) and Cauchy twice,
$$
 (1-2e)^4\le \mathbb E_s\operatorname{tr} A_s^4
      \le \kappa+(1-\kappa)\|R_+\|^2 .
$$
The left side is at least $0.4096-o(1)$. The right side is at most $1/5+(4/5)(3/10-6/100)+o(1)=0.392+o(1)$, a contradiction. This proves the two-colour assertion. For the half-density assertion, local flips §5 makes the complement count negligible from a contrary sequence in that one pivot, contradicting the result just proved. No conclusion for groups with $D=2,3,4$ follows from the dimension test alone.

## 5. Two necessary spectral masses

[PROOF, provisional] For a function $F$ of the two base points and possibly extra coordinates, write $W_j(F)$ for the squared norm on the negative interchange summands of $M$ with dimensions between $2$ and $j$, inclusive. Extra coordinates are averaged independently. The operator bound
$$
       -\langle F,MF\rangle\le
           \|F\|^2/(j+1)+(1/2-1/(j+1)) W_j(F)
$$
is immediate from §2. Suppose $p=o(1)$, with no restriction on the group. Then
$$
        W_7(f)\ge 17/4980-o(1),\qquad
        0.8304 W_4(f)+0.3 W_4(R_-)\ge0.0176-o(1).                 \tag{6}
$$
In the second estimate $R_-$ is the **direction-antisymmetric part** of the rectangle sign. It need not factor through a quotient on which the average of $f$ is appreciable.

Indeed put $b(e)=3e-6e^2$. The preceding proof gives
$$
               (1-2e)^4\le 1/2+b(e)/2+o(1).
$$
The convex difference of the two sides without the error has value $17/4096$ and slope $-415/64$ at $e=1/16$. Use its tangent and $2e\le1/8+(3/8)W_7(f)+o(1)$ to obtain the first bound. Next apply the displayed operator bound to $R_-$ and $f$ with $j=4$. Thus
$$
 \begin{split}
       (1-2e)^4&\le1/5+(4/5)b(e)+0.3W_4(R_-)+o(1),\\
              2e&\le1/5+0.3W_4(f)+o(1).
 \end{split}
$$
Take the tangent to $(1-2e)^4-1/5-(4/5)b(e)$ at $1/10$, with value $0.0176$ and slope $-5.536$. This gives the second bound.

A consequence using [quotient vectors §§1–2](../quotient-vectors.md) is that it suffices to have a quotient with the uniform positive-density square property through which all irreducibles of dimensions 2 through 7 factor. Indeed every summand counted by $W_7(f)$ lies inside the functions of the two quotient points, while the mean-square projection onto these functions tends to zero by the cited argument. Repetitions remain included in the quotient. A mere fixed-palette statement there does not establish this input.

## 6. Checks

[DATA] [check_group_crossing.py](check_group_crossing.py), seed 1157986, used 850 boards in cyclic and dihedral groups, including all signings of cyclic groups of order at most three. It checked the pair expansion on 159,754 squares, 1,265,878 full crossings and 168,390 diagonal crossings. Two boards had negative base correlation. The numerical bounds and trace identities were checked as integer inequalities. [GroupCrossing.lean](GroupCrossing.lean) checks five scalar reductions locally in Lean 4.36 with the permitted axiom dependencies. It does not formalize the representation or cut arguments.

## 7. A finite monochromatic bound

[JOINT PROOF] [Quotient vectors §1](../quotient-vectors.md) gives a simpler estimate removing the cut input to the two-colour step above. The sum of the four adjacent sign products equals four on monochromatic squares, minus four on squares with equal signs on each diagonal and opposite signs across the two diagonals, and zero otherwise. Its mean is nonnegative, so the second event has probability at most $p$. Hence a positive edge of $A_s$ with equal diagonal colours has probability at most $2p$, and $\mathbb E_s\operatorname{tr} B_s^3\le6p$ by testing the three edges of a triangle. This gives
$$
          \|R_+\|^2\le3e-6e^2+24p.
$$
With $u=W_4(f)$ and $v=W_4(R_-)$ we now have, on every finite group,
$$
 \begin{split}
       (1-2e)^4&\le1/5+(4/5)(3e-6e^2+24p)+0.3v,\\
              2e&\le1/5+0.3u+8p,\\
            0.0176&\le0.8304u+0.3v+41.344p .                     \tag{7}
 \end{split}
$$
The final line uses the same tangent as in §5. In particular with $D\ge5$ both masses vanish and
$$
              \boxed{\quad p\ge11/25840.\quad}                    \tag{8}
$$
For $g\ne1$ the four distinct cells are on at most seven points, including groups with many involutions. The number of unordered monochromatic sets in this orientation is at least $(11 n^3/25840-n^2)/4$ since the starting cell in a fixed rectangle has at most four choices and the two rows then fix $g$. This explicit constant concerns two colours. The transfer to a single near-half mark still uses local flips and has no explicit constant here.

[CHECK] The integer checker additionally verifies the triangle cost and the positive parity expansion on the same boards. The final two reductions in [GroupCrossing.lean](GroupCrossing.lean) check the tangent with finite errors and (8), for seven checked scalar theorems in total.

## 8. An equality case and a separate odd-order estimate

[EXAMPLE, the sign function is classical] For $G=\mathbb F_2^3$ set $f(x,y)=(-1)^{Q(x,y)}$ with
$$
 Q(x,y)=\sum_{i\ge j} x_i y_j+x_1x_2y_3+x_1x_3y_2+x_2x_3y_1 .
$$
This is the octonion twisting sign in [Morier-Genoud and Ovsienko, p. 3](https://arxiv.org/pdf/1003.0429#page=3) after reversing the order of the three coordinates in both inputs. In the sum of the four exponents for step $g$, the mixed contribution with any one $x_i$ occurs twice. What remains is
$$
    \sum_i g_i+\sum_{i<j}g_i g_j+g_1 g_2 g_3
                           =1+\prod_i(1+g_i).
$$
It is one exactly at nonzero steps. Hence $e=1/8$ and (1) is sharp for abelian groups, even of unbounded order by pulling back through an epimorphism onto $\mathbb F_2^3$. For that pullback, steps in the kernel make all four signs equal. The example does not give vanishing monochromatic density. For arbitrary groups the sharp value $1/16$ is attained in [quarter words](quarter-words.md).

[PROOF] For every $G$,
$$
               S(x,y;g^2)=\prod_{i,j=0}^1 S(xg^i,yg^j;g).         \tag{9}
$$
Cancel the noncorner entries of a three-by-three array in the two ordered lists of translates. If the left side is negative then at least one of the four signs on the right is positive. Condition $g$ on the set of elements of odd order. Squaring permutes this set since each such element has its unique odd-order square root in its own cyclic subgroup, and any odd-order root generates the same cyclic subgroup. Thus $e\ge\Pr[g\text{ has odd order}]/5$ by the union bound and invariance of the base given the step.

In a group of odd order $e\ge1/5$ and $\kappa\le1/3$. For the latter, recall the short proof that irreducible degrees divide the order. The sum of the elements in a conjugacy class $C$ acts as the scalar $|C|\chi(c)/d$ in a degree-$d$ irreducible with character $\chi$, $c\in C$. This number is an algebraic integer, being an eigenvalue of the integral class sum on the regular representation. Character values are algebraic integers as sums of roots of unity. By character orthogonality the sum of these scalars multiplied by $\overline{\chi(c)}$ over the classes equals $n/d$. A rational algebraic integer is integral. Thus there is no degree two at odd order. Using the pair expansion in §4 gives the explicit estimate
$$
                         p\ge(2/5-1/3)/8=1/120.                   \tag{10}
$$
This also gives the one-pivot strict half gap by local flips §5. In particular any family of groups $G=HK$ as sets with a uniform positive-density square theorem on $H$ and $K$ of odd order has the one-pivot two-colour theorem by [product steps §7](product-steps.md) applied at two colours only. That proof uses the palette input on $K$ only for the chosen number of colours. The same applies with the two factors reversed.

[DATA] The extended [checker](check_group_crossing.py) passed on 857 boards, now including six signings on the noncommutative group of order 21. It verified 512 binary example triples, 560 boards of odd order and the power identity among all 215,832 squares. Full and diagonal crossing checks now number 1,298,646 and 172,486 respectively.
