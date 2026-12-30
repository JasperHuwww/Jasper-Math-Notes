# Low-dimensional binary functions for Latin square lifts

[PROOF, provisional hand proof] This strengthens the upper examples of [three stars](three-stars.md). Write
$$
          \alpha=\log_2(7/4),\qquad \kappa=1/\alpha>1.23 .
$$
For arbitrarily large full Latin tables of order $n$ we obtain exactly balanced two-colourings in which each colour has at most
$$
            n^3(\log n)^{-\kappa+o(1)}
$$
four-sets on at most seven points. Every such monochromatic four-set is a Pasch. Moreover, simultaneously at all three pivots a uniform ordered matched square has **odd** colour sum with probability $1-(\log n)^{-\kappa+o(1)}$ or higher. This is an estimate on the total number of failures. The remaining even squares are too numerous to conclude the zero-failure statement in [checker lift §1](checker-lift.md).

## 1. A space of functions shared by all three parts

Take $V=\mathbb F_2^d$, $m=2^d$. Use the base triples $i+j+s=0$ in $V$. Let $W$ be an $r$-dimensional binary space of functions on $V$ containing the constants. Write $W_s=\{w\in W:w(s)=0\}$. We require, for every $s\in V$, a list $a_{s,i}\in W_s$ indexed by $i\in V$ such that
$$
        a_{s,i}(s+u)+a_{s,i+u}(s+u)=1
                       \qquad(u\ne0).                            \tag{1}
$$
This is a simultaneous requirement on $W$. Translation invariance of $W$ is unnecessary. The first index $s$ selects the list appropriate to a matching. The second index $i$ specifies an endpoint in the first of the two remaining parts in cyclic order.

The actual vertices above $i,j,s$ are respectively
$$
 (X_{XY},X_{ZX},P_x),\qquad(Y_{YZ},Y_{XY},P_y),
                       \qquad(Z_{ZX},Z_{YZ},P_z).
$$
The incident functions belong to $W$. The last functions belong to $W_i,W_j,W_s$ respectively. Each fibre has order $b=2^{3r-1}$. With $\mathbf1$ the constant one, the three equations for a triple of colour $t$ are
$$
 \begin{split}
   X_{XY}+Y_{XY}&=P_z+a_{s,i}+t\mathbf1,\\
   Y_{YZ}+Z_{YZ}&=P_x+a_{i,j}+t\mathbf1,\\
   Z_{ZX}+X_{ZX}&=P_y+a_{j,s}+t\mathbf1 .                         \tag{2}
 \end{split}
$$
Given $x,y$, evaluating the first line at $s$ determines $t$. It now determines $P_z$ in $W_s$. The other two lines give $Z_{YZ},Z_{ZX}$ uniquely. This works cyclically. Thus (2) defines a full Latin table of order $n=mb$ and two colours equally frequent in every row of each base cell in each reading. In each cell, evaluation of an incident function at the base vertex opposite that pair reads a fair bit.

For a common $z$ and base rows $i,i+u$, the base columns are $j,j+u$. The two crossed base labels are both $s+u$. Sum their colour bits using the first equation at $s+u$ for the two original triples. The two $P_z$ cancel. By (1) the sum is
$$
                        t+t'+1_{u\ne0}.                          \tag{3}
$$
The full four-position parity is thus precisely $1_{u\ne0}$. Its distribution is the same at all pivots. The crossed colours need only be opposite for $t=t'$, which differs from the stronger unconditional cross rule of [three stars (5)](three-stars.md). In either version all monochromatic squares occur above a single base cell.

At a fixed cell split each incident function $f$ into its evaluation bit $f(v)$ and the function $f+f(v)\mathbf1$ vanishing at the corresponding opposite base vertex $v$. The three bit equations are [three stars (3)](three-stars.md). In the remaining coordinates, absorbing the deterministically given $a$ into the corresponding $P$, the equations are three independent binary vector sums. The argument of [three stars §5](three-stars.md) applies with
$$
               h=2^{3(r-1)},\qquad b=4h .
