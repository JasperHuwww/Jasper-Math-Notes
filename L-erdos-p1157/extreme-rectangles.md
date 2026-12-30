# Exact extremizers in a two-coloured Latin rectangle

[PROOF, provisional hand proof] This is an exact counterpart to the second-moment endpoint in [column tournaments](column-tournaments.md). It uses a Latin rectangle with $m$ columns and $n$ rows on $n$ symbols. The length cost is exponential in the width. The construction gives both colours on a full rectangle, with no monochromatic four-set on at most seven points. The resulting density on a balanced ground set tends to zero.

## 1. Statement

Write $f_i(x)=h_i(z)\in\{-1,1\}$ at $z=L(x,i)$ as in the two-colour note. Put
$$
     C=\mathbb E_x(\mathbb E_i f_i(x))^2,\qquad
     D=\mathbb E_z(\mathbb E_i h_i(z))^2 .
$$
Here and below use uniform measures, with $m$ choices for $i$ and $n$ for $x$ or $z$. Assume no nonrepeated monochromatic matched square at either $X$ or $Z$. We claim
$$
          \boxed{\quad (C+D)/2\le (m+2)/(3m).\quad}               \tag{1}
$$
For $m\ge2$ equality implies all of the following.

* At each pair of columns the sign sequence on each alternating cycle has all runs of length three. All crosses have opposite signs at both tested pivots, irrespective of the matched colours.
* At every row the $m$ neighbouring symbols have strictly nested positive column sets. The corresponding statement holds at every symbol. No nonrepeated monochromatic matched square occurs at the **third** pivot either.
* On a uniform row the positive column set has uniform size in $\{0,\ldots,m\}$. For $m\ge3$ it is also uniform given its size. This holds on symbols too. Consequently for $m\ge3$
$$
                (m+1)\binom{m}{k}\ \mid\ n
                          \quad (0\le k\le m),                   \tag{2}
$$
in particular $n\ge 2^m$. Both $C$ and $D$ equal the right side in (1).

Conversely, for each $m$ there is an equality example at
$$
      n_m=\operatorname{lcm}_{d+e+g=m-1}
                           \frac{(m+1)!}{d!\,e!\,g!}
                    =\exp(O(m)),                                 \tag{3}
$$
where $d,e,g$ are nonnegative integers. Repetition on disjoint row and symbol sets works at every multiple. No minimum order assertion is intended. In particular these give $C,D\to1/3$ and actual zero count with unbounded width. They do not show sharpness for a dispersed column list inside a full Latin **square** with few monochromatic witnesses.

## 2. Runs

For distinct columns $i,j$ overlay their two matchings between $X$ and $Z$. The union consists of even cycles with labels alternating between $i,j$. Four consecutive edges of one colour would give a monochromatic matched square with pivot the shared vertex of the middle two edges. Conversely each such square at either of the two tests for $i,j$ is a run of at least four, including the possibility of a monochromatic four-cycle. Thus every run has length at most three. On at most two thirds of the $2n$ vertices of the overlay do the two colours agree. Equivalently
$$
       \big(\mathbb E_x f_i(x) f_j(x)+
                   \mathbb E_z h_i(z) h_j(z)\big)/2\le 1/3.
$$
Average, counting each diagonal pair at one. This proves (1), with equality exactly for runs of length three on every pair. In particular any restriction to two or more columns has the same equality for its own width. On such a cycle the signs three positions apart are opposite, and neighbours across a sign change are each followed on their own side by the same sign. Every three consecutive vertices contain one sign change. Since the cycle is even, there are equally many changes on the two parts. Thus each off-diagonal correlation on each part is $1/3$.

## 3. Local orders and nesting

Fix $z$. Write $x_i=L_i^{-1}z$ and $a_i=h_i(z)$. Within the group of colour $A$ put $d_{ij}=1_{\{f_j(x_i)=-A\}}$ for distinct $i,j$. These are tournament bits by the three-step sign reversal. For different colours $f_j(x_i)=a_i$ by the rule at a sign change. Therefore with $b_i$ the outdegree in its group,
$$
                     p(x_i):=\mathbb E_j f_j(x_i)
                                  =a_i(1-2b_i/m).                 \tag{4}
