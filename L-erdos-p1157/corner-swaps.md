# Binary prediction, two swaps and the occupied centre

[PROOF, provisional hand proof] Unlike [corner predictions](corner-predictions.md), this criterion never asks for the letter in a filled fourth position. No group approximation is involved. It gives a second proof of a strict ordinary octahedron gap and an obstruction at small matching loads.

## 1. Two swaps

Use the subcubic half setting and notation of [corner overlap](corner-overlap.md). Write $P_a x$ for the column of $a$ on row $x$, and $f=2F-1$. Suppose a sign $D(a,b,u)$ satisfies
$$
         D(a,b,u)=f(T_b y,P_u x),\qquad (x,y,a)\in E,
                    \quad H(y,b)G(x,u)=1                         \tag{1}
$$
apart from $o(n^4)$ errors. Then $D$ is alternating outside $o(n^3)$ ordered triples. Equivalently one can change it on $o(n^3)$ arguments and require exact alternation on pairwise distinct letters.

Here are the details of the first transposition. On a column $y$ with both letters $a,b$ require $G(T_a y,u)G(T_b y,u)=1$. On those records
$$
                  D(a,b,u)=-D(b,a,u)
$$
apart from $o(n^4)$ errors. The two corners are exactly the two orders around $y$ with new letter $u$, and the crosses are complementary by the flip at $u$. A flip error at $u$ leaves only $y$ free.

Every positive-density family of independent keys $a,b,u$ has $\Omega(n^4)$ such records. Indeed before requiring $G(T_b y,u)=1$ this follows from [corner predictions (3)](corner-predictions.md) with one extension in each direction. At fixed $a$ take the partial Latin table $(y,b)\mapsto T_b y$ with test $u$. The two masks are
$$
        H(y,a)G(T_a y,u),\qquad 1_{\{(a,b,u)\text{ in the family}\}} .
$$
Apply [moving glue §§1,3](ramsey/moving-glue.md) with tested shadow $G$. Its lower-tail conclusion applies after averaging over $a$, by choosing a positive proportion of $a$ with initial mass bounded below. This argument permits an arbitrary bad family on the keys. It does not assert uniform codegrees on each triple. Thus the first transposition follows by testing precisely its exceptions. Transpose the physical table, with $D(a,u,b)$ as the corresponding rule, to obtain the transposition of $a,u$. The two transpositions generate all six permutations. Discarding all permutations of the exceptional triples costs $o(n^3)$.

## 2. A parity obstruction on a repeated rectangle

Require $F(x,y)=1$ and both $b,u$ to occur at row $x$ and at column $y$. At all but $o(n^4)$ such centres,
$$
             f(T_b y,P_u x)=-f(T_u y,P_b x).                     \tag{2}
$$
Indeed use $a=L(x,y)$ twice in (1). Each exceptional triple costs at most $n$ choices of $(x,y)$, and each prediction error is tested at most once per order. In the notation of [centre split §1](centre-split.md) this gives $K_+^Z=o(1)$, with the **letter** part as the matching index. It gives no such inference at an absent centre.

Consequently
$$
                       \nu=o(1).                                \tag{3}
$$
For clarity we detail the parity argument from [strict prism §2](strict-prism.md), which only uses (2) here. On the active rows at $s$ put $S_s(i,j)=f(i,P_s j)$. An arc $i\to j$ of colour $b$ means $P_b i=P_s j$. For two such arcs $i\to j,i'\to j'$ the signs $S_s(i,i')$ and $S_s(j,j')$ are opposite up to $o(n^4)$ exceptions in all. Indeed if $F(i,P_s j')=1$, apply (2) at that centre with $s,b$ and use skew at $s$ on the two pairs. Otherwise $F(i',P_s j)=1$ by the flip at $b$ up to negligible errors, and reverse the roles. Each centre and its labels recover the arcs up to order. Each skew or flip error leaves just the other label free.

