# Rich endpoints of a cyclic shift and a strict half gap for prisms

[PROOF, provisional hand proof for independent checking] This gives a direct fixed-colour implication in a specified orientation. Its only external input is partite tetrahedron removal. It uses no graph extraction theorem or group theorem.

## 1. Statement

Let $T$ be an arbitrary order-$m$ partial Latin table with parts $X,Y,Z$, and $m_\omega$ the number of representations of $(x,y,b)$ of the form
$$
          (x,t,a),\quad(r,y,a),\quad(r,t,b).
$$
Allow degenerate representations. Write $P=m^{-4}\sum_\omega m_\omega^2$. There is an **absolute** $\epsilon>0$ such that
$$
            P\ge1/2-\epsilon                                      \tag{1}
$$
implies $\Omega_q(m^3)$ monochromatic nontrivial matched rectangles in any one prescribed projection in every fixed $q$-colouring of $T$, for all sufficiently large $m$ depending on $q$. The pivot is fixed before counting. One may use $P$ of a sublist to test (1) by monotonicity. A stronger, colour-free intermediate conclusion about ordered paths is given in §2. The subsequent [three-bracket argument §5](three-brackets.md) yields $\Omega(m^4)$ grids at this same threshold using further removal inputs.

Use $Z$ as labels. Write $P_a$ for the partial involution between $X$ and $Y$ supplied by label $a$. All tests require actual paths. Put $Q_i=P_hP_a$ for $i=(a,h)$. As in [two-end overlap §1](two-end-overlap.md), write $R_{ij},C_{ij}$ for the agreement indicators of $Q_i,Q_j$ on rows and columns, and $r_{ij},c_{ij}$ for their respective means. We use the bounds
$$
          \sum_{j=(s,k):\,k\ \text{fixed}} r_{ij}\le1,\qquad
          \sum_{j=(s,k):\,k\ \text{fixed}} c_{ij}\le1,            \tag{2}
$$
and their versions fixing $s$. Prescribing the path's endpoint and one letter determines the other one.

## 2. Three orders and four faces

For a uniform start $x$ on the row part and independent uniform labels $a,h,k$, take the ordered path
$$
                a,h,k\qquad\text{with endpoint }P_kP_hP_a x .
$$
Call this record rich if the closing position at $x$ is occupied with label $s$ and
$$
        \max(r_{ij},c_{ij})\ge\eta,\qquad i=(a,h),\quad j=(s,k).
$$
Here $\eta>0$ is fixed. The same definition applies on the column part. Absent paths are never rich. We consider agreement with any of the three orders
$$
                          (k,h,a),\qquad(h,k,a),\qquad(k,a,h) .
$$
We will prove that at (1), with some fixed $\eta,\epsilon>0$, at least one of the six events (rich and agreement, three orders with either starting part) has probability at least an absolute positive constant.

Here is the transfer to one colour in the original table. At given $a,h,k$ the list of $s$ has size at most $2/\eta$ by (2). Transpose the input if the chosen start is a column. Write the two paths as $P_K U_A$ and $P_A V_K$, leaving $A,K$ as variables and fixing the third letter according to the following table.

| Compared order | Fixed letter | $(A,K)$ | $U_A$ | $V_K$ |
|---|---|---|---|---|
| $(k,h,a)$ | $h$ | $(a,k)$ | $P_hP_a$ | $P_hP_k$ |
| $(h,k,a)$ | $h$ | $(a,k)$ | $P_hP_a$ | $P_kP_h$ |
| $(k,a,h)$ | $a$ | $(h,k)$ | $P_hP_a$ | $P_aP_k$ |

Choose the indicated fixed letter, the place of $s$ on the list, and the colour of the closing cell by averaging. This retains $\Omega_q(m^3)$ triples $A,K,x$ with closing label $s=s(A,K)$.

