# Completing a prism by counting the two outer pivots together

[PROOF, provisional hand proof] The reference points are [mixed incidence §5](mixed-incidence.md), [short extensions §§3–5](../short-extensions.md) and [cut extensions §§2–5](cut-extensions.md). Here a pair of internal coordinates is tested at **two different outer pivots**. This gives small sets of rows and labels independently. Their total product size is compared with a third moment, without a common scale assumption. The removal input is the ordinary [graph triangle removal lemma](https://arxiv.org/abs/1006.1300).

## 1. Statement

In a partial Latin table $E\subset X\times Y\times Z$ of order $n$ keep any list of distinct triangles
$$
          (a,j,t),\quad (i,b,t),\quad(i,j,c)
$$
with $ab,bc,ac$ all absent in the host. Write $\omega=(a,b,c)$, $m=m(\omega)$ for the number kept there and
$$
 P=n^{-3}\sum m\le 1,\qquad M=n^{-3}\sum m^2 .
$$
Let $B$ be the sum over all three parts of the numbers of ordered pairs of different actual edges at one pivot for which **both** opposite crosses are absent. Let $A_q$ count unordered sets of $q$ host edges on **exactly** $q+3$ vertices containing a pair of different kept triangles at a common root. In this note the moment uses the full denominator $n^3$.

* At arbitrary density, if $M\to\infty$ and $B=O(n^2 M)$ then $A_7=\Omega(n^3 M)$.
* Under the very same assumptions at arbitrary density, $A_8=\Omega(n^3 M)$. Section 4 gives a shorter proof under qualitative half cuts or absence of substantial linear multiplicities. Section 7 removes those extra assumptions. All selected cells, including the added ones, lie in loose triangles of the selected set.

In both assertions the added cells are in the ambient host, with no further restrictions on them. The assumption on $B$ is a rate condition of its own. It is not part of the qualitative half regime.

## 2. Two sparse relations

Call an ordered pair at a common root a record and use primes for the second internal triple. There are $n^3(M-P)$ records. Say a record is blocked if none of
$$
            ij',\ i'j,\ it',\ i't,\ jt',\ j't
$$
is occupied. Each occupation supplies a seventh cell with its third vertex fresh, by Latin uniqueness as in mixed incidence §5. For example at $ij'$ the symbol cannot be $t,t',c$ by the already used pairs $it,j't',ic$. Every set of seven cells describes only boundedly many records, by assigning the roles of the first six. Thus in a contrary subsequence for seven edges, all but $o(n^3 M)$ records are blocked.

For $i\ne i'$ let $d_Y(i,i')$ count the pivots $b$ at which the two cells on these rows exist and have **both** opposite row-symbol pairs absent. Define $d_Z(i,i')$ in the same way at $c$, testing the two row-label pairs. Both sums over $i,i'$ are bounded by $B$. For these rows the number of blocked records is at most
$$
                           d_Y(i,i')d_Z(i,i').                    \tag{1}
$$
Indeed $b$ fixes both symbols, $c$ fixes both labels, and these fix $a$. The conditions at $a$ are extra. Permute parts to get the same statement for the two internal labels $j,j'$ using pivots $a,c$.

Fix a small $\delta>0$. Join two rows in a graph $D_X$ if both counts are at least $\delta n$, and similarly form $D_Y$ on the labels. Add all loops to each. In either graph the sum of degrees, counting a loop once, is at most $n+B/(\delta n)$. From (1) at most $4\delta n B$ blocked records fail adjacency on one or both parts. Write $B\le C n^2 M$, $C\ge1$. Choose $\delta$ with $4\delta C<10^{-4}$. The degree sums are each at most $C_1 n M$ with $C_1$ fixed.

Use the actual degree at each **internal** coordinate, writing $I(i)=D_X(i)$ and $J(j)=D_Y(j)$ for the neighbourhoods. Discard incidences for which
$$
                  |I(i)|>C_2 m\quad\text{or}\quad |J(j)|>C_2m .
$$
The sum of $m$ over discarded incidences is at most $2 C_1 n^3 M/C_2$. In fact each internal coordinate occurs in at most $n^2$ triangles since the three internal coordinates specify the triangle. Take $C_2$ so that this is at most $10^{-4}n^3 M$. No bound on a maximum degree or on the largest multiplicity has been assumed.

## 3. Two independent anchors inside one root

Under the contrary assumption of §2 keep roots with $m\ge M/4$ at which

1. at most $.01m$ incidences were discarded for high degree,
2. at most $.01m^2$ ordered pairs fail adjacency on one or both parts,
3. only $o(m^2)$ ordered pairs have any occupied cross, with a uniform vanishing tolerance.

The kept roots have $\sum m^2\ge n^3 M/2$ for large orders. The low range costs at most $n^3 M/4$ by $\sum m\le n^3$. For the other losses use the two bounds in §2 and Markov, choosing a slowly vanishing tolerance in the third test. Loops are adjacent, and the third test concerns distinct incidences.

At such a root at least $.8m$ choices of a row anchor $u$ from its incidences have $|I(u)|\le C_2 m$ and contain at least $.9m$ of the internal rows in $I(u)$. The same holds for a label anchor $v$. Choose them **independently**, including from different incidences. At least $.64m^2$ choices therefore give a box $I(u)\times J(v)$ of side lengths at most $C_2m$ containing at least $.8m$ of the matched pairs $(i,j)$ of this root. These pairs form a matching by Latin uniqueness. Its rectangle contains only $o(m^2)$ occupied row-label pairs, including the $O(m)$ diagonals, by the third test.

Index boxes by $(b,u,v)$ and charge each chosen box the number of captured pairs from this root. At fixed $b$ a pair $(i,j)$ specifies the incidence uniquely. Find $t$ at $(i,b)$, $c$ at $(i,j)$ and $a$ at $(j,t)$. In particular all charged matchings in a box are edge-disjoint. The total charge and the total available area satisfy
$$
  \begin{split}
   \text{charge}&\ge .5\sum_{\rm kept}m^3
          \ \ge\ .5\frac{(\sum_{\rm kept}m^2)^2}{\sum_{\rm kept}m}
          \ \ge\ n^3 M^2/8,\\
   \text{area}&= n\sum_u |I(u)|\sum_v |J(v)|
                      \ \le\ C_1^2 n^3 M^2 .                    \tag{2}
  \end{split}
$$
Consequently one box has a fixed positive fraction of its area charged. Let $l$ be its larger side. Each charging root satisfies $.8m\le\min(|I(u)|,|J(v)|)\le l\le C_2m$. In particular $l\to\infty$. The box has $\Theta(l)$ charging roots.

Form a tripartite graph on the rows and labels of this box and the charging roots. Keep the actual shadow on the box. Join a root to the endpoints of its captured matching. This gives $\Omega(l^2)$ edge-disjoint graph triangles on $O(l)$ vertices. But each root vertex is in just $o(l^2)$ triangles by the rectangle estimate. This contradicts triangle removal and proves the seven-cell assertion. In particular a positive fraction of all records have an occupied cross.

## 4. Exact size eight

Two active axes give new edges with fresh vertices in different parts, so the support has exactly eleven vertices. Here an axis is active when at least one of its two opposite crosses is occupied. Multiple occupations on a **single** axis are permitted in what follows.

Suppose first that the three cuts are small. For a root with $m\ge\eta n$ the total number of occupied crosses over its unordered pairs is $(3/2+o_\eta(1))m^2$. Indeed for each shadow use the rectangle of its two internal coordinate sets and subtract the diagonal. Each pair with just one active axis has at most two occupied crosses, and any pair has at most six. Thus a fixed positive fraction have at least two active axes. If $A_8=o(n^3 M)$ this forces
$$
                 \sum_{m\ge\eta n} m^2=o_\eta(n^3 M)              \tag{3}
$$
for each fixed $\eta>0$, by bounded multiplicity of the descriptions. Hence in either version of §1 we can assume (3) on a contrary subsequence.

There is then a positive fraction of all records with just one active axis by §3. Choose an active cross and permute the parts and order so it is $ij'$, completed by $(i,j',z)$. Use the angle with $(i,b,t)$. The cross $j't$ is absent. If $bz$ is occupied its cell $(x,b,z)$ is new and $x$ is fresh. Indeed $x=i,i'$ are excluded by the two middle edges and $x=a$ by the outer hole $ab$. Thus we have an exact eight-set. The choice of the other cross $i'j$ on the first axis is irrelevant.

