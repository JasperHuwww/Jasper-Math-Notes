# A rectangular obstruction with one prescribed family of signs

[PROOF, provisional hand proof, 2026-12-28] Use the gluing principle of [row relations §1](ramsey/row-relations.md). A rectangle in an **arbitrary second** partial Latin square supplies both a relation and the activation count. There is no separation assumption on the sign columns. The two other sign families can be chosen freely.

## 1. A finite inequality

Let $E\subset X\times Y\times Z$ be a partial Latin square with parts of size $n$. Write $F(x,s)$ for the $XY$ projection and $f=2F-1$. Given $z\in Z$ put $T_z s=x$ if $(x,s,z)\in E$. Take any set $D\subset X$ and let $A_z=\{s:T_z s\in D\}$, requiring definedness. Write
$$
 \Delta=n^{-3}\#\{(z,s,s'):s,s'\in A_z,\ 
                          f(T_z s,s')=f(T_z s',s)\}.
$$
Include the diagonal. Choose any partial Latin square $L\subset P\times Y\times R$ on parts of size $n$, written $(p,s,r)$, any signs $u_p,v_r$ on $D$ and any signs $\sigma_{pr}$ on its occupied positions. Define
$$
 \rho=n^{-3}\sum_{(p,s,r)\in L}\#\{z:s\in A_z\},\qquad
 e=n^{-3}\sum_{(p,s,r)\in L}
       \#\{x\in D: f(x,s)\ne\sigma_{pr}u_p(x)v_r(x)\}.
$$
Then
$$
                           \boxed{\rho^8\le15\Delta+32e.}          \tag{1}
$$

For fixed $z$ take the bipartite graph on $P,R$ of the positions of $L$ whose labels $s$ are in $A_z$. Give it density $\rho_z$. Its ordered rectangles with repetitions number at least $n^4\rho_z^4$ by Cauchy twice. Take two rectangles sharing a specified first label $s_0$. The two first **positions** need not agree. Cauchy in the common label gives at least $n^7\rho_z^8$ ordered pairs. Summing over $z$ gives $n^8\rho^8$ as a lower bound. Keeping the repetitions simplifies the count.

Let $S,S'$ be the ordered four-tuples of labels in the rectangles. Consider the sixteen products
$$
                   f(T_z s,s') f(T_z s',s),\qquad s\in S,\ s'\in S'.
$$
The first-first product is one. Off the $\Delta$ exceptions the other fifteen are all negative. On the other hand, with no $e$ errors their total product is one. Indeed for any one row argument from $D$, the four factors of a rectangle multiply to the product of its four $\sigma$ signs by cancellation of the two row and two column factors. Each rectangle is tested four times. Thus at least one error is necessary.

For fixed first label a rectangle has at most $n^3$ realizations. Any two specified slots with prescribed labels cost at most $n^2$ choices for a rectangle, even for equal labels. For adjacent slots prescribe the common vertex, and for opposite slots choose each edge of its own label. Consequently for any one of the fifteen comparisons and fixed labels in its two slots there are at most $n^5$ pairs of rectangles. If neither slot is the first, choose the common label, then use $n^2$ twice. If one slot is first, use $n^3$ and $n^2$. This gives the first term of (1). For a specific $e$ error, the specified cell of its rectangle leaves at most $n^2$ choices there and then at most $n^3$ for the other rectangle. With the row argument prescribed the label in the other rectangle determines $z$ if it exists. This gives the second term with $2\cdot4\cdot4$ possible tests. This proves (1).

## 2. Uniformity on dense strips

Assume the half regime and $N=o(n^3)$ as in [half cap §7](half-cap.md). Then $\Delta=o(1)$ and uniformly in $L,D$ we have
$$
                  \rho=\frac{|D|}{2n}\frac{|L|}{n^2}+o(1).
$$
Indeed the number of eligible symbols for $s$ is $\sum_{x\in D}F(x,s)$ by injectivity. Test the cut on $D$ with weights the label degrees in $L$ divided by $n$. Thus on any dense $D$ a positive fraction of the $n^2$ slots of any such $L$ cannot satisfy $f_s\simeq \pm u_p v_r$ in vanishing Hamming error. In particular with any further arbitrary signs $v_r$ on that strip, the products $f_s v_r$ in the matching of $L$ at $p$ have negligible concentration in any vanishing projective ball, in mean over $p$. This also holds if the signs, strip, matching system, centres and radii depend on the host. For example, if $|D|\ge d n$ and the selected positions have error at most $\eta n$ each, their upper limiting density is at most $(2^8\cdot32\eta/d^8)^{1/7}$, by (1).

