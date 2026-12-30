# Finite incidence constraints and partial Latin charts at several pivots

[PROOF mod LIT, provisional.] Use [the product threshold](horizontal-product.md) with its stated inputs. There is no bounded multiplicity loss in the exponent or in the density threshold. The point is to charge a union of possible crossed readings, with the matched readings then chosen for that particular edge.

## 1. A finite rule

In (1) of the product proof, at each tested pivot $d$ take a finite fixed set of types $I_d$ and submarks $f_{d,t}\ge0$ summing to $f\le1$. For short write $f_t$ at that pivot. Specify any subset $\mathcal R_d\subset I_d^4$ such that
$$
 \forall\,\varnothing\ne L\subseteq I_d\quad
 \forall\,t,t'\in L\quad
              \exists\,a,b\in L:\quad (a,b,t,t')\in\mathcal R_d.   \tag{1}
$$
The order is matched first, then crossed, and the four positions are $(x,y),(xg,yg),(xg,y),(x,yg)$. Assume
$$
             \sum_{(a,b,t,t')\in\mathcal R_d}
                 \mathcal T_d(f_a,f_b,f_t,f_{t'})=o(1)             \tag{2}
$$
at each tested pivot. Then both (2) and (4) of the product proof hold. The following three rules are of particular interest.

* $a=b$, with unrestricted $t,t'$.
* $a=t',\ b=t$, with unrestricted $t,t'$.
* $a=t,\ b=t'$, with unrestricted $t,t'$.

Thus one may ask for equality of the two matched types, or independently require equality of the two types on each of the two rows, or on each of the two columns. The last two assertions use the specific crossed order. Condition (1) is equivalent to checking singleton and two-element $L$.

## 2. Modification of the proof

Take $q\ge1$ bounding the number of types at any pivot. In §§4–6 of the product proof use
$$
   \rho=\eta/(100q),\qquad d_0=\eta/(10j\,2^q),\qquad
                   4e q^2\rho^{-4}\xi < n\rho\beta/4 .
$$
Here $j$ is the number of tested pivots. These choices precede all partitions as there. Take the plus and minus approximations $M_t,N_t$ to **every type separately**, on common bounded partitions of the corresponding kind at the cell. Use the same error $\xi$ for each type. Form
$$
             L_d=\{t:M_t\ge\rho\},\qquad
             U_d=1_{\{\exists t\in L_d:\ N_t\ge\rho\}} .
$$
The part of $f$ missed by $U_d$ has mean at most $2q\rho$, by charging each $f_t$ to its own two discarded events. With the ordinary input, matched label and quadratic readings fixed, $U_d$ is a union of colour atoms on the one extra variable $w_d$. Thus it admits (9) there allowing the third ordinary unary as well. Use full atoms and smooth the extra variable only. Write $U'_d$ for the smoothed value. It is zero where $L_d$ is empty and is in $[0,1]$ everywhere. The additional ordinary unary introduces no new linear form. The bounds (10)–(11) there apply with an enlarged $b$.

From the putative excess, $\mathbb E T\prod_d U'_d\ge\sigma^j\mathbb E T+\eta-j(2q+1)\rho$. Clamping at $\sigma$ as before gives some pivot and a **fixed nonempty subset** $L$ with
$$
              H=1_{\{L_d=L,\ U'_d>\sigma+\rho\}},
                         \qquad \mathbb E H\ge d_0 .               \tag{3}
$$
Indeed the total cost of the parts with $U'_d\le\sigma+\rho$ is at most $j\rho$, and there are at most $j2^q$ choices. Pigeonhole as before. Use the graph count (6) of that proof. Protect all the individual norm errors. The vertex bound (15) holds for $U_d$ using the additional ordinary unary among the other forms.

On an edge with $D=1$ and both diagonal vertices passing $U_d$, choose $t,t'$ witnessing those vertices in the required order. Both lie in $L$, and **both off-diagonal positions have this same list $L$**. Choose $a,b$ by (1), paying for each ordered pair $t,t'$ at most once. The corresponding four factors $M_a,M_b,N_t,N_{t'}$ are all at least $\rho$. Drop $D$ after this choice and sum over at most $q^2$ pairs. Thus the edge bound becomes
$$
                  \mathbb E D U_i U_j
                       \le q^2\rho^{-4}(4\xi+o(1)).
$$
The comparison under (2) is by four single-slot replacements, using plus at the matched and minus at the crossed positions. Conditional counts in the final chart are small for every allowed tuple by nonnegativity and the primitive maximum argument. This proves the claimed contradiction. The product-step comparison with abelian factors uses the finitely many four-slot summands of (2) separately and so also extends. There is no consistency requirement on choices of matched types on different edges of the graph.

## 3. Application with bounded multiplicities

Let $A,B,C$ now denote the three parts of a partial Latin table, each of size at most $N\to\infty$, and let $\pi$ assign a group coordinate in $G$ to every vertex. Assume $|G|\le cN$. On a subcollection $D_0$ of the actual triples assume
$$
                \pi(a)\pi(b)\pi(c)=1 .
$$
Use the group family of the product proof, $p\ge5$. Suppose at $j$ specified pivots the number of ordered actual matched rectangles using four triples of $D_0$ is $o(N^3)$ at each pivot. For the moment assume that every group coordinate has at most $q$ actual preimages on each axis. We claim, in **any choice** of two parts, say $A,B$, that
$$
 \sum_{(a,b,c)\in D_0} T(\pi(a),\pi(b))
       \le \lambda^j\sum_{a\in A,b\in B} T(\pi(a),\pi(b))+o(N^2).    \tag{4}
$$
The weight can be any $[0,1]$ function on the group board whose pullback is an allowed test of the product proof. For example one may take products of arbitrary weights on the three group coordinates, the third evaluated at the forced group completion. On the right every actual pair counts, even when there is no corresponding actual third vertex.

If $|G|/N\to0$, the bounded-multiplicity conclusion is immediate. Otherwise pass to a subsequence where $|G|\asymp N$. Fix one representative in $A$ and $B$ above every occupied coordinate in its part. Put a mark downstairs at a group triple if the two representatives exist and belong to an actual triple of $D_0$ there. Give the mark the type $t$ of the actual $C$ vertex in a fixed enumeration of its own coordinate fibre. This is unique by linearity. No representative is selected in $C$.

At pivot $C$ require the same matched type. At pivots $A,B$ the coordinate of the $C$ vertex is one of the two inputs, after a possible inversion. Require equal types along each of its two values, using the corresponding second or third rule in §1. Then every counted square with nonidentity step lifts to four actual triples with the required matching. The two input values on either side are distinct in group coordinates. Representatives on the first two parts are fixed and each repeated third coordinate required for the reading has consistent actual type. Each actual ordered reading projects back uniquely. Identity steps cost at most $|G|^2$. Thus (2) holds uniformly for all choices of representatives, by the sequence formulation. This is why a theorem only for equal matched colours would not justify (4).

Choose each representative independently uniformly in its fibre. Write $m_A,m_B$ for the two multiplicities. Apply the relative cap to the test weighted additionally by $m_A m_B/q^2$ on the two coordinates. This is still a permitted test. Average and multiply by $q^2$. The selection probabilities cancel the two multiplicities on the occupied side, giving precisely (4). The same proof works with arbitrary extra weights on the actual $a$ and $b$ separately, by weighting the selected representatives before averaging. Products of weights of unrestricted range in $[0,1]$ can be reduced to indicators by integration of superlevel sets.

## 4. Diffuse charts

It suffices on just one part $X$ that
$$
 \lim_{q\to\infty}\limsup_{N\to\infty}
     N^{-2}\sum_{x:\ m_X(x)>q} d_X(x)=0,                            \tag{5}
$$
where $d_X(x)$ counts incidences of the aligned triples at coordinate $x$. Indeed keep first the triples with $m_X\le q$. Above a fixed coordinate of either other part, fixing an actual vertex in the remaining part leaves at most $q$ choices by the group equation and linearity. Thus coordinates of multiplicity $>Q$ there cost at most $qN^2/Q$ per part. Truncate at fixed bounds, apply (4) and restore the whole right side by positivity. Then take the errors to zero. This uses exactly the truncation of [horizontal lifts §4](horizontal-lifts.md), now with the power $j$. For any positive fixed excess even without (5), the same truncation gives the concentration alternative there, namely a positive mass of triples simultaneously in three coordinate sets of size $o(N)$.

For $T=1$, the comparison is with the actual area of any pair of parts. One may discard $o(N^2)$ exceptions to the group equation from the outset. If the tested pivots include all three, all the matched rectangles use four distinct triples on at most seven points, with bounded multiplicity of readings. The result requires a chart and the indicated excess. It supplies no extraction of such a chart from an arbitrary dense partial Latin table.

## 5. Local checks

[Finite checker](code/check_codex_horizontal_product.py) verified 8,445 list implications. On 60 partial restrictions of Latin lifts over cyclic groups it compared the actual ordered readings after representative selection with the three projected rules. The two sets agreed, with 11,616 readings among 92,588 available nontrivial projected squares. Interchanging the row and column rules produced 5,786 disagreements. These incidence checks apply to arbitrary orders, independent of the analytic hypotheses.
