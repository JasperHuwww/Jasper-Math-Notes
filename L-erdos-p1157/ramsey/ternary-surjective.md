# Surjective ternary predictors, including singleton colours

[Local proof modulo the two-hit limit argument and multidimensional density Hales–Jewett. Provisional, priority independent review.]

## 1. Statement

In every full Latin lift of the binary projective Steiner triple system on $M=2^k-1$ base points with fibres of size $b$, colour the blocks above lines with three colours. Partition each fibre into states with **no** bound on their number. Each actual point has a shared ternary reading on each incident line. Suppose an ordered pair of distinct fibres and pair of states determines a $3\times3$ table predicting the block colour from the two readings on their joining line. Assume each table uses **all three colours**, allowing singleton entries.

Let $e$ be the mean prediction error on uniform ordered distinct base points and independent actual inputs. Let $\overline\Delta$ be the mean total variation of the pair-reading law from uniform on nine outcomes, averaged within states over two uniform distinct incident lines, with the original state weights. Let $s$ be the probability that a uniform actual transversal and an independent uniform actual centre over a uniform external base point give a monochromatic sail. For all sufficiently large $k$,
$$
                       s+e+\overline\Delta\ge \eta>0                    \tag{1}
$$
for an absolute $\eta$. Thus vanishing errors imply $\Omega(M^3b^3)$ monochromatic sails. This is the count of distinct unordered four-block sets, with the normalization in [ternary repetitions §1](ternary-repetitions.md). A vanishing mass of nonsurjective tables in the actual pair law can also be tolerated by changing those tables. The assertion strengthens [ternary prices](ternary-prices.md). It does not settle arbitrary tables with missing colours.

## 2. Local constraints

Assume a sequence contradicts (1). Use the claim in [ternary pair kernels §§1–5](ternary-pair-kernels.md). The variables $h,i,j,k$ below refer to the limit space $(X,\mu)$, with the last three under the symmetric measure $\nu_c$ when specified. For each colour let $m(h,i)$ denote the mean count of its entries, $n(h,i)$ the mean number of occupied columns, and $r(h,i)$ the mean number of repeated columns. Here repeated means containing this colour at least twice. These are averages in a possibly mixed distribution on tables with reversed pairs transposed. For every colour we have
$$
      1\le m(h,i)=m(i,h)\le7,\qquad 1\le n(h,i)\le3,\qquad
      \sum_c m_c(h,i)=9 .
$$
Call $c$ inactive at $h$ if $\int r_c(h,i)\,d\mu(i)=0$ and write $I_c(h)$ for this indicator. Statements about vertices and pairs below are up to null sets. The three key inputs from the limit argument are
$$
\begin{split}
 (\nu_c)_{ij}&=(m_c(i,j)/9)\mu^2,\\
 r_c(h,i)>0&\ \Longrightarrow\ n_c(h,j)+n_c(h,k)\le3
                  \qquad(\mu\times\nu_c\text{-a.e.}),\\
 \sum_c I_c(h)&<3 .
\end{split}                                                            \tag{2}
$$

At every active colour of $h$ we have
$$
                          n_c(h,j)\le 2\quad\text{for a.e. }j.          \tag{3}
$$
Otherwise a positive mass of pairs $i,j$ has $r_c(h,i)>0$ and $n_c(h,j)>2$, impossible in (2) since $n_c(h,k)\ge1$ and the pair projection dominates $\mu^2/9$. If two colours are inactive at $h$, then almost surely in its tables those colours occur at most once in each column. Every column therefore contains the remaining colour. Its $n$ would be three, forcing it to be inactive too, contrary to (2). Thus
$$
                            \sum_c I_c(h)\le1 .                        \tag{4}
$$
Also, integrating (2) over the other hits and using their symmetry gives
$$
       r_c(h,i)>0\quad\Longrightarrow\quad
           \int m_c(i,j)(2n_c(h,j)-3)\,d\mu(j)\le0
                            \qquad(\mu^2\text{-a.e.}).                 \tag{5}
$$
One may obtain this without any pointwise disintegration by integrating against nonnegative tests of $h,i$ supported on $r_c(h,i)>0$.

## 3. Two occupied columns and the reciprocal weights

Fix a colour and suppress $c$. For almost every pair $h,i$ with $h$ active and $n(h,i)=2$, we have
$$
        \int m(i,j)\frac{m(h,j)-2-I(j)}{m(h,j)}\,d\mu(j)\le0.           \tag{6}
$$
To prove it, on triples under $\nu_c$ write $n_j=n(h,j)$ and likewise $r_j,m_j$. We may impose (3) at both $j,k$ using the pair projections. Set $f_j=(m_j-2-I(j))/m_j$. We claim $f_j+f_k\le0$ on $n(h,i)=2$ for active $h$.

