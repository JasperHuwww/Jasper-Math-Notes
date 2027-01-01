# Distinguishing the two shorter tests from the two longer ones

[PROOF, provisional hand proof] Use [transported degree](transported-degree.md) and the raw overlap $I$ in [fifteen overlap (1)](fifteen-overlap.md). All probabilities below involving raw laws are subprobabilities. The proof uses the actual letter assigned to every occupied pair.

## 1. Four finite tests

Write $S_2$ for the maximum success with two successive transports of a raw page law, using fresh independent matching letters. Allow all orderings. The lengths for $S_j$ are $9+2j$ by [fifteen rank §2](fifteen-rank.md). Define $S_*$ by the following rule, maximizing over the order of the axes.

* Use independent uniform page keys $D,E$ on $X,Y$. Take $s$ with raw weight $\lambda_D$, and $y,t$ with product weight $\lambda_E\otimes\lambda_E$.
* For $D=(a,b,c)$ use $P_D=M_c M_b^{-1}M_a$ with $M_a:Y\to Z$ the partial matching through $a$. Keep the event that $z=P_D y$ is defined and all three pairs of $(s,t,z)$ are occupied.

This is the fifteen-slot test, using a punctured cube and a split cube. All four tests include hits that are themselves entries. In the proof norm on unpinned cyclic entry words their costs are upper bounds. For the finite tests no group calculation is required.

We have
$$
       \boxed{\quad I\ll \sqrt{\Delta+S_0+S_1}+S_2+S_* .\quad}     \tag{1}
$$
In particular the error in the thirteen- and fifteen-slot tests need only be small on the scale of $I$, whereas nine and eleven enter on its square scale.

## 2. Sign estimates in the raw measures

Set $v=\Delta+S_0+S_1$. By [transported degree (1)](transported-degree.md), $w\ll v$. Put $f=2F-1,g=2G-1,h=2H-1$. For any of the laws $\lambda$ after $j=0,1,2$ steps, before conditioning on survival, (2) there gives
$$
                  \mathbb E\|L\lambda\|^2\le S_j+w.              \tag{2}
$$
Indeed the mean marginal is bounded by $1/n$, also after fixed transports by partial injectivity. At zero transports the event $f(s,y)=g(s,z)$ with $(x,y,z)$ actual, in the experiment defining $S_0$, costs at most $2S_0+w$. The positive part of the signed count is at most $S_0$ and its signed mean is at least $-w$.

Start with $\lambda_E$ on $Y$, of mass $b_E$, and let $m$ be its mass on the domain of $P_D$. At each step the difference between the next mass and half the current one is a signed degree from (2) against a fresh uniform letter. Squaring the three-term sum gives
$$
                   \mathbb E(m-b_E/8)^2\ll v+S_2.                \tag{3}
$$

In the experiment of $S_*$, before the occupancy requirement, the error mass in
$$
                    f(s,t)g(s,z)h(t,z)=-1                        \tag{4}
$$
is $O(\sqrt v+S_*)$. Indeed expand $8F(s,t)G(s,z)H(t,z)$. Each linear and quadratic signed term integrates to $O(\sqrt v)$ by (2) at zero moves. For $f,fg,fh$ first average a variable appearing only in $f$, then drop the path and the extra $y$ weight in the absolute bound. For $g$ and $gh$ average $s$, then use the marginal bound $1/n$ on the path output given $D$ by injectivity and the initial $y$ marginal. For $h$ average $t$ and use the fresh last step to bound the output marginal given $E$. This proves (4) with the stated charge.

For fixed $D,E$ let $\eta$ be the minimum mass of disagreement between $f$ and a product of two signs on $\lambda_D\times\lambda_E$. By (4), $\mathbb E m\eta\ll\sqrt v+S_*$. When $m\ge b_E/16$, the error of the four-corner product identity on the raw pair of draws from each law is at most $4 b_D b_E\eta\le64m\eta$. Otherwise it is at most $b_D^2 b_E^2\le256(m-b_E/8)^2$. Equations (3) and (4) give mean error $O(\sqrt v+S_2+S_*)$. Here $v$ is absolutely bounded.

Use these same four draws $x,s,y,t$ and restrict to $F(x,y)=1$ with actual $z=T(x,y)$. By the zero-step estimate at the start of this section,
$$
                    f(s,t)g(s,z)h(t,z)=+1                        \tag{5}
$$
with the same order of error. The two substitutions $f(s,y)=-g(s,z)$ and $f(x,t)=-h(t,z)$ use only one-pair marginals bounded by $1/n$ for the opposite axis.

## 3. Comparing identical records