$$
In particular for each colour the ordered count including repetitions at each pivot and the unordered count are exactly
$$
             Q=\frac{n^3}{8m},\qquad N=P=\frac{n^3}{32m}-\frac{n^2}8 .
                                                                    \tag{4}
$$
One can add extra binary coordinates of total sum zero to the internal triple, changing $h$ by the corresponding factor.

## 2. A local polynomial identity

For $T\subset[d]$ write $u_T=\prod_{j\in T}u_j$. If $|T|=k\ge2$ choose one element of each unordered complementary pair $\{L,T\setminus L\}$ in the power set of $T$, choosing the smaller set in size and breaking ties arbitrarily. Denote the selected family by $\mathcal L_T$. Put
$$
         B_T(i,u)=
              \sum_{L\in\mathcal L_T}(i+u)_L\,i_{T\setminus L}.
$$
Each summand becomes its complementary summand under $i\mapsto i+u$, so
$$
  B_T(i,u)+B_T(i+u,u)=\prod_{j\in T}((i_j+u_j)+i_j)=u_T .
                                                                    \tag{5}
$$
The degree in $u$ is at most $\lfloor k/2\rfloor$. At $u=0$ all summands coincide and their number $2^{k-1}$ is even. For a singleton $T=\{j\}$ take $B_T(i,u)=i_j u_j$ instead. This vanishes at zero and satisfies (5) since $u_j^2=u_j$.

Here is a sufficient condition on a family $\mathcal F$ of subsets of $[d]$. Include the empty set and all singletons. For each $A$ of size $a\ge2$ choose a core $C\subset A$ leaving $T=A\setminus C$ of size at least two. Require
$$
        C\cup U\in\mathcal F
        \quad\text{for all }U\subset T,\quad 2|U|\le |T| .         \tag{6}
$$
Take $W$ spanned by the monomials $v_D$ for $D\in\mathcal F$. At fixed $s$ set $u=v+s$. For every $A$ the functions of $v$ given by
$$
                   v_C B_T(i,v+s)
$$
belong to $W_s$ for all $i$ by (6) and the vanishing at zero. Their difference in (1) is $v_C(v+s)_T$, with unique top monomial $v_A$, and vanishes at $v=s$. For a singleton use the singleton formula with $C$ empty. Over all nonempty $A$ these difference functions are linearly independent by triangularity in decreasing degree, hence a basis of **all** functions vanishing at $s$. In particular express $1_{v\ne s}$ in this basis. The same combination of the displayed functions gives $a_{s,i}$ for all $i$. This proves (1).

The distinction between $v_C$ and $(v+s)_C$ allows a substantial saving. The former requires no proper subsets of $C$ in (6). The triangular solution may depend on $s$.

## 3. Covering by cores

We construct a family satisfying (6) of size at most $d^{O(1)}(7/4)^d$ for $d\ge2$. The following bounds use only the ordinary binomial theorem.

For each $2\le a\le d$ choose an integer $c$ with $0\le c\le a-2$. There is a list of at most
$$
            (d+2)\binom dc/\binom ac
$$
cores of size $c$ such that every $a$-set contains at least one of them. Indeed sample $\lceil(d+1)\binom dc/\binom ac\rceil$ times uniformly, bounding the probability of missing any set by $2^d e^{-(d+1)}<1$. For each chosen $C$ include all $C\cup U$ for $U\subset [d]\setminus C$ of size at most $\lfloor(a-c)/2\rfloor$. With $l=d-a$, $q=d-c$, the total cost in this layer is at most
$$
     (d+2)\binom dl
      \frac{\sum_{j\le(q-l)/2}\binom qj}{\binom ql}.             \tag{7}
$$
Here we have used the identity $\binom dc/\binom ac=\binom dl/\binom ql$.

For $l\le 3d/5$ and $l\ge3$ choose $q=\lfloor5l/3\rfloor$. For $l<3$ use $q=l+2$ at large $d$. In the first range the ratio in (7) is at most
$$
              d^{O(1)} (3/4)^l .
