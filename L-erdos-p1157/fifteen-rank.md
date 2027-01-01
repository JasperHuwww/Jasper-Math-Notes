# A rank-one alternative at cost fifteen

[PROOF, provisional hand proof] We work on the original partial Latin table $T\subset X\times Y\times Z$, all parts of size $n$. Use $F,G,H$ for the pair shadows in the orders $XY,XZ,YZ$, and $f,g,h$ for their signs ($+1$ on occupied pairs). Assume all three shadows converge to $1/2$ in normalized cut norm. This holds at density tending to half with subcubic four-set count by [half cap](half-cap.md). We assume separately
$$
          K=\mathcal N/n^4=o(n)
$$
with ordinary cube count as in [eight count](eight-count.md). See [ordinary scarcity §1](ordinary-scarcity.md) for a conditional input to this assumption. For the proof cost use the free group with unpinned actual vertex letters and cyclic entry relators, as in [missing triples](missing-triples.md).

## 1. Statement

Let $U_l$ count **distinct missing** triples of group cost at most $l$ having all three pairs occupied. Each supplies a loose triangle. Suppose
$$
                        U_{15}=o(n^3/K).                         \tag{1}
$$
This is stronger than asking that most generic triples lack short proofs when $K$ diverges.

For an output on $X$ take the three other outputs $D=(a,b,c)$ of a page in the $YZ$ rectangle. Thus a page with fourth output $s$ consists of
$$
                 (s,p,w),(a,p,v),(b,l,v),(c,l,w).
$$
Write $H_s(D)$ for the number of such pages. Use a uniform key $D\in X^3$ and conditional law $\sigma_D$ proportional to $H_s(D)$, arbitrary at total zero. Use $E\in Y^3$ independently with the corresponding $\sigma_E$. With independent pairs $x,s$ from $\sigma_D$ and $y,t$ from $\sigma_E$, we obtain
$$
          \Pr\big(f(x,y)f(s,y)f(x,t)f(s,t)=-1\big)=o(1).         \tag{2}
$$
Equivalently the mean distance of $f$ on $\sigma_D\times\sigma_E$ from a product of two signs tends to zero. Each factor can be required to have mean $o(1)$ in mean absolute value. The statement holds on **all three** pairs of axes. It gives the maximum $1/16+o(1)$ of the conditional centered fourth power in [short triangle reversal §2](short-triangle-reversal.md). If on any pair the left side in (2) stays bounded away from zero, then $U_{15}=\Omega(n^3/K)$ by passing to subsequences.

There is a stronger signed identity with an actual intermediate output. Put $M_a:Y\to Z$ for the partial matching through $a$ and $P_D=M_c M_b^{-1}M_a$. On the event $y\in\operatorname{dom}P_D$, put $z=P_D y$. Then
$$
                    f(s,t)=-g(s,z)h(t,z)                         \tag{3}
$$
except with $o(1)$ unconditional probability. In contrast, if $F(x,y)=1$ and $z$ is the **actual** output there, the same sampling of $D,E,x,s,y,t$ gives
$$
                    f(s,t)=g(s,z)h(t,z)                           \tag{4}
$$
except with $o(1)$ unconditional probability. There is no contradiction from just comparing the two signs. In (3) $x$ is unused. We study the difference in [pinning](fifteen-pins.md).

## 2. Subprobabilities and their transported pairs

