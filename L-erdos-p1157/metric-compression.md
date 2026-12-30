# From one separated metric axis to an exact finite group

[PROOF, provisional hand proof for priority review] This is a relative result for near-half partial Latin tables. It works in any group with a bi-invariant metric. It uses no local compactness, finite-dimensional approximation, or ambient covering hypothesis. The scale gap below is related to [rounded directions §1](rounded-directions.md), but here we round a whole group on almost all vertices. The three shadow cuts enter at the smoothing step.

## 1. Statement

Let $E$ be a partial Latin table on three sets of order $n$, with all three shadows differing from $1/2$ by $o(1)$ in cut norm. Use group-valued maps $a_x,b_y,c_z$ and a bi-invariant metric. Suppose $c$ is one-separated and
$$
                 \operatorname{dist}(a_x b_y,c_z)\le\epsilon_n,
                 \qquad\epsilon_n\to0,                            \tag{1}
$$
on the cells, outside $o(n^2)$ exceptions. Then after discarding $o(n)$ vertices per part and $o(n^2)$ cells, there is an **exact** representation $\alpha_x\beta_y=\gamma_z$ in a finite group of order $O(n)$ with $\gamma$ injective. Any one separated axis suffices by inversions and cyclic relabelling. The same proof works with absolute errors smaller than a sufficiently small fixed constant. We give the sequential version, which alone suffices for the uniform consequence in §6.

Discard the errors and trim until all degrees are $n/2+o(n)$ uniformly, as in [row images §1](row-images.md). Any ball of radius $1/5$ contains the labels of at most two physical vertices of any one part. Indeed for two row labels in this ball a common column would imply the two distinct symbols there are within $2/5+2\epsilon_n<1$. Three such rows cannot have pairwise disjoint column sets. The column argument is identical. Below write $\epsilon=\max(\epsilon_n,1/n)$.

## 2. A covering bound for every fixed length

Give words endpoints among $0,1,2$. The positive letters $a,b,c$ run from $0$ to $1$, from $1$ to $2$, and from $0$ to $2$, respectively. Their inverses run backwards. A word must be composable from left to right. We evaluate it by multiplication in the metric group. Regard letters as indexed by physical vertices even when their values coincide.

