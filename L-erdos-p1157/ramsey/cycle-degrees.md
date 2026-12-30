# Degree constraints on low-score arcs inside arbitrary marks

[JOINT PROOF, provisional] This treats the general two-cell mark left open in [cycle surplus §5](cycle-surplus.md). Use one orientation of [centre split (2)](../centre-split.md) on **every induced sublist**, then compare the increasing rearrangements of the two omitted degrees. The last scalar estimate is designed to survive averaging over varying matching sizes.

## 1. Statement

Use the half regime, $N=o(n^3)$ and $K_+=o(1)$. Fix any $D\subset E$ of density $d=|D|/n^2\ge d_0>0$. In the notation of [sublist centres §1](sublist-centres.md) let $\mathcal M$ consist of triangles
$$
      ((a,s,t),(r,b,t),(r,s,c))
$$
with all three outer holes and with the **first and middle** cells in $D$. There is no restriction on the last cell. Then
$$
 \boxed{\quad
   \Pr_{\tau\in\mathcal M}\{Q_\tau\le d/8\}
                 \le 937/1250+o(1)=0.7496+o(1).\quad}              \tag{1}
$$
This works for data-dependent marks, also for the middle and last cells after transposition. The scale $d$ here is the density relative to $n^2$. For the stronger normalization using the density of a label set one needs both orientations. Applying (1) directly to that mark gives only $d=\rho/2+o(1)$.

## 2. Passing to each large matching

At a symbol $t$ let $m=d_t$ be the number of marked cells in its matching. The vertices are these cells. Use the full arc matrix $T$ of $\mathcal M$ at $t$, from the middle cell to the first, so that each arc corresponds to one triangle. Outside $o(n)$ symbols the cut error of $T-1/2$ is $o(n^2)$ uniformly by the angle errors and the cut bound on $F$. The following also holds outside $o(n)$ symbols, uniformly over *every* set $A$ of arcs in this matching, with $C(A)$ the number of ordered directed triangles on them.
$$
            \frac4{3n}C(A)\le\sum_{\tau\in A} Q_\tau+o(n^2).       \tag{2}
$$
Indeed choose $A$ maximizing the difference at each $t$, allowing the empty set. Their union is a permissible list in centre split (2). The $Z$ cycles add, the $X$ cycles are nonnegative, and $8n^3 K_+=o(n^3)$. This gives the asserted uniform estimate by averaging. This argument imposes no smallness of the error at a particular prescribed symbol.

Fix a sequence of good matchings with $m=\Omega(n)$. Let $L$ be a list of arcs all having $Q_\tau\le q$, and put $B=T-L$ in adjacency matrix notation. One may take any bounded nonnegative threshold varying with the matching. Use the following normalization:
$$
 c=3nq/m,\quad p=2|L|/m^2,\quad
 x_i=2\deg_B^+(i)/m,\quad y_i=2\deg_B^-(i)/m,\quad
                         H=\mathbb E_i x_i y_i .
$$
Thus the mean of either degree function is $1-p+o(1)$. For every $A\subseteq L$,
$$
        \frac{8C(A)}{m^3}\le c\frac{2|A|}{m^2}+o(1).              \tag{3}
$$
We can pass to limits of $c,p,H$ and use the same letters for these limits. If $c\ge1$ we will need only $p\le1$.

Use cycle units $m^3/8$. Replacing full arcs by $1/2$ in $TTT,BTT,BBT$ gives respectively $1+o(1),1-p+o(1),H+o(1)$. In each replacement fix the third vertex and use the cut estimate on the two remaining indices, even when both other arcs are selected. Since $BBB\le BBT$, expanding the retained cycle count and using (3) gives
$$
                        (3-c)p\le2-2H                             \tag{4}
$$
in the limit. The crucial point is to lower bound $H$ away from zero without having regular omitted degrees.

## 3. Two degree quantiles

For any subset $U$ of vertices of relative size $r$ write $b=2|B\cap U^2|/m^2$. The full cycles inside it have mass $r^3+o(1)$. Those with a specified omitted arc have mass $rb+o(1)$ by the same two cut replacements. Thus by (3) on the arcs of $L$ inside $U$,
$$
             r^3-3rb\le c(r^2-b)+o(1).
$$
For $r>c$ this gives in the limit
$$
                 b\ge F_c(r)=r^2\frac{r-c}{3r-c}.                \tag{5}
$$
Use $F_c=0$ on $[0,c]$. Each of the sums of $x_i$ and $y_i$ on $U$, divided by $m$, is at least $b$. They can now be minimized on **different** sets.

Let $X,Y$ be limits of the increasing quantile functions of $x,y$ on $[0,1]$. For example, take a diagonal subsequence at rational continuity points using the uniform bound two and monotonicity, obtaining almost everywhere and hence $L^1$ convergence. Take in turn the $\lfloor rm\rfloor$ smallest values on each side in (5). By continuity of the integrals,
$$
          \int_0^r X\ge F_c(r),\qquad \int_0^r Y\ge F_c(r)
                      \qquad(0\le r\le1).
