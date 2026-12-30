# Exact supports with internal triangles at growing sizes

[PROOF, provisional hand proof] The following growth argument needs **no centre hypothesis, prism moment or assumption on ordinary octahedra**. We use $n$ for the size of one part of a partial Latin table. A covered set is a set of cells in which each cell lies in a loose triangle of the set. A loose triangle consists of three distinct cells on six vertices. Its three pairwise intersections are distinct. Disconnected sets are permitted. Let $A_e$ count unordered covered sets of $e$ cells on exactly $e+3$ vertices.

## 1. Statements

1. Given $d>0$, there are constants $C,c>0$ such that in every order-$n$ partial Latin table with at least $dn^2$ cells,
$$
            C\sqrt n\le e\le cn
        \quad\Longrightarrow\quad A_e\ge n^{e/10} .             \tag{1}
$$
This first estimate has an elementary proof after graph triangle removal. In particular at fixed positive density one may use a largest colour in any fixed finite colouring and obtain the whole range in **one** colour.

2. Here is a larger count in the linear range. Let $\mathcal T$ be a family of loose triangles with distinct six-vertex supports, with
$$
      |\mathcal T|\ge(\lambda-o(1))n^3,\qquad
      \max_v d_{\mathcal T}(v)\le(D+o(1))n^2
                                                                    \tag{2}
$$
for constants $\lambda,D>0$. For fixed $\alpha,\epsilon,\xi>0$ and all sufficiently large $n$ one has
$$
       \alpha n\le e\le(6\lambda/D-\epsilon)n
             \quad\Longrightarrow\quad A_e\ge n^{(2/3-\xi)e}.     \tag{3}
