# Catalan moments and a border rank bound from ordinary octahedron scarcity

[PROOF, provisional hand proof] This finite-to-asymptotic argument is independent of the commutator test and does not assume any invertible linear slice. It uses only a path count for the actual table. For the implication from few BES witnesses invoke [ordinary scarcity §1](ordinary-scarcity.md) with its stated inputs.

## 1. Balanced squared weights

Let $E\subset X\times Y\times Z$ be a partial Latin table with $|X|=|Y|=n$. Start with $|Z|\le Cn$, for fixed $C$. Write $\nu=\mathcal N_E/n^5$ for the ordinary ordered octahedron statistic with repetitions. Use $Y$ by $X$ matrices $A_s$, supported on the matching of $s\in Z$, where zero weights are allowed. Assume
$$
   \max_{s,y,x}|A_s(y,x)|\le B/\sqrt n,\qquad
   \sum_s A_s^* A_s=I_X,\qquad
   \sum_s A_s A_s^*=I_Y .                                         \tag{1}
$$
This means that the squared moduli have row and column sums one. There is no degree requirement on the symbol sequences. The constants $C,B$ are independent of $n$.

If $\nu=o(1)$, then for **every** such sequence of tensors $T=(A_s)_s$,
$$
  \max_{\epsilon_s=\pm1}\operatorname{rank}\sum_s\epsilon_s A_s
             =(1-o(1))n,\qquad
              \underline{\operatorname R}(T)\ge(2-o(1))n .         \tag{2}
$$
The first statement holds even in expectation over independent signs. Border rank is over the complex numbers. In particular for an actual $d$-regular $XY$ shadow, $d\ge\delta n$, the conclusion holds for **all** assignments of unit phases on the support, by dividing the tensor by $\sqrt d$. The conclusions are uniform in the indicated weights. Arbitrary invertible changes on the three axes preserve the border rank conclusion.

## 2. A closed path with two interlacing labels

A closed path of even length $2h$ in the $XY$ shadow alternates the two directions of the matching matrices. Specify a pairing of its $2h$ steps, requiring the same label at each paired set of positions. Allow coincidences between the pair labels. If two pairs alternate around the circle, the number of such paths is at most
$$
                   C_0^{h-2+7/4}\nu^{1/4} n^{h+1},
                       \qquad C_0=\max(1,C).                     \tag{3}
$$
Indeed fix the $h-2$ other labels. The four intervening paths are now fixed partial injections, including the identity for an empty path. Represent each by the vertex variable at its beginning, requiring the path to be defined and using its partial injection at the other end. The four remaining steps are four relabelled subtables of $E$. Each is incident to its two neighbouring path variables and to one of the two remaining label variables. The four path variables give a cycle and the alternating labels give its two diagonals. Thus the incidence graph is $K_4$ even if some variables take equal values in a particular solution.

For the resulting four-table count $Q$ the calculation of [mixed four-table tests §1](mixed-four-tables.md) gives
$$
        Q^4\le (C_0 n)^7 \sqrt{\mathcal N_1\mathcal N_2}
                \le C_0^7\nu n^{12}.
$$
Each of the two counts is at most $\mathcal N_E$ by injection and axis symmetry. Summing over at most $(C_0n)^{h-2}$ choices proves (3). In particular the weights on all such paths cost at most $O_{h,C,B}(\nu^{1/4}n)$ in absolute sum, by (1).

## 3. Random matrix coefficients

Let $D_s$ be independent identically distributed random $b$ by $b$ matrices for a fixed $b$, symmetric in law under negation, with
$$
      \|D_s\|_{\rm op}\le H,\qquad
      \mathbb E D_s D_s^*=\mathbb E D_s^* D_s=I_b .
$$
Define $G=\sum_s A_s\otimes D_s$. For fixed $h\ge1$,
$$
     {1\over bn}\mathbb E\operatorname{tr}(G^*G)^h
       ={\rm Cat}_h+O_{h,C,B,H}(\nu^{1/4}+1/n),\qquad
     {\rm Cat}_h={1\over h+1}{2h\choose h}.                        \tag{4}