The estimate localizes [product columns §1](product-columns.md) to a prescribed dense test strip, with a different matching system allowed. The original host supplies **only one** factor in the product. This is different from transporting two signs between moving row and column coordinates, as in [symmetric centres](symmetric-centres.md).

## 3. Application to the complementary table

At the endpoint considered in [complementary angles](complementary-angles.md), take $P=X$, $R=Z$, $L=Q=E\sqcup W$. Split the first row $a$ according to its vertex sign and take $D$ to be the opposite row class. The products in that note are precisely $f_s g_t$ on the matching at $a$. If a positive fraction of same-class angles failed its (6), by (7) there and a slowly vanishing tolerance a positive fraction of pairs would have projective distance $o(1)$ in the full denominator on $D$. Pick a best incident profile for each $a$. By averaging over at most $n$ choices per row, this selects $\Omega(n^2)$ positions of $Q$ contradicting §2. Hence (6) holds up to $o(n^3)$ errors. All three orientations work.

In particular, at each axis the completed matching has the signed skew identity on **all** types of angle in aggregate. For example
$$
         h(s,Q_a b)h(b,Q_a s)=-f(a,s)f(a,b)                       \tag{2}
$$
apart from $o(n^3)$ triples $(a,s,b)$. The bad choices from uncovered pairs are included. Thus period four on fixed windows holds for **all** row pairs, and for each pair of other parts. A window with three occupied positions is only known to close into a four-cycle under the original mixed hypothesis. Equation (2) gives no corresponding entry equality for same-class rows.

## 4. A strict improvement under a quadratic count

For labels $i,j$ of opposite vertex signs, take $t$ with $H(i,t)H(j,t)=1$ and $p$ with $F(p,i)F(p,j)=1$. Set
$$
          x=T_i t,\quad y=T_j t,\quad u=P_i p,\quad v=P_j p
$$
where $T_i,P_i$ here denote the actual matching inverses and forward maps at a **label**. The mixed entry identity in switching moment §4 gives the same completed symbol $c$ at $(x,j)$ and $(y,i)$, with $f(x,j)=-f(y,i)$. The label version of (2) at $j$ and at $i$ now gives
$$
        g(x,v)=-f(x,j)g(p,c),\qquad
        g(y,u)=-f(y,i)g(p,c).                                      \tag{3}
$$
This has $o(n^4)$ errors. Each mixed error leaves $p$ free, and for each error at $j,x,p$ the choice of $i$ recovers $t$ from $x$, with the analogous count on the other side. Thus the two crosses are opposite except on negligible mass. The same holds on the other two axes.

Consequently at $P\to1/128$ the unsigned reversal statistic $K_3(i,j)$ must have vanishing mean across the two balanced halves. The positive rectangle estimate [two marks (9)](two-marks.md) excludes this when $N=O(n^2)$. In particular for every fixed $C$ there exists $\eta(C)>0$ with
$$
               \limsup P\le 1/128-\eta(C)
           \qquad \bigl(|E|/n^2\to1/2,\quad N\le Cn^2\bigr).       \tag{4}
$$
The uniform gap follows by taking a diagonal sequence if necessary. This concerns the second moment rather than the edge density. Under only the subcubic count, (3) and the upper bound $1/128+o(1)$ still hold at the indicated stages. The quantitative separation in (4) uses the stronger count.

## 5. Checks

[DATA] [Finite accounting](code/check_codex_rectangle_labels.py), seed 12230, tested the glued rectangle inequality, including every individual slot load and the parity with all errors retained, on 46,468 pairs in 72 small instances. All four exact sign patterns in the comparison step of §4 gave opposite crosses. The asymptotic applications were not part of these tests.

## 6. Random labels with two conditional atom bounds

There is a version allowing nonuniform or arbitrarily large vertex sets on the two free sides. Keep $E,D,A_z,f,\Delta$ from §1 and take finite probability spaces $P,R$ with their product law. At each position prescribe a subprobability distribution $q_{pr}(s)$ on $Y$. Sample a label there, leaving the position unused with the remaining probability. Suppose $C\ge1$ and
$$
          \mathbb E_r q_{pr}(s)\le C/n,\qquad
          \mathbb E_p q_{pr}(s)\le C/n                              \tag{5}
