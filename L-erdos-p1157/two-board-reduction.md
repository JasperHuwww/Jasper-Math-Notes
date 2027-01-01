# Two fixed boards in a complete one-board lift

[PROOF, provisional hand proof] Use [one-board quartets (7)](one-board-quartets.md). A full quotient forces a second ordinary board. We give an approximate version under a return hypothesis, and full examples with a genuinely different third board. The later [majority argument](majority-board.md) removes the return hypothesis.

## 1. Hypotheses and conclusion

Let the quotient have order $m$. Use vertices $(i,r,u),(j,s,v),(k,p,q)$ with the last two coordinates signs, and the three answers
$$
       f=rs A_{ij},\qquad g=up B_{ik}(r,q),\qquad
       h=vq C_{jk}(s,p).                                          \tag{1}
$$
Partition the symbols into $R,D$ so $B$ is independent of $q$ on $R$ and $C$ independent of $p$ on $D$. Either choice is allowed when both are possible. Assume on a full Latin quotient for one colour $\sigma$ that all eight lifts of each entry have the three answers $\sigma$, with every same-pivot comparison from different quotient entries having opposite cross answers. The test only uses the two crossed **signs**. In the applications it follows from the actual sign law.

Then by relabelling within quartets, keeping $r,s$ unchanged, we can make either $B$ or $C$ independent of both arguments everywhere. Hence at least two ordinary odd boards occur on the quotient and every relative cycle of two distinct symbol lists has even length. The two fixed physical matrices have fourth moments four in the normalization of [three Gram matrices](three-gram.md).

## 2. Compare a rigid symbol with any other

