# Matching occupied positions injectively to nearby holes

[PROOF, provisional, priority independent review] This is a fourth-entry consequence of [ordered partitions §§2–4](ordered-partitions.md), using their mate-restricted estimates on the actual matchings. The hypothesis on the partition can be supplied by one ambient endpoint moment. The conclusion controls tests that are allowed to depend on both coordinates. No strict half-density gap is asserted.

## 1. A finite alternative

Let $T$ be a partial Latin table on three $n$-sets, $E\subseteq T$ a mark, $F$ the $XY$ projection of $E$. Use extended pseudometrics satisfying the compatibility inequalities of [matching partitions (1)](matching-partitions.md) for all entries of $E$. On its three vertex sets suppose given partitions into at most $m$ classes of diameter at most $D$. Isolated vertices can be left out. Let $N$ count distinct four-entry sets in $E$ on at most seven vertices. Fix $\epsilon>0$. There are $c_\epsilon>0,C_\epsilon<\infty$ such that if $h=n/m\ge C_\epsilon$, at least one of the following holds:

* $N\ge c_\epsilon n^2 h$. In fact we can count sets from two arms at a common $z$ with **both** cross pairs occupied. Their two first letters are at distance at most
$$
                        L=(D+2) C_\epsilon(1+\log m)^{C_\epsilon}.
$$
* There is a disjoint pairing of at least $|E|-\epsilon n^2$ occupied positions $(x,y)$ of $F$ to distinct unoccupied positions $(s,y)$ of $F$ in their own columns with $d_X(x,s)\le L$. Thus the pairing is a partial involution between ones and zeros. These are holes of the mark in this assertion.

The second alternative holds simultaneously for any ordered choice of the two axes if the total $N$ is below the first threshold. The pairings are separate. At each fixed $X$ the same system of partitions works for $XY$ and $XZ$.

## 2. Paying for the high occupied columns

It suffices to treat $0<\epsilon<1$. Choose $u=\epsilon/16$, $v=\epsilon/8$, and $\tau$ with $23\tau\le\epsilon/8$. Use the structural set $S$ of [balanced nearby §2](balanced-nearby.md), hence the choices of §4 of ordered partitions **before** the two light-degree exclusions. Take discrepancy allowance $\lambda_0\le uv^2/8$ and let $\kappa$ be the resulting constant. In particular every retained cell $B$ has size at least $\kappa h$. For fixed $y,j$ the partition of $j$ is determined for all retained entries at $y,j$ by the class containing $y$ and the preference $K(j,y)$. At fixed $z,j$ the same holds with the other preference. On each occupied position of a retained entry call its column high when
$$
                p_B(y)= |N_F(y)\cap B|/|B|>1/2+u .
$$

Suppose at least $v n^2$ retained entries have high columns. At $z$ form the arm lists of just these entries at fixed $j,B$. Write $l$ for a list size. Take all ordered pairs of distinct arms from a common list with weight $1/|B|$ per pair, and let $W$ be the total weight. Since the partitions at $z,j$ use disjoint cells, $\sum_{\rm lists}|B|\le n^2$. Therefore
$$
        W=\sum l(l-1)/|B|\ge(v^2-1/(\kappa h))n^2
                            \ge v^2 n^2/2 .
$$
For the arms $(a,y,z),(x,b,z)$ test the cross $F(x,y)$. Its weighted hits have mass at least $(1/2+u)W-\lambda_0n^2$ by the mate-restricted replacement in ordered partitions §4. The reverse hits have the same weight by exchanging the two arms. The intersection has weight at least $2uW-2\lambda_0n^2\ge uv^2 n^2/2$.

Each joint hit uses the four distinct $XY$ positions on two first letters and two second letters. The arms have the same output, so there are at most three output vertices and hence at most seven vertices. There are at most 12 ordered choices of the two arms from a given four-set, each of weight at most $1/(\kappa h)$. Thus $N\ge \kappa uv^2 n^2 h/24$. The two letters are in $j$, whose diameter satisfies the claimed bound.

## 3. From low columns to pairings

Otherwise discard the high retained entries, and work independently for each $y,j$ and each cell $B$ used at that $y,j$. Use the same partition determined by the retained entries, even if some other occupied positions in this cell were discarded. Within the cell greedily pair as many of the remaining occupied positions to holes of $F$ as possible. At most
$$
           (2p_B(y)-1)_+ |B|\le 2u|B|
