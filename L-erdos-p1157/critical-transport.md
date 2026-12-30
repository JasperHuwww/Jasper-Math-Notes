# Distribution of the exceptional pairs at equality

[PROOF, provisional hand proof for independent audit] At equality in the first-order exceptional-vertex bound of [exceptional angles](exceptional-angles.md), each graph of exceptional completions has the same density in all rectangles up to a uniform additive $o(\partial)$ error in full units. We prove a version with many row classes. The argument first removes the two cross terms using a second approximation and then uses the three matching directions together. It does not exclude equality.

## 1. Statement and degrees

Use [exceptional angles (1)–(4)](exceptional-angles.md), writing $\delta=\partial$. Suppose that
$$
          \ell=2\delta+o(\delta)
        \qquad\text{or equivalently}\qquad
          \sigma=\delta/6+o(\delta).
$$
A complexity $K\ge1$ is allowed when
$$
   h_*=t-\log^*K\to\infty,\qquad \log(1/\delta)=o(h_*).
$$
This remains true after any fixed number of operations of taking a fixed power, multiplying by $1/\delta$, or exponentiating to base two. A fixed number of allowed complexities can be replaced by their maximum. All probabilities use uniform measures on the indicated parts unless specified.

Denote the parts outside $L$ in any order by $X,Y,Z$, so each size is $(1/3+O(\delta))n$. Let $J_X$ be the adjacency matrix on $X$ of pairs completed by a vertex of $L$, and $p_X=\mathbb E J_X$. Similarly define $J_Y,J_Z$. For every partition of $X$ into at most $K$ classes, with class weights proportional to size,
$$
  \boxed{\qquad \mathbb E_{R,u}\Big|\mathbb E_{x\in R}J_X(x,u)-p_X\Big|
                                               =o(\delta).\qquad}      \tag{1}
$$
This applies also if all three exceptional graphs have mass of order $\delta$. When $p_X\gg\delta$ with fixed lower ratio, the class of the first endpoint and the second endpoint of a uniform ordered edge have joint law within $o(1)$ in total variation of the product obtained from independent uniform vertices.

We verify first that
$$
 \mathbb E_x\left|\mathbb E_u J_X(x,u)-p_X\right|=o(\delta),
       \qquad \max_x\mathbb E_u J_X(x,u)=O(\delta).                  \tag{2}
$$
The second bound follows by linearity. Assign each exceptional vertex to the part containing all but $o(n)$ of its neighbours. By the equality case of exceptional angles §4, all but $o(\delta n)$ of these vertices have degree $(1/12+o(1))n$. For the set $W$ assigned to $X$, retain only triples with both other points in $X$. Discarding triples containing at least two exceptional vertices costs $O(\delta^2 n^2)$. The vertices of $L$ assigned elsewhere contribute $o(\delta n^2)$ further edges of $J_X$.

If $|W|=o(\delta n)$ we are done. Otherwise pass to a subsequence with $|W|\gg\delta n$ and use the thin Latin table on $W,X,X$ containing **both orders** of each pair in each matching. Its two shadows out of $W$ have densities $1/2+o(1)$. At either pivot in a copy of $X$, two distinct matched cells are two different triples through that pivot. Their residual pairs of original vertices are disjoint by linearity. If both crosses are occupied, their completions are distinct from the original triples and each other. In fact the two cross pairs use four distinct vertices. Hence $Q_Y+Q_Z=O(N+n^2)$ for these two pivots, by bounded multiplicity and repetitions. The height in [dyadic angles](dyadic-angles.md) at one class tends to infinity since $|W|\gg\delta n$. Use (11) there with the vanishing deficit. The fraction of $W$ meeting $x$ is $1/2+o_{L^1}(1)$, proving (2) along this subsequence and hence in general.

Write $F_{XY}$ for the crossing shadow outside $L$ and set $s_{XY}=1-2F_{XY}$. By (2) and exceptional angles (10), the crossing degrees on each part differ from their part mean by $o(\delta n)$ in absolute mean. Thus
$$
 \mathbb E_x |\mathbb E_y s_{XY}(x,y)-\mathbb E s_{XY}|=o(\delta),
                          \qquad \mathbb E s_{XY}=O(\delta).         \tag{3}