For each of the finitely many path types of length two, all products have a cover by at most $100n$ balls of radius $8\epsilon$. For two different endpoint types, consider $a_x b_y$. There are at least $n^2/100$ three-edge walks from $x$ to $y$ in the row-column shadow, since their number is the edge count between the two neighbourhoods. Every walk writes the product to $3\epsilon$ as $c_1c_2^{-1}c_3$ by using its symbols. The sequence of physical symbols determines the walk given the initial vertex. Thus a $>8\epsilon$ separated list of products has disjoint lists of at least $n^2/100$ such records from at most $n^3$. For two identical endpoints, for example $b_y b_{y'}^{-1}$, use length-four walks in the column-symbol shadow and record the four physical rows, giving products $a_1^{-1}a_2a_3^{-1}a_4$ to $4\epsilon$. There are at least $n^3/100$ walks. Indeed for each of the two symbol neighbourhoods almost every column has degree $(1/2+o(1))$ times its size into that set, uniformly in the choice of the set in this assertion about the number of exceptions. This follows by testing the cut on deviations of either sign. Sum the product of those two degrees over the intermediate column. This proves the claimed bound by the same separation argument. All other cases follow by reordering the three axes of (1). Inverting a path preserves its error.

For each fixed $j$, the products along each type of length $j$ have a cover of size $O_j(n)$ at radius $20j\epsilon$. To see this for $j\ge2$, replace each letter independently by the other two sides of an incident cell, giving at least $(n/3)^j$ choices. Record the first and last expanded letters by physical index. Between them record the $j-1$ successive pairs straddling the old letter boundaries by the length-two cover centres. A record determines the product to within $j\epsilon+8(j-1)\epsilon$. Given the old word there are at most $2^{j-1}$ choices per record. Namely, the first expanded letter fixes the first cell. With its other letter known, the first centre places the next expanded letter in a ball of radius $8\epsilon$, and there are at most two choices. Continue in order. Since there are $O_j(n^{j+1})$ records, maximal separation proves the bound. The unexpanded one-letter case is immediate.

## 3. Exact equality on all required short words

Fix $J=100000$. For all sufficiently large $n$ there is $r=o(1)$, with $r\ge20\epsilon$, such that the distance of **every** loop of length at most $2J$ from the identity is either $\le r$ or $>100r$.

For a fixed starting type, a list of loops of distance at most $1/10$ from the identity, separated from one another by more than $100(2J+1)\epsilon$, has bounded length. Append to every loop each of at least $(n-o(n))/2$ mutually $>1/3$ separated letters of a single outgoing type. Select a letter greedily and remove all letters within distance $1/3$ of it. There are at most two such letters, by disjointness of column or row supports as in §1. Products at distinct appended letters are separated by at least $1/3-2/10$, and products at the same letter keep their separation. Section 2 at lengths up to $2J+1$ bounds the original list independently of $n$. Therefore only boundedly many radii in a geometric list with ratio $1000$, starting at $1000(2J+1)\epsilon$ and ending below $\sqrt{\epsilon}$, can have a loop in $(r,100r]$ for any of the three starting types. This proves the assertion. Equivalently one could choose a sufficiently long fixed geometric list and take the initial error sufficiently small.

For words of the same endpoints and lengths at most $J$, identify two if their distance is at most $r$. This is an equivalence by the gap applied to their quotient. Concatenation is well-defined whenever the words and displayed products stay in the length range. Changing each of two factors costs at most $2r$, hence they give equivalent products. We will apply computations to actual representative words, including short inverses, and use only bounded concatenations. In this notation the cells satisfy (1) with equality of classes. The sets of classes of two-letter types $bb^{-1}$ and $cb^{-1}$ each have at most $100n$ elements by §2. Distinct physical symbols remain distinct classes.

## 4. A smoothed distribution

Let $P,Q,R$ be the laws of letters $a,b,c$ under uniform physical vertices in their respective parts. Use independent concatenation for products and inversion for $^*$. Put $V=QQ^*$. These are probabilities on classes of words with the appropriate endpoints. We claim in ordinary sum norm
$$
                      \|P^*P V-V\|_1=o(1).                       \tag{2}
$$
First, $\|PV-RQ^*\|_1=o(1)$. For any test $|f|\le1$ the input to the row-column cut on independent $x,y$ is
$$
  \mathbb E_{y'} f(a_x b_y b_{y'}^{-1})
           =\sum_{u} f(a_x u)\Pr_{y'}(b_y b_{y'}^{-1}=u).
$$
There are at most $100n$ terms and the second factors are bounded by $2/(n-o(n))$ since the ball containing the candidates for $b_{y'}$ has radius $r$. Thus insertion of the shadow in place of its density costs $o(1)$ uniformly in $f$. On cells use $a_x b_y=c_z$ and replace the degree weights by the uniform mean. This gives the first comparison. For $\|P^*R Q^*-V\|_1=o(1)$ instead use
$$
  \mathbb E_{y'} f(a_x^{-1} c_z b_{y'}^{-1})
            =\sum_{u} f(a_x^{-1}u)\Pr_{y'}(c_z b_{y'}^{-1}=u).
$$
Use the row-symbol cut, the $cb^{-1}$ bound, and $a_x^{-1}c_z=b_y$ on cells. Multiplying the first comparison by $P^*$ is contractive in sum norm. This proves (2). The comparison before smoothing by $Q^*$ is not needed.

Write $\|v\|_{(2)}^2=n\sum_u |v(u)|^2$. Left multiplication by a fixed word preserves this norm on short words by bi-invariance and cancellation. The atoms of $V$ are at most $2/(n-o(n))$, as above. Consequently
$$
  \mathbb E_x\|a_x V-PV\|_{(2)}^2
       =\|V\|_{(2)}^2-\|PV\|_{(2)}^2
       =\langle V,V-P^*P V\rangle_{(2)}=o(1).                     \tag{3}
