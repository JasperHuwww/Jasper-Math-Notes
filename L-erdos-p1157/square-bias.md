# A local six-cycle and two orientations of a matching list

[PROOF, provisional hand proof] We obtain an absolute exponent for [pair charts](pair-charts.md) on every dense label square. Neither the exponent nor the bias threshold needs the density of that square. Two ingredients are a weighted six-cycle estimate and an intersection argument with reversed matching lists. Both apply at subcubic count without a spectral hypothesis.

## 1. Statements

Use the half regime of [half cap §7](half-cap.md). The partial Latin square $E$ has order $n$, $(1/2+o(1))n^2$ cells and $N=o(n^3)$ four-cell sets on at most seven vertices. Write $F,G,H$ for the projections on $XY,XZ,YZ$, lower case for signs and $P_j:A_j\to B_j$ for the matching at $j\in Y$. Put
$$
 d_{jo}=2\mathbb E_{x\in X} F(x,j) f(x,o)h(o,P_j x).
$$
A missing matching value gives zero, and here and below $\mathbb E_{x\in C}$ denotes probability within $C$. Let $S\subseteq Y$ be arbitrary with $\rho=|S|/n\ge\rho_0$ for fixed $\rho_0>0$. Then
$$
             \boxed{\mathbb E_{j,o\in S}d_{jo}^2\le 7/9+o(1).}       \tag{1}
$$
This extends [reverse words (12)](reverse-words.md) even when the projection $G_S$ of the edges labelled in $S$ has large cut discrepancy from the constant $\rho/2$.

Let $K(S)$ be the unsigned reversal count in [probe gains §1](ramsey/probe-gains.md), with full denominator $n^4$. Put $R=1+N/n^2$, $v_*=n/R$. For every fixed $0<e<1-\sqrt{7/9}$ the implication in pair charts holds at the directed exponent of probe gains,
$$
 \Gamma(e)=\frac{21(e/.18)^2}{20000(21+4\log(.18/e))},\qquad
       R=O(v_*^{\Gamma(e)})\quad\Longrightarrow\quad
                    \liminf K(S)>0 .                               \tag{2}
$$
In particular $e=.118$ gives the sufficient condition $N=O(n^{2+1/51001})$. The constant in the lower bound for $K(S)$ can depend on $\rho_0$. These conclusions do not exclude every dense graph of bad pairs or prove a strict bound on the density of $E$.

## 2. A row localization

Set $B=G_S$. After any subsequence extraction we may pass to a further subsequence and use the bounded kernel $B^{\rm c}$ and the row partitions $\mathcal P_b$ of [relative pair charts (1)](relative-pair-charts.md). Explicitly $\|B-B^{\rm c}\|_\square=o(1)$ in probability normalization, and for $C\in\mathcal P_b$ put
$$
 m_C=|C|/n,\qquad p_C(z)=\mathbb E_{x\in C}B(x,z),\qquad
 a_C=\mathbb E_z p_C(z).
$$
Then $\sum_C m_C\mathbb E_{x\in C,z}|B^{\rm c}(x,z)-p_C(z)|$ tends to zero as $n\to\infty$ then $b\to\infty$ in iterated limsup. Only boundedly many parts occur at each fixed $b$. We use $o_{\rm it}(1)$ for this convergence. The construction from nested cut approximations is recalled in [two-path count §2](two-path-count.md).

For a fixed positive-size class put
$$
 d^C_{jo}=2\mathbb E_{x\in C} F(x,j) f(x,o)h(o,P_j x).
$$
At each fixed depth, in absolute mean with class weights $m_C$,
$$
      a_C=\rho/2+o(1),\qquad d^C_{jo}+d^C_{oj}=o_{L^1(S^2)}(1).
                                                                    \tag{3}
$$
The first estimate is the cut of $F$. For the second, expand $f(x,o)=2F(x,o)-1$. The two terms with both incidences cancel by the flip at $x$ up to vanishing error. For the single-incidence term, fix $j$, use the cut of $h$ against the symbols $P_j(C\cap A_j)$ and take the absolute mean over $o$ by testing with the sign of that sum. Average over $j$. Parts of vanishing size at a fixed depth may be ignored before sending the depth to infinity. In particular skew holds within the localized row law, even though no uniform claim over individual labels is being made.

## 3. Weighted six-cycles

Draw a class $C$ with probability $m_C$, independent $x_1,x_2,x_3$ uniform in $C$, and independent $z_1,z_2,z_3$ uniform in $Z$. Use the six positions $(x_i,z_i),(x_{i+1},z_i)$ cyclically, requiring $B$ at every position. Give the array weight
$$
        \prod_{i=1}^3 w_C(z_i),\qquad
        w_C(z)=1_{\{p_C(z)\ge\delta\}}/p_C(z),