In a rectangle with array $[s,c\,;\,b,d]$ require that the bottom row and the right column are both active at $s$. If $j$ is the upper row, $i$ the lower row and $l$ the row corresponding at $s$ to the right column, the arcs are $i\to j$, $j\to l$, $i\to l$ of colours $b,c,d$. For a second such rectangle with identical entries the three comparisons cannot all hold on the three pairs of corresponding vertices. A failed arc comparison has at most $n$ lifts at each position. For either short arc choose the remaining vertex in the first copy and use the colour at its incident short arc in the second. For the long arc choose $j$ and recover $j'$ via $b$. There are $o(n^5)$ such repeated active rectangles. By the activation inequality [strict prism (4)](strict-prism.md), at least $\nu n^5/16-o(n^5)$ repeated rectangles are active in both copies. This proves (3). It also implies vanishing normalized prism moment via [prism overlap (2)](prism-overlap.md).

## 3. Consequences and limits

A positive lower bound on $\nu$ forces $\Omega(n^4)$ binary prediction errors, without predicting any actual fourth letter. In particular at the endpoint $1/128$ the argument of [corner predictions §2](corner-predictions.md) would supply such a binary predictor by taking the majority status. This gives another proof of the strict gap in that note, independent of the reconstruction and group steps. The moving-test input here makes the margin ineffective.

Under (1), the sum of $d$ in [corner overlap (2)](corner-overlap.md) over paths is $o(n^4)$. Each mismatch requires a wrong prediction on one of two corners, and an individual wrong corner admits at most $n$ choices of its partner for each order. Thus on a uniform path we have simultaneously
$$
    m/n\to0\ \text{in probability},\qquad
    \lim_{\eta\downarrow0}\limsup_n\Pr\{m\le\eta n/R\}=0 .         \tag{4}
$$
The first statement uses (1) of corner overlap and (3) here, the second uses (3) there. Moreover $R\nu$ has positive lower limit by (7) there, and $R$ must tend to infinity. The same restriction applies to the transposed path law with its own angle count. In particular a bounded quadratic count is excluded, even without the metric theorem in ordinary scarcity, if prediction is asymptotically perfect. This argument leaves room for diverging, sublinear path multiplicities at general subcubic count.

## 4. A common spectral restriction for all fixed powers

Use probability measures on each single part and each product. For any fixed integer $h\ge1$ put
$$
 A_h(j,\mathbf r)=\prod_{i=1}^h f(r_i,j),\quad
 B_h(a,u;\mathbf b)=\prod_{i=1}^h D(a,b_i,u),\quad
 C_h(y,j;\mathbf b)=\prod_{i=1}^h H(y,b_i) f(T_{b_i} y,j).
$$
A missing factor gives zero in $C_h$. Regard semicolon or comma as separating the two sides of each matrix as indicated. Write $T_r(M)$ for the squared Hilbert-Schmidt mass after rank $r$ in the probability normalization (the total mass is the mean square entry). For **every** $r=r_n$ with $n\nu=o(r)$,
$$
                     T_r(A_h)+T_r(B_h)=o(1).                     \tag{5}
$$
This includes the transposed version of $A_h$ with column products on rows. In (1) the letter names can be permuted outside a negligible set, so the single free letter in the definition of $B_h$ can occupy any slot. By (3) the rank can be $o(n)$. This is an averaged squared-error statement.

To prove this use the operator on pair spaces
$$
 (L_*V)(y,j)=\frac1n\sum_{x:F(x,y)F(x,j)=1}V(L(x,y),L(x,j)).
$$
It is a contraction and $\sum \sigma_i(L_*)^4=n\nu$ by (1) of corner overlap, since $L_* L_*^*$ has entries $m/n^2$ in ordinary matrix notation. We have in normalized matrix $L^2$
$$
 L_*^\top C_h=2^{-h-2}B_h+o(1),\qquad
 \left(\prod_i H(y,b_i)\right)L_* B_h=\tfrac14 C_h+o(1).       \tag{6}
$$
An error in a product comparison costs at most $h n^{h-1}$ times the one-letter error count. After replacing the signs, for the first formula count $x$ with $G(x,a)G(x,u)=1$ and $H(P_a x,b_i)=1$ for every $i$. The normalized count converges to $2^{-h-2}$ in mean square by the second moment in [corner predictions §2](corner-predictions.md), using $h$ copies of the column common-neighbour factor. For the second formula only the row codegree at $y,j$ is needed. The bounded errors pass from first to second moments.