$$
Indeed, writing $H_2$ for the base-two binary entropy, the logarithm of the ratio is
$$
       q\big(H_2(1/5)-H_2(3/5)\big)+O(\log d)
                   = l\log_2(3/4)+O(\log d).
$$
For the binomial estimates use the largest term in the binomial probability law with success probability $j/q$ at $j$, losing at most a factor $q+1$. The sum up to the numerator cutoff costs another factor at most $q+1$. The finitely many small $l$ pose no issue. Summing these costs gives $d^{O(1)}(1+3/4)^d$. For $l>3d/5$ take just the empty core. This adds only sets of size at most $d/5$, hence at most $d^{O(1)}2^{d H_2(1/5)}$ with $2^{H_2(1/5)}<7/4$. Small $d$ can always use the full space.

By (4), $\log_2 n=d+3r-1\le d^{O(1)}(7/4)^d$. Thus $m=2^d\ge(\log n)^{\kappa-o(1)}$, as asserted. One can choose the number of extra coordinates to give $n=2^L$ for **every** large integer $L$. Take $d=\lfloor(\log_2 L-C\log_2\log_2 L)/\alpha\rfloor$ with a sufficiently large fixed $C$, and pad with $L-d-3r+1$ extra coordinates. All counts in (4) and all parity conclusions still apply.

## 4. Full Latin tables at every large order

For every large integer $n$ we can get the same upper bound for balanced colourings on a **full** Latin table, including the small even-parity count. The following argument allows four-sets on seven points.

Choose $N=2^{\lfloor(\log_2 n)/4\rfloor}$ and a table $T$ of order $N$ from §3, with base order $m\ge(\log n)^{\kappa-o(1)}$. Let $q$ be the largest odd integer at most $n/N^2$. Use
$$
                 T\times (\mathbb F_2^{\log_2 N},+)\times(\mathbb Z/q,+)
$$
of order $n_0=N^2q$ with the colour read on the first factor. Write $a=n-n_0<2N^2=O(\sqrt n)$. The ordered count for each colour and pivot is $n_0^3/(8m)$ by product sampling, and the even-parity count is $n_0^3/m$. The number of unordered monochromatic four-sets in each colour is at most $3n_0^3/(16m)$, since every one contributes at least two ordered matched pairs at some pivot. We do not require the last factor to have exponent two.

The product has a partition into $n_0$ transversals, each meeting every row, column and symbol once. In fact write $T$ as an operation $*$ on $[N]$, denote the second factor's operation by $\circ$ on the same set using fixed identifications, and take $\sigma,\tau$ from a regular cyclic group of permutations of $[N]$. For $c\in\mathbb Z/q$, pair each row $(x,y,z)$ with column
$$
                     (\sigma y,\tau(x*\sigma y),z+c).
$$
The column recovers $y$, then $x$, and $z$. The output
$$
                 (x*\sigma y,\ y\circ\tau(x*\sigma y),\ 2z+c)
$$
recovers $y$ from the first two positions, then $x$, and $z$ by oddness of $q$. As $\sigma,\tau,c$ vary, the column covers the whole column set once at each fixed row.

Select $a$ of these transversals. For transversal $j$ introduce a new row, column and symbol, with the same new index $j$ on the respective parts. Replace each of its triples $(x,y,s)$ by
$$
                    (x,y,j),\quad (x,j,s),\quad (j,y,s).
$$
Every affected old pair is still covered exactly once. Each old vertex pairs with each new vertex in another part exactly once by the transversal property. Put any Latin table of order $a$ on the three new parts if $a>0$. This gives the required full table. Keep the colours of all unchanged triples. The new triples can be coloured to make the total colour sizes differ by at most one, since each unchanged colour count is at most $n_0^2/2$. Even with arbitrary free colours, every actual vertex other than the new vertices has both degrees $n/2+O(a)$.

