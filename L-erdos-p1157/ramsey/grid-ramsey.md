# A mixed grid criterion on links of bounded codegree

[PROOF, provisional hand proof] The inputs are [grid transfer §§2–3](grid-transfer.md), [grid crosses](grid-crosses.md), [grid five](grid-five.md) and [joint box labels §§2–3](joint-box-labels.md). This records a counting consequence. No general statement that Steiner systems must meet the criterion is used.

## 1. The input need only hold at one role

Fix $2\le t<r$, a positive integer $\Lambda$ and a fixed palette of size $q$. Let $\mathcal H$ have $r$-element blocks on $n$ points, at most $\Lambda$ containing any one $t$-set. For each $(t-2)$-set $R$, let $A_R$ consist of all ordered triples of different points in one block after removing $R$ from the blocks through $R$. Write $s=r-t+2$. Each pair of coordinates has at most $\Lambda(s-2)$ completions when its entries are fixed.

Consider a $3\times3$ array of nine variables. The first row has to belong to $A_R$. For the other two rows and three columns, allow **any five** ternary relations on their respective positions with at most $L$ completions of any two coordinates, where $L$ is constant. Each position has a domain of size at most $n$. The first-row domains are copies of the original ground set. These data can all depend on $R$. Write $Q_R$ for the number of successes, allowing repeated values across positions. In particular one may take all six relations to be $A_R$.

If
$$
                         \sum_R Q_R\ge\delta n^{t+2},              \tag{1}
$$
then there is a subfamily $\mathcal H_*$ of size $\Omega(n^t)$ such that every $\mathcal D\subseteq\mathcal H_*$ of size at least $\eta n^t$ contains, for every fixed $k\ge4$,
$$
  \boxed{\quad \Omega\big(n^{t+\lfloor(k+2)/4\rfloor}\big)
  \ \text{distinct sets of } k\text{ blocks on at most }
                              (r-t)k+t+1\text{ points}.\quad}      \tag{2}
$$
The positive constants and the order threshold may depend on all fixed parameters including $\eta,k$. In every fixed finite colouring one can choose **one** colour by taking a largest class of $\mathcal H_*$. Its choice is independent of $k$, with the bound interpreted for each fixed $k$. The same statement holds if the array count is restricted arbitrarily. For $k=4,5$ the exponent is $t+1$ and for $k=6,7,8,9$ it is $t+2$.

### Proof

Put $C=\max(1,L,\Lambda(s-2))$. Prescribing the upper left $2\times2$ subarray leaves at most $C^5$ choices for the rest. Hence $Q_R\le C^5 n^4$ and $\Omega(n^{t-2})$ roots have $Q_R\gg n^4$. Fix such a root. Assign each first-row triple to one witnessing block. A fixed block has at most $s(s-1)(s-2)$ assigned triples. Randomly partition the ground points into three classes and require the first-row triple to use them in order. This retains $1/27$ of the successes in expectation, since just the first row needs distinct entries. Fix a good partition.

Split each relation into a bounded number of partial Latin tables by greedily colouring the conflict graph of its entries. Each entry has at most $3(C-1)$ others agreeing on a pair of positions. In the first row also declare a conflict for use of the same block, adding at most $s(s-1)(s-2)-1$ neighbours. Keep a single choice of six tables with $\gg n^4$ successes by averaging. This step does not require the entries at the six roles to be mutually disjoint. The chosen first-row table $F_R$ is a partial Latin square on three disjoint point sets and assigns its cells to distinct actual blocks.

Take the first-row cells supporting at least $\tau n^2$ successes for a sufficiently small fixed $\tau>0$. There are $\Omega(n^2)$ of them by the bound $n^2$ per cell after the splitting. Every positive-density subset of these cells still gives $\Omega(n^4)$ mixed arrays by restricting just the first role. By grid transfer §2 this implies positive joint moment in that very subset, hence $\Omega(n^4)$ actual grids there by joint box labels §2. Thus the four- and five-cell conclusions and the gluing proof for $k\ge6$ hold **inside the subset**. One may use the uncoloured versions of all three results.

Let $\mathcal H_*$ be the union over good roots of the blocks assigned to these high-load cells. Each block contains only $\binom{r}{t-2}$ possible roots. This proves the size bound and shows that any $\mathcal D$ of the indicated size has $\Omega(n^2)$ assigned high-load cells at each of $\Omega(n^{t-2})$ roots. Apply the preceding result on these roots. Each projected $k$-set on at most $k+3$ points lifts to $k$ distinct blocks on at most
$$
             (t-2)+(k+3)+k(s-3)=(r-t)k+t+1
$$
points. At a fixed root this lifting is injective since each block is used only once. Across roots the multiplicity is again at most $\binom{r}{t-2}$. Multiplying $n^{2+\lfloor(k+2)/4\rfloor}$ by the root count gives (2).

The proof explains why in this mixed formulation no discarded count for repeated vertices or repeated blocks *between* the six original roles is needed. Distinctness enters at the output, after transfer. A raw array is not itself a six-block witness.

