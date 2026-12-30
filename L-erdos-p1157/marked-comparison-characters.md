# A marked three-variable test

[PROOF, provisional hand proof] This strengthens [comparison characters (1)](comparison-characters.md) to arbitrary positive-density subgraphs of the second block. We retain the half-regime, $N=O(n^2)$ and the aligned one-quarter endpoint, with label cut $I,J$ as there. The extension requires a different localization. For example, on a sparse portion of a positive-density mark the degree estimates on the full block do not apply.

## 1. Statement

Let $B(y,z)$ be any dense mark in the block $X_0,J,Z_0$ and let $k(y,z)$ be its label. For any dense $I_0\subseteq I$,
$$
 \boxed{\quad\liminf_n
   \mathbb E_{\mathcal R}1_{\{\mathcal R\subset B\}}
     \left(\mathbb E_{i\in I_0}
           \prod_{(y,z)\in\mathcal R}q_i(k(y,z))\right)^2>0 .\quad}   \tag{1}
$$
The two rows and two symbols of $\mathcal R$ are independent uniform on their local parts, $q_i(k)=2D(i,k)-1$. All local parts here have size $(1/2+o(1))n$. Zeros are used outside the mark. The statement is uniform over the choices at fixed positive lower densities along the sequence. Either choice of label half is permitted.

Suppose (1) fails on a subsequence. The proof of rectangle characters §3 on the proper products carries over unchanged, using this $B$ throughout the fourth moments. Thus in mean over the four first corners the matrices
$$
                  B(y,z)\prod_{b\in S} q_b(k(y,z))
$$
have cut norm $o(1)$ for every nonempty proper subset $S$ of the four positions. Use the first block $X_1,I,Z_0$ with all its labels in $I_0$ retained and the rest deleted from the mark, and the records (2) of comparison characters. In supplying them restrict $x,p$ to
$$
             Y_*=\{y\in X_0:b(y):=\mathbb E_{z\in Z_0} B(y,z)\ge b_0\}
$$
for $b_0>0$ fixed sufficiently small. This is the row restriction of [paired boxes §2](paired-boxes.md), so there are $\Omega(n^4)$ records. The test labels $j$ in these records range over $J$ and need not give a marked cell in $B$ at $x$ or $p$.

