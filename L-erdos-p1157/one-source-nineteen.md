# Two changes of coordinate starting from one page axis

[PROOF, provisional hand proof] The choice of initial part matters if
the three squared sums of the raw page matrices differ. This is a
count of missing triples with owners. The basic two-law inequalities
are [short triangles §2](short-triangles.md) and, for the lower density
range only, the computer-assisted [cyclic rows §1](ramsey/cyclic-rows.md).
The improvement in §§4–6 uses [projected negatives](projected-negatives.md)
and no finite search.

## 1. Statements

Fix an arbitrary source part $X$. Write $A=A_X$ for its raw page
matrix, $K=\operatorname{tr}A$, $r=\operatorname{tr}A^2$.
Assume $r=o(n)$, which implies $K/n\le\sqrt{r/n}=o(1)$.
Write $U_b$ for the number of originally missing triples having
all pair owners and word cost at most $b$.

* At $\liminf(d^2(1-d)^2-d(1-2d))>0$, one has
  $U_{19}\gg n^3/r$, using the source and either designated second
  part. At $\liminf d>620/1551$, the cyclic rows input gives
  $U_{21}\gg n^3/r$. No regularity is needed.
* At $w=\max_V\mathbb E_{v\in V}|d_v-1/2|=o(1)$ use a prescribed
  second part $Y$. Let $B$ be the matching image of $A$ through $Z$.
  Let $U^{\rm path}_1$ count the originally missing triples with three
  owners obtained by changing one coordinate of an entry on the
  support of $A,B$ or $A^2$, costing at most $9,11,17$ respectively.
  Put
  $$
           v=w+K/n+\sqrt{rU^{\rm path}_1/n^3}.
  $$
  If $v=o(1)$ then
  $$
        \boxed{\quad U_{19}\gg \frac{n^3}{r\sqrt v}
                           =\omega(n^3/r).\quad}                  \tag{1}
  $$
  A family of the indicated size has proofs changing both coordinates, with the
  two opposite crosses absent. Each of the two branches uses a
  separate split cube on the **same** part $X$. One branch adds
  two cells through a fresh pivot, transporting its comparison to $Y$.
  One may obtain both minimum costs exactly nineteen after deleting
  at most $\epsilon n^2$ entries, retaining this order of targets,
  $\Omega_\epsilon(n^8)$ ordered injective certificates per target
  and $\Omega_\epsilon(n)$ vertex-disjoint owner triangles.

In particular $U_{17}=o(n^3/r)$ suffices for the second conclusion
at $w=o(1)$, since it bounds the restricted count from above. In (1)
the surviving targets can even be required to have **word cost exactly
nineteen already in the original table** if $U_{17}=o(n^3/r)$:
discard those counted there, and use that any word proof has odd
length by taking total exponent on one part. This extra assertion
concerns word cost only, prior to deletion.

## 2. Setting up uniform priors from a single source

For a current part $V$ take the raw law $\lambda_D$ if it is $X$,
or its transport $\mu_{D,z}$ from $X$ through the remaining part
as in projected negatives §3. Write $p_i$ for these subprobabilities,
$\omega_i$ for their prior weights, $a_v=n\sum_i\omega_i p_i(v)$
and $R=n\sum_i \omega_i p_i p_i^\top$. Every $a_v\le1$ and
$\|R\|_F^2\le r$ by averaging partial injections. The pair support
uses word comparisons of cost at most eight or ten.

For a small threshold $\gamma>0$, the total normalized entry mass
on $X$ with $a_x<\gamma$ is at most $\gamma^{1/4}$, by counting
rectangles on the opposite shadow of just those entries as in
[short triangles §3](short-triangles.md). On a transported part,
say $Y$,
$$
               a_y=\frac1n\sum_{x,z} T(x,y,z)a_x .
$$
Thus the mass of entries on $a_y<\gamma$ is at most
$\gamma^{1/8}+\sqrt\gamma$: first discard $a_x<\sqrt\gamma$,
then count the remaining entries at each low $y$.

