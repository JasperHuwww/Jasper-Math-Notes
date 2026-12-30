# Relative density given the actual diagonal letters

[PROOF, provisional hand proof for priority review] This strengthens the conditioning in [binary pivot §8](binary-pivot.md). A usable selector may see both the set of equal coordinates and every letter on this set. Sections 1–7 prove a gap for each fixed positive selected mass. Section 8 then obtains a common margin and the sharp threshold by a second finite restriction.

## 1. Statements

Use the single chosen orientation of binary pivot. Set
$$
     M=M(x,y)=\{i:x_i=y_i\},\qquad \mathcal L=(M,x_M).
$$
For each $\delta>0$ there is $\epsilon_\delta>0$ such that on arbitrary products of binary projective Steiner tables, if $Q(F)=o(1)$ then for **every** event $U$ measured by $\mathcal L$ of probability at least $\delta$,
$$
               \mathbb E(F\mid U)\le1/2-\epsilon_\delta+o(1).      \tag{1}
$$
This has the usual supersaturation consequence above a slightly smaller margin. No control of the two remaining orientations is required.

We first give the cap with zero margin for products of **arbitrary** Steiner tables of growing minimum order. The strict result will use the one-diagonal layer and the additive calculation of [binary cubic §§1–4,9](binary-cubic.md), not the high-cost operator theorem there.

## 2. A diffuse mask, with no bound on its size