Take the same slowly vanishing comparison thresholds as in comparison characters §2. Use $r_{io}=2U_{io}-1$, $s_{io}=2V_{io}-1$ for the resulting signs on $X_0,Z_0$. Suppress $t,u$ in the notation. Write
$$
    H_i(y)=1_{\{y=T_j t\text{ for some }j\in R_i\}},\qquad
    Q_{io}(k)=q_i(k)q_l(k)q_o(k)q_{l'}(k).
$$
In a fixed fibre distinct record labels give distinct seed rows. At every common seed of $i,o$ the label $j$ is common as well. Except for vanishing mass in full denominators, $r_{io}=+1$ on common seeds. The whole-vector comparison on $r_{io}=+1$, and both estimates in comparison characters (4), remain in force. We do not yet have a character identity or a balance estimate.

## 2. Jensen on the seed rows

Define
$$
    d_{io}(y)=\mathbb E_z B(y,z)Q_{io}(k(y,z)),\qquad
    a_{io}(y)=\mathbb E_z B(y,z)s_{io}(z).
$$
All averages on $y,z$ use the local parts. For a parameter $(t,u,i,o)$ write $K$ for the fourfold common neighbourhood in $J$. By the proper product bounds,
$$
     \left\|16\mathbb E_z B(y,z)1_K(k(y,z))-b(y)-d_{io}(y)
                                                       \right\|_1=o(1)
$$
in parameter mean. Here and below a mean over parameters uses the full denominator $n^4$, with zeros on undefined parameters. The same replacement against the two rectangles of sign disagreement gives
$$
 \mathbb E_{y,z} B(y,z)(1+Q_{io}(k(y,z)))1_{\{r_{io}(y)\ne s_{io}(z)\}}
                            =o(1)                                  \tag{2}
$$
in mean by the comparison along $K$.

We have the signed lower bound
$$
            n^{-4}\sum_{t,u,i,o}\mathbb E_y H_i(y)H_o(y)d_{io}(y)
                                     \ge-o(1).                       \tag{3}
$$
Indeed at fixed $t,u,j$ put $y=T_j t$, let $m$ count its records and $m(k)$ count the records with $D(i,k)D(l,k)=1$. On summing the previous replacement over common seeds the required comparison is between $\mathbb E_z B(y,z)m(k(y,z))^2$ and $b(y)m^2/16$. Now
$$
        \mathbb E_z B(y,z)m(k(y,z))=b(y)m/4+e(t,u,j),\qquad
                             \sum_{t,u,j}|e(t,u,j)|=o(n^4).
$$
For each individual record its error is the sum over labels $k$ at that $y$, weighted by the mark, of $D(i,k)D(l,k)-1/4$, divided by $|Z_0|$. This tends to zero in absolute mean on independent $y,i,l$ by two cut replacements at fixed $y$. For instance, for the first fix $l$ and choose the sign in $i$ after the label sum. The second uses the same cut with no $l$ factor. A specified $y,i,l$ has at most $n$ lifts since $j$ gives $t=P_j y$, $a=T_i t$ and $u=P_l a$. This proves the error assertion. The tangent inequality $m(k)^2\ge(m/2)m(k)-m^2/16$ gives the comparison after summing, proving (3).

## 3. Compact functions on the common seeds

Call a family of functions on $X_0$ compact here if it has a bounded-size $L^1$ net at every fixed accuracy uniformly in the orders. A bounded kernel acting on the unit ball has this property by its Hilbert–Schmidt bound. In particular both $a_{io},d_{io}$ are in such families. For $d$ the input vector is on $J$, and at fixed $y$ each label occurs at most once. The same holds for integrals in the opposite direction. We use closure of uniformly bounded compact families under products and Lipschitz functions. In
$$
          \mathbb E_z B(y,z) w(z) Q_{io}(k(y,z))                    \tag{4}
$$
one may take $w$ from any uniformly bounded compact family. First approximate $w$ in $L^1$, costing at most the approximation error uniformly in $y$, then use one bounded kernel per approximant.

We will use the following one-sided consequence of the fixed-strip argument. Let $0\le L_{io}(y)\le C$ be in a compact family, and suppose its integral outside $\{r_{io}=+1\}$ is negligible in parameter mean. Then
$$
              n^{-4}\sum_{t,u,i,o}\mathbb E_y H_i H_o L_{io}=o(1).
                                                                    \tag{5}
$$
Otherwise a positive mass of pairs has a positive fixed seed integral. Both the common seed size and the level to retain can now be fixed. Take a net sufficiently precise to keep a positive fraction of those seeds above half the level, and to have arbitrarily small fixed mass of false inclusions outside $\{r_{io}=+1\}$. This is precisely [pair face residuals §4](pair-face-residuals.md), (8) and the following strip argument, with the retained number of seeds as its lower bound. Equivalently one may run comparison components §§5–6 on that strip. The small error is chosen after the positive seed threshold and before the finite net size. This argument also works after fixing a typical fibre on which the uniform record errors of (4) of comparison characters and the reference seed transport hold in mean. Alternatively we only use (5) before making any such choice.

For brevity put $r=r_{io},s=s_{io},d=d_{io},a=a_{io}$. Positivity of $1+Q$ and its upper bound two in (2) give
$$
                        \|(d-ra)_+\|_1=o(1)                       \tag{6}
$$
in mean. Indeed the mass on a row is $b+d$ and the capacity with $s=r(y)$ is $b+ra$. Thus $(d+a)_+$ is compact and negligible where $r=-1$. By (5) it is negligible on common seeds as well. On these seeds $r=+1$ up to vanishing measure, so $(d-a)_+$ is negligible there by (6). Hence $d_+$ is negligible on seeds. By (3) so is $|d|$, and the two inequalities give
$$
                       \mathbb E H_i H_o (|d|+|a|)=o(1) .          \tag{7}
$$
In (7) include the parameter average. Finally the weighted **row** error in the character identity is bounded by
$$
 \mathbb E_z B\,1_{\{Q\ne rs\}}
    \le |a|+|d|+ \mathbb E_z B(1+Q)1_{\{r\ne s\}}.                \tag{8}
$$
Indeed the exact expression is $(ra-d)/2$ plus the last term. Thus a compact upper bound, plus negligible error, is available in (8). No uniform distribution of the mark in the block was used.

## 4. A fixed strip seen by all the compact tests

Choose a sequence of fibres $t,u$ with $\Omega(n^2)$ records and vanishing mean errors from (2),(7), the whole-vector thresholds, the common seeds and comparison characters (4). The direct seed identity of comparison components (5) holds in fibre mean too. Remove the records of high $(v,w)$ multiplicity as in comparison characters §2. We still have positive density and maximum such multiplicity $o(n)$. This only decreases the seed masks. From now on (5) holds **within this sequence of fibres**, even for new compact families chosen on the sequence: otherwise at fixed seed excess choose a reference $o$ with enough good records and small reference error inside the fibre, then apply exactly the same net and fixed-strip argument. All errors needed after this choice are controlled by the indicated fibre means. In particular (5) is available when the functions are built using a new row set common to the fibre.

Use the bipartite graph of the remaining seed indicators $H_i(y)$ with the column mark $Y_*$. Take a cut limit $W$ after separate rearrangements of $i,y$, with the mark in the first partition. Thus $W$ has positive integral and is supported in the marked columns. There are constants $\alpha,\delta>0$ such that for every sufficiently small fixed $\epsilon>0$ we can choose a strip $Y\subseteq Y_*$ and a set of indices $P$ with
$$
          |Y|\ge\alpha n,\qquad |P|\ge c_\epsilon n,\qquad
          \mathbb E_y H_i(y)\ge\delta\quad(i\in P)
$$
where $c_\epsilon>0$ can be very small. We use $o_\epsilon(1)$ for errors tending to zero at fixed $\epsilon$. For $h=2,3$ and any $[0,1]$-valued compact family $L_{\mathbf i}(y)$, the following holds for all but a vanishing fraction of tuples from $P^h$, with the last error equivalently in mean:
$$
 \delta^h\mathbb E_y 1_Y L_{\mathbf i}
  \ \le\ \mathbb E_y 1_Y L_{\mathbf i}\prod_{a=1}^h H_{i_a}
                 +O(\epsilon)+o_\epsilon(1).                      \tag{9}
$$
The $O$ constant is independent of $c_\epsilon$.

Here are details. In the support of the law of row profiles of $W$ in separable $L^1$, choose a fixed profile positive on a set of positive measure. Use a fixed set of columns where that profile is at least $2\delta$, decreasing $\delta$ as necessary to also have row integral greater than $2\delta$. Use the ball of radius $\epsilon$ about the profile for $P$. Transfer both sets to the finite vertex grids up to vanishing measure. Equivalently take a nested cut approximation with all limiting sets rounded to finite partition cells at slowly increasing depth. The degree exception costs $o_\epsilon(n)$ by cut convergence. For any one bounded test of $y$, replacing the product of $H$ by the product of the $W$ rows costs $o(1)$ in mean absolute error over the full tuple. Telescope one slot at a time fixing all other indices and choosing the sign in the remaining index. This is the cut test, also after multiplying by $1_Y$. The result holds on $P^h$ at fixed $\epsilon$ and for a compact family by finite nets and decreasing the net error after taking the limit. The row-profile distances to the chosen profile cost at most $h\epsilon$ by telescoping in $L^1$. This proves (9). In particular all later uses of compact families may have their own net sizes.

By (7),(9) we have for $i,o$ uniform in $P$
$$
  \mathbb E_{i,o}\mathbb E_y1_Y (|d|+|a|)=O(\epsilon)+o_\epsilon(1).
$$
Hence on $Y$ the mean error in (8) satisfies this bound too. Write $O_*(\epsilon)$ for $O(\epsilon)+o_\epsilon(1)$, allowing constants depending on the fixed strip and degree lower bounds and the limiting profile but independent of $c_\epsilon$.

## 5. Obtaining the balance and orientation on this strip

For the balance we must handle a possibly very uneven mark on $Y\times Z_0$. With $r,s,Q$ at the pair $i,o$, set
$$
 f_0(z)=\mathbb E_y 1_Y(y)B(y,z)r(y)/b(y),\qquad
 h_0(z)=\mathbb E_y 1_Y(y)B(y,z)Q(k(y,z))/b(y)
$$
with zero contribution outside $Y$. Both belong to bounded compact families by §3 since $b\ge b_0$ on $Y$. The error $e=\|h_0-s f_0\|_1$ has mean $O_*(\epsilon)$ by (8). Define
$$
 T(y)=\mathbb E_z B(y,z)f_0(z)^2,\qquad
 L(y)=\mathbb E_z B(y,z) Q(k(y,z)) f_0(z)h_0(z).
$$
Both families are compact by (4). Uniformly for each pair and each $y$,
$$
 |L(y)-r(y)T(y)|
  \le C\big(e+|d(y)|+|a(y)|\big)
           +C\mathbb E_z B(1+Q)1_{\{r\ne s\}},                    \tag{10}
$$
by replacing $h_0$ by $s f_0$ and using (8). Here $C$ only depends on $b_0$. For the compact nonnegative function
$$
             L_* = \big(L-C(e+|d|+|a|)\big)_+
$$
the integral on $r=-1$ is negligible in pair mean by (2),(10) on **all** rows. By (5) its common-seed integral tends to zero as well. This works at each fixed $\epsilon$, since the scalar subtraction is exact and the functions can be defined for all pairs with the chosen $Y$. On seeds $r=+1$ up to vanishing error. Use (7),(10) to conclude
$$
                  \mathbb E_{i,o\in P}\mathbb E_y H_i H_o T
                              =O_*(\epsilon).
$$
Apply (9) to the nonnegative compact family $T$, rescaled by a fixed constant. We get
$$
 \mathbb E_{i,o\in P}\mathbb E_z t(z) f_0(z)^2=O_*(\epsilon),
                   \qquad t(z)=\mathbb E_y 1_Y B(y,z).
$$
Because $|f_0|\le t/b_0$, the mean of $|f_0|^3$ is $O_*(\epsilon)$. Our normalization now gives
$$
        \mathbb E_{i,o\in P}\left|\mathbb E_{y\in Y} r_{io}(y)\right|
                  \le O(\epsilon^{1/3})+o_\epsilon(1).             \tag{11}
$$
This avoids a lower bound on $t$ or an expansion assumption on the mark.

For a triple $i,o,h$ put $R=r_{io}r_{ih}r_{oh}$ and $S=s_{io}s_{ih}s_{oh}$. The three $Q$ factors multiply to one. Hence $R=S$ on the marked edges out of $Y$ up to error $O_*(\epsilon)$ averaged over the triples, by (8). But $R=+1$ on triple seeds up to vanishing error. The function
$$
           1_Y(y)\left(1-\mathbb E_z B(y,z)S(z)/b(y)\right)
$$
is nonnegative and compact, and on $Y$ differs from $1-R$ by $O_*(\epsilon)$ in mean. Apply (9) with $h=3$ in its notation. Thus
$$
                \Pr_{i,o,h\in P,\,y\in Y}[R(y)=-1]=O_*(\epsilon).
$$
Choose a reference $h$ with this bound over pairs and put $r_i=r_{ih}$. From (11) and the vector comparison on $r_{io}=+1$,
$$
 \begin{split}
 \mathbb E_{i,o\in P}\big|\mathbb E_{Y}r_i r_o\big|
               &\le O(\epsilon^{1/3})+o_\epsilon(1),\\
 \mathbb E_{i,o\in P,\,y\in Y}
       1_{\{r_i(y)=r_o(y)\}}\|L_i(y)-L_o(y)\|_1&=O_*(\epsilon).
 \end{split}                                                       \tag{12}
$$
Here $L_i$ denotes the whole transported vector, as in comparison characters, distinct from the scalar $L$ in (10).

## 6. The order of constants in the final table

Keep the records with $i\in P$. As in comparison characters §4, form the table on $v,i$ with entry $w$. There are at least $c n$ rows $v$ with $|P_v|\ge c|P|$, where $P_v$ is the set of occupied columns in that row. Here $c>0$ depends just on $\delta$ by the individual degree lower bound of §4. In particular **neither denominator loss** in passing from (12) to the two estimates (9) of comparison characters depends on $c_\epsilon$. The use of (4) there costs $o_\epsilon(1)$, since the total table density is fixed once $\epsilon$ is fixed. The same applies to the half cut for $w$ on the new $Y$, and to the bound $O_\epsilon(1/n)$ on the average entry law. The maximum atom at any one row is $o_\epsilon(1)$.

For clarity take limits first in $n$ and then $\epsilon\downarrow0$. The within-bit disagreements on uniform retained $v$, uniform $i,o\in P_v$ and $y\in Y$ tend to zero in this order. The mean square of the conditional bit bias tends to zero as well. The two majority signs are therefore correct with error tending to zero. On the common positive region (11) of comparison characters still applies. Its term from the pair charges is $o_\epsilon(1)$ since $N=O(n^2)$, one entry atom is $o_\epsilon(1)$ and the averaged one is $O_\epsilon(1/n)$. Its remaining errors tend to zero in the specified order. Thus both constant regions vanish in this order by the half cut. We get a product prediction for $g(y,w_i(v))$ on $Y$ whose mean error tends to zero as first $n\to\infty$ then $\epsilon\downarrow0$.

For a strip of size at least $\alpha n$, uniform tip power §2 holds with a threshold $\sigma_\alpha>0$ independent of table density. In its proof use activation probability $\alpha/3$ by the $G$ cut, take $0<\zeta<(\alpha/3)^4/2$ and $100\sigma_\alpha<\zeta^4$. The same two Jensen steps, load bounds and parity comparison apply verbatim. Fix $\epsilon$ sufficiently small that in the last paragraph the limiting upper error is below $\sigma_\alpha/4$. For this fixed choice the surviving table has positive density, and Markov gives a positive density of positions with fewer than $\sigma_\alpha n$ errors. Its column injectivity and maximum row multiplicity $o(n)$ contradict this strip separation lemma. This proves (1).

The conclusion involves the original cross graph against a marked block and permits marks selected after that graph. It gives no claim that an arbitrary such graph is impossible.

## 7. A local statement without an aligned quotient

In fact (1) holds at **every** local equality in [pair cycles (1)](pair-cycles.md). Use a half-regime host with $N=O(n^2)$ and a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$. Take arbitrary positive-density sets $I,J$ such that
$$
                        \mathbb E_{I\times J}D=1/2+o(1).
$$
Use any dense subfamily $B$ of actual cells with label in $J$ and any positive-density $I_0\subseteq I$. In (1) take both rows and both symbols uniform on the **full** parts $X,Z$. Thus this statement does not require the global fraction of bad pairs to tend to $1/4$.

Here are the changes. Pair cycles (1) on the four subrectangles gives $D-1/2=o_\square(1)$ on $I\times J$. Keep just the induced crossing tests between $I_0,J$ and their reversals, deleting $o(n)$ anomalous vertices of atypical cross degree to obtain positive minimum nonzero degree. These deletions cost $o(n^2)$ marked cells and do not affect a putative vanishing in (1). Equivalently one can work with the retained graph for all comparisons and the original $q$ on the unmodified pairs. A positive overlap of the two label sets cannot occur by universal switching §7 and cut homogeneity, since a positive portion of the intersection would lie on one side of the supporting cut. We can therefore discard the negligible overlap too.

Use all actual first cells labelled in the retained $I_0$. Supply records with both middle rows in $Y_*$ by the proof of paired boxes §2. To check the only change in that count, for almost every symbol $t$ there are $(|I_0|/2)+o(n)$ active first labels and
$$
              \sum_{x\in Y_*}1_{\{M_t x\in J\}}
$$
choices for the second cell. The latter count need not concentrate in $t$, but its sum is $\gg n^2$ by the $F$ cut on $Y_*\times J$. The two lists have injective labels at fixed $t$, so the cut on $I_0\times J$ supplies positive $D$ mass. The same moving glue insertion, three flips, list second moment and tip activation give the required records. In the rest of the proof substitute $X,Z$ for $X_0,Z_0$ and allow the table indices $v,w$ to range over all symbols. In particular use the full $G$ cut for (5) of comparison characters on the newly selected strip. Every kernel in §§2–5 still has the same boundedness by Latin uniqueness. The proof of §6 is unchanged.

By a subsequence argument, at fixed lower densities and fixed bound on $N/n^2$ the conclusion also gives a uniform gap from $1/2$ for the rectangle density if the corresponding three-variable box norm tends to zero. This uses the qualitative endpoint first and does not specify a numerical gap.

## 8. Finite accounting

[DATA] [Checks](code/check_codex_marked_comparison_characters.py) on 48 marked tables include 216 weighted tangents, 1,112 exact normalizations of the two symbol tests and 6,264 row estimates in (6),(8),(10). The tests keep their error terms and use $C=2/b_0^2$ in (10). They include six strictly positive compact lower tests. The incidence graphs in these checks are synthetic. They do not prove the concentration, fixed-strip or limit arguments.
