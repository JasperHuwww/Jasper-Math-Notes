# Fixed palettes in every pair design block size

[Proof, provisional, priority independent review] For every fixed $r\ge3$ there is a fixed finite $c_r$ and there are arbitrarily large full $S(2,r,N)$ with $c_r$-colourings of their blocks having in total only
$$
                O_r(N^3/\log N)
$$
monochromatic four-block sets spanning at most $4r-5$ points. This includes $S(2,5,N)$ with bound fifteen on the span. It gives no obstruction to the twelve-colour positive result there or to a pure existence theorem. See [Steiner stars](steiner-stars.md) for a much smaller palette at $r=3$.

## 1. Parameters and classification

Take a base $S(2,r,M)$ with $M$ growing and set $d=(M-1)/(r-1)$. Choose finite fields of orders $q\ge r$ and $Q\ge r-1$, fixed in terms of $r$. The former is used for all point coordinates. The latter only indexes partial matchings. Replace every point by a fibre of size $b=q^D$, where $D=O_r(M)$ is specified below. Use an internal $S(2,r,b)$ in every fibre. Every base block will carry a collection of transversal blocks with each cross pair covered exactly once. Thus $N=Mb$.

For prime power $r$ use $q=r$ and take all affine lines in the spaces of orders $M=r^k$ and $b=r^D$ for the two required designs. A pair determines a unique line, so in particular this case needs no external existence theorem. For general $r$ use a prime $q>r$ and take both $M,b$ congruent to one modulo $r(r-1)$, increasing $D$ by a bounded amount if needed by Euler's theorem. [Wilson, An existence theory for pairwise balanced designs III](https://www.sciencedirect.com/science/article/pii/0097316575900679) gives both designs for large sizes. Its two congruences at index one follow immediately.

In a linear system the deficit from $4r$ is the sum of degrees minus one over the covered points. A point common to all four would give deficit only three. A point common to three gives two, and the remaining block must meet all three away from this centre, at distinct points. This is the sail. Otherwise at least five of the six block pairs meet. Choose two universal blocks. The two remaining blocks meet each at distinct ends, giving two disjoint cross pairs.

Any fixed angle lies in only $O_r(1)$ such sets. In the sail, two given spokes specify the centre and a bounded choice of two hits recovers the transversal. The last spoke uses the centre and a hit on that transversal. Given a spoke and a transversal, choose the centre on the spoke and recover the other two spokes from their hits. With maximum degree two any intersecting pair has a common neighbour in the intersection graph. Two hits determine that neighbour and another two determine the last block. Thus each block is in $O_r(N)$ sets. Ignore the $O_r(Mb^2)$ internal blocks, with arbitrary colours from the same palette. Angles over a single base block cost at most $O_r(M^2b^3)$ more sets since that table has $b^2$ blocks, each in $O_r(b)$ angles there. Both costs are $O_r(N^3/M)$.

## 2. A fixed directory of directed slots

Give the base points and blocks fixed orders. Write $I$ for the $r$ roles in increasing order inside each block, identified with $r$ different elements of $\mathbb F_q$. Each actual point over $p$ has a list for each $x\ne p$ of
$$
                  K=1+(r-1)(Q-1)
$$
field entries towards $x$. One is the sail entry. The others have indices $(i,a)$ with $1\le i\le r-1$ and $0\ne a\in\mathbb F_Q$. These are relative indices interpreted within a current block. Further coordinates will be given in §§4–5.

Inside $B$, at each $p\in B$ collect the entries towards the other points of $B$ in increasing order. For each of the $(r-1)K$ positions require the $r$ values, in their roles, to be evaluations of one affine polynomial over $\mathbb F_q$ of degree at most one. Record all its coefficients in the colour $C$. Thus
$$
                         c_r=q^{2(r-1)K}.
$$
Any two actual inputs over $B$ determine $C$, and all the selected coordinates are now fixed. For any ordered pair $p,x$ let $f_C(p,x,j)$ be the value in slot $j$ towards $x$ prescribed by $C$ in the unique base block through $p,x$. This is defined whether or not that base block is $B$.

## 3. Sail test

For each $x\notin B$ take the sail entry at every $p\in B$ towards $x$ and subtract the corresponding prediction. Require the results in roles $t\in I$ to be
$$
                          t^2+\alpha t+\beta .
