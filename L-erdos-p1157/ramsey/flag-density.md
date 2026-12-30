# Counting outside points in all projections simultaneously

[PROOF, local research handoff, unrefereed] Let $H$ be linear $r$-uniform, $r\ge3$ fixed, on $n$ points. Assume $N_{r,k}=o(n^3)$ for fixed $k\ge4$, counting $k$ distinct blocks on at most $(r-2)k+3$ points. Use
$$
 d_x=(r-1)\deg_H(x)/n,\qquad d=\mathbb E_x d_x=r(r-1)|H|/n^2,\qquad D=\mathbb E_x d_x^2 .
$$
The following estimates use $d$, which differs from pair coverage by $O(1/n)$.

## Identities for one component

Use the bow-tie components of [many.tex](many.tex). Vertices are angles (pairs of intersecting blocks), with all three angles of each loose triangle linked. For a component $K$ write $m,A,L$ for the numbers of distinct blocks, angles and loose triangles. At each block $e$ project the neighbours $f$ for which $\{e,f\}\in K$ to $f\setminus e$. Write $C$ for the sum of the numbers of nonempty connected components of these projections, $t_{e,z}$ for projected degrees, and
$$
 F=\sum_{e,z:t_{e,z}\ge3}\binom{t_{e,z}-1}{2},\qquad E=3L-2A .
$$
An outside incidence $(e,z)$ with $t_{e,z}>0$ is used in only one $K$. Two contributing neighbours hit $e$ at different points by linearity and form a loose triangle with $e$. This observation also applies to nontight components.

Suppose $K$ is tight, meaning the span of its blocks is $(r-2)m+3$. By the projection argument in [many.tex](many.tex), each connected projected family of $u$ edges uses $(r-2)u+1$ points. Hence the number of used incidences is $2(r-2)A+C$, and $E=F-C$. Also $C\ge m$. For $m\ge3$ the star estimate of the same argument gives
$$
 F\le (r-1)(2m-3-i)/2\le(r-1)(m-3),
$$
where $i$ counts points in at least two blocks and $i\ge3$ from a loose triangle.

Order the blocks by exploration, starting with an angle. Each further block has exactly two old points. For each angle count the joining blocks preceding the later of its two arms. Write $Z$ for the number of zero counts, so $Z\ge1$. The sum of the counts is $2L$. The sum of their positive excesses over one is exactly $F$, in **every uniformity**. Indeed if the later arm $f$ has two or more earlier joins to $e$, they all meet $f$ at the same old point $z$ outside $e$. List the $t_{e,z}$ spokes through $z$ hitting $e$ in the projection. At most two precede $e$, else $e$ has three old points. Each spoke in position $j\ge3$ therefore follows $e$, and its angle with $e$ has exactly $j-1$ earlier joins (the only other old point is $z$). Summing $j-2$ gives the contribution of $(e,z)$, uniquely accounting for each positive excess. Thus
$$
 2L=A-Z+F,\qquad A=F+2C-3Z=3C+E-3Z .
 \tag{1}
$$
This includes the single-angle case $(m,A,L,C,F,Z)=(2,1,0,2,0,1)$. For $m\ge3$ in particular
$$
                   A\le(r+1)C-3r .
$$

## Summation and thresholds

All but $o(n^3)$ angles are in tight components with $m<k$ by the closure lemma in [many.tex](many.tex). Sum on those components only. If $\sum C\ge b\sum A-o(n^3)$ then
$$
  (2(r-2)+b)\sum A\le(n-r)|H|+o(n^3),\qquad
  D\le\frac{2(r-1)d}{r(2(r-2)+b)}+o(1).
  \tag{2}
$$
Here $\sum A=n^3 D/(2(r-1)^2)+o(n^3)$. Since $d^2\le D$ this also bounds $d$. Any fixed strict excess above the bound implies $\Omega_{r,k,\epsilon}(n^3)$ witnesses by subsequences.

* For every $r,k$ one can take $b=1/(r+1)$, giving $d\le16/27+o(1)$ for triples without the forest argument. In fact $C/A\ge1/(r+1)+3r/((r+1)\binom{k-1}2)$ for nonisolated components, so one may use the minimum of this and $2$.
* For triples, using the strict mean bound in [clusters.tex](clusters.tex) gives $\sum E\le-\sum A/(3k)+o(n^3)$. With $Z\ge A/\binom{k-1}2$, (1) gives
$$
 b=\frac13+\frac1{9k}+\binom{k-1}2^{-1},\qquad
 d\le\frac4{3(2+b)}+o(1)<\frac47+o(1).
$$
For $k\ge6$ another choice is $b=1/3+1/(6k-27)+(1-6/(6k-27))/(9k)$. Indeed $A+2E=3F-3Z\le(6k-27)Z$ including the isolated case, and then use (1) and the same mean bound. Take the larger of the two $b$ values. These inequalities give strict improvements over the limit $4/7$ at fixed $k$, without any claim of optimality.
* For tripartite triples $F=0$ since a point $z$ outside $e$ can reach only two of its three points by a block. Thus $b=1/2+3/(2\binom{k-1}2)$ works by (1). In particular $d\le8/15+o(1)$, or occupancy at most $4/5+o(1)$ in a balanced partial Latin square. This last assertion concerns arbitrary fixed $k$, not the special four-block half-density threshold.

[DATA] [check_flags.py](check_flags.py) checks (1) and the outside incidence accounting on generated finite systems. It does not check the asymptotic closure and forest results. No verification or publication outside the local workspace.
