# A uniform margin for the horizontal density calculation

[PROOF, provisional hand deduction.] This is a review and small quantitative refinement of the joint calculation in [horizontal match §§1–12](ramsey/horizontal-match.md), based on [horizontal grading §§1–6](horizontal-grading.md). Use its notation. For every odd prime,
$$
             \lambda_p^\infty < \frac1{2p-1}-\frac1{80p^3}.          \tag{1}
$$
This does not make the finite chart count uniform in the prime. Nor is it an improvement on every individual numerical trial in that note.

## 1. Review of the mixed terms

I use $A$ for the walk here, $T=-pA$ and $h=1/(p-1)$. Write $F,G$ for the projections onto eigenvalues $1,-1$ of $T$, $g=f-\mathbb E f$, $D=Tg$, $Y=(pD-g)h$, $Z_*=F-Y$ and $H=Z_*-G$. All limiting formulas allow vanishing errors at fixed prime. By the product rule $F^2$ has only positive-sign cores of ranks zero, two and four up to $o(1)$ in $L^2$. Likewise $FG$ has only the negative signs at two and four. Thus for $q=\mathbb E F^2G$,
$$
       \mathbb E YF^2=-q-2h\mathbb E gF^2+o(1),\qquad
       \mathbb E YFG=q+o(1).
$$
For instance on the rank-four positive sign the multiplier defining $Y$ is $-2h$, and at rank two it is $-1-2h$. On the negative sign the two multipliers are zero and one respectively. Since $\mathbb E F^3=o(1)$,
$$
  2h\mathbb E gF^2
       =\mathbb E HYF+\mathbb E YZ_*^2+\mathbb E Z_*^3+o(1).
$$
This verifies (10), including the sign of the first term. In particular $q$ is removed without a bound growing with the fourth moment.

For (19) the $-1$ component of $H$ has multiplier $2h$ and the remaining residual multipliers are nonnegative. Off the two extremal rank-two spaces the eigenvalue of $T$ is at least $-1/p$. Thus dividing by $x$ gives the lower bound
$$
          -2hV-(d-kV)/p=-(d+V)/p,\qquad k=1+2h .
$$
For (20) one uses $\mathbb E HF=0$, $Y=CW-hf+\text{constant}$ and $W=C+o(1)$ on the set. This leaves $(C^2-h)\mathbb E fHF$ and $C\mathbb E(1-f)WHF$. The first is bounded using $F=L(x)+Z_*+o(1)$ there and $\mathbb E fH/x=d-V+o(1)$. In the second the coefficient of the off-set mean of $WH$ is $-Ct$. Therefore the preceding **lower** bound is the one needed. The centered term costs $C\sqrt{Cj\sigma}$ after division by $x$, since the mean of $(1-f)WH^2$ is at most $Cxj+o(1)$. The $G/2$ term costs $C^2\sqrt{jV}/2$. This gives exactly (20).

For (21), the coefficient after substituting the upper envelope of $A^2 f$ is $p^2+p-p^3h=-ph$ on $Af$, apart from the vanishing $1/N$ term. The first interpolated approximation is $-(Y+pAY)/2$, with the negative sign on both summands. For (22) the cost of a segment of length $b$ between two scalar spectral errors $a,c$ in the squared error integral is $b(a^2+ac+c^2)$ including the factor three. After the first segment the errors have successive ratio $s$, and after the second the lengths have ratio $p$. This yields the tail denominator $1-ps^2$ in (22) and leaves only $k^2 B_0' V$ from $s=-1$. For the residual range $|s|\le p^{-2}$ bounding the first factor at $-p^{-2}$ and the remaining nonnegative factors at $p^{-2}$ is valid. These checks use the variance retained in (17) with the actual weight $W$, without independence assumptions.

## 2. Changing the trial value

Use $x_0=(2p-1)^{-1}-(80p^3)^{-1}$ and suppose $x=\lambda_p^\infty\ge x_0$. With $L_0=L(x_0)>9/20$ the coefficient of $V$ after expanding the weighted off-set square in (6) is nonnegative. For clarity,
$$
 (C-1/p)L_0-(C+1/p)/4>0
$$
since $(C+1/p)/(4(C-1/p))\le11/28$. The other linear contribution from the off-set square is positive. Consequently
$$
 U\le B=\frac{C-(p-1/p)x_0}{C+1/p+x_0 h^2/[C(1-px_0)]},
                 \qquad 0\le d\le d_0=B-L_0 .
$$
We still have $x<h/2$ by the contradiction at that value in horizontal match §6, which is above the original trial point. This justifies using (16) with the new $B,L_0,d_0$, the same $x_1=h/2$, and the second entry of (15) evaluated at the new $x_0$. The sharper vertex checks (17)–(23) use their own $x_1$.

For odd integers from three through 99, the [independent rational calculation](code/check_codex_horizontal_margin.py) tests (16) first by a positive difference and a squared comparison. For the other cases it tests the affine bound in (23) on all three corners using the weights $7/4,1,3/20$. There are 41 successes on the first computation and eight on the second. The weaker margin $1/(100p^3)$ is also tested. These are local arithmetic checks. They use no group enumeration and do not certify the underlying inequalities in a proof assistant.

## 3. Large primes

For $p\ge101$ put $y=1/(2p-1)$. At $y$ the difference $B(y)-L(y)$ is less than $p^{-2}$ by the displayed rational formula in horizontal match §8. On $[x_0,y]$ the magnitude of the derivative of $B$ is at most $p+5h^2$: its numerator has slope $-(p-1/p)$, its denominator is at least one with derivative $h^2/[C(1-px)^2]$, and the numerator is at most $C$. Also $L'=(p^2+1)/(p-1)\le1.02p$. Hence $d_0\le1.03p^{-2}$. The formula
$$
                L(y)=\tfrac12-\frac{p-3}{2(p-1)(2p-1)}
$$
gives $.495\le L_0\le B\le.51$ under the assumed feasibility. In (15) the first term is at most $.52$. For the second use $C^2-(p^2+1)x_0 h=C^2-L_0-h\le .52$, since $C^2-h=1+h+h^2$. Also $k+K_p\le .55p$ by the two expressions in (11). The left side of (16) multiplied by $p$ exceeds $.47$, whereas its right side multiplied by $p$ is bounded above by
$$
             .52\left(\sqrt{\frac{2(1.03)(.51)}{p-1}}+.55(1.03)\right)
                        < .35 .
$$
This finishes (1). In particular one may substitute the right-hand side of (1) for the density threshold in [horizontal lifts §2](horizontal-lifts.md), conditional on the separate one-pivot transfer and its literature inputs.
