# Zero witnesses and a border rank defect without an invertible slice

[PROOF, provisional hand proof] This argument uses absence at the input and output orientations. The rank estimate is smaller than the linear gap in [commutator cover §5](latin-commutator-cover.md) but does not require an invertible member of the slice span. The proof uses no inverse theorem or asymptotic removal input.

## 1. Statement

Use the notation of [commutator cover](latin-commutator-cover.md). Assume $E$ has no four distinct triples on at most seven points. Put nonzero complex entries on all its triples and zeros off it. Suppose the tensor has border rank at most $n+k$, where $0\le k<n$ is an integer. Then there are an input $v$ and an output $y$ such that
$$
 \boxed{\quad
   \#\{u:y\in N_u,\ |S_v\setminus S_u|> k^2\}\ \le k^2 .
      \quad}                                                       \tag{1}
$$
In fact the set of such pairs has size at least $n$ and the transposed version of (1) holds simultaneously at those pairs. The pair $(v,y)$ need not itself be occupied. The stronger proof below obtains a common space of matrices supported on such pairs.

In particular let the minimum input degree be at least $\alpha n$, the minimum output degree at least $\beta n$, and the spread of input degrees at most $\alpha^2 n/16$. For $n\ge 8/(\alpha^2\beta)$ every nonzero weighting obeys
$$
 \boxed{\quad
     \underline{\operatorname{R}}(T)>
       n+\sqrt{n\min(\alpha^2/16,\beta/2)} .
       \quad}                                                      \tag{2}
$$
The rank here allows arbitrarily ill-conditioned limiting decompositions.

## 2. Restricting the label combinations

For a coefficient vector $s\in\mathbb C^Z$ write $M(s)=\sum s_zM_z$, a map from $X$ to $Y$ in coordinate spaces. Under the border rank hypothesis there are a subspace $L\le\mathbb C^Z$ of codimension $k$ and a space $\mathcal K$ of matrices from $Y$ to $X$ of dimension $n$ such that
$$
            M(s) K M(t)=M(t) K M(s)
                  \qquad(s,t\in L,\ K\in\mathcal K).               \tag{3}
$$
Indeed approximate the tensor by sums of $n+k$ simple tensors, padding with zero terms when necessary. In each approximation perturb the first $n$ left and right vectors so that the two lists are bases, with the perturbation of the resulting tensor tending to zero. This uses density of invertible matrices separately at each finite stage, without any bound on the other factors. Take an $(n-k)$-space of coefficients killing the last $k$ terms. On this space the matrices have the form $U D(s) V$ for two fixed invertible matrices at this stage and diagonal $D(s)$. They satisfy (3) for the $n$-space of matrices $V^{-1} D U^{-1}$ as $D$ ranges over the diagonals. Pass to a subsequence of both subspaces using compactness of the orthogonal projections of fixed rank. Approximate each vector and matrix in the limits by its projection at the finite stages and pass to (3) by continuity. In particular no inverse has to converge. This proves the statement with complex Euclidean border rank. Equivalently for algebraic border rank use the closed incidence defined by (3) over the two projective Grassmannians and the closedness of their projection to tensor space. Only the Euclidean argument is needed here.

## 3. Two matrix tests for a missing cross

If a square submatrix of $H$ has nonzero diagonal and no opposite pair of nonzero off-diagonal entries, its order is at most $(\operatorname{rank} H)^2$. Indeed its entrywise product with its transpose is an invertible diagonal matrix, and the rank of an entrywise product is at most the product of the ranks by expanding rank-one summands.

Fix $u\in X$, $K\in\mathcal K$, $t\in L$ and let $w=K M(t)e_u$. If $s\in L$ is supported outside $S_u$, then $M(s)w=0$ by (3). Thus the matrix with columns
$$
                         M_z w\qquad (z\notin S_u)
$$
has rank at most $k$, since the kernel on this coordinate space has codimension at most $k$. For any $v$ with $w_v\ne0$, restrict to the symbols $z\in S_v\setminus S_u$ and their corresponding outputs at $v$. Diagonal entries are nonzero by Latin uniqueness. Opposite off-diagonal entries both nonzero would give the two crossed incidences between those outputs and symbols, in addition to the two actual edges at $v$. This is a witness with input pivot $v$. The matrix test gives
$$
          (K M(t)e_u)_v\ne0\quad\Longrightarrow\quad
                                  |S_v\setminus S_u|\le k^2 .     \tag{4}
$$
There was no assumption that $w$ has sparse support.

Now fix any $(v,y)$ with $K_{vy}\ne0$ and let $D=\{u:|S_v\setminus S_u|>k^2\}$. By (4) the matrix
$$
                   H_{u,z}=(K M_z)_{v,u}\qquad (u\in D,\ z\in Z)
$$
annihilates $L$, so again has rank at most $k$. Take all $u\in D$ incident to $y$ and match them to their symbols at $y$. This time each diagonal entry is the nonzero product of $K_{vy}$ and the corresponding weight. Two opposite nonzero entries give a witness at output pivot $y$. The matrix test proves (1).

Transposing (3) gives the same assertion with inputs and outputs interchanged at each such pair. The union of supports of an $n$-dimensional matrix space contains at least $n$ positions. This proves the stronger claim in §1.

## 4. Nearly regular inputs

