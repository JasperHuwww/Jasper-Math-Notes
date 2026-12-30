# All witnessing cells of a forward link

[PROOF, provisional hand proof] We use [linked six §§1–3](linked-six.md) and [universal switching (5)](universal-switching.md). The first result below concerns injective copies under one subcubic box direction. Section 5 gives a limitation for any attempt to deduce a signed six-cell relation just by retaining some of the specified cells.

## 1. Statement

Let $U$ be a partial Latin table of order $n$ and density bounded below inside an ambient table $E$ with $\min(C_X,C_Y,C_Z)=o(n^3)$. Fix $k\ge1$. There are $\Omega_k(n^{4k})$ ordered lists of $k$ disjoint records
$$
 A=(u,r,x),\quad B=(u,s,y),\quad C=(c,v,x),\quad D=(d,v,y),\quad
 I=(c,r,h),\quad J=(d,s,j)                                       \tag{1}
$$
in $U$, with distinct vertices within each part in each record. For each earlier record and each row $p$ of a later record include the following nine cells. Use all three columns $b$ of the earlier record, and all six occupied positions $(a,b)$ of that record:
$$
           (p,b,z_{pb}),\qquad (a,k_{pab},z_{pb}).                  \tag{2}
$$
For each column $q$ of the later record similarly use the three rows $a$ and six positions $(a,b)$ of the earlier record:
$$
           (a,q,w_{aq}),\qquad (l_{qab},b,w_{aq}).                  \tag{3}
$$
All these cells belong to $U$. Every new vertex $z,w,k,l$ is fresh and different from all others in its part, subject only to the repetitions displayed in (2)–(3). Thus there are
$$
               6k+54\binom{k}{2}\ \text{cells on}\
               10k+54\binom{k}{2}\ \text{vertices}.                \tag{4}
$$
The lists can be counted as sets with a bounded loss. For a single record there are $\Omega(n^4)$ choices in $U$ admitting $\Omega(n^2)$ individual real targets $(p,q)$ with all eighteen cells (2)–(3) and the target cell. The 25 cells then have exactly 31 vertices. For each such record one can choose linearly many targets with the new vertices disjoint across choices.

A fixed finite colouring of the cells is allowed with all specified cells of one colour, by first retaining a largest class. The output part for the binary relation (1) is arbitrary. No assumption on short reversal densities or spectra enters.

## 2. A subtable and the same-symbol pairs

Use the two-colouring of universal switching in the subcubic direction, permuting axes as necessary, and retain a largest class inside $U$, denoted by $D_0$. Thus $D_0$ has $o(n^4)$ six-cell sets on at most nine vertices. This is the only use of this colouring. All witnesses of (2)–(3) will be taken in $D_0$ as well.