Put $A=J^X/n^5=\mathbb E_D\lambda_D\lambda_D^\top$, $B=J^Y/n^5$ on the other part. Write $G_7(s,y,z)$ for the number of ordered punctured cubes at that target. Restrict (4) to $H(y,z)=1$ with actual owner $x$. At the same $(x,y,z,s,t)$, (4) and (5) now have weights
$$
                  n^{-4}G_7(s,y,z)B(y,t),\qquad A(x,s)B(y,t).
$$
They require opposite signs. Their common mass, with the pointwise minimum summed first over $t$, equals
$$
       \frac1{n^5}\sum_{(x,y,z)\in T,s}
             \min\{G_7(s,y,z),J^X_{xs}/n\}\,n\sum_t B(y,t).        \tag{6}
$$
The last factor is $n\sum_t B(y,t)=n\mathbb E_E b_E\lambda_E(y)$. We need a lower bound outside a small exceptional set. For any set where the last factor is below $\theta$ and $a_y\ge c$, Cauchy gives its density at most $\theta/c^2$, which alone would give an extra power loss. We instead treat small keys on the $Y$ side directly in §4.

## 4. Restoring the opposite marginal without a loss at small keys

Use the following dichotomy to bound the raw overlap. Write $b_D^{X},b_E^{Y}$ for the raw masses. At either axis,
$$
                 \mathbb E(b_E^Y-1/16)^2\ll\sqrt v .               \tag{7}
$$
Here and below we may assume $v$ small. To prove this, the global shadows have cut error $O(\sqrt v)$ from half by (2) for laws restricted to arbitrary subsets at zero moves, the bound $w\ll v$, and the marginal lower bound $a_y\ge c>0$ outside density $O(v)$. The last bound follows from qualitative cut convergence in transported degree §3. Every vertex of degree at least $n/4$ has at least $n/4-o(n)$ entries whose other two vertices have degree at least $n/4$, and each extends to at least $(1/32-o(1))n^2$ rectangles by the cut on their two neighbourhoods. For the cut estimate one may multiply a law by $c/a_y$ on retained vertices in the tested subset and by zero elsewhere. The resulting marginal on that subset is $c/n$.

The first moment of $b_E^Y$ is the opposite shadow rectangle density $1/16+O(\sqrt v)$. The second moment is $n^{-5}\sum G_7(x,y,z)G(x,z)$ by closing the $XZ$ pair. The total $n^{-5}\sum G_7$ is $1/128+O(\sqrt v)$. To see this, write it as $\mathbb E_D b_D^{X} |\operatorname{dom}P_D|/n$. The domain fraction is $1/8+O_{L^1}(\sqrt v)$ by a three-step estimate. The surviving uniform submeasure is pointwise bounded by $1/n$ after each step. The fresh tested sign has mean absolute integral against that measure $O(\sqrt v)$ by the global cut estimate, uniformly in the past. This proves the total. The signed term $n^{-5}\sum G_7 g(x,z)$ is $O(\sqrt v)$ by averaging the opposite closed $X$ page and using (2) on $X$ with the open path injective. This proves (7) by expansion.

Consequently $n\sum_t B(y,t)$ is at least $c/64$ outside density $O(\sqrt v)$. Indeed the marginal contribution to $a_y$ from $b_E^Y<1/32$ has mean $O(\sqrt v)$ by (7). Elsewhere keep $a_y\ge c$ and at least $c/2$ of that marginal on larger keys. In (6) the unweighted $y$ marginal in $n^{-5}$ units is at most $1/n$ by fixing the first page corner. Thus (6) controls $I_X$ up to an absolute factor and $O(\sqrt v)$, proving (1).

## 5. Counting distinct targets

Set $K=\mathcal N/n^4$, $R=1+K$, and let $U_l$ count distinct missing triples of cost at most $l$ having all three pairs occupied. The cost is in the free group on unpinned vertices, counting conjugates of cyclic entry relators and their inverses. Put $D_7=1+n^{-7}\sum G_7^2\le R$. Equations (1) and [transported degree (1)](transported-degree.md) give
$$
 \begin{split}
  w&\ll \Delta+K/n+\sqrt{K U_{11}/n^3},\\
  I&\ll \sqrt{\Delta+K/n}+(K U_{11}/n^3)^{1/4}
                       +\sqrt{K U_{15}/n^3}.                      \tag{8}
 \end{split}
$$
In fact the pair matrix for $S_j$ has row sums at most $1/n$ and trace at most $K/n$, with Frobenius norm at most $\sqrt K/n$. These hold initially by the ordinary cube identity and persist by averaging partial injections. The true diagonal costs at most $K/n$. For the other hits the array on endpoint pairs counts successes over a fresh coordinate divided by $n$. Its entries are at most one with sum at most $U_{9+2j}/n$, since two unchanged coordinates determine the original entry. Cauchy gives the required bound even on restriction to any set of targets of the stated size.