On active vertices $a_v\ge\gamma$ use vectors
$w_i(v)=p_i(v)/a_v$, zero otherwise. Choose index $i$ with weight
$\omega_i b_i$, $b_i=\sum_v w_i(v)$, and conditionally draw iid
from $w_i/b_i$. Complete the missing marginal by private singletons
for inactive vertices of weight $1/n$ each. These are probability
mixtures of uniform mean. In charged tests a private key occurs
at a low vertex of the base entry. The total loss is as just bounded,
since the base letter of that part is uniform before requiring the
entry and the opposite initial draw is independent uniform.
The unused opposite draw is integrated out in a single change.
Discard also keys with $b_i<\tau$ at loss at most $\tau$ per used part.
The remaining pair masses are bounded entrywise by
$$
     \sum_{i:b_i\ge\tau}\omega_i w_i(v)w_i(v')/b_i
                    \le R(v,v')/(n\tau\gamma^2).                 \tag{2}
$$

## 3. Pushing forward to the target

Use independent priors on the two designated axes. By short triangles
(7a), the density margin gives fixed positive mass in a single or an
induced double change. For the other threshold use the three priors
and cyclic rows (1) on the six orders. Choose $\gamma,\tau$ small
relative to the margin so a fixed positive mass remains in a test.
For a single change the target weight has squared sum $O(r/n^3)$
by (2) and uniqueness of the owner of the two unchanged coordinates.
For a double change write the two retained pair laws as $P/n,Q/n$,
so $P,Q$ have row and column sums at most one. At fixed pivot $z$
the target mass is bounded by the matrix
$$
                 n^{-2} P^\top M_z Q,\qquad M_z(x,y)=T(x,y,z).
$$
Hence its squared sum over all targets is at most
$\min(\|P\|_F^2,\|Q\|_F^2)/n^3$ by the contraction bounds.
In either case targets that are actual entries cost $O(\sqrt{r/n})$
by Cauchy. Another Cauchy gives $\Omega(n^3/r)$ distinct missing
targets. The cost is at most one plus the costs of the compared axes.
For the first threshold at most one of them uses transport. For the
second both may do so. This proves the first assertion. In particular
one must distinguish a prescribed path with single-coordinate tests
from an unrestricted length cutoff of twenty-one or higher.

## 4. A smaller squared sum on the transported side

Under the second hypothesis of §1 we can use the original two raw
laws, with no private keys. Let $S,S',e$ be the single tests from
$A,B$ and the single test from the square $A^2$ respectively, with
the uniform base step. By target Cauchy as in
[projected negatives §5](projected-negatives.md),
$$
                 S,S',e\le K/n+\sqrt{rU^{\rm path}_1/n^3}.
$$
Both $A/n$ and $B/n$ have total mass bounded below. For $A$ this
follows from $d^8$, and for $B$ by Jensen on the common fractions
as in projected negatives §4. Write their masses as $M,M'$.

In the product of these two raw pair laws on $(x,s),(y,t)$ the
following event has mass at least $MM'/16-o(1)$:
$$
   T(x,y,z)=1,\quad F(s,y)=F(x,t)=0,\quad
              G(s,z)=H(t,z)=F(s,t)=1 .                           \tag{3}
$$
Here $z$ is determined when $F(x,y)=1$. By the signed degree identity,
at an actual base $G(s,z)=1-F(s,y)$ except at cost at most $2S+w$
using the opposite marginal bound, and likewise for $H$ at cost
$2S'+w$. Expand $F(x,y)(1-F(s,y))(1-F(x,t))F(s,t)$ at half.
The signed degrees on the two conditional laws are $o(1)$ in mean
square against uniform input by the same identity, so each nonempty
proper term is $o(1)$ by integrating a degree-one vertex. The full
term is nonnegative by the conditional box square. This proves (3).

For $B$, retain $B_0$ of projected negatives (3)–(4) with fixed
small $b$ and $c=C r/n$ for a large fixed $C$. Thus
$$
             \|B_0\|_F^2\ll r\sqrt v,\qquad
             \max_{y,t} B_0(y,t)\le C r/n.                        \tag{4}
$$
Its additional minus test is on the physical pivot used **inside**
the transport, distinct as a slot from the base pivot. The discarded
mass can be made smaller than any fixed constant by the cutoffs.
In $A$ discard entries above $C r/n$ at loss at most $1/C$ in
$A/n$. These are restrictions of the two product factors, leaving
positive mass. By §3 and (4) the squared sum of the target masses
is now $O(r\sqrt v/n^3)$. This proves (1), including that actual
targets have negligible mass. In fact (1) is valid with
$v=w+S+S'+e$ when these tests tend to zero; only this smaller
quantity was used for the error terms.

## 5. Injectivity

Use ordered diagrams in the two independent raw branches, in units
$n^{-5}$ and $n^{-6}$ before summing at the base. The first is a
split cube with endpoints $x,s$. The second is another split cube
with endpoints $i,j$ and two additional entries $(i,y,a),(j,t,a)$.
The tests in §4 select whole diagrams. A split cube has negligible
internal coincidence mass by [eight count §3](eight-count.md).
At fixed second cube the two extra entries introduce no collisions
except for $O(1)$ choices of $a$, by injectivity at $i,j$. Every
individual slot vertex in either branch has mass at most $1/n$ at
a prescribed value, by fixing a vertex of one rectangle and then
choosing the partner page, or by the fresh matching choice in the
two extra slots. Thus cross-branch coincidences cost $O(1/n)$.

For clarity, the rest of the exclusions follow the argument of
[page blocks §7](ramsey/page-blocks.md), now on these branches.
The base and the three owners are
$$
                (x,y,z),\quad (s,p,z),\quad (u,t,z),\quad(s,t,w').
$$
They have the required separations since both crosses are absent
and the target is missing. To forbid $z$ or $w'$ specified by one
branch fixes an endpoint on the other, costing $1/n$. To forbid
$p$ specified by the first branch, $s,p$ determine $z$, hence $x,z$
determine $y$. If specified by the second branch, fix that branch.
Each $x$ gives at most one $z$ and hence at most one $s$, costing
$O(r/n)$ in total by the first pair cap. Use the other pair cap in
the transposed argument for $u$. This proves injectivity outside
negligible mass. The pattern uses $13+16+4=33$ distinct vertices.

## 6. Protection and supply

In the pattern, $p,u,w'$ are private to the three owner slots.
Their coefficients must vanish in every integral proof. Thus the
coefficient of the base is one and both comparisons must carry
one unit, with the two additional matching entries forced in the
transported branch. The split-cube alternation gives cost at least
$1+8+10=19$. Word substitution achieves the upper bound.
[Letter exact §3](letter-exact.md) protects this lower bound by a
single deletion and retains fixed positive diagram mass.

Discard targets with fewer than $c_\epsilon n^8$ ordered injective
derivations, at cost at most $c_\epsilon$ by the weight $n^{-11}$.
Each target pair has mass at most $1/n^2$ by the independent pair
marginals and the actual base matching. Hence every vertex in one
of the three owners has mass at most $1/n$. Greedy disjoint selection
gives the claimed linear order. Since the squared sum only decreased,
(4) and the Cauchy step give the same order of distinct targets after
deletion. Nothing in this step asserts an additional occupied pair of
tips in the original host.