$$
For $c>0$ the derivative for $r>c$ is
$$
     F_c'(r)=2r/3-2c/9+\frac{2c^3}{9(3r-c)^2}
                   \ \ge\ 50r/81-32c/243 .
$$
The derivative is convex on $(c,\infty)$, and the line is its tangent at $4c/3$. For $c=0$ use $F_0'=2r/3$. Put $f_c(r)=1_{\{r>c\}}(50r/81-32c/243)$, an increasing nonnegative function. The preceding integral inequalities therefore hold with $\int_0^r f_c$ on the right.

The elementary rearrangement inequality gives $H\ge\int_0^1 X(u)Y(1-u)\,du$, by oppositely sorting the finite lists first. Against a nonnegative decreasing function each increasing quantile can be replaced in a lower bound by $f_c$, by integration of its initial intervals. First replace $X$ against $Y(1-u)$, then $Y$ against $f_c(1-u)$ after reflection. This yields
$$
 \begin{split}
 H&\ge\int_0^1 f_c(u)f_c(1-u)\,du\ =:\ h(c),\\
 h(c)&=(1-2c)_+\left[
          \left(\frac{25}{81}-\frac{32c}{243}\right)^2
            -\frac{2500}{12\cdot81^2}(1-2c)^2\right].            \tag{6}
 \end{split}
$$
The formula integrates the product on $[c,1-c]$ when this interval is nonempty. Neither degree list has been assumed to be the reverse of the other.

## 4. Averaging the varying thresholds

For every limiting $c\ge0$, (4) and (6) imply
$$
                 p\le P(c)=\frac{937}{1250}
                        +\frac25\left(\frac83c^2-c\right).        \tag{7}
$$
For $c\ge1$ the right side is at least one and increasing. On $0\le c\le1/2$, putting $u=c-3/8$, the difference $(3-c)P(c)-2+2h(c)$ is
$$
   \frac{124157}{393660000}+\frac{86984}{4100625}u+
          \left(\frac{735538}{295245}-\frac{185408}{295245}u\right)u^2 .
$$
The coefficient in parentheses exceeds two, the constant exceeds $3/10000$, and the linear coefficient is less than $22/1000$ in modulus. Completing the square gives positivity. On $1/2\le c\le1$, using $v=c-1/2$, the difference is
$61/1500+(1063/1250)v+(2-16v/15)v^2$, again positive.

Apply (7) with $q=d/8$ and $c_t=3nd/(8d_t)$ at each nonempty matching. The bound holds with an additive $o(1)$ uniformly at good symbols with $d_t\ge\epsilon n$ for fixed $\epsilon>0$ by the subsequence proof. For smaller matchings take $\epsilon<3d_0/8$ sufficiently small that $P(c_t)\ge2$, a trivial upper bound even without the cut approximation. Exceptional symbols cost $o(n^3)$ arcs. Use weights $d_t^2$ since $|\mathcal M|=\tfrac12\sum_t d_t^2+o(n^3)$. The quadratic correction has nonpositive total weight, because
$$
 \sum_{d_t>0}d_t^2\left(\frac83 c_t^2-c_t\right)
      =\frac{3nd}{8}\left(nd\,\#\{t:d_t>0\}-\sum_t d_t\right)\le0 .
$$
Here $\sum_t d_t=n^2d$. This proves (1).

## 5. Multiplicity after arbitrary quarter deletion

Retain any $\mathcal L\subseteq\mathcal M$ of size at least $3|\mathcal M|/4$. At least $(1/2500-o(1))|\mathcal M|$ of its occurrences have $Q_\tau>d/8$. On a positive proportion of these one also has $D_4m_{\mathcal L}\ge c_0>0$ by [cycle surplus §3](cycle-surplus.md), where both tests refer to the current list. Under the product assumption of [sublist centres (1)](sublist-centres.md) on $\mathcal L$, or the spectral condition of [arm energy §5](arm-energy.md), for any fixed $C>0$ a positive proportion of $\mathcal L$ has all three properties
$$
             Q_\tau>d/8,\qquad D_4m_{\mathcal L}\ge c_0,\qquad
                   m_{\mathcal L}> C v_*^{d_0^2/509}.             \tag{8}
$$
Indeed $(8\cdot 2.82)^2=508.9536<509$. Without either condition, failure of a positive tail on some subsequence gives the paired arm and rank conclusions of arm energy there by retaining the high-score low-multiplicity part. Neither (1) nor (8) gives the missing-centre analogue or the strict half-density gap.

## 6. Checks

[DATA] [Integer and rational checks](check_cycle_degrees.py), seed 1157420, used 890 finite adjacency matrices with the full reference normalized to one, including every binary matrix through order three. The program obtains the cap from all induced vertex subsets, then checks the two opposite rearrangements and (4), (6), (7). It performed 2,873 pairs of nontrivial initial-interval comparisons, 3,240 tangent tests, 1,001 checks of the coefficients and 400 tests of the weighted correction, including 240 lists with both empty and nonempty matchings. The transfer from actual angles and all limiting steps are hand arguments.

