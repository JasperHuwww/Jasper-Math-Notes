# Some prediction tables may omit a colour everywhere

[Local proof modulo the limit argument and multidimensional density Hales–Jewett, provisional, priority independent review]

## 1. Statements

Keep the binary projective Latin lift, three-colour prediction, shared ternary readings, arbitrary states and errors of [ternary surjective §1](ternary-surjective.md). Here a table is allowed to omit a colour, including on **every pair**. In the following statements orient the tables consistently by transposition. Let
$$
     D(T)=\sum_c (n_c(T)+n_c(T^\top))
$$
be the total number of occupied rows and columns over the three colours. A repeated row or column for $c$ means one containing at least two copies of $c$.

In both criteria every table uses at least two colours. In a table using exactly two, require that neither colour is a partial permutation. Each must have a repeated row **or** a repeated column. Tables using all three have no such requirement.

**First criterion.** Fix two of the three named colours. For each of these two colours, whenever it occurs in a table, it has both a repeated row and a repeated column. Suppose also the mean of $D(T)$ on ordered state pairs is at least $48/5+\epsilon$ for fixed $\epsilon>0$. Then
$$
                         s+e+\overline\Delta\gg_\epsilon1.             \tag{1}
$$
In particular the conclusion holds for arbitrary tables of profile $(0,4,5)$, with the missing colour changing arbitrarily. More generally one may mix tables of that type with any tables meeting the indicated conditions and $D(T)\ge10$. This includes every table for which **all** present colours have repetitions on both axes, provided at least two colours occur. Indeed each such colour occupies at least three cells. With three entries it consists of three corners, so three present colours give $D=12$. With two colours the $(0,3,6)$ case has a three-corner mask and its complement, hence $D=10$. For $(0,4,5)$ the two masks occupy at least four and five axes respectively. If the four-cell one uses just four, it is a full two-by-two rectangle and the complement uses six, giving at least ten in either case.

**Second criterion.** Instead of the two repetition conditions, assume for each colour that its mean column count is at least $1+\gamma$ asymptotically on every rectangle of positive limiting side masses, for some fixed $\gamma>0$. More precisely
$$
 \inf_{U,V}\int_{U\times V}\big(n_{c,N}-1-\gamma\big)\,d\mu_N^2
                                    \ge-o(1)                             \tag{2}
$$
on the finite vertex spaces of [ternary pair kernels](ternary-pair-kernels.md). Assume again at least two colours per table and mean $D(T)\ge48/5+\epsilon$. Then $\liminf(s+e+\overline\Delta)>0$ with a bound depending only on $\epsilon,\gamma$. This version allows arbitrary repetitions and arbitrary choices of the missing colour subject to the averaged tests. In both criteria a vanishing mass of exceptional tables in the individual conditions is harmless.

## 2. A common positive row statistic

Assume a sequence violating the claimed conclusion. Use §§1–4 of [ternary pair kernels](ternary-pair-kernels.md). These steps use no surjectivity, so the pair density is $m_c(i,j)/9$, possibly zero, and
$$
       r_c(h,i)>0\quad\Longrightarrow\quad n_c(h,j)+n_c(h,k)\le 3        \tag{3}
$$
holds under the independent centre and the actual limiting coloured triple measure. We do not use §5 of that note. In particular we do not infer equivalence of the pair and product laws where the density may vanish.

Set $d_c(h,i)=n_c(h,i)+n_c(i,h)$. We have pointwise for the mixed table
$$
      d_c/2\le m_c\le 4d_c/3.
$$
The lower bound counts rows and columns separately. For the upper bound use the minimum enclosing row and column sums $2,3,4,4,5,5,6,6$ at counts one through eight. The count nine is excluded. Thus
$$
                      (m_c-5/2)(d_c-3)\ge-1/2.                        \tag{4}
$$
For $d_c\le3$ substitute $4d_c/3$ for $m_c$ and minimize the quadratic (minimum $-27/64$). For $d_c\ge3$ substitute $d_c/2$ (minimum $-1/2$).