$$
We will also use a simpler fact with no equality needed. For any allowed $R_0$, every shadow admits a signed block model $s^0$ of normalized cut error at most $\delta^3/R_0$, with both class counts allowed, by the squared increment argument. Use actual block averages. The number of classes can be bounded by $2^{O(R_0^2/\delta^6)}$ starting from trivial partitions. By [dyadic angles (2)](dyadic-angles.md) and Jensen, every such block average on allowed partitions satisfies
$$
            \mathbb E (s^0)_-=o(\delta),\qquad \mathbb E|s^0|=O(\delta). \tag{4}
$$
Here the sign convention is reversed. When the input partitions are already nontrivial, the same count multiplies their initial sizes. Bounded signed factors in a rectangular cut test cost at most four times the cut norm.

## 2. Matching tests and the cross marginal

For fixed pivot part $Z$ use the finite measure
$$
 \langle D\rangle_Z
       = 4\mathbb E_{z,x,u}G(x,z)G(u,z)D(x,y,u,v,z),
       \quad y=P_z x,\quad v=P_z u,\quad G=F_{XZ}.
$$
Missing positions always carry weight zero. This measure is symmetric in the two cells. It has mass $1+O(\delta)$, and under exchange of $X$ and $Y$ the normalization changes by the factor $|X|^2/|Y|^2=1+O(\delta)$. The cross marginal $(x,v)$ has density
$$
             4\frac{|Y|}{|X|}\mathbb E_z G(x,z)F_{YZ}(v,z)
$$
against uniform probability. This is bounded and differs from a constant $1+O(\delta)$ by $o(\delta)$ in $L^1$. Indeed the two linear terms satisfy (3). For the product term replace both signs by block models at cost $O(\delta^3)$ against any bounded test on $x,v$, fixing the opposite variable in each change. The mean product of their absolute column averages in the summed variable is $o(\delta)$ since each such average is bounded by $O(\delta)$ up to $o(\delta)$ in mean positive excess by (3)–(4). The same proof would work for the $(x,u)$ marginal.

Write
$$
       A=\frac{J_X(x,u)+J_Y(y,v)}{\delta},\qquad
                     b_*=(p_X+p_Y)/\delta=O(1).
$$
The charges and (5)–(6) of exceptional angles give
$$
       \left\langle \left| A-
                  \frac{s_{XY}(x,v)+s_{XY}(u,y)}{2\delta}
                           \right|\right\rangle_Z=o(1).              \tag{5}
$$
Indeed the unscaled half-sum of signs is the both-absent indicator minus the both-present indicator. All three upper and lower bounds on the both-absent counts agree to $o(\delta n^3)$ since all three inequalities of exceptional angles (3) are equalities to first order. Overlap of marks and any mark on a pair with a present cross cost $O(N)$. This proves (5) in absolute mean.

For any $|D(x,v)|\le1$ expressible as an allowed number of products of two functions bounded by one,
$$
                       \langle (A-b_*)D(x,v)\rangle_Z=o(1).          \tag{6}
$$
Here and below all errors hold uniformly for tests of the indicated complexity. To see the $J_X$ assertion, first remove $G(x,z)$ at price $o(1)$ after scaling, replacing it by $1/2$. For the cut change fix $u$, split $D$ into products and take $R_0$ in (4) at least the number of terms. For the deviation of the model from half, **restore** $D$ and use $\mathbb E_u J_X(x,u)=O(\delta)$ and (4). Summing over $z$ now leaves
$$
             2\frac{|Y|}{|Z|}\mathbb E_{x,u,v}
                        \frac{J_X(x,u)}{\delta} F_{XY}(u,v) D(x,v).
$$
Replace $F_{XY}$ by half, fixing $x$ for the cut and then using the column load of $J_X$ for the model. Apply (2). The result is $(p_X/\delta)\mathbb E D+o(1)$. For $J_Y$ exchange $X,Y$ and the two cells. The cross marginal just computed proves (6).

## 3. Removing the cross terms

A matching test $D$, bounded by one, may at each $z$ be a sum of at most $R_0$ products of bounded functions on the first and the second matched cells, where $R_0$ is allowed. All factors may depend on $z$. We claim
$$
                       \boxed{\ \langle (A-b_*)D\rangle_Z=o(1).\ }   \tag{7}
