# A local upper bound at both ends of each original gap

Local manuscript continuing [constant-sign stars](quadrangle-homogeneous-stars.md).
This applies to arbitrary positions on the original cyclic
lists. The actual upper bound in §4 retains the original
quadrangle weight, including $U/W_{ab}$. Only the local tests
use the separate four-weight crossing count.

## 1. The test and result

Use at most $n$ planar marks and at most $n$ distinct circles
with selected lists. An occurrence is a pair $(x,C)$ consisting
of a mark and its selected circle. Its two positions are the
two original incident gaps, with no change of indices at any
stage. Short lists of length below three are allowed in the
count of occurrences and have no usable gaps.

Fix $0<g_x\le 1$ with $\sum_x g_x^{-1}\le Bn$ for a fixed
$B$. Typically $g_x=\min(1,w/d_x^0)$ for positive original
selected degrees and 1 elsewhere, or the original $\gamma_x$
on marks of positive retained degree and 1 at the other marks.
For a family of original physical gap copies $\mathcal A$,
count ordered choices of four copies in the cycle
$a,C,p,D,b,F,q,E,a$ such that

* all four copies belong to $\mathcal A$, are minor, and are
  graphs over the horizontal axis, with distinct horizontal
  coordinates of the physical marks,
* the four marks are distinct, not on any one generalized
  circle, and each support contains just the two specified
  vertices among them, with actual slack rank four,
* the copies on $C,F$ meet in exactly one transverse
  interior crossing and have no other contact.

Give each choice the weight $g_ag_pg_bg_q$. Write $Y(\mathcal A)$
for this sum. The two roles are crossing ($C,F$) and completing
($D,E$). For a copy $e$, let $L_\times(e;\mathcal A)$ and
$L_\circ(e;\mathcal A)$ be its loads in these two roles.
Each role sums to $2Y(\mathcal A)$. An unused copy has both
loads zero. Use the same fixed $g$ throughout, including
in subfamilies. The test may insist that all four arcs are
of the same branch type and the two rows are to the left of
the two columns, allowing either choice of branch. In this
version we use the order $a,b$ for the rows and $p,q$ for
the columns, counting all assignments satisfying the conditions.

Let $\mathcal S$ be any $c$ of the circles. With $\mathcal A$
containing all their original gaps, put
$$
     H(x,C)=\max_{e\text{ incident at }(x,C)}
             \min\{L_\times(e;\mathcal A), L_\circ(e;\mathcal A)\}.
$$
Set $H=0$ at the short lists above. The principal upper bound
is, for any $t\ge0$,
$$
 \boxed{\quad
 \#\{(x,C): C\in\mathcal S,\ H(x,C)\le t\}
 \ll_B n+(nc)^{2/3}+(t n^4 c^2)^{1/5}.
 \quad} \tag{1}
$$
In particular at threshold zero this is a point-circle bound
of the desired order for all occurrences where **neither**
incident gap participates in both roles. Each role may use
different witnesses, but the same physical gap at the
occurrence must support both. Tests on just the $c$ circles
suffice.

## 2. A local lower bound for arbitrarily specified occurrences

Take an arbitrary set $\mathcal E$ of $e$ occurrences on these
$c$ circles, with
$$
 e\ge A_B\big(n+(nc)^{2/3}\big),\qquad W=e/n,\qquad
 k=e^3/(n^2c^2),
$$
where $A_B$ is a sufficiently large constant. Let $N(\mathcal E)$
be the union of their incident physical gaps. We prove that
there is $\mathcal G\subseteq N(\mathcal E)$ of size at least
$e/3$ such that **every** subset $\mathcal H\subseteq\mathcal G$
of size at least $e/6$ satisfies
$$
 \boxed{\qquad Y(\mathcal H)\gg_B e^6/(n^4c^2).\qquad} \tag{2}
$$
We count original gaps only. Concatenating two gaps across an
omitted occurrence would invalidate this statement.

### Preparation [LIT + PROOF]

