# Arbitrarily many blocks in dense subsets of typical Steiner systems

[PROOF, provisional, high priority independent review] Uses [design entropy](design-entropy.md), including the design enumeration there, and [matching colours §7](matching-colours.md). The path template is related to the anchored walks of [Steiner perturbation](steiner-perturbation.md). The new issue for this proof is a pair of well separated spokes at the same centre. The visible subfamily in §4 is used to prove an estimate in the uncoloured host, before applying the uniform colouring argument.

## 1. Statement

Fix $r>t\ge2$ and $k\ge3$. At admissible orders let $\mathcal D$ be a uniform labelled $S(t,r,n)$ and $M=\binom nt/\binom rt$. For any fixed $\delta>0$, with probability tending to one **every** $S\subseteq\mathcal D$ with $|S|\ge\delta M$ contains
$$
          \Omega_{\delta,k,r,t}(n^{t+1})
$$
distinct unordered sets of $k$ blocks spanning exactly $k(r-t)+t+1$ points. They can all be taken of the following type.

Take a core $A$ of size $t-2$. Outside it use a central triple $(x_0,x_1,x_2)$ and $s=k-1$ spokes
$$
              (x_{i\bmod 3},v_{i-1},v_i),\qquad 1\le i\le s,       \tag{1}
$$
where $x_0,x_1,x_2,v_0,\ldots,v_s$ are all distinct. Use the core in every block and $r-t-1$ additional private points on each triple. Thus the union has $t-2+k+3+k(r-t-1)$ points. The system of triples is tripartite, with parts indexed by residues modulo three, assigning $x_i$ to $i$ and $v_j$ to $j-1\bmod3$. Two consecutive spokes have different centres and intersect only at their common path point. Two with the same centre have disjoint path positions.

Consequently any fixed number of colours works with high probability in the uniform exact host. This includes $t=2,r=3$ and $t=2,r=5$. The stronger four-block constant in [typical four](typical-four.md) has a separate direct proof. The result is not claimed uniformly for every Steiner system.

## 2. Arrays and elementary bounds

Use $L=n^t$, $l=r-t$, $D=\binom{n-t}{l}$ and $w_B=1/D$ for each $r$-set. Let $u$ indicate the actual design and $\lambda=u+w$. Arrays bounded by $\lambda$ have load at most two at each $t$-set. With any fixed core and two prescribed distinct outside points, the sum over the third named point and the realizing block is at most $2l$. With three prescribed outside points it is at most two, and for $w$ alone at most $l/(n-t)$. All constants below may depend on $k,r,t$. Named points within a position are ordered.

Use the tensor counting descriptions of (1) on an ordered list of $k$ blocks, keeping all disjointness and private-point conditions. The same bounds apply to an interval consisting of the central block and a consecutive segment of spokes. Count only the positions involved in that segment and all three central points. Fixing one block in its slot gives $O(1)$ choices for the core and its own named points. With a fixed central block choose a starting path point freely and proceed along the path by the two-point bound. With one fixed spoke choose the central block and the remaining two centre points in total weight $O(n)$ by fixing one more point freely, then propagate in both directions. Thus the one-pin bound is $O(n)$, and the total $\lambda$-weighted count of any such interval is $O(nL)$.

With the central block and a spoke pinned, the completion bound is $O(1)$. Likewise with two spokes at different centres, since two centre points determine a bounded total weight of central choices. These bounds persist with additional pins, by using consistency and the bounded number of ways to read a fixed block whenever its turn is reached. A fixed pin always omits its array factor. These statements require neither the independence of the various arrays nor any pseudorandomness.

## 3. An interval with two equal centres

Fix $i<j$ with $i\equiv j\bmod3$, hence $j-i\ge3$. Use only the interval $[i,j]$ and its central block. For prescribed endpoint blocks $B,C$ let $W(B,C)$ count its descriptions with the endpoint factors omitted and all other weights $\lambda$. Set $h=i+1$, an interior spoke with a centre different from that of the endpoints. We will use the following facts.

