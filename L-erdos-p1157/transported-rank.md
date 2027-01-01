# Conditional four-corner concentration forces larger pin overlap

[PROOF, provisional hand proof] This strengthens the exponents in [transported overlap](transported-overlap.md). It uses the two incompatible signs on the same record, together with a second use of the conditional rank estimate. The two uses have different accuracy requirements.

## 1. Statement

Use the raw tests of that note. Set
$$
        v=\Delta+S_0+S_1,\qquad u=S_2+S_*,\qquad
        D_7=1+n^{-7}\sum_q G_7(q)^2\le R=1+K.
$$
Here $G_7$ is the punctured cube count with repetitions, $K=\mathcal N/n^4$ the ordinary cube parameter and $\Delta=(1/2-d)_+$. For all partial Latin tables,
$$
      \boxed{\quad 1\ll u+D_7 v(\sqrt v+u).\quad}                  \tag{1}
$$
In the regime $v+u=o(1)$ a stronger measured form is
$$
                     D_7 v I_X\gg 1                               \tag{2}
$$
on **every** axis. This improves the bound $D_7 I_X\gg1$ available from the unrestricted counts when $d\ge1/3$. The dependence on $v$ means that the cost-fifteen sign obstruction needs to occur on a more concentrated set of endpoint pairs than follows from counting split cubes alone.

## 2. A nonnegative array from signed rows

Use independent uniform keys on $X,Y$, with raw laws $\lambda_D,\lambda_E$ from [transported degree](transported-degree.md). Put $A(x,s)=J^X_{xs}/n^5=\mathbb E_D\lambda_D(x)\lambda_D(s)$. For the $XY$ shadow sign $f$ form the bounded nonnegative array
$$
                  C(x,s)=\mathbb E_E
               \left(\sum_y\lambda_E(y) f(x,y)f(s,y)\right)^2 .
$$
We claim the uniform column bound
$$
                       \sup_s\mathbb E_x C(x,s)\ll v .            \tag{3}
$$
In fact, for fixed $s$ split every $\lambda_E$ into its two restrictions by the sign $f(s,y)$. For either submeasure $\rho$, the mean of $\|L\rho\|^2$ is at most $S_0+w$ by (2) of transported degree, since the correction in absolute value costs at most $w$ and the positive test is monotone. The difference of their signed degrees on $X$ is the sum inside $C$, with factor two for the convention in $L$. The squared difference costs at most twice the sum of squares. Thus (3) holds with right side $16(S_0+w)$, which is $O(v)$ by (1) there. No uniformity over a growing list of random events is required. There is one common bound on the positive tests for all the restrictions.

On the other hand
$$
       \sum_{x,s} A(x,s) C(x,s)
           \ \ge\ \mathbb E_D b_D^2\,\mathbb E_E b_E^2
                         - O(\sqrt v+u) .                         \tag{4}
$$
The left side is precisely the raw signed four-corner average. Its negative mass costs $O(\sqrt v+u)$ by [transported overlap §2](transported-overlap.md). Both factors on the right are at least $d^8$ by the shadow rectangle lower bound and Cauchy. The conclusions only require a fixed positive lower bound in (4).

## 3. Pin on the concentrated set

Take $v+u$ smaller than a sufficiently small absolute constant. By (4), $C\le1$ and $\sum A\le1$, some absolute $\kappa>0$ gives the set
$$
              \mathcal L=\{(x,s): C(x,s)\ge\kappa\},
              \qquad A(\mathcal L)\ge\kappa.
$$
By (3) each $s$ has $O(vn)$ partners in this set. In particular $v>0$, and $|\mathcal L|\ll vn^2$. Deleting from this set the pairs with $J^X_{xs}<c n^3/v$ costs at most $O(c)$ of the measure $A$. Take $c>0$ sufficiently small.

Now use a pin with weight $G_7(s,y,z)/n^5$ at $(x,y,z)\in T$. The exact marginal on $(x,s)$ is $J^X_{xs}/n^5$, by closing the $YZ$ input. Delete pins with $G_7(s,y,z)>C_0 D_7 n^2$. Their total weight is at most $1/C_0$ by the definition of $D_7$ and pair uniqueness. With $C_0$ large a fixed positive mass remains. On this set the ratio of the fresh weight $J^X_{xs}/n^6$ to the pin weight is at least $c/(C_0D_7v)$. Also $D_7v$ is bounded below by a positive constant. Indeed for any remaining endpoint pair the **total** retained pin weight at that pair is at most $C_0 D_7/n^2$ since $x$ has at most $n$ entries. Multiply by $|\mathcal L|$. Taking the minimum of the two weights proves (2). Combine with (1) of transported overlap to get (1) here. Outside the small regime (1) follows by increasing the constant, since $D_7\ge1$.