$$
Here and below the coefficients per test are free, determined by any two values, and are not recorded in the colour. At most two positions can vanish. If the centre of a monochromatic sail is over $x$ and its transversal lies over $B$, this is impossible when $x\notin B$. If $x\in B$, the projection of each spoke contains $x$ and its hit on $B$, which have distinct projections by transversality. Hence the spoke and transversal project to the same block, an ignored angle.

## 4. Matchings and the common pivot

At each $z$ give each base block $B$ through $z$ a fixed injection
$$
                   \iota_{z,B}:B\setminus\{z\}\longrightarrow\mathbb F_Q.
$$
For each pair of such blocks $B_0<B_1$ and each $(a,h)\in\mathbb F_Q^\times\times\mathbb F_Q$ form the partial matching
$$
                \iota_{z,B_1}(u)=a\iota_{z,B_0}(p)+h
            \qquad(p\in B_0\setminus\{z\},\ u\in B_1\setminus\{z\}).
\tag{1}
$$
Any two disjoint crosses belong to such a matching by interpolation with two distinct inputs and outputs. The slope is always defined from the earlier side, even when processing the later side.

At each actual pivot over $z$ include, for every $(a,h)$, a potential on the $d$ blocks through $z$ with last value zero. For the test on $B_\epsilon$ take as the pivot entry
$$
                  P_z^{a,h}(B_0)-P_z^{a,h}(B_1)+\epsilon .
\tag{2}
$$
For fixed $z,B_\epsilon,a,h$ these are independent coordinates as the other block varies. After removing the offsets and normalizing the sign these are all differences from one value, a bijective presentation of the potential with final zero. The two readings at the same actual pivot differ by one.

Inside $B=B_\epsilon$, at each matched leaf $p$ towards its mate $u$ take slot $(i,a)$, where $i$ is the rank of $z$ among $B\setminus\{p\}$, and subtract $f_C(p,u,(i,a))$. Use one fresh filler coordinate at each unmatched leaf. Demand that the resulting $r$ entries, including (2), be evaluations of an affine polynomial in the $r$ roles over $\mathbb F_q$. Use every matching, even those with fewer than two edges.

Two monochromatic disjoint crosses with the two initial blocks all of colour $C$ force two zero evaluations in each matching test, so both affine polynomials vanish identically. This would give zero for both readings (2), impossible. It is essential that the *same actual pivot* is shared, and there is no requirement that the selected slot indices coincide across a cross pair.

## 5. Dimension and unique completion

Fix $B$ and $p\in B$. For each external $u$, rank $i$ determines $z$, and the unique other block through $z,u$ is determined. For a fixed slope $a$ exactly one $h$ matches $p,u$ in (1), including when $B$ is later. Thus every nonsail external slot is used exactly once. At $p$ there are $(r-1)(d-1)$ choices of pivot other than $p$ and opposite block. Per slope, exactly $r-1$ intercepts match $p$ and $Q-r+1$ do not. Consequently the common number of fillers at each point is
$$
                  (r-1)(d-1)(Q-1)(Q-r+1).
$$
Use any fixed bijection from this set of indices to the unmatched positions for the current $B,p$. Different blocks may use different bijections. The potential at $p$ is used only when $p$ itself is pivot. Therefore take
$$
 D=(M-1)K+Q(Q-1)(d-1)+(r-1)(d-1)(Q-1)(Q-r+1)+\mathrm{pad}.
$$
Any padding coordinates are ordinary affine evaluations over the $r$ roles. After fixing $C$ from any two inputs, the remaining coordinates at each point are presented bijectively as one field element per test, including the translated stars. Every test interpolates uniquely from the two input values. This proves unique transversal completion for every pair. It completes the construction since $\log N=\Theta_r(M)$ and all nonexceptional cases in §1 were excluded.

For $r=5$ take $q=5$, $Q=4$. There are no fillers, $K=13$ and this first palette is $5^{104}$. The size is a sufficient bound only.


## 6. Matching the slot numbers at opposite ends

[Proof, provisional] Write $J=(r-1)(Q-1)$. The disjoint-cross part needs only $J$ colour symbols over $\mathbb F_q$, down from $2(r-1)J$. For each unordered base pair $p,u$ make a bipartite multigraph. Its two vertex sets are the blocks through $p$ excluding the one through $p,u$, and likewise through $u$. Put an edge for every test of §4 matching $p$ to $u$ at a pivot common to the two blocks. At a given block on either side there are $r-1$ choices of pivot and $Q-1$ slopes, each giving one edge by §5. A regular bipartite multigraph splits into perfect matchings by the degree proof of Hall's condition followed by successive removal. Label these matchings $1,\ldots,J$. Now use the edge label as the slot on **both** sides, in place of the previous local indices. This preserves the bijection at every block and point.