$$
for every $s$ and fixed vertex on the other side. There is **no** bound on individual $q_{pr}(s)$ besides the subprobability condition. Take arbitrary $\sigma_{prs}\in\{\pm1\}$. Define
$$
 \rho=\mathbb E_{p,r,z}\sum_{s\in A_z}q_{pr}(s),\qquad
 e=\mathbb E_{p,r}\sum_s q_{pr}(s)
        \frac1n\#\{x\in D:f(x,s)\ne \sigma_{prs}u_p(x)v_r(x)\}.
$$
Then
$$
                         \rho^8\le15 C^4\Delta+32 C e.              \tag{6}
$$

To prove this take two rectangles independently, sampling each of their two rows and two columns independently. At each slot sample a label independently given the vertices, **including** on repeated positions. Weight the joint law by $n$ times the indicator of equal first labels. Restrict all eight labels to $A_z$ with $z$ uniform and independent. This is a finite measure. Its mass is at least $\rho^8$ by the same Cauchy argument as before, using $B_z(p,r)=\sum_{s\in A_z}q_{pr}(s)$ for the weighted rectangle count. In detail the one-rectangle mass at $z$ is $\mathbb E_{p,p'}(\mathbb E_r B_z(p,r) B_z(p',r))^2$. The total joint mass before activation is at most $C$.

Any slot has atoms at most $C/n$ before gluing. A pair of different slots in one rectangle has atoms at most $C^2/n^2$ by conditioning on the common vertex if adjacent, and by independence if opposite. Therefore a pair across the rectangles other than first-first has atoms at most $C^4/n^2$ in the glued law. With two noninitial slots, use the two bounds for pairs with the first slot and sum over its label, multiplying by $n$. With just one noninitial slot the cost is at most $C^3/n^2$. The activation restriction can only reduce the mass, so the fifteen flip tests cost at most $15C^4\Delta$. For any one of the thirty-two approximation tests first keep both labelled rectangles fixed. As $z$ varies, the tested label in the other rectangle visits each row at most once. Each labelled rectangle has marginal dominated by $C$ times its original law before imposing activation. Hence the cost per slot test is at most $Ce$. The parity argument in §1 is unchanged. This proves (6).

In the half regime, for fixed $C$, one still has $\rho=(|D|/2n)\mathbb E_{p,r}\sum_s q_{pr}(s)+o(1)$ by the cut, since the total label marginal has atoms at most $C/n$. Thus the obstruction applies with arbitrary correlation between the label and the two vertices subject to (5). In particular, if a joint probability law of $(p,r,s)$ has $(p,r)$ law bounded by $L$ times a product law $\pi\otimes\mu$, and its $(p,s),(r,s)$ laws are bounded respectively by $L$ times $\pi\otimes{\rm Unif}(Y)$ and $\mu\otimes{\rm Unif}(Y)$, use $q_{pr}(s)=\Pr(p,r,s)/(L\pi(p)\mu(r))$ on the support. This gives $C=1$, mass $1/L$ and a positive lower bound for the average projective Hamming error on every fixed dense strip whenever $L$ is bounded.

With varying $C$, (6) requires $C^4\Delta=o(1)$ and $Ce=o(1)$ for a vanishing conclusion on $\rho$. A cut replacement would need its own rate, or one can use $\rho$ directly. These conditions are explicit. A bound on the marginal of $s$ alone need not suffice, since for $s=p$ uniform the first sign family can simply equal $f_s$.

## 7. A shorter route to the completed angle rule

The diagonal argument in complementary angles §4 can be omitted once §1 here is available. The coactivation calculation there through (4) makes every failing mixed pair of missing cells have projectively close profiles on the opposite row class in mean. Apply §2 to that class exactly as in §3 above, now selecting partners of opposite label signs. This rules out positive failure density. Thus the logical order for a short proof is (1) here, complementary angles §§1–3, this paragraph, complementary angles §6 and finally §3 here. There is no use of either moment strictness argument in this derivation.

## 8. Random-label checks

[DATA] [Finite checks](code/check_codex_random_labels.py), seed 12232, cover 120 nonuniform laws and 19,440 comparisons of two noninitial slot marginals, together with the total glued mass, the activation lower bound and (6). The laws allow independent label draws at repeated positions. All comparisons use common integer denominators.