The proof explains why lower-bounding only the total number of pins is insufficient for this improvement. Rank forces concentration even though the same pair of endpoints with a fresh corner has to avoid the sign found at the pin.

## 4. Distinct targets on the two scales

Let $U_l$ count distinct missing triples with three occupied pairs and group proof cost at most $l$ as in [transported overlap §5](transported-overlap.md). For $D=D_7$ we obtain
$$
 \boxed{\quad
   D^{2/3}(\Delta+K/n)
       +D^{4/3} K U_{11}/n^3+D^{2/3} K U_{15}/n^3\gg1 .\quad}     \tag{5}
$$
Indeed, if the left side tends to zero, the Cauchy estimates there give $v=o(D^{-2/3})$ and $u=o(D^{-1/3})$. This contradicts (1). In particular
$$
           R^{2/3}\Delta+R^{5/3}/n+R^{7/3}U_{15}/n^3\gg1 .        \tag{6}
$$
At $\Delta=o(R^{-2/3})$ and $R=o(n^{3/5})$ there are either $\Omega(n^3/R^{7/3})$ targets at cost at most eleven, or $\Omega(n^3/R^{5/3})$ at cost at most fifteen. These are inequalities on the original entries and include no assumption on a quotient.

For a sharper version let $r=\max_X n^2\|A_X\|_{\rm Frob}^2\le K$ with the raw pair matrices. The two coefficients $K$ multiplying target counts in (5) may both be replaced by $r$. Their only use is the Frobenius bound. For the actual hits at length fifteen the raw weight is exactly $n^2\|A_Y\|_{\rm Frob}^2/n$. Keep $K/n$ in (5) for the other three tests. Also $r\le D_7-1$ by Cauchy on the pin sum at each endpoint pair, which has at most $n$ terms. Indeed $\sum J^2\le n\sum G_7^2$.

## 5. Retaining the length interval after one deletion

Assume
$$
                  D^{2/3}\Delta=o(1),\qquad
                  R D^{4/3}=o(n).                                \tag{7}
$$
For each fixed $\epsilon>0$ there is one shape on $l$ slots with the following conclusions. Constants in the disjoint list and the surviving certificate counts may depend on $\epsilon$.

| Length | Distinct original targets | Simultaneously retained disjoint triangles | Ordered certificates per retained target |
| --- | --- | --- | --- |
| $9,11$ | $\Omega(n^3/(R D^{4/3}))$ | $\Omega(n/(R D^{4/3}))$ | $\Omega(n^{(l-3)/2}/D^{2/3})$ |
| $13,15$ | $\Omega(n^3/(R D^{2/3}))$ | $\Omega(n/(R D^{2/3}))$ | $\Omega(n^{(l-3)/2}/D^{1/3})$ |

After the same deletion of at most $\epsilon n^2$ entries, every retained target has its three actual owners and both minimum costs between seven and $l$. The costs are the signed incidence cost and the conjugated cyclic word cost without pins. In particular $R=o(n^{3/7})$ suffices for the size condition in (7).

In fact (1) gives some raw success of order at least $D^{-2/3}$ in the first case or $D^{-1/3}$ in the second. Otherwise the right side is too small even allowing the error from $\Delta$. Apply the counting and protection argument of [transported overlap §6](transported-overlap.md) starting **after** the success lower bound there with $L=D^{1/3}$. Its hypothesis on $I$ was used only to obtain that initial lower bound. Now the own-deletion loss $O(\sqrt{K/n})$ is $o(D^{-2/3})$ by (7), so the argument applies without change. No further use of the small-error hypothesis is made in the deleted table.

A loose triangle at a missing $(x,y,z)$ has tips $r,p,w$ in its owners $(r,y,z),(x,p,z),(x,y,w)$. The preceding results do not assert that a pair among these tips is occupied. Such an extra claim would concern the actual four-set problem.
