# Which tables can occur between the two output symbols of a record?

[PROOF, provisional hand proof] The seven real cells in [record classes (3)](record-classes.md) give more than the upper bound there on the repetitions of a pair. Project away the middle label, retaining a row of two outputs. The resulting table need not be partial Latin. Every partial Latin subtable of it has few ordinary octahedra. The general projection satisfies the test in §2 and the mixed grid exclusion in §4. This step uses partite removal with an auxiliary part of size up to a constant times the cube of the local order. The main inputs from the host are just the two angle charges of record classes §5.

## 1. Three tests on a record

Fix $\omega=(t,u,A,J_0)$ as in record classes §5, and put $x_k=T_k t,\ p_k=T_k u$ on the simultaneous domain in $J_0$. Suppress $\omega$. Use **any sublist** of its records and write
$$
   e=(i,j,v,w),\qquad v=P_i x_j=P_l p_j,\quad w=P_i p_j,
             \qquad l=M_u T_i t.
$$
Write $E_0$ for the list projected onto $(i,v,w)$, keeping $j$ as a colour. Take the three tests
$$
 A_0(i,k)=1_{\{(i,k)\text{ used by the list}\}},\qquad
 B(v,k)=G(p_k,v),\qquad C(w,k)=1-G(x_k,w)                       \tag{1}
$$
on the simultaneous domain, and zero otherwise. Here $G$ is the **global** shadow. All three are one on the generating colour $k=j$.

Use padding of each part to $M=\lceil C_0m\rceil$ with $C_0$ a sufficiently large fixed constant. By the keys of record classes, each pair of coordinates of $(i,j,v,w)$ specifies at most one record, with the **sole possible exception** of $(v,w)$. In particular $E_0$ is a set. At each $j$ its triples are a matching, and at each $i$ the map $v\mapsto w$ is a partial injection.

The following sum is $o(M^3)$ outside a negligible fraction of the $O(n^4/m^2)$ possible parameters:
$$
           \mathcal S=\sum_{(i,v,w)\in E_0}\sum_k
                          A_0(i,k) B(v,k) C(w,k).                 \tag{2}
$$
Indeed in the two charges of record classes §5 **only** the two tests $B=C=1$ are needed from the edge joining $k$ to $(v,w)$. For clarity, write $v_k=P_i x_k=P_l p_k$ from $A_0(i,k)=1$. If $G(p_j,v_k)=1$ there is a double positive or a repetition at $l$, with $O(n^2+N)$ choices of $(l,p_j,p_k)$ and then at most $n^2$ choices of $i,u$. If $G(p_j,v_k)=0$ there is a double negative at $i$, with $o(n^3)$ choices of $(i,p_j,x_k)$ and $O(nm)$ choices of $j,k$ from a common middle class. Both reconstructions are unique. Thus the sum of (2) over the parameters is $o(n^4m)$, and taking smaller lists can only decrease this sum.

Work on any sequence of such fibres with (2) and $|E_0|\ge\delta M^2$, $\delta>0$. There is positive total record mass in these fibres for some fixed $\delta$, by the parameter and fibre sizes. The vanishing counting bounds below are uniform by subsequence selection. They use just the key bounds, the three diagonal ones and (2) with arbitrary binary tests in (1). In particular the faces below never ask that a recombined $k$ and the original pair $(v,w)$ belong to a second record.

## 2. A test by three functions of two variables each

Let $X,Y,Z$ be independent finite parts with uniform distribution, with no restriction on their relative orders. Use partial functions
$$
                i=\alpha(x,y),\quad v=\beta(y,z),\quad
                w=\gamma(x,z).                                   \tag{3}
$$
Permutations of the three output roles are allowed. Assume that for each one free variable, after fixing the other two, prescribing the two incident output values leaves a fraction at most $K/M$ of choices. Also assume
$$
        \max_{i,v,w}\Pr\big((\alpha,\beta,\gamma)=(i,v,w)\big)
                                      \le K'/M^2 .                \tag{4}
$$
The fixed $K,K'$ are independent of the orders. Then
$$
           \Pr\big((\alpha,\beta,\gamma)\in E_0\big)=o(1).          \tag{5}