On independent variables $A,K,p,d$ (two letters and two rows), use the two rows $U_A^{-1}p,V_K^{-1}d$ and two columns $P_K p,P_A d$. Require each position to be actual and of the fixed colour, with actual evaluations, and the two diagonal positions to have prescribed label $s(A,K)$. Each condition reads only three variables. At the original records $p=U_A x,d=V_K x$ all four positions coincide. Every face recovers the root. When both letters are given, invert the available two-step path. When one is missing, first recover $x$ from the other letter and its path endpoint, then use the remaining two-step path at $x$ to determine its variable letter. Thus at least a constant fraction of the $m^3$ face entries must be deleted to destroy the tetrahedra. By [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) there are $\Omega_q(m^4)$ accepted tuples. Equal rows cost at most $m^3$ tuples. Distinct rows imply distinct columns by the common actual label. An ordered rectangle and $A$ determine $p$ from the first row, $K$ from the first column and $d$ from the second row, so the multiplicity is at most $m$. This proves the claimed transfer.

It remains to exclude a sequence with $\liminf P\ge1/2$ and all six events negligible at every fixed $\eta>0$. This sequence formulation suffices for absolute constants, by testing all three constants $1/j$ and taking orders at least $j$ if the assertion fails. On the sequence choose $\eta\downarrow0$ sufficiently slowly to retain negligibility.

## 3. Accounting on the rich list

Each cyclic agreement has unconditional probability $P$ on either starting part. Here is a useful exact conditional form for the first cyclic shift. With $i=(a,h)$ fixed put
$$
              u=P_hP_a x,\qquad z=P_h x,\qquad
              q_i(x)=m_{u,z,a}/m .                               \tag{3}
$$
Use zero for an undefined prefix. Equality of $P_k u$ and $P_aP_k z$ requires exactly that label $k$ give a representation of $(u,z,a)$. Thus $q_i(x)$ is the conditional probability over $k$. Moreover $h$ already gives one representation at this tip. Conversely a tip with a chosen representation labelled $h$ recovers $x=P_h z$. This proves the probability formula by summing (3). On the column start $P_a x$, the two prefix values are interchanged, so the conditional probability there is **the very same** $q_i(x)$. The second shift has the same unconditional probability by rotating the independent letters.

Write $B$ for the list of pairs $(i,j)$ meeting the richness cutoff. The rich masses on the two starting parts are $m^{-3}\sum_B r$ and $m^{-3}\sum_B c$. Each is at most $1-P+o(1)$ by disjointness with cyclic agreement up to negligible error. Reversal gives
$$
                \sum_{i,j}(r+c-1)_+=o(m^3),                      \tag{4}
$$
because $R_{ij}(x) C_{ij}(P_s x)$ implies agreement with the reversed path, and the first indicator already requires $P_s x$ defined. This is [two-end overlap (4)–(5)](two-end-overlap.md). As there, for rich records the row success and the column success at $P_a x$ also have negligible intersection, interchanging $i,j$.

Let $\mu=m^{-3}\sum_{i,j} r c$. The omitted pairs cost at most $\eta$ by (2). Use $r+c-4rc=(r-c)^2+(r+c)(1-r-c)$ and (4). Then
$$
                   P^2\le\mu\le (1-P)/2+o(1).                   \tag{5}
$$
For the first inequality see §4. Hence $P\to1/2$ and $\mu\to1/4$. The rich event and each cyclic event are asymptotic complements, on both starting parts.

The sum over $B$ of $(r-c)^2+(r+c)(1-r-c)_+$ is $o(m^3)$. Therefore we can replace $B$ by a subset $H$ such that
$$
    \sum_{B\setminus H}(r+c)=o(m^3),\qquad
    ij\in H\ \Longrightarrow\ r_{ij},c_{ij}=1/2+o(1)
                                                                   \tag{6}
