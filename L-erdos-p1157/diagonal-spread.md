# A diagonal test with no Latin auxiliary tables

[PROOF, provisional hand proof, 2026-12-29] This continues [crossed partitions §5](crossed-partitions.md). A single output with high entropy suffices. Its identity can depend on fixed parameters. The argument does not assume a key, a degree bound, or a Latin restriction on any of the five auxiliary functions.

## 1. Statement

Let $E$ be a partial Latin table and let $\nu_E=\mathcal N_E/n^5$ be its ordinary octahedron density, with all repetitions. Consider random variables on sets of size at most $n$, supported on
$$
     X=F(A,B)=G(C,D),\quad Y=H(A,C)=I(B,D),\quad Z=J(A,D),
                  \qquad (X,Y,Z)\in E .                         \tag{1}
$$
All five functions can be arbitrary partial functions. Write $\mathsf H$ for Shannon entropy in natural units, $l=\log n$,
$$
  h=\max_{V\in\{X,Y,Z\}}\mathsf H(V),\qquad
  \Delta=3l-\min_{T\in\binom{\{A,B,C,D\}}3}\mathsf H(T).
$$
Here $T$ runs over triples of positions, and all entropies use the same law, which may have arbitrary weights. Then
$$
           \boxed{\quad \nu_E\ \ge\ \exp[-16(l-h)-64\Delta].\quad} \tag{2}
$$
If the maximum is attained by $X$ or $Y$, replace 64 by 32.

For instance, on a list of $p n^3$ records with every triple a key, if just **one** of the three outputs occurs at most $M n^2$ times per value, then
$$
                    p^{80}\le M^{16}\nu_E.                       \tag{3}
$$
Use the uniform law, $h\ge l+\log(p/M)$ and $\Delta=\log(1/p)$. With triple loads at most $K$ the right side acquires a factor $K^{64}$. Positive density with small $\nu_E$ is possible if all three outputs concentrate. One can take a single actual cell as the three constant outputs and use $D=A+B+C$ in a cyclic group.

## 2. A weighted rectangle estimate

For the random quadruple $Q=(A,D,X,Y)$, consider the graph of its support from $(a,x)$ to $(d,y)$. For every $(a,d)$ in use put $z=J(a,d)$ and
$$
       w(a,d)=\min\{\Pr(D=d\mid A=a,Z=z),\Pr(A=a\mid D=d,Z=z)\}.
$$
Set all other weights to zero. In each row and each column of $J$, for each fixed entry, the sum of weights is at most one. Give the graph edge of value $q=(a,d,x,y)$ weight $\sqrt{w(a,d)}$. Let $W$ be the sum over distinct edges.

Colour each edge by one witnessing $b$. There are at most $n$ vertices of each side in any colour, since $x=F(a,b)$ and $y=I(b,d)$. Two Cauchy applications within each colour give a weighted ordered four-cycle count at least $W_b^4/n^4$, where $W_b$ is the weight of the colour. Sum over colours to obtain $W^4/n^7$ as a lower bound for all cycles.

For the upper bound each ordered cycle gives one rectangle in $E$ and one in $J$ with the same ordered entries $\lambda$. Its weight is the square root of the product of the four $J$ weights. For a fixed $J$ word $\lambda$, let $m(\lambda)$ sum these square roots over all its rectangles. Then
$$
                         \sum_\lambda m(\lambda)^2\le n^5.       \tag{4}
$$
Indeed, expand the square. For rectangles of the same word with weight products $u,v$, bound $\sqrt{uv}$ by $(u+v)/2$. There are at most $n^4$ choices of the rectangle treated without weight. With the word fixed, sum the other rectangle's product by first choosing its first row in at most $n$ ways. Both column choices have weight sum at most one in that row. The second row choice has weight sum at most one at the first column and the final factor is at most one. This includes repeated rows, columns and entries. Cauchy against the ordinary rectangle counts of $E$ now gives
$$
              W^4/n^7\le n^5\sqrt{\nu_E},\qquad
              \nu_E\ge(W/n^3)^8.                               \tag{5}
$$
The graph count needs only the relations $X=F(A,B),Y=I(B,D),Z=J(A,D)$ and the target table. The other descriptions are used for entropy below.

By Jensen applied to the ratio of an edge weight to its positive probability under $Q$,
$$
 \log W\ge\mathsf H(Q)+\tfrac12\mathbb E\log w(A,D)
 \ge \mathsf H(Q)-\tfrac12(\mathsf H(D\mid A,Z)+\mathsf H(A\mid D,Z)).
                                                                    \tag{6}