$$
The selected set can be required to be a union of members of $\mathcal T$. Any dense table has (2) with constants depending on its density. Formula (3) uses [Ehard, Glock and Joos, *Pseudorandom hypergraph matchings*, Theorem 1.2](https://arxiv.org/pdf/1907.09946#page=3). Section 4 spells out the degree, codegree and weight hypotheses.

3. In the half regime, density $1/2+o(1)$ and $N=o(n^3)$ four-cell sets on at most seven vertices, use $(\lambda,D)=(1/8,1/4)$. Thus (3) holds through $(3-\epsilon)n$ without either centre sign assumption. The support size itself requires $e\le 3n-3$. Every cell can be required to lie in a selected triangle whose three outer pairs are absent in the original host. Even after arbitrary deletion of up to a fraction $d_0<1/2$ of the cells, the upper endpoint in (3) can be taken to be
$$
               \big(3(1-3d_0+2d_0^2)-\epsilon\big)n.             \tag{4}
$$
Taking $d_0=.0893$ allows $2.244n$. The factor in (4) is a sufficient one. These are counts at growing sizes, with no conclusion at fixed sizes from (1)–(4) alone.

## 2. Two bounded adjustments

Use also the following facts when only $|\mathcal T|\ge \lambda n^3$ is given. Maximum degree is at most $2n^2$, and the codegree of any two distinct vertices is at most $4n$. Indeed the six positions are the three internal vertices $i,j,t$ and the three outer ones $a,b,c$ in
$$
              (a,j,t),\quad(i,b,t),\quad(i,j,c).
$$
Every internal triple specifies everything. For two internal vertices there are at most $n$ choices of the third. For two outer ones, say $a,b$, choose $t$ to recover $i,j$, hence $c$. Given $a,i$, choose $j$ and recover $t$ using $a,j$. Given $a,j$ or $a,t$ the edge at $a$ is fixed, leaving only $i$ to choose. These bounds allow two possible roles per vertex. A fixed actual cell is in at most $3n$ triangles, and a cell together with any specified vertex outside it lies in at most three. For a fixed role of the cell, each of the three other coordinates varies injectively with the missing internal index.

Every positive-density family with $\Omega(n^3)$ triangles therefore supplies the following two configurations, written as $(d,v,h,j)$ with $h=v-d$ and $j=d-h$ for a disjoint addition.

| configuration | $d$ | $v$ | $h$ | $j$ |
|---|---:|---:|---:|---:|
| two triangles sharing one cell, otherwise vertex-disjoint | 5 | 9 | 4 | 1 |
| two triangles sharing just one vertex | 6 | 11 | 5 | 1 |

For the first, some actual cell occurs in $\Omega(n)$ triangles. The additional three vertices of a first triangle exclude only a bounded number of choices through this cell. For the second some vertex occurs in $\Omega(n^2)$ triangles, and the five other vertices of a first choice exclude $O(n)$ choices. The two configurations and any bounded number of disjoint copies remain available after avoiding a sufficiently small fixed multiple of $n$ vertices, by the maximum degree bound.

Consider a preliminary union of $d$ cells on $v$ vertices, and put
$$
                 H=3+d-v,\qquad J=e-d-H=e-2d+v-3.
$$
Suppose $2\le J\le7$ and $H$ is large. Choose $u\in\{0,1,2\}$ with $u\equiv H-4J\pmod3$. Take $u$ copies of the second adjustment and $J-u$ of the first, disjoint from the union and each other. Finish with
$$
                       t=(H-4J-u)/3                              \tag{5}
$$
disjoint loose triangles. These additions spend exactly $H$ units of slack and use exactly $e-d$ more cells. In particular the final support size is exactly $e+3$. No partial triangles or bare cells are used.

## 3. A small set of internal indices

First prove (1). By [graph triangle removal](https://arxiv.org/abs/1006.1300) on the three shadows there are $\Omega_d(n^3)$ loose triangles. Indeed the actual cells give $dn^2$ edge-disjoint graph triangles, and after subtraction of all actual cells each remaining graph triangle specifies its loose triangle by the internal vertices. At most a constant number can have a given six-vertex support, so retain one per support. This gives a family of size at least $\lambda n^3$.

Let $r=\lfloor e/100\rfloor$. Choose independently a uniform set of size $r$ in each part. Require $i$ in the first, $b,j$ in the second and $t$ in the third. A choice exists retaining at least $\lambda r^4/(2n)$ triangles since $b\ne j$. Each actual cell lies in at most $3r$ retained triangles. For each of its possible roles the free internal coordinate must lie in its chosen set. Thus one may greedily take at least $\lambda r^3/(18n)$ **cell-disjoint** triangles. For $e\ge C\sqrt n$ with $C$ sufficiently large this is at least $e$. Their outer $a,c$ may be arbitrary.

In a prefix of $q$ such triangles, $d=3q$ and $v\le 3r+2q$. Stop at the first prefix with $J\le7$. Initially $J=e-3$ and each step decreases it by an integer between zero and six. It reaches the desired range $2\le J\le7$ by $q\le(e+3r)/4+1$. Thus
$$
                H=e-3q-J\ge e/4-9r/4-O(1),\qquad
                t\ge .07 e
$$
for large $n$. Choose the bounded adjustments of §2 deterministically. At $e\le cn$ with $c$ small in terms of $\lambda$ there remain $\Omega_\lambda(n^3)$ choices for each fresh triangle, by the maximum degree bound and the final total $e+3$. The $t$ disjoint triangles are recoverable as isolated components after removing the deterministic part of the output. Dividing by $t!\le n^t$ gives $(c'_\lambda n^2)^t\ge n^{e/10}$ for large $n$. No estimate on the number of possible prefixes is needed.

## 4. Counting many large matchings

For (2), after deleting at most $\zeta n$ specified vertices retain at least $(\lambda-D\zeta-o(1))n^3$ supports, assuming $D\zeta<\lambda$. For any fixed $\eta,\theta>0$ with $0<\theta<1$, any integer
$$
                    0\le t\le (\lambda/D-\zeta-\eta)n
$$
has at least $\tfrac12 n^{(2-\theta)t}$ different matchings of this size on the remaining six-vertex supports. This bound is uniform over the deletion set, with no demand for one random sample to work for all deletions.

Keep supports independently with probability $p=n^{-2+\theta}$. By binomial tail bounds with probability $1-o(1)$ the total count is at least $(\lambda-D\zeta-o(1))n^{1+\theta}$ and the maximum degree is at most $\Delta=(D+o(1))n^\theta$, choosing the tolerance to decrease sufficiently slowly. Every pair of vertices had codegree at most $4n$. A union bound over $O(n^2)$ pairs gives maximum sampled codegree at most $\Delta^{1/2}$ with probability tending to one. Indeed each pair has mean at most $4n^{-1+\theta}$, so even a sufficiently large fixed bound suffices.

Use [Ehard–Glock–Joos, Theorem 1.2](https://arxiv.org/pdf/1907.09946#page=3) on this simple six-uniform hypergraph with parameter $\delta=1/2$, the indicated upper bound $\Delta$ rounded up, and the single weight identically one. Its edge and weight-family sizes are polynomial in $\Delta$ and satisfy the exponential caps for large $n$. The weight sum $\Omega(n^{1+\theta})$ exceeds $\Delta^{3/2}$, so the nontriviality condition holds. The theorem supplies a matching of size at least $(\lambda/D-\zeta-o(1))n$ by the lower total count. In particular the sample contains a matching of size $t$ with probability at least $1/2$. Each particular one survives with probability $p^t$, proving the count by the union bound.

## 5. Many preliminary unions in the linear range

Fix $\zeta>0$ sufficiently small compared with $\epsilon,\alpha,\lambda/D$. Reserve a set of at most $\zeta n/2$ vertices containing $\Omega_\zeta(n^3)$ supports of $\mathcal T$. This uses the expectation over a uniform set of that size in the $3n$ vertices. Build the preliminary union now by adding whole triangles in this set. Require cell disjointness and a fixed maximum number $L$ of chosen triangles at any vertex. At every step there are at least $c_\zeta n^3$ choices for some positive constant. The $O(n)$ cells used exclude $O(n^2)$ choices. At most $6n/L$ vertices have saturated, because we need at most $n$ triangles by the stopping rule below (also $6\lambda\le3D$ by summing degrees). Choose $L$ large enough that their degree cost leaves a fixed positive fraction. All constants here may depend on the constants of (2) and the target interval.

Stop at the first $J\le7$. We have $2\le J\le7$ and $q=(e+v-3-J)/6$ preliminary triangles since $d=3q$. Now $v\le\zeta n/2$. Thus $q\ge e/6-O(1)$, $q\le n$, and $H$ grows linearly. Choose the bounded adjustments of §2 deterministically outside the reserved set. Apply §4 to the $t$ of (5), avoiding the whole reserved set and the adjustments, at most $\zeta n$ vertices. Indeed $t\le(e+3)/6\le(\lambda/D-\epsilon/6)n$, so $\zeta$ and then $\eta$ can be taken small enough.

To count outputs, choose each preliminary triangle uniformly among the available ones, then the final matching uniformly. For a specified output its cells inside the reserved set are exactly the preliminary union. These have maximum vertex degree at most $2L$. Hence they contain $O_L(e)$ loose triangles, since two cells meeting at a vertex admit at most two completions. Their size determines $q$, and the bounded adjustments may be made a deterministic function of the union. At each preliminary choice the probability of compatibility with this output is therefore at most $C_\zeta/n^2$. Outside the reserved set and the adjustments the disjoint triangles are recovered from their components. Consequently the probability of the specified output is at most
$$
            (C_\zeta/n^2)^q\, 2 n^{-(2-\theta)t}.
$$
As $3(q+t)=e-O(1)$, taking $\theta$ sufficiently small proves (3). The count is for actual edge sets with no marked descriptions.

## 6. Application to the half regime

Use all loose triangles on three outer holes. There are $(1/8+o(1))n^3$ by the three shadow cuts, subtracting actual cells and $O(N)$ failures of the outer holes. Indeed an occupied outer pair is a second occupied cross at an internal angle. The six-vertex supports are distinct. In each of the three shadow rectangles on two by two vertices precisely the outer pair is missing, so all roles and then all cells are recoverable.

Each internal vertex, say $i$, has at most $(1/8+o(1))n^2$ choices in that role outside $o(n)$ exceptional vertices. Count the $H$ edges between its $F$ and $G$ neighbours using their sizes $n/2+o(n)$ and the cut bound. At outer $a$ sum over its cells $(a,j,t)$ the number of common $F,G$ neighbours of $j,t$ in $X$. The mean over $j,t$ of the absolute deviation from $n/4$ is $o(n)$, by applying the $F$ cut at each $t$ and using the $G$ degrees. Each pair $j,t$ occurs at most once in this sum over all $a$. Thus outside $o(n)$ vertices the outer count is also at most $(1/8+o(1))n^2$. Permute parts, and remove all triangles meeting exceptional vertices, at cost $o(n^3)$ by §2. This gives (2) with the stated constants.

After actual cell deletion of fraction at most $d_0$, the three occurrence marginals and pair bounds of [arm quarter §7](arm-quarter.md) give loss at most $3d_0-2d_0^2+o(1)$ in the original occurrence denominator. This uses only the half-regime pair laws, before any score assumptions. Hence take $\lambda=(1-3d_0+2d_0^2)/8$ with unchanged $D=1/4$. This proves (4). Both applications concern actual surviving triangles, including all padding.

## 7. Ramsey transfer

For fixed $2\le t<r$ and a fixed finite number of colours, take a partial $S(t,r,n)$ with at least a fixed positive fraction of the $t$-sets covered. At a positive proportion of the $(t-2)$-sets there is a colour of positive density in the link by averaging, and the same colour works on a positive proportion of links. Each is linear of uniformity $a=r-t+2$. Keep any three vertices from each block there, then a tripartite restriction with a constant fraction of the triples by independent random part assignments. Linearity preserves the identity of every block and the parts may be padded to size $n$. Apply (1), and (3) on every fixed linear interval contained in (1). The intersection of the chosen link triples is empty since they include a loose triangle. In the lifted blocks no additional common vertex is possible. Two intersecting projected triples already meet in exactly one vertex of the linear link. Thus the original $(t-2)$-set is recovered from the intersection, and the lifted union has size at most
$$
               e+3+(a-3)e+t-2=(r-t)e+t+1 .
$$
Each block belongs to a loose triangle after the common points are removed, since linearity prevents any change of the three pairwise intersections of a projected triangle. This gives $\Omega(n^{t-2}) n^{e/10}$ distinct monochromatic supports in the range of (1), and the corresponding larger count in (3). Equality of the vertex count survives automatically for $a=3$. For $a>3$ additional intersections outside a projected triangle may lower it. This argument addresses growing block counts. It gives no fixed-size consequence for arbitrary colour counts.


## 8. Subsequent comparison

[Star growth](star-growth.md) lowers the threshold for exponential counts to $C\log n$ and raises the linear-range count in the half and dense applications to $(c n/\log^2 n)^e$ without a matching theorem. The elementary $n^{e/10}$ estimate in (1) remains useful near the square-root scale. The matching proof in §§4–5 remains a separate test under the overall load hypothesis (2). The stronger star argument uses the population of vertices with many **outer** roles.

[DATA] [Finite tests](check_star_growth.py) include 2,141 prefixes on the four sampled coordinates, 191 exact outputs on those prefixes and 29,808 residue comparisons. The concentration bounds and the application of Ehard–Glock–Joos are hand arguments.

