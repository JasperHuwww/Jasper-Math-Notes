# Two degree hypotheses suffice at the quarter threshold

**Update, 2026-12-30.** At density tending to half with subcubic one-pivot count, [ambient switches](ambient-switches.md) now gives $P(T)\le1/8+o(1)$. The grid-only hypothesis of this note is different.

[PROOF, provisional hand proof] This strengthens the marked case of [quarter prism](quarter-prism.md). We use [grid switching](grid-switching.md) and its two rules, the positivity on the outer pair as well as the negativity on the inner pair. The whole-table case and sharpness remain as in quarter prism.

## 1. Statement

In the marked alternative of quarter prism §1 assume the lower bound on marked degrees in just **two** parts $X,Z$. Thus for $U=X,Z$,
$$
            \mathbb E_{u\in U}(1/2-\deg_E(u)/m)_+=o(1).
$$
If the mark $E$ has $o(m^4)$ grids then
$$
                          P(T)\le |T|/(4m^2)+o(1).                \tag{1}
$$
In case $P(T)\to1/4$ the four group charts of [prism charts §§2–3](prism-charts.md) still follow. The remaining part $Y$ needs no degree hypothesis. We do use the signing available at labels in this part at the very end.

Thus for each fixed $\xi>0$, $P(T)\ge1/4+\xi$ implies the conclusion (4) of [two pivot prisms](two-pivot-prisms.md), in particular cubic matched counts in **each** prescribed direction for every mark of density at least $1/2-\epsilon(\xi)$. Indeed for a failing direction $Y$, $E_{XZ}$ has cut discrepancy $o(1)$ from half by [half cap §1](half-cap.md). This gives both degree hypotheses. [Grid crosses §1](ramsey/grid-crosses.md) gives grid scarcity of $E$. This contradicts (1). When no pivot is prescribed, [prism charts (1)](prism-charts.md) goes strictly below this threshold.

## 2. Pricing the third role

Use the notation of quarter prism §§2–3, including $c_U,d_U^\pm,\alpha_U$ and the measure $\int_T$ of mass $m^{-2}$ per cell. Retain the representations passing the internal negative tests in $X,Z$ only. The normalized prism loss is still $o(1)$, and the outer positive estimate (4) there holds for $X,Z$. Write $a=c_X(e)$, $b=c_Z(e)$, $h_U=\alpha_U(e)/m$. Since the arms at only **one** common internal vertex already determine the triangle, (2) there gives in mean positive excess
$$
            h_X\le1-b,\qquad h_Z\le1-a,\qquad
                  h_Y\le1-\max(a,b).
$$
The three $h$ have the same integral, each counting the retained list once. Therefore
$$
 \begin{split}
   2P &\le \int_T (a h_X+b h_Z)+o(1)\\
      &=\int_T\big((a-1/3)h_X+(b-1/3)h_Z+(2/3)h_Y\big)+o(1)\\
      &\le\int_T\big((a-1/3)_+(1-b)+(b-1/3)_+(1-a)
                                   +(2/3)(1-\max(a,b))\big)+o(1).
 \end{split}                                                       \tag{2}
$$

With $g(v)=(1-v)(v-1/2)|v-1/2|$ the last integrand plus $g(a)+g(b)$ is at most $1/2$, with equality only at $a=b=1/2$. Here is a direct check, taking $a\le b$.

* For $b\le1/3$ use $g(a)\le g(b)$ and set $y=1/2-b$. The resulting bound is $(1/2+y)(2/3-2y^2)\le1/3+2y/3-y^2\le4/9$.
* For $a\le1/3\le b$, before the $g$ terms the slope in $b$ is $1/3-a\ge0$. Use $b=1$ there and $g(b)\le1/54$. With $y=1/2-a$ the bound becomes $(1/2+y)(2/3-y^2)+1/54$, at most $26/54$ by maximizing at $y=1/3$.
* For $1/3\le a\le b$, before the $g$ terms the excess over half is
$$
               -2(a-1/2)(b-1/2)-(b-a)/3 .
$$
For $b\le1/2$ this gives the claim directly. If $a\le1/2\le b$, put $u=1/2-a\le1/6$ and $v=b-1/2\le1/2$. Then $2uv\le(u+v)/4$ by monotonicity of $2uv/(u+v)$, and $g(b)\le v/16$. This is strict in the desired bound unless $u=v=0$. If $a\ge1/2$ use $u=a-1/2$, $v=b-1/2$ and $g(a)+g(b)\le(u^2+v^2)/2$. The excess is at most $-uv+(v-u)^2/2-(v-u)/3$, again negative except at zero.