$$
Here $a_xV$ denotes translation of the law. For the second equality, $a_x u=a_{x'}v$ as classes is exactly $u=a_x^{-1}a_{x'}v$ by bi-invariance. Discard $o(n)$ rows so the norms on the left are uniformly small. Each law $a_x V$ has support of size at most $100n$, so by Cauchy the difference of any two such laws is $o(1)$ in sum norm. Fix a retained $a_0$ and put
$$
          D=\{1\}\cup\{a_0^{-1}a_x,a_x^{-1}a_0 : x\text{ retained}\}.
$$
Every member of $D$ preserves $V$ up to $o(1)$ in sum norm, uniformly.

## 5. Rounding the generated group

For $1\le j\le4096$ all elements of $D^j$ still preserve $V$ up to $o(1)$ in sum norm by telescoping. Thus each maps at least $1-o(1)$ of $V$ back into its support. A fixed input from the support and a fixed output determine at most one class of the multiplying word by right cancellation. Summing over the inputs with their $V$ weights gives
$$
                  |D^j|\le 200 n,\qquad |D|\ge (n-o(n))/2.
$$
This counts classes. All comparisons have used words of length at most $8194$.

We have $D^{4095}=D^{4096}$. Otherwise take a length-$4096$ shortest product, in letters from $D$, for a new class. About its prefix products of lengths $0,3,\ldots,4095$ take the sets $wD$ about the successive chosen prefixes $w$. These sets are disjoint, since a coincidence replaces a segment of length at least three by one of length at most two, using the symmetry of $D$. This would contradict the upper bound. Replacing a prefix by a shorter representative is legitimate also in a product of length $8192$ in $D$, by bi-invariance. It follows that $D^{4095}$ is closed under products of its representatives up to equality of classes. Use this multiplication and call the resulting finite group $\Gamma$. Associativity follows by comparing either bracketing to the original triple product of length at most $3\cdot4095$ in $D$. Equivalently, two errors of size at most $r$ still imply equality of classes by §3. The identity and inverses come from actual words. The fixed length cutoff covers all these comparisons including the use of quotients in §3.

After the row deletion every surviving column and symbol still has degree $n/2+o(n)$. Fix a column label $b_0$. Define
$$
     \alpha_x=[a_0^{-1}a_x],\qquad \beta_y=[b_y b_0^{-1}],\qquad
                   \gamma_z=[a_0^{-1}c_z b_0^{-1}].
$$
These all belong to $\Gamma$. For $\beta_y$ use a length-four walk between the two columns in the column-symbol shadow with retained rows, giving two successive differences $a_i^{-1}a_j$ by §2. For $\gamma_z$ use any retained incidence and the equality in (1). Thus $\alpha_x\beta_y=\gamma_z$ on all remaining cells, and $\gamma$ is injective by the separated symbol labels. This proves §1.

## 6. Consequence for BES

By [missing pivots §1](missing-pivots.md) there is an absolute $c>0$ such that a partial Latin table with at least $(1/2-c)n^2$ cells has at least $cn^3$ four-sets on at most seven points if, outside at most $cn^2$ errors, it obeys (1) with tolerance $c$ and one axis with separation at least one. Indeed otherwise take the contrary sequence as $c\downarrow0$, apply the three shadow cuts from [half cap](half-cap.md), round as above, and use that result. The implication applies, for example, to normalized Hamming distance on permutations if one list has a fixed positive lower separation (rescale the metric). It requires no lower bound on the separation of the other two lists.

The argument needs the chart on **almost the whole** near-half table. A metric embedding only on a subtable of unspecified positive density is insufficient here. Thus the usual positive-octahedron-density extraction with losses does not supply the missing assumption for general BES.

## 7. A shorter stabilization and the order constant

Here is a sharpening of §5 which also recovers the order bound without first obtaining an exact group. With the notation of §4,
$$
               \langle P^*P,V\rangle_{(2)}=\|PQ\|_{(2)}^2
                      =\langle R,PQ\rangle_{(2)}+o(1)
                      \ge 1/2-o(1).                              \tag{4}
