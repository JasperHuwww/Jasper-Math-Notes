# An edit entropy bound from overlap of the three witness charges

[PROOF, provisional hand proof] Suppose $E$ has order $n$, density $1/2+o(1)$ and $N=O(n^2)$ unordered witnesses on at most seven points. Measure information in bits. We count the short descriptions needed to approximate $E$ in $o(n^2)$ cell edits. This combines [class records](class-records.md) with the reverse Pasch implication of [companion pairs §8](companion-pairs.md).

## 1. Bound

For a uniform family with $\limsup N/n^2\le b<1/8$, the log covering number with some vanishing relative edit radius is at most
$$
          \bigl(\Psi(b)+o(1)\bigr)n^2,\qquad
          \Psi(b)=\frac{(3-\sqrt{9-64b})^2}{128}.                  \tag{1}
$$
In particular $\Psi(b)\sim (8/9)b^2$ at zero and the left limit at $1/8$ is $1/32$. At $b=1/8$ the general bound is $1/8$, and for $b>1/8$ we give the strict improvement
$$
                    b-\frac{2-\log_2 3}{18}\,(4b-1/2).             \tag{2}
$$
These are upper bounds. The endpoint $1/8$ in the quadratic budget admits a structural characterization, including the possible jump. See §6. The proof gives no existence claim at this or any other quadratic budget.

## 2. Choosing classes closed under Pasch completions in measure

Use $d_X,d_Y,d_Z$ for the maximum of the two incident normalized neighbourhood distances, as in class records §2. We need partitions as there with one extra feature. For any sequence of Pasch laws with each of the four marginal cell laws bounded by $C/n^2$ at every cell for a fixed $C$, the probability that **exactly two** of the three vertex pairs lie within their respective classes tends to zero.

Here are details on the choice of scale. On typical vertices in each part the graph of distinct pairs at distance at most $.01$ has $O(n)$ edges by class records (2). For fixed $h$ restrict attention to ordered Pasches all of whose six vertices are typical and have degree at most $h$ in their respective graphs. For every $t>0$ the number in units $n^2$ satisfying
$$
                     d_X,d_Y\le a,\qquad d_Z>t                     \tag{3}
$$
has upper limit tending to zero as $a\downarrow0$. Otherwise choose a subsequence and a uniform such Pasch at $a\to0$. Each of its four cells has atom $O_h(1/n^2)$, since given any cell there are at most $h^2$ possibilities for the opposite row and column, after which the other symbol is determined. This contradicts companion pairs (11)–(12). Use this for all permutations of the three parts.

At stage $j$ choose $j$ disjoint intervals $(a_i,t_i]$ inside $(0,1/j)$ with $2a_i\le t_i$. Choose successively a top $t_i$, a small enough positive $a_i$ so the upper limit in (3) at $h=j$ in every orientation is below $1/j$, then the next top below $a_i$. For sufficiently large $n$ all these normalized counts are at most $2/j$. Choose a stage tending to infinity so slowly that the distances required for the true predictions in class records §2 are also less than the smallest $a_i$ apart from $o(n^2)$ exceptions. Take the interval containing the fewest typical pairs over all axes. There are $O(n/j)$ such pairs. Make all endpoints singletons and form the remaining classes by distance at most $a_i$ as in class records §2. The same proof with the interval gap preserves agreement on predicted classes, including for answers at removed endpoints.

In any law as stated, the mass through atypical vertices or removed endpoints is $o(1)$, and that through degrees above $j$ is $O_C(1/j)$ by the edge bound and the cell marginals. On the rest two within-class pairs and one outside give (3), proving the extra feature. We do not need a partition recognizing all possible distances tending to zero at once.

## 3. Charging real witnesses

Put $a_x=|[x]|-1$ and define $b_y,c_z$ similarly. Use a uniform true cell $e=(x,y,z)$ and write $a,b',c$ for its three values. For fixed $K$ restrict for now to $a,b',c\le K$. For each of the $a$ alternatives $x'$ form the angle at $y$ with the other row $x'$. Its second cell exists outside $o_K(n^2)$ total failures, and both crosses at this pivot exist outside the same order of errors. Indeed the domains and images for $x,x'$ differ in $o(n)$ positions, so both loads are $(1/2+o(1))n$ by class records §2. There are $O(n)$ ordered pairs inside classes. Charge the corresponding four-set containing $e$. For $y'$ use the pivot $z$ and for $z'$ use $x$. These cyclically chosen pivots are distinct.

