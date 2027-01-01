# Finite rank and entry changes in the three shadows

[PROOF, provisional hand proof] We work over an arbitrary field, which may depend on the instance. The two-colour estimate uses only a one-pivot count, the elementary alternating identity of [quotient vectors §1](quotient-vectors.md) and a rank argument. The one-mark estimate uses the familiar rank bound for matrices with nonzero diagonal and no pair of nonzero reciprocal off-diagonal entries. We include all the arguments.

**Update, 2027-01-01.** [Real shadow inertia](real-shadow-inertia.md) improves the real matrix constants using the positive indices of two forms and gives finite sharp examples for the sign version.

## 1. Rank with a nonzero diagonal

Let $H$ be a square matrix of rank at most $r$ with nonzero diagonal. Form a simple graph on its indices by joining distinct indices if either of the two reciprocal entries is nonzero. Put $i\sim j$ for adjacency **or equality**. For any nonnegative weights $w_i$,
$$
               \sum_{i\sim j}w_iw_j\ge (\sum_i w_i)^2/r          \tag{1}
$$
where the sum is ordered. Indeed an independent set gives an invertible diagonal submatrix and has size at most $r$. Normalize the weights to sum to one. Minimize the left side with the fewest positive weights among minimizers. If two indices in the support are adjacent, shifting their combined mass between them gives an affine function, as the full contribution on those two indices is constant. One endpoint also minimizes, contrary to minimality of the support. Now apply Cauchy on the independent support. Use zero for an empty list.

## 2. A two-colour bound sharp in rank order

Let $T$ be an arbitrary partial Latin table of order $n$ with $h$ holes and a two-colouring $F$ of its occupied cells using $0,1$. Use any one pivot, writing the other two parts as rows and columns. Let $Q$ count ordered pairs of entries matched at the pivot, for which all four positions exist and have one common colour. Include repetitions. Suppose a matrix $U$ on rows and columns, with entries in a field, has rank at most $r$ and disagrees with $F$ in $e$ occupied positions. Values at holes cost nothing. Then
$$
       \boxed{\quad Q+2nh+ne\ \ge\
           \frac{(n^2-h-e)^2}{4n(2r+1)} .\quad}                  \tag{2}
$$
For a **full** table with exact Boolean rank $r$ this gives
$$
               Q\ge n^3/(8r+4),\qquad
          N_{\rm mono}\ge (n^3/(8r+4)-n^2)/4.                  \tag{3}
$$
A four-set supplies at most four ordered matched pairs at this pivot, giving the second inequality. One can instead use a sign matrix with colours $-1,1$ in characteristic different from two, replacing $2r+1$ by $2r$ if $r$ is its rank bound. These conclusions hold separately in every choice of pivot with the respective matrix rank.

To prove (2), a matching indexed by $s$ consists of positions $(x_i,y_i)$. Restrict it to entries of one colour on which $U$ is correct. Form the matrix $V_{ij}=U(x_i,y_j)$ and use
$$
                            H=V+V^\mathsf T-J ,
$$
where $J$ is the all-one matrix. Its diagonal is $\pm1$, including in characteristic two. Its rank is at most $2r+1$. When both cross positions exist and are correct, $H_{ij}\ne0$ exactly when the two crossed colours agree. In the sign version take $H=V+V^\mathsf T$. Apply (1) with unit weights and sum over the at most $2n$ matching-colour classes. The number of ordered indices with $H_{ij}\ne0$ is at least $(n^2-h-e)^2/(2n(2r+1))$ by Cauchy.

Write $B$ for the count of fully present alternating squares, where each diagonal has a single colour and the two colours are opposite. We need the bound
$$
                              B\le Q+2nh.                        \tag{4}