The two added terms have zero integrals by quarter prism (3), proving (1).

## 3. Recovering a balanced bit on the part with no degree bound

At $P\to1/4$ we have near-fullness of $T$, $a,b\to1/2$ in cell mean, and $h_X,h_Y,h_Z\to1/2$ in cell mean, since the three coefficients in (2) tend to positive constants. As in quarter prism §4, equality in the two outer bounds gives $d_X^+,d_Z^+\to1/2$, so the signed proportions tend to one in these two parts. On the retained list $m'(\omega)/m\to1/2$ in triangle mean. As before, each of the two internal negative tests agrees almost everywhere with the retained list.

Use the letters $r,t,z$ on the three independent internal parts. In the sign notation of quarter prism (8) we now have only
$$
                  a(r,t)a'(r,z)=c(r,z)c'(t,z)
$$
outside probability $o(1)$. Fixing a typical $z$ first gives $a(r,t)=u(r)\lambda_Y(t)$ in mean, with $\lambda_Y$ balanced up to $o(1)$ by the balance at $X$. Since the actual cells have $a'(r,z)=a(r,T_Y(r,z))$, where $T_Y$ returns the $Y$ coordinate, the retained list differs on only $o(m^3)$ internal triples from
$$
                    \lambda_Y(T_Y(r,z))=-\lambda_Y(t).            \tag{3}
$$
Indeed typicality on the $XY$ projection carries over to the $XZ$ projection along the actual cells. Missing cells can be discarded. The outer $Y$ vertex has the opposite bit to the internal one.

## 4. One marked matching recovers the other two bits

Although the $Y$ negative test was omitted in §2, by grid switching §5 its violations cost $o(m^4)$ in paired mass. Hence they cost $o(m^3)$ on the retained list by its multiplicity conclusion. Pick a single $t\in Y$ with at least $m/4$ marked cells, with $m-o(m)$ cells in its full matching, and with $o(m^2)$ exceptions to (3) and to the negative test on the retained list. This is possible since the mean marked proportion is at least $1/2-o(1)$, and all other properties hold for almost all $t$ with slowly chosen errors.

Let $B(r,z)$ indicate the left side event of (3) for this fixed $t$. Its row and column sums are $m/2+o(m)$ in mean absolute error by near-fullness and balance of $\lambda_Y$. The signed and residual partition on the matching at $t$ induces one partition on $X$ and one on $Z$. Their corresponding sizes agree. On all but $o(m^2)$ entries of $B$ of value one, the two vertices are in opposite signed classes or both residual.

At least one signed class has linear size since it contains at least half the signed cells, which include all the marks there. On its rows the column set of opposite sign must have size at least $m/2-o(m)$ by the row sum bound. The same argument starting with that class shows the two signs are balanced, and the residual has size $o(m)$. The opposite-sign rectangle union therefore has measure $1/2+o(1)$ and agrees with $B$ up to $o(m^2)$ entries. Using the two signs on rows and columns, and absorbing the fixed $\lambda_Y(t)$ into one of them, we obtain balanced tags with
$$
                 \lambda_X(r)\lambda_Y(t')\lambda_Z(z)=1
                       \quad\text{for almost all }(r,t',z)\in T.
$$
This identifies (3) with the negative products on the inner triples. From here quarter prism §5, starting at its point prediction, and prism charts §§2–3 apply verbatim.

## 5. Exact scope of the one-direction reduction

The first assertion below implies the second.

1. For a prescribed orientation every sufficiently large finite group table has cubic matched-rectangle supersaturation on marks of density at least $1/2-\epsilon$, for some absolute $\epsilon>0$.
2. The same uniform statement holds on partial Latin tables with $P(T)\ge1/4-\epsilon$, after possibly changing the constants.

The forward implication follows by the contrary sequence in §1 and the four charts just proved. The cut of the one relevant projection gives half density on each chart. A permutation of axes of a group table can be absorbed into an isotopy by using $xyz=1$, cyclic permutation, and simultaneous inversion with reversal. We do not obtain a converse from the double of [four charts §6](four-charts.md). Pulling the same mark to each of its four blocks can allow mixed matched rectangles. The use of disjoint palettes in prism charts §4 concerns a different hypothesis.

[DATA] [Checker](code/check_codex_grid_switching.py) checked 4,753 two-variable prices, 6,545 three-variable prices, 9,195 choices of the signed and residual sizes, and 350 balanced classifications through size ten. These computations are independent of the limiting proof.