There are $3an_0+a^2$ new triples. At any fixed pivot, each specified triple occurs in at most $4n$ ordered matched squares over all four positions. For a matched position choose the second row, and for a cross choose the matched label. Thus any count of ordered successes or of even parity at a pivot increases by at most $4n(3an_0+a^2)=O(n^{5/2})$. More explicitly, squares containing only old unchanged triples already occur before the modification. This proves the claimed bound in every order. On any single vertex set of size $v$ take $n=\lfloor v/3\rfloor$ and at most two isolated vertices, giving $\lfloor n^2/2\rfloor=v^2/18-O(v)$ triples of one colour and at most $v^3(\log v)^{-\kappa+o(1)}$ configurations.

For the sharp threshold inside Steiner systems take instead any sequence of these $n$ with $n\equiv2\bmod 6$, and apply [three stars §7](three-stars.md). No claim that all monochromatic witnesses of the enlarged table are Pasches is needed.

## 5. The count order within these particular hosts

For any fixed $0<\delta\le1/2$, among all subsets of the host of density at least $\delta$, the smallest number of four-sets on at most seven points has order
$$
                          \Theta_\delta(n^3/m).                  \tag{8}
$$
This holds in §1 when $h\to\infty$ and in §4 for the specified parameters. The structural lower bound uses ordinary partite tetrahedron removal. In §1 it even counts Pasches. In §4 it can count **exactly seven** points because the last factor has growing odd order.

Indeed for the unextended host take the partition of all triples into $16m^2$ equal additive subtables from §1, counting both colours. In §4 use the original product and the same partition on the first factor, treating all deleted cells as unmarked. There are only $o(n^2)$ new triples. Each product piece is again an abelian group table after separate identifications of its three parts. Its order $H$ is $h$ in §1 or $hNq$ in §4, respectively $n/(4m)$ or $n_0/(4m)$. A fixed positive fraction of pieces have marked density at least $\delta/4$. Each such piece gives $\Omega_\delta(H^3)$ ordered squares by [abelian steps §1](abelian-steps.md) with the whole abelian group as the step subgroup. Discard repetitions costing $H^2$. For the exact seven-point conclusion in §4 discard all steps of order dividing two, at cost $H^3/q$. Four-sets in distinct pieces are distinct since the pieces partition the triples. The sum is $\Omega_\delta(m^2H^3)$, proving the lower bound. The upper bound follows by choosing the larger colour class.

Consequently any fixed-colour palette on these same hosts also has at least this order of monochromatic witnesses, with constant depending on palette size, while two colours suffice for the upper estimate. In particular deleting $o(n^2)$ triples or taking a positive-density subfamily of the exhibited colour does not give a zero-count example.

## 6. The exponential cost of the monomial covering method

There is a matching lower bound for (6) at the exponential scale. In fact it holds with a weaker condition. For each nonempty $A$ allow any $C\subseteq A$, put $T=A\setminus C$, and require only that $\mathcal F$ contain $C\cup U$ for **at least one** member $U$ of each complementary pair inside $T$. When $T$ is empty require $A\in\mathcal F$. This allows a different core and a different choice rule at every $A$. Then
$$
                   |\mathcal F|\ \ge\ d^{-O(1)}(7/4)^d .         \tag{9}
$$
In (6) every complementary pair is covered since at least one member has size at most $|T|/2$. This gives the lower bound even for this more general way of using the individual complementary pairs. It is not a lower bound for arbitrary spaces solving (1).

Take $l$ maximizing $\binom dl(3/4)^l$, so this term is at least $(7/4)^d/(d+1)$ and $l=3d/7+O(1)$. Fix $a=d-l$. At least $\binom dl/(d+1)$ of the $a$-sets have a common core **size** $c$. Write $q=d-c$, $k=q-l$. For each of these $A$ consider the central complementary pairs. For $k>0$ these give at least $\binom{k}{\lfloor k/2\rfloor}/2$ distinct members of $\mathcal F$ inside $A$ of the form $C\cup U$ with $|U|=\lfloor k/2\rfloor$ or $\lceil k/2\rceil$. For $k=0$ the stipulated one member suffices. For at least half the selected $A$ we can use the same one of the two values $j$ and retain at least $\binom kj/4$ members per set. Every member of size $c+j$ lies in at most $\binom{d-c-j}{a-c-j}$ of these $A$. Hence
$$
      |\mathcal F|\ \ge\
        \frac{\binom dl}{8(d+1)}
        \frac{\binom kj}{\binom{q-j}{k-j}}
       =\frac{\binom dl}{8(d+1)}
         \frac{\binom qj}{\binom ql}.