$$
On the board extend the two signs by zero at holes. For each existing matched pair denote the matched signs by $a,b$ and the crossed values by $c,d$. Consider the sum of $(a+b)(c+d)$ over all ordered pairs. For a full table it is nonnegative, and we bound the loss for a partial table. For example fix the first row $x$. To sum $ac$, the first column $y$ and second column $v$ give $a=f(x,y)$ and $c=f(x,v)$, but the second column must occur at the matched label $T(x,y)$. Thus this sum differs from the row-square sum $\sum_x(\sum_y f(x,y))^2$ by at most $nh$. The same loss applies to each of the other three terms, two using column-square sums instead. In particular the elementary argument here only needs the lower bound $-4nh$ on the total sum in a partial table. For each missing incidence of a column and a label at most $n$ rows are charged, proving the stated cost for $ac$. Terms on matched pairs with a missing cross have absolute value at most two and there are at most $2nh$ such ordered pairs. On complete squares the product is four on monochromatic squares, minus four on alternating squares, and zero otherwise. Consequently $4(Q-B)\ge-8nh$, proving (4).

Every hole or incorrect position in a cross costs at most $n$ ordered pairs per cross slot. Indeed that position and the matched label determine both matched positions if they exist. Thus the sum from (1) is at most $Q+B+2n(h+e)\le 2Q+4nh+2ne$, proving (2).

An equivalent consequence is a lower bound for the number of entries which must be changed to get rank at most $r$. For example, on full tables if $Q\le n^3/(32(2r+1))$, then $e\ge n^2/(32(2r+1))$, by using $(n^2-e)^2\ge n^4/4$ if $e\le n^2/2$. This works over every field separately and permits arbitrary new values at the changed positions. If there are no distinct monochromatic witnesses, then $Q=n^2$ on the full table and $r\ge(n-4)/8$ for an exact Boolean representation.

The order in (3) is sharp. In [three stars](three-stars.md) the binary rank of the Boolean colouring is at most $2m$ by its expression $x^Y_j+y^X_i$. Each of the two summands has one constant index in every base fibre, so each has rank at most $m$. In characteristic different from two its sign matrix has rank at most $m^2$ by the direct rectangle description, but the binary argument alone shows that the universal order $n^3/r$ cannot be improved. For the actual binary rank $r$ the lower bound and $Q=n^3/(4m)$ give $r=\Theta(m)$. No gap in terms of just the order $n$ follows from (2) when $r$ is allowed to be linear in $n$.

## 3. One arbitrary mark

Take any partial Latin table $E$ on three sets of order $n$, with $F$ its occupied row-column shadow in a given orientation. Write $Q_E$ for the ordered occupied-square count including repetitions. For a matrix $U$ over a field with rank at most $r\ge1$ put
$$
      d=|\{F=1,\ U\ne0\}|,\qquad
      e=|\{F=0,\ U\ne0\}|.
$$
There is **no** charge at occupied positions on which $U$ vanishes. Then
$$
                  \boxed{\quad Q_E+2ne\ge d^2/(nr^2).\quad}      \tag{5}
$$
In each matching keep the $d_s$ positions in the support of $U$. As above set $V_{ij}=U(x_i,y_j)$, now using
$$
                          H_{ij}=V_{ij}V_{ji}.
$$
By multiplying the rank-one summands of the two matrices entrywise its rank is at most $r^2$. Both crossed entries must be in the support for any nonzero test. Apply (1), sum over the matchings and charge errors at the two crosses as before. This gives (5) with the stronger right side $\sum_s d_s^2/r^2$. All counts are finite and allow irregular degrees.

Consequences include the following.

* If the support of $U$ lies within $F$ and covers at least $\delta n^2$ positions, then $Q_E\ge\delta^2 n^3/r^2$. When no distinct witnesses exist, apply the diagonal-submatrix bound directly in each matching to get $d_s\le r^2$, hence $r\ge\sqrt{\delta n}$. The latter also follows by restricting $E$ to the certified positions before using (5).
* Even with $e>0$, any matrix that is nonzero at $\delta n^2$ occupied positions must be nonzero at at least $\delta^2 n^2/(2r^2)-Q_E/(2n)$ holes. For density bounded below and $Q_E=O(n^2)$ this is $\Omega_\delta(n^2/r^2)$ for $r=o(\sqrt n)$.
* The same conclusion applies if the nonzero pattern inside $E$ is described by a polynomial in $k$ separate rank-one functions of row and column, with $R$ monomials. Each monomial is itself a product of two functions, so one can take $r\le R$. In particular such a support covering a fixed positive fraction of the board with $R=n^{o(1)}$ and $e=0$ forces $n^{3-o(1)}$ distinct four-sets, using $Q_E\le|E|+4N$. The polynomial and field may depend on the order.