$$
An undefined output contributes zero.

Use four independent parts $X,Y,Z,[M]$ with last variable $k$. The face omitting $k$ requires the event of (5). The other three faces require the respective tests (1) on the outputs in (3) and $k$. Each successful triple of (5) has a diagonal completion by its own colour. The face omitting $k$ has exactly one such completion. A face containing $k$ fixes one output and hence the whole record, by the keys containing the colour. Thus it has at most $K/M$ times the size of the missing part in diagonal completions. A positive probability in (5) would require a positive proportional deletion from at least one face space to destroy all the diagonals. By the finite [partite hypergraph removal lemma](https://arxiv.org/pdf/math/0503572#page=6) (Corollary 1.14, as used in [moving glue §1](ramsey/moving-glue.md)), the full tetrahedra have positive density.

By (4) all tetrahedra have density at most $K'\mathcal S/M^3=o(1)$ as required. In each application two separately counted variables supply (4). In particular no condition on the marginal frequencies of $(v,w)$ in $E_0$ is imposed.

## 3. A saving for ordinary octahedra with growing multiplicity

Take any sublist with at most $H$ rows per pair $(v,w)$, where $1\le H\le M$ may grow. Use (2) on this sublist. Write $L(i,v)=w$ for its projected table. Let $q(\mathbf w)$ count ordered rectangles on rows $i_0,i_1$ and columns $v_0,v_1$ with four prescribed outputs $\mathbf w$, allowing repetitions. Then
$$
                \mathcal O=\sum_{\mathbf w}q(\mathbf w)^2
                                         =o(H M^5).                \tag{6}
$$
In particular all partial Latin subtables have $o(M^5)$ ordinary octahedra. The saving relative to $H M^5$ also holds if the sublist has vanishing density, by the same argument using the generating colours.

Use the row shifts
$$
              \pi_{a,b}(x)=L(b,d)\quad\text{if }L(a,d)=x.
$$
At fixed rows $a,b$ this is a partial injection because each row is one. Let $N(a,b;c,d)$ be the agreement count of $\pi_{a,b}$ and $\pi_{c,d}$ on their common domain. Then
$$
               \mathcal O=\sum_{a,b,c,d} N(a,b;c,d)^2 .           \tag{7}
$$
Indeed choose the two first-row outputs $x,x'$ of the matching rectangles. The two columns of either rectangle are recovered uniquely in its first row. Both other outputs agree precisely when the two arguments belong to the agreement set.

Fix $c,d$. At fixed $a,x$, the row $a$ fixes its column and the pair $c,d$ fixes the desired output. At most $H$ rows $b$ work. Hence $\sum_b N(a,b;c,d)\le HM$. Interchanging both ordered row pairs internally replaces the maps by their inverses, with the same agreement count. Thus $\sum_a N(a,b;c,d)\le HM$ as well.

Suppose $\mathcal O\ge 2\eta H M^5$ for fixed $\eta>0$. Since $\sum N\le HM^4$, terms with $N\ge\eta M$ account for at least $\eta H M^5$ in (7). Since $N\le M$, there are at least $\eta H M^4$ agreement hits $(x,a,c,d,b)$ at this cutoff. At each $c,d$ properly edge-colour the bipartite graph of these large agreements on $a,b$ using $T=\lceil 2H/\eta\rceil$ colours. Greedy colouring works by the degree bounds.

Use independent parts $x,a,z=(c,d,h)$ of sizes $M,M,M^2 T$, where $h$ is a colour. The outputs in the order convenient here are
$$
      v=L(a,\cdot)^{-1}(x),\qquad i=b(a,z),\qquad
      w=\pi_{c,d}(x).
$$
Here $b(a,z)$ is the neighbour at colour $h$, if defined. All the preceding hits survive, each at its assigned colour. Thus a positive fraction give $L(i,v)=w$. Check the hypotheses of (5):

* Free $x$ is fixed by $a,v$. Free $a$ is fixed by $z,i$ by proper colouring on the other side.
* For free $z$, prescribed $x,w$ leave at most $HM$ choices of $c,d$ by choosing $c$ first. For each, the prescribed $a,i$ leave one colour. Thus the fraction is at most $H/(MT)\le 1/M$.
* A prescribed triple has at most $HM^2$ lifts by choosing $a$, then $x$, then $z$ as above. Its probability is at most $1/M^2$.

This contradicts (5). In particular one must keep the colour variable when $H$ grows. Merely choosing the best $b$ for each $a,c,d$ could lose an unbounded factor.

The reverse row bijections give the assertion with $w$ the column and $v$ the entry. For a partial Latin subtable all three orientations count the same objects by the usual eight-triple expansion. A bound $o(M)$ on the multiplicity cannot simply replace a fixed $H$ if one wants $o(M^5)$ for the entire projection.

## 4. A mixed grid exclusion even at unbounded multiplicity

The following consequence of (5) applies on the **whole** projection. In the array
$$
          \begin{array}{ccc}
          a& b & A\\
          c& d & B'_{\!0}\\
          C'& D'& h
          \end{array}                                              \tag{8}
$$
use $(a,b,A)\in E_0$ in the order $(i,v,w)$, and arbitrary partial Latin tables at the other five rows and columns. Specifically write
$$
 B'_{\!0}=G_0(c,d),\quad C'=H_0(a,c),\quad D'=K_0(b,d),\quad
 h=M_0(C',D')=L_0(A,B'_{\!0}).
$$
All nine sets have size at most $M$. The total number of assignments is $o(M^4)$. This also works with $(v,w)$ exchanged. This proof uses one of the changes of coordinates from [grid transfer §2](ramsey/grid-transfer.md).

Indeed, fix $C',D',d$. Successful values of $c$ determine the rest since these values give $a,b$ and the first table is a function. If (8) had positive mass, Cauchy over the fixed triples would supply $\gg M^5$ choices of
$$
          (C',D',d,c,c')
$$
in which both $c,c'$ are successful. Put $z=(c,c',d)$ and use partial injections $f_z,g_z$ determined by
$$
      H_0(f_z a,c')=H_0(a,c),\qquad
      L_0(g_z A,G_0(c',d))=L_0(A,G_0(c,d)).
$$
The second success gives $(f_z a,b,g_z A)\in E_0$ since $b$ and $h$ have not changed. Each of the $\gg M^5$ choices is recovered from $(a,A,z)$ since $b=L(a,\cdot)^{-1}(A)$ in the whole projected table. Unlike the two simultaneous shifts in grid transfer, only one shift is needed here.

On independent parts $a,A,z$ of orders $M,M,M^3$ use the outputs
$$
                  f_z a,\qquad L(a,\cdot)^{-1}(A),\qquad g_z A .
$$
For the two small parts the free-variable bounds follow from the injections. For the large part, prescribed $A,g_z A$ leave at most $M^2$ indices by choosing $c,d$, then solving for $G_0(c',d)$ and hence $c'$. Each triple of outputs has at most $M^3$ representations by first choosing $z$ and inverting both injections. Thus (5) applies and contradicts the preceding count. No estimate for $|\{a:L(a,b)=A\}|$ is needed here.

In particular any partial Latin subtable has $o(M^4)$ ordinary grids. The mixed statement allows the other five tables to depend on the fibre. It does not allow five unrestricted additional copies of a multiple-valued relation.

## 5. Spectral consequences and the remaining alternatives

We give details because the role of the two-output multiplicity differs between the factors. Let $\sigma_s(D)$ be the singular values of a test matrix $D$ divided by $M$, in decreasing order. From **every** dense sequence of fibres above, pass to a common further subsequence. For $D=B,C$ one has on this subsequence
$$
        \lim_{r\to\infty}\liminf_{M\to\infty}
                          \sum_{s>r}\sigma_s(D)^2 > 0 .            \tag{9}
$$
In particular neither test admits uniformly bounded ranks at all fixed error tolerances along any subsequence. The positive lower bound in (9) is allowed to depend on the extracted subsequence. If $(v,w)$ has bounded multiplicity then we can include $A_0$, and for **each** of the three tests restrict the sum to
$$
          r<s\le L(1+\mathcal O/M^4)=o(M)                         \tag{10}
$$
for a sufficiently large fixed $L$ on the subsequence. This implies $\mathcal O/M^4\to\infty$ there. A bounded-multiplicity restriction is enough if the argument starts anew on that sublist with positive density. These claims concern the local tests. They do not concern the singular values of the original order-$n$ shadow.

### 5.1. The compact part gives a positive count

For the three matrices construct simultaneous nested finite partitions of the endpoint axes and of the common test axis. At depth $d$ the conditional means have cut errors at most $1/d$, with numbers of cells bounded in terms of $d$. To construct them, whenever a rectangle violates the target, refine by its two sides. The sum of the three conditional squared norms increases by at least $1/d^2$ and is bounded by three. Refine the previous partitions at each new depth.

Extract limits at all fixed depths of the uniform axis laws, the conditional means and the empirical joint law of $(i,v,w,j)$ on uniform records. Use the spaces of nested atom names with these consistent probability laws. On the product of one endpoint axis and the test axis the limiting conditional means converge in $L^2$ and almost surely to a kernel $W_D\in[0,1]$, by bounded martingale convergence. A pair containing the colour under the limiting record law is dominated by $1/\delta$ times the uniform product law, by the keys. In fact for each corresponding test $D$, that pair law is dominated by $W_D/\delta$ times the product law, by counting diagonal ones in each pair of atoms and then passing to the limit. Consequently a limiting record has all three $W_D$ strictly positive at its colour almost surely.

For one fixed endpoint, average the indicator $1_{\{W_D>0\}}$ over the test atom containing the colour. This average tends to one at almost every supported pair by martingale convergence on the test axis, hence almost surely for each of the three pairs on a limiting record. At a sufficiently fine **finite** depth the three supports therefore have relative measures above $3/4$ simultaneously in the same positive-measure test atom. Their intersection there has positive measure. We obtain
$$
         \mathbb E_{\rm record}\mathbb E_{k}
             W_{A_0}(i,k) W_B(v,k) W_C(w,k)>0                      \tag{11}
$$
in the limit, with $k$ a fresh independent test. No domination of the law of the whole record by a product is used.

On the finite sets take $P_D$ to be the conditional means at a common depth tending to infinity sufficiently slowly. These have vanishing cut errors and, at every fixed accuracy in $L^2$, bounded-size step approximations from earlier depths, by convergence of the conditional squared norms. The finite version of (11) with the $P_D$ tends to (11). Indeed first take fixed depth, where it is a finite sum. Increasing depth costs at most the sum of the three $L^1$ errors times $1/\delta$ since each single endpoint has bounded marginal and the test is independent. A diagonal choice gives all the assertions.

### 5.2. Isolating one factor

Fix one test $D$ and call the other two $U,V$. Require only that the two endpoints of $U,V$ have pair law bounded by a fixed constant times the product. This holds for $D=B,C$ by the two keys involving $i$. It also holds for $D=A_0$ when the remaining pair has bounded load. In (11) on the finite sets keep $P_D$ and replace $P_U,P_V$ by the actual $U,V$. The error is $o(1)$. To see this approximate $P_D$ to fixed accuracy by its bounded step approximation. For one term the remaining cut replacement requires the mean absolute value over endpoints $u,v$ of
$$
      \mathbb E_k h(k)(U-P_U)(u,k) V(v,k),
$$
or its counterpart for $V$. Here $|h|\le1$. Drop the endpoint restriction from this step term, use pair domination and fix $v$ before applying the cut norm over $u,k$. Send the accuracy to zero. This argument allows the three endpoints to have arbitrary joint dependence consistent with that one pair bound.

Since the true count is $o(1)$ by (2), we have on the subsequence
$$
             \left|\mathbb E_{\rm record}\mathbb E_k
                             (D-P_D)UV\right|\ge c>0 .             \tag{12}
$$
A bounded cut-small matrix has vanishing probability operator norm. For example its normalized fourth Schatten power is bounded by four times its cut norm by fixing the other row and column of a rectangle. Thus $Z=D-P_D$ has vanishing operator norm. Its pairing with the actual tests in (12) is bounded by $\delta^{-1/2}\|Z\|_2$ by the single-endpoint load, where the matrix norm here is the probability Hilbert–Schmidt norm. The best rank-$r$ head $D_{\le r}$ at any fixed $r$ satisfies $\langle Z,D_{\le r}\rangle=o(1)$ by its bounded nuclear norm. Also $\langle Z,P_D\rangle=0$ by conditional expectation. It follows that
$$
       \|Z\|_2^2=\langle Z,D_{>r}\rangle+o(1),
$$
which proves (9).

### 5.3. An upper rank when both outputs have bounded pair load

For any array $Y$ on the $D$ axis and test axis with test-column norms at most one, Cauchy twice as in [arm energy (1)](ramsey/arm-energy.md) gives
$$
 \left|M^{-2}\sum_{e\in E_0}\mathbb E_k Y U V\right|^8
          \le H^8 (\mathcal O/M^4)\sum_s \sigma_s(Y)^4.           \tag{13}
$$
Indeed split the table into at most $H$ partial Latin layers by numbering rows at each output pair. In one layer orient the $Y$ axis as entry. Cauchy in the first input and $k$, then in the doubled second input and $k$, bounds the fourth power by the sum over input rectangles of the absolute mean of the four $Y$ entries, divided by $M^4$. Group by the four outputs, apply Cauchy with their multiplicities and use the fourth powers of the inner products between test columns. They are at most the squared inner products, whose mean is the fourth singular sum. The layer octahedron count in this orientation is at most $\mathcal O$ since the eight-triple expansion is symmetric in the three axes of a partial Latin table. Summing the $H$ bounds before taking the eighth power gives (13).

Use (13) on $D_{>s_0}$ for $s_0=\lfloor L(1+\mathcal O/M^4)\rfloor$. Its column norms are at most one by orthogonal projection and its fourth singular sum is at most $1/(s_0+1)$. After division by the density of the record list its contribution in (12) is at most $H L^{-1/8}/\delta$. Take $L$ large enough to leave $c/2$. For any fixed $r$, the difference $D_{\le r}-P_D$ satisfies
$$
        \|D_{\le r}-P_D\|_2^2
             \le \|P_D-(P_D)_{\le r}\|_2^2+o(1).                   \tag{14}
$$
Indeed apply best rank-$r$ approximation to $D$ with competitor $(P_D)_{\le r}$, expand around $P_D$ and pair $Z$ with the two rank-$r$ heads at cost $o(1)$. The right side in (14) tends to zero as $r$ grows after the limit because $P_D$ admits the fixed step approximations. The same proof is uniform over smaller ranks when bounding by the corresponding tail of $P_D$.

To conclude, first note that $s_0$ must tend to infinity. If bounded on a subsequence, apply (13) at any larger fixed cutoff $r$ to make the tail cost small, then use (14) with that $r$, contradicting (12). Now take $r$ sufficiently large and fixed. Removing $D_{\le r}-P_D$ and $D_{>s_0}$ in (12) leaves a positive correlation of $D_{(r,s_0]}$ with $UV$, forcing a positive squared mass by the single-endpoint load. This proves (10).

[OPEN] See [record translations](record-translations.md) for a way to force growing multiplicities on an extracted list. No bound on growing pair multiplicities follows from (13) with fixed constants. In particular neither the stronger $o(M^5)$ ordinary octahedron estimate nor the sublinear upper cutoff has been proved when most records have diverging two-output multiplicity. Even in the bounded case escaping bands are possible as far as these estimates show.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_record_projections.py) used 60 tables, 42 with repeated output pairs. They checked (7), the proper colouring on 17,480 large agreements, the prescribed-output loads, 481,421 supported diagonal faces, 48,223 mixed pairs of assignments and 180 exact eighth-power inequalities. The [actual-record checks](code/check_codex_record_classes.py) also evaluated 3,841 positive summands of (2) over their 82 boards, including 23 without the extra edge of the recombination graph. The masks include every prescribed diagonal. Their actual full count (2) is retained in the finite upper comparison. No asymptotic removal or compactness inference follows just from these tests.