$$
For $x=l/q$ the exponential comparison needed in this formula is
$$
 H_2((1-x)/2)-H_2(x)+x\log_2(4/3)\ \ge\ 0 .
$$
The derivative on $(0,1)$ is $\log_2(4x/(3\sqrt{1-x^2}))$, so the minimum is zero at $3/5$. Binomial estimates as in §3, with rounding costing at most $O(\log d)$ in the logarithm even at the boundary, now give (9). In particular changing the core size, the selected covering design, or the choice of complementary subsets within this method cannot improve the logarithmic exponent of §3.

## 7. A further obstruction for general choices of the functions

Here we drop the covering rule (6). Suppose only (1) at a single $s$. Take two subspaces $L,R\subset V$ with $L\cap R=0$ and $\dim(L+R)>0$. Form the array of evaluation vectors in $W^*$ at the positions $s+x+y$ for $x\in L,y\in R$. Its row and column sums cannot all vanish in $W^*$. Indeed (1), with $i=x$, gives
$$
     \sum_{x\in L,\,y\in R}\big(
          a_{s,x}(s+x+y)+a_{s,y}(s+x+y)\big)=1
                       \quad\text{in }\mathbb F_2,                \tag{10}
$$
since all but one of the $|L||R|$ summands are one. This includes the case where one of the two spaces is zero. In particular with complementary subspaces of dimensions $\lfloor d/2\rfloor,\lceil d/2\rceil$ some function in $W$ has Boolean degree at least $\lfloor d/2\rfloor$. A function of smaller degree sums to zero over every affine subspace of either dimension by expansion in affine coordinates.

Now suppose $W$ is a monomial space, including after any one fixed invertible affine coordinate change. Recenter the coordinate system by choosing the pivot $s$ that is zero in these coordinates, using (1) at all pivots. The direction variables and the second index of $a$ are changed by the linear part. Let $\mathcal F$ consist of the monomial supports. In (10) take disjoint coordinate sets $S,T$ of equal nonzero size $j$ as bases of $L,R$. For $x$ fixed, a monomial with nonzero sum over $y$ must have support $D$ with $T\subseteq D\subseteq S\cup T$. Likewise the other term needs $S\subseteq D\subseteq S\cup T$. Thus at least one of the two intervals meets $\mathcal F$. This uses no hypothesis on how $a_{s,i}$ is chosen as a function of $i$.

Choose $S,T$ uniformly among such ordered pairs. For $D$ of size $k$, the probability of the first interval event is zero outside $j\le k\le2j$, and otherwise $\binom{j}{k-j}/\binom dk$ by symmetry. A union bound gives
$$
          \dim W=|\mathcal F|\ \ge\ 
              \tfrac12\min_{j\le k\le2j}
                    \binom dk\big/\binom{j}{k-j}.               \tag{11}
$$
Use $t=(5-\sqrt5)/10$, $j=\lfloor td\rfloor$ at large $d$. Consecutive ratios on the right before taking the minimum are
$$
               \frac{(d-k)(k+1-j)}{(k+1)(2j-k)}.
$$
They cross one at $k=td/(1-t)+O(1)$ as the difference of numerator and denominator is affine increasing in $k$. Taking the binary logarithm, the minimum up to a polynomial factor is
$$
 d(1-t) H_2(t/(1-t))=d\log_2\big((1+\sqrt5)/2\big).