By symmetry in the pair law the row statistics $Q_c(h)=\int m_c(h,i)(2n_c(h,i)-3)\,d\mu(i)$ satisfy
$$
     \sum_c\int Q_c\,d\mu=\int\sum_c m_c(d_c-3)\,d\mu^2
             \ \ge\ \frac52(\mathbb E D-9)-\frac32\ge5\epsilon/2.
$$
Here the mean total $D$ is linear in the table distribution. Thus some colour $c$ has $Q_c>\lambda>0$ on a positive set. As in [ternary surjective §§5–6](ternary-surjective.md), restrict to a positive subset $J$ with pairwise $L^1$ distances of the $m_c$ rows less than $\lambda/4$. By (3) and symmetry,
$$
        r_c(h,i)>0\quad\Longrightarrow\quad
                    \int m_c(i,j)(2n_c(h,j)-3)\,d\mu(j)\le0 .
$$
This implication follows by testing (3) against the indicator of the contrary set of $h,i$ and using the two pair projections, even if some $m_c$ vanish. Hence for almost all pairs in $J^2$ we have $r_c(h,i)=r_c(i,h)=0$. These masks are partial permutations, possibly empty.

The elementary partial permutation observation from ternary surjective §4 applies on $J^2$. If $c$ is absent, the other two colours both occur and every row and column contains at least one of them. The identical argument gives at least eight occupied rows and columns in total for the other two colours. If $c$ is present, the hypothesis on two-colour tables ensures both other colours occur. Thus for $a,b$ the colours other than $c$, in either case
$$
              n_a(h,i)+n_a(i,h)+n_b(h,i)+n_b(i,h)\ge8.                \tag{5}
$$
This is where excluding a partial permutation in a two-colour table matters. A single cell and its eight-cell complement would give just six in the corresponding test.

## 3. First criterion

For either of the two named colours, writing $m,n,r$ for its means, we have $m>0$ if and only if $r>0$ in either orientation, since every occurrence has a repeated row and column. The following implication is useful on pairs with $n(h,i)\ge2$:
$$
              \int_{\{j:n(h,j)>1\}}m(h,j)\,d\mu(j)
                         \le 2\|m(i,\cdot)-m(h,\cdot)\|_1 .           \tag{6}
$$
Indeed, on a coloured triple with $n(h,j)>1$, (3) at $k$ forces $r(h,k)=0$, hence $m(h,k)=0$. Integrate against tests of $h,i$ and use the two pair laws to get
$$
        \int_{\{j:n(h,j)>1\}}m(i,j)\,d\mu(j)
               \le\int_{\{k:m(h,k)=0\}}m(i,k)\,d\mu(k).
$$
Both replacements by the row of $h$ cost at most the right hand norm of (6).

Consequently within some positive subset $J'\subseteq J$, each of the two named colours has $n(h,i)<2$ almost everywhere on $(J')^2$. To check the simultaneous choice, for each named colour take the left side of (6) at $h$. On a positive subset of $J$ each of the two quantities is either zero or at least some fixed $\tau>0$, by a countable union. Where it is zero, $n(h,i)\le1$ for almost every $i$ because $m\ge n$. Partition further to ensure both row distances are below $\tau/3$ by separability. This proves the assertion.

If $c$ is one of the named colours, it is absent on almost every table within $J'$. The other named colour must occur there and occupies at least two columns by its repeated-row condition. This contradicts the preceding paragraph. If $c$ is the third colour, then (5) contradicts the strict bounds for both named colours. This proves the first criterion.

## 4. Second criterion

Equation (2) in §1 implies $n_c(h,i)\ge1+\gamma$ almost everywhere for each colour. Indeed pass to the limit on rectangles of two finite-level parts, then take the limit of their conditional means. Thus $m_c\ge1+\gamma$ as well. A colour active at $h$, meaning $\int r_c(h,i)\,d\mu(i)>0$, has $n_c(h,j)\le2-\gamma$ for almost every $j$ by (3) and the strictly positive pair density.