$$
can be left unmatched, because the number of usable holes is $(1-p_B(y))|B|$. Summing all losses bounds the unmatched count by $(23\tau+v+2u)n^2<\epsilon n^2$. The pairs share the same $j$, giving the distance bound. This proof neither changes the edges nor assigns an entry to a hole.

## 4. Using the endpoint moment without losing a positive fraction of the table

Take $R=1+\min_X\|J_X(T)\|_F^2/n^8=o(n)$ and measure word distance in $E$. For any fixed $\beta>0$ the packing construction of [owner words §2](../owner-words.md) can retain all but $\beta n^2$ entries. Indeed use the endpoint matrix in $E$ on the minimizing axis. If the rows of sum below $\alpha n^4$ carried at least $\beta n^2/4$ entries, restrict the entire table to these rows. The rectangle count and Cauchy over keys give an endpoint matrix of total sum at least $(\beta/4)^8 n^5$. Its support uses only those rows and its entries are bounded by the original matrix entries. Take $\alpha<(\beta/4)^8$ to get a contradiction.

Discard also rows whose squared norm exceeds $4Rn^7/\beta$, costing at most $\beta n^2/4$ entries, and prune the other two parts at degree below $\beta n/4$, costing at most $\beta n^2/2$ entries. The surviving first letters have original row supports of size at least $\alpha^2\beta n/(4R)$. First letters at distance greater than 16 have disjoint supports. At any vertex on a third part the matching preserves this separation when going from distance greater than 18 to greater than 16. The degree floor therefore supplies $O_\beta(R)$ as a packing bound on each remaining part at separation greater than 18. Taking maximal separated sets gives partitions with diameter at most 36.

Apply §§1–3 to the remaining mark with tolerance $\epsilon/2$ and $\beta\le\epsilon/4$. Discard any pairs using a hole filled by an entry of $E$ removed in the packing step. Each removed entry costs at most one more pair. Thus for every fixed $\epsilon$, either $N\gg_\epsilon n^3/R$ or the pairing into holes of $E$ holds with loss at most $\epsilon n^2$ at length
$$
                         L_\epsilon=C_\epsilon(1+\log R)^{C_\epsilon}.
$$
All metrics in the construction are still measured in $E$. When $E=T$ the conclusion concerns actual ambient holes. No density floor is needed.

## 5. A test inequality and its quantifiers

In the second alternative let $f:X\times Y\to[0,1]$ be arbitrary and put $f^+(x,y)=\sup_{s:\ d_X(s,x)\le L} f(s,y)$ using the appropriate length. Then
$$
                 \sum F f\le\sum(1-F)f^+ +\epsilon n^2 .          \tag{2}
$$
This follows simultaneously for all tests from the same pairing. For instance if $N=o(n^3/R)$ and for every fixed $C$ a sequence of tests has
$$
          \mathbb E_{x,y}\sup_{d_X(x,s)\le C(1+\log R)^C}
                          |f(s,y)-f(x,y)|=o(1),
$$
then $\mathbb E (2F-1)f\le o(1)$. At density tending to half apply this also to $1-f$ to get absolute error $o(1)$. The length constant depends on the desired unmatched tolerance, so taking the limit at one fixed length without a tolerance check is not justified. A second consequence at half is a separate permutation of $X$ for every $y$, interchanging the two symbols on almost all positions in aggregate and moving each first letter by at most $L_\epsilon$ for any fixed tolerance. Complete the matched transpositions by fixed points. The permitted proportion of exceptions is $2\epsilon+o(1)$.

The small-count condition in this application is stronger than $o(n^3)$ when $R$ diverges. It is automatic at $N=O(n^2)$ and $R=o(n)$. We make no inference that the direction to the paired hole is given by the output of the same original entry.


## 6. Finite checks

[DATA] [check_nearby_cap.py](check_nearby_cap.py) tests 1,632 table and partition choices, with 6,323 high arms, 4,544 ordered hits and 1,848 selected holes. The sum of within-experiment counts of distinct four-sets is 2,146. These are tests of the finite charges only. [Nearby tips](nearby-tips.md) uses the estimate at the other pivot to retain the original output pair.