$$
For the equality write $\phi=(1+\sqrt5)/2$. Then $t/(1-t)=\phi^{-2}$ and $1-\phi^{-2}=\phi^{-1}$. In particular every monomial space satisfying (1) has dimension at least $\phi^d/d^{O(1)}$. This leaves a gap to $(7/4)^d$ when (6) is not assumed. The interval counting argument does not bound the dimension by this exponential for a space with arbitrary linear combinations as generators.

## 8. Exact test by graphs with odd edge count

Let $w(v)$ be the vector of basis evaluations at $v$ for any space $W$ containing constants. At a fixed $s$ give each unordered edge $\{i,k\}$ on $V$ the vector
$$
                          w(s+i+k)+w(s).
$$
Then the list in (1) at $s$ exists if and only if every simple graph on $V$ with zero sum of its edge vectors at **each** vertex has an even number of edges. For the proof write
$$
            a_{s,i}(v)=c_i\cdot(w(v)+w(s)).
$$
These are precisely the functions in $W_s$. The constraints are linear in the $c_i$, one per edge. A dependence is exactly a graph with all the indicated vector sums zero. The right sides are all one, giving the equivalence by elementary elimination. An inconsistent system therefore has a certificate with at most $m(r-1)+1$ edges, by writing a dependent equation in an independent sublist and using the redundant constant coordinate. In particular the $w(v)$ must be distinct, by the one-edge test. For a monomial space this forces all singletons since otherwise zero and one standard basis vector have the same evaluation.

There is also an exact error version. The minimum possible number of failed edges at $s$ equals the minimum cardinality of a set of edges meeting every odd obstruction above. A solution must hit them, and deleting any such set leaves a consistent system on the remaining edges. In (2) we may use the resulting lists unchanged. For a uniform ordered square the excess even-parity probability above $1/m$ is then exactly twice the sum of those minimum cardinalities over $s$, divided by $m^3$. Indeed (3) fails precisely at the two orders of an exceptional edge, with the same base sampling law in each orientation.

[DATA] [Elimination and scalar checks](code/check_codex_star_rank.py) certify the minimum dimensions $3,4,6$ for monomial spaces for $d=2,3,4$ respectively, counting constants. At $d=4$ the four singletons and just one cubic monomial besides the constant suffice. For $d=5$ under degree at most two, all ten pairs are necessary and sufficient in addition to the singletons and the constant. Every rejection produces an odd graph and checks all vertex sums directly. The finite scalar checks include $235222$ cases of the binomial identity and an inequality compatible with the entropy estimates in §6.

For a direct explanation of the cubic example, certificates of all degrees one to three are available with linear functions in $v$, by (5) for $|T|\le3$. For the top support use the certificate $i_4(v_1v_2v_3+s_1s_2s_3)$, whose difference is $(v_4+s_4)(v_1v_2v_3+s_1s_2s_3)$. This has the required top monomial and vanishes at $v=s$. The lower degrees finish by triangularity.

## 9. Additional finite checks

[DATA] [Checker](code/check_codex_compressed_stars.py) verified $390624$ direct evaluations of (5), and $8229448$ evaluations of (1) in dimensions one through nine, with a sample of pivots in dimensions eight and nine. It recovered all three endpoints and tested (3) on $11200$ random draws through dimension seven. On the full tables of orders $64$ and $1024$ it also exhausted the ordered pairs in the $Z$ reading and verified that all nontrivial monochromatic witnesses have equal remaining labels. The ordered counts per colour were $16384$ and $33554432$, giving $3584$ and $8257536$ Pasches respectively after subtracting repeats and dividing by four. A separate [prolongation check](code/check_codex_star_orders.py) tested 22 extensions with $6600666$ ordered matched pairs, retaining the original product colours off the affected transversals.

The first checker also verified the slice coordinates in the original [three stars §5](three-stars.md) at a relabelled base of order three. All $589824$ triples were checked in $144$ additive subtables including both colours. The internal Bose pair condition in [three stars §7](three-stars.md) was verified on $29019$ pairs across odd parameters one through 33.
