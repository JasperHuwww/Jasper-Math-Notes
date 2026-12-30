# Why a comparison rectangle cannot attain the half bound

[PROOF, provisional hand proof] Keep the two-host setup of [comparison parity §§1–4](comparison-parity.md), with only $o(n^3)$ angle and comparison errors. For every fixed $\beta>0$ there is an $\eta(\beta)>0$ such that
$$
      |I|,|K|\ge\beta n\quad\Longrightarrow\quad
      \frac1{|I||K|}\sum_{i\in I,k\in K}D(i,k)
                              \le 1/2-\eta(\beta)+o(1).             \tag{1}
$$
This strengthens the local half bound. Combined with the component argument it removes the endpoint of the quarter bound as well. None of these bounds concerns the edge density of the host.

## 1. Saturation forces opposite products

Argue first with deterministic pivots. On a contrary sequence take $I,K$ of fixed positive lower densities with average tending to $1/2$. By comparison parity (3), the signs $q(i,k)=2D(i,k)-1$ on $I\times K$ have cut norm $o(n^2)$ in counting units. The lower estimate follows by subtracting the other three subrectangles. Let $R_t=\{x:N_t x\in K\}$ and write $k_x=N_t x$ on this domain. For each symbol $z$ of the second square put
$$
     R_z^t=\{x\in R_t:P_i x=z\text{ for some }i\in I\},\qquad i_z(x)=i,
      \qquad q_z(x,y)=q(i_z(x),k_y).
$$
The last matrix is defined on $R_z^t\times R_t$. Its cut norm is $o(n^2)$ uniformly, by injectivity of both maps. Suppress $t$ on the right. Call $x$ a loop of $z$ when $x\in R_z^t$ and $q_z(x,x)=1$. This convention concerns an auxiliary matrix.

At $t$ and $x,y\in R_t$ let
$$
    M_{xy}=\{z:x,y\in R_z^t,\ q_z(x,x)=q_z(y,x)=1\},
          \qquad m_y=|M_{xy}|.
$$
For $u\in R_t$ set
$$
    L_{yu}=\sum_{z\in M_{xy}} q_z(x,u)q_z(y,u),\qquad
    W_{yu}=\sum_{z\in M_{xy}} D(i_z(x),k_u)D(i_z(y),k_u).
$$
These quantities depend also on $t,x$. In all sums use the displayed domains with no additional weights. By comparison parity (4),
$$
                 \sum_{t,x,y,u} W_{yu} W_{uy}=o(n^6).                \tag{2}
$$
Indeed $z$ determines the pair of labels on $x,y$, and the second symbol determines the pair on $x,u$. At fixed $t,x,y$, each of $i_z(x),i_z(y)$ is an injective list in $z$. Therefore the two linear terms in $4W_{yu}$ have total absolute value after summation in $z$ and then over $u$ bounded by $o(n^2)$, uniformly by the cut of $q$. Thus $4W_{yu}=m_y+L_{yu}$ with summed absolute error $o(n^5)$.

We also have $\sum_{t,x,y,u}m_u L_{yu}=o(n^6)$. To see this, fix $t,x$. As $(y,z)$ range over $z\in M_{xy}$ the pairs $(i_z(x),i_z(y))$ are all distinct, since the first fixes $z$ and then the second fixes $y$. For $b(k_u)=m_u/n$ and zero otherwise,
$$
          \sum_{i,j\in I}\left|\sum_{k\in K} b(k)q(i,k)q(j,k)\right|
                       =o(n^3).
$$
Fix $j$ and apply the cut bound with signed column test $b(k)q(j,k)$ and the signs of the inner sums on rows. Multiply by $n$ and sum over $t,x$. The term with $y,u$ exchanged is the same. Hence (2) gives
$$
                  \sum_{t,x,y,u}(m_y m_u+L_{yu}L_{uy})=o(n^6).
$$
Equivalently, on $z\in M_{xy},w\in M_{xu}$,
$$
          q_z(x,u)q_z(y,u)=-q_w(x,y)q_w(u,y)                        \tag{3}
$$
with $o(n^6)$ exceptions. The left sum is exactly twice the exception count.

The same law holds on the diagonal $z=w$ with $o(n^5)$ exceptions. At fixed $t,x,y,u$ the two signs to be compared are lists indexed separately by $z$ and by $w$. When $\min(m_y,m_u)<\epsilon n$, at most $\epsilon n$ positions are common. Otherwise let $b$ count equal-sign pairs across the two lists. Observe that every diagonal error $(z,z)$ and every $(z',w')$ give at least one error at $(z,w'),(z',z),(z',w')$, because the two original signs coincide. This last argument yields the sufficient bound $3b/(\epsilon n)$. Summing the latter bound and sending $\epsilon$ to zero proves the diagonal assertion.

