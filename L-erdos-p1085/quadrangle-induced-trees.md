# Induced extensions on the four actual sides

This note strengthens [adaptive lists](quadrangle-adaptive-lists.md).
The final section works on the original quadrangle measure,
with its eligibility tests, $U$ and $W_{ab}$ frozen. All statements
below are local research claims with the indicated external inputs.

## 1. Log-free budgets [LIT + PROOF]

The independent audit pointed out [B. Janzer, O. Janzer, A. Methuku
and G. Tardos, Corollaries 1.8, 1.11 and 1.12](https://arxiv.org/pdf/2411.07188#page=3).
Corollary 1.8 is a precursor for existence of self-crossing four-cycles.
Here we need weighted supersaturation with additional geometric tests.
Corollary 1.11 supplies the hereditary $O(c^{3/2})$ cutting bound.
Apply [the cutting transfer, §1](quadrangle-cutting-transfer.md)
with $\rho=3/2$, using the closed-arc coloring and perturbing
paired lenses for the proper-crossing hypothesis. This gives
$$
 M_r\ll c+c^{3/2}r^{-3/2}
$$
for the total number of consecutive minor copies of multiplicity
at least $r$ for $r$ above an absolute constant. In particular
the transfer is applied to subfamilies of true circles, and
perturbation is used only in the cutting step.
By Corollary 1.12 for true circles the full incidence count is
$O(n+(nc)^{2/3}+n^{6/11}c^{9/11})$ for $c\le n$.

Keep the notation $e,W,k,P,B$ of the adaptive proof. When
$c>n^{3/4}$, $P=(c^2/n)^{1/3}\ge n^{1/6}$ and
$$
 W=e/n=P k^{1/3},\quad k\ll P^{3/11},\quad
 R=\lceil C P^{1/3} k^{-2/9}\rceil .
$$
The mixed incidence term is at most $nP^{12/11}$. Since
$c^{3/2}\le nP^{3/2}$ the lens loss is $O(c+C^{-3/2}e)$.
Choose the absolute constant $C$ large for a loss below $e/100$,
or adapt it to any smaller fixed loss. Keep $u=P^{39/100}$
and $V=P^{51/100}$. All power savings in the preparation and
in (2) of the adaptive proof persist. In particular for $1\le j\le k$,
$$
 \frac{j^2 R^2}{kW}\ll P^{-1/3}k^{2/9}\ll P^{-3/11},
 \qquad
 \frac{j^2 R}{kW}\ll P^{-2/3}k^{4/9}\ll P^{-6/11}.
$$
Thus the sequential budgets there can be taken to be
$$
 F_0=\lfloor\delta_B P^{3/11}\rfloor,\qquad
 G_0=\lfloor\delta_B P^{6/11}\rfloor .
$$
Take $\delta_B>0$ small enough to absorb the resulting fixed
fraction of (3) there. In particular fresh marks and supports
alone can be required along a path of length a small constant
times $K_0$ when $c=n$.

For the partition, the [grid proof](quadrangle-planar-partition.md)
also has a direct literature alternative identified by the audit.
Use [Aleksandrov et al., as given in Maheshwari and Zeh, Theorem 6.1](https://web.cs.dal.ca/~nzeh/Publications/planar_separators_sicomp08.pdf#page=24)
on the simple underlying arrangement graph with original multidegrees
as vertex costs and the desired terminal masses as vertex weights.
For total mass $M$ and threshold $b<M$, take $t=b/M$ and cut
all original edges incident to the separator. The cost is at most
$4\sqrt{2\sum D_v^2 M/b}$. Every nonsingleton component has
weight at most $b$. Use a finite limit for zero weights. For
$b\ge M$ use no cuts.

## 2. Conditioning on both remaining copies [PROOF]

Fix integers $m,j\ge1$. In the adaptive process use the
same sequential rules with budgets
$$
 F=F_0+20m\lceil P^{1/4}\rceil,\qquad G=G_0 .
$$
Also allow the following tests **simultaneously** at $h=ap$.
For each of the three other positions $pb,aq,bq$, after fixing
the other two physical copies exclude up to $20m$ choices of
support at that position. At this point all four marks are
known. The rules are arbitrary functions of the indicated
arguments, fixed for the test. A fixed endpoint pair and a
fixed support determine at most one minor gap on the list.

The number of occurrences with neither original incident gap
surviving $j$ rounds at load threshold $t$ is at most
$$
 \boxed{O_B\left(n+(mj)^{1/3}(nc)^{2/3}
                +(j^3t n^4c^2)^{1/5}\right).} \tag{1}
$$
As before the small-$c$ case is automatic. Otherwise we may
assume $k\ge C_B m j$ for a sufficiently large fixed $C_B$.
Repeat the proof with a common failed round and role and the
weights $f'_x$ of §3 there. For the extra sequential exclusions,
the ratio to the part lower bound is at most a constant times
$$
 mP^{1/4}\frac{j^2R^2}{kW}
 \ll P^{-1/12} k^{2/9}\ll P^{-1/44}.
$$
Here we used $m j^2\le k^2$.

For the new conditional support tests, first take $bq$ as the
last position. Sum over $pb,aq$, paying $f'_p$ and $f'_a$
respectively. This costs at most $W_i^2$ at fixed $h$ before
the factor $20m$. For $aq$ last, sum first over $pb$ and
then over $bq$, using $f'_p$ and $f'_b$ in succession.
The bound is the same. Reflect to handle $pb$ last.
This includes either role of $h$, with a bounded factor for
ordered positions. The ratio to $W_i^4$ is
$$
 O(m h_i/W_i^2)=O(m\beta_i/W_i)=O_B(mj/k).
$$
Choose $C_B$ large enough and absorb. The Hölder estimate is
unchanged and proves (1).

## 3. Induced extension inside a part [PROOF]

In the preparation, before the matching deletion, additionally
discard each gap whose **own support** contains at least
$r_0=\lceil P^{1/4}\rceil$ marks of its part, counting even
unselected incidences. This is cheaper than an exclusion on
all carriers through an endpoint pair. For a part of $s_i$
marks, each incidence on such a circle accounts for at most
two discarded gaps there. By the rich-circle bound in
[extended scales, §3](quadrangle-extended-scales.md), summed over
parts with $s_i\ll_B P$, the loss is at most
$$
 O_B\left(n^{1+o(1)}
       (1+P/r_0^2+P^2/r_0^{9/2})\right)
 \le n^{1+o(1)}O_B(1+P^{1/2}+P^{7/8})=o(e).
$$
After all preparations run §2 **internally** on the remaining
unlabeled family $\mathcal G$. Every attachment along one of
these gaps stays in the same part since all other gaps share
endpoints along a connected cycle.

Start with a surviving gap of depth $j$, or with a full-rank
quadrangle in this part with all four gaps surviving to that
depth. At each step choose an available side of positive
depth and prescribe either role. Attach a crossed full-rank
rectangle there. Its three new gaps receive depth one less
than that of the chosen side. The chosen side retains its
original depth and can be used again with the enlarged history.
The choices can be made adaptively in any order
respecting these rules, for at most $m$ attachments overall.
At every step more than $t$ in four-factor weight of eligible
choices remains even with external sequential lists of budgets
$F_0,G_0$.

Indeed at most $4+2(m-1)$ marks and $4+3(m-1)$ supports
have already been used. For each new mark forbid all old
marks and all marks in the part lying on old supports. This
uses at most $20m r_0$ entries. Each new support has a new
mark, so it differs from every old support. For each new
support forbid passage through every old mark other than
its prescribed endpoints. With both endpoints specified there
is at most one circle through them and each distinct old
mark. These exclusions fit the conditional tests of §2.
The attached rectangle itself has exactly its eight prescribed
incidences among its four vertices and supports. Induction
shows that on **all** the constructed marks and circles the
full geometric incidence relation consists precisely of the
specified pairs. This is the meaning of induced here.
The claim imposes no condition on contacts outside these
marks or on the rank of a larger square submatrix.

Consequently (1) holds also for the number of occurrences
at which neither adjacent gap permits this induced construction
from a single gap. To see the quantifiers, take these failed
occurrences as $\mathcal E$ and prepare $\mathcal G$ from
$N(\mathcal E)$ with the extra deletion above. Every gap of
$\mathcal G$ must fail the internal depth process by round $j$,
since an internal survivor gives the construction on the
original input. Thus we obtain the same common failed class
and (1). There is no assumption of a single partition working
for all possible sets $\mathcal E$.

## 4. A single surviving family for the original measure [PROOF]

Return to the [original excess sequence](rank-four-quadrangles.md).
Take $c=n$ as a budget, $e=I=nw$, $P=n^{1/3}$,
$W=w$, $k=K_0=w^3/n$, $\lambda=w^5/n$. Use the four-factor
weights $g_x=\min(1,w/d_x^0)$ with $d_x^0$ the original selected
incidence degree and $g_x=1$ at zero degree. Apply the preparation
to **all** original occurrences. We can make all nonmatching
losses together less than $I/100$ by the choice of constants
and taking $n$ sufficiently large. Include the rich-support
deletion of §3. Also intersect with the original pruned family
before running any rounds, accounting for the original pruning
separately. The large-label matching removes at most $D_p^0/2$
incident copies at each $p$ with $D_p^0$ the original cyclic
gap degree, since no two such copies use the same occurrence.

Run the internal process of §2 on this intersection after
matching deletion. For suitable fixed $a_0,a_1>0$, whenever
$$
             mj\le a_0 K_0,\qquad t\le a_1\lambda/j^3, \tag{2}
$$
fewer than $I/100$ additional physical copies disappear.
In fact if at least $I/100$ disappear, take a common first
round and role of size at least $I/(200j)$, restricting its
size to $\asymp I/j$. The proof of §2 applies verbatim at
scale $I$, with constants for this fixed density. For clarity,
the bipartition and branch selections are made only on the
chosen class. The multiplicity floor $\alpha' K_0/j$ costs
$O(\alpha'I/j)$ by the part bound. Choose $\alpha'$ small,
then $a_0$ small enough for this floor to exceed 100 and for
the last-position cost to be absorbed. Take $\delta_B$ in §1
small for this density too. The conclusion $It/j\gg w^6/j^4$
contradicts (2) for small $a_1$. Call the survivor family
$\mathcal H$. Every surviving side is available to depth $j$
in the same parts. Later attachments use the successive
shallower layers, all contained in the prepared family.

## 5. Returning to the frozen denominator on all four sides [PROOF]

We prove the following stronger statement than an occurrence
test. For (2) a subfamily of **original certified quadrangles**
of original weight $\gg w^6$ has all four actual gap copies in
$\mathcal H$. It can therefore start the induced construction
of §3 simultaneously from its four sides, with the $m$ attachments
shared across the four trees. The root quadrangle need not
itself be crossed. Every added quadrangle is crossed.

Use the original $D_p,\gamma_p,W_{ab},U$, original good marks
and original multiplicity ceiling $R_*=\lceil n^{1/8}\rceil$.
Write $d_p$ for the degree in $\mathcal H$. By the original
good-mark bound, $\sum_{\rm good} D_p\ge I$ and $D_p^0\le1.1D_p$
there. Thus
$$
 \sum_{\rm good}d_p\ge 0.45\sum_{\rm good}D_p-0.04I
 \ge 0.4I .
$$
Here each additional nonmatching loss is charged twice, and
the original pruning is already included in $D_p$.
Since $\gamma_p D_p\ge w/2$ at good marks and $\sum D_p\le2I$,
$$
 \sum_{\rm good}\gamma_p d_p^2
 \ge \frac w2\frac{(\sum_{\rm good}d_p)^2}
                     {\sum_{\rm good}D_p}
 \ge 0.04Iw . \tag{3}
$$

Strengthen original eligibility at a good $p$ by forbidding
every inverted line containing at least
$T=\eta U/R_*^2$ points of the **original** punctured two-step
ball, with $\eta=10^{-6}$ fixed. The line count is still
$o((D_p/R_*)^2)$ uniformly, by §3 of the original proof with
a smaller fixed constant. Give the inverted neighbors their
multiplicities in $\mathcal H$. Every line of positive mass
has mass at most $R_*u=o(D_p)$, since its inverse carrier
passes through $p$ and a surviving side endpoint and all
the neighbors are in the part of $p$. Here
$R_* u\ll n^{1/8+13/100}=o(n^{1/3})$.
The sum of squared masses over the forbidden lines is
$o(D_p^2)$. Indeed lines below $A R_*$ contribute $o_A(D_p^2)$
for any fixed large $A$ by the cardinality estimate. Above
that threshold sum the weighted line tail
$O(R_*D_p^2/z^3+D_p/z)$ dyadically up to $R_*u$ to get
$O(D_p^2/A+D_pR_*u)$. Let $A$ tend to infinity.
The repeated-neighbor error is at most $R_*D_p$.
After multiplication by $\gamma_p$ these two errors sum
to $o(Iw)$.

Write $Z_{ab}$ for this strengthened eligible path weight
on $\mathcal H$, set to zero when the **original** $W_{ab}<U$.
The latter loss is at most $C_0\epsilon Iw<Iw/40$ by the
original choice of $\epsilon$. From (3),
$\sum Z_{ab}\ge Iw/100$ eventually. Use these paths for
**both** diagonally paired choices, keeping the original
weights. Cauchy and $\sum W_{ab}\le 2Iw$ give
$$
 U\sum_{W_{ab}\ge U}\frac{Z_{ab}^2}{W_{ab}}
 \ \ge\ U\frac{(\sum Z_{ab})^2}{2Iw}
 \ \ge\ \frac{IwU}{20000}. \tag{4}
$$
For each first path, repeated and cyclic or collinear second
choices have weight at most $(T+1)R_*^2$ before normalization.
Their total normalized cost is at most
$2(\eta+o(1))IwU$. Finally all extra incidences and rank
failures cost $o(IwU)$ even in the entire original noncyclic
family by §4 of the original proof. That global estimate avoids
any lower multiplicity assumption on $\mathcal H$.
This leaves $\gg IwU\asymp w^6$ with all the original tests.
No side of the root was moved and its measure is unchanged.

Taking $m=j$ a sufficiently small constant times $\sqrt{K_0}$
gives an induced chain of that length, or any adaptive branching
pattern of that total size. Bounded depth permits order $K_0$
attachments by reusing sides. If only
freshness is needed, use §1 without the last-position tests
and take $m=j$ a small constant times $K_0$ in the same argument.
The obstruction still to be bounded is the mass of quadrangles
admitting these extensions. There is no upper estimate here on
that surviving mass beyond the original normalization.
