# Scoring the same surviving tips in several directions

[JOINT PROOF, provisional hand proof for independent audit] Use [private probes](private-probes.md) with a single observation experiment on the two shadows at an endpoint. The geometric input is the old overlap count of [activation cap (3b)](activation-cap.md), used with errors in [multiplicity gap (11)](../multiplicity-gap.md). The application here is to a weighted list with its own multiplicities, with no restriction on the deleted occurrences or hypothesis on a centre bit or a spectrum.

## 1. Statement

Assume a partial Latin square $E\subset X\times Y\times Z$, all parts of size $n$, at half density with $N=o(n^3)$ as in [private probes §1](private-probes.md). Set $R_0=1+N/n^2$ and $v_*=n/R_0$. With the usual shadow signs, write
$$
 \begin{split}
 Q_X(a,b,c)&=\frac2n\sum_{(a,j,k)\in E}h(b,k)h(j,c),\\
 Q_Y(a,b,c)&=\frac2n\sum_{(i,b,k)\in E}g(a,k)g(i,c),\\
 Q_Z(a,b,c)&=\frac2n\sum_{(i,j,c)\in E}f(a,j)f(i,b).
 \end{split}
$$
In each line the indicated coordinate of the tip is fixed, and the other two indices of the cell are summed. Take arbitrary weights $0\le w_\tau\le1$ on the triangles
$(a,s,t),(r,b,t),(r,s,c)$ with all three outer pairs missing. Let $m=m(a,b,c)$ be the sum of these weights at the tip. Use $0\le\gamma\le1/20$, $d=2\gamma$, $L=.44853$, and
$$
 T_3=\frac{\sqrt{1+2d}+2\sqrt{d(1-d)}}{3},\qquad
 T_2=\sqrt{\frac{L+(1-L)d}{3}}+\sqrt{\tfrac23(1-L)d(1-d)}.
$$
Write $x\ge y\ge z$ for the three absolute scores in decreasing order. On tips with $m\le C_0 v_*^{\gamma+o(1)}$ for any fixed $C_0>0$ we have
$$
 \boxed{\quad
  \max\left(\frac{2x+y+z}{4},\frac{2x+2y+z}{5}\right)\le T_3+o(1),
        \qquad \frac{2x+y}{3}\le T_2+o(1).
 \quad}                                                        \tag{1}
$$
Each fixed positive excess has total surviving weight $o(n^3)$, measured in the original units. The first test implies $x+y+z\le3T_3+o(1)$ and the second displayed bound involving $T_2$ implies $x+y\le2T_2+o(1)$. For instance:

* At $\gamma=0$, $x+y+z\le1+o(1)$, $x+y<.77334+o(1)$. If the sum tends to one, each absolute score must tend to $1/3$ outside the same negligible exceptions.
* At $\gamma=1/249$, $x+y+z<1.18653+o(1)$ and $x+y<.8854+o(1)$.
* At $\gamma=1/10000$, $x+y+z<1.02849+o(1)$ and $x+y<.79058+o(1)$.

For example, any family of positive original mass with $x+y+z\ge 1+\eta$ for a fixed $\eta>0$ must have surviving multiplicity exceeding every fixed multiple of $v_*^{c(\eta)}$ apart from negligible weight, for some $c(\eta)>0$. These are upper bounds for low multiplicity. There is no assertion that the high scores exist.

## 2. Two energies at one endpoint

Let an endpoint $i\in X$ have marginal atoms $O(1/n)$ and conditional atoms at most $\lambda=o(1/R_0)$ given data $U$. Set
$$
   e_{XY}(U)=\mathbb E_b(\mathbb E[f(i,b)\mid U])^2,\qquad
   e_{XZ}(U)=\mathbb E_c(\mathbb E[g(i,c)\mid U])^2
$$
where the free coordinates are uniform. Then, in mean positive excess,
$$
  2e_{XY}+e_{XZ}\le1+o(1),\qquad e_{XY}+2e_{XZ}\le1+o(1),\qquad
             \max(e_{XY},e_{XZ})\le L+o(1).                       \tag{2}
$$
The last estimate is [private probes §2.1](private-probes.md). For the others sample $i,i'$ independently given $U$. Write $P$ for their common label count, $D$ for their common symbol count, and $d_i,d_{i'}$ for the row sizes. For each common label the two images are used once by their respective row matchings. Unless both crosses are occupied, one image is missing in the other row. Thus
$$
       P+2D\le d_i+d_{i'}+B_{ii'},
$$
where $B_{ii'}$ counts double positives at common labels including repeats. This is the finite count in [activation defect (2)](activation-defect.md) on the full probe set. The diagonal costs at most $n\lambda$ in expectation and off diagonal the cost is $O(\lambda N/n)=o(n)$ by the pair atom bound and [fresh flip (3)](../fresh-flip.md). Degrees give $\mathbb E(d_i+d_{i'})=n+o(n)$. Expanding common labels and common symbols gives $\mathbb E P/n=(1+\mathbb E e_{XY})/4+o(1)$ and $\mathbb E D/n=(1+\mathbb E e_{XZ})/4+o(1)$. Exchange labels and symbols for the other inequality. Restricting to any positive-probability set of data preserves the assumptions and the conditional laws, proving the positive-excess form.

In particular for a mixture of the two uniform probe spaces with weights $\theta,1-\theta$ the mean-square cap can be taken as
$$
 A(\theta)=\begin{cases}
 1/3&1/3\le\theta\le2/3,\\
 tL+(1-t)(1-2L)&t=\max(\theta,1-\theta)>2/3 .
 \end{cases}                                                     \tag{3}
