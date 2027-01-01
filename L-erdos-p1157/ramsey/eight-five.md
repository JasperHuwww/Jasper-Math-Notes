# Six colours for eight blocks of a strength-four quintuple system

[PROOF, provisional, priority independent challenge] The exterior point accounting in [old points](old-points.md) combines with an adaptation of the unused flag argument in [changing roots §5](wp-transfer.md), which drew on the prism argument of Wu and Peng for triples. The requests here involve four-block prefixes on nine points. All blocks in this note have size five and the packing strength is four.

## 1. Statement

Let $H$ be a partial $S(4,5,n)$, $M=|H|$, $d=5M/\binom n4$. Write $N_8$ for the number of unordered sets of eight distinct blocks with union of size at most thirteen. Then
$$
     M\left(5(n-3)d-16-\frac{34}{41}(n-5)\right)
       \ \le\ \left(56+\frac{34}{41}\,28\right) N_8.                 \tag{1}
$$
In particular $N_8=o(n^5)$ implies $d\le34/205+o(1)<1/6$. A six-coloured partial system with coverage at least $1-\eta$ for any fixed $\eta<1/205$ therefore has $\Omega_\eta(n^5)$ monochromatic eight-block sets of span at most thirteen. The numerical excess in $d$ for a complete system is $1/1230$. No common point or exact span is asserted.

## 2. One exceptional graph

Use the retained angle components from old points §2 with $k=8$. In a component let $G$ have its $m\le7$ blocks as vertices and the $A$ member angles as edges. This is a subgraph of the graph of pairs meeting in three points. Let $C\ge m$ count projected connected components, summed over its roots. The component uses $2A+C$ distinct outside pairs $(E,z)$, disjoint from the pairs of all other components.

Except for
$$
     m=7,\qquad A=18,\qquad C=7,\qquad
             G=K_7\ \text{minus a matching of size three},            \tag{2}
$$
we have $2A/C\le34/7$. For $m\le5$ this is immediate. At $m=6$ a complete component is excluded by [full angle §2](full-angle.md), so $2A/C\le28/6$.

Suppose $m=7$ and at most three pairs are missing from $G$. A clique of order five, if present, must have one of two forms. Its blocks may share a common triple $P$. Otherwise they are the five face owners of a proper simplex by the proof of full angle §2. To justify use of that proof on a subfamily, a non-pencil triple starts the argument, and each other block meets its union in exactly four points by the hereditary bound and the pair intersections. Their new points are distinct by the same bound on the subfamily. The pencil with a transversal has size at most four here.

In the simplex case each outside block misses at least two of the five by [old points §5](old-points.md), impossible. In the common-triple case any block omitting a point of $P$ meets at most three pencil members in three points. Indeed if it uses $a\le2$ points of $P$, each neighbour needs $3-a$ more from a budget of $5-a$, and these parts are disjoint. Thus at least six members contain $P$. All seven cannot do so since their angles would be isolated. If exactly six do so, at least three pencil members have no angle with the last block. Any angle between two of those three would be isolated, since every other available neighbour at either root contains $P$ and hence has disjoint projection from the other pencil members. Such pairs cannot be in this component. This gives more than three missing pairs when the three missing pairs to the last block are included.

Thus there is no five-clique. If two missing pairs share an endpoint, delete it and one endpoint of any remaining missing pair to obtain a five-clique. The same works for at most two missing pairs. Hence exactly three disjoint pairs are missing. If $C\ge8$, then $36/C\le 9/2$. This proves the claimed reduction.

## 3. A request and its short prefix

In each component of type (2), choose just one root $E$ of degree five. Let $F$ be the other block not adjacent to it in $G$. The remaining five blocks $D$ are neighbours of both $E$ and $F$. The five projected pairs $D\setminus E$ form a tree on six points $R$ by $C=m$ and the tight span. The whole component spans twelve points, so there is exactly one point $z$ outside $E\cup R$. Necessarily $z\in F$. Request the outside pair $(E,z)$.

There is an ordering $E,D_1,D_2,F$ of four blocks of this component spanning nine points and containing $E\cup\{z\}$. In fact we can choose $D_1,D_2$ with intersecting projections so that
$$
             F\setminus\{z\}\subset E\cup D_1\cup D_2.                \tag{3}
$$
Each of the five $D$ meets the four-set $F\setminus\{z\}$ in three points. Label the corresponding tree edge by the omitted point. If two adjacent edges have different labels, take them. Otherwise by connectedness the label is constant. That label must be in $E$, since otherwise it is in $R$ and so in some $D$. Take any adjacent pair. This proves (3). The first two blocks use seven points, the third adds at most one by the intersecting projections, and $F$ adds just $z$. The hereditary lower bound gives equality. Moreover a fifth block from this component can be added with at most one new point, using a further tree edge meeting one of the chosen edges.

## 4. Paying once for each surviving request

If $(E,z)$ is used anywhere as a projected incidence, a neighbour of $E$ through $z$ lies outside the seven blocks. Indeed the only possible member is $F$, and if $|E\cap F|=3$, its projection would contain $z$ and a point of $R$. That would link the angle to this component. The external neighbour meets the twelve-point union in at least four points. Its addition gives a witness. Discard these requests.

Suppose two remaining requests agree. The two sets $R$ at $E$ are disjoint by separation of projected incidences. The two component supports therefore meet exactly in $E\cup\{z\}$. No block other than $E$ can occur in both, since a five-set contained in $E\cup\{z\}$ meets $E$ in at least four points. Use a short prefix from each as in §3. They give seven distinct blocks on at most $9+9-6=12$ points. Extend the first by the fifth block there. This yields a witness of eight blocks on at most thirteen points. Discard every request involved in any collision.

Every lost source in either step has a member angle contained in some witness. One such angle identifies its component, and each component requested only once. Thus at most $\binom82 N_8=28N_8$ requests are lost.

## 5. Summation

For every surviving source add the requested pair to its incidence budget. The adjusted number of ordered angles per incidence is then $36/(36+7+1)=9/11<34/41$. The other components already satisfy $2A/(2A+C)\le34/41$, except for sources that lost their requests. Allow one fictitious pair for each lost request. The total assigned budget is at most $(n-5)M+28N_8$. By old points (3) the omitted ordered angles number at most $56N_8+6M$. Hence
$$
        M(5(n-3)d-10)\le
             \frac{34}{41}\big((n-5)M+28N_8\big)+56N_8+6M .
$$
This proves (1).

[DATA] [check_eight_five.py](check_eight_five.py) generates the eleven unlabelled trees on seven points, lifting the edges at a universal root and fixing the first anchor by symmetry. It checks 360 presentations with the indicated missing matching, 2,160 rooted requests, 8,640 valid two-edge choices, 21,600 single external additions and 1,080 gluings on representatives of the chosen short prefixes. All gluing trials were packings, with eight distinct blocks on at most thirteen points. The proof does not depend on completeness of this search.