Truncate $L_*$ after rank $r$. The remaining operator norm is at most $(n\nu/(r+1))^{1/4}$. This proves the assertion about $B_h$ by the first formula. For $A_h$ the mask in the second formula cannot simply be dropped. Write $U$ for the matrix after removing the first $r$ singular terms of $A_h$. Form $C_U$ by replacing $\prod_i f(T_{b_i}y,j)$ by $U(j,(T_{b_i}y)_i)$ in $C_h$, retaining the mask. Its Hilbert-Schmidt norm is at most one by injection for fixed $y$. Its operator norm as a map from $\mathbf b$ to $(y,j)$ is at most $1/\sqrt{r+1}$. In fact each fixed-$y$ operator is $U$ applied after a partial permutation of the input tuple, so one can average the squared bounds in $y$. Therefore
$$
 |\langle C_U,L_* B_h\rangle|
 \le\|L_*^\top C_U\|_{\rm HS}
 \le (n\nu)^{1/4}\left(\sum_i\sigma_i(C_U)^4\right)^{1/4}
 \le (n\nu/(r+1))^{1/4}.                                        \tag{7}
$$
Here the middle step pairs $L_* L_*^\top$ with $C_U C_U^\top$ by Frobenius Cauchy. But by the second identity of (6), the pairing on the left before taking absolute values is
$$
  \tfrac14\mathbb E_{j,\mathbf r}
       U(j,\mathbf r) A_h(j,\mathbf r)
       \mathbb E_y\prod_i F(r_i,y)+o(1)
      =2^{-h-2}T_r(A_h)+o(1).
$$
The last codegree converges in mean square on independent $\mathbf r$ by the cut of $F$. Cauchy handles the possibly unbounded residual. This proves (5).

For example, writing $q(i,j)=\mathbb E_x f(x,i)f(x,j)$ on columns, (1) forces for each fixed $h$
$$
      \liminf n\nu\, \mathbb E_{i,j} q(i,j)^{2h}>0.               \tag{8}
$$
In fact the fourth singular sum of $A_h$ equals the displayed moment, by taking Gram entries on its single-column index. The same holds for row correlations in the transposed problem. Take $r$ just above a sufficiently large fixed multiple of $n\nu$ in (7) to leave at most half the mass past $r$, then use Cauchy on the first $r$ squares. Alternatively use $U=A_h$ itself in (7), with the actual fourth sum, giving lower limit at least $2^{-4h-8}$. Indeed $C_U^\top C_U$ is an average of Gram operators of partial column permutations of $U$. Its Hilbert-Schmidt norm is at most that of $U^\top U$ by restriction and the triangle inequality. The diagonal term of the moment alone contributes $1/n$ and hence cannot account for this by (3). Neither (4) nor (5) rules out simultaneous growth of $R$ and concentration of the spectra.

## 5. A finite comparison without any prediction or angle assumption

In any partial Latin table let $U(j,\mathbf r)$ be arbitrary, $h$ the length of the row tuple $\mathbf r$, $W(x,y,j)$ a weight of modulus at most one on wedges, and $J(y,\mathbf b)$ any weight of modulus at most one. For each $(a,u,\mathbf b)$ set
$$
 \Phi(a,u,\mathbf b)=\frac1n
       \sum_{x:G(x,a)G(x,u)=1} W(x,y,j) J(y,\mathbf b)
         \left(\prod_i H(y,b_i)\right) U(j,(T_{b_i}y)_i),
 \qquad y=P_a x,\qquad j=P_u x .
$$
For real weights one has
$$
           \|\Phi\|_2^4\le n\nu\sum_i\sigma_i(U)^4 .              \tag{9}
$$
In fact $\Phi=L_W^\top C_{U,J}$, with $L_W$ using the weight $W$ in $L_*$ and $C_{U,J}=J C_U$. The entries of $L_W$ are dominated in absolute value by those of $L_*$. Expanding the fourth trace gives the bound $n\nu$. At fixed $y$ a partial permutation followed by multiplication by $J$ is still a contraction. The same Gram averaging used after (8) bounds the other fourth sum. Now use the middle inequality of (7).