In case $bz$ is absent the displayed angle at $i$ is counted in $B$. Given this failed angle, the data $i,b,t,j',z$ are fixed. The second middle edge $(i',b,t')$ must be a both-absent partner of $(i,b,t)$ at $b$. After choosing it, $i',j'$ recover $c$, then $i,c$ recover $j$ and $j,t$ recover $a$. This is the charging step of short extensions §5.

Here is the degree truncation at **varying** $m$. Let $D(e,w)$ count both-absent partners of an actual edge $e$ at one of its vertices $w$. The sum of $D$ is $B$. The cost in records of removing first incidences for which any of their three edges has $D(e,w)>L m$ at any vertex is at most $3n B/L$. Indeed each cell belongs to at most $3n$ incidences and each such incidence is charged at most $m<D(e,w)/L$ records. One may discard both orders at cost at most $6n B/L$. Choose $L$ a sufficiently large fixed constant. By (3) discard records with $m\ge\eta n$ at negligible cost for arbitrarily small fixed $\eta$. In each of the boundedly many role choices a failed angle now has at most $L\eta n$ possible second middle edges. This costs $O(L\eta nB)$ records. Choosing $\eta$ last gives the contradiction. Bounded multiplicity follows as for seven by assigning the six old cells within the final eight.

The small-cut assumption is used solely to deduce (3) in the failure case. No higher-order independence of the selected matching pairs is used.