For $c\le n^{3/4}$ the hypothesis is empty for large $A_B$.
Indeed all consecutive minor pairs of multiplicity larger
than an absolute constant cost $O(c^{3/2}\log(2n)+c)$ by
[Ezra, Raz, Sharir and Zahl, Theorem 1](https://arxiv.org/pdf/2012.04204)
with the cyclic three-color convention. This is
$O((nc)^{2/3}+n)$ in this range. All other gaps satisfy
the ordinary bounded-multiplicity crossing bound with $O(c^2)$
crossings. Short lists and turns at least $\pi$ cost $O(c)$.
This proof uses the full original marked lists of the $c$
circles to bound $e$ from above.

For $c>n^{3/4}$ put
$$
 P=(c^2/n)^{1/3}\ge n^{1/6},\qquad
 R=P^{1/3+1/100},\qquad u=P^{9/20},\qquad V=P^{1/2+1/100}.
$$
Use rounding as needed. We have $W\ge P$, $k\ge A_B^3$,
$|N(\mathcal E)|\le 2e$. Delete the short lists, large turns
and nonmonotone gaps at cost $O(c)$. Delete pairs of
multiplicity above $R$. This costs $o(e)$ by the same lens
bound since
$$
 c^{3/2}P^{-1/2}\le nP,
 \qquad \log(2n)P^{-3/200}=o(1).
$$
All deletion costs here count physical copies prior to the
bipartition.

Let $d_x$ denote the number of copies of $N(\mathcal E)$
at $x$ before the cuts. We have $\sum d_x\le4e$. Put
$f_x=\min(g_x,W/d_x)$ at positive degrees and $f_x=g_x$
otherwise. Then $\sum f_x^{-1}\le(B+4)n$.
Apply [the grid separator proof, §7](quadrangle-planar-partition.md)
to the arrangement of the $c$ circles, adding all selected
marks on them as vertices, using terminal costs $f_x^{-1}$.
For clarity, the degree-square bound on arrangement vertices
is $O(c^2+n)$: the extra vertices with only one incident
circle occur at at most $n$ marks plus $O(c)$ artificial
subdivisions. This is $O(c^2)$ in the present range.
Choose a large constant $A_0$ and use a nonsingleton part
cost bound of order $A_0^2 c^2 n/e^2$. The grid proof gives
$O_B(e/A_0)$ cuts. Each cut costs at most one original gap.
We may suppose $c^2n/e^2\gg1$ from the elementary incidence
estimate $e\ll n+\sqrt n\,c$, obtained by counting pairs of
circles at marks. The nonsingleton parts satisfy
$$
   \max_i\sum_{x\in i} f_x^{-1}\ll_B c^2 n/e^2\le P,\qquad
   \sum_i\left(\sum_{x\in i}f_x^{-1}\right)^2
            \ll_B c^2 n^2/e^2. \tag{3}
$$
The first bound allows its implicit constant. Fix $A_0$
so at most $e/100$ gaps are lost.

Use the [medium and large carrier argument](quadrangle-extended-scales.md)
on the remaining copies with $u,V$ above. The medium count
divided by $e$ is at most
$$
 O_B\left(n^{o(1)} R
       \big(V+P/u+P^2/u^{7/2}\big)/P\right)=o(1)
$$
since $1/3+1/100+\max(51/100,11/20,17/40)<1$.
For larger labels the number of different-label paths is
$O_B(n^{1+o(1)}R^2P)=o(e^2/n)$. Cauchy makes the number of
copies discarded to get a single incident label $o(e)$.
Cases where the label is itself the support at the mark
cost $O(n)$. This leaves a matching of labeled gaps on every
list.

**Counting around the specified occurrences.** Every member
of $\mathcal E$ on a list of length at least three has two
distinct incident original gaps in $N(\mathcal E)$. Except for
at most twice the preceding losses, both are still present
before removing the matching. At least one survives its
removal. Every physical gap serves at most two occurrences.
Hence the unlabeled residual $\mathcal G$ has size at least
$e/3$, for the stated choices of constants. The argument does
not require $\mathcal E$ itself to be consecutive on any list.

### Every dense restriction [PROOF]

Take any $\mathcal H$ as in (2). Bipartition the marks,
orient, and restrict to one branch as in
[the star proof, §3](quadrangle-homogeneous-stars.md).
This retains at least $e/48$ copies. Remove endpoint pairs
of multiplicity below $\alpha_B k$. Their number of copies
is at most $O_B(\alpha_B k c^2 n^2/e^2)=O_B(\alpha_B e)$
by (3). Choose $\alpha_B$ sufficiently small and then $A_B$
large enough that $\alpha_B k\ge 100$.
The unusable columns in the star proof cost $O(nR)=o(e)$.
With factors $f_x$ its usable path count is $\gg_B e^2/n$.
The reciprocal support denominator is $O_B(c^2 n^2/e^2)$
by (3). This gives $X+(E_r+E_c)/2\gg_B e^6/(n^4c^2)$
in (1) there.

The repeated-index error, cyclic rectangles and third-vertex
cost combined are at most
$$
 O\left(e\left[R^2 W\log(2n)+R^3 u^2+
 RW((RW)^{1/3}+1+R)\right]\right).
$$
This is exactly the weighted degree and inversion calculation
of [the extended scale proof, §§4–5](quadrangle-extended-scales.md),
using $f_x d_x\le W$ and $t=1$. Divide by
$e^6/(n^4 c^2)=e W^2 k$. With $\rho=1/3+1/100$, the three
limiting powers relative to $P$ are bounded by
$$
 2\rho-1,\qquad 3\rho+9/10-2,\qquad
 \rho+(\rho+1)/3-1,
$$
all strictly negative. Thus the remaining crossings have
noncyclic vertices, no extra incidences and a single transverse
interior crossing on the chosen pair.

For rank, restore all completions within the last multiplicity
cutoff, keeping the crossing copies fixed. Among choices on
each completing pair at most two circles supply a third vertex.
Among the remaining choices at most one last choice per first
choice makes the slacks singular. This is the coordinate-plane
argument in [the original proof, §4](rank-four-quadrangles.md).
The weight for fixed vertices is unchanged. Each ordered
crossing contributes with at most a constant factor of
overcount from roles. Thus a fixed fraction of the bound
holds with actual rank four. Finally $g_x\ge f_x$ at every
vertex. This proves (2) with the fixed external weights.

## 3. Proof of the upper bound

Take $\mathcal E$ equal to the tested set on the left of (1).
If the size hypothesis in §2 fails, (1) holds. Otherwise
each gap of $\mathcal G$ has one of the two role loads at
most $t$, since it is incident to a tested occurrence. Pick
the more numerous of the two types, assigning ties arbitrarily,
to get $\mathcal H$ with at least $e/6$ copies. All events
counted in $Y(\mathcal H)$ use two copies of that same role.
By monotonicity and $|\mathcal H|\le 2e$,
$$
 2Y(\mathcal H)\le \sum_{h\in\mathcal H}
         L_{\rm chosen}(h;\mathcal A)\le 2et.
$$
Now (2) implies $e^5\ll_B t n^4 c^2$ as required.

In fact the load test can use only witnesses with all four
copies incident to some occurrence of $\mathcal E$ (possibly
different occurrences for different copies). More precisely,
if **all** occurrences of an arbitrary $\mathcal E$ pass the
low-load test using $\mathcal A=N(\mathcal E)$, then $e$ is
bounded by the right side of (1). The proof ran entirely inside
this set.

## 4. A bound for the original weighted events

Return to $I=nw$, $K_0=w^3/n$ and $\lambda=w^5/n$. The
original certified quadrangles have weight
$U\gamma_p\gamma_q/W_{ab}$ with all their original tests.
Keep only those having **any one** of their eight vertex-support
occurrences among the tested occurrences of §3 on $\mathcal S$.
Every affected occurrence has at most two original gaps,
each of total load at most $8wU=O(\lambda)$. Thus with
$t=\theta\lambda$, the weight of this subfamily is
$$
 \boxed{\quad
 O_B\left(w^6\left[
   w^{-1}+ K_0^{-1/3}(c/n)^{2/3}
              +\theta^{1/5}(c/n)^{2/5}\right]\right).
 \quad} \tag{4}
$$
For $c=n$ and $\theta=o(1)$ this is $o(w^6)$, and for
sufficiently small constant $\theta$ the loss can be made
an arbitrarily small fixed fraction. One can take a union
over any bounded number of such tests at constant cost.
In particular for each of the four physical sides one may
require that **at each endpoint** either that very gap or
its immediate neighbor on the same list at that endpoint
has both role loads $\gg\lambda$ in full-rank crossed
rectangles. The next gap and previous gap may be different
witnesses. The original gaps, diagonal weights and ordering
are never shifted in the counted family.

Equation (4) is a restricted upper bound with a standard
point-circle error term at threshold zero. It does not bound
the remaining family with abundant witnesses at all eight
occurrences.
