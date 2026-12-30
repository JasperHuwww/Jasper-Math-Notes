# Seven switches at a prescribed pivot in any finite group

[PROOF, provisional hand proof for independent review] We combine the seven-letter path of [label cube §2](label-cube.md) with the actual-root extension of [diagonal removal §2](ramsey/diagonal-removal.md). The overlap of the two walks at the initial corner is essential. Ordinary graph triangle removal suffices, including for the duplications. No representation bound, group structure theorem, or other pivot is needed here.

**General form.** [Triangle switches](triangle-switches.md) gives the same conclusion for any partial Latin table with positive ordinary octahedron density, with no inverse theorem. Its §8 also packs edge-disjoint trails through prescribed marks.

## 1. Statement

Let $G$ be a finite group of order $n$ and use the label of $(a,b)$ equal to $ab^{-1}$. Let $E$ be any set of at least $\delta n^2$ positions, $\delta>0$ fixed. Independently let $F$ be any two-colouring of **all** the positions, including those outside $E$. There are at least $c_\delta n^3$ ordered nontrivial matched pairs in $E$ with their two **crossed** positions having equal $F$-colour, for all sufficiently large $n$. In symbols,
$$
     \Pr_{s,v,w}
      [(sv,v),(sw,w)\in E,\ v\ne w,\ F(sv,w)=F(sw,v)]\ge c_\delta .  \tag{1}
$$
The variables in a probability without further specification are independent uniform group elements.

In particular there are absolute $\epsilon,c>0$ such that in every sufficiently large finite group table any mark of density at least $1/2-\epsilon$ contains $cn^3$ nontrivial matched rectangles in **one prescribed orientation**. This implies the corresponding two-colour result by taking a larger class. The same holds in a multiplication table with any one axis prescribed, by separately relabelling the parts. The equal-colour conclusion (1) at lower densities allows both crosses outside the mark.

## 2. Rooted duplication

### 2.1. Graph proof for the two faces used here

This simplification came from the [independent local Ramsey audit §1](ramsey/switch-duplication.md) of §§12.736–739. Give four finite nonempty sets the uniform product law. Suppose a subprobability $\sigma$ on $(p,r,u,v)$ has mass at least $m>0$, has every triple projection bounded by $C$ times uniform product, and is supported on two tests
$$
                      A(p,r,u)=B(p,r,v)=1 .
$$
Keep the original tuple and take fresh independent uniform $p',r'$. The mass passing the tests on the entire two-by-two array of choices for $p,r$ is bounded below solely in terms of $m,C$.

First let $q(r,u,v)$ be the fraction of $p'$ passing both tests. For any fixed $r$, take the slice of $\sigma$ normalized by the **uniform** mass of $r$, so the mean of the slice masses is the original mass. The three pair projections of the slice are at most $C$ times uniform, by the three triple bounds involving $r$. The edges $A,B$ together with the edge $q<\tau$ on $(u,v)$ form at most a $\tau$ fraction of triangles in the independent three-part law. By triangle removal choose $\tau=\tau(m,C)>0$ small enough to cover these triangles by edge sets of total normalized size below $m/(2C)$. The version with different part sizes follows by cloning each part uniformly to a common size and averaging the resulting covers over a random representative per vertex. Thus every slice loses at most $m/2$ mass to $q<\tau$. Integrating, adjoining $p'$ and requiring both new tests retains at least $m\tau/2$.

Now group $p,p'$ as one vertex. All triple projections are still bounded by $C$ in their new uniform units, by dropping the new tests and using the independence of $p'$. The conjunctions are again tests of the indicated form. Slice at the grouped vertex and duplicate $r$ in exactly the same way, using $m\tau/2$ in place of $m$. This proves the assertion and retains the actual original tuple.

### 2.2. Alternative proof allowing all four faces

We recall the precise removal step. Let the independent law on four finite sets be the product of uniform laws. Impose any four tests on the three-coordinate faces, with unused tests identically one. Suppose a subprobability $\sigma$ of mass at least $m>0$ is supported on successes, and each three-coordinate projection is at most $C$ times uniform product there. Then under the independent law the success probability is at least $\eta(m,C)>0$. Otherwise [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) covers the successes by face sets of total product mass below $m/C$, which is impossible.

Keep the actual draw from $\sigma$ and take an independent fresh copy of the first variable. Require all tests both with the original and the fresh value. The retained mass is still bounded below. Indeed let $q$ be the probability to pass with the fresh value given the other three coordinates. Adjoin $q<\eta(m/2,C)/2$ to the opposite face. Its intersection with all tests under product has mass at most $\eta(m/2,C)/2$, hence mass below $m/2$ under $\sigma$. Thus the mass surviving duplication is at least $m\eta(m/2,C)/4$. Group the two copies as one vertex, with uniform product as reference. Projection bounds remain $C$ by dropping the new requirements and using independence of the fresh draw. Tests are still on faces, by taking conjunctions. Repeat for the second vertex. In particular with positive mass all four combinations of the first two variables pass, keeping both original values. This is the argument of diagonal removal §2, without conditioning the original draw on a new product event.

## 3. Two faces and an actual corner

Use independent variables $h,p,r,v$ and set $u=prv$. For fixed $h$ the four variables in the removal step are $p,r,u,v$. Every three have uniform product law. For $P,R$ in the first two slots define
$$
 \begin{split}
 t_{PR}&=PR,\qquad s_{PR}=PhR,\\
 c_{PR}&=R^{-1}P^{-1}u,\qquad a_P=PhP^{-1}u,\\
 b_{PR}&=PhRv,\qquad w_R=R^{-1}hR v .
 \end{split}                                                      \tag{2}
