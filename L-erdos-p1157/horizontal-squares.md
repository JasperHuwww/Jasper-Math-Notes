# A horizontal graph for arbitrary square marks

[PROOF mod LIT, provisional hand proof for independent review.] This uses [central sampling](central-sampling.md), [private central tests](central-private.md) and [central cap](central-cap.md). In particular the external inputs include the three-direction inverse theorem, [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2), in addition to ordinary $U^3$ inversion and hypergraph removal. All counts here concern a **single prescribed** matching orientation.

## 1. A two-point problem and the claimed equality

Fix an odd prime $p$. Set $V_m=\mathbb F_p^m$, $Z_m=\bigwedge^2 V_m$ and
$$
      G_m=V_m\times Z_m,\qquad
      (r,z)(s,w)=(r+s,z+w+r\wedge s).
$$
Define the simple undirected graph $\mathcal H_m$ on $G_m$ by
$$
       (r,z)\sim(s,w)
            \quad\Longleftrightarrow\quad r\ne s,\quad w-z=r\wedge s. \tag{1}
$$
In group terms the allowed right steps are $(h,0)$ with $h\ne0$. Let $\lambda_m$ be its maximum independent fraction, and $\lambda_p^\infty=\inf_m\lambda_m$. Restricting to left translates of smaller coordinate groups proves monotonicity.

Consider arbitrary sequences of finite groups of exponent $p$ and class at most two, and arbitrary marks $0\le f\le1$ with
$$
                 \mathcal T(f,f,f,f)=o(1)
$$
in the notation of central cap. Then
$$
                      \limsup\mathbb E f\le\lambda_p^\infty
                                                \le\frac1{p+1}.     \tag{2}
$$
The first bound is attained in the limit by marks on $G_m^2$. In fact (1) of central cap holds with $1/2$ replaced by $\lambda_p^\infty$. Consequently the positive-density square assertion at this fixed prime is equivalent to $\lambda_p^\infty=0$.

For the lower direction take a largest independent set $I$ in (1). Mark
$$
               ((i,u),(j,v))\quad\text{if}\quad(i-j,2(u+v))\in I.  \tag{3}
$$
Its mean is $\lambda_m$. The two crossed cells $(xg,y),(x,yg)$ with projected step $h$ give indices $r_+=i-j+h$ and $r_-=i-j-h$. Their second readings differ by
$2(i-j)\wedge h=r_-\wedge r_+$. Thus they cannot both be marked unless $h=0$. The entire count is at most $p^{-m}$. This calculation concerns the two crossed positions.

## 2. Sparse finite graphs with independent incident differences

Call a finite simple graph $J$ admissible here if it has an assignment $(r_i,b_i)\in G_m$ at its vertices taking edges to (1), such that
$$
             (r_j-r_i)_{j\sim i}\ \text{is linearly independent}
                                      \quad\text{for every }i.       \tag{4}
$$
We can require at least one edge. Write $\alpha(J)$ for the independence number. Then
$$
              \inf_{J\ {\rm admissible}}\frac{\alpha(J)}{|J|}
                           =\lambda_p^\infty .                    \tag{5}
$$
Indeed left-translate any independent set of $\mathcal H_m$ uniformly before pulling back to $J$ to see one inequality.

For the other fix $\lambda_p^\infty<a<1$. Choose $k$ with $\lambda_k<a$ and $a'$ strictly between these numbers. Uniformly in large $m$, every set of density at least $a'$ has horizontal edge probability at least $\xi>0$. To see this send $(r,z)$ in $G_k$ to
$$
                 g_0\,(Lr,(\bigwedge^2 L)z)
$$
for a uniform linear map $L:V_k\to V_m$ and independent uniform $g_0\in G_m$. The mean pullback density is at least $a'$. With probability at least $a'-\lambda_k$ it beats $\lambda_k$ and contains an edge. For each fixed edge the first image is uniform independent of $L$, and its horizontal step is uniform including zero. The zero step costs at most $p^{-m}$. Union over the fixed edge list proves the claim.

