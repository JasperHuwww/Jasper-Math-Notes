# The logarithm is sharp for the raw weighted test on all three parts

[PROOF, provisional, 2027-01-01 UTC] This develops the coordinate idea of [pin examples §2](../pin-examples.md). The transitions here are the actual raw rectangle-page laws of the retained table in every orientation. The same examples work simultaneously for both halves of a full Latin table. The distinctions between weighted, supported and unrestricted counts are important.

## 1. Statement

Use the notation of [shared pin §§1–3](shared-pin.md) in any ordering $X,Y,Z$. In particular $B=J^Y/n^4$ and $A=J^X/n^4$ are the two raw transitions, $K=\operatorname{tr} B=\operatorname{tr} A$, $r_Y=\operatorname{tr}B^2$, $I_X$ is the information in the normalized row pair, and $\eta$ is the raw negative four-corner mass. Write $q_B$ for the number of ordered distinct genuine hits with $B(y,t)>0$, and $H_B$ for the corresponding weighted sum divided by $n^2$, including repeats.

For every nonnegative $g(u)=o(\log u)$ as $u\to\infty$ there is a sequence of full Latin tables of orders $n\to\infty$ with two colours, regular of density $1/2$ in each colour. For either colour and every ordering simultaneously,
$$
 \begin{split}
  &\log r_Y\sim\log K\sim\log n,\qquad K=o(n),\qquad
                  I_X\sim\log_2 n,\\
  &H_B=o(1),\qquad
    \eta\big(1+g(n)+g(K)+g(r_Y)+g(2^{I_X})\big)=o(1).
 \end{split}                                                     \tag{1}
$$
In particular no $o(\log)$ replacement works uniformly in the **weighted** information test [shared pin (5)](shared-pin.md), even with $H_B$ in place of its smaller $H_*$. This does not assert $\eta=O(1/\log n)$ along this sequence.