$$
Impose the two face tests
$$
 \begin{array}{ll}
 (P,R,u): & (u,c_{PR}),\ (a_P,c_{PR})\in E,\\
 (P,R,v): & (b_{PR},w_R),\ (b_{PR},v)\in E .
 \end{array}                                                       \tag{3}
$$
In each line the labels are $t_{PR},s_{PR}$ in that order. In the first line the second row is independent of $R$, and in the second line the first column is independent of $P$.

At the original $p,r$ we have $c_{pr}=v$ and $a_p=b_{pr}=x$ with $x=phrv$. The four requirements reduce to three cells
$$
                         (u,v),\quad (x,v),\quad (x,w_r).
$$
The first and last have common label $t=pr$ and $x=t w_r$. The variables $t,v,w_r$ are independent uniform by conditioning on $r$. A positive fraction of such corners lie in $E$. Indeed use the graph on rows, columns, labels given by the three shadows of $E$. Its at least $\delta n^2$ edge-disjoint triangles give $\Omega_\delta(n^3)$ triangles by triangle removal. Each graph triangle $(x,v,t)$ gives exactly the three required cells, by Latin uniqueness. Repetitions are harmless here.

Consequently for a positive fraction of $h$ the original law restricted to (3) has positive mass bounded below in terms of $\delta$, with face domination one. Apply §2 at each such $h$, duplicating $p$ by $p'$ and $r$ by $r'$. Thus with probability $\Omega_\delta(1)$ over the six independent variables
$$
                    h,p,p',r,r',v,\qquad u=prv,                  \tag{4}
$$
the tests (3) hold for all $P\in\{p,p'\},R\in\{r,r'\}$. The equality defining $u$ is kept at the original corner only.

## 4. The closed walk

Put $T_j(a,b)=(j b,j^{-1}a)$. This map swaps the two crossed positions associated to matching edges of label $j$. For clarity the walk below starts and ends at the original corner $(x,v)=(a_p,v)$. The two marked cells required in each step are precisely the two cells of that step's label from the indicated pair of faces in (3).

| step | label | position after the step |
|---|---|---|
| 0 | — | $(a_p,v)$ |
| 1 | $t_{pr}$ | $(u,w_r)$ |
| 2 | $t_{p'r}$ | $(b_{p'r},c_{p'r})$ |
| 3 | $s_{p'r}$ | $(a_{p'},v)$ |
| 4 | $s_{p'r'}$ | $(b_{p'r'},c_{p'r'})$ |
| 5 | $t_{p'r'}$ | $(u,w_{r'})$ |
| 6 | $t_{pr'}$ | $(b_{pr'},c_{pr'})$ |
| 7 | $s_{pr'}$ | $(a_p,v)$ |

For example at step two the two matching edges are $(u,c_{p'r})$ and $(b_{p'r},w_r)$. At step three they are $(a_{p'},c_{p'r})$ and $(b_{p'r},v)$. Each row of the table follows just by crossing these two edges. If the two $F$-colours differ across every step, a bit flips seven times and returns to itself. Hence at some step they agree.

For use **before imposing (3)** each step has the uniform law of a label and two independent matching columns. Here are the column pairs and an input occurring once in their relative element, absent from the label. Write the first column as $c$ and the second as $w$.

| step | $c$ | $w$ | private variable in $wc^{-1}$ |
|---|---|---|---|
| 1 | $v$ | $w_r$ | $h$ |
| 2 | $c_{p'r}$ | $w_r$ | $p$ |
| 3 | $c_{p'r}$ | $v$ | $p$ |
| 4 | $c_{p'r'}$ | $v$ | $r$ |
| 5 | $c_{p'r'}$ | $w_{r'}$ | $h$ |
| 6 | $c_{pr'}$ | $w_{r'}$ | $r$ |
| 7 | $c_{pr'}$ | $v$ | $r$ |

Indeed $c=R^{-1}P^{-1}prv$ and $w$ is a fixed left translate of $v$ given the first five variables. At the listed step $wc^{-1}$ is uniform even after fixing the other four of the first five variables. The label is uniform and determined by those four. Finally $c$ is independently uniform by $v$. Thus the total probability of any step using equal columns is at most $7/n$. The union bound on the other steps of equal colour gives (1). We have not assumed any independence among the seven steps.

## 5. The half bound

On a contrary sequence for the second conclusion of §1, the mark $E$ has density at least $1/2-o(1)$ with only $o(n^3)$ marked matched rectangles in the prescribed orientation. By [half cap §1](half-cap.md), its density tends to $1/2$ and $1_E$ differs from $1/2$ in cut norm by $o(1)$. For clarity apply the uniform upper rectangle bound also to the other three blocks of the cut to get the lower bound. On ordered pairs of marked matching endpoints, the sum of the two crossed indicators has average one up to $o(1)$ in the full denominator relative to the pair mass. Indeed at each label use the cut on the two endpoint sets, as in [label flips §1](label-flips.md). Both crossed indicators equal one only $o(n^3)$ times, hence they also both equal zero only $o(n^3)$ times. This contradicts (1) with $F=1_E$.

This supersedes (3) of label flips on groups. It uses no power map distribution or claim on general group density recurrence.

## 6. Checks and extension

The [finite checker](code/check_codex_seven_switches.py) checks all 71,266 independent six-parameter inputs over six small groups, including $S_3$, with a test of every three-coordinate root marginal, the cell incidence table, the seven ordered matching laws and closure. On the chosen partial examples 12,022 inputs passed all faces, including 354 on $S_3$ with all seven switches nontrivial. These small counts have no asymptotic significance. [Metric switches](metric-switches.md) transfers the conclusion to a dense separated metric chart by rounding the two label predictions only. The removal and metric proofs remain hand arguments. Section 2.1 suffices also in the metric case.
