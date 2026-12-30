# Elementary growth tools at a fixed power scale

[PROOF, local draft, unrefereed] These lemmas are for the additive and affine estimates in [product characters](product-characters.md) and [reciprocal actions](reciprocal-actions.md). All losses below are uniform in the indicated sets. Write $K=\mathbb F_q$, $q\to\infty$. The notation $q^{o(1)}$ for an upper loss permits any upper bound whose logarithm is $o(\log q)$. In applications the lower bounds denoted by $q^{-o(1)}$ can tend to zero. A bounded number of such losses is harmless.

## 1. Generating a field in bounded depth

Suppose $S\subset K$ has size at least $q^\alpha$ for fixed $\alpha>0$ and is not contained in any proper subfield. All elements of $K$ can be written from $S\cup\{0,1\}$ using $+,-,\times$ and division by nonzero elements, in depth bounded in terms of $\alpha$ only.

Indeed, start with $A=S\cup\{0,1\}$ and form $R=(A-A)/(A-A)$, ignoring zero denominators. It contains $A$. If $R\ne K$, it is not a subfield, so one further field operation on $R$ produces $r\notin R$. The map $(x,y)\mapsto x+ry$ is injective on $A^2$. Adjoin $A+rA$ to $A$. Its size is at least squared, using bounded additional depth, and the original $S$ remains. This can only continue a bounded number of times.

## 2. Passing small sums through linear maps

Let $T$ be a nonempty subset of a finite vector space over $K$, with
$$
                          |T-T|\le |T|q^{o(1)} .
$$
For each fixed $a,b\ge0$, $|aT-bT|\le |T|q^{o(1)}$, where integer coefficients here denote repeated sumsets. To check this choose a nonempty $X\subset T$ minimizing $\lambda=|X-T|/|X|$. For any finite $C$, add the translates $X+c$ one at a time. If the already covered part of $X+c$ is $B+c$, the new contribution on the sum side $X-T+c$ is at most $|X-T|-|B-T|\le\lambda(|X|-|B|)$. Hence $|X-T+C|\le\lambda |X+C|$. Iteration gives $|X-aT|\le\lambda^a|X|$. Use
$$
                   |A-B||X|\le |A-X||X-B|
$$
with $A=aT,B=bT$, fixing one representation of each difference before inserting the intermediate element of $X$.

Suppose $L$ ranges over additive maps with $|T+LT|\le |T|q^{o(1)}$. Then $LT$ lies in $q^{o(1)}$ translates of $T-T$, by taking a maximal disjoint family of translates of $T$ by elements of $LT$. It follows that the same small-sum estimate holds for sums, differences and compositions of a fixed number of such maps. For example $L_1 L_2 T$ is covered by translates of $L_1 T-L_1 T$, and each of the two terms is covered as above. It also holds for the inverse of an invertible map by change of variables. These facts allow singular intermediate maps when no inverse of them is taken.

In particular, if $S$ satisfies §1 and $|T+cT|\le |T|q^{o(1)}$ uniformly for $c\in S$, the same estimate holds for **all** $c\in K$. For $T\subset K$ this is impossible if
$$
                   q^\beta\le |T|\le q^{1-\beta}                 \tag{1}
$$
for any fixed $\beta>0$. Indeed the mean over $c$ of the collision count for $x+cy$ on $T^2$ is at most $|T|^2+|T|^4/q$, by separating equal second inputs. Some image has size at least $\min(|T|^2,q)/2$ by Cauchy.

## 3. Large convolution gives two sets with small quotient set

Use counting $\ell^2$ for measures. Suppose $G$ is any group of size at most $q^C$ for fixed $C$, and $\sigma,\tau$ are probability laws with
$$
       \|\sigma\|_2^2=\|\tau\|_2^2=1/M,\qquad
       \|\widetilde\sigma*\tau\|_2^2\ge q^{-o(1)}/M ,
$$
where the tilde inverts. Then there are subsets $X,Y$ of their supports with
$$
 |X|,|Y|=M q^{o(1)},\quad
 \sigma(x),\tau(y)=M^{-1}q^{o(1)}\quad (x\in X,\ y\in Y),
 \qquad |X^{-1}Y|\le M q^{o(1)} .                               \tag{2}