Suppose $k^2\le n\min(\alpha^2/16,\beta/2)$. At a pair supplied by (1), at least $\beta n/2$ distinct inputs $u$ incident to $y$ have $|S_v\setminus S_u|\le\alpha^2 n/16$. By the degree spread, each has $|S_v\triangle S_u|\le3\alpha^2 n/16$. For the resulting set of $b\ge\beta n/2$ rows, any two distinct symbol sets (and also two equal ones at different rows) differ in at most $3\alpha^2 n/8$ positions. In the absence of a witness with output pivot, two rows have at most this many common outputs, by the injective charge in [commutator cover §4](latin-commutator-cover.md). But the ordered distinct-pair sum of common outputs is at least $\alpha^2 b^2 n-bn$ by Cauchy, and $b\ge4/\alpha^2$. This contradicts the preceding bound. Taking the integer part of the square root gives (2).

The stronger absence hypothesis in §1 can therefore be weakened to these two pivots. Permuting parts permits choosing either of the other pairs of orientations. The unresolved step for a general application is a useful **upper** bound on the border rank of an appropriate table or mark. This note gives a necessary lower bound for avoidance.

## 5. A sharper complex matrix bound

In (1) and (4) both occurrences of $k^2$ may be replaced by $l(k)=k(k+1)/2$. For a matrix of rank at most $k$ write $H_{ij}=a_i^* b_j$ with vectors in $\mathbb C^k$. For the swap $\tau$ on $\mathbb C^k\otimes\mathbb C^k$ the Gram matrix of $a_i\otimes b_i$ under the Hermitian form of $\tau$ has entries $H_{ij}\overline{H_{ji}}$. Thus the selected vectors span a positive subspace if the diagonal is nonzero and all opposite products vanish. Its dimension is at most that of the symmetric tensors, $l(k)$. This argument works even with unrestricted complex weights on the actual cells.

More generally if a square submatrix of order $b$ with nonzero diagonal has $e$ unordered pairs with both off-diagonal entries nonzero, then for $k\ge1$
$$
                     e\ge{1\over2}(b^2/l(k)-b).                  \tag{5}
$$
Indeed in the graph of those pairs a random ordering selects an independent set by retaining vertices earlier than all their neighbours. Its expected size is $\sum_i(1+d_i)^{-1}\ge b^2/(b+2e)$, bounded above by the positive-subspace argument. At either application in §3 each such pair gives an actual four-set at the indicated pivot. Distinct pairs there give distinct sets, since the two arms at that pivot can be read from the four-set.

## 6. A quantitative count at small excess

Under the degree assumptions of (2) put
$$
          \theta=\min(\alpha^2/64,\beta/4),\quad
          r=k+1,\quad h=2k+1 .
$$
Let $N$ count the unordered four-sets on at most seven points that admit an input or output pivot. For $r\le\theta n$, $h^2\le\theta n/2$ and $n\ge32/(\alpha^2\beta)$ we have
$$
 \boxed{\quad \underline{\operatorname R}(T)\le n+k
       \quad\Longrightarrow\quad
                         N\ge {\theta^2 n^2\over32(k+1)} .\quad}    \tag{6}
$$
In particular bounded excess suffices for a quadratic count without an invertibility assumption.

Suppose the count is smaller. On each of the input and output axes, delete the $r$ vertices of largest pivot count. A single witness admits at most two pivots per axis. In fact no vertex can have degree three in a four-set on at most seven points of a partial Latin table, since this would use at least two, three and three points in the respective parts. The largest remaining pivot load is thus at most $2N/r$, strictly less than
$$
                       \theta^2 n^2/(4h^2)
$$
by $h<2r$. Retain the full $n$-dimensional symbol space. Restricting the tensor cannot increase its border rank. Use §2 on the remaining two axes of size $n-r$ with $h$ extra summands, since $n+k=(n-r)+h$. The subspace $L$ of coefficient vectors has codimension $h$ in the original $n$-dimensional space, and $\mathcal K$ has dimension $n-r>0$. This proof of §2 works for any number of label coordinates at least $h$.

Write $S'_u,N'_u$ for the remaining sets. Repeat both matrix tests of §3 using threshold $\theta n$ for the selected order. No such test can have order $b\ge\theta n$, since $l(h)\le h^2\le b/2$ would give at least $\theta^2 n^2/(4h^2)$ local witnesses by (5). Thus at any nonzero position $(v,y)$ of a nonzero remaining $K$, fewer than $\theta n$ rows $u$ incident to $y$ have $|S'_v\setminus S'_u|>\theta n$. There are at least $\beta n-r-\theta n\ge\beta n/2$ remaining rows with $|S'_v\setminus S'_u|\le\theta n$. On this list of $b$ rows the spread of the degrees is at most $\alpha^2 n/16+r$, giving for any pair
$$
        |S'_u\triangle S'_w|
              \le 4\theta n+2(\alpha^2 n/16+r)
              \le 14\alpha^2 n/64 .
$$
Here we use the degree spread on **all** remaining rows, including $v$. Each list member has at least $\alpha n-r\ge(63/64)\alpha n$ remaining outputs. Cauchy and the failed-pair charge of [commutator cover §4](latin-commutator-cover.md) now give at least
$$
        {1\over4}\left(\big((63/64)^2-14/64\big)\alpha^2 b^2n-bn\right)
                    \ge {\alpha^2\beta^2 n^3\over32}
$$
unordered witnesses, since $b\ge16/\alpha^2$. This contradicts the assumed upper bound using $n\ge32/(\alpha^2\beta)$ and $\theta\le\alpha^2/64$. All counts refer to the unweighted support.

## 7. Finite checks

[Integer tests](code/check_codex_commutator_cover.py) solved the linear conditions in (3) at sampled label subspaces of codimensions zero, one and two, including noncoordinate subspaces. They identified 9,872 positions that can be nonzero and ran 8,008 local pivot-load tests using (5). The test for a possible nonzero coordinate is an exact row-span test on the system of linear equations. The existence of the limiting subspaces and the load trimming in §6 remain hand arguments.