## 2. Additive charts

Let $G$ be a finite abelian group of order $N\asymp n$, $N\le n$, and suppose a first-row relation contains $\gg n^2$ cells obtained by three separate injective reindexings of triples $(u,v,u+v)$ in $G$. Then one can always supply the other five tables in §1. In group coordinates use the array
$$
   \begin{array}{ccc}
    a&b&a+b\\
    c&d&c+d\\
    a+c&b+d&a+b+c+d
   \end{array}.
$$
Every allowed first row admits $N^2$ completions. Undo the first-row reindexings at the tops of the three columns. All five auxiliary relations have pair load one. Allowing an unused point in the ambient group is harmless by using only the reindexings on the occupied coordinates and restricting the column domains accordingly. Thus a positive fraction of roots with such charts suffices. For a fixed finite union of charts at a root one may choose the chart with largest support.

This immediately applies to arbitrary dense block subfamilies of the following designs, with all field orders fixed as the dimension tends to infinity. In each case a subfamily of size $\gg n^t$ has $\gg n^2$ blocks per link on $\gg n^{t-2}$ roots, by summing incidences. Use it as the host in §1.

* Affine lines over $\mathbb F_p$ for a prime power $p\ge3$ form $S(2,p,p^m)$. For different $x,y$ on a selected line take $z=(1-\theta)x+\theta y$ with fixed $\theta\notin\{0,1\}$. This is an additive chart by rescaling the two inputs. The line is recovered from $x,y$.
* Projective lines in $\mathrm{PG}(m-1,p)$ give $S(2,p+1,(p^m-1)/(p-1))$. For $p\ge3$ choose a hyperplane at random. Each line avoids containment with probability bounded below since even a single specified point is outside with probability bounded below. In some affine chart a positive fraction of the selected lines therefore restrict to affine lines, whose projective closures are unique. For $p=2$ use nonzero vectors with $z=x+y$ directly, and take the ambient size parameter in §1 to be $n+1$ by adjoining a dummy point. No triple used for the first row needs zero.
* Affine planes over $\mathbb F_2$ give $S(3,4,2^m)$. Three distinct points span a unique such plane. At each point, translate it to zero. The link consists of the binary projective lines just described.
* In $\mathbb P^1(\mathbb F_{p^m})$, for $p\ge3$ a prime power, take all images of $\mathbb P^1(\mathbb F_p)$ under projective linear fractional transformations. These form $S(3,p+1,p^m+1)$. Indeed three ordered distinct points determine a unique transformation from $(\infty,0,1)$, by translating the first point to infinity with a fractional linear map and then using an affine map on the other two. Uniqueness follows since a transformation fixing all three is the identity. For any proposed block containing the ordered triple, first adjust the three preimages by a transformation over the subfield. Uniqueness in the large field then forces the same block. At infinity every block has an affine parametrization $u+v\mathbb F_p$ after deleting infinity, by moving its preimage to infinity over the subfield. Conversely all these lines occur. Transitivity gives the same description at every root.

In particular the line families with block size five include $S(2,5,5^m)$ and the projective $S(2,5,(4^m-1)/3)$. Each gives $\Omega(n^3)$ monochromatic four-sets on at most 15 points and five-sets on at most 18. The sublines with $p=4$ give $S(3,5,4^m+1)$, where the corresponding bounds are $\Omega(n^4)$ on at most 12 and 14 points. These are different parameters. None of the examples supplies (1) for unrestricted designs.

[LITERATURE AND SCOPE] The subfield construction is classical, see also [3-Designs from GL2-invariant subspaces, Propositions 10–11](https://arxiv.org/pdf/2604.21183#page=14). The group setting already has much stronger small-span existence theorems, for example [A note on the Brown–Erdős–Sós conjecture in groups, Theorem 2.5 and Proposition 4.5](https://arxiv.org/pdf/1902.07693). Additive charts also lie within the scope of the earlier local [commuting argument](commuting.tex) after selecting one triple per block. The point of §1 is that the five auxiliary tables can be unrelated, with bounded pair loads and no additive hypothesis. No novelty claim is made for the examples or the exponents in structured hosts.

## 3. Checks

[DATA] [check_grid_ramsey.py](check_grid_ramsey.py), seed 1157271, constructed $S(2,5,25)$, $S(2,5,21)$ and $S(3,5,17)$ with 30, 21 and 68 blocks. It verified all 300, 210 and 680 incidences of the defining pairs or triples. The last design was formed from invertible matrices over $\mathbb F_{16}$, checking that its derived system at infinity agreed with all affine $\mathbb F_4$-lines and all 240 chart triples. On 19 links the script checked span lifting and root counts on 68,760 four-sets and 341,664 five-sets of blocks meeting the link span bound. It separately tested the conflict splitting and first-cell loads on 114,710 mixed successes in 16,413 classes, including 114,635 successes with repeated point values. These are finite checks, with no Ramsey asymptotic inferred from the examples.
