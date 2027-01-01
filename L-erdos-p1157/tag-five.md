# Forcing a two-cycle core with five records, and the missing contraction

[PROOF, provisional hand proof] The four-name upper bound of [tag four](tag-four.md) has a complementary lower bound at **five** records. The same choice of names works at every pair of original axes. All assertions concern the actual final extension. We do not force four records.

## 1. Codegrees in the three shadows

Write $F(x,y),G(x,z),H(y,z)$ for the three original zero-one shadows and let
$$
                       d_{xy}=\sum_z G(x,z)H(y,z).
$$
For each common neighbour $z$ let $f_z=(x,v_z,z)$ and $a_z=(u_z,y,z)$ be the two actual entries. We leave the dependence on $(x,y)$ implicit. If $F(x,y)=1$ write $e=(x,y,s)$ for the actual entry. At $z=s$ we have $f_s=a_s=e$. For all other common neighbours the two entries are distinct. At a fixed $(x,y)$ both the $u_z$ and the $v_z$ are injective in $z$.

In any chosen new column with tag $t$, define $P_{xy}$ to consist of the **ordered** pairs $(z,w)$ of different common neighbours with
$$
                               t(f_z)=t(a_w).
$$
It is the graph of a partial injection in the common neighbourhood, since the two lists of entries are individually proper. Its domain avoids $s$ if present, as does its range. Let $K=K(x,y,z,w)$ be any unit-bounded weight prescribed from a list of $\exp(o(n^2))$ choices before tagging. These weights may depend on the entire original table. Uniformly in them and in arbitrary unit-bounded matrices $D(z,w)$ chosen even after tagging,
$$
 \sum_{x,y}\left|
  \sum_{(z,w)\in P_{xy}} K(x,y,z,w) D(z,w)
 -\frac1J\sum_{z,w\ \mathrm{common}} K(x,y,z,w)D(z,w)
              \right|=o(n^3).                                    \tag{1}
$$
In particular $\sum_{x,y}||P_{xy}|-d_{xy}^2/J|=o(n^3)$.

Use [tag profiles §2](tag-profiles.md) with one additional prescribed factor on the full tuple. This is legitimate because every completion list can record its index at cost $o(n^2)$ bits. When all other variables are frozen the strip and sample estimates are unchanged, and the factor needs no other description. Thus $K$ may for instance encode whether the opposite cross of either long path below is occupied. Postselected within-slot weights would be different. For two unrestricted slots at a common tag, postselecting one entry class by the lower half of the tags and the other by the upper half would detect exact disjointness.

Indeed the two slots at the common tag are joined by $H(y,z)$, $G(x,w)$, $K(x,y,z,w)$, $D(z,w)$ and the dual sign on $(x,y)$. The slot masses give the coefficient $1/J^3$ per actual ordered pair of entries and $1/J^4$ per ordered pair in the independent model. The only omitted diagonal on the actual side comes from $f_s=a_s$, at most $n^2$ terms. Distinct entries at the same old $z$ have different tags. This proves the claimed scope of (1) by §2 there, with the extra prescribed tests included in every replacement when needed.

## 2. Occupied cells

Assume $F(x,y)=1$. For every $(z,w)\in P_{xy}$ read the following five records in the original projection,
$$
                     e,\ f_z,\ a_z,\ f_w,\ a_w.                   \tag{2}
$$
They span nine old points. Their nontrivial meetings are exactly
$$
            x:\ e,f_z,f_w,\qquad y:\ e,a_z,a_w,\qquad
                  z:\ f_z,a_z,\qquad w:\ f_w,a_w .
$$
Indeed injectivity gives distinct $x,u_z,u_w$ and distinct $y,v_z,v_w$, while $s,z,w$ are distinct. The only possible tag equality beyond the prescribed $t(f_z)=t(a_w)$ would be $t(a_z)=t(f_w)$. This would make a forbidden two-name four-cycle on the four records other than $e$. Thus there are exactly four different tags.

The displayed incidence subgraph is connected with minimum degree two and circuit rank two. Its three paths between $x$ and $y$ have lengths $2,4,4$ in incidence edges. By [tag four §§5–6](tag-four.md), the subgraph is **the** core in the four-name restriction. Indeed rank three could only come from an old Pasch with all other parts trees, which cannot contain this minimum-degree-two subgraph on five records. Any further different meeting creating another cycle is therefore impossible, including on other new columns. At equal rank the core equals the displayed subgraph.

In particular the unordered four-name set determines (2), even allowing all three choices of the original projection $F$. The two nodes of degree three identify the pair of axes and $x,y$. The record on the short path is $e$, and the repeated tag identifies which of the two long paths starts with $f_z$ at $x$. Use one fixed ordering per axis pair. There is no division by two. Distinct such cores give **different** four-name sets, also disjoint as indices from every four-record witness code of tag four §6.

For $F$ alone their number is
$$
          \sum_{F(x,y)=1}|P_{xy}|
              = J^{-1}\sum_{x,y} F(x,y)d_{xy}^2+o(n^3)
              \ \ge\ \frac{(|M|+T)^2}{J|M|}+o(n^3),              \tag{3}
$$
where $T$ is the number of loose triangles in $M$, and the quotient is taken as zero for the empty table. This uses the bijection of a loose triangle with its false triangle of pair meetings, giving $\sum Fd=|M|+T$. In particular $T\ge\tau n^3$ for fixed $\tau>0$ forces $\Omega_{\tau,R}(n^3)$ different four-name sets carrying these exact five-record cores. The standard triangle removal implication for fixed positive input density is used only if one wants to infer this hypothesis from density. Indeed the graph of the three shadows has $|M|$ edge-disjoint triangles and exactly $|M|+T$ triangles in all. Formula (3) itself uses no removal result.

## 3. Empty cells and a simultaneous view of the remaining problem

When $F(x,y)=0$, use the four records of (2) other than $e$. They form a cycle through $x,z,y,w$ in the meeting coordinates, with three tags. It is the only cycle of its three-name component. Thus the same count over holes gives
$$
                  J^{-1}\sum_{x,y}(1-F(x,y))d_{xy}^2+o(n^3)
$$
cycles with the indicated roles. Now there may be several components for the same three names. If these four entries were to have an additional old meeting they would not form such a three-name component. The direct list also rules this out by injectivity.

For comparison, using the same two long paths, keep $f_z,a_z$ from a single common neighbour with $z\ne s$, and seek the missing fourth record with pair $(u_z,v_z)$. This is precisely an occupied-cross test at the original repeated label $z$. With the central $e$ and the two $z$-entries this would give a genuine witness on at most seven old points. One can insert the predetermined weight $K=F(u_z,v_z)$ in (1), assigning zero to $z=s$ and to nonoccupied $(x,y)$. This gives the weighted formula
$$
 \sum_{F(x,y)=1}\sum_{(z,w)\in P_{xy}} F(u_z,v_z)
 =J^{-1}\sum_{F(x,y)=1} d_{xy}
       \sum_{z\ne s\ \mathrm{common}}F(u_z,v_z)+o(n^3).
$$
But the same unknown opposite-cross indicator persists on the right. Even exact uniform comparison on all product tests would not make it independent of the two arms. If the old table is free, both displayed main quantities are zero. 

A useful contrast in the incidence graphs is exact. The five-record core has two branch nodes representing **old points**, both of degree three. A seven-point witness has two branch nodes representing **records**, both of degree three. Both cores have circuit rank two. Forcing this rank alone is insufficient to distinguish them. We have no argument forcing the second kind on a free candidate.