A vertex with two inactive colours must have all three inactive as in ternary surjective §2. We show in §5 below that these vertices have measure zero. If any one colour is inactive on a positive set, within that set the other two colours are active almost everywhere. The partial permutation inequality (5) for the inactive colour contradicts the cap $2-\gamma$ on the other four terms. Thus every colour is active almost everywhere. Now (5) on $J^2$ gives the same contradiction and proves the second criterion.

## 5. Excluding vertices with all colours inactive, without surjectivity

This observation applies even if some individual tables are constant. It strengthens [ternary pair kernels §5](ternary-pair-kernels.md). Assume a positive mass of limiting vertices have no repetitions in any colour. As there obtain sets $K_N$ of mass bounded below with total mean repetitions on $K_N\times X_N$ vanishing. Hence a table from a vertex of $K_N$ has every colour once in each column off vanishing pair mass. On $K_N^2$ each colour mask is a permutation off vanishing mass.

Sample the external centre vertex $h$, a transversal base line and an ordering of its hits. Choose a sequence of these samples with $h\in K_N$, good centre laws, negligible errors and vanishing predicted success on true transversal colours. At all three hits the column property holds for the table from $h$ except for vanishing mass of hit states. Require in addition that a positive mass of the state pairs at the first two hits lie in $K_N^2$ and have the permutation property on all three pairs with $h$. This is possible since the three base points of $h$ and the first two hits are distributed as independent base points up to $O(1/M)$ in total variation, and the three states before testing the colour are independent conditional on these base points. The other requirements hold off vanishing sample mass by averaging. Include vanishing state-averaged reading pair errors at the hits when needed.

Fix one colour. The three required centre letters have a limiting sublaw $W$ on that true transversal colour, using dummy letters off the column property. This law is disjoint from the limiting centre law $P$ by the choice of sample. But **all nine** pairs at the first two positions are in the support of $W$. Indeed use just the positive mass of state pairs above. The two outside requirements are uniform independent, up to vanishing errors in this integrated law. The prediction of the transversal colour from those two hits has probability $1/3$ independently of these requirements, since that table is Latin. The actual error is vanishing. Thus all nine pairs have positive limiting mass, regardless of the third hit's state. Since an axis line of $P$ has at most one zero, this forces an entire missing Latin plane, impossible. No lower bound on the other state-pair tables is needed here.

## 6. A third criterion allowing varying singleton colours

Suppose every prediction table satisfies the following two tests. Both are invariant under transposition.

* Put $p_c(T)=\min(1,m_c(T)/3,n_c(T)/2,n_c(T^\top)/2)$. The sum of any two different $p_c(T)$ is at least one.
* Whenever the mask of $c$ is a partial permutation (including the empty mask), each of the other two masks occupies at least two rows and at least two columns.

Then (1) holds with an absolute constant. In particular one may mix **all** tables of profiles $(0,4,5)$, $(1,4,4)$ and $(3,3,3)$, and many others. Neither the names of the colours nor their positions need to be held fixed in this mixture.

The tests exclude constant tables. A table using exactly two colours has both masks of size at least three, meeting at least two rows and two columns, by the first test. Neither may be a partial permutation by the second. The three-cell mask, if any, must therefore consist of three corners. As in §1 we get $D\ge10$. For a surjection, $D\ge10$ follows from the minimum enclosing sums in §2 by considering the partitions of nine into three positive parts. For the listed profiles the two tests are immediate for $(0,4,5)$ and $(1,4,4)$. With $(3,3,3)$ each score is at least $1/2$, and a partial permutation meets every row and column, preventing either remaining mask from being a full row or column.

Use §2 to obtain the fixed positive set $J$ and distinguished colour $c$. The two remaining colours $a,b$ have $n_a,n_b\ge2$ in either direction on almost every pair of $J^2$. For the limit table law define
$$
                  p_d(h,j)=\min(1,m_d(h,j)/3,n_d(h,j)/2)
$$
for any colour $d$. This is at least the mean of the individual scores, by the linear inequalities defining each minimum. Thus
$$
        \int (p_a(h,j)+p_b(h,j))\,d\mu(j)
                             \ge1+\mu(J)/3\quad\text{for a.e. } h\in J. \tag{7}
$$
Indeed on $J^2$ both scores are at least $2/3$.