$$
The extension from cross tests to these tests requires an extra refinement.

For the next argument put $k=s^0_{XY}/(2\delta)$ on any allowed rectangular block partition. We first prove
$$
            \mathbb E|k-\bar k|=o(1),\qquad
                      \bar k=\max(0,\min(b_*,k)).                   \tag{8}
$$
The negative excess follows from (4). Take $D=1_{k>b_*}$ in (6) and (5). For the first sign in (5), the cross marginal calculation gives its integral against $D$, after scaling, as
$\mathbb E kD+o(1)$. Indeed the marginal error is $o(\delta)$ against the unscaled sign, and the factor $1+O(\delta)$ on $\mathbb E kD$ costs $o(1)$ by (4). For the reverse sign take a **further** model with $R_0$ at least the number of products in $D$. At fixed $z$ the change costs $O(R_0\delta^3/R_0)$ before scaling by the cut bound on $X,Y$ and the partial injections. This model contributes at least $-o(1)$ by (4) and bounded cross density. Now (6) gives $\mathbb E (k-b_*)_+=o(1)$.

Start at a block model of accuracy $\delta^3/R_0$ sufficient for the given matching test. Refine both partitions repeatedly. At each next step require cut error at most $\delta^3$ divided by the greater of $R_0$ and the previous class counts. For any fixed number of steps all partitions are allowed, and (8) holds at each. Write $k_j,\bar k_j$ for the corresponding functions. The block averages form a martingale, so
$$
    \mathbb E|\bar k_{j+1}-\bar k_j|^2
       = \mathbb E\bar k_{j+1}^2-\mathbb E\bar k_j^2+o(1)
$$
by testing the martingale difference with $\bar k_j$ and using (8). For any fixed $\eta>0$ take sufficiently many fixed steps. There is a step with this squared difference at most $\eta^2$. No error uniform over an unbounded number of refinements is needed.

At this step set $V=\bar k_j(x,v)+\bar k_j(u,y)-b_*$. Equation (6) in both orders gives $\langle(A-b_*)V\rangle_Z=o(1)$. Against $V$, replace (5)'s signs by the next models at the prescribed cut error, then clip by (8). The difference from using the current clipped values is $O(\eta)$ by bounded cross density. Thus $\langle V^2\rangle_Z=O(\eta)+o(1)$. Against the original matching test, the current cut errors already suffice in (5), and clipping costs $o(1)$. Its pairing with $A-b_*$ is therefore $O(\sqrt\eta)+o(1)$ by Cauchy. Sending $\eta$ to zero proves (7).

## 4. The three directions

Set $C_X=(J_X-p_X)/\delta$ and define $C_Y,C_Z$ likewise. These symmetric kernels have uniformly bounded absolute row sums in probability units and entries $O(1/\delta)$. The following consequence uses (7) for **each** pivot. It applies to any three such kernels in place of the centred graphs provided (7) holds with $A-b_*=C_X(x,u)+C_Y(y,v)$ and its permutations, and the crossing shadows have (4) with the stated cut approximations.

Take a partition of $X$ into $K$ classes, let $l(x)$ be the class of $x$ and put $\phi_l=1_{\{l(x)=l\}}$ as a function of $x$. Define
$$
 \begin{split}
   a_l(x)&=\mathbb E_u C_X(x,u)\phi_l(u),\\
   M_l(v,z)&=2\mathbb E_y C_Y(y,v) F_{YZ}(y,z)\phi_l(X(y,z)),\\
   N_l(v,z)&=2\mathbb E_w C_Z(z,w) F_{YZ}(v,w)\phi_l(X(v,w)),
 \end{split}                                                       \tag{9}
$$
where $X(y,z)$ is the row completing that pair, if present. All three vectors have bounded $\ell^1$ norm uniformly at each input. For a uniform actual crossing cell $(x,y,z)$,
$$
       \mathbb E_E \sum_l |a_l(x)+M_l(y,z)|=o(1),\qquad
       \mathbb E_E \sum_l |a_l(x)+N_l(y,z)|=o(1).                   \tag{10}