* If both $r_j,r_k$ vanish then $m_j=n_j\le2$ and likewise at $k$, since a table without repetitions contributes one entry per occupied column.
* If $r_j>0$ but $r_k=0$, (2) at $j$ forces $n_k=1$, hence $m_k=1$. Then $f_k\le-1$ and $f_j<1$. The reverse case is identical.
* If both are positive, (2) forces $n_j=n_k=1$. Since one is the minimum occupied column count, each table in the distribution uses exactly one column for that colour. Hence $m(h,j)=n(j,h)$, the occupied row count after reversal. This is at most $2+I(j)$ by (3), and likewise at $k$.

Multiply by any nonnegative test of $h,i$ on this set and integrate. The two pair projections give equal contributions, proving (6). In particular if
$\int|m(i,j)-m(h,j)|\,d\mu(j)<\epsilon$, then
$$
                  \int m(h,j)\,d\mu(j)
                           \le 2+\int I(j)\,d\mu(j)+2\epsilon,         \tag{7}
$$
because $|f_j|\le2$. The comparison here uses actual nearby rows in the limit space. No values on a measure-zero diagonal are required.

## 4. Two elementary facts about individual tables

First, if a colour $c$ has no repetition in either orientation, its mask is a nonempty partial permutation. Write $a,b$ for the remaining colours. The total number of occupied rows and columns for $a,b$ together is at least eight. Here is a direct proof. Every row and column contains at least one of $a,b$, giving six. If no row contains both, the rows are each of a single type after omitting $c$. There are both types and each row has at most one $c$. A row of each type overlaps in at least one column, and the unique row of the less frequent type has at least two non-$c$ entries. Each of these columns has the majority type as well, since the two majority rows cannot both use $c$ in a column. Thus at least two columns contain both. Similarly if no column contains both. The remaining case has at least one row and one column with both.

Consequently, whenever $r_c(h,i)=r_c(i,h)=0$ and the other two colours are active at **both** ends,
$$
          n_a(h,i)=n_b(h,i)=n_a(i,h)=n_b(i,h)=2.                       \tag{8}
$$
Indeed the lower bound eight passes to means, and (3) bounds each term by two.

Second, for each colour separately,
$$
                   3m_c(h,i)+7\le5(n_c(h,i)+n_c(i,h)).                \tag{9}
$$
For an individual table the possible minimum sums of row and column counts for multiplicities $1,2,3,4,5,6,7$ are $2,3,4,4,5,5,6$ by the enclosing rectangle. They give the inequality, which is linear under mixing. In particular with both ends active the count is at most $13/3$.

## 5. Selecting close rows and excluding an inactive colour

For any $\epsilon>0$ partition a conull set into countably many measurable cells in each of which
$$
                 \|m_c(i,\cdot)-m_c(h,\cdot)\|_1<\epsilon
                              \quad\text{for all three colours}.       \tag{10}
$$
This follows by separability of $L^1$ on the countably generated space, using simple functions on the cylinder algebra and measurable distances. Any positive-measure subset therefore supplies pairs of positive measure satisfying (10), with all previous almost-everywhere properties.

If colour $c$ is inactive on a positive set, take both vertices there using (10). By (4), $a,b$ are active at both. Thus (8) applies. For $a,b$ use (7), while for $c$ the mean count along the row is at most three by inactivity. Summing and using (4) gives
$$
              9\le 3+4+\int(I_a+I_b)\,d\mu+4\epsilon
                 \le 8+4\epsilon .
$$
This is impossible for $\epsilon<1/4$. Thus every colour is active almost everywhere.

## 6. The final row comparison

Put
$$
               Q_c(h)=\int m_c(h,j)(2n_c(h,j)-3)\,d\mu(j).
$$
If $Q_c>0$ on a positive set, it exceeds some fixed $\lambda>0$ on a positive subset. Choose pairs there as in (10), with $3\epsilon<\lambda$ and $\epsilon<1/6$. Then (5) forces $r_c(h,i)=r_c(i,h)=0$ since $|2n-3|\le3$. Now (8) applies again. Use (7) for $a,b$ with no inactive vertices, and the bound $13/3$ from (9) for $c$ along the whole row. This gives
$$
                       9\le4+4\epsilon+13/3<9 ,
$$
a contradiction. Hence all three $Q_c$ are nonpositive almost everywhere.

But symmetry of $m$ and (9) give
$$
 \sum_c\int Q_c\,d\mu
   = \int\sum_c m_c(h,i)\big(n_c(h,i)+n_c(i,h)-3\big)\,d\mu^2
   \ \ge\ \frac{3\cdot27-8\cdot9}{5}=\frac95 .
$$
Here $\sum m_c^2\ge27$ since the three counts sum to nine. This contradiction proves (1).

The earlier per-table integer certificate is not needed. Besides the limit passage the sensitive steps are using (3) in the reverse orientation when $n_j=1$, and the equality in (8) using both directed bounds. All row choices in §§5–6 occur on positive pair mass before discarding null sets.


## 7. Checks

The [checker](check_ternary_surjective.py) passed all 18,150 surjective tables, including the 14,778 instances of a distinguished partial permutation colour, 301 reciprocal comparisons on a finite sample of mixed laws, 684 covariance neighbourhoods and 4,096 weighted cut tests. The proof of (6) treats all mixtures directly. The checker does not certify the limiting argument.