There is also a count version. Put $B'$ equal to $B$ restricted to a set of ordered column pairs losing $o(1)$ mass in the $B/n$ law. We can arrange
$$
      q_B=o(n^3/r'_Y),\qquad r'_Y=\sum_{y,t} B'(y,t)^2 .           \tag{2}
$$
The count still includes the whole support of $B$. The parameter in the denominator has been trimmed. This is a genuine scale for the sufficient test. Indeed if $\eta(1+I_X)=o(1)$ at fixed positive density then [shared pin (5)](shared-pin.md) gives $H_*\gg1$. Trimming costs at most $n^{-1}\sum(B-B')$ by at most $n$ choices of the pivot, and repeats cost at most $K/n$. Cauchy therefore gives $\Omega(n^3/r'_Y)$ ordered distinct hits when $K=o(n)$. We make no assertion of (2) with the untrimmed $r_Y$ or $K$ in this construction.

In fact the unrestricted count here is cubic on all three pivots. These examples do not show sharpness in a branch assuming few unrestricted witnesses or small one-shift costs.

## 2. A local Latin table with a displacement condition

Take the full two-coloured table of [three stars §§1–5](../three-stars.md) at base order $b_0$, relabelled on three copies of $\mathbb Z/b$, where $b=b_0 2^{3b_0-1}$. Write $u=L(a,d)$ for its full entry. Each colour has degree $b/2$ at every vertex, and at every pivot each colour has ordered hit fraction $1/(8b_0)$ including repeats in the full denominator.

Take $H=(\mathbb Z/b)^2$, $h=b^2$. The new local rule on $H$ has three roles $p,B_0,w$. Use
$$
          p=(a,r),\qquad B_0=(d,s),\qquad
          w=(r+s+u,u),\qquad u=L(a,d),
$$
with the colour of the underlying entry. Any pair recovers the third using $L$ and the auxiliary addition. We may permute the names of $B_0$ arbitrarily. For each fixed $B_0$ the map $p\mapsto p+w$ is a permutation of $H$. Indeed the first coordinate of the sum minus the second gives $a+s$, and then the second gives $r+u$. The same property holds with $p,w$ exchanged. At fixed $p+w$ a uniform $p$ therefore gives a uniform $B_0$.

Each colour is balanced at each vertex. Write $\xi$ for the fraction of triples consisting of a pivot and two values on a second axis for which both matched entries and both crosses have one common colour, either colour allowed. This is at most $1/(4b_0)$ on every orientation. The projected pivot and the two values are independent uniform on the three-star alphabets, projection preserves all three pair completions, and repetitions are already included in the inner bound. These facts persist under the indicated relabellings.

## 3. The global table

Let $m$ be odd. Each part is
$$
    \mathbb Z/m\times H^{\mathcal P},\qquad
    \mathcal P=\{X,Y,Z\}\times\mathbb Z/m,\qquad n=m h^{3m}.
$$
The indices of an entry are $i+j+k=0$. In each base cell activate the three positions $(X,i),(Y,j),(Z,k)$. At a position $(U,l)$ on this list apply §2, putting the named part $U$ in role $B_0$ and assigning the other two roles in a fixed order. The permutation of $B_0$ may depend on the position and the cell. At every other position the three values sum to zero in $H$. Take the sum modulo two of the three active colours.

This is a full Latin table because completion is coordinatewise after recovering the third index. Each colour is half-regular even at a fixed base cell, by the balance of a single active coordinate in each pair reading. Work in one of these two partial Latin tables. All subsequent estimates are uniform in that choice.

For a raw page on $U$ there are three key indices $j_1,j_2,j_3$ and the output index is
$$
                        J=j_1-j_2+j_3 .
$$
Read both pages of a pair on the same key. At any coordinate inactive throughout the two rectangles the output vectors coincide by addition. In family $U$ only $j_1,j_2,j_3,J$ can be active. In each other family there are two indices per rectangle, hence at most four altogether. Thus two outputs differ in at most twelve positions, at most four per family. Their first indices coincide.

In the raw law $B/n$ on columns, each output index has mass at most $1/m$ since the starting key is uniform and the two page masses are at most one. Analogous bounds hold on every part. The support at a specified first endpoint has size at most $D=(1+3mh)^{12}$. The pair mass is bounded below by $2^{-8}$ by the rectangle bound, and each vertex marginal is bounded by $1/n$ before normalization. It follows that
$$
         r_Y\ge 2^{-16} n/D,\qquad I_X\ge\log_2(n/256)-\log_2 D .
$$
The first bound is Cauchy on the support. The second uses the conditional support bound and the maximum atom of the normalized marginal. Here $r_Y\le K\le n$ by the contraction bound.

## 4. Independent query, matched query and unrestricted query

For two independent raw pairs of rows and columns the four cells have the same indices $i,j,k$. In the position $(X,i)$ the two column values agree except on mass at most $4/m$, using independence of $i$ and the column pair. Then the contribution to the product of the four signs is one. Apply the same observation to the row values at $(Y,j)$ and at $(Z,-i-j)$, conditioning on the row pair in the latter case. Thus
$$
                           \eta\le12/m.                            \tag{3}
$$
This uses the parity of the three colours.

Consider instead a raw column pair. Except on raw mass at most $3/m$, its index $J$ is different from all three key indices. At $(Y,J)$ the open path through the three key letters is additive. Consequently its initial and terminal values $p,w$ have fixed sum given the key. The fibre of each possible output value in role $B_0$ has size one in this coordinate by §2. For the uncoloured table the two active output values are iid uniform conditional on the key, since the two initial letters are independently uniform. The coloured submeasure is dominated by that law. It follows in particular that
$$
                       K/n\le 3/m+1/h .                           \tag{4}
$$
Indeed $K/n$ is the total probability of equality of the two raw outputs.

For $H_B$ take the two columns with law $B/n$ and an independent uniform physical pivot in $Z$. Use full completions first. The matched rows have the same first index $i=-J-k$. The two columns agree at $(X,i)$ and $(Z,k)$ except on mass at most $8/m$ by the independent uniform pivot index. In the case of agreement both matched and crossed entries have the same local triple at each of these two positions. A common colour therefore requires a local monochromatic hit at $(Y,J)$. The preceding conditional upper bound and the independent uniform pivot value at that position give
$$
                            H_B\le 11/m+\xi .                      \tag{5}
$$
All arguments apply to any ordering. Let $b_0\to\infty$ and at each $b_0$ take $m$ sufficiently large. Since $\log n/m\to3\log h$ for fixed $h$, $g(u)/m$ tends to zero uniformly for $\sqrt n\le u\le n$ by the little-oh hypothesis. The preceding lower bounds eventually put $n,K,r_Y,2^{I_X}$ in that interval. A diagonal choice gives (1).

To count unrestricted hits, use independent uniform columns with different indices $j,j'$ and a uniform common pivot. Conditional on the indices, pivot, and values outside the two positions $(Y,j),(Y,j')$, the two full entry colours involving column $j$ are independent fair bits. At $(Y,j)$ the matched colour is balanced given the pivot value. The row at the other matched entry in this position is uniform independent of the first column by the inactive sum rule. Thus the cross with the first column is fair even given that column. The two remaining colours use $(Y,j')$ in the same way and are independent of this first pair, by independence across positions. A particular colour therefore wins on fraction $1/16$ when the indices differ. The two extra labels have indices $k\pm(j-j')$, different from one another and from $k$ since $m$ is odd. This gives at least $(1-1/m)n^3/16$ ordered successes on seven vertices for each colour and pivot orientation.