On $N=|G_m|$ vertices draw $\lceil D N\rceil$ independent uniform horizontal edges excluding the zero step. With $D$ sufficiently large in terms of $\xi$, the union bound $2^N(1-\xi)^{\lceil DN\rceil}$ precludes an independent set of density $a'$ with probability tending to one. At any one vertex the incident count has law $\operatorname{Bin}(\lceil DN\rceil,2/N)$, and given its count the differences to the sampled neighbours are independent uniform nonzero vectors in $V_m$. For fixed count their dependence probability tends to zero, and the counts are tight. Thus in expectation only $o(N)$ vertices fail (4), counting repetitions as failures. Isolate these vertices, discard any repeats and retain the whole vertex set. The independence number increases by at most the number isolated. This gives (5).

## 3. Realizing all vertices and edges

Work on one of the charts in private central tests §2, with projected differences $U$ and central subspace $Z'$. Use $B$ for the actual alternating cocycle. Fix $J$ with (4). Choose independent uniform $a,b$ in the two projected translates, a uniform linear map $L:V_m\to U$, and write
$$
       d_i=Lr_i,\qquad e_i=(B\circ\textstyle\bigwedge^2 L)(b_i).
$$
Here $B$ also denotes the induced linear map from the exterior square. Choose independent uniform $u,v,t_i\in Z'$ for all vertices. Form the rows and columns
$$
 \begin{split}
      X_i&=(a+d_i,\ u+t_i+B(a,d_i)),\\
      Y_i&=(b-d_i,\ v-t_i+2e_i-B(b,d_i)).
 \end{split}                                                       \tag{6}
$$
For each edge $ij$ the cells $(X_i,Y_j),(X_j,Y_i)$ have equal group label. Indeed after removing the left translates $(a,u),(b,v)$ put $R_i=(d_i,t_i)$ and $C_i=(-d_i,-t_i+2e_i)$. Then
$$
 C_j=C_i(R_i^{-1}R_j)^{-1}
                  \quad\text{since } e_j-e_i=B(d_i,d_j).
$$
The square at this edge has the ordinary chart law with matched endpoints $(X_i,Y_j),(X_j,Y_i)$ and crosses $(X_i,Y_i),(X_j,Y_j)$. The projected step is uniform by (4), its central part is uniform by the two independent $t$'s, and both starts are uniform independent of the step by the independent left translates. The central $t_i$ are **independent per vertex**, even if the $r_i$ satisfy relations. This is possible because only the projected part enters the cocycle.

For a mark $H$ let $\mathcal J(H)$ denote the expectation of the product on all $|J|+2|E(J)|$ cells in (6), the diagonal positions and both off-diagonal positions of each edge. We will need them all at once.

## 4. Chart counting lemma for the whole graph

Suppose on a fixed positive fraction of projected cells a bounded-complexity test indicator $H$ of central cap §1 has mean at least $\rho>0$. Let an unrelated arbitrary mark have vanishing square count. There are charts on a subsequence as in private central tests §7 where that count still vanishes, and
$$
                       \mathcal J(H)\ge \beta_J(\rho)>0             \tag{7}
$$
with lower bound independent of test complexity and active fraction. The same extra sampling protections as in §7 there are available. Here $|V|\to\infty$ is assumed.

We give the modifications in detail. Run the iteration in private central tests §§2–5, replacing the square comparison by (6). In each new projected grid use $a,b,L$ in that grid. Then the $B(a,d_i),B(b,d_i),e_i$ in (6) belong to $K$ of central sampling §4. Every shifted argument of a unary or quadratic is therefore eligible for (7) of that note. Compare with the additive model dropping these corrections and fixing the label offset at the projected grid origin. On that model, taking a single fixed accepting pattern of the local test would lose a complexity factor. Instead retain the whole bounded indicator expansion (1) of private central tests. Its ideal version is still an indicator when obtained by evaluating its truth table on the shifted label reading. The single-cell comparison gives mean at least $\rho/4$ on the new chart.