Within any one direction the charges at $e$ are distinct. A seven-point set has a unique starting angle. Consequently charges at $e$ in different directions can coincide only at a Pasch. If they do, its two indicated vertex pairs are in the same classes. Outside a further $o_K(n^2)$ instances, the third pair is then in the same class too by §2. Indeed the two pairs in bounded classes give at most $(K+1)^2$ possible records through any one of the four cells, up to a constant for role choices. A positive mass of violations would give a contradicting law. And on such a Pasch the third charge necessarily gives that same witness, since the Pasch itself supplies the appropriate second edge and both crosses.

Thus, up to the summed errors, the number of different witnesses charged at $e$ is at least
$$
                    a+b'+c-2\min(a,b',c).                          \tag{4}
$$
Every witness has only four possible cells $e$. Writing $\mathbb E_E$ for the true cell law, we conclude
$$
  8N/n^2\ \ge\
   \mathbb E_E 1_{\{\max(a,b',c)\le K\}}
                   \bigl(a+b'+c-2\min(a,b',c)\bigr)-o_K(1).      \tag{5}
$$
The use of bounded class sizes here precedes the passage to the limit. There is no assertion of uniform integrability of the maximum.

## 4. Limits of the sizes and the entropy inequality

The class square bound gives $\mathbb E_E(a+b'+c)=O(1)$. By passage to a subsequence the law of the triple tends to one on finite nonnegative integers $A,B,C$. These are **pairwise independent** by the three shadow cuts, since each marginal of the true cell tends in total variation to uniform on its vertex part. They need not be jointly independent. Also $m=\min(a,b',c)$ is uniformly integrable. Indeed the proportion of vertices with $a_x\ge i$ is $O(1/i)$ by the square bound, and likewise on the other parts. The $XY$ projection has density at most three times product measure for large $n$. Thus $\Pr_E(m\ge i)=O(1/i^2)$ uniformly, without using a cut saving on small sets.

Set $t=\mathbb E\min(A,B,C)$ and take $N/n^2\to b_0$. Letting $K$ tend to infinity in (5) gives
$$
      8b_0\ge \mathbb E(A+B+C)-2t\ge\max\{3\sqrt t-2t,\ t\}.      \tag{6}
$$
Indeed $t\le\mathbb E(AB)=(\mathbb EA)(\mathbb EB)$ and analogously on each pair. The geometric mean of the three upper bounds is at least $t$, and the arithmetic mean of the three first moments is at least $\sqrt t$. The last bound in the maximum follows pointwise from (4).

Use the class records construction, keeping just the exact blocks of the true table at cost of an extra $o(n^2)$ bits if needed. The log filling count in bits divided by $n^2$ is at most $t/8+o(1)$ by class records (3), using uniform integrability. This also follows with no extra bits by bounding all the incorrect blocks as in that proof. If $b_0\le b<1/8$, then $t<1$ and $3\sqrt t-2t\le 8b<1$. The upper root for $\sqrt t$ exceeds one. The lower root is $(3-\sqrt{9-64b})/4$, giving (1).

## 5. More than one alternative

For a local filling with $d$ false choices at a position pair these false choices arbitrarily, leaving at most one aside. Each pair survives the two exclusion tests of class records §4 with probability $1/9$. The current row and column must each come first among three, since two distinct false choices have distinct excluding rows and distinct excluding columns. For $r$ surviving false choices,
$$
            \log_2(1+r)\le r-(2-\log_2 3)\lfloor r/2\rfloor.
$$
This follows by grouping the $r$ increments of the logarithm in pairs and using monotonicity of the increments. The pairing may depend on the filling in this calculation, since the entropy upper bound uses only the number of currently available choices. The estimate on expected entropy at this position is at most
$$
          d/4-\frac{2-\log_2 3}{9}\lfloor d/2\rfloor
          \le m/4-\kappa(m-1)_+,\qquad
          \kappa=(2-\log_2 3)/18.                                 \tag{7}
$$
Here $d\le m$ for the actual cell. Indeed its false choices at $x,y$ inject both into the other used columns of that row in the block and the other used rows of that column. The monotone upper bound in (7) also uses $d\le c$. Thus (7) sums to a log filling cost per $n^2$ of at most
$$
           t/8-\kappa(t-1)_+/2+o(1).
$$
Use $t\le8b_0$ to conclude (2). Taking subsequences and worst-case errors gives the uniform covering assertions, as in class records. The same argument applies to a single sequence of individual records before taking a covering family.

## 6. The exceptional endpoint and a descent

Suppose $N/n^2\to1/8$ and in the construction the log filling count divided by $n^2$ has lower limit strictly greater than $1/32$. Then (6) forces $t=1$ since $t\in[0,1]$ and $3\sqrt t-2t>1$ on $(1/4,1)$. Equality in the bound by $t$ in (6) implies $A=B=C$ almost surely. By pairwise independence and $t=1$ all three are identically one. In particular almost every vertex belongs to a class of size two.

We claim that up to $o(n^2)$ cell deletions the table is a complete order-two lift on these classes. First note that $4N=(1/2+o(1))n^2$. Almost all actual cells with all three classes of size two have the three charges available. Each such cell accounts for at least one pair consisting of itself and an incident witness. Since $\sum_e\#\{\text{witnesses through }e\}=4N$, all but $o(n^2)$ of them have exactly one incident witness and all three charges coincide. Thus they lie on the Pasch using the two members of each of the three classes. Keep all full Pasches of this form. Their pair projections are complete on the class pairs, so they descend to a partial Latin table $T$ on the classes of size two. Pad the three parts to the same size $n'=(1/2+o(1))n$ with isolates. The density of $T$ tends to one half.

There are $(1/8+o(1))n^2$ internal Pasches in this lift, leaving only $o(n^2)$ other witnesses. Every witness in $T$ lifts to at least one of the others. Choose one starting angle, lift its two edges at a common vertex, and use the two crossed pairs to lift the other two edges by completeness of the tables on their fibres. The lifted witness can be projected back uniquely. Thus $N(T)=o((n')^2)$.

Conversely, given **any** sequence $T$ at half density with $N(T)=o((n')^2)$, lift all three vertex parts by two and independently choose either of the two order-two Latin tables at each base cell. With $n=2n'$ the resulting $2^{|T|}$ tables have $N/n^2\to1/8$ uniformly. Besides the internal Pasches all other witnesses project their starting angles to distinct-edge angles with two positive crosses in the base. This uses Latin uniqueness if the two starting edges project to the same edge, since then the entire witness is internal. Each base angle has at most eight lifts and there are $O(N(T))$ such base angles. These tables require at least $2^{|T|-o(n^2)}$ centres in any cover at vanishing relative edit radius, even with arbitrary centres. Two choices at Hamming distance $j$ differ by $8j$ in symmetric difference, so one ball covers at most a Hamming ball of radius $o(n^2)$ about any covered choice.

Consequently, if there is no half-density sequence at subquadratic count, the endpoint upper bound at budget $1/8$ itself improves to $1/32$. If there is such a sequence, the full endpoint $1/8$ is attained as a covering exponent along a sequence. This is a conditional dichotomy. Neither existence nor nonexistence of those base tables follows.

## 7. Equality below the endpoint also descends

Suppose along a subsequence $N/n^2\to b_0\in(0,1/8)$ and the log filling count in §§2–5 divided by $n^2$ tends to $\Psi(b_0)$. Write
$$
                      r=\frac{3-\sqrt{9-64b_0}}4\in(0,1/2).
$$
Then $t=r^2$ and equality holds in (6). In particular all three means are $r$, and
$$
                        AB=AC=BC=\min(A,B,C)
$$
almost surely. This uses the pointwise lower bound of every pair product by the minimum, followed by equality of the means of those products. Pairwise independence now implies $A,B,C$ are all Bernoulli of mean $r$. For example, on $\{A>1,B\ge1\}$ the first product strictly exceeds the minimum and $B$ has positive probability of being positive. Any two positive values imply the third is positive. Vertices of class size two will be called paired, the others singleton when discarding a vanishing fraction. Write $X_1,Y_1,Z_1$ for the paired sets, each of size $(r+o(1))n$.

The limiting fraction of true cells with at least one paired vertex is $3r-2r^2=8b_0$. With three paired vertices the fraction is $r^2$. Except on $o(n^2)$ cells all the required charges on bounded classes were available. Thus the cells meeting the paired sets already use up $4N$ incidences of cells with witnesses, to within $o(n^2)$. Almost every such cell has exactly one incident witness and only $o(n^2)$ witness incidences are available at other cells.

In particular the triples on three paired sets again lie, except for $o(n^2)$ losses, on full order-two lifts. They have density tending to $1/2$ in $X_1\times Y_1\times Z_1$, using $(rn)^2$ for the denominator. The internal Pasches exhaust the witness incidences of the kept triples up to $o(n^2)$. By the same projection argument as in §6 we obtain a base of order $(r/2+o(1))n$ at half density with subquadratic count.

For the other cells meeting the paired sets there is just one paired vertex. Even here their unique witnesses are almost always Pasches. The two choices of pivot retaining the given partner in that class both work apart from $o(n^2)$ errors, by the two neighbourhood agreements. Since the choices must give the same witness, it cannot have seven vertices. In particular $N-P=o(n^2)$. This last assertion also follows from the estimate in class records (1) only at the larger saturation value $b_0$, whereas the pivot argument applies at $\Psi(b_0)$.

Consequently, if there is no subquadratic half-density sequence then for **each** fixed $b\in(0,1/8)$ there must be a strict improvement on (1). Indeed a contrary sequence of record costs approaching (1) would require $b_0=b$ by strict monotonicity of $\Psi$, and would give the forbidden base. The same holds for the covering costs since the descriptions outside the filling index have subquadratic bit length. This is a one-way implication below the endpoint.

## 8. Two different pairings outside the lifted region

In §7 there is extra structure on the complement of the paired sets. For example, on almost all of $X_0=X\setminus X_1$ one has two fixed-point-free involutions $P_X,Q_X$, each defined on a subset missing $o(n)$ vertices, with $P_X x\ne Q_X x$ where both apply. In normalized row distance,
$$
  G_{P_X x}\simeq G_x,\qquad
  F_{P_X x}|_{Y_1}\simeq (1-F_x)|_{Y_1},\qquad
  F_{Q_X x}\simeq F_x,\qquad
  G_{Q_X x}|_{Z_1}\simeq (1-G_x)|_{Z_1}.                          \tag{8}
$$
In this display rows denote zero-one indicators. The same statements hold under permutation of parts.

To see this consider the triples of type $001$ in the order $X,Y,Z$. Use the Pasch obtained by keeping the specified partner of $z$. The other row and column also have type zero, up to $o(n^2)$ exceptions. Indeed the four marginal cell laws have atoms $O(1/n^2)$ on choosing uniformly from these records, since each prescribed pair is a class of size two. For instance from any opposite cell its own symbol specifies the whole pair and the starting row has only the choices in that Pasch. Triples of type with precisely two paired vertices are negligible. Thus the paired rows are in $X_0$ and agree on $G$ up to $o(n)$ by companion pairs (8). Almost every $x\in X_0$ is reached by these records, since by cut each typical $x$ uses $(r/2+o(1))n$ symbols of $Z_1$. These give prospective partners for $P_X$.

We justify uniqueness via a restriction to $Y_1$. On any matching of *distinct* prospective row partners, at all but $o(n^2)$ incidences of the matching pairs and $y\in Y_1$, the two rows cannot both occupy $y$. Otherwise both crosses would be present by their agreement on $G$, up to $o(n^2)$ errors by injectivity. This would give a witness at the first cell. That cell has type $010$ outside $o(n^2)$ errors and its only witness is the Pasch using the two members of the class of $y$. By [companion pairs §6](companion-pairs.md) applied to this family of prescribed column partners, the two rows in that Pasch also agree on $F$. Thus the prospective pair would agree in both shadows. To avoid any scale issue here, use the closure at the **specified paired column** more directly as follows. In that Pasch the two rows are close on $F$ and $G$ and the symbols are close on $H$ by the same prescribed-column propagation. The class construction in §2 may be chosen so that the row pair belongs to the same class in this situation, as justified in the next paragraph. This contradicts that both rows are singletons.

Here are explicit details of this slight enlargement of the scale selection. In (3) also count Pasches with $d_Y\le a$ and $|G_x\triangle G_{x'}|\le an$ but $d_X>t$, with the same bounded degrees at the paired vertices in their respective **one-sided** graphs at $.01$. All single-shadow graphs have $O(n)$ edges by companion pairs §8. The count divided by $n^2$ again goes to zero in the successive limits by the forward propagation at $Y$ and the bounded multiplicity through each of the four roles (use the close column pair and the one-sided row pair). Include all permutations. At stage $j$ choose **two** intermediate radii between the small and large thresholds if needed. First choose a middle radius small enough for these implications at the large one, then choose the small radius for the forward propagation from the small to the middle one. In the latter test use all Pasches with the full designated pair of degree at most $j$ in the $.01$ graph. Their four cell multiplicities are bounded since given any cell there are at most $j$ choices of the other prescribed label, then the Pasch is fixed. The same sequential implication follows from companion pairs §6. Use disjoint intervals from small to large, making all endpoints of **full-distance** pairs in the chosen interval singletons as before. In each application of the implications, roles of unbounded one-sided degree are dropped using bounded cell marginals. Thus the prospective pairs agree on $G$ at the middle scale, and a second incidence at a paired column forces full row distance below the large threshold, giving the required class conclusion. This can be imposed from the start in all of §§1–7.

For clarity, to pass from sampled pairs to an actual matching use the symmetric measure of prospective pairs induced by the $001$ Pasches, in both orders of the rows. Its vertex atoms are $O(1/n)$. If a positive mass had intersection on $Y_1$ of size at least $\xi n$ for fixed $\xi>0$, greedy selection would give a linear matching violating the preceding argument. The restricted degrees into $Y_1$ are $(r/2+o(1))n$ outside $o(n)$ vertices by cut. Thus the rows of almost all sampled pairs are complementary there. Retain the graph of pairs satisfying both this complementarity and $G$ agreement at slowly vanishing errors (retaining also the middle-scale requirement). If a vertex has two different such partners, the partners are close on $G$ and nearly identical on $Y_1$. If there are linearly many such vertices within the graph trimmed at a fixed degree cutoff, we can select linearly many disjoint partner pairs by greedy selection. Their incidence at $Y_1$ has positive density, a contradiction by the same argument. In this application allow twice the middle radius for $G$ agreement, by choosing the middle radius half as large at the outset. To handle the degree cutoff, first discard prospective edges at high-degree endpoints in the *sampled law* at cost $O(1/L)$ for cutoff $L$, by the vertex marginal and the $O(n)$ graph bound. Equivalently, if the mass outside disjoint pairs stays positive, there is a fixed $L$ for which the bounded-degree part still has positive mass outside disjoint pairs. This is the form needed to select the matching. Consequently a graph consisting of disjoint pairs carries all but vanishing mass. Its matching covers all but $o(n)$ vertices by the earlier degree count. This gives $P_X$. The transpose gives $Q_X$. Their disagreement on $Y_1$ follows from the positive size of that set and (8).

This last argument gives two matchings with almost full domains, not a simultaneous choice of exact orbits outside the paired sets.

## 9. The two involutions commute

Continue under equality in §7. Here $r$ is fixed, strictly between zero and $1/2$. On $Y_0$ let $P_Y$ preserve $H$ and $Q_Y$ preserve $F$ as in §8. On $X_0,Y_0$ let $U$ be the projection of the triples of type $001$. In all the following arrays $\simeq$ allows $o(n^2)$ disagreements. The near-full matchings may be extended to involutions by fixing the omitted vertices. Then
$$
          U(x,y)\simeq F(x,y)F(P_X x,y)
                     \simeq F(x,y)F(x,P_Y y).                     \tag{9}
$$
Indeed the $001$ cells are almost all on their prescribed Pasches with the opposite row and column as indicated. Conversely when both rows occupy $y$, their agreement on $G$ gives both crosses except at $o(n^2)$ places in total by injectivity. Thus the first cell belongs to a witness, and type $000$ cells in witnesses have negligible mass. This proves the first equality and the second follows by transposing.

Consequently $U$ is invariant up to $o(n^2)$ errors under all four actions separately. For $Q_X$ use the last expression of (9) and the $F$ agreement from §8. For $Q_Y$ use the first product. In particular
$$
        U(Q_X P_X x,\cdot)\simeq U(Q_X x,\cdot),\qquad
  G(Q_X P_X x,\cdot)|_{Z_1}\simeq G(Q_X x,\cdot)|_{Z_1}.           \tag{10}
$$
The second equality uses (8) twice with complements on $Z_1$. Both comparisons have vanishing relative errors at almost every row.

Keep just the full Pasches of type $001$ respecting the prescribed involutions. This retains all but $o(n^2)$ cells of that type. They partition the retained cells, and the number of witnesses therein **other than these Pasches** is $o(n^2)$, because outside the prescribed charges the total remaining witness incidence budget is $o(n^2)$. The table descends to a partial Latin table on the $P_X$ pairs, $P_Y$ pairs and paired symbol classes, with $o(n^2)$ witnesses by the lifting argument of §6. The orders of its three parts are asymptotic to $(1-r)n/2,(1-r)n/2,rn/2$, respectively. Almost every row in the descended table has degree $(r/4+o(1))n$ by the cut of $G$ on $X_0\times Z_1$ and the retained incidences.

In (10) the two rows therefore project to the same $P_X$ pair except for $o(n)$ inputs. Otherwise for a positive proportion the two projected rows are distinct but have both neighbourhoods within $o(n)$ in the descended table, by (10), discarding rows of excessive losses. The two endpoint maps have bounded multiplicity since they are compositions of permutations and the pairing projection. Each such pair gives $\Omega_r(n)$ angles with two positive crosses by the common domains, common images and injectivity. This contradicts the subquadratic count of the descended table. Since $Q_X P_X x\ne Q_X x$ on the retained domain it follows that
$$
                         Q_X P_X x=P_X Q_X x                       \tag{11}
$$
except at $o(n)$ inputs. The same holds on the other two parts, choosing the indicated two pairings there.

## 10. A four-point description outside the paired sets

Dropping $o(n)$ vertices on each part we have disjoint four-point orbits on the singleton sets. Indeed discard inputs where a required involution is undefined, has a fixed point, the two images are equal or (11) fails, and their inverse images under words of length at most four. The four images by $1,P,Q,PQ$ then give an exact orbit with no repeated points.

On $X_0,Y_0$ the two coordinates on each orbit may be taken to be the bits flipped by $P$ and $Q$. The shadow $F$ ignores the second bit of each orbit by $Q$ agreement. The only possible patterns on the two remaining bits are constant zero, constant one and the two checkerboards, up to $o(n^2)$ exceptional pairs. To verify this consider the two-by-two bit matrix. By (9), if any row has two ones then the column of each of these ones also has two ones. The same applies with rows and columns interchanged. It remains to rule out exactly one one. Here there is an extra use of the paired symbol region.

For $z\in Z_1$ paired with $z'$ and almost every active $x,y$ of type $00$ at that $z$, flips at $z$ and at $z'$ give
$$
 \begin{split}
       F(x,y)&=1-F(M_z^{-1}y,M_z x),\\
       F(P_X x,P_Y y)&=1-F(M_z^{-1}y,M_z x).
 \end{split}
$$
Indeed $M_{z'}(P_X x)=M_z x$ and $M_{z'}^{-1}(P_Y y)=M_z^{-1}y$ by the prescribed $001$ Pasches. The omitted $o(n^2)$ incidences cost $o(n^3)$ triples, and the two flip errors are $o(n^3)$ by the half-regime inputs and bounded multiplicity. For all but $o(n^2)$ inputs $x,y$ the number of $z\in Z_1$ with $G(x,z)H(y,z)=1$ is $(r/4+o(1))n$ by the two cuts, using the ordinary second moment with the restricted label set. Hence $F(P_X x,P_Y y)=F(x,y)$ up to $o(n^2)$ exceptions. This proves the asserted pattern list. Passing to entire orbits is valid since their sizes are fixed.

The constant-one blocks are exactly $U$ in (9) up to the stated errors. True entries of the checkerboards have type $000$. The respective proportions of constant-one, constant-zero and checkerboard blocks, in the $X_0,Y_0$ rectangle, tend to
$$
                     \frac{r}{2(1-r)},\quad
                     \frac{r}{2(1-r)},\quad
                     \frac{1-2r}{1-r}.
$$
Use the type $001$ mass and the half cut on this rectangle. The same description holds cyclically. The bit used by $G$ on an $X_0$ orbit is the other bit from that used by $F$. It follows that for each of the three shadows on singleton sets the signed nonconstant part on each orbit is antisymmetric on its own bit. This statement concerns the shadows. It does not specify a simultaneous choice of Latin entries on the checkerboard blocks.