For $S_*$, at fixed $z$ the weight matrix is $(G_7(s,y,z)/n^4)_{s,y} B$. The first factor has both sums bounded by $1/n$, since one may read a punctured cube from any axis as in [fifteen rank (10)](fifteen-rank.md). The sum of squared Frobenius norms over $z$ is therefore at most $K/n^3$. For the actual targets close the punctured cube on $Y$ to obtain $\sum_{y,t}(J^Y_{yt})^2/n^9\le K/n$ exactly as in [fifteen power §7](fifteen-power.md). This proves (8).

For $d\ge1/3$, [fifteen overlap (3)](fifteen-overlap.md) gives $I\gg1/D_7$. Consequently
$$
   \boxed{\quad
   D_7^2(\Delta+K/n)+K D_7^4 U_{11}/n^3+K D_7^2 U_{15}/n^3
             \gg 1 .\quad}                                       \tag{9}
$$
For $d<1/3$ the first term suffices. In particular every nonempty table satisfies
$$
                    R^2\Delta+R^3/n+R^5 U_{15}/n^3\gg1.           \tag{10}
$$
This removes the local degree hypothesis in the second line of [fifteen power (12)](fifteen-power.md). At $D_7^2(\Delta+K/n)=o(1)$ there are either $\Omega(n^3/(K D_7^4))$ targets of cost at most eleven or $\Omega(n^3/(K D_7^2))$ of cost at most fifteen. A test with the observed $I$ in place of $1/D_7$ follows from (8). No sparsity hypothesis about actual four-sets enters.

## 6. A common deletion at the two scales

Let $1\le L\le R$, assume $I\ge c/L$ for some fixed $c>0$, and suppose
$$
                 L^2\Delta=o(1),\qquad R L^4=o(n).                \tag{11}
$$
One may take $L=D_7$ or $L=R$ without checking the overlap separately. Use the actual ordered shapes from [fifteen deletion §2](fifteen-deletion.md), and denote their lengths by $l$. For some one shape the following bounds hold. The number in the second column counts distinct missing three-owner targets. The third counts vertex-disjoint such triangles simultaneously retained after a common deletion costing at most $\epsilon n^2$ entries, for any fixed $\epsilon>0$. The last column is a lower bound per retained target on the number of ordered length-$l$ certificates surviving that deletion. The constants may depend on $c,\epsilon$.

| Length | Targets | Disjoint triangles | Certificates |
| --- | --- | --- | --- |
| $9,11$ | $\Omega(n^3/(R L^4))$ | $\Omega(n/(R L^4))$ | $\Omega(n^{(l-3)/2}/L^2)$ |
| $13,15$ | $\Omega(n^3/(R L^2))$ | $\Omega(n/(R L^2))$ | $\Omega(n^{(l-3)/2}/L)$ |

Both minimum costs, in the free group and in the integral incidence lattice, are between seven and $l$ after deletion. The table counts slot assignments, allowing coincidences in the upper estimates.

To prove this, by (1),(11) one raw test has success at least $\kappa/L^a$ with $a=2$ in the first row and $a=1$ in the second, for some $\kappa=\kappa(c)>0$. The actual hits cost at most $K/n$. Charge each missing target $q$ its own deletion of all first centres of five-term tests. By [fifteen deletion §§3–4](fifteen-deletion.md), the total raw test mass destroyed costs $O(\sqrt{K/n})=o(L^{-2})$. The single transport used in (1) can be in either direction and the two transports of (3) alternate on the same pair of parts. Hence exactly the stated shapes suffice. For any shape each assignment has mass $n^{-(l+3)/2}$. Removing targets retaining fewer than $\kappa n^{(l-3)/2}/(4L^a)$ assignments costs at most $\kappa/(4L^a)$. The restricted Cauchy bounds of §5 on the remaining set prove the indicated second column.

Choose $\lfloor c' n/(R L^{2a})\rfloor$ independent uniform samples from those targets, with $c'$ small depending on $c,\epsilon$. The one-vertex and one-entry deletion probabilities are $O_c(R L^{2a}/n)$ by Latin uniqueness and the first-centre property in [short triangle loads §2](short-triangle-loads.md). Each deletion set has mean size $O_c(nR L^{2a})$ by the global first-centre count. The expected total size is $O_c(c'n^2)$ and the expected fraction losing protected vertices, owners or more than half of a fixed surviving list through the other deletions is $O_c(c')$, as in [fifteen deletion §6](fifteen-deletion.md). Retain a positive fraction simultaneously and make just their deletions. The first centres avoid their own roots and tips. They kill every integral proof of cost five, giving the lower cost seven by [five and seven §2](five-seven.md) and oddness. The surviving lists prove the upper cost. This still leaves the test between tips open.
