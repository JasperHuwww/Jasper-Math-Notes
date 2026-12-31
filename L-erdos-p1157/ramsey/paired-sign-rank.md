# A single sign flip for occupied crossing rank

[PROOF, provisional hand proof.] Use the actual occupied crossing graph of the BES session's [crossing rank removal §§1–3](../crossing-rank-removal.md). For any set of pivot vertices, let $A_s$ denote the symmetric partial permutation on the actual triples that exchanges the two occupied crosses, omitting fixed points. Let $G$ have one edge for each such transposition, ignoring repetitions. Write $\tau^*$ for its minimum fractional vertex cover, $\tau$ for its ordinary cover number and $\Delta$ for the least number of deletions killing all designated four-sets. Then $\Delta\le\tau$ by the actual correspondence in that note. The results here upper bound $\tau$. The reverse comparison with $\Delta$ can fail.

## 1. Coupled signs

For independent uniform signs let $B_\epsilon=\sum_s\epsilon_s A_s$. Put $h_t=\mathbb E_\epsilon\#\{i:|\lambda_i(B_\epsilon)|>t\}$ for $0\le t<1$, with eigenvalues counted with multiplicity. Then
$$
      \boxed{\quad (1-t)\tau^*\le h_t,\qquad
                   \Delta\le\tau\le\frac{2h_t}{1-t}.\quad}          \tag{1}
$$
In particular $\tau\le 2\bar r$ for the mean signed rank $\bar r=h_0$. Taking both endpoints of **any maximal matching** gives a cover of size at most $2h_t/(1-t)$, by the first inequality and disjointness. It is not necessary to compute any of the eigenvectors for this list.

Let $U_\epsilon$ be the orthogonal spectral projection on the eigenvalues of absolute value greater than $t$ and $V_\epsilon=I-U_\epsilon$. Flip sign $s$ only, obtaining $\epsilon'$. Then
$$
   \|V_{\epsilon'} A_s V_\epsilon\|
     =\tfrac12\|V_{\epsilon'}(B_\epsilon-B_{\epsilon'})V_\epsilon\|
     \le t .
$$
For an edge $ij$ supplied by $s$ set $a=\|U_\epsilon e_i\|^2$, $b=\|U_{\epsilon'}e_j\|^2$. At zero this immediately gives $\sqrt{1-b}\le\sqrt a$ since $A_s e_i=e_j$.

In general decompose $V_\epsilon e_i=(1-a)e_i+u$, $V_{\epsilon'}e_j=(1-b)e_j+v$, where $u,v$ are perpendicular to the indicated unit vectors and have lengths $\sqrt{a(1-a)},\sqrt{b(1-b)}$. Since also $A_s^*e_j=e_i$ and $\|A_s\|\le1$,
$$
 (1-a)(1-b)-\sqrt{a(1-a)b(1-b)}
 \le \langle V_{\epsilon'}e_j,A_s V_\epsilon e_i\rangle
 \le t\sqrt{(1-a)(1-b)}.
$$
Unless $a=1$ or $b=1$, divide by the final square root. Multiplication by $\sqrt{(1-a)(1-b)}+\sqrt{ab}\le1$ yields $1-a-b\le t$. The exceptional cases are immediate. The two sign vectors have identical marginal law. Thus $i\mapsto\mathbb E\|U_\epsilon e_i\|^2/(1-t)$ is a fractional cover, and thresholding at $1/2$ proves (1).

This argument only needs that each edge can be tested by a coupling with the same marginal at each end and a compressed difference of the stated norm. For example, with two distinct equiprobable real weights at each pivot replace $t$ in the loss factor by $2t$ divided by the minimum weight separation. The rank conclusion is unchanged. For the zero threshold the deterministic leverage argument in the other note instead uses a maximum-rank perturbation.

## 2. Sharpness for taking both endpoints

Use $2m$ rows and columns indexed by $m$ pairs. Write $s$ on the main diagonal and $t$ on the partner positions, and use one new private symbol per other cell. This is a partial Latin table after padding the smaller parts with isolates. Test **all** three orientations. No transposition at a row or column can involve a private symbol, since each of its two matched symbols must occur again. Only $s,t$ can act at the symbol pivot. The four triples in each diagonal block form a $K_4$ component from the intercalate, with both complementary crosses for each of the three orientations.

Between two different blocks the two transpositions on a cell $(x,y)$ take it to $(y,x)$ and $(y',x')$, where the primes denote partners. They are distinct commuting involutions generating four-cycles, alternating $s,t$. Each signed cycle has rank two for **every** signing, as its bipartite block is
$$
            \begin{pmatrix}\epsilon_s&\epsilon_t\\
                            \epsilon_t&\epsilon_s\end{pmatrix}.
$$
Thus $\bar r=2m(m-1)+O(m)$, and the graph has a perfect matching covering $4m^2$ vertices. This proves sharpness of the factor two for the size of the list obtained by taking both endpoints of an arbitrary maximal matching. It is a sparse family and gives no sharpness for the factor two on $\tau$ itself.

## 3. A gap between the integral cover and mean rank

Consider the order-eight addition table over $\mathbb F_2^3$, with just the seven nonzero symbol pivots tested. Equivalently give the zero entries distinct private symbols and test the symbol orientation. On cells $(x,x+d)$ the move at $s$ is $x\mapsto x+d+s$ unless $d=s$, when it is deleted. For $d=0$ this gives $K_8$. For each of the seven other values we obtain $K_8$ minus a perfect matching. Therefore $\tau=7+7\cdot6=49$.

Every character diagonalizes the signed translation sum on each block. Its eigenvalue has the law of a sum of seven independent signs at $d=0$, or six otherwise. Consequently
$$
                  \bar r=8+7\cdot 8(1-20/64)=93/2<49.
$$
Thus the factor on the mean rank cannot be one even for one prescribed orientation. This is a cover example. It does not show $\Delta>\bar r$.

[Local enumeration](check_paired_sign_rank.py) constructs the actual transpositions for both tests. No witness in a different host is inferred from a spectral projection.

For $1\le m\le10$ the checker found 330 alternating four-cycles and tested all four two-sign choices on each. In §3 it found 16 signings of rank 36 and 112 of rank 48, and checked the cover number by componentwise enumeration.
