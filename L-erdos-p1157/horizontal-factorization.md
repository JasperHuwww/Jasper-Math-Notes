# Crossed mass and the structure at the product threshold

[PROOF mod the relative product cap and its inputs, provisional.] This is for ordinary marks. We do not infer (1) below from scarcity with an additional finite matching condition.

## 1. A linear loss

Work in [horizontal product §§1–2](horizontal-product.md) or [several commutator primes](horizontal-product-crt.md). Write $\Lambda$ for the single-pivot parameter and $L=\Lambda^j$ for the threshold with $j$ tested pivots. On the cover write $s$ for the projected cell and $Z$ for the whole elementary central product. Extra abelian projected factors can be retained as in horizontal product §7. Assume the **unrefined** four-mark average of $0\le f\le1$ vanishes at every tested pivot. At each of them we have
$$
                     \mathcal C_d(f)\le 2(L-\mathbb E f)+o(1).      \tag{1}
$$
This compares actual crossed pairs with the deficit even if the deficit is fixed positive. The same assertion holds with $L=\lambda_3^\infty$ for one or more pivots when the derived exponent divides three, using the earlier quadratic relative bound.

Suppose first $L>0$. Fix $\epsilon>0$. At pivot $d$ choose on each projected cell a plus partition as in [central cap §3](central-cap.md) giving a conditional expectation $M$ with residual plus norm at most $\epsilon$. The indicator $1_{\{M>L\}}$ is a bounded test for this fixed tolerance. By (4) of horizontal product,
$$
            \mathbb E(M-L)_+=o(1),\qquad
            \mathbb E(L-M)_+=L-\mathbb E f+o(1).                  \tag{2}
$$
Indeed conditional expectation gives equality if $M$ is replaced by $f$ inside the signed integral on that indicator. We also have $\mathbb E(r-L)_+=o(1)$ for the mean $r$ on any row, using the indicator of the rows with excess. The analogous statement holds on columns. We use both statements on the full board of the cover. The relative bound from §7 there permits a test separately over every fixed pair of abelian-component inputs, so these assertions also hold when the step is still uniform on all factors.

At matched positions $A,B$ and crossed positions $C,D$ the conditional plus estimate gives
$$
                    \mathbb E M_A M_B f_C f_D \le 2\epsilon+o(1).
$$
All projected starts and steps may be fixed first. The remaining three central variables are independent uniform, and the two replacements are against arbitrary bounded partners. Now
$$
 L^2-M_A M_B \le L\big[(L-M_A)_++(L-M_B)_+\big].
$$
Conditional on $A$ the expectation of $f_C f_D$ is at most the row mean at $A$, since one of the inputs ranges uniformly over that row. The same is true conditional on $B$ by reversing the step. Thus the right side after multiplication by $f_C f_D$ has mean at most $2L^2(L-\mathbb E f)+o(1)$ by (2) and the row cap. Divide by $L^2$ and let $\epsilon$ decrease to zero. If $L=0$, the relative bound already gives $\mathbb E f=o(1)$, proving (1) as well.

## 2. Simultaneous factorization

Assume now $\mathbb E f\to L>0$ with $D$ coprime to six in the squarefree case (or a single prime $p\ge5$). There are sets $E_{d,s}\subseteq Z$ at all tested pivots such that with $U_d=1_{E_{d,s}}(w_d)$, in the coordinates (5) of horizontal product,
$$
 \begin{split}
 \mathcal C_d(U_d)&=o(1),\qquad
   \mathbb E_s\|1_{E_{d,s}}-\Lambda\|_{U^5(Z)}=o(1),\\
 \left\|f-\prod_d U_d\right\|_1&=o(1).                             \tag{3}
 \end{split}
$$
The individual sets can be taken from actual conditional probabilities, with a threshold independent of the order of the group. In particular fractional marks at this density must approach indicators in mean. None of this assumes that positivity of $\Lambda$ has been established.

At pivot $d$ let $a_{d,s}$ be the conditional mean of $f_s$ at fixed $w_d$. Take $E_{d,s}=\{a_{d,s}>\tau\}$ with $\tau\to0$ so slowly that $\mathcal C_d(f)=o(\tau^2)$ at every tested pivot by (1). Given projected inputs and projected step, and the sum of the first crossed cell, the other sum is determined. The two central lifts given these sums are independent uniform by [horizontal pivots §3](horizontal-pivots.md). This uses only addition in the centre and the biadditive cocycle, so also holds on the product charts. Therefore $\mathcal C_d(U_d)=o(1)$. Also
$$
                      \mathbb E f(1-\prod_d U_d)\le j\tau .        \tag{4}