For a linear triple system on a **single** set of $n$ vertices, let $F$ be the symmetric zero-diagonal pair shadow and use ordered positions in (5). At a pivot $s$ take both orientations of each incident triple as a matching. Two reversed readings of one triple have both crosses on the diagonal, so they cannot make a genuine occupied square. For distinct incident triples, the other four vertices are distinct, and the two occupied crosses give two further distinct triples spanning at most two new points. A fixed four-set can occur at most 24 times, by choosing the unordered starting pair, its order, and which of the two equivalent readings realizes the prescribed cross pairing. The other two edges cannot realize two different cross pairings because each can meet either starting edge at most once. Thus (5) holds with $Q_E$ replaced by $6|E|+24N$, where $|E|$ now counts unordered triples. The same charge of $2ne$ includes diagonal errors.

## 4. Local certificates

For the one-mark comparison one can choose an arbitrary partition of the occupied positions into lists, each within a single matching. Let $d_u$ be the size of list $u$. Supply two matrices $V_u,W_u$ in the indexing of that list, of respective ranks at most $r_u,s_u$, both nonzero everywhere on its diagonal. The matrices may use different fields on different lists, but the two in one list use the same field. Let $b_u$ count ordered nonzero entries of the two matrices, with multiplicity, at which the actual corresponding row-column pair is missing. Then
$$
             Q_E+2\sum_u b_u\ \ge\
                            \sum_u d_u^2/(r_us_u).                \tag{6}
$$
Indeed use $H_{ij}=V_{u,ij}W_{u,ji}$ in (1). For each unordered edge, one direction suffices. Unless both actual crosses occur, at least one of the tested nonzero entries must be erroneous, and costs two ordered pairs. The lists may instead overlap if each ordered matched pair, including a repetition, occurs with total weight at most one. Give the corresponding weights to both sums in (6). In particular one may discard arbitrarily many unused positions. If the two matrices coincide, the symmetric proof charges each erroneous matrix position at most twice, counting the matrix just once.

For instance, partition the row-column board into disjoint rectangles $R_t$ and let $d_t$ be the number of occupied positions certified inside $R_t$ by the support of a rank-$r_t$ matrix with no false positives there. Let $m_t$ be the number of distinct labels on the certified positions there, omitting empty rectangles. Restrict by label inside each rectangle and sum (6). This gives
$$
              Q_E\ge \sum_t \frac{d_t^2}{m_t r_t^2}
                       \ge\frac{(\sum_t d_t)^2}{\sum_t m_t r_t^2}.
                                                                    \tag{7}
$$
No global partition of the labels or global rank representation is assumed. The first inequality still holds after adding $2\sum_t m_t e_t$ on the left for $e_t$ false positives in the individual rectangles. At most one ordered pair uses a given error as a specified cross for each fixed label. In the zero-witness case with no false positives, $\sum_t d_t\le\sum_t m_t r_t^2$. Thus a dense family of certified positions even on an irregular partition forces a witness once this last rank budget is $o(n^2)$. These statements give sufficient conditions and do not provide low-rank supports in arbitrary partial Latin tables.

## 5. Checks and the exact binary rank

For completeness the Boolean colouring of three stars actually has binary rank $2m$ in each orientation. In its $XY$ reading, each row over $i$ is the sum of a function constant within each column fibre and the function $y\mapsto y^X_i$. All $m$ functions of the second kind occur by setting the first list at the row to zero. Differences at a fixed row index give the entire $m$-dimensional first space. A combination of the second kind constant on each fibre vanishes identically since the list at a column in even one fibre is arbitrary. This proves the claimed rank by direct sum.

[DATA] [Checker](code/check_codex_shadow_rigidity.py) used 780 random incomplete boards in fields of orders $2,3,5$ with three successive entry tests each. The two-matrix comparison (6) was checked on 6238 nonempty lists. It also checked all 512 binary colourings of the ternary additive table, all 128 subfamilies of the Fano system in the single-set bound and all three orientations of the original lift at orders 4 and 64. The binary ranks in those orders were 2 and 4 and the total ordered monochromatic counts at each pivot were 16 and 32768.
