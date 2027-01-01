# Removing letters to enforce odd matched rectangles

[PROOF, provisional hand proof] This argument uses a full Latin table with arbitrary signs $f$ on $X\times Y$. It works in each orientation without any Hadamard, rank or colour count hypothesis.

## 1. A weighted obstruction on five letters

At $z$, let $P_z:X\to Y$ be its matching. For two distinct entries $(i,y,z),(t,v,z)$ of this matching call the comparison positive if
$$
                        f_{iy}f_{tv}f_{iv}f_{ty}=+1.
$$
Write $p_z$ for the number of ordered positive comparisons at $z$, $p=\sum_z p_z$. Use the actual signs on $f$, not separate signs on different matchings. Set
$$
     r_i=\sum_{t\ne i}|(ff^\top)_{it}|,\qquad
     c_y=\sum_{v\ne y}|(f^\top f)_{yv}|.
$$
Then $\sum r,\sum c\le p$, and on every positive comparison one has
$$
       \boxed{\quad n\le p_z+(r_i+c_y)/2+\min(r_t,c_v)
             \ \le\ p_z+(r_i+r_t+c_y+c_v)/2.\quad}               \tag{1}
$$
Either ordering of the comparison can be used. Thus the five-letter supports admit a fractional vertex cover of cost at most $2p/n$, using weights $(r_i/(2n),c_y/(2n),p_z/n)$.

To prove this fix $z$ and use the matrix $U_{it}=f_{i,P_z(t)} f_{t,P_z(t)}$ with $E=(U+U^\top)/2-I$ as in [matching defects §2](matching-defects.md). Thus $\sum |E_{it}|=p_z$. Summing $E$ over $z$ gives $ff^\top-nI$ by Latin uniqueness. The transposed board with inverse matchings has the same positive comparisons, proving both first moment estimates.

The exact commutator is
$$
           EU-UE=(U^\top U-UU^\top)/2 .
$$
The absolute column sum at $i$ on the right is at most $(c_y+r_i)/2$. The column $EU e_i$ has absolute sum at most $p_z$. On the other hand test $UEe_i$ against $Ue_t$, which has coordinates of modulus one. The inner product is $(U^\top U E)_{ti}$, of absolute value at least $n-c_v$ because $|E_{ti}|=1$. Hence $n\le p_z+(r_i+c_y)/2+c_v$. Transpose the original board, keeping the matched edges and reversing their row and column roles, to obtain the bound with $r_t$ in place of $c_v$.

In particular on a Hadamard board one positive comparison at a symbol costs at least $n$ ordered ones at that very symbol. Without orthogonality the costs at the other four letters cannot be discarded.

## 2. Simultaneous cleaning on the original letters

Fix $0<\epsilon<1/2$. Remove $i,y,z$ with $r_i>\epsilon n,c_y>\epsilon n,p_z\ge(1-2\epsilon)n$, respectively. This costs at most
$$
                      (2/\epsilon+1/(1-2\epsilon))\,p/n           \tag{2}
$$
letters in all, in particular $9p/n$ at $\epsilon=1/3$. Every two distinct remaining entries on a common matching give a negative product. More precisely, even using a deleted letter on the second entry, if the first entry survives completely and the symbol survives then both other letters of a positive partner must have been deleted, by the first inequality of (1). The signs at the two crosses are read on the full board, whether or not their own symbols survive.

Keep $f$ on all columns but restrict to remaining rows. Its Gram lies between $(1-\epsilon)nI$ and $(1+\epsilon)nI$ by the absolute row sums. The transposed conclusion holds for remaining columns. In particular at $p=o(n^2)$ we may take $\epsilon=o(1)$ slowly with $o(n)$ letters removed and the two Gram statements hold with vanishing relative **operator** error on their respective sides. No operator lower bound for the doubly restricted square or rectangle is needed.

For three boards use (2) in each orientation and take the union. One can thus force all three exact oddness laws on a common partial Latin square by deleting $o(n)$ letters when each $p=o(n^2)$. This requires small counts of **all** positive comparisons, including ones whose matched signs are opposite. We do not derive it from a small number of monochromatic four-sets.

## 3. A uniform path bound on the same core

Suppose $z,t$ are any two retained distinct symbols. For each nontrivial alternating path or cycle of their two retained matchings, with $e$ edges, put $m=\lceil e/2\rceil$. Then
$$
             \csc(\pi/(2m))\le\sqrt{(1+\epsilon)n}.             \tag{3}
$$
Indeed the $m$ by $m$ sign restriction built on the more frequent matching has exactly this operator norm by [relative paths §1](relative-paths.md). Its rows are retained and its crosses are evaluated on the full board. Use the one-sided Gram upper bound in §2. There is no exceptional pair of retained symbols in (3). All closed cycles have the same $2$-part of the half-length by [odd matching cycles §1](odd-matching-cycles.md), applied just to the closed components, whose between-component rectangles still use signs of modulus one.

For example, write $L=(\pi/2)\sqrt{(1+\epsilon)n}$ and $h$ for the number of deleted rows and columns. For every retained pair the original relative permutation has at most $h(1+L)$ letters on cycles longer than $L$. Indeed at most $h$ cycles are broken and no unbroken cycle can have length greater than $L$. On a broken cycle deleting $a$ vertices from the doubled cycle leaves at most $a$ runs of remaining vertices, including isolated vertices. Each run has at most $2L+1$ vertices by (3). Thus the doubled cycle has at most $a(2L+2)$ original vertices, giving at most $a(L+1)$ original rows. If a positive fraction of symbol pairs have a fixed positive fraction of letters on cycles longer than $2\sqrt n$, then $p=\Omega(n^{3/2})$ by taking $\epsilon=1/3$.

## 4. A host test using inconsistent parity equations

A list of formal comparisons can have odd size with every board position used an even number of times in the associated rectangles. Every signing incurs a positive comparison somewhere in this list, by multiplication. If one packs such lists with fractional weights whose total at any letter is at most one, the total packed weight is at most $2p/n$ by (1). Here the letters of a list are the union of the five-letter supports, counting each letter only once per list. In particular a linear packing forces quadratically many positive comparisons for every signing, even if a single list can be satisfied except at just one comparison. This implication tests a host property. It makes no claim that such a packing exists for every table.