$$
Each $U_d$ separately satisfies the single-pivot relative cap at $\Lambda$, since its corresponding four-mark count is at most its crossed count.

We detail the near saturation of *each* such cap. Replace any selected sublist of these indicators successively by the constant $\Lambda$ in an upper bound for the mean product. The error in the increasing direction of the original product is $o(1)$. Indeed, for each removed factor, condition it at each $s$ on the primary polynomial readings of a bounded quartic factor on its one argument, with $U^5$ residual at most a fixed $\epsilon$. This uses the inverse theorem as in horizontal product §2 or horizontal product CRT §2. Two other forms at most remain. Their kernels change the target by units (the determinants are $\pm3$), so repeated differences bound the error by $\epsilon$. The new conditional mean has positive part above $\Lambda$ averaging $o(1)$ by testing its excess event in the single-pivot relative bound. The remaining factors are nonnegative and at most one. Let $\epsilon$ decrease after the limit. In particular, leaving one specified factor until last gives
$$
 \Lambda^j-o(1)\le\mathbb E\prod_d U_d
                 \le\Lambda^{j-1}\mathbb E U_{d_0}+o(1)
                 \le\Lambda^j+o(1).
$$
This proves that all means tend to $\Lambda$. It gives the last assertion of (3) by (4). Each single-pivot bound is now two-sided in averaged absolute discrepancy against every bounded test family, by applying it also to complements. If the middle assertion of (3) failed, $U^5$ inversion on a positive fraction of cells would give fixed positive correlation with a private quartic phase. Its real and imaginary parts are bounded combinations of allowed tests. Choosing the component and the sign separately on each cell contradicts that discrepancy. This proves (3).

## 3. Profiles and a converse

We have the more explicit conclusion
$$
              \mathbb E_{s,w}|a_{d,s}(w)
                  -\Lambda^{j-1}1_{E_{d,s}}(w)|=o(1).               \tag{5}
$$
Indeed test the difference after replacing $f$ by its product in (3) against the sign of the difference, a bounded function of $s,w_d$. Replace each other factor by its constant in turn. The tested function and the factor $U_d$ group together at the same form. Each replacement error tends to zero by the $U^5$ estimate in (3) against at most two other distinct forms. This proves (5) by duality. In (3) one may consequently change each threshold $\tau$ to any fixed number strictly between $0$ and $\Lambda^{j-1}$, since the indicators change in $L^1$ by $o(1)$. All crossed means change by $o(1)$ by uniform marginals, and so do the averaged $U^5$ norms by expansion of the cube and Jensen.

In intrinsic group coordinates this last test can use
$$
                  a_d(x,y)=\mathbb E_{z\in G'} f(xz,yz^{-1})
$$
in the pivot's two inputs. The fibres of the map from the cover are uniform, and varying one central input while keeping the sum fixed acts precisely by these opposite multiplications. Thus the fixed-threshold sets descend even if the central cover is redundant.

Conversely, marks $U_d$ depending only on the indicated sums and projected cells, with $\mathcal C_d(U_d)=o(1)$ and means tending to $\Lambda$, automatically satisfy the $U^5$ assertion by their individual relative bounds. Their product has mean $\Lambda^j+o(1)$ by the same telescoping with pairwise unit determinants. Every $[0,1]$ mark at $o(1)$ distance from the product has the same limiting density and vanishing four-mark averages. This proves the claimed description of all extremizers in this regime. At three one may instead apply the one-pivot support argument separately at each tested pivot. The product and distinct-directions arguments in §§2–3 are not required there.

## 4. Local checks and bounded primary extension

The [checker](code/check_codex_phase_descent.py) tested the pointwise deficit inequality on 1,331 triples of values and the independence of the two crossed lifts on 150,941 scalar pairs. Under [the bounded derived exponent theorem](horizontal-product-rings.md) the same proof works with $\Lambda=\Lambda_D$ for any fixed $D>1$ coprime to six. Only the relative bound, ordinary $U^5$ inversion and the units in (5) of horizontal product are used in the deduction.