The ideal graph average is bounded below using (3) of central sampling with starting pair $((a,u),(b,v))$ in chart coordinates and parameters $(L,(t_i)_i)$. All shifts $(d_i,t_i;-d_j,-t_j)$ are homomorphisms from the parameter space. Thus the positive additive bound depends on $\rho,J$ alone. The transfer back to the original chart for the unrelated vanishing mark still uses only the single-square law, exactly as in private central tests §3.

For the analytic comparison condition on the projected data. Ignoring constants, use the independent central variables
$$
             w=(u+v)/2,\qquad z_i=(u-v)/2+t_i .
$$
Each vertex contributes row and column forms $w+z_i,w-z_i$ and a label $2z_i$. Each edge contributes just one label $z_i+z_j$. At a repeated argument the projected axis value is identical, and in the actual chart the argument is identical too, by the edge equation. Thus the common atom collapse in private central tests §4 works. Each different form is controlled by $U^3$ against the others and a quadratic phase. The following directions in the variables $w,(z_i)$ verify this. Omitted coordinates are zero.

* For $w+z_i$ use the unit direction of $w$, the unit direction of $z_i$ and the direction $w=z_i=1$. The last direction kills $w-z_i$. Change the last sign for the other target.
* For $2z_i$ use the unit direction of $z_i$, the direction $z_i=1,w=1,z_j=-1$ for every $j\ne i$, and the direction $z_i=1,w=-1,z_j=-1$ for every $j\ne i$.
* For $z_i+z_j$ use the two separate unit directions of $z_i,z_j$, repeating one to eliminate quadratics.

Each direction changes the target by a nonzero scalar and together they annihilate every other form at least once. This gives exactly the estimate needed for smoothing the common atoms. The number of terms is bounded in a pass, and the smoothing accuracy is chosen after that number.

The energy increment uses one original unary replacement at a time, before expansion into atoms. With $q=|J|+2|E(J)|$ slots there are at most $3q b^q$ replacements in each law for length $b$. If the actual graph average is below one quarter of the additive bound, one replacement has a discrepancy bounded below in terms of $J,b,\rho$. After expanding only the original local quadratic weights, the same directions give (3) of private central tests with the partner now the **product** of the other occurrences on that form. For a row at $i$, these occurrences belong to columns indexed by $\{i\}\cup N(i)$. At fixed projected row the projected columns $b-d_j$ on this list are independent uniform by (4), since $b-d_i$ is uniform independent of the differences. The same holds for columns. For an edge label the two projected rows are independent uniform conditional on the projected label $a-b+d_i+d_j$, since their difference is uniform independent of the first row and label. A diagonal label has no partner. Consequently the whole list of partners can be frozen per projected axis while retaining the same success fraction. Add a mesh of this one product to the common partition and a detecting quadratic to the private list. The increment and termination are as before. This proves (7).

## 5. A single residual at any vertex

Against the full product of the $H$ slots a single residual at $(X_i,Y_i)$ is controlled by its plus box norm, with cost at most $b^q$ for expansion length $b$. To verify this, take the three directions in the following table, using the same value in the last column for **all** $j\ne i$.
$$
\begin{array}{c|rrr|rr}
 &w&z_i&z_j& w+z_i & w-z_i\\ \hline
 1&1&0&0&1&1\\
 2&1&1&-1&2&0\\
 3&-1&1&-1&0&-2
\end{array}
$$
Each unary argument in §4 is annihilated in at least one of the three rows, including the row, column and label of the tested vertex itself. Three Cauchy–Schwarz differences eliminate the phases, and the last two columns give the plus norm since $p$ is odd. Translations in the residual do not matter. This verifies the asserted estimate also when the projected data are held fixed.

## 6. The relative bound