## 5. A scalar test and simultaneous growth

Each cell in the seven- and eight-sets just produced belongs to a loose triangle inside that set. A new cross at $ij'$ meets the two old cells through $c$ at $i$ and $j'$. The alternative eighth cell at $bz$ makes a triangle with $(i,b,t)$ and $(i,j',z)$. Taking the available hypotheses of [covered prisms §1](covered-prisms.md) and this note together thus gives the entire interval beginning at six for covered sets. One can choose the constant in its bound (1) smaller to include seven and eight, since their exponent there is one.

Here is an exact way of testing the extra hypothesis. Put $f=2F-1,g=2G-1,h=2H-1$ on $XY,XZ,YZ$, let $P_U^+$ count ordered both-positive angles of different cells at pivots in $U$, and define
$$
      D=\mathbb E_{x,y,z} f(x,y)g(x,z)h(y,z),\qquad
      V_U=\sum_{v\in U}(2d(v)-n)^2,\quad \nu=2|E|/n^2-1 .
$$
For each choice $\{U,V,W\}=\{X,Y,Z\}$ the ordered both-absent count at $U$ is
$$
       B_U=|E|+P_U^+ -\tfrac14\big(n^3(\nu+D)+V_V+V_W\big).     \tag{4}
$$
In fact, if $T$ counts graph triangles of the three shadows including real cells, then $B_U-P_U^+=\sum_{v\in U}d(v)^2+|E|-2T$. Expand the product for $8T$, with the three quadratic sums exactly $V_X,V_Y,V_Z$. This proves (4), including the repeated-cell correction. Since $P_U^+\le12N$ per axis, the sufficient test
$$
                N/n^2 + n(-\nu-D)_+ = O(M)                       \tag{5}
$$
needs no separate estimate on the degree variances. It permits cancellation between the density and the signed triangle term.

For example, at half density with $K_+^Y=o(1)$ and $N=o(n^3)$, write $D_4(A)=\sum_j\sigma_j(A/n)^4$. On the full list and also on the list of all triangles in any prescribed positive-density subtable, requiring the three original holes, [centre split (12)](../centre-split.md) gives $M\gg1/D_4(g)$. This uses the **original** input sign. Suppose additionally
$$
 \begin{split}
   D_4(g)&=O(n^{-2/3}),\qquad \min(D_4(f),D_4(h))=O(n^{-2/3}),\\
   (-\nu)_+&=O(n^{-1/3}),\qquad N=O(n^{8/3}).
 \end{split}
$$
Then $|D|\le (D_4(g)\min(D_4(f),D_4(h)))^{1/4}=O(n^{-1/3})$. To see this, pair the product of the two controlled matrices, normalized by $n$ and transposed as needed, with the third normalized sign of Frobenius norm one. The squared Frobenius norm of the product is the pairing of the two Gram matrices. This proves (5) and yields $\Omega(n^3 M)$ exact seven- and eight-sets with the prism in the prescribed subtable. The one or two new cells need only be in the original host. This example does not require either controlled sign to have operator norm $O(n^{2/3})$. There is no assertion of feasibility of the vanishing-sign hypotheses, or of an unconditional rate for $B$.

## 6. Finite tests

[DATA] [Checker](check_prism_containers.py) compared (1) and the two box counts with actual records, verified the charge injections for the eighth edge and checked (4) on all axes. There were 204 boards, 22,622 ordered records, 964 blocked records, 787 choices with anchors in different incidences, 10,752 nonempty boxes, 1,913 successful secondary completions on one active axis and 401 failed ones. The one-axis branch includes 900 oriented tests with both crosses present on that axis. These are finite checks of the local counting steps. The asymptotic removal, truncation and applications are hand arguments.


## 7. Removing the extra assumptions for eight

Suppose along a subsequence $A_8=o(n^3 M)$, keeping $M\to\infty$ and $B\le C n^2 M$. We prove (3) without any cut assumption or density lower bound. If it fails, then at some fixed $\eta>0$ the roots with $m\ge\eta n$ have $\sum m^2\ge c n^3 M$ for some $c>0$. Pass to a further subsequence where $M/n$ tends to a limit.

### 7.1. Positive limit

Here the large roots have $\Omega(n^4)$ ordered pairs and $\Omega(n^3)$ incidences. At fixed $a$, use $t_j$ for the symbol of the cell at $a,j$ if defined. Form a graph with parts the internal rows $i$, the internal labels $j$ and the large roots $\omega=(a,b,c)$ there. On the first two parts use
$$
                          L_a(i,j)=F(i,j)G(i,t_j),
$$
with undefined symbols giving zero. Each root vertex is joined to its two internal index sets. At a fixed $a$, an incidence is specified by $i,j$, since $t_j$ is fixed, $i,t_j$ give $b$ and $i,j$ give $c$. Thus there are at most $n^2$ incidences, at most $n/\eta$ large roots, and one edge-disjoint graph triangle per incidence. In particular at $\Omega(n)$ choices of $a$ there are $\Omega(n^2)$ edge-disjoint triangles on $O_\eta(n)$ vertices. By triangle removal there are $\Omega(n^4)$ graph triangles in total. Only $O(n^3)$ are the original diagonal triangles. An off-diagonal graph triangle uses $i$ and $j'$ from two different incidences of its root, giving both $ij'$ and $it'$ occupied. These are two different axes, giving an exact eight-set with bounded description multiplicity. This contradicts the assumed upper bound. This argument alone gives both sizes when $M=\Omega(n)$, with no bound on $B$.

### 7.2. Zero limit

Now $B=o(n^3)$. A record with fewer than two active axes has both crosses absent at two outer pivots. For one of the three possible choices take these pivots to be $a,b$, so the two first-incidence cells
$$
                        e_1=(a,j,t),\qquad e_2=(i,b,t)
$$
meet at the same internal symbol $t$. Write $D_1=D(e_1,a)$ and $D_2=D(e_2,b)$ as in §4. For this first incidence the number of partners with the two required absences is at most $\min(D_1,D_2)$. At a fixed root either partner cell determines the incidence. Therefore in the linear range $m\ge\eta n$ the cost of $\min(D_1,D_2)<\xi n$ is at most $(\xi/\eta)n^3M$ for each fixed $\xi>0$.

For the other incidences let
$$
       b_t=\sum_{e:\,t\in e}\sum_{w\in e} D(e,w),\qquad
                  \sum_{t\in Z} b_t=B .
$$
Fix $\tau>0$. There are at most $B/(\tau n^2)=o_\tau(n)$ symbols with $b_t>\tau n^2$. Each large root has at most one incidence on any one symbol $t$, so the cost of those symbols in ordered pairs is $o_{\eta,\tau}(n^3 M)$. At each other $t$ there are at most $(b_t/(\xi n))^2$ choices for the ordered pair of cells $e_1,e_2$ with both loads high. These cells already determine the incidence, since $i,j$ give $c$. Multiplying by at most $n$ choices of partner, the remaining cost is at most
$$
           n\!\!\sum_{t:\,b_t\le\tau n^2}
                      \left(\frac{b_t}{\xi n}\right)^2
                  \le \frac{\tau nB}{\xi^2}
                  \le \frac{C\tau}{\xi^2}\,n^3 M .                \tag{6}
$$
Sum over the three choices of common internal part. First send $\tau$ to zero at fixed $\xi$, then send $\xi$ to zero. Consequently all but $o(n^3 M)$ records at large roots have two active axes, again contradicting the upper bound. The two high loads must be charged at their **common** internal vertex. A bound on one exceptional cell alone would allow all its $n$ incidences to be exceptional.

This proves (3) on the hypothetical failure subsequence in both cases. The last three paragraphs of §4 then finish the proof. Thus the same two hypotheses suffice at seven and eight. The scope of applications of (5) remains unchanged. At quadratic count $N=O(n^2)$, the numerical example of §5 also works for the **full** list with either bit vanishing by [local descent (1)](../local-descent.md), which gives $M=\Omega(n^{2/3})$ from the input fourth moment bound. This last invocation does not give the same missing-bit statement for arbitrary marked sublists.


[DATA] The [checker](check_prism_containers.py) also passed 29,940 partner bounds using the common internal vertex, 2,024 squared-load checks there and 6,578 off-diagonal completions using $L_a$. These are checks of finite implications only.