$$
The first identity is the collision probability of two products multiplied by $n$, reading $ab=a'b'$ as $a^{-1}a'=b(b')^{-1}$. To insert the row-column shadow in the average of $n(PQ)(a_x b_y)$ write this kernel as
$$
      n\sum_u \Pr_{x'}(a_x^{-1}a_{x'}=u)\,
                 \Pr_{y'}(b_y b_{y'}^{-1}=u).
$$
There are at most $100n$ relevant classes, and each factor is at most $2/(n-o(n))$. Hence the cut error after summation is $o(1)$. Now use $a_x b_y=c_z$ on cells and the symbol degrees, obtaining the second equality. Each product on a cell belongs to the symbol list, which carries the uniform law $R$ on $n-o(n)$ distinct classes. This proves the last inequality.

For $g\in D^j$ with $j$ bounded, $\langle P^*P,gV\rangle_{(2)}$ has the same lower bound up to $o(1)$ by the sum norm estimate and the atom cap for $P^*P$. Summing over the distinct classes of $g$ costs at most $n$, since any two words $u,v$ in the two supports solve $u=gv$ for at most one class of $g$. Thus $|D^j|\le(2+o(1))n$. Already a geodesic of length $13$ would give five disjoint sets of size at least $(1/2-o(1))n$. In particular $D^{12}=D^{13}$, and one can replace $J=100000$ by $J=100$ throughout the proof using this version. All the compared non-loop words now have length at most $72$, including a triple of rounded representatives. This argument uses cancellation only inside the length range.

## 8. Many disjoint witnesses on any specified axis

In the free group on the physical vertices use one relator $x y z^{-1}$ for each actual cell. For an integer $B$, a witness on a prescribed axis is a product of at most $B$ conjugates of relators and their inverses equal to $v (v')^{-1}$ for distinct generators on that axis. Its cell support consists only of the distinct cells supplying these factors. There are absolute constants $B,\delta>0$ such that if
$$
            |E|\ge(1/2-\delta)n^2,\qquad N\le\delta n^3
$$
and $n$ is sufficiently large, there are at least $\delta n^2$ witnesses on **each** of the three axes, all with mutually disjoint cell supports even across axes. Their supports have at most $B$ cells each.

Indeed use the truncated conjugate length metric of [local discretization §8](local-discretization.md). Explicitly the norm of a word is the least number of factors as above, divided by $B$ and truncated at one, with value one if no expression exists. It is zero at the identity only. Concatenation, inversion and conjugation give a bi-invariant metric. Without a witness on the chosen axis the corresponding generators are one-separated, whereas every cell has error at most $1/B$. Choose $B$ with $1/B\le c$ from §6 and choose $\delta$ so that $\delta(1+3B)<c$. Greedily choose $\lceil\delta n^2\rceil$ witnesses for each axis in turn, deleting their supports. Until the last choice the density is still above $1/2-c$ for large $n$, and the count has not increased. Failure at any step contradicts §6. Both distinguished vertices must occur in the cell support by exponent sums. Retraction onto the support vertices removes any other generators from conjugating words. In particular at least $2\delta n$ distinct vertices on each prescribed axis occur as endpoints, since any given vertex is incident to at most $n$ cells. One can also choose a subfamily of $\Omega(n)$ witnesses per axis with disjoint vertex supports by greedy deletion, reducing the constant for all three choices together.

This is stronger in this regime than obtaining bounded relations on some axis under a quadratic count bound. A bounded relation need not be a four-set on seven vertices. For instance two rectangles with three entries agreeing and the fourth different already give such a relation using at most eight cells. No contradiction to the unrestricted subcubic hypothesis is claimed.

## 9. Checks

[DATA] [Finite checker](code/check_codex_metric_compression.py) perturbs labels in products with an integer coordinate, including both input multiplicities. On 150 boards it checked 2,698 three-edge walks and 2,699 four-edge walks over the six orders of roles, both factorizations on 55,200 samples, the collision identity on 27,600 samples, 15,000 rounded triples and the translated equations at 14,471 cells. The checks concern finite identities. They do not prove existence of the scale gap, the limiting cut estimates or any of the earlier spectral inputs.