$$
In a tournament of size $r$, $\sum b_i=\binom r2$ and $\sum\binom{b_i}{2}$ counts the transitive triples. It is at most $\binom r3$, with equality exactly for a transitive tournament, since absence of directed triangles makes the relation transitive. Thus at fixed group sizes the sum of squares in (4) is maximized precisely by taking both tournaments transitive, with degrees $0,\ldots,r-1$ in a group of size $r$.

Put $q(z)=\mathbb E_i h_i(z)$. For these maximizing scores the $p(x_i)$ run through the grid $-1,-1+2/m,\ldots,1$ with precisely $-q(z)$ omitted. The sum of squares over the full grid is $(m+1)(m+2)/(3m)$. Hence
$$
                 m C+D\le (m+1)(m+2)/(3m).
$$
At equality in (1) the two correlations already give equality here. Thus every tournament at every symbol is transitive. Interchanging $X,Z$ proves the same at every row.

At a fixed row $x$, order the positive columns first and the negative columns second, within each group ordering them so that at $z_i=L_i x$ the later columns of that group are positive and the earlier ones negative. Such an order exists by transitivity, reversing one group order as necessary. Columns of the other group have sign $f_i(x)$ at $z_i$. Thus the positive set at $z_i$ is the suffix **starting at** $i$ if $f_i(x)=+1$, and the suffix **strictly after** $i$ otherwise. These sets are strictly nested.