$$
uniformly. First drop $r+c<1/2$, then use the vanishing deficits on the remaining $O(m^3)$ pairs with slow tolerances. The event of richness with $H$ instead of $B$ still differs negligibly from the complement of each cyclic event. For each fixed $i,k$ there are at most two choices $s$ with $i,(s,k)$ in $H$.

## 4. A spectral equality condition on positions

Index matrices by all $m^2$ positions $e=(x,y)$, including holes. Define the symmetric substochastic matrix $S$ by choosing a uniform letter $a$ and moving to $(P_a y,P_a x)$ when both steps exist. Each entry is zero or $1/m$. Let $B_0$ have entry $1/\sqrt m$ at $(e,b)$ if $e$ carries $b$, zero otherwise, and put $J=B_0 B_0^\top$. With ordinary unnormalized trace and Hilbert–Schmidt norm,
$$
     \|S^2\|_{\rm HS}^2=m\mu,\qquad
     \langle S^2,J\rangle=mP,\qquad
     \|J\|_{\rm HS}^2=\sum_b d_b^2/m^2\le m,                     \tag{7}
$$
where $d_b$ is the number of cells at $b$. Indeed the first identity counts a pair of two-letter paths agreeing at both coordinates, and $\sqrt m(S B_0)_{e,b}=m_{x,y,b}/m$ counts precisely the representations using a single letter. This proves (7) and the Cauchy bound in (5).

At equality in (5), Cauchy implies $\sum d_b^2=(1-o(1))m^3$ and thus $T$ is near-full. Replace $B_0$ by $B_1$ with its nonzero columns normalized to Euclidean norm one. The squared Hilbert–Schmidt cost is $o(m)$ by the degree bound. Then $\Pi=B_1 B_1^\top$ is a projection with $\|S^2-\Pi/2\|_{\rm HS}=o(\sqrt m)$ by (7). Since $S$ is a contraction and commutes with $S^2$,
$$
        \|S\Pi-\Pi S\|_{\rm HS}=o(\sqrt m),\qquad
        \|S B_1-B_1 L\|_{\rm HS}=o(\sqrt m),\qquad L=B_1^\top S B_1.
$$
The second estimate follows by multiplying the commutator by $B_1$. Consequently $\|L^2-I_m/2\|_{\rm HS}=o(\sqrt m)$, by compressing $S^2$ and allowing for the $o(m)$ empty labels.

Write $\lambda=1/\sqrt2$. For all but $o(m)$ rows of the symmetric nonnegative matrix $L$ one entry is $\lambda+o(1)$ and the sum of squares of all others is $o(1)$. Indeed row squared norms converge in mean to $1/2$ and
$$
           \sum_i\sum_{j\ne k} L_{ij}^2 L_{ik}^2
               \le\sum_{j\ne k}(L^2)_{jk}^2=o(m).
$$
Use $\sum_j L_{ij}^4\le(\max_j L_{ij}^2)\sum_j L_{ij}^2$. For clarity put $w_{e b}=m_{x,y,b}/m$ and $\Delta=\{0,\lambda\}$. Replacing $B_1$ by $B_0$ in the approximation to $S B_1$ now gives
$$
    m^{-2}\sum_{e,b}\operatorname{dist}(w_{e b},\Delta)^2=o(1),
    \qquad
    m^{-1}\sum_e w_{e b}^2=1/2+o(1)
                          \quad\text{for almost all } b .         \tag{8}
$$
For the second assertion use the squared column norms of $S B_0$, approximated by those of $B_1 L$ with mean absolute error $o(1)$. The nonzero rows and columns of $L$ involve only nonempty labels.

In particular, for a uniform $i,x$, $q_i(x)$ is close in mean to $\{0,\lambda\}$. The size bias in (3) matters: each $w_{eb}$ occurs $m w_{eb}$ times, so the mean squared distance is bounded by the first quantity in (8). Also for almost all first letters $a$,
$$
                   \mathbb E_{h,x} q_{(a,h)}(x)=1/2+o(1)         \tag{9}