## 2. A sign factorization

Fix a small constant $\theta>0$. Except for $o(n^3)$ triples $(t,z,w)$ having at least $\theta n$ common loops, (3) has uniformly $o(n^3)$ errors at those indices. The same holds for all but $o(n^2)$ diagonal pairs $(t,z)$ with at least $\theta n$ loops. At every such good triple define
$$
          B_{zw}(y,u)=q_z(y,u)q_w(u,y)
                        \quad(y\in R_z^t,\ u\in R_w^t).
$$
There exist signs $a(y),b(u)$, allowed to depend on the triple, with
$$
                         B_{zw}(y,u)=a(y)b(u)                      \tag{4}
$$
apart from $o(n^2)$ errors, uniformly for the good indices.

Indeed for each common loop $x$, take rows $y$ with $q_z(y,x)=1$ and columns $u$ with $q_w(u,x)=1$. On this rectangle (3) says that $B_{zw}(y,u)=-q_w(x,y)q_z(x,u)$. Thus the total number of negative four-corner products inside these rectangles, summed over $x$, is $o(n^5)$. Remove the four membership tests in that count, one at a time at factor $1/2$. For the test on $(y,x)$, freeze the other three corner indices. The four-corner predicate is independent of $x$ and all other tests are then functions of $x$ alone. The cut of $q_z$ applies with error $o(n^2)$ for these two free indices. The other removals use the same calculation with their own free corner index. Hence $\theta n/16$ times the unrestricted count is $o(n^5)$. Both dimensions have size at least $\theta n$. Taking a reference row and column by averaging and solving the positive four-corner identity gives (4).

When $z=w$, the factors can be taken to be $a(y),-a(u)$. Indeed symmetry of $B_{zz}$ implies that $a(y)b(y)$ is constant up to $o(n)$ exceptions, by comparing the two orders of (4). A positive constant would give $B_{zz}=aa^\top$ up to $o(n^2)$ errors. On the other hand a typical loop $x$ has $\Omega_\theta(n)$ rows with $q_z(y,x)=1$ by cut, and (3) says $B_{zz}=-q_z(x,\cdot)q_z(x,\cdot)^\top$ on their square with $o(n^2)$ errors. These two forms disagree on at least half the ordered pairs in that square by squaring the sum of the relative signs. Thus
$$
                   q_z(y,u)q_z(u,y)=-a(y)a(u).                    \tag{5}
$$
No control is asserted at a specified diagonal entry.

## 3. A new matching for the diagonal evaluations

The total number of loops over $t,z$ is $\Omega(n^3)$ by the selected first-member estimate of comparison parity §4, since the assumed density tends to $1/2$. We use an intermediate symbol $w$ and a separate last symbol $v$ of the second square. Keeping them separate is important for evaluating the products at the shared label.

First fix one of $\Omega(n)$ values of $t$ with $\Omega(n^2)$ loops. Make an array of cells $(x,z)$ for these loops, carrying the label $i_z(x)\in I$. The labels are injective in each row and column. There are $\Omega(n)$ choices of $w$ for which its loop set $X_w$ keeps $\Omega(n^2)$ cells upon restriction to rows $X_w$. This follows by summing squared row sizes. For each such $w$ let
$$
           J_v=\{i_v(x):x\in X_w,\ x\text{ is a loop of }v\}.
$$
By summing squared label loads in the restricted array, $\Omega(n)$ choices of $v$ have $\Omega(n^2)$ cells with labels in $J_v$ on these rows. In particular $v$ has $\Omega(n)$ loops. Keep those cells. Delete any column $z$ having fewer than $\theta n$ common loops with $w$. This loses at most $\theta n^2$ cells. Choose $\theta$ sufficiently small using only the preceding density bounds, so $\Omega(n^2)$ cells remain and $v$ has at least $\theta n$ loops. Ignore the $o(n^2)$ exceptional $(t,v)$ in (5) at cost $o(n^3)$ choices of $(t,w,v)$.

At each retained triple $(t,w,v)$ take two rows $x,y$ and two columns $z,z'$ spanning four retained cells. There are $\Omega(n^4)$ ordered choices by two applications of Cauchy. Their label list is
$$
           L=(i_z(x),i_z(y),i_{z'}(x),i_{z'}(y)).