## 5. Counting the whole support with a trimmed second moment

We now choose the available permutations of §3. Independently at every base cell and every one of its three active positions, use a uniform permutation of role $B_0$. This does not change any assertion of §§2–4.

An index pattern for two $Y$ pages consists of the three key indices and the starting row index in each of the two rectangles. There are $m^5$ equiprobable patterns in the uncoloured experiment. Given a pattern, the column outputs have index $J$ and agree outside a prescribed set of at most twelve positions. Even including **all** ordered pairs obeying these equalities, the number of ordered genuine hits with an arbitrary pivot is at most
$$
                  n^2 m^4 h^{12}(8/m+\xi).                      \tag{6}
$$
In fact, for each pattern allow all $n/m$ first columns of index $J$ and all $h^{|S|}$ changes on the prescribed position set $S$, including the choice of leaving a value unchanged. The set contains $(Y,J)$. Under the uniform law on this enlarged family the two values at $(Y,J)$ are independent uniform. The two other active positions for a uniform pivot both lie outside $S$ except with probability at most $8/m$. Now apply the local monochromatic test of §4 and sum over patterns. This union bound applies to the whole support, including arbitrarily small weights.

Take $B'$ by retaining exactly those pairs with differences in twelve positions. The following estimates can be achieved simultaneously for each orientation and colour:
$$
 \frac1n\sum(B-B')=O(1/m+1/h),\qquad
                   r'_Y\ll\frac{n}{m^4 h^{12}} .                 \tag{7}
$$
These suffice for (2) by (6). In fact $r'_Y\gg n/(m^4h^{12})$ as well for large orders by Cauchy and the same support count without the pivot and hit test.

To prove (7) work in the uncoloured experiment, which dominates every individual pair probability after colour restrictions. Call a pattern full if all four indices in each family are distinct. Failure has probability $O(1/m)$. Indeed repetitions in $Y$ cost $O(1/m)$ by the linear formula for $J$. Given distinct $Y$ indices each row pair within a rectangle is distinct, as is each label pair. Across the two rectangles the independent starting indices give collision probability $1/m$ per choice. Only full patterns contribute to $B'$.

For a fixed full pattern let $P_{\rm pat}$ be its conditional distribution of the two outputs in the uncoloured experiment with the permutations frozen. The random key vectors and initial row vectors are uniform independent. Its law factors across all $3m$ positions. We claim
$$
      \mathbb E_{\rm perm} \sum_{y,t} P_{\rm pat}(y,t)^2
            \le 2^8 h^{-(3m+12)} .                               \tag{8}
$$

* Outside the twelve positions the two outputs coincide and are uniform, giving squared sum $1/h$.
* At each of the four $Y$ positions there is one active slot per rectangle. Conditional on the three key values at that position, each output is uniform. At a closure this was proved in §4. If the single active slot is a key slot, the remaining three additions express the closing letter as a translate of the sum or negative sum of the two other letters at that active slot. For a fixed key letter in role $B_0$ that sum is uniform by §2, because the initial row is uniform and each preceding step is bijective. Thus the outputs are independent uniform conditionally and the squared sum is $1/h^2$.
* At each of the other eight positions only one rectangle has active slots. Two slots incident with its same row or same label are active there. The second rectangle gives a uniform additive output determined by the key. For the first rectangle, conditional on the key, the common row or label value $v$ is uniform by path bijectivity. The two active slots belong to different cells. Keep the permutation in one fixed and expose the other, taking the latter to be the closure if the closure is active.

  If the closure is inactive, the two active slots have fixed $Y$ letters. Their opposite values are a fixed permutation and a uniform random permutation of $v$. The closing letter is, up to a constant and sign, their difference, by the two remaining additions. Thus at two different $v,v'$ its values agree with probability at most $1/(h-1)$. If the closure is active, its opposite value is determined by the other three slots and is a bijection of $v$ (a fixed active bijection followed by two additive steps). Its new role-$B_0$ value is a uniform permutation of $v$. After one closing value is exposed, equality at $v'$ again requires one particular choice among $h-1$ possibilities by Latin uniqueness. The common value $v$ is always uniform conditional on a fixed table and the key, even if the corresponding path arrived there by a randomized step. These comparisons concern the distribution as $v$ ranges uniformly.

  Consequently the expected squared sum of the conditional first output probabilities is at most $1/h+(1-1/h)/(h-1)=2/h$. Group the keys by the additive second output and use Jensen within each group. Its marginal is uniform, giving at most $2/h^2$ in expectation for the joint squared sum. At these positions the expected probability that the first output equals the additive output is $1/h$ by the same uniform permutation at a single $v$.

The independent permutations are indexed by both cell **and position**, so multiplying proves (8). This also gives expected lost pair mass $O(1/m+1/h)$ by a union bound, using the individual equality probabilities.

For a pair differing on all twelve positions, the difference support specifies the four indices of each family. At most $4^5$ full patterns can contribute, since all five defining indices have to be chosen from their own four-element sets. Cauchy on that bounded list gives
$$
    \mathbb E r'_Y
     \le n^2\,4^5 m^{-10}\sum_{\text{full patterns}}
             \mathbb E\sum_{y,t} P_{\rm pat}(y,t)^2
     \ll n^2 m^{-5} h^{-3m-12}
     =\frac{O(n)}{m^4 h^{12}} .
$$
Choose one realization with both costs bounded by fixed multiples of their estimates on all three parts, by Markov and a finite union. The same choice works on both colours by domination. Equations (6)–(7) establish (2).

## 6. The untrimmed scale and one-shift costs on this example

We can insist that $m/h^3\to\infty$ in the diagonal selection. On these very examples
$$
          r_Y q_B/n^3\longrightarrow\infty,\qquad
          S_0\gg1.                                               \tag{9}
$$
This clarifies two limits of (1)–(2).

For a fixed key there are at most $m h^8$ possible outputs. Indeed the starting row index fixes the entire base rectangle and now only four positions in the $Y$ family and two in each other family can be active. A single raw draw has mean total mass at least $1/16$ by counting rectangles. Cauchy on the support, then in the key, gives
$$
              K/n\ge 1/(256 m h^8),\qquad
              r_Y\ge K^2/n\gg n/(m^2 h^{16}).                     \tag{10}
$$
To lower-bound the support hit count take a raw column pair and a uniform pivot index. At $(Y,J)$ the two letters in role $B_0$ have projections to the original order-$b$ three-star table, with the permutation of the actual base cell taken into account. Given the key and pivot index the two columns are iid with their original subprobabilities. The projected letters agree on mass at least $1/(256 b)$ by Cauchy on these $b$ values and the raw pair mass. Discard pairs outside $B'$ and cases with a difference in the other two active positions, losing $O(1/h+1/m)=o(1/b)$. For every retained pair its column projections agree at the first active position, so both local matches and both local crosses have the same colour there for any pivot value. The other two active positions have actual equality of the column letters, also forcing a common local colour. As the independent pivot values vary, either prescribed total colour occurs with probability $1/2$ by balance. All the surviving column pairs are distinct. Hence $q_B\gg n^3/(b^2r'_Y)$ by Cauchy as in (2). Combining (7),(10) gives $r_Yq_B/n^3\gg m^2/h^5$, proving the first assertion. In particular this obstruction to a stronger **weighted** test cannot be cited as an obstruction to the hit count with the original squared Frobenius parameter.