$$
For the first identity test (7) at $Z$ with
$\sum_l D_l(x,y,z)\phi_l(u)$, where the $D_l$ are arbitrary signs or bounded by one. In the $C_X$ term replace $G(u,z)$ by $1/2$. For the cut error fix $x$, splitting into the $K$ terms, and for the model use the column load of $|C_X|$ after restoring the bounded sum. This costs $o(1)$ as in §2. For the $C_Y$ term change $u$ to $v=P_z u$ to obtain $|Y|M_l(y,z)/(2|X|)$. Thus the pairing is
$$
   2\mathbb E_{x,z}G(x,z)\sum_l D_l(x,y,z)
              \left(a_l(x)+\frac{|Y|}{|X|} M_l(y,z)\right)+o(1).
$$
The size ratio tends to one and the unweighted density tends to half. Take the coordinate signs of the vector sum. The second identity follows by using the pivot $Y$.

Now use $X$ as pivot, with the two cells $(x,y,z)$ and $(x,v,w)$. Let $B_l(v,z)$ be any $[-1,1]$ tests on rectangular blocks of allowed complexity. Use $B_{l(x)}(v,z)$ in (7). In the $C_Y(y,v)$ term, remove $F_{XY}(x,v)$ by replacing it by $1/2$. At fixed $y$ the map $x\mapsto z$ is specified on the active positions. The test on $x,v$ is separated after splitting by $l$ and the blocks. For the model restore the test, drop $F_{XY}(x,y)$ and use the column load of $|C_Y|$ in $y$. This leaves
$$
            2\mathbb E_{x,y,v} F_{XY}(x,y) C_Y(y,v) B_{l(x)}(v,z)
                =\frac{|Z|}{|X|}\mathbb E_{v,z}\sum_l B_l(v,z) M_l(v,z).
$$
In the $C_Z(z,w)$ term change first from $y,v$ to $z,w$, with factor $|Z|^2/|Y|^2$. Replace $F_{XZ}(x,z)$ by half at fixed $w$, using that $v$ is then a function of $x$ on the domain. The corresponding factor before $\mathbb E\sum_l B_l N_l$ is $|Z|^2/(|Y||X|)$. Both ratios tend to one. Hence
$$
               \mathbb E_{v,z}\sum_l B_l(v,z)(M_l+N_l)(v,z)=o(1).   \tag{11}
$$
The tests in this step are crossed between the two cells, with their index on the common pivot.

We may realize the sign tests for (11) up to $o(1)$ in the **summed** error. Estimate $M_l$ in (9) by averaging $s=\lceil K^2/\delta^4\rceil$ independent uniform $y$ values, the same sample for all $v,z,l$. For each coordinate the expected absolute error is $O(1/(\delta\sqrt{s}))$. Estimate $N_l$ with $s$ draws of $w$ in the same way. Choose samples with integrated sum of errors $O(\delta)$. The estimates are block functions. For $M_l$ the row is determined by the $s$ bits of $J_Y$ and the column by $s$ class indices or absence. The other estimate reverses these roles. Thus the common partition uses at most $(2K+2)^s$ classes per axis, still allowed. For the abstract kernel version, round each sampled kernel entry to precision $\delta/K$ first, introducing total error $O(\delta)$. This uses at most $(C K(K+1)/\delta^2)^s$ classes. In either version use the signs of the estimated sums in (11), obtaining
$$
                       \mathbb E_{v,z}\sum_l |M_l+N_l|=o(1).        \tag{12}
$$
The actual $Y,Z$ pair law has bounded density, so (12) also holds on actual cells. There (10) gives $2\mathbb E_E\sum_l |a_l(x)|=o(1)$. The $X$ marginal converges in total variation to uniform by (3), and the sum is bounded. Restoring the factor $\delta$ and using symmetry of $J_X$ proves (1).

## 5. Consequences and scope

For a fixed rectangle $I\times U\subseteq X^2$, even chosen from the system, the ordered count is $p_X|I||U|+o(\delta n^2)$. In the list experiment of [sparse angles §3](sparse-angles.md), if every recipient list has size at most $\lambda |X|$ and $p_X\gg\delta$, the success probability is at most $\lambda+o(1)$ even for fixed positive $\lambda$. Randomized rules with at most $K$ messages satisfy the same upper bound by fixing the random choices and averaging. At equality the strengthened conclusion comes from the two negative signs in (10) and the plus sign in (12).

