# An exponent-three factor in the simultaneous problem

[PROOF mod the earlier one-factor results, provisional.] This gives the exact **crossed** threshold with a common ternary factor and a strict four-mark consequence in the case where the crossed and one-pivot constants are different. The distinction between exponent three of a factor and exponent three of its commutator subgroup matters.

## 1. The factor and formulas

Fix $D>1$ coprime to six. Take all direct products $G=H\times K$ with $H$ of exponent dividing three, $K$ with $\exp K'\mid D$, both of class at most two. The abelian factors of $K$ are unrestricted. Write $a=\lambda_3^\infty$ and $b=\Lambda_D$ of [the primary product proof](horizontal-product-rings.md). At $j=2,3$ specified pivots and with ordinary marks, define $c=\max(a,b^j)$ and $l=\max(a,b)$. Then
$$
      \Gamma_j=c,\qquad
      c\le\Delta_j\le l,\qquad
      c<l\quad\Longrightarrow\quad\Delta_j<l .                     \tag{1}
$$
In particular when $a\ge b$ the exact value is $a$ for both problems. In general we obtain an implicit quantitative upper comparison below. No ordering of the ternary and nonternary constants is assumed. The conclusions also hold for the subclass with an additional abelian factor in the ternary component since it can be placed in $K$.

## 2. A product of two walks

On the points $ABC=1$ the crossed walk at pivot $C$ sends $(A,B,C)$ to
$$
                      (Ag,gB,B^{-1}g^{-2}A^{-1})                   \tag{2}
$$
with $g$ uniform. The other walks are its cyclic permutations. Each is a symmetric Markov kernel by step reversal. The maps
$$
          (A,B,C)\mapsto (uAv^{-1},vBw^{-1},wCu^{-1})
$$
are transitive and preserve every one of the kernels, since they just conjugate the steps. This simultaneous transitivity is needed for the average below.

At $H$ the three operators agree exactly as in [horizontal pivots §2](horizontal-pivots.md). For example $B^{-1}gB$ as step at $A$ increments $B$ to $gB$ and $C$ to $B^{-1}gA^{-1}$, the required value since $g^{-2}=g$. Let $P_H$ denote this common operator. At $K$ let $Q_K$ be the uniform average of the $j$ specified crossed walks. The corresponding average at $G$ is **exactly**
$$
                            P_H\otimes Q_K.                         \tag{3}
$$
Indeed at each pivot the two factor steps are independent, and only the second kernel varies with the pivot. Vanishing energy of the averaged kernel is equivalent to vanishing at every tested pivot by nonnegativity on nonnegative marks.

For any family of transitive symmetric Markov kernels $M$ put
$$
                p_{\mathcal M}(t)=
        \sup_{M\in\mathcal M,\ 0\le u\le1}
                      \{\mathbb E u-t\langle u,Mu\rangle\}.
$$
By [soft products §§1–2](ramsey/soft-products.md), this decreases to the vanishing threshold of that family, and for $M,N$ from two such families one has
$$
       \mathbb E f \le
       \max(p_{\mathcal M}(t),p_{\mathcal N}(t))
                   + 2t\sqrt{\langle f,(M\otimes N)f\rangle}.      \tag{4}
$$
The individual limits for (3) are $a$ and $b^j$ by the field and ring results. The identity step precludes positive density with vanishing counts on bounded groups, so there is no distinction between the energy definition and the large-order definition here. The upper bound for $\Gamma_j$ follows. The lower bound uses a near-extremizer on one factor, ignoring the other.

## 3. The four-mark consequence

By the one-pivot result of [ring charts §3](ramsey/ring-charts.md) at the odd integer $3D$ we have the relative cap $l$ for ordinary quadratic tests. Its hypotheses hold for the given product. For ordinary marks with vanishing four-mark counts at every tested pivot, the proof of [factorization §1](horizontal-factorization.md) at each pivot separately therefore gives
$$
           \mathcal C_d(f)\le 2(l-\mathbb E f)+o(1).
$$
Only the one-pivot quadratic cap is needed for that argument. Average these inequalities and substitute in (4). In the limit with density $x$ this yields, for every fixed $t>0$,
$$
             x\le p_*(t)+2t\sqrt{2(l-x)},\qquad
             p_*(t)=\max(p_{\mathcal P}(t),p_{\mathcal Q}(t)).     \tag{5}
$$
The same inequality holds for the supremum of limiting densities by continuity. If $l>c$, take any $t$ with $p_*(t)<l$. Solving the quadratic yields
$$
      \Delta_j\le l-
           \left(\sqrt{2t^2+l-p_*(t)}-\sqrt2\,t\right)^2<l .
$$
This proves (1). We have not replaced the upper bound by $c$ when $c<l$. On a general class-two group of derived exponent dividing three the first factor in (3) may depend on the pivot. One cannot extend this proof just by reducing the commutator exponent.
