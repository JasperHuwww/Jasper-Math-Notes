# Removing one side of the repeated fourth-trace terms

[Local hand proof for independent challenge.] We improve the single-axis regime in [eight blocks](eight-blocks.md) at a cost of additional independence in just one part of the proof. The removal below applies before taking an absolute value on return words. It is valid separately on either side. Dropping both sides in the same trace by this argument would be unjustified.

## 1. Statement

Use full lifts of group tables of order $m$ with $k$ conjugacy classes, fibre size $h$, $n=mh$. Let $m,h\to\infty$ and
$$
                              h=o(k).                            \tag{1}
$$
In each base cell choose any fixed Latin filling, then randomly permute **one** prescribed axis with uniform ordered distinct pair images. The chosen axis may depend on the cell. Suppose the random choices at any at most twelve cells are independent.

Then all the joint profile and threshold conclusions of [pinned returns §§3–4](pinned-returns.md) hold with probability tending to one. In particular every fixed finite palette has cubic monochromatic counts on exactly seven physical vertices for near-full coverage on bases of bounded nilpotency class. As before the model comparison itself uses no such base input.

Eight-wise independence suffices for arbitrary axes under (1) and $h^2=o(m)$, improving the earlier $h^2=o(k)$ when $k$ is small. For any requested collection of pivots, eight-wise independence already suffices under (1) if the chosen axis is always different from every requested pivot. More generally the eight-wise statement needs the additional condition of §4 only on those rectangles which use four pivot-randomized cells. This identifies the part of the proof where the extra independence enters.

## 2. A deterministic inequality

Use the row, column and label roles $X,Y,Z$ in [bundled arms §§2–3](bundled-arms.md), with pivot $Z$ and $t=2$. Let $W_z$ be supported on the actual matching $L_z$, with arbitrary weights of magnitude at most one that vanish outside a fixed set $\mathcal B$ of base cells. Use
$$
 A=\mathbb E_z (L_z-C_{\bar z})\otimes W_z^{\mathsf T}\otimes W_z^{\mathsf T},
 \qquad P=\mathbb E_\ell C_\ell\otimes C_\ell^{\mathsf T}\otimes C_\ell^{\mathsf T}.
$$
Put $K=mk$. Then $\|P\|_{S_4}^4=K$ and $PP^{\mathsf T}P$ equals $K/n^3$ on the support of $A$. For unit-bounded real vectors $u,v$ let $U,V$ be their diagonal matrices. Write
$$
 T_R=\sum_{\bar p\ne\bar q} |(AA^{\mathsf T})_{p q}|^2,\qquad
 T_C=\sum_{\bar p\ne\bar q} |(A^{\mathsf T}A)_{p q}|^2 ,
$$
where the bar denotes the entire tuple of three names on the corresponding side. We have
$$
  |n^{-3}u^{\mathsf T} A v|^2
       \le \frac4k + \sqrt{\frac{\min(T_R,T_C)}{K}}.             \tag{2}
$$

Indeed $K n^{-3} u^{\mathsf T} A v=\langle A, U PP^{\mathsf T}P V\rangle_F
=\langle P^{\mathsf T} U A,P^{\mathsf T}P V\rangle_F$. Its square is at most
$K\langle AA^{\mathsf T},U PP^{\mathsf T} U\rangle_F$. Off the equal-name tuples apply Cauchy to bound this last inner product there by $\sqrt{K T_R}$. On an equal-name pair $(PP^{\mathsf T})_{pq}=1/(mh^3)$, since each name tuple has $m$ neighbour tuples with uniform fibre averaging. At any fixed physical column $d$ the absolute mass of $A_{\cdot d}$ in each row-name tuple is at most $2/m$. Indeed the neighbour determines the label name, the centred column has absolute sum at most two and both other columns have absolute sum at most one. There are at most $m$ such tuples. Hence
$$
  \frac1{mh^3}\sum_d\sum_{\mathbf i}
    \left(\sum_{p:\bar p=\mathbf i}|A_{pd}|\right)^2
            \le \frac{n^3}{mh^3}\frac4m =4m.
$$
After division by $K$ this costs $4/k$. Transposition gives the other choice. This use of the absolute mass of each individual column avoids a Hilbert–Schmidt estimate for the discarded part.

