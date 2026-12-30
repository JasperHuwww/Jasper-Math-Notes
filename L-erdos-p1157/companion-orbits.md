# Elementary abelian orbits on repeated symbols

[PROOF, provisional hand proof] This uses [companion pairs §§6–8](companion-pairs.md). Take a half-density sequence of order $n$ and suppose
$$
                        N=O(n^2),\qquad N-P=o(n^2),              \tag{1}
$$
where $P$ counts intercalates. Fix $k\ge2$ and a family of $\Omega(n)$ disjoint $k$-sets $S$ of symbols with diameter $o(n)$ in symmetric difference of both shadow neighbourhoods, uniformly throughout the family.

## 1. Conclusion

Up to $o(n^2)$ incidences of the given symbols, their matchings admit the following simultaneous description, keeping the original labelled cells.

* For each $S$ they are supported on paired row and column sets $U,V$, disjoint on each side for that $S$. We call each such pair an orbit. Its two sides can be identified with the same binary vector space $D$, of order between $k$ and $2^{k-1}$. On it the given symbols act by distinct translations $v_s$ generating $D$, with a designated one acting by zero.
* The rows of $U$ have mutually close symbol neighbourhoods, as do the columns of $V$. In each retained orbit the **entire original restriction** to $U\times V$ consists of whole distinct translation matchings, including the $k$ prescribed ones. All the additional symbols used there have both their neighbourhoods within $o(n)$ of those of the prescribed ones. Some translations may be absent.
* In particular, if there is no subsequence with a linear number of disjoint $(k+1)$-sets of such close symbols, only the prescribed translations occur after discarding a further $o(n^2)$ incidences. In that case the relative occupancy inside each retained orbit is exactly $k/|D|$.

As a consequence all but $o(n)$ rows have at least $2^{\lceil\log_2 k\rceil}-1$ other rows with nearly identical symbol neighbourhoods, and likewise on the column side. Use the cut argument of companion pairs §7 with the increased class size. No single partition of the row and column sets into orbits common to all $S$ is asserted.

## 2. Simultaneous permutations

For each $S$ choose one symbol $s_0$ as base. There are $\Omega(n^2)$ incidences at the bases by uniform degree concentration outside $o(n)$ symbols. The two domains differ by $o(n)$ between any two members of a set, and similarly for images. Thus after loss of $o(n^2)$ incidences the action of each symbol can be studied on the base domain with columns identified by $M_{s_0}$. More explicitly, on the full base domain $C_{s_0}$ extend each partial injection $M_{s_0}^{-1} M_s$ arbitrarily to a permutation $T_s$. The total number of entries requiring extension is $o(n^2)$ over the sets, and $T_{s_0}=1$.

For every pair $s,t$ in a set, at a common row both crosses of the angle are positive with $o(n^2)$ exceptions in aggregate, by the image differences. The positive angles with no Pasch cost $O(N-P)$ over all sets by the seven-point classification in [class records §2](class-records.md). Thus the relative permutation $T_t^{-1}T_s$ squares to the identity except at $o(n^2)$ entries in total. Indeed at an initial row a Pasch gives the transposition with the second row. Failures of the required unextended entries at either row still cost only $O_k(1)$ per extension by injectivity. In particular every generator is an involution and the generators commute up to $o(n^2)$ exceptions in the sum of Hamming counts. For the latter use $(T_t^{-1}T_s)^2=1$ and the two generator identities, with Hamming counts invariant under multiplication by permutations.

Here is an explicit passage to exact orbits. Index the other generators by a basis of $A=\mathbb F_2^{k-1}$. Let $T_a$ be the word in increasing order for a vector $a\in A$. For each of the finitely many $a,b$ the relation $T_aT_b=T_{a+b}$ fails on $o(n^2)$ inputs in aggregate by sorting and cancelling. Discard starting rows where one of the relations fails or one of the rows $T_a x$ uses an extension. We also discard starts where an edge $(r,T_s r)$ at one of these rows violates the following agreements:
$$
        G_r\simeq G_{T_s r},\qquad
         H_{M_{s_0}r}\simeq H_{M_s r}.                            \tag{2}