$$
In equalities with $q^{o(1)}$ both upper and lower bounds apply.

Here are details. Discard atoms below $q^{-4C-4}$, which have negligible total mass even relative to $1/M$. Split each remaining law into $O_C(\log q)$ dyadic levels. By the triangle inequality some pair of level restrictions contributes at least $q^{-o(1)}/\sqrt M$ in norm. Each chosen level has mass at least $q^{-o(1)}$ and norm at least $q^{-o(1)}/\sqrt M$, by the two convolution bounds $\|u*v\|_2\le\|u\|_1\|v\|_2,\|u\|_2\|v\|_1$. Thus each support has size $M q^{o(1)}$ with the asserted point masses. On these supports $X_0,Y_0$, the number of ordered collisions of $x^{-1}y$ is at least $M^3q^{-o(1)}$. Since each individual representation count is at most $M q^{o(1)}$ and their sum is $M^2 q^{o(1)}$, the pairs with at least $M q^{-o(1)}$ representations form a graph of density $q^{-o(1)}$, with at most $M q^{o(1)}$ different quotients. For instance use threshold half the collision count divided by $|X_0||Y_0|$.

We include the bipartite selection step. Pad both parts to equal size $N=M q^{o(1)}$ by isolated vertices. Let the density be $b=q^{-o(1)}$. First discard edges at left vertices of degree below $bN/2$. Sample a uniform right vertex, with neighbourhood $D$ in the remaining graph. Its size is at least $bN/4$ with probability at least $b/4$. The expected number of ordered pairs in $D$ with fewer than $b^4 N/2^{14}$ common neighbours is at most $b^4 N^2/2^{14}$. Thus one can have the indicated size and at most $b|D|^2/128$ such pairs. Retain the vertices of $D$ with at most $b|D|/8$ bad partners to form $X$. For $Y$ take the right vertices with at least $b|D|/4$ neighbours in $D$. There are at least $bN/4$ of them by the degree lower bound on $D$. Every $x\in X,y\in Y$ have at least $(b|D|/8)(b^4 N/2^{14})$ three-step walks from $x$ to $y$. The walks give distinct triples of popular quotients since they can be recovered from $x$ and these quotients. Their alternating product is $x^{-1}y$. Fix one pair per distinct product to obtain (2).

The proof gives the same error scales for any family with uniform input bounds. In particular if one of the distributions is permuted, all dyadic levels may be taken from the unpermuted list and then permuted.

## 4. Popular products with control of all fixed powers

From (2), $|X^{-1}X|\le |X^{-1}Y|^2/|Y|\le M q^{o(1)}$ by inserting one intermediate element as in §2. Hence the number of collisions of $xy^{-1}$ on $X^2$ is at least $M^3q^{-o(1)}$ by rearranging the equation for $X^{-1}X$ and applying Cauchy. Take $B=B^{-1}$ consisting of the elements with at least half the average representation count weighted by representations, i.e. threshold equal to half this collision count divided by $|X|^2$. At least $M^2q^{-o(1)}$ pairs contribute. In particular
$$
             |B|=M q^{o(1)},\qquad |B^h|\le M q^{o(1)}
             \quad\text{for every fixed }h.                      \tag{3}
$$
Here $B^h$ denotes a product set. To see the upper bound fix one expression per product and choose all representations $b_i=x_i y_i^{-1}$ in that expression. The tuples $(x_1,y_1^{-1}x_2,\ldots,y_{h-1}^{-1}x_h,y_h)$ have only $M^{h+1}q^{o(1)}$ possibilities. For each fixed expression they recover all its representations, of which there are at least $M^h q^{-o(1)}$, and they determine the product without knowing the expression. The identity belongs to $B$.

If a set of group elements has $\sigma$-mass at most $q^{-\beta}$ for fixed $\beta>0$, then it contains at most $M q^{-\beta+o(1)}$ members of $X$. This applies simultaneously to every translate or fibre for which the probability bound is known. The fixed-power losses in (3) will only be used after $\beta$ or the field generation exponent in §1 is fixed.