For a physical word $w=(z_1,z_2,z_3,z_4)$ write $\lambda=(a,b,c,d)$ for its four names. Use the uniform law $I$ in bundled arms §1, so $c=ba^{-1}d=da^{-1}b$. Let $N_+$ be the ordinary rectangle count in the order $1,2,3,4$ followed from a row, and $N_-^{\mathcal B}$ the opposite count followed from a column, requiring all four base cells in $\mathcal B$. Put $X_0=N_+/m$ and $Y_{\mathcal B}=N_-^{\mathcal B}/m$. Then
$$
 \frac{T_R}{K}\le
   \mathbb E_I 1_{a\ne b}|X_0-1|Y_{\mathcal B}^2,\qquad
 \frac{T_C}{K}\le
   \mathbb E_I 1_{a\ne d}|X_0-1|Y_{\mathcal B}^2.                \tag{3}
$$
In the expansion of the fourth trace, if $a=b$ all three coordinates come back to their own names after steps one and two. Conversely the root coordinate alone forces this equality if it returns to its name there. Likewise the column-side return between steps one and four is equivalent to $a=d$. Thus the restrictions in the two sums defining $T_R,T_C$ depend only on the name word. In particular the entire centred root trace $N_+-m$ is retained on every surviving word, with the auxiliary traces in transposed order as in [bundled arms (6)](bundled-arms.md). The root has no block mask, which will matter below.

If (3) gives an $o(1)$ bound for **either** side for each of a bounded partition of the auxiliary cells, it suffices to obtain the crossed-slot estimates of pinned returns §3. To see this split the count linearly by its opposite matched block. On each piece use Cauchy on the unrestricted matched root, then (2) to compare the sparse second moment with the dense root law. Specifically for $D$ in [bundled arms (2)](bundled-arms.md) with this $W_z$, use $u(x,v_1,v_2)=f(x,v_1)f(x,v_2)$ and $v(y,u_1,u_2)=g(u_1,y)g(u_2,y)$. Then $n^{-3}u^{\mathsf T}Av=\mathbb E_\nu D^2-\mathbb E_\mu D^2$. The dense moment is at most $c_X(f)$ as in (11) there. Sum the resulting bounds for the original count. For $c_Y$ exchange matched roots and transpose the problem **before** splitting by the new opposite block. This costs a constant factor in the cut bound, harmless since the number of pieces is bounded independently of $h,m$. We never restrict the root in the second-moment discrepancy.


## 3. The surviving collapsed side

Split the auxiliary blocks by the chosen randomized axis. For type $X$ use $T_R$, for type $Y$ use $T_C$, and for type $Z$ either choice works. A rectangle with both sides collapsed is removed. A surviving single collapse in the auxiliary rectangle uses the following two blocks.

* For $a=b$, $c=d$, $a\ne c$, the auxiliary path starts in a column fibre and makes two returns to this name through distinct row names. This case is retained only for types $Y,Z$.
* For $a=d$, $b=c$, $a\ne b$, cyclically shift the auxiliary path by one step. It starts in a row fibre and makes two returns to this name through distinct column names. This case is retained only for types $X,Z$.

For either case, fix a starting name at the indicated end. If either block is excluded its contribution is zero. Otherwise the two returning permutations on the common fibre are independent for fixed physical letters. Each is the identity if the two physical letters of that step pair agree. For different letters it sends each fixed point uniformly to the other $h-1$ points. For a relabelled common fibre this follows from conjugating a derangement by a permutation with uniform distinct pair images. For a relabelled pivot the two original letters are a uniform distinct pair. After fixing the first, the second gives every point except the start once by Latin uniqueness. The randomized axis that would cancel at the intermediate vertex was excluded by (2).

If both pairs of physical letters agree the contribution to $\mathbb E |X_0-1|Y_{\mathcal B}^2$ conditional on this name word is at most $h^{-2}h^3=h$. If exactly one agrees the auxiliary return vanishes. Otherwise each allowed starting name has expected fixed-point count at most $h/(h-1)\le2$. Since $0\le Y_{\mathcal B}\le h$ and $|X_0-1|\le h$, we still need control of their product. Use $Y_{\mathcal B}^2\le h Y_{\mathcal B}$ and $|X_0-1|\le X_0+1$. The product $X_0 Y_{\mathcal B}$ averages over a pair of starting names. For disjoint block sets the conditional expectation over the table factors, with the auxiliary factor at most two. The root factor averages to one over unrestricted physical words for each starting name. Nonnegativity permits using this upper bound after inserting the event that neither pair agrees. For interacting starts the fraction of pairs is at most $16/m$, by fixing one walk and two slots and using name injectivity in the other starting name. For each such pair the physical word average of the product is at most $h$ even deterministically, by the root mean. Including the separate $Y_{\mathcal B}$ term, the conditional cost of a single collapse is therefore
$$
                        O(h+h^2/m).