$$
For the first line take convex combinations of the first two tests divided by three. For the second, combine the test at $2/3$ with the single cap. All permutations of the parts are allowed.

## 3. An oriented mixture

Use first a general tip law with all pair atoms $O(n^{-2})$ and, for each endpoint, mutual information with the other two at most $(\gamma+o(1))\log v_*$. Independently choose an ordered pair of distinct parts $(I,J)$ from any fixed law. The third part $K$ indexes the matching. For each ordered pair fix a multiplier $\epsilon_{IJ}=\pm1$.

For each possible first part $I$ use one private history at its endpoint. The random coordinate for each report independently chooses a target part with probabilities $\Pr(J=\cdot\mid I)$ and then a uniform coordinate there. The input vector consists of the two incident shadow signs on this disjoint union. The history does **not** see the actual choice of $J$ or the other two tip vertices. At a last part $J$ use another independent history with mixture $\Pr(I=\cdot\mid J)$ and the sign vector multiplied on each component by $\epsilon_{IJ}$. Condition on the tip when generating all the private randomness. Unused parts and zero-weight coordinates may be dropped.

Take $A,B$ to be uniform upper bounds from (3) on the first and last histories respectively, so $1/3\le A,B\le L$. With $B_d=B+(1-B)d$, we claim
$$
 \boxed{\quad
  \left|\mathbb E_{I,J,\mathrm{tip}}\epsilon_{IJ} Q_K\right|
       \le \sqrt{A B_d}+\sqrt{(1-A)(1-B)d(1-d)}+o(1).
 \quad}                                                         \tag{4}
$$
In particular the orientation of a score may be chosen to improve its bound.

Here are the changes to [private probes §§2–4](private-probes.md). The stopping and likelihood proof there works on any fixed mixture of the coordinate spaces, using (2) for trimmed conditional laws and the corresponding cap $A$ or $B$ in the horizon. The covariance norms and the mean update use the same coordinate probability measure. If the first history is $U$ (including $I$), put $a'_U=\min(\|u\|^2,A)$ for its full mean $u$ on the mixture. Use $b'_V=\min(\|v\|^2,B)$ on the other side. Put the **outside expectation over the ordered pair** into the active brackets of private probes. For each orientation separately evaluate $x,u,x^*$ at the $J$ coordinate of the matching edge at $K$ and $y,v,y^*$ at its $I$ coordinate, with the same factor $2/n$.

For the first side, averaging out the private randomness at a fixed input leaves the pair atom bound for the input and the matching label. Hence each component's mass, squared mean and centered product admit the cut replacement of private probes (4). Conditional on $I,U$ the components occur with the original first-side mixture weights, so the resulting squared norm is the mixture norm. One must not replace the norm of an individual component by that norm before this averaging. The residual pays at most twice the full informative energy by dropping the mask and then taking the mixture. The same statements hold at $J,V$ with its own mixture. Conditional projection holds separately on every orientation, since the terminal variables are both other tip vertices, and the extra history on the opposite side depends only on a terminal vertex and independent randomness. The multiplier on a component is fixed throughout. Thus (4)–(5) of private probes apply with $B$ in the last-side projection, giving $[(y^*)^2]\le B_\delta+o(1)$ for $\delta=d/((1-\varepsilon^2)\tau)\le .11$.

The limiting scalar bound in §4 there becomes
$$
    \sqrt{as}+\sqrt{\delta(1-a-(1-A)s)},\qquad
           0\le a\le A,\qquad 0\le s\le B_\delta .
$$
The tangent at $(A,B_\delta)$ bounds it from above by the corner value. Indeed the two needed inequalities are
$$
 B_\delta(1-A)(1-B_\delta)\ge\delta A,\qquad
 A(1-B_\delta)\ge\delta(1-A)B_\delta .
$$
Both follow directly from $1/3\le A,B\le .44853$ and $0\le\delta\le .11$. Taking $\tau\uparrow1,\varepsilon\downarrow0$ yields (4).

## 4. Specialization to survivors

If (1) fails on positive original mass, retain a positive-mass violating sublist of fixed ordering, sign pattern and failed inequality. Normalize its weights. Each outer pair gives at most $n$ triangles, since in the displayed order of §1 any two of $a,b,c$ together with $s$ determine $r,t$ and the remaining vertex by the partial Latin property. Thus each pair cap holds. Each tip has atom $O(v_*^{\gamma+o(1)}/n^3)$, so relative entropy against uniform product bounds all three informations as required.

For either three-score inequality give each unordered endpoint pair its coefficient divided by the total, using both directions equally and signs that give the absolute scores on this sublist. At each endpoint the two incident coefficients are within a factor two, so $A=B=1/3$. Formula (4) yields $T_3$. For the two-score inequality orient both pairs **out of the common endpoint**, with weights $2/3,1/3$. This gives $A=1/3$, $B=L$ and the value $T_2$. This contradicts the selected excess. The two three-score bounds also give $x\le4T_3-(x+y+z)+o(1)$ and $z\ge2(x+y+z)-5T_3-o(1)$, proving the assertion about saturation.


## 5. Checks

[DATA] [Axis checks](check_axis_probes.py) test the finite overlap inequalities, with repetitions and double positives retained, on 9,120 row pairs from 114 boards. The triangle key and the six orientations were checked on 1,915 triangles at 905 tips including 434 multiple tips. The three choices of orientation weights gave 48 mixture norm identities and 268,380 terms in the projection checks with component-dependent signs. There are also 1,806 rational vertex tests for (3), a rational tangent margin check and rational checks of all the displayed numerical thresholds. No limiting assertion is verified by these tests.