For $p_X\gg\delta$, the probability kernels $J_X/p_X$ can have unbounded entries, so we do not infer a vanishing operator norm on mean-zero vectors for $J_X/(p_X|X|)$ from a bounded-kernel cut argument. The claim (1) controls endpoint laws with the indicated class budget. No such restriction is imposed on the simultaneous matching pivots. There is no claim of strict improvement on the coefficient $1/6$ in exceptional angles (4).

## 6. The crossing shadows at the same endpoint

In addition, with normalized rectangle cut norm,
$$
            \boxed{\quad \| F_{XY}-\mathbb E F_{XY}\|_\square
                                                       =o(\delta).\quad} \tag{13}
$$
This compares to the **actual** crossing density. That density itself can differ from half at first order in the preceding inequalities.

Use the initial block partition of §3 with $R_0=1$, and take a step there with small squared increment. The resulting bounded kernel
$$
                  h(x,v)=\bar k_j(x,v)-b_*/2
$$
satisfies
$$
       \langle |h(x,v)+h(u,y)|\rangle_Z=o(1),\qquad
       \left\|\frac{s_{XY}}{2\delta}-b_*/2-h\right\|_\square=o(1).   \tag{14}
$$
Here we have taken $\eta$ to zero sufficiently slowly. Equivalently, for fixed $\eta$ the first error is $O(\sqrt\eta)+o(1)$ and the second is $o(1)$. No growth bound on the complexity of $h$ is needed in the rest of the proof.

Consider the kernel of the cubic product with its transpose,
$$
               U(x,y)=\mathbb E_{u,v} h(x,v)h(u,v)h(u,y).
$$
We prove that $\mathbb E_E |U(x,y)|=o(1)$. For a fixed $z$ take three independent cells in its matching, written $(x,y),(r,v),(u,w)$. The product
$h(x,v)h(u,v)h(u,y)$ differs in absolute mean by $o(1)$ from
$-h(r,y)h(r,w)h(x,w)$, by the three uses of (14). Use uniform $z,x,r,u$ with the three activity indicators, so dropping the unused third indicator costs only a bounded factor in each error. Interchanging the last two cells preserves this law and sends one unsigned product to the other. Even after multiplying by an arbitrary sign depending on the first cell and $z$, the integral of the first product is therefore $o(1)$.

Change $r$ to $v$ on the matching. Apart from the factor $|Y|/|X|$ the inner integral is
$$
    \mathbb E_{u,v}G(u,z)F_{YZ}(v,z)h(x,v)h(u,v)h(u,y).
$$
In absolute mean on actual $(x,y,z)$ it equals $U(x,y)/4+o_{L^1}(1)$. For the change in $G$ fix $x,v$ and let $z$ vary with $y=P_z x$. All factors separate between $u,z$, including a sign at the first cell. For the other change fix $y,u$ and vary $z$ with $x=P_z^{-1}y$. Use the $o(1)$ cuts from half, which follow from (4). This proves the claimed absolute mean.

The same cut of $F_{XY}$ gives
$\mathbb E_{x,y} U^2=2\mathbb E_{x,y}F_{XY}U^2+o(1)=o(1)$.
Indeed on expanding the two copies of $U$, fixing the four internal variables leaves bounded separated factors. Thus in probability normalization $\sum_i\sigma_i(h)^6=o(1)$, by the singular value decomposition. The operator norm of $h$ tends to zero and so does its cut norm. By (14) the signed shadow divided by $2\delta$ differs from a constant by $o(1)$ in cut norm. Testing the whole rectangle allows replacing this constant by the actual mean. This gives (13) on all three shadows. This cubic argument alone gives no uniform rate when the number of row classes grows.

[DATA] [Local finite checks](code/check_codex_critical_transport.py) passed 4,132 rooted identities for (10) with the actual half-replacement corrections and 180 pivot changes for (11) including the unequal sizes and the two corrections. The cubic cancellation in §6 was tested with signed kernels on 23,844 ordered three-slot products. The tests do not check the limiting approximation argument.