Fix $J$ and put $\sigma=\alpha(J)/|J|>0$. Suppose (1) of central cap fails with $\sigma$ replacing $1/2$. As in §§3–4 there, select a positive fraction of projected cells with excess at least $\eta>0$. The projection dimension must grow after passage to a subsequence by ordinary additive counting at projected step zero. In each selected cell use the initial test and the coarse and fine conditional expectations $M,N$ of the true field $f$ given there. Take $H=1_{\{M\ge\sigma+\eta/2\}}$ of cell mean at least $\eta/2$. First fix $\beta=\beta_J(\eta/2)$ from (7). Choose $\omega$ and then $\tau(b)$ in (2) of central cap so that
$$
 |J|(\omega+b^q\tau(b))+
        2|E(J)|\sigma^{-2}(\omega+\tau(b))<|J|\eta\beta/4.
$$
Apply (7) to these cells after pigeonholing the length bound $b$, preserving the errors (2) of central cap up to $o(1)$ as in its §4. Write $D$ for the product of all $H$ indicators in (6), and $f_i=f(X_i,Y_i)$.

At every edge, positivity and the two matched replacements from central cap give
$$
          \mathbb E D f_i f_j\ \le\ \mathcal T(H,H,f,f)
                   \le 2\sigma^{-2}(\omega+\tau(b))+o(1).           \tag{8}
$$
Indeed $D$ includes both required matched indicators, and (6) has the true single-edge law. At every vertex §5 gives
$$
           \mathbb E D f_i\ \ge\
                 (\sigma+\eta/2)\mathbb E D-\omega-b^q\tau(b)-o(1).
$$
For numbers $f_i\in[0,1]$ one has $\sum_i f_i-\sum_{ij\in E(J)}f_i f_j\le\alpha(J)$, by independent rounding and deleting one vertex per remaining edge. Multiply by $D$ and integrate. The last two estimates contradict $\mathbb E D\ge\beta$ and the choice of tolerances. This proves the relative cap at $\sigma$. Take (5), choosing a single finite graph for each desired slack **before** choosing the other constants.

## 7. The spectral inequality

Use the normalized horizontal operator including the zero step. In the frequency $\xi\in Z_m^*$ in the second coordinate it has matrix kernel $e_p(\xi(r\wedge s))$ on the first coordinate, with uniform probability normalization. This matrix is self-adjoint. Its square has kernel the indicator of $r-s$ lying in the radical of the alternating form. Thus the square is $p^{-d}$ times projection onto functions constant on radical cosets, where $d$ is the rank. Every nonzero $\xi$ has $d\ge2$ and the zero block is averaging. Hence the least eigenvalue is at least $-1/p$. For an independent set of density $x$,
$$
                     x p^{-m}\ge x^2-x(1-x)/p.
$$
It follows that $\lambda_m\le(1+p^{1-m})/(p+1)$, proving (2).

The proof provides no decay to zero for a fixed prime. The thresholds are asymptotic in group size with the prime fixed. The dependence of the chart argument on $p$ precludes taking $p$ to infinity in the same bound without separate work.

## 8. Finite checks

[Finite checker](code/check_codex_horizontal.py). For a small explicit instance of (4), use the five-cycle of vectors
$$
          0,\quad (1,0),\quad (0,1),\quad (0,2),\quad (1/2,1).
$$
Their consecutive wedges sum to zero and the two differences at each vertex are independent at every odd prime. Obtain the second coordinates by cumulative sums of consecutive wedges. For primes $3,5,7,11$ the checker verified 10,000 edge equalities in (6), 84 full finite projection laws, 824 tests of Cauchy–Schwarz directions including complete graphs up to 12 vertices, and 17,748 two-step character kernel identities. The reverse implication was checked on all 17,496 nonzero-projection moves in the order-27 example. A reversed sign failed on 11,664 of them. Replacing $2e_i$ in (6) by $e_i$ failed in 3,090 edge tests. The checks are local and do not certify the limiting argument.

[Horizontal pencils](horizontal-pencils.md) gives a strict improvement to the last inequality of (2).