* $W\le O(n)$ even with its second endpoint pinned. Start at the first one, choose the central block at cost $O(n)$, and propagate to the other end.
* If the weight at $h$ is replaced by $w$, then $W$ becomes $O(1)$. Choose the central block at cost $O(n)$. Propagate independently from each endpoint up to the two neighbours of $h$. Both path points at $h$ are now known, as is its centre. Its $w$-sum is $O(1/n)$. Bounds here allow any decrease of the other weights.
* With any additional block pinned in position $h$, the completion sum is $O(1)$ by the two different centres. More generally, if some block $H$ is required in any one unpinned slot, then the bound is $O(1)$ when the slot is central or at a different centre. We will only need to exclude $H$ from alternative completions when $H$ was originally used at $h$. If an alternative slot is at the **same** centre as $i$, it may require a separate check given below.

The target is
$$
 \sum_{B,C}\lambda_B\lambda_C W(B,C)\,
                   1_{\{W(B,C)\ge n^{1/2}\}}=o(nL)               \tag{2}
$$
with probability tending to one. In proving it expand $\lambda$ by labelling each slot real ($u$) or fractional ($w$). The labels have their usual multiplicative weights even if a fractional block happens to be real. Blocks in a single description are distinct. The weighted number of pairs with $W\ge n^{1/2}$ is $O(n^{1/2}L)$ by §2. Hence the part of (2) with $h$ fractional is $O(n^{1/2}L)$.

## 4. Exposing a subfamily and predicting hidden blocks

Suppose the left side in (2) is at least $\epsilon nL$, for fixed $\epsilon>0$. For large $n$ at least $\epsilon nL/2$ of that weight has slot $h$ real. Fix one such expanded description, with block $H$ in slot $h$ and endpoints $B,C$.

We first verify that the total weight of alternative completions of the given endpoints using $H$ in any **real** slot is $O(1)$. This is immediate from §3 for slots at other centres and the central block. For a slot at the same centre as $i$, its central point would need to lie in $B\cap C\cap H$ outside the alternative core. But $B\cap C$ consists precisely of the original core and their common centre. The block $H$ meets this intersection in exactly the original core, of size $t-2$, by (1) and the private-point requirement. This excludes the alternative slot even if the core is read differently. Also $H$ is different from both endpoint blocks. Thus a total weight at least $W(B,C)-O(1)$ avoids any real use of $H$.

Independently mark each real block visible with probability $1/2$, and write $R$ for the set of visible blocks. Compute $W_R$ from just $R+w$ in the unpinned positions, regarding $R$ as an indicator. Require $H$ hidden and every other real slot of the fixed description visible. This event has probability at least $2^{-k}$. Conditionally, each alternative with no real $H$ retains its weight in expectation with factor at least $2^{-k}$, because any additional real blocks are independently visible. Hence $\mathbb E W_R(B,C)\ge 2^{-k-1}W(B,C)$ under the conditioning for large $n$. As $W_R\le W$, with conditional probability at least $2^{-k-2}$ we have
$$
                       W_R(B,C)\ge 2^{-k-2}n^{1/2}.              \tag{3}
$$
This is a first-moment argument. Alternative completions need not be mutually independent.

It follows by summing the weighted descriptions that there exists a visible set $R\subseteq\mathcal D$ for which at least $c_\epsilon nL$ of the interval weight has $H$ real and hidden, all other real slots visible, and (3). For **any** such $R$ form the list of endpoint pairs passing (3), using only $R$ and $w$. For every candidate $H$ let $P_R(H)$ be the sum of interval descriptions through $H$ in slot $h$, with the factor at $h$ omitted, the endpoints restricted to this list and all other weights $R+w$, including the two endpoints. The one-pin bound gives $P_R(H)\le C_1 n$. By §2 and (3) the endpoint list has $(R+w)$-product mass $O(n^{1/2}L)$. By §3 with $h$ fractional,
$$
              \sum_H w_H P_R(H)\le C_2 n^{1/2}L.                 \tag{4}