For a table $D'$ write $m_{D'}(e,e')$ for the number of common swap neighbours of two grid positions, with both moves in $D'$, as in [correlated six §1](correlated-six.md). We have
$$
   \sum_{\substack{e,e'\ {\rm occupied\ in}\ D_0\\
                    e\ne e',\ {\rm same\ symbol}}}
                    m_{D_0}(e,e')=o(n^4).                         \tag{5}
$$
Indeed, take $e=(a,b),e'=(a',b')$ with common symbol $x$. A common neighbour $(p,q)$ supplies
$$
       (p,b,z),\ (a,q,z),\ (p,b',z'),\ (a',q,z').
$$
For $p\notin\{a,a'\}$ and $q\notin\{b,b'\}$ the six cells form a prism on nine vertices, with bounded multiplicity. For each fixed exceptional row or column there is at most one neighbour, costing $O(n^3)$ altogether. There is no claim of (5) with $m_E$ on the left. In particular colouring just the two equal-symbol cells would not justify (5).

## 3. Obtaining the records and bounding collisions at one probe

Use linked six within $D_0$. For fixed $k$ it gives $\Omega_k(n^{4k})$ lists with all required cells defined and with $m_E(I,J)=o(n)$ at each record, identifying real cells with their grid positions. This follows by choosing the common target sets within the current subtable and using the ambient upper cutoff of linked six at each stage. The one-target case has $\Omega(n^6)$ choices. The two assertions allow us to ignore events of vanishing mass in full denominators.

Here are the load bounds in the independent description of a record by $u,v,x,y$. Each specified vertex among the three rows or three columns leaves at most $n^3$ choices and any two of these six vertices leave at most $n^2$. Indeed the other two rows are $M_x^{-1}v,M_y^{-1}v$, the other two columns $M_x u,M_y u$, where $M_x$ is the matching $X\to Y$. For two computed coordinates on one side fix the input and solve for the two symbols. For one on each side fix $x,y$ and recover both inputs. A prescribed input and one computed coordinate allow at most two free variables by the same formulas. Every individual old symbol has load at most $n^3$, including $h,j$ by the two-coordinate position bound. For pairs of occupied positions with different rows and columns the more precise list is as follows.

* $A,C$ and $B,D$ have the same symbol within each pair. The pair leaves at most $n$ choices, since for $A,C$ only $y$ is missing, and likewise for $B,D$.
* $I,J$ have the ambient upper cutoff already imposed.
* Each of $A,D$ and $B,C$ determines the entire record by the two actual symbols and $u,v$. Each of $A,J$ and $B,I$ determines $u$ and one symbol, then the second symbol by the column of the other endpoint at $u$, then $v$. Each of $C,J$ and $D,I$ does the same with the roles of the axes exchanged.

For a fixed earlier record, a repeated column output $k_{pab}=k_{pa'b'}$ means that the two positions have a common neighbour with row $p$. At one row or column shared by the two positions, this is impossible by injectivity. In the first bullet the total count over records and probes is $o(n^5)$ by (5) and the factor $n$. In the second it is $o(n^5)$ by the cutoff. In the last bullet it is at most $n^4$ by
$$
                        \sum_{e,e'} m_{D_0}(e,e')\le n^4
$$
over the full grid, since every position has degree at most $n$. For the row outputs $l$ use the same common-neighbour calculation with the column $q$ prescribed. Each individual probe has load at most $n^3$ in its later record or $n$ in the one-target version. Thus these are negligible losses in the required full counts.

## 4. All other coincidences

Every new coordinate separately is injective in its probe $p$ or $q$ for fixed older data. For example $k_{pab}=M_{P_b p} a$ with $P_b$ the row-to-symbol matching at $b$. On different steps of the list, compare two new coordinates by exposing all records before the later probe and using this injectivity. For two different probes in one record use the two-coordinate bound of §3. With the same probe but two different earlier records, equal fresh symbols would require equal old column or row indices. For equality of two output labels $k$ with a common probe, freeze the other earlier record and the probe. For each possible column $b$ of the remaining earlier position its row $a$ is determined by the required label and $P_b p$. Thus at most $n^3$ descriptions of that earlier record survive. Use the transpose for $l$. The same-probe, same-record cases are §3 and the distinctness of the symbols on a fixed row or column.

A collision with an old vertex from a strictly earlier or strictly later record costs one free variable. Against an old vertex within the probing record, for $k,l$ use the joint row-column bound there. For $z_{pb},w_{aq}$ freeze the probing record and expose the old column $b$ or row $a$ in the earlier record. This again leaves at most $n^3$ earlier choices. The one-target version uses the two free coordinates $p,q$ and injectivity of its symbol in either, giving the same losses. All counts used the whole product before any thinning. Since the pattern is fixed, the union of the losses is negligible.

The one-target conclusion per record follows by averaging the surviving $\Omega(n^6)$ choices over at most $n^4$ records. For each fixed old record any given new vertex in any role costs at most $n$ targets. Greedy selection therefore gives the disjointness claim.

## 5. The shortest signed boundary inside the displayed cells

Now take (1)–(3) as a formal table, with exactly the specified equalities. We may also use single target blocks, each with one base cell, in place of some of the records. Only the displayed cells count. **No nonempty signed sum of at most six cells has boundary zero or the difference of two vertices in one part.** Here a sum is reduced by cancelling identical cells with opposite signs, and length counts absolute coefficients. With at least one record and a later target or record, the shortest nonzero such boundary has length eight by [linked six (5)–(6)](linked-six.md).

To see why it suffices to check distinct cells, project away the possible boundary part. In this bipartite graph the signed coefficients give an integral circulation by directing positive and negative edges oppositely. The graph is simple because the table is Latin. The circulation decomposes into directed simple cycles of even length at least four, so only one cycle is possible. This observation also gives an equivalent finite check using all three projections.

Call cells of (1) or the individual target base cells. Each new symbol in (2) or (3) has a centre and petals, and each petal uses a degree-one vertex. Within the base cells alone, every used block must have total coefficient zero, using either balanced part. In a record, balance of $Z$ rules out $I,J$ and leaves only $A,B,C,D$. Balance of $X$ would then rule out $C,D$ and balance of $Y$ would rule out $A,B$, either of which suffices by the two symbol pairs. If only $X,Y$ must balance, their graph is one six-cycle and its alternating boundary in $Z$ is $\pm(2e_x-2e_y-e_h+e_j)$. A singleton block cannot be used. This proves the base case.

Suppose first that only $Y$ may have a boundary, allowing also the zero boundary. The leaves in $X$ are forbidden. Balance of $Z$ then excludes all of (3) and requires each used symbol of (2) to occur twice with opposite signs. Each such pair uses at least one $Y$ leaf. At most two leaves are allowed.

* A single pair of petals requires the remaining base sum to give just a row difference between the two petal rows. The base case rules this out. A single centre-petal pair has row imbalance across different blocks, impossible since the base sum balances symbols within blocks.
* For two pairs, each uses its centre and a petal. The leaves consume the entire boundary with opposite signs. The other contributions, in row and column coordinates, are
$$
      (e_p-e_a-e_{p'}+e_{a'},\ e_b-e_{b'}).
$$
If $b=b'$, no two base cells could cancel symbols and columns. With no base cells the rows require $p=p'$ and $a=a'$ since $p,p'$ lie outside the block of $b$. This reuses the same centre. If $b\ne b'$, exactly two base cells are required and they share their symbol. Hence $b,b'$ are in a single earlier block. Its external rows must cancel, giving $p=p'$. The two base cells now have positions $(a,b'),(a',b)$ by the signs of their coefficients. The other two corners $(a,b),(a',b')$ are base positions as well, impossible in the earlier six-cycle or singleton.

Exchange $X,Y$ for a row boundary. Finally, for a symbol boundary there can be no leaves. Every used centre contributes a separate new symbol, so at most two can be used. One centre is impossible by subtracting the row and column totals in each block. Two must have opposite signs and the same ordered pair of row block and column block, which are distinct. All remaining base symbols must cancel. In the row block the base sum has to give only a row difference or zero, and similarly in the column block. Each case was excluded for any nonempty base sum there. The two centres alone cannot match both coordinates. This proves the assertion.

In particular the displayed table has no four cells on at most seven vertices. Indeed, for four cells in a Latin table each part has at least two vertices if the total is at most seven, and two parts then have exactly two. This gives a rectangle with a repeated diagonal entry in the remaining part, whose alternating boundary is zero or a vertex difference. This obstruction only concerns the specified copy. Other cells of the ambient table and extra coincidences in different diagrams are not covered.

The freshness hypothesis matters at a single coincidence. For one target identify $k_{p,c,r}=k_{p,u,s}=k$ and leave every other vertex unchanged. Then
$$
     A-C-(p,r,z_{pr})+(c,k,z_{pr})+(p,s,z_{ps})-(u,k,z_{ps})
                      = e_s-e_v .                                \tag{6}
$$
This is a common neighbour of $I,B$ in §3. The merged table is still Latin and still has no four-set on seven vertices, as can also be checked by the three projection searches below. The proof of abundance in §§1–4 does not give abundance with this coincidence.

[DATA] [Finite checks](code/check_codex_complete_links.py) search the three projections for $k=1,\ldots,6$, with and without one extra target, and for the merged one-target table. Across these tables the search visited 79,068 four-cycles and 9,626,279 six-cycles. Only the merged table admitted a signed six with the indicated boundary, up to cyclic order and reversal. On 29 cyclic or dihedral tables with possible deletions the script verifies 10,386 same-symbol hits, the position loads of 14,006 ordered records and 420,180 output comparisons. These finite checks concern identities and the combinatorial case split.