Let $b_*$ be the minimum order, tending to infinity. For $A=(x,y)$ and its opposite $D=(u,v)$ under (1) of binary pivot, denote the common mask by $I$, and their letters on it by $t,t'$. Let $g_I$ be any real selector of absolute value at most one with mean $p_I$ under uniform letters on $I$. Then
$$
 \|g_I(t)-\mathbb E g_I(t)\|_{\rm cut}=o(1),\qquad
 \mathbb E f(A)G(x,s)H(y,s)(g_I(t')-p_I)=o(1)                     \tag{2}
$$
uniformly in all bounded tests of absolute value at most one. These extend binary pivot (3),(5). In the first assertion the kernel acts on $x,y$. The corresponding estimate holds on either other projection because the diagonal data of a Steiner triple agree in every projection.

Here is a direct proof. Condition on $I$ and $t$. Outside $I$ the joint vertex law is a product of the uniform unequal transitions, of norm at most $1/(b_*-1)$ off constants. Thus any separated test can be integrated using independence there with error at most $1/(b_*-1)$ times its two bounds. Also for any fixed function $l$ on one word,
$$
       \mathbb E_I\|\mathbb E(l\mid x_I)-\mathbb E l\|_2^2
                         \le b_*^{-1}\mathbb E|l|^2
$$
by orthogonal supports, since every nonempty support lies in $I$ with probability at most $1/b_*$. Together these imply the first estimate. For the second use Cauchy in the outer cell, dropping $f$ and expanding the squared average in $s$ with a second pivot $r$. **After** this step the remaining vertex tests at fixed $I,t,s,r$ separate. We may therefore use independence outside $I$ at cost $O(1/b_*)$ in the squared estimate. The two kernels in binary pivot (4) can now be replaced by their unconditional versions by the support estimate. Apply it again on the word of pairs $(s,r)$ against the centered function
$$
            (g_I(B(t,s_I))-p_I)(g_I(B(t,r_I))-p_I).
$$
This proves (2). The proof does not pay for conditioning on no further equalities by a density ratio.

## 3. A one-sided cap on actual-letter events

Let $W$ be any Boolean selector of this data, $w=\mathbb E W$, and $F$ a mark with $Q(F)=o(1)$. Then uniformly over rectangles,
$$
          \mathbb E 1_R1_C FW\le \tfrac w2\Pr(R)\Pr(C)+o(1).       \tag{3}
$$
In fact let $F'$ be any submark of $FW$ and use the arm rectangle $R'_s$ and its average $q'$ as in binary pivot §3. Since the outers can be interchanged, we have
$$
    2\mathbb E R'_s F(A)W(A)W(D)
                  \le\mathbb E R'_s W(A)W(D)+Q(F).
$$
With $p_I=\mathbb E_t W(I,t)$, (2) permits replacing $W(D)$ by $p_I$ in both terms. The same holds after inserting any invariant bounded nonnegative multiplier of $I$ on both sides, with the success error times its supremum. Take the multiplier $1_{\{p_I\ge\eta\}}/p_I$ with zero value below the cutoff. The missing mass of $W$ is at most $\eta$. Thus by first taking the limit at fixed $\eta$ and then decreasing it,
$$
                      2\mathbb E q' FW\le w\mathbb E q'+o(1),
$$
using the first cut estimate in (2). The row-bin argument of [invariant signs §6](invariant-signs.md) proves (3). Note that (3) does not assume $W(A)=W(D)$.

At saturation $\mathbb E FW=w/2+o(1)$ put $S=2FW-W$. Splitting into any further event and its complement in $W$ and using (3) on the four rectangles of a partition gives
$$
       \sup_{|g|\le1}\|Sg(\mathcal L)\|_{\rm cut}=o(1).             \tag{4}
$$
Use level sets for real selectors. In particular these kernels have uniformly vanishing operator norms. This includes every correction twist of binary cubic (1).

## 4. A one-diagonal test with restricted letters

Fix $0<\alpha\le1$. In $V_1(a,L)$ allow as singleton at index $i$ any letter of $U_i\subseteq P_d$ with $|U_i|=m=\lfloor\alpha a\rfloor$. Initially take $L=a=2^d-1$. Let $W$ indicate exactly this restricted layer and $w=\mathbb E W\to\alpha/e$. We claim that for all large such $a$, **uniformly** over the lists $U_i$, every independent subset has relative density bounded away from half on $W$. Independence means no four hits in (1) of binary pivot with no common diagonal position.

Otherwise along a sequence take independent marks $F\le W$ of relative density at least $1/2-o(1)$. Then $Q(F)\le L/a^2=o(1)$ and (3)–(4) apply with saturation. Write $S=2F-W$, $F_+=F,F_-=W-F$. We first show $Q(F_-)=o(1)$.

For either sign the probability of both outer hits minus both outer misses **within** $W$ at the two outers, with middles marked by $F_\pm$, is
$$
                    \pm\mathbb E F_\pm(B')F_\pm(C) S(A)W(D)=o(1).
$$
Indeed use reversal to expand, then (2) to replace $W(D)$ by $p_I$, and (4) against the arm rectangle. Next compare the probabilities, for the two choices of sign on the middles, of equal outer bits within $W$. The difference equals
$$
 \tfrac12\mathbb E S(B')W(C)
                     \big[W(A)W(D)+S(A)S(D)\big].                \tag{5}
$$
This follows by expanding the middle difference as $(S(B')W(C)+W(B')S(C))/2$ and using reversal. The second term is $o(1)$ by [binary cubic §9](binary-cubic.md), taking the actual-letter weight on $C$ and using (4). In the first term replace $W(D)$ by $p_I$ using (2). On $W(A)$ this is the constant $p=m/a$. Replace $W(A)$ by $w$ by cut, since the middle tests separate given $s$. Now $\mathbb E S(B') W(C)=o(1)$ since the degree of $W$ at $s$ differs from $w$ by $o(1)$ in mean by (2), and $\mathbb E S=o(1)$. This proves (5) tends to zero. Since $Q(F_+)=o(1)$, **all four** patterns with both diagonals individually constant within $W$ have probability $o(1)$.

## 5. Two nonnegative correlations force odd parity

Here every probability and average uses the original denominator. On the event $E$ that all four cells are in $W$, put $a_0=S(A)S(D)$ and $b_0=S(B')S(C)$. We have
$$
            \mathbb E1_E a_0\ge-o(1),\qquad
            \mathbb E1_E b_0\ge-o(1).                             \tag{6}
$$
For $b_0$ use (2) on $W(D)$ and the cut estimate on $W(A)$ as in §4. The answer is $pw$ times the second moment of the $S$ degree at $s$, up to $o(1)$.

For $a_0$ discard common diagonals and condition on the **unrestricted** layer experiment $\mathcal E$ of binary pivot §4 with $h=1$. The three special indices $i,j,k$ of $A,B',C$ are uniform distinct. For fixed $i$ the first cell consists of a uniform diagonal letter and independent uniform off-diagonal cells elsewhere. The opposite is obtained as follows.

* At $i$ the new letter is uniform distinct from the original one.
* At $j$ the pair $(x,y)$ becomes $R(x,y)=(y,x+y)$, weighted by $1_{U_j}(y)$ for the middle hit. At $k$ use $R^{-1}(x,y)=(x+y,x)$ weighted by $1_{U_k}(x)$. These local weighted pullbacks are adjoints at the same coordinate.
* At each remaining coordinate the sum $z=x+y$ is unchanged. The new row is uniform among the nonzero letters outside $\{z,y\}$. In the uniform off-diagonal space let $P$ average conditional on $z$, and $V$ exchange the two letters. The transition is $((a-1)P-V)/(a-2)$. It equals the identity on the range of $P$ and has norm at most $1/(a-2)$ on its complement.

The tensor of the last transitions differs from the product of those projections by at most $1/(a-2)$ in operator norm, by orthogonal supports. At $i$ replacing the distinct transition by independent averaging costs at most $1/(a-1)$. Apply these replacements to the two copies of $S$ on the $i$-layer. Before acting at $j,k$ the resulting expression already projects onto the sum coordinates everywhere except $j,k$ and onto constants at $i$. Projecting also at $j,k$ on the input and output costs $o(1)$ in mean: a nonempty support of the orthogonal complements can survive the existing projections only if contained in the random pair $\{j,k\}$, of probability at most $2/(L-1)$. Use Cauchy and the norm-one bounds on the two special operators.

The remaining function $v_i$ is independent of $j,k$. Write $T_j$ for the weighted $R$ pullback at $j$ on the whole space with the $i$-letter averaged out. The average pairing is now
$$
             \mathbb E_{j\ne k}\langle v_i,T_j T_k^* v_i\rangle .
$$
Allowing independent $j,k$ different from $i$ costs $O(1/L)$. The result is a squared norm. Averaging over $i$ proves (6).

The probability within $E$ of $a_0=b_0=1$, in full units, is $o(1)$ by §4. Since the two correlations have nonnegative lower limits, the probability of $a_0=b_0=-1$ is also $o(1)$, by subtracting and using $(a_0+b_0)/2$. Thus
$$
        \Pr(E,\ S(A)S(B')S(C)S(D)=1)=o(1).                       \tag{7}
$$
In particular all eight even patterns are negligible separately. This extra step is useful since a full three-point block need not lie in any $U_i$.


## 6. Only two allowed letters per active position

By (7), the eight even patterns with all four in $W$ have conditional probabilities $o(1)$ on $\mathcal E$, since its limiting probability is positive. They remain negligible after the three comparisons of [binary pivot §4](binary-pivot.md), using $F_+,F_-$ as the four tests for each pattern. Thus in the experiment with all ordinary coordinates constant off the diagonal they are still negligible.

Use the following six cells of a ternary product on three coordinates, with operation $-x-y$:
$$
      \text{rows }000,\ 111,\qquad
      \text{columns }012,\ 120,\ 201 .
$$
Each pair of columns gives a matched rectangle with the appropriate ordering, since the columns cycle by adding $111$. Each of its three coordinates is of a different special type. Every cell has just one diagonal, of letter $0$ or $1$.

Choose a uniform ordered injection of the three positions into $[L]$. Independently at each chosen index $i$ send $0,1$ to a uniform ordered pair of distinct letters of $U_i$, and $2$ to their binary sum. Fill the other coordinates by common uniform off-diagonal cells. All six cells lie in $W$. Every fixed one of the three tests has law dominated by a constant depending only on $\alpha$ times the modified law. Indeed the three roles have uniform distinct indices. Without the restrictions to $U_i$ the two row images at a special index are uniform distinct and determine the outcome of that type. The restriction costs at most $a(a-1)/(m(m-1))$ there. The image of $2$ need not be allowed as a singleton.

The products of the four signs on the three rectangles multiply to one, since each of the six cells appears twice. At least one rectangle has even parity, contradicting (7) and the transfer above. This proves the claimed finite strict gap.

## 7. Transfer to arbitrary positive selections of diagonal data

First allow unequal and even empty lists at $L=a$, assuming only that the mean fraction of allowed letters is at least $\alpha>0$. There is still a fixed gap for these lists. Indeed $w$ is bounded below, and the proof is unchanged except for two details.

* In (5) after replacing $W(D)$ by $p_I$, apply (2) to $W(A)p_I$ in place of $W(A)$. The resulting constant is $\mathbb E W(A)p_I$ instead of $wp$. This also proves the same lower bound in (6). The weighted adjoints at each index still use the same list, as required in the other half of (6).
* In §6 at least an $\alpha/2$ fraction of indices have at least $\alpha a/2$ allowed letters. Choose the injection uniformly into these indices. The extra density ratio is bounded in terms of $\alpha$, so the contradiction persists.

The resulting statement with gap $\eta_\alpha>0$ uses density relative to the selected cells, thus weighting each index by its actual list size. In addition, for **all** lists without any mass condition the positive excess above half, normalized by the entire one-diagonal layer, is $o(1)$ uniformly, by (3) and the limiting layer probability $e^{-1}$. These two estimates will be used together.

Now apply the pullback of [one diagonal §2](one-diagonal.md) at a large fixed $L=a$. Each input index $i$ and singleton letter $t$ determine the **entire** diagonal data of its image, because input coordinates are either read through an injection or replaced by constants. Thus $U$ pulls back to arbitrary lists of allowed letters, with no restriction on the other inputs. Each point has uniform marginal. With probability $1-o(1)$ the entire pullback is independent. Let $Z$ be the selected proportion of the input layer, and $X$ the proportion both selected and marked, using the same denominator. Their expectations are $\Pr(U)$ and $\mathbb E F1_U$.

Take $\alpha=\delta/2$, and write $\eta=\eta_\alpha$. Choose $a=L$ large enough for the strict estimate at this $\alpha$ and for the uniform positive excess on **all** lists to be at most $\eta\delta/8$. On an independent draw,
$$
            X\le Z/2-\eta Z\,1_{\{Z\ge\delta/2\}}+\eta\delta/8 .
$$
Average, paying $o(1)$ for nonindependent draws at fixed test size. Since $\mathbb E Z\ge\delta$, the expectation of the subtracted mass $Z\,1_{\{Z\ge\delta/2\}}$ is at least $\mathbb E Z/2$. This gives (1), for example with $\epsilon_\delta=\eta/4$. There is no need to have a large selected mass on every draw, nor to choose a list cutoff depending on its own gap.

In particular the conditional densities on the full diagonal data cannot converge to a distribution having an atom at $1/2$. There is no claim of an absolute uniform gap on arbitrarily small positive selections: the dominance cost in §6 deteriorates as $\alpha$ decreases.


## 8. Uniform margin by packing affine subspaces

[PROOF, provisional, strengthening §§1,7] The dependence on $\delta$ in the **margin** can in fact be removed. The following stronger form also identifies the optimal threshold for conditioning on the diagonal data. Define $d_{\rm aff}$ to be the infimum of the relative independence ratios of the restricted $V_1(2^r-1,l)$ in which the allowed singleton letters at every index form the fixed affine hyperplane
$$
                     H_r=\{z\in\mathbb F_2^r:z_1=1\}
$$
with $r\ge2$ and $l\ge1$. The ratio is normalized by this restricted layer only. By §§4–7, $d_{\rm aff}<1/2$ (use the unequal-list statement with mean allowed fraction at least $1/2$). For arbitrary binary projective products of growing order with $Q(F)=o(1)$ in the one given orientation,
$$
       \boxed{\quad
       \mathbb E_{\mathcal L}\big(\mathbb E[F\mid\mathcal L]
                                    -d_{\rm aff}\big)_+=o(1).
       \quad}                                                     \tag{8}
$$
Thus any fixed positive event in (1) admits the **same** limiting upper bound. The error need not be small relative to vanishing events.

### 8.1. A fixed alphabet followed by a much longer layer

Fix a template $r,l$ with ratio $d$ and let $m=|H_r|=2^{r-1}$. For any $\epsilon>0$ take a binary projective alphabet of large but **fixed** order $a=2^D-1$ so that every subset of at least $\epsilon a$ contains an affine subspace of dimension $r-1$. Here is a self-contained verification. A subset of density $\beta$ in the full group has at least $\beta^{2^k}$ probability of containing all the points of a random affine $k$-cube with independent uniform starting point and directions sampled with replacement. Induct on $k$ by first intersecting the set with its translate by the last direction, using mean intersection density $\beta^2$ and Jensen. The probability of linear dependence of the $k$ directions is at most $(2^k-1)/2^D$. Take $k=r-1$ and $\beta\ge\epsilon/2$. Every resulting subspace contained in nonzero letters avoids zero. By repeated removal, every list $U_i$ of allowed singleton letters has a disjoint packing of such affine subspaces covering a set $U_i'$ with $|U_i\setminus U_i'|\le\epsilon a$.

For arbitrary length $L\ge l$, consider an independent marking on $V_1(a,L)$ and arbitrary lists $U_i$. Write $\mu$ for the uniform law on this layer, $U,U'$ for the two selection events. Independently at each index take a uniform linear injection $\phi_i:\mathbb F_2^r\to\mathbb F_2^D$. Read it on both letters of a smaller-alphabet word of the **same length**. An index is good if $\phi_i(H_r)$ is one of its chosen packing members. The image of $H_r$ is uniform over the $N$ affine $(r-1)$-spaces avoiding zero, by transitivity: a basis of the direction space together with any point of the coset is linearly independent. Conditional on such an image, a uniform member of $H_r$ has uniform image in it. Thus the probability an index is good is
$$
                \theta |U_i'|/a,\qquad \theta=a/(mN)>0.
$$
This common factor may be extremely small, but depends only on the already fixed alphabet and template.

Use the smaller layer restricted to singleton letters in $H_r$. Let $Z$ be the fraction of indices that are good, and $X$ the proportion of points of this layer that have a good index and are marked in the pullback. By independence of the maps across indices and transitivity on ordered distinct pairs,
$$
                \mathbb E Z=\theta\mu(U'),\qquad
                \mathbb E X=\theta\mu(F1_{U'}).
$$
For the second identity only the map at the singleton index is tested for goodness. All other letters have the ordinary uniform off-diagonal law after averaging their maps. There is no conditioning of those other letters on how many good indices occurred.

For each realization, if there are at least $l$ good indices, restrict to a uniform $l$-subset of them, freezing the other coordinates at common independent uniform off-diagonal cells in the smaller alphabet. Every no-common-diagonal test is preserved, and averaging the resulting density gives $X/Z$. Therefore $X\le dZ$. For fewer good indices pay $l/L$. On taking expectations and dividing by $\theta$,
$$
               \mu(F1_U)\le d\mu(U)+\epsilon+\frac{l}{L\theta}.   \tag{9}
$$
Now and only now choose a fixed $L$ so large that the last error is at most $\epsilon$. In particular no packing probability that decays with the final host order is divided out.

### 8.2. Upper bound and sharpness

Apply the ordinary one-diagonal pullback of [one diagonal §2](one-diagonal.md) with the fixed $a,L$ just chosen. The pullback is independent with probability $1-o(1)$, by the finite union over tests. Any prescribed selection by the target data $\mathcal L$ induces lists on $V_1(a,L)$ as in §7. By (9), averaging and using the single-cell marginal, the selected marked mass is at most $d$ times the selected mass plus $2\epsilon+o(1)$. Choose the target selection where $\mathbb E[F\mid\mathcal L]>d_{\rm aff}$. Take $d\le d_{\rm aff}+\epsilon$, let the host grow at the fixed choices and finally let $\epsilon$ decrease. This proves (8).

Conversely take $a=2^r-1$, $L=a$, and an extremal mark on $V_1(a,a)$ restricted to the letters in $H_r$, extending it by zero. Its four-hit probability is at most $1/a$ by the common diagonal bound. The selection is measurable by $\mathcal L$, has probability tending to $1/(2e)$, and has marked fraction at least $d_{\rm aff}$. Hence no smaller constant works. In particular with $d_*$ from binary pivot §8 and $\Delta$ from one diagonal §1,
$$
       d_{\rm aff}/(2e)\le\Delta\le d_*\le d_{\rm aff}<1/2 .
$$
Here $d_*\le d_{\rm aff}$ follows from the sharpness example of binary pivot §8, or from the inclusion of the mask-only tests. This does not decide equality of the two relative thresholds or whether either is zero.