$$
by the second quantity in (8).

## 5. The conditional probability is essentially constant in the start

Let $\bar q_i=\mathbb E_x q_i(x)$ and let $d_i$ be the number of neighbours of $i$ in $H$ divided by $m$, so $d_i\le2$. By (6), replacing the rich event by the complement of the first cyclic agreement and averaging over $x,k$ at fixed $i$ gives
$$
                        \bar q_i+d_i/2=1+o_{L^1(i)}(1).           \tag{10}
$$
The extra constraint comes from the same $x$ and $P_a x$. Complete $P_a$ to a bijection for this sampling only. The mean missing first-step probability is $o(1)$. For a uniform $k$ at fixed $i,x$, the two rich events (with list $H$) each have probability $1-q_i(x)+o_{L^1(i,x)}(1)$, by §3. They use distinct $s$ except on an event of total probability $o(1)$, since a common $s$ means $R_{ij}(x)C_{ij}(P_a x)$ on a rich pair. Counting available letters at every $k$ therefore gives
$$
                     2(1-q_i(x))\le d_i+o_{L^1(i,x)}(1).
$$
Together with (10) this says $\mathbb E_{i,x}|q_i(x)-\bar q_i|=o(1)$, since the negative part of $q_i(x)-\bar q_i$ vanishes in mean. In particular with $G(a,h)=1_{\{\bar q_{(a,h)}>\lambda/2\}}$ we have
$$
        q_i(x)=\lambda G(a,h)+o_{L^1}(1),\qquad
        \mathbb E_h G(a,h)=\lambda+o_{L^1(a)}(1).                 \tag{11}
$$
No symmetry in $a,h$ was imposed.

## 6. The incompatible directed graph

Let $D$ be the complement of the rich event on a row start for $(a,h,k)$. It agrees up to vanishing probability with **both** cyclic agreements. In particular, if $D$ occurs, then except on negligible mass the endpoints for all three cyclic orders coincide, and each rotated path too has a cyclic agreement. By (11), the probability of $D$ with $G(a,h)=0$ is negligible. By the same estimate on the rotated paths, this holds also for $G(h,k)=0$ and $G(k,a)=0$. Consequently
$$
       1/2-o(1)\le\Pr(G(a,h)G(h,k)G(k,a)=1)
             \le\Pr(G(a,h)G(h,k)=1)=\lambda^2+o(1)=1/2+o(1).
$$
Thus almost all directed paths of length two close. In fact for a typical middle vertex $h$, for almost every incoming $a$, almost all of the out-neighbours of $h$ point to $a$. Equivalently for almost every edge $h\to k$, the in-neighbours of $h$ lie up to $o(m)$ exceptions in the out-neighbours of $k$.

To conclude, write $b(h)=\mathbb E_a G(a,h)$. The last inclusion gives $b(h)\le\lambda+o(1)$ in mean positive excess by (11), averaging over $k$ with $G(h,k)=1$. Since the mean tends to $\lambda$, we have $b(h)=\lambda+o_{L^1}(1)$. Now for almost all pairs $a,k$ the density of middle choices $h$ is at least $2\lambda-1-o(1)>0$ by inclusion-exclusion and the two degree estimates. Hence the vanishing count of paths failing to close forces almost every $k\to a$ to be an edge. This contradicts (11) and completes the proof.

The proof gives neither a general positive lower bound for $P$ nor a solution of BES(7,4). Colour counts may depend on the palette even though the threshold does not.

[DATA] [Checker](code/check_codex_cyclic_load.py) on 1,571 full and partial boards tested 95,694 conditional counts, 669,944 face recoveries, 39,507 shared-label intersections and the nonnegative compression inequality. There were 13,096 path records missing the closing cell. No such record was used in the rich mass. The Hilbert–Schmidt stability and the limiting argument are hand proofs.