$$
For each of the $O(n)$ possible first labels take ordered pairs of such choices with this same first label. Cauchy gives $\Omega(n^7)$ pairs. The two lists have exactly one common position and no further repetitions up to $O(n^6)$ exceptions. Indeed two prescribed positions of a list have load at most $n^2$ for each ordered pair of labels. On one row or column choose the shared coordinate first and the other free coordinate last. At opposite corners choose the two rows. A single position has load at most $n^3$. Thus an extra equality within a list or across lists costs at most $O(n^6)$ after gluing. A pair of different positions, one from each list, has load at most $n^5$ per ordered label pair (sum over the shared label if necessary). The same bound holds within one list after gluing. In total we have $\Omega(n^{10})$ choices including $t,w,v$.

For a label $j\in J_v$ let $p_j$ be its row at $v$ in the second square. It is in $X_w$. Use $k_{p_j}$ as its probe. For any one of the two lists the product of $q(i,k_{p_j})$ over its four labels $i$ is **independent of $j$** on successful evaluations. In fact (4) gives
$$
     q_z(x,p_j)q_z(y,p_j)
       =a_{zw}(x)a_{zw}(y) q_w(p_j,x)q_w(p_j,y)
$$
and similarly for $z'$, so the last two factors disappear. Here $a_{zw}$ denotes the first factor in (4) at the fixed $t$. We use only $j$ in the other list.

We give the charges for this assertion explicitly. A bad $(t,z,w)$ costs a negligible proportion because fixing these three indices leaves at most $n^7$ choices: $v$ and six free indices after fixing $z$ in a glued pair. The same holds for any other column. For a good triple $(t,z,w)$ the $o(n^2)$ bad positions of (4) have both coordinates available for summation. More precisely fix $t,w$ and the two glued arrays before choosing $v$, forgetting all tests involving $v$. At this point any tested label $j$ in either list is fixed. As $v$ varies, $p_j$ visits each row at most once by Latin uniqueness. At any prescribed cell $(x,z)$ of a specified position of a glued pair, there are at most $n^5$ pairs of arrays before choosing $v$, by the two remaining indices and the single-label load for the other list. Thus the total cost is $o(n^5)n^5=o(n^{10})$. This works also when $j$ is the shared label. Finally (5) at $t,v$ costs $o(n^{10})$ by the pair load $n^5$ and the injection $j\mapsto p_j$, ignoring the prescribed self-pair.

Multiply the sixteen products
$$
             q(i,k_{p_j}) q(j,k_{p_i})
$$
across the two lists. The two constant product identities give $+1$. The shared diagonal contributes $+1$ by itself. On the other fifteen pairs (5) gives $-1$ in product, since all the factors $a$ occur to even powers after the two copies of the shared position are identified. This contradiction proves (1).

The auxiliary-index version follows by the representative argument of comparison parity §1 applied to excess over $1/2-\eta$. In detail, at a rectangle of auxiliary mass at least $\beta$ approaching density $1/2$, restrict to labels at which its conditional mass is at least $\beta/2$. On this restriction the conditional density cannot drop by a fixed amount in aggregate, since the complementary rectangle contributes at most half its area up to $o(1)$ by the same upper cut estimate. Choosing one representative per remaining label must take care of the weights. Equivalently, on each conditional fibre use the weighted average of selected entries in the rectangle restricted to that fibre and divide by its mass where positive. Any excess or deficit can be tested on a union of whole fibres intersected with the original rectangle. Hence the conditional density on $K$ tends in mean absolute error to $1/2$ for those fibres of mass at least $\beta/2$. The conditional comparison error tends to zero there too. Selecting representatives of these fibres with the density penalty rule in comparison parity §1 gives a deterministic rectangle with positive lower area and limiting density $1/2$. This contradicts the deterministic conclusion.

## 4. Removing the quarter endpoint for probes of positive frequency

Return to the single host of [comparison parity §5](comparison-parity.md), with arbitrary shared row signs and auxiliary choices. For each fixed $\beta>0$ there is $\zeta(\beta)>0$ such that
$$
          \limsup_n \Pr_k(d_k\ge 1/4-\zeta(\beta))<\beta .           \tag{6}
$$
In particular the mean is bounded strictly below $1/4$ by an absolute constant. No uniform gap for individually prescribed exceptional probes is claimed.