$$
Thus the list $\mathcal P(R)=\{H:P_R(H)\ge c_\epsilon n/(2C_3)\}$ has size $O_\epsilon(DL/n^{1/2})$, where $C_3\ge1$ bounds $M/L$. On the other hand $\sum_{H\in\mathcal D\setminus R}P_R(H)\ge c_\epsilon nL$. The pointwise upper bound forces at least $c'_\epsilon L$ distinct hidden blocks in $\mathcal P(R)$. No knowledge of the hidden blocks enters the enumeration of this list.

## 5. Counting the exceptional designs

There are $U=\binom nr=MD$ potential blocks. A design failing (2) at the fixed tolerance can be specified by a visible set of $a$ blocks, a subset of $b=\lfloor c'_\epsilon L\rfloor$ hidden blocks from the predicted list and the remaining $M-a-b$ blocks. Only visible sets extendible to a design need be counted, and for all of them (4) holds. An upper bound is
$$
  \sum_{a=0}^{M-b}
       \binom Ua \binom{\lceil C_\epsilon U/n^{1/2}\rceil}b
                       \binom U{M-a-b}.
$$
By $\binom Nj\le(eN/j)^j$ its log is at most $M\log D-(b/2)\log n+O_\epsilon(M)$, uniformly including zero sizes. The total log count is $M\log D-O(M)$ by [design entropy §3](design-entropy.md). Hence the probability of such a failure is at most $\exp(-\Omega_\epsilon(L\log n))$. This proves (2) for every fixed interval, simultaneously since $k$ is fixed. The argument can use any fixed power cutoff strictly between $1$ and $n$, with adjusted constants.

## 6. Transfer for the full path

Delete descriptions for which any two same-centre spokes $i<j$ have $W(B_i,B_j)\ge n^{1/2}$ in their own interval. The total discarded $\lambda$-weight is $o(nL)$ by (2), since a fixed interval description extends outwards in bounded weight given its centre and endpoints.

For two or more pinned slots, if the central block and a spoke are pinned, or two pinned spokes have different centres, use §2. Otherwise all pinned spokes have the same centre. Take two consecutive pins in their ordered list of indices. The intervening interval has **no internal pin**, so its weight with these two pins is at most $n^{1/2}$ after deletion. Extending from its endpoints including any remaining pins costs a bounded factor. Thus every bound required in [matching colours §7](matching-colours.md) holds with $\gamma=1/2$. Taking consecutive pins matters because omitting a small fractional weight at another pin can increase a completion sum.

Use [design entropy (1)](design-entropy.md) on the deterministic lists provided by matching colours. With probability tending to one, every selected $S$ of density at least $\delta$ has a product model $0\le v\le w$ with $\sum v_B\ge(\delta-o(1))M$ and description count within $o(nL)$ of its actual one. The sampled test lists use the original tensor before the random deletions.

## 7. A dense product model contains the pattern

Use the projected functions $f_b(a,c)$ of [typical four §3](typical-four.md) for each core, with this $v$. Use one function $f$ of the three named arguments in the appropriate part order. It is symmetric and bounded by $B_0=m/(m-2)$ where $m=n-t+2$. The average core mean is at least $\delta-o(1)$. On a positive fraction of cores the function $f/B_0$ lies in $[0,1]$ with mean at least $\delta/3$ for large orders.

On such a core allow all point repetitions between positions. The product average of $f/B_0$ on (1) and the central triple is bounded below by the product average on the complete tripartite triple system on their three part sizes $a_0,a_1,a_2$, since all added factors are at most one. That average is at least $(\delta/3)^{a_0a_1a_2}$ by duplicating each of the three original vertices in turn and using Jensen on each conditional product. This uses independent uniform draws with replacement, including between parts. There are $k+3$ named points and each projected weight is $l f/m$. Thus the total product weight is $\Omega(m^3)$ per such core. The repetition and private-point losses are $O(m^2)$ per core by exactly the argument of typical four §3 with $k$ fixed. The total is $\Omega(n^{t+1})$, and a fixed set of $k$ blocks has boundedly many descriptions, proving §1.

This is a result for each fixed $k$. The visible-set argument only certifies a scarcity of high interval loads in typical uncoloured designs. It supplies no such estimate in an arbitrary input system and no general BES conclusion.