For the selected entries of slot $j$, let $U_p(v)$ denote the entry towards $v$ within a block $B$, suppressing $j$. For clarity distinguish the global order $<$ from the distinct field roles $t_p$. Impose
$$
          U_p(v)=[p<v]\,c_j+H_p(t_v)-H_v(t_p)
             \qquad(p,v\in B,\ p\ne v),                            \tag{3}
$$
where $H_p$ are auxiliary affine polynomials, with only $c_j$ recorded in the colour. Any two points $x,y$ determine $c_j=U_x(y)+U_y(x)$. The remaining alternating array is uniquely determined by the two rows. Indeed one may add the rows of any symmetric biaffine polynomial
$$
                        A+B(s+t)+Cst
$$
to the $H$ without changing the array. This gauge sets $H_x=0$ and the slope of $H_y$ to zero, since $t_x\ne t_y$. The constant of $H_y$ follows from the array at $x,y$. The known rows now give both $H_v(t_x)$ and $H_v(t_y)$ for every other $v$, independently specifying $H_v$. Conversely this constructs a valid array from arbitrary input rows, including in characteristic two. Thus it gives exactly one completion of all selected slots.

For each matching test of §4 assign field roles anew, giving the pivot role zero and both endpoints of each matched pair the same distinct nonzero role. Unmatched leaves fill the remaining roles on either side. At the pivot take the difference $P_z^{a,h}(B_\epsilon)-P_z^{a,h}(B_{1-\epsilon})+\epsilon$, so the two pivot readings sum to one. At a matched leaf of slot $j$ take the actual entry minus $\epsilon c_j$. Fillers are unchanged. Require an affine polynomial on each side as before. If two disjoint crosses have the same colour as the two initial blocks, (3) on the two crosses gives zero for the sum of the two test polynomials at two distinct roles. But this sum is one at zero. This proves the claimed compression. The labels of the two cross pairs need not agree with each other.

## 7. Two sail symbols for affine bases

[Proof, provisional] For $q=r$ a prime power take the affine line base of §1. At every actual point add an arbitrary affine functional $g_p$ on $\mathbb F_q^k$. For the sail entries $L_p(u)$ replace their selected tests by
$$
                 L_p(u)+g_u(p)=s_{[p<u]},\qquad p,u\in B,\ p\ne u. \tag{4}
$$
Any two points determine $s_0,s_1$. For each other $v$ their entries towards $v$ determine the restriction of $g_v$ to the base line by interpolation. To specify all remaining functional coordinates, extend any two distinct points of the line to an affine basis. On each of the additional $k-1$ basis points require the values of the $r$ functionals, indexed in the order of an affine parameter on the line, to be affine evaluations. These requirements determine all remaining coordinates from the two actual inputs. The selected sail entries at all missing points are now determined by (4).

Use the line's affine parameter $t$ in §3, subtracting $s_{[p<x]}$ instead of the full prediction. At any hit of the same colour the translated value must equal $-g_x(p)$, affine in $t$ for the *same actual centre*. A monic quadratic cannot agree with that function at three distinct points. This proves the sail assertion. Combined with §6, the palette is
$$
              r^{(r-1)(Q-1)+2}.
$$
Thus the proof is self-contained for $S(2,5,N)$ with $Q=4$ and $5^{14}$ colours. For triples use the sixteen colours of [Steiner stars](steiner-stars.md) instead. For general $r$ without affine hypotheses §§3,6 together give $q^{J+2(r-1)}$.


## 8. Finite tests

[Data] [Checker](check_design_stars.py) uses seed 11571049 and all thirty lines in the plane of order five, with the matching field represented by the root of $X^2+X+1$ over the binary field. It factors the incidence multigraph separately for all 300 cross pairs, checks all 72 disjoint matchings per base angle, and solves in all 375 field coordinates. The run gave 300 recoveries from all ten pairs per sampled line, 75,000 probes of all external affine functionals, and 27,000 tests at a common actual pivot conditioned on the same initial colour. It is an implementation check of §§6–7 over this base.