Otherwise by diagonalization and the previous quarter bound take a sequence with $d_k=1/4+o(1)$ uniformly on a positive proportion of probes. Repeat (11)–(14) of comparison parity with a fixed lower bound $d_*>1/6$ below $1/4$, allowing up to four components. There are finitely many choices of $r$, and all the arguments there are unchanged for four. Retain the single $l$ and the positive-density set with mean absolute deviation at least $\xi$. For any fixed $\eta$ the two nets cover all but an arbitrarily small fixed fraction of this set. In any cell of positive limiting density, (13)–(14) there supply a label set $I$ and cuts $A,B$ of the other parts with
$$
   |I|/n=1/2+O_\xi(\sqrt\eta)+o(1),\qquad
   |A|/n, |B|/n=1/2+O_\xi(\sqrt\eta)+o(1),\qquad
   \mathbb E_i1_{i\notin I}\lambda_{ik}=O_\xi(\sqrt\eta)+o(1)       \tag{7}
$$
with the last estimate taken **in mean on the cell**, as given by (13)–(14) there. For the sizes use $1/4-o(1)$ in the lower bound (14), and both the forward and inverse count on $A,B$ afterward.

Write $a,b,c$ for the signs of $A,B,I$ respectively. Then $a(x)b(z)=c(i)$ on actual edges up to $O_\xi(\sqrt\eta)n^2+o(n^2)$ exceptions. This is (13) there for $i\in I$ by definition of $I$. By the $G$ cut, $a(x)=b(z)$ occurs on $n^2/4+O_\xi(\sqrt\eta)n^2+o(n^2)$ edges. The labels in $I$ already account for this many up to the same error by the domain cut. This proves the assertion outside $I$ as well.

Fix one small tolerance $\eta_0$ and a positive-density cell, with $I_0$ from (7). Keep a positive-density subset $K_0$ of it on which each probe has selected mass outside $I_0$ at most $1/100$ by Markov, taking $\eta_0$ sufficiently small that $|I_0|/n\le .51$. For arbitrarily small fixed $\eta$ apply the finer net construction on $K_0$, covering all but an $\eta$ fraction. On subsequences keep the cells of positive limiting density. Their sets $I$ satisfy
$$
           |I\cap I_0|/n\ge 2(1/4-.01-O_\xi(\sqrt\eta))-o(1)
$$
by the average last bound in (7) and the rectangle cap on $(I\cap I_0)$ times the cell. Hence any two such sets $I,I'$ overlap on more than $.4n$ labels for small enough $\eta$. We show they actually have symmetric difference $O_\xi(\sqrt\eta)n+o(n)$.

Take two sign triples as above and let $\alpha,\beta',\gamma$ be the means of $aa',bb',cc'$ respectively. Approximate equality on edges and the three shadow cuts give
$$
       \alpha=\beta'\gamma+O_\xi(\sqrt\eta)+o(1),\qquad
       \beta'=\alpha\gamma+O_\xi(\sqrt\eta)+o(1),\qquad
       \gamma=\alpha\beta'+O_\xi(\sqrt\eta)+o(1).
$$
For example sum $aa'(x)=bb'(z)cc'(i)$ on actual edges, using the row degrees and the cut of $H$. By the overlap and sizes, $\gamma>1/2$. Therefore $|\alpha|$ is bounded below, and the first two equations force $1-\gamma=O_\xi(\sqrt\eta)+o(1)$. This proves the assertion uniformly over the finitely many cells.

Take the set $I$ from any one such cell. In mean on **all of $K_0$** the selected mass outside $I$ is $O_\xi(\sqrt\eta)+o(1)$ by averaging (7) and adding the discarded fraction, without multiplying by the number of cells. Thus $I\times K_0$ has density at least $1/2-O_\xi(\sqrt\eta)-o(1)$. Its area has a positive lower bound independent of $\eta$, contrary to (1). This proves (6).

## 5. Checks and limitations

[DATA] [check_codex_comparison_parity.py](code/check_codex_comparison_parity.py), seed 12223, checked 912 instances including all 512 selections of order three. It counted 265,253 path pairs, 69,015 diagonal comparisons, 128 choices of switches on the glued signs, 2,000 intermediate product identities, 96,824 glued arrays and 36 group moments. In the seven-label test the probe images are evaluated through a separate matching. The small orders test the load bounds allowing coincidences. They are not examples of the asymptotic hypotheses. No Lean certificate is claimed.

The strict inequality depends on the minimum area. The argument does not imply a universal gap at arbitrarily small areas, a pointwise cap on any single label pair, or the absence of all positive-density selections. A further improvement requires information on the failure of saturation in (2)–(3) or on the geometry of the components.