For $h=1$, this compares an arbitrary query on the three letters to a spectral approximation of a fourth-position test. For instance let $A(j,r)=F(r,j)$, $U$ its residual after rank $r_0$. With any further test $D(a,b,u)$ of modulus at most one, the full-denominator error on replacing $A$ by its approximation in the weighted corner average is at most $(n\nu/(r_0+1))^{1/4}$. It is immaterial that the approximation may be unbounded. Both the wedge weight and the additional weight depending on the column and the query are retained.

### A criterion for prediction no better than a fair bit

Let $U=A_h$ for the signs $f$ of the table and let $q(i,j)$ have the meaning in §4. Assume for some fixed even $h\ge2$ that
$$
                     n\nu\,\mathbb E q(i,j)^{2h}=o(1).           \tag{10}
$$
There is no half-density or four-set assumption here. Give any sign rule $D(a,b,u)$ and define its signed bias on a wedge by
$$
       \gamma(x,y,j)=\frac1n\sum_{b:H(y,b)=1}
                  D(a,b,u) f(T_b y,j).
$$
With $W=J=1$, test (9) against $\prod_i D(a,b_i,u)$. The result is
$$
        n^{-3}\sum_{\text{wedges}}|\gamma|^h
                  \le (n\nu\,\mathbb E q(i,j)^{2h})^{1/4}.       \tag{11}
$$
Thus except for $o(n^3)$ wedges the error count is half the number of defined queries up to $o(n)$. This holds uniformly even on choosing from a list of $l$ rules at each key, provided $l^4 n\nu \mathbb E q^{2h}=o(1)$, by summing (11). A bounded number of rules also works under $n\nu\mathbb E q^2=o(1)$ by using $h=1$ and $W=\operatorname{sign}\gamma$.

An example of sufficient conditions for (10) is $\nu=o(1)$ together with $|q(i,j)|\le n^{-c}$ outside $O(n)$ ordered pairs, for any fixed $c>0$. Choose $2ch\ge1$. Unlike the list bound in [corner overlap §5](corner-overlap.md) this gives vanishing advantage but asks for a rate on column correlations. It is not inferred just from the three shadow cuts.

### Joint queries and conditioning

In fact under (10) fix any $k\ge1$ independent query letters $\mathbf b$. Average with weight $\prod_{i\le k}H(y,b_i)$ on each wedge. When computing the joint answer word, one can replace the $k$ signs by independent fair signs on the same eligible queries, with $o(1)$ error in total variation on the law of
$$
                   (a,u,\mathbf b,\text{answer word})
$$
in full $n^{k+3}$ units. This remains true after restricting to an arbitrary subset of wedges. Alternatively, a bounded mark carried by each wedge can be fixed before the query, or a bounded mark on $(y,\mathbf b)$ can be inserted. It is not a conditional assertion after revealing $y$ as an extra vertex jointly with all the key variables to the test.

To see this take a nonempty subset of $s$ answer slots, a bounded test $D(a,u,\mathbf b)$, and a bounded real weight $J(y,\mathbf b)$, both of modulus at most one. For each wedge integrate the product of those $s$ signs times $DJ$ and the eligibility mask. Raise the result to the even power $h$ in (10). Freeze the unused query letters in each of the $h$ tuples. Absorb their eligibility into the product of the $J$ weights, with the frozen values fixed. Apply (9) to the $sh$ active slots with $U=A_{sh}$. The product of the $D$ tests is one-bounded. This bounds the mean $h$-th power in full wedge units by $(n\nu\,\mathbb E q^{2sh})^{1/4}=o(1)$. Now take the absolute value in first moment, permitting the wedge restriction. Fourier expansion on the finite sign cube, choosing a separate arbitrary test of the key and queries for each coefficient, gives the total variation assertion. The constant term preserves the eligible query law exactly.

For any fixed $0<\lambda<1$ the same comparison works for centred responses $F-\lambda$ under (10) formed from that centred array in place of $f$. The new answers are independent Bernoulli variables of parameter $\lambda$. Expand in products of the centred coordinates. This is a relative comparison only on sets of positive mass. With three shadow cuts at density $\lambda$ and no extra marks, the original eligible count on independent $(a,u,\mathbf b)$ keys divided by $n$ tends to $\lambda^{k+2}$ in absolute mean by the same codegree proof as (6).