Start with the unnormalized law $\lambda_D(s)=H_s(D)/n$. Its mass is at most one by the matching property. Its mean marginal is at most $1/n$ pointwise. Indeed for an output $s$ we may choose its entry and the remaining two inputs in the $YZ$ rectangle, at most $n^3$ choices. Write $J_{ss'}=\sum_D H_s(D)H_{s'}(D)$, so $\sum_s J_{ss}=K n^4$. On dropping outputs with $J_{ss}>L K n^3$ for fixed $L>0$, the lost mean mass is at most $1/L$, and the remaining pair kernel satisfies
$$
                 \mathbb E_D\lambda_D(s)\lambda_D(s')
                  =J_{ss'}/n^5\le LK/n^2                         \tag{5}
$$
on the retained set by Cauchy. We always drop at the source, before any move.

One may transport both draws by the same partial matching using a fresh independent uniform vertex on the third part, discarding undefined draws. One may repeat this with another such vertex. Treat the choices as part of the key and keep the subprobability on the endpoints, with no renormalization. Write $\lambda$ for any resulting law, allowing zero up to two moves. Its marginal bound, lost mean mass bound and pair atom bound (5) persist, since each fixed transport is a partial injection independent of the starting key. Any two endpoints in the law have group difference cost at most $8+2j$ for $j$ moves. The initial certificates are the two pages [eight and ten §2](eight-ten.md). Under one matching with a common third point, a difference of two output letters becomes a conjugate of the original difference or its inverse at the cost of the two new entry words. This also follows by substituting the two expressions obtained by solving the cyclic relations. These bounds allow repeated vertices and repeated words.

For such a law on $X$, draw $x,s$ independently from it and take uniform $y$. Use $z=T(x,y)$ whenever $F(x,y)=1$. Under (1),
$$
                 \mathbb E F(x,y)F(s,y)G(s,z)=o(1).               \tag{6}
$$
Indeed the triple $(s,y,z)$ has proof length at most $9+2j$. If it is actual it is one of at most $n^2$ possibilities. Otherwise a success contributes to $U_{15}$. Each target costs at most $LK/n^3$ after trimming, since $y,z$ determine $x$. Finally send $L$ to infinity. The proof holds with the three axes permuted.

We record the consequences including the dependence on the key. If $b$ is the mass of $\lambda$ and $p(y)=\sum_s\lambda(s)F(s,y)$, $q(z)=\sum_s\lambda(s)G(s,z)$, then
$$
        \mathbb E\big(\|p-b/2\|_2^2+\|q-b/2\|_2^2\big)=o(1),
        \qquad
        \mathbb E F(x,y)|f(s,y)+g(s,z)|=o(1).                    \tag{7}
$$
Indeed averaging $F(x,y)(F(s,y)+G(s,z)-1)$ gives the mean of $\int p^2+\int q^2-b\int p$, where $\int p=\int q$. The positive part before averaging costs (6). The difference from the first expression in (7) tends to zero by the marginal bound and convergence of the degrees to half in mean. This gives both assertions by nonnegativity. All integrals on individual ambient parts are uniform.

For the initial page laws, (6) also holds for the posterior experiment of [short triangles §3](short-triangles.md) with private threshold $<1/16$. Indeed the uniform page has output marginal at total variation distance $o(1)$ from uniform by [short triangle parity §3](short-triangle-parity.md), using just the cuts. Hence the posterior pair experiment differs by $o(1)$ from first taking $D$ proportionally to its mass and then two normalized draws. For this last experiment discard masses below $\epsilon$ at cost $O(\epsilon)$ and use (6) with a fixed factor on the rest. The parity note, (3), now gives on all axes
$$
                         \|\lambda_D\|_1=1/16+o_{L^2}(1).        \tag{8}
$$
Thus the uniform-key normalized experiments in §1 and the posterior experiments can also be interchanged at cost $o(1)$ in total variation.

## 3. A path from one independent key through the other

Start with $\lambda_E$ on $Y$. Push it successively by $M_a,M_b^{-1},M_c$ at the independent uniform key $D$. At each step the remaining mass equals half of the previous mass plus $o_{L^2}(1)$. For the step from $Y$ to $Z$ it is the average of $F(\cdot,y)$ with the previous law at a fresh uniform first coordinate. Use (7) on that law. For the step back use $G$ instead. Only the laws after zero, one and two steps need (6). Therefore
$$
               \sigma_E(\operatorname{dom}P_D)
                       =1/8+o_{L^1(D,E)}(1).                     \tag{9}
$$
In particular this reaches almost every pair of independent keys. Positivity on a fraction of pairs by a first moment alone would not have this consequence.

Now draw $s\sim\lambda_D$ and $y,t\sim\lambda_E$ independently given $D,E$. On definition let $z=P_Dy$. The triple $(s,y,z)$ has the seven-slot proof in [seven angles §1](seven-angles.md). Replacing $y$ by $t$ gives $(s,t,z)$ at cost at most fifteen. We claim its three-occupancy mass tends to zero. To see the required scale, let $G_7(s,y,z)$ count punctured cubes with repetitions. For fixed $s,z$,
$$
                  \sum_y G_7(s,y,z)\le n^3.
$$
Read with output axis $Y$. The first two steps from $s$ determine at most one last step to $z$, and the opposite closed page has at most $n$ choices per word. For fixed $s,t,z$, after trimming the $Y$ law only, the mass is at most
$$
          \sum_y \frac{G_7(s,y,z)}{n^4}\frac{LK}{n^2}
                   \le LK/n^3.                                  \tag{10}
$$
Here $G_7/n^4$ uses uniform $D$ and the subprobability of $s$ with the starting input $y$ prescribed. Use (1) and $K=o(n)$ for the actual targets. Remove trimming as before.

Under this sampling, at a fixed valid $D,E,y$ the variables $s,t$ still have independent laws. The signs $g(s,z),h(t,z)$ have negligible means on average there, in the unnormalized sense. For $g$ apply (7) since given $D$ the marginal of $z$ is bounded by $1/n$ by injectivity and the initial $Y$ marginal. For $h$ the same domination given $E$ holds since the last fresh matching $M_c$ has probability at most $1/n$ of reaching a specified $z$ from any given input. For $f(s,t)$ and its products with just one other sign use (7) on the opposite variable, dropping the path restriction and the extra $y$ draw when bounding absolute errors. The key laws are independent before restriction. This kills all single and double moments, including $gh$ by conditional independence. Expanding the vanishing three-occupancy mass gives vanishing mass for $fgh=+1$. Normalize via (8) to obtain (3).

## 4. Recovering the rank and the opposite sign

At fixed $D,E,y$ with the path defined, (3) approximates the whole matrix $f$ on $\sigma_D\times\sigma_E$ by a product of signs. Its optimal approximation error depends only on $D,E$. Average over $y$ and use (9) to remove the domain factor. The resulting mean error is $o(1)$. Each four-corner product has at most four times this error probability. Conversely a matrix with few such errors has a product approximation by fixing one row and one column in the four-corner identity and averaging. Small mean of the two factors follows from (7) on the other axis, integrating the absolute conditional signed degree and the approximation error.

Finally on $F(x,y)=1$ with actual $z$, (7) gives $f(s,y)=-g(s,z)$ and $f(x,t)=-h(t,z)$ up to $o(1)$ loss, using independent uniform marginals up to $o(1)$ by (8) and the uniform page calculation. Substitute in (2) to get (4). This finishes the proof. Neither the sign comparison nor the rank statement on its own supplies the fourth entry of a BES witness.