$$
Expand the trace in labelled closed paths. Every label must occur an even number of times by sign symmetry. Assignments with at most $h-1$ distinct labels contribute $O(1/n)$ after normalization, since any word and the initial vertex determine the path if it exists. For the others pair the equal letters. The crossing pairings cost $O(\nu^{1/4})$ by (3), since the auxiliary normalized trace is bounded by $H^{2h}$.

For a noncrossing pairing with distinct labels per pair, the expected auxiliary product is the identity by successively integrating an adjacent pair. The two positions have opposite orientations. The same remains true at each step of the deletion. Now allow arbitrary labels in the **scalar matrix sum** for this pairing at normalized cost $O(1/n)$ as before. Deleting adjacent pairs there gives the identity by (1). Thus each noncrossing pairing contributes one up to the stated error. Pairing the first position and recursing on the two intervals gives the Catalan numbers. At order zero the identity holds exactly.

## 4. A kernel bound using only finitely many moments

Write $P_0(t)=1$, $P_1(t)=t-1$ and
$$
             P_{j+1}(t)=(t-2)P_j(t)-P_{j-1}(t)\qquad(j\ge1).
$$
They are orthonormal for the moment functional $\mathcal L(t^h)={\rm Cat}_h$. For a direct check take the adjacency $D$ of the half-line $0,1,\ldots$. Returns from $0$ in $2h$ steps are counted by the same Catalan recursion. One has $P_j(D^2)e_0=e_{2j}$ by the displayed recurrence, which proves orthonormality. Only finite sections large enough for these walks are needed.

As $P_j(0)=(-1)^j$, the polynomial $Q_m(t)=(m+1)^{-1}\sum_{j=0}^m(-1)^jP_j(t)$ equals one at the origin and satisfies $\mathcal L(Q_m^2)=1/(m+1)$. It follows that
$$
    {\mathbb E\dim\ker G\over bn}
       \le {\mathbb E\operatorname{tr}(Q_m(G^*G)^2)\over bn}
       \le {1\over m+1}+O_{m,C,B,H}(\nu^{1/4}+1/n).              \tag{5}
$$
Take the order limit first with fixed $m$, then increase $m$. For $b=1$ and scalar signs this gives the first assertion of (2). In particular a proportion $1-o(1)$ of signs have rank $(1-o(1))n$ by Markov.

## 5. Alternating flattenings

For an integer $a\ge0$ put $q=2a+1$, $b=\binom qa$. Use the maps $D(j)$ of exterior multiplication by $e_j$ from $\bigwedge^a\mathbb C^q$ to $\bigwedge^{a+1}\mathbb C^q$ in orthonormal exterior bases. Both spaces have dimension $b$. Each nonzero linear combination of these maps has rank $\binom{q-1}a$, by choosing a basis beginning with the multiplying vector. Moreover
$$
          \sum_{j=1}^q D(j)^*D(j)=\sum_{j=1}^q D(j)D(j)^*
                                    =(a+1) I_b
$$
on the respective spaces, by counting missing or present letters. Take $D_s$ independently equal to $\pm\sqrt{q/(a+1)}\,D(j)$ for a uniform $j$ and an independent fair sign. This meets §3 with $H\le\sqrt 2$ for every $a$.

For any realization, $G$ is linear in the tensor. On a simple tensor it has rank at most $\binom{q-1}a$, hence by minors
$$
                       \operatorname{rank}G
                            \le\binom{q-1}a\,\underline{\operatorname R}(T).
$$
Use (5) and $b/\binom{q-1}a=(2a+1)/(a+1)$, then increase $a$. This proves (2). Concretely, at each fixed $a,m$,
$$
    {\underline{\operatorname R}(T)\over n}
        \ge \left(2-{1\over a+1}\right)
              \left(1-{1\over m+1}
                             -O_{m,C,B}(\nu^{1/4}+1/n)\right) .     \tag{6}
$$
No uniform approximation in high moment order is asserted. For any fixed $\epsilon>0$ the condition $\underline{\operatorname R}(T)\le(2-\epsilon)n$ forces a fixed positive octahedron density at sufficiently large order by taking $a,m$ large **fixed** in (6). The earlier ordinary-scarcity argument then supplies superquadratically many witnesses, with its fixed-palette consequence.