$$
Each collapse type has probability at most $1/k$ under $I$, by counting at most $m^2$ name words. Thus (1) makes this contribution negligible. Independence on four distinct cells suffices here.

## 4. Noncollapsed words

Fix $\lambda$ with $a\ne b$ and $a\ne d$, so all four cells in each walk are different, also if opposite letter names agree. Fix the physical letters for now. In either direction write $R_i$ for the return at starting name $i$ and use a deterministic index subset $J$ selecting the starts whose blocks are allowed. Each return has mean one over the random table by conditioning on any three blocks. Indeed the remaining $h$ paths each need one specified entry of probability $1/h$. If any block in a walk randomizes an endpoint, $\mathbb E_T R_i^2\le2$ by the agreement calculation of [eight blocks §2](eight-blocks.md), also for a single repeated physical word. Always $R_i\le h$.

Join two indices (including a loop at each index) if their walks share a block. Each has at most 16 neighbours, by the same slot argument. On any list of up to three indices, different connected components use disjoint blocks and are independent under twelve-wise independence. Put $D=m^{-1}\sum_{i\in J}R_i$ and $b_J=|J|/m$. Uniformly for the fixed physical word,
$$
       \mathbb E_T (D-b_J)^2=O(h/m),\qquad
       \mathbb E_T D^3\le b_J^3+O(h/m+h^2/m^2).                 \tag{4}
$$
For the variance disjoint terms cancel and each other product has expectation at most $h$. For the cube, isolated triples contribute at most $b_J^3$. For exactly one interacting pair there are $O(m^2)$ ordered choices with expectation at most $h$, since the singleton is independent. There are $O(m)$ connected triples with expectation at most $h^2$ by retaining the mean on one factor. These estimates include coincident indices. Since $|x-b|^3\le x^3-3b^2 x+2b^3$ for $x,b\ge0$, (4) also bounds $\mathbb E_T|D-b_J|^3$ by $O(h/m+h^2/m^2)$.

Apply (4) to the root and auxiliary lists separately. For the root $b_J=1$. Hölder gives $\mathbb E_T |X_0-1|Y_{\mathcal B}^2=o(1)$ without any independence between the root and auxiliary families. This proves (3) in the required directions.

**Eight-wise variant.** If $\mathcal B$ consists of endpoint-randomized blocks, the variance in (4) for $Y_{\mathcal B}$ is $O(1/m)$ by Cauchy and the second-moment bound of two. Use only the variance in (4) for the root. Writing $b_J$ for the auxiliary proportion gives
$$
 \mathbb E_T|X_0-1|Y_{\mathcal B}^2
  \le 2\mathbb E_T|X_0-1|+2h\,\mathbb E_T(Y_{\mathcal B}-b_J)^2
  = O(\sqrt{h/m}+h/m).
$$
Only eight blocks are used. Without the endpoint assumption the same estimate gives $O(\sqrt{h/m}+h^2/m)$, still sufficient if $h^2=o(m)$. More generally, if there are also pivot-randomized blocks, it suffices to have the absolute third-moment estimate on the **auxiliary list consisting entirely of those blocks** as well as a root absolute third moment when using Hölder. Equivalently for the proof one may require (4) for both directions restricted to the all-pivot lists, since walks with at least one endpoint-randomized block already have centred variance $O(1/m)$ and centred absolute third moment $O(h/m)$ under eight-wise independence. The lists are deterministic once the word of names is fixed. Sufficient for this additional input is independence on the unions of the cells of any three such all-pivot walks at one common name word, in either direction. No twelve-cell law is needed away from those sets.

## 5. Conclusion

In expectation the selected bounds in (3) tend to zero. Markov and the two choices of side give the crossed estimates simultaneously in each needed orientation. The absolute weighted vertex discrepancy follows from [eight blocks §2](eight-blocks.md) since $h=o(k)$ implies $h=o(m)$. The proof of [pinned returns §3](pinned-returns.md) uses the return tests only in obtaining these two estimates. Replacing the bound on each crossed residual there by at most $3\sqrt{\tau+o(1)}$ leaves the same conclusions by first taking small $\tau$. The reverse direction and the same-coverage comparison are unchanged. This establishes §1.

## 6. Finite checks

[Signed checker](check_split_returns.py) directly squares the two Gram matrices after deleting same-name entries. The fourteen signed comparisons with the restricted word sums passed. Five of seven tables gave different values on the two sides. The checker also tests the dropped mass and the resulting inequality, and verifies 2,968 distinct return probabilities in the two allowed derangement experiments. See [the sixth-trace extension](pinched-six.md) for removal at the next even length.