For the other assertion, the mass on which both physical matched entries have the chosen colour is at least $1/(4\cdot256)$. Given the key, the average surviving column mass over uniform pivots is half its original mass by regularity. Square before averaging to obtain the bound. Exclude nongeneric keys and differences at the two other active positions as in §4. Also exclude equality of the **base indices** in the two projected order-$b$ letters at $(Y,J)$. This costs at most $1/b_0$ on generic keys by domination by the independent uniform law in §4 for each fixed pivot index. When the base indices differ, the two inner crosses have opposite colours by [three stars (5)](../three-stars.md). The other two active positions add the same bits at both crosses. Thus exactly one cross has the chosen colour. Exchanging the columns preserves the sampling law and all restrictions. A specified direction therefore supplies a positive absolute mass for the raw one-shift cost on this part. The argument works in each orientation.

## 7. Checks

[Exact local tests](check_raw_logarithm.py) cover 1,632 Latin inversions, 24,576 pivot choices on the amplified one-base-cell table, 16,640 uniform single-slot tests, 147,456 two-slot trials in 6,144 exact permutation averages on an auxiliary order-four alphabet, 180,983 full and degenerate index patterns, and 10,500 sampled coordinate pairs with prescribed cells. These verify finite steps of the construction. They do not enumerate the full exponentially large tables or certify the asymptotic statements.