Take $k\in R$, $l\ne k$ arbitrary. For fixed $j$ write $(i,j,k),(i',j,l)$ for the matched quotient entries. At the physical $Y$ pivot choose $s,v$. The row signs satisfy
$$
          r=\sigma s A_{ij},\qquad r'=e_i r,\qquad
          e_i=A_{ij}A_{i'j}.
$$
When $l\in D$, its bit $q_l=\sigma v C_{jl}(s)$ is freely prescribable as $v$ varies, even at fixed $s$. When $l\in R$ that bit does not affect the test. Expand the two matched and two crossed $g$ answers. Each factor $u$ or $p$ occurs twice. Thus for either sign $t$ the functions
$$
                V_i(r)=B_{ik}(r) B_{il}(r,t)
$$
satisfy $V_i(r)=-V_{i'}(e_i r)$ for both $r$. The map $i\mapsto i'$ is the relative permutation of the symbol lists, using their common $Y$ coordinate.

For any cycle of length $a$ the product of the $e_i$ on it is $(-1)^{a-1}$ by [odd matching cycles §1](odd-matching-cycles.md) on $A$. Here $A$ is odd for all lists by the comparison at $Z$. Iteration gives
$$
             V_i(r)=(-1)^a V_i((-1)^{a-1}r).
$$
Hence $a$ is even and $V_i$ is constant in $r$. In particular, if $R$ is nonempty, fixing one $k$ in it and replacing $u$ by $u B_{ik}(r)$ removes every $r$ dependence in $B$. The same argument with the roles interchanged shows that if $D$ is nonempty, a change of $v$ depending on $j,s$ removes all $s$ dependence in $C$. The two changes are compatible. With either class empty this already gives the conclusion.

## 3. A majority of rigid symbols suffices

Suppose $|R|\ge m/2$. After §2 write $B_{il}(q)$ on $D$ and take $B$ constant in the arguments on $R$. For each $l\in D$ define $b_i=B_{il}(+)B_{il}(-)$. The same equations of §2 at both $t$ give $b_i=b_{i'}$ on the relative permutation with every $k\in R$. For fixed $i'$ these are $|R|$ distinct other rows by the Latin property. Thus a nonempty level set has at least $|R|+1$ elements, so $b_i$ is constant. Absorb the common dependence on $q$ in $p$ on this symbol. This does not affect $C$ since $l\in D$. This makes $B$ an ordinary board everywhere. For $|D|\ge m/2$ reverse the argument. Each fixed board is odd by multiplying the four physical answers. Orthogonality follows by summing the opposite row products as in [quartet equality §4](quartet-equality.md). Its physical matrix has $m$ singular values $4\sqrt m$ and the others zero, giving the asserted moment.

## 4. Incomplete systems with short returns

Use the conclusion of one-board quartets §8, with $m\to\infty$. Assume that for one colour, after averaging over distinct symbol-list pairs and a uniform row, the fraction outside closed cycles of length at most $L$ tends to zero as $L\to\infty$ after the order limit. Length here counts moves between rows. Then
$$
                       \max(\mathcal E_g,\mathcal E_h)\to4.        \tag{2}
$$
It suffices to assume this tightness on the pairs with first symbol in the majority class. Pass to subsequences with fixed majority, say $R$.

For fixed $L$ the derivation of the $V$ equations works except for $o(m^3)$ choices of $k,l,i$. Missing matched cells cost this much. The two crossed $XZ$ rectangles with a failed law cost this much too, since fixing a crossed row and symbol leaves at most $m$ choices of the other symbol. The signed cycle product on a closed component is exact from the erased identity of one-board quartets §8. Indeed on a closed cycle restrict the averaged board to its rows and columns. The two signed matchings obey the two real transpose identities of odd matching cycles §1 there, with diagonal readings of modulus one. Only the real transpose identities and the unit matched entries are used in excluding eigenvalue $-1$. Each bad move affects at most $L$ starts on the bounded cycles. Send $L$ to infinity. Thus the dependence on $r$ can be removed outside $o(m^2)$ places by choosing one typical reference $k\in R$ and using §2. For $l\in D$ the two-$t$ argument now gives $b_i=b_{i'}$ except at $o(m^3)$ choices over $k,l,i'$.

Here the borderline $|R|/m\to1/2$ needs care. If $|R|\ge(1/2+\epsilon)m$ for fixed $\epsilon>0$, any minority level loses at least $\epsilon m$ per vertex and §3 applies up to $o(m^2)$ places. A full-size equality of the two levels cannot be excluded from a degree estimate with $o(m)$ errors alone. The following extra argument is needed at the borderline.

Let $M(i,j)$ be $+1$ on entries whose symbol belongs to $R$ and $-1$ elsewhere. Ignore $o(m)$ letters $l\in D$ with too many exceptions in the two-$t$ argument or too many missing positions in their own list. For each remaining $l$ write $b^l$ for its sign vector. Either it is constant up to $o(m)$ changes, or both levels have size $(1/2+o(1))m$ by the degree argument applied to that letter. All errors can be taken uniform by using a slowly vanishing threshold for the discarded symbols. In the latter case set $c^l_j=b^l_{i'}$ on the entries $(i',j,l)$ and extend arbitrarily. On all but $o(m^2)$ positions of $R$ we have $b^l_i c^l_j=1$. The row balance of $b^l$ and $|R|=(1/2+o(1))m$ imply that
$$
                   M(i,j)=b^l_i c^l_j
$$
outside $o(m^2)$ places. All such outer products are close to one another, so the two factors are individually close up to simultaneous negation, by taking the product of their two normalized inner products. Fix one of the outer products. On **each** list $l$ of the latter kind it is positive outside $o(m)$ entries, by injectivity of both projections of that list. But $M$ is negative there. The latter kind therefore contains only $o(m)$ symbols.

Thus we may remove the $q$ dependence except on $o(m^2)$ places, changing $p$ within each relevant quartet. We have $g$ within $o(n)$ in Frobenius norm of $up$ times an $m$ by $m$ board, with zero padding if necessary. Its projection onto an $m$-dimensional space has squared mass $(1-o(1))n^2$. Cauchy yields $\mathcal E_g\ge4-o(1)$, proving (2) by [three Gram matrices §9](three-gram.md). This uses a return assumption, which is not established for arbitrary partial quotients.

## 5. The third board can have twice the rank

Here are full finite examples. Let $m=2,4,8$, let the base be $i+j=k$ on a binary vector space, and take an ordinary odd board $A$ for these lists. Explicit choices are the row bit masks $(1,0),(3,6,5,0),(51,90,15,105,60,102,85,0)$ respectively, with column zero at the low bit, bit one meaning negative. Use the same board $D$ on $i,k$ since the lists at $j$ are also translations. Put $C_{jk}=A_{j+k,j}$. This is odd on lists at $i$, since an intercalate on those lists gives the same four positions on $A$ as an intercalate on lists at $k$. For any nonzero binary linear form $\ell$ take
$$
       f=rs A_{ij},\quad h=vq C_{jk},\quad
       g=up D_{ik}\, r^{\ell(k)} q^{\ell(i)} .                    \tag{3}
$$
Keep both signs over the same base by taking exactly the eight lifts of each sign per base entry. This is a full Latin table by (1).

At a fixed physical $y$ compare two lifts of sign $\sigma$ from distinct cells $i,j,k$ and $i',j,k'$. In the product of the four $g$ signs the extra factor beyond the $D$ product is
$$
                 (rr'qq')^{\ell(i+i')}=1,
$$
since $rr'=A_{ij}A_{i'j}=C_{jk}C_{jk'}=qq'$. Thus the crosses are opposite. The other directions use $A,C$ directly. Within a single cell, fixing $y$ gives two same-colour lifts with both $u,p$ negated, fixing $x$ gives both $v,q$ negated, and fixing $z$ gives both $r,s$ negated. Both crosses therefore have sign $-\sigma$ in each case. This proves absence of monochromatic four-sets using at most seven letters by [real shadow inertia §7](real-shadow-inertia.md).

The $g$ rows with $u=+1$ are mutually orthogonal. Rows with different $\ell(i)$ are orthogonal by averaging in $q$, and the two rows at the same $i$ by averaging $(-1)^{\ell(k)}$. For different $i,i'$ with equal $\ell$-value pair $k$ with $k+i+i'$. Their products in $D$ are opposite while the twist is unchanged. The $u=-1$ rows are negatives of the corresponding rows. Thus the ranks at $n=4m$ are $(n/4,n/2,n/4)$, the fourth moments $(4,2,4)$. No relabelling can make all three ordinary quartet boards. This shows a finite obstruction to strengthening §1 to three boards. It does not construct an unbounded sequence.