$$
The second step uses that the minimum of two probabilities dominates their product.

## 3. Entropy estimates

Each mutual information between disjoint subtuples of a triple, also conditionally on the remaining position, is at most $\Delta$. For example
$\mathsf I(B;C\mid A)=\mathsf H(B\mid A)+\mathsf H(C\mid A)-\mathsf H(B,C\mid A)\le\Delta$.
At $A$ this gives
$$
   \mathsf I(X;A),\ \mathsf I(Y;A),\ \mathsf I(X;Y\mid A)\le\Delta.
$$
For the first two use the descriptions on $(C,D)$ and $(B,D)$. For the last use the functions of $B,C$ respectively at fixed $A$. The same bounds hold at $D$ by exchanging the two descriptions of both outputs. At $A$ we also have
$$
 \mathsf I(Z;A)\le\mathsf I(X,Y;A)
   =\mathsf I(X;A)+\mathsf I(Y;A)+\mathsf I(X;Y\mid A)-\mathsf I(X;Y)
   \le3\Delta.
$$
If $h=\mathsf H(X)$, then $\mathsf H(Z\mid A)\ge\mathsf H(X\mid A,Y)\ge h-2\Delta$ by the Latin property. The same holds for $Y$. Thus in every case
$$
          \mathsf H(Z\mid A),\mathsf H(Z\mid D)\ge h-3\Delta.
$$
Both costs in parentheses in (6) are at most $l-h+3\Delta$, by determinism of $J$.

When $h=\mathsf H(X)$ we get
$$
 \mathsf H(Q)\ge\mathsf H(A,D,X)
 \ge\mathsf H(A,B,D)-\mathsf H(B\mid A,X)
 \ge 2l+h-2\Delta ,
$$
since $\mathsf H(B\mid A,X)=\mathsf H(B\mid A)-\mathsf H(X\mid A)$. For $Y$ use $C$ in place of $B$. If $h=\mathsf H(Z)$, then
$\mathsf H(X\mid A)\ge\mathsf H(Z\mid A,Y)\ge h-4\Delta$, since $\mathsf I(Z;Y\mid A)\le\mathsf I(D;C\mid A)$. The same calculation gives $\mathsf H(Q)\ge2l+h-5\Delta$.

Substitution into (5)–(6) gives (2). In the first two cases both costs are at most $l-h+2\Delta$ and the stronger exponent follows.

## 4. What is forced in the lift

Fix all positions except four in [crossed partitions §§5–6](crossed-partitions.md). Work in the old family with $k$ out of $k+1$ terminals as keys. Suppose face agreements at one old cell give (1). For each output separately, in each fibre mark the assignments using values of load at most $M n^2$ there. Applying (3) to the marked list costs at most $(M^{16}\nu_E)^{1/80} n^3$ assignments per fibre. This remains true for any prior restriction and with arbitrary dependence of the maps on the frozen positions. If $\nu_E=o(1)$ choose $M\to\infty$ slowly. Outside $o(n^k)$ assignments all three outputs are on lists of size at most $n/M$ each, determined by the frozen positions. For transitive agreements apply this conclusion on the positive subfamily given by thinning in crossed partitions §6. No thinning is needed for five direct agreements.

In particular the proposed repeated diagonal is impossible at positive density whenever one of its values together with the frozen positions and two more vertices determines the entire old assignment. Indeed its load per frozen fibre is then at most $n^2$. The same holds with a bounded number of assignments per such specification. For $k=3$ this excludes any such four-face identification over any old cell of a genuine triangle. Fixing a cell coordinate leaves at most $n^2$ triangles since fixing that cell leaves only one free input. This also applies when the terminal values are obtained by arbitrary functions of the old assignments, provided the key property holds. It does not exclude accidental identifications which only arise after the faces have been lifted.

## 5. Finite accounting

[Exact tests](code/check_codex_diagonal_spread.py) use 109 probability laws on 7,639 support records, including 22 laws with nonunique triple keys, 18 with repeated entries in a row of $J$, and 28 where $Z$ alone has largest entropy. The program expands the weighted rectangle upper estimate by arithmetic means and checks the lower certificate in (6) against (5). For integer weights of sum $N$, it keeps $\exp(N\mathsf H)$ as a rational number, so there is no logarithm rounding. The examples include projections of binary addition onto arbitrary subsets of coordinates, down to constant output. They test finite estimates only.