$$
with zero on the omitted part and $0<\delta<1$ fixed until after both limits. Denote the resulting measure by $\mu$ and write $j_e$ for the real label at a slot $e=(x,z)$. For two slots define
$$
  h_e(s)=f(x,s)h(s,z),\qquad
  \xi(e,e')=h_e(j_{e'})h_{e'}(j_e).
$$
The following estimates are for the unnormalized integrals. The second holds for every two disjoint formal edges of the cycle:
$$
 \begin{split}
 \int 1\,d\mu
     &=(\rho/2)^3+O(\delta)+o_{{\rm it},\delta}(1),\\
 \int \xi(e,e')\,d\mu
     &=-(\rho/2)^3\sum_C m_C\mathbb E_{j,o\in S}(d^C_{jo})^2
                      +O(\delta)+o_{{\rm it},\delta}(1).             \tag{4}
 \end{split}
$$

To prove this, in the second integral keep the factors of $B$ at $e,e'$ and their labels. In the first integral keep no slots. Replace every other factor of $B$ by $p_C$.

* For the cut error fix the class at fixed depth. If slots were kept, sum over their labels $j,o$ first. Each kept edge is a matching, so in these variables its symbol is a partial injection of its row, and its contribution to $\xi$ is a function of its own row for fixed $j,o$. For a replacing edge the two endpoints now belong to distinct free variables. None of the other factors joins the same two variables. Indeed contracting two disjoint edges of a simple six-cycle gives a simple four-cycle. Thus the cut error of $B-B^{\rm c}$ applies after fixing the other free variables and pulling the endpoint weights through partial injections. The normalizations agree: a row and symbol integrated over $C\times Z$ with a kept incidence become a row and label over $C\times Y$ with a domain restriction. Any factors $1/m_C$ for tests on $C$ are harmless at fixed depth, discarding tiny parts first. With no kept slots the same argument uses the original simple cycle.
* For the $B^{\rm c}-p_C$ error sum back over the labels before bounding in absolute value, or use the original independent variables. The absolute cost per replacement is at most $\delta^{-3}$ times the row approximation error in §2. There is no reciprocal class mass on this error.

With no kept slots the new integral is the class average of $(\mathbb E_z w_C p_C^2)^3$, which gives the first line. With two kept slots the two corresponding symbols are distinct formal variables. Their other incidence contributes $p_C$, cancelling each reciprocal weight apart from the cutoff. The third symbol contributes $\mathbb E_z w_C p_C^2=a_C+O(\delta)$. The two remaining edges are independent given $C$. Dropping each cutoff costs at most $\mathbb E_z p_C 1_{p_C<\delta}\le\delta$ since its own incidence was kept. The integral on the independent pair without these cutoffs is
$$
        \frac{\rho^2}{4}\mathbb E_{j,o\in S}d^C_{jo}d^C_{oj}.
$$
This and (3) give (4).

Every six-cycle has $\prod_{e<e'}\xi(e,e')=1$, since each vertex occurs twice and $h_e(j_e)=1$. This even allows repeated values. For each adjacent pair $\xi=-1$ except for vanishing mass at fixed depth and cutoff by the angular flips, with the other three coordinates free. Consequently at least one of the nine disjoint pairs has $\xi=+1$ off these errors. Apply (4), use $\sum_C m_C d^C=d$ and Jensen, and then let $\delta\downarrow0$. This gives
$$
   (\rho/2)^3 \le \frac92(\rho/2)^3
                      (1-\mathbb E_{j,o\in S}d_{jo}^2)+o(1)
$$
in the limiting inequality, proving (1). All uses of a fixed lower bound on $\rho$ precede taking the final limit.

## 4. Two orientations of the same list

We isolate the counting step. Let $L$ be a directed $0,1$ mask on $S^2$. Suppose
$$
  D=1-L,\qquad \mathbb E_{i,o\in S}D(i,o)D(o,i)=o(1),\qquad
  \mathbb E_{j,o\in S}A(j,o)\gg1,\quad A(j,o)=L(j,o)L(o,j).
                                                                    \tag{5}
$$
Here $1-L$ is taken on $S^2$. We claim that the first path of [pair charts (5)](pair-charts.md) occurs $\Omega(n^5)$ times. Its cells are
$$
         xju,\quad you,\quad yiz,\quad xdz,\quad rit,\quad rov
$$
and its marks are $H(j,v)H(d,t)L(j,o)L(i,o)L(o,d)$. All labels lie in $S$. We require neither $F(x,o)=0$ nor $H(o,z)=0$.

At fixed $x,y,r,r'$ make a list of slots $(o,j)$ given by
$$
       xju,\quad you,\quad A(o,j)=1,\quad
      F(r,o)H(j,P_o r)=F(r',j)H(o,P_j r')=1.                      \tag{6}
$$
Each list is a matching. It is also available reversed at $(y,x,r',r)$. The sum of lengths is $\Omega(n^5)$: at typical $o,j$ the common symbol has $(1/4+o(1))n$ choices, and each of $r,r'$ has the same number independently, by the common-neighbour estimate in $H$. Each $(o,j)$ has load at most $n^3$.

Use ordered pairs of slots $(o,j),(i,d)$ in a list. A forward success is $L(i,o)L(o,d)=1$. A reverse success is $L(d,j)L(j,i)=1$ in the reversed list. Write $T$ for the total number of ordered pairs and $U$ for the total number of forward successes. The number of reverse successes equals $U$. On summing the two union bounds for failures,
$$
     2T-2U\ \le\
        \sum_{\rm pairs}\big[D(i,o)+D(d,j)+D(o,d)+D(j,i)\big].
$$
The first two terms together contribute at most $T+o(n^6)$ by interchanging slots and (5). Indeed at each list either coordinate of a slot is injective, so each prescribed ordered pair of first coordinates or of second coordinates costs at most one pair per list. In the last two terms exchange slots in the second summand alone. The result is at most
$$
               T-\sum_{\rm pairs} A(o,d)+o(n^6).
$$
Here the same load bound applies to mixed coordinates. Thus
$$
                        2U\ge\sum_{\rm pairs} A(o,d)-o(n^6).        \tag{7}
$$
The right hand side is $\Omega(n^6)$ by the [sampled list lemma](marked-octahedra.md) on $A$. For its normalization sample $n$ lists independently from the $n^4$ indices. A given edge has one-draw probability at most $1/n$, so the expected distinct edge count is $\Omega(n^2)$. With positive probability one gets that many edge-disjoint triangles on the two label parts and the part of sample indices, keeping $A$ between the label parts. Triangle removal gives $\Omega(n^3)$ triangles, each a tested cross. In expectation the sampling multiplier is $n^{-3}$. This proves the claimed order in (7).

Drop $r'$ at cost at most $n$. The remaining $r$ supplies $v=P_o r$ and $t=P_i r$, with both required $H$ tests. This proves the claim. In particular it uses triangle removal on just one cross and never asserts that two reciprocal crosses can be inserted independently.

## 5. Applying the directed filter

Take $L(j,o)=1_{\{d_{jo}\le1-e\}}$ and suppose $K(S)=o(1)$. The first part of (5) follows from skew. By (1) and $1-e>\sqrt{7/9}$, a positive fraction of $S^2$ has $|d_{jo}|$ bounded below $1-e$ by a fixed margin. By skew again, this gives the second part of (5). The cut of $d$ is small, so on every positive rectangle in $S^2$ the filter retains a fraction at least $1-1/(2-e)-o(1)$, as in pair charts (3).

Under the rate in (2), [probe gains §§2,4, case 3](ramsey/probe-gains.md) gives the unmasked triangle comparison on the directed filter. This step uses both active tests from $K(S)=o(1)$. It does not use any of the new counts of §§2–4. In particular it precedes the choice of a first path. Duplicate the first path just obtained over $x,o,t$ as in pair charts §3. Apply the 18 insertions and then the odd chain of pair charts §§4–5 verbatim. The only required initial marks are exactly those retained in §4 and their copies, and the later label insertions use only the positive rectangular density bound. Thus the contradiction proves (2).

## 6. Finite checks

[DATA] [Exact tests](code/check_codex_square_bias.py) counted 10,883 cycle parities and 200,124 weighted terms in 288 projections at nonadjacent pairs, allowing repeated values and zero columns. The projections compare the expressions **after** replacement with the independent-pair sums, retaining the cutoff. The contracted graphs are simple four-cycles in all nine cases. On 52 partial cyclic boards the tests also checked the reversal and the finite union bound underlying (7) on 46,410 nonempty lists and 185,083 ordered pairs, allowing arbitrary simultaneous failures at both orders and retaining their charges.

For the numerical comparison put $x=.18/.118$. The rational tests give $(1-.118)^2>7/9$ and
$$
          \frac{21}{20000\,x^2(21+2(x-1/x))}>\frac1{51000}.
$$
Use $\log x\le(x-1/x)/2$ for $x\ge1$. The cut and removal steps are hand arguments.