$$
Here and below $\simeq$ allows $o(n)$ differences at a common slowly vanishing relative tolerance. The first estimate uses companion pairs (8) on the shared column $M_s r$, the second on the shared row $r$. Each exceptional row in these deletions costs at most $|A|$ starts. On each remaining start the map $a\mapsto T_a x$ identifies its image with the cosets of the stabilizer, and each generator acts by addition of its basis vector there. This image is invariant under every generator and its inverse. Therefore the images through good starts are equal or disjoint, and the original matchings on them are genuine translations. Distinct symbols have distinct shifts by Latin uniqueness. The bounds on size follow. Equations (2) along paths of bounded length give the asserted one-sided proximity throughout each orbit.

## 3. Other cells inside an orbit

It is important that a cell of an external label could conceivably occur in the displayed rectangles of several different sets $S$. Here is the multiplicity control.

Use the graph joining distinct columns of degree $n/2+o(n)$ within $.01n$ in symbol neighbourhood difference. It has $O(n)$ edges by companion pairs §8. Discard orbits meeting a column of atypical degree. This costs $o(n^2)$ incidences by charging to a base entry through that column, as a column is used at most once per base and the orbit sizes are bounded. For a fixed $L$ also ignore orbits with a column of graph degree greater than $L$, at cost $O_k(n^2/L)$. In the remainder the record of an arbitrary position $(x,j)$ inside an orbit has multiplicity at most $L+1$. Indeed the base column $y=M_{s_0}x$ is $j$ or a neighbour of $j$, and $x,y$ determine $s_0$, the prescribed set and the orbit. Also any one vertex occurs as a row or column of only $O_k(n)$ such positions counted with multiplicity.

In the binary coordinates take an actual external cell at row $x$, column $x+w$, with label $t$. For each prescribed $s$ the other cell at $x$ has column $x+v_s$. Both column neighbourhoods are near identical. To infer both crosses positive one needs agreement **at the particular symbols** $s,t$. We justify it over all these records. For each column $j$ there are at most $L+1$ possible partner columns. Their total number of disagreements is $o_L(n)$ for that $j$. For any specified $j,t$ the actual cell is unique and the multiplicity of the record is bounded as just shown. The same applies to the prescribed cell and its partner column (or use that $s$ already belongs to every column of the orbit). Thus apart from $o_L(n^2)$ instances both crosses are present. By (1) the two cells give a Pasch apart from $o_L(n^2)$ more. Each fixed angle is used only boundedly often, since its prescribed symbol determines its set and its initial row determines the orbit.

The second row of this Pasch is necessarily $x+w+v_s$, by the prescribed matching. Thus it too is in the orbit, and its entry of label $t$ is at translation $w$. Discard any orbit with even one failure. The loss is $o_L(n^2)$ for fixed $L$. Repeat the exact rule on each remaining cell. The moves $w+v_s$ generate $D$, since one of the shifts is zero and the $v_s$ generate $D$. Hence $t$ acts by that same translation on **every** row of the orbit.

The four cells of the Pasches just used have bounded multiplicity in these records for fixed $k,L$. This is immediate for the two prescribed roles. For either external role fix the cell, choose its orbit in at most $L+1$ ways, then choose $s$ and the starting row in boundedly many ways. Both pairs of row and column symbol neighbourhoods are close by (2). Apply the converse of companion pairs §8. If at any fixed positive distance threshold a positive proportion of these records had $t$ far from $s$, conditioning on them would give a contradicting Pasch law. This proves closeness on both incident axes at all but $o_L(n^2)$ occurrences, with the distance threshold tending to zero slowly.

For fixed tolerances the loss from the earlier $L$ truncation can be made arbitrarily small. Letting $L$ increase sufficiently slowly and the tolerance decrease sufficiently slowly proves the uniform orbit assertion after $o(n^2)$ losses. Finally, if a positive fraction of the incidences were in orbits using an external label, the list of sets $S\cup\{t\}$ from these occurrences would have $\Omega(n^2)$ entries counting repetitions. Any given vertex occurs in $O_k(n)$ entries for prescribed vertices, and $O_{k,L}(n)$ for the external vertex at a fixed sufficiently large truncation retaining positive mass. Greedy selection therefore gives $\Omega(n)$ disjoint enlarged sets of diameter $o(n)$, as claimed.

The hypotheses concern repetition of labels and an exact-seven bound. In particular the proof supplies no general bound of order $o(n^2)$ on the number of cells.