Suppose two entries in column $i$, at rows $x,x'$ with symbols $z,z'$, have one colour $A$, and both crosses in $XZ$ have that colour. At $x$ the symbol $z'$ occurs in some other column $j$ of colour $A$. If $A=+1$, the suffix at $z'$ must contain $i$ because $h_i(z')=A$. Thus $j$ is earlier than $i$ and that suffix strictly contains the one at $z$. If $A=-1$, it must omit $i$, so $j$ is later than $i$ and the suffix is strictly smaller. In both cases the other row forces the reverse strict inclusion. This rules out the third test. Every four-set on at most seven points in a tripartite linear system gives a square in at least one test, by projecting onto two parts of size two as in [three stars §5](three-stars.md).

## 4. Every restriction determines a distribution

For a uniform entry, let $u_k$ be the probability that its row has $k$ positive columns and $v_k$ the analogous symbol probability. The missing grid point in §3 gives
$$
             m u_k=1-v_{m-k},\qquad m v_{m-k}=1-u_k.
$$
For $m\ge2$ these give $u_k=v_k=1/(m+1)$. The same proof applies to every restriction to $l\ge2$ columns. A specified column of a width-two rectangle need not be balanced. For example take a single alternating six-cycle and three consecutive positive edges. The positive fractions in its two columns are $1/3$ and $2/3$. For $m\ge3$, however, the positive fractions in any two columns sum to one by the two-column assertion. Comparing three columns shows that they all equal half.

For a fixed set of $k\ge2$ columns, the probability of containing it in the positive set is $1/(k+1)$, with no proviso about individual columns. Consequently for every **specified** set $B$ of size $k\ge2$ inclusion-exclusion gives probability
$$
       \int_0^1 t^k(1-t)^{m-k}\,dt
                 =\frac{1}{(m+1)\binom{m}{k}}                  \tag{5}
$$
of exactly that positive set. Apply the same reasoning with the two signs interchanged to sets whose complements have size at least two. This proves the full distribution for $m\ge3$.

## 5. Realizing the orders with few states

Use the same multiset of states for rows and symbols. A state is a total order on $\{0,1,\ldots,m\}$ with the labels before zero forming its positive set $B$. Each column $i$ has a port specifying the desired opposite positive set
$$
      D_i=\{j\in[m]\setminus\{i\}: j\text{ is after }i\}
                        \ \cup\ (\{i\}\cap B).
$$
We will match a port of type $(B,i,D)$ to one of type $(D,i,B)$ on the other side. With all permutations the port frequencies are symmetric, since reversing the entire order and exchanging $0,i$ gives exactly such a partner. For a feasible type the number of permutations giving it is $d!e!g!$, where $d,e,g$ are the sizes of the three intervening lists cut out by $0,i$. Indeed the sets $B,D$ identify the three lists as sets and specify which of $0,i$ comes first. The frequency is thus an integer multiple of $1/n_m$.

Here is a multiset of exactly $n_m$ states with the same one-port frequencies. For each prescribed $B$ of size $k$, take
$$
                  n_B=n_m/\big((m+1)\binom{m}{k}\big)
$$
copies. This is integral by summing the desired type counts over $D$ at any fixed $i$. It remains to order $B$ and its complement separately on these copies. On a side of size $r>0$ require each pair consisting of the unordered set of the first $j$ elements and a specified next element to occur
$$
                  \frac{n_B}{\binom rj(r-j)}
                             \quad (0\le j<r)                    \tag{6}
$$
times. This fixes just one port given $B$, so integrality follows from the same type counts. To realize the requirements put these integer weights on the arcs from $j$-sets to $(j+1)$-sets in the Boolean lattice. Incoming and outgoing totals agree at every intermediate set and the source has outflow $n_B$. Follow positive arcs to the top, subtract a unit and repeat to obtain $n_B$ permutations. The empty side needs no ordering. Pair the two lists arbitrarily and insert the zero between them. The type for a single $i$ uses only the one side containing $i$, as required.

Complete by arbitrary bijections of the paired port lists. Every column is a matching of all rows onto all symbols. Within a row the $D_i$ are strictly nested and all distinct, so the symbols are distinct too. This is already a Latin rectangle, with no auxiliary lift. Whenever the two matched labels differ, their opposite colours are different by the comparison of the two order positions. At a change of colour each of these opposite colours agrees with the incident one on its own side, by the location of zero. Thus every run is of length three. Indeed each run has length at most three by the opposite signs three positions apart, and either of the two consecutive signs inside a run of length two would require the other outer sign to be opposite to the first outer sign. A singleton run is excluded by the change-of-colour rule. Alternatively (1) is exact directly from the uniform positions of zero on each side. Section 3 gives absence of third-pivot monochromatic squares. At $m=1$ all tests are immediate.

Finally if $L_M=\operatorname{lcm}(1,\ldots,M)$, (3) divides $L_{m+1}^4$. Factor the ratio as $(m+1)m\binom{m-1}{d}\binom{m-1-d}{e}$. Each binomial coefficient of upper index at most $M$ divides $L_M$, since every prime power up to that index contributes at most one in the factorial valuation difference. To see the required exponential bound without asymptotics for primes, $L_{2t}/L_t$ divides $\binom{2t}{t}$ by the same valuation formula on prime powers in $(t,2t]$. Iterating on powers of two gives $\log L_M=O(M)$.

## 6. A consequence for a single mark

Take either colour. At any $m\ge3$ each column has exactly $n/2$ occupied rows. On each of the two large parts the fraction of marked incidences is uniform on $\{0,1/m,\ldots,1\}$. In particular both conditional **sign** second moments equal $(m+2)/(3m)$, and the profile of the conditional occupancy tends to uniform on $[0,1]$. This is a thin family with exact avoidance. It does not have the full ambient hypotheses for the lower-tail transfer in diffuse columns §2. For a larger host, any subset of at least three columns on which the three-run condition holds at every pair still has to satisfy (2). In particular such a subset has size at most $\log_2 n$.

[DATA] [Local construction and test](code/check_codex_extreme_rectangles.py) built the tables at (3) for $1\le m\le8$, ending at $n_8=30240$, and verified 329966 entries, both cycle readings, nesting and all potential third-pivot crossings. The independent small tests enumerated 2448 width-two cases after fixing the first matching on two to four rows. All 12 extremizers in this range were biased on an individual column.

[Quantitative extension](rectangle-stability.md). The suffix rule gives a cube identity controlling errors on arbitrary lists, including repetitions.