### 6.1. Ruling out two zero repetition counts on nearby pairs

This step uses §5 but neither of the two new table tests. For any one colour, write
$$
       H(h)=\int_{\{j:r(h,j)>0\}}m(h,j)\,d\mu(j).
$$
For almost all $h,i$ with $n(h,i)=3$, we have
$$
                    H(h)\le 2\|m(i,\cdot)-m(h,\cdot)\|_1 .             \tag{8}
$$
In fact (3) at $j$ forces $n(h,k)=0$ whenever $r(h,j)>0$, so $m(h,k)=0$. Use the two pair projections as in (6). A zero $H$ is equivalent to inactivity since $m\ge r$.

Fix $\xi>0$. Choose a positive subset $J'\subseteq J$ where for each colour $H$ is either zero or at least $\tau$ for some common $\tau>0$, and all three row distances on $(J')^2$ are less than $\min(\xi,\tau/3)$. As in §3 this uses a countable union and separability. On almost every such ordered pair, $n=3$ implies inactivity at the first vertex, hence $r=0$ on this pair. If two colours have $r=0$ then each column contains the third colour, giving $n=3$ for that colour. Thus it too has $r=0$. Now all colours have $n=3$ and all are inactive at this vertex, impossible by §5. In particular $r_a,r_b>0$ almost everywhere on $(J')^2$, since $r_c=0$ there.

### 6.2. A bounded reciprocal test without a positive lower density

Suppress the colour. At almost every pair with $r(h,i)>0$ and $n(h,i)\ge2$,
$$
            \int p(h,j)\,d\mu(j)\le
                    \frac12+\|m(i,\cdot)-m(h,\cdot)\|_1.              \tag{9}
$$
Use $m_j=m(h,j)$ and similar notation, and put
$$
 f_j=\max(-1,(p_j-1/2)/m_j)\quad(m_j>0),\qquad f_j=-1\quad(m_j=0).
$$
We have $f_j\le1/6$ by $p_j\le\min(1,m_j/3)$ and $m_j f_j\ge p_j-1/2$. We claim $f_j+f_k\le0$ on the actual coloured triple law with this independent centre and these conditions at $i$.

* If $r_j,r_k>0$, then (3) gives $n_j,n_k\le1$. Thus both scores are at most $1/2$.
* If just $r_j>0$, then $m_k=n_k\le1$. So $f_k\le-1/6$, as required. The reversed case is identical.
* If neither is positive, $m_j+m_k=n_j+n_k\le3$ by (3) at $i$. If either weight equals $-1$ the result holds. Otherwise both masses are positive and
$$
      f_j+f_k\le\frac23-\frac12(1/m_j+1/m_k)\le0
$$
by the harmonic mean inequality.

Using the two equal pair projections as in §2, $\int m(i,j)f_j\,d\mu(j)\le0$. Replacing the first factor by $m(h,j)$ costs at most the row distance because of the clipping. This proves (9). Apply it to $a$ and $b$ on $(J')^2$ with $\xi<\mu(J)/6$, contradicting (7). The order of choices matters. The positive gain in (7) uses the original set $J$ before choosing $\xi$ or $J'$.

## 7. Checks and scope

The [checker](check_ternary_missing.py) visits all $3^9=19,683$ tables. There are 19,482 passing the common individual conditions of §§1–4, including 3,558 with both repetition tests for the first two named colours. These counts do not impose the additional average assumptions. It verifies (5) in 16,110 distinguished cases and the third criterion on 15,666 tables. The counts by sorted profile in the third criterion are

| Profile | Number |
| --- | ---: |
| 036 | 432 |
| 045 | 756 |
| 135 | 2,592 |
| 144 | 1,890 |
| 225 | 1,188 |
| 234 | 7,128 |
| 333 | 1,680 |

It also checks 5,258 comparisons of pairs of mixed records with denominator six at the distinguished threshold two, including 190 without repetitions in either of those records. The proof in §6.2 applies to arbitrary distributions, including zero masses. The checker does not verify the compactness, localization or binary-line arguments. All results retain the shared reading, original-law prediction and full lift assumptions of §1.
