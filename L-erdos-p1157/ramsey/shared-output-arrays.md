# Several labels with a common input-output table

[PROOF, provisional hand proof] We refine [common outputs §7](common-outputs.md). A single pair of labels with a large overlap gives an inequality for the mean comparison on its common inputs. There is a stronger inequality for several labels, using both the row and the symbol cross. We also obtain a positive count of such arrays with any fixed number of labels under the bounded-scale residual hypothesis.

## 1. The finite estimate

Write $P_s:A_s\to B_s$ and $T_s=P_s^{-1}$ for the matchings in a partial Latin square. At a fixed $b$ take a set $J$ of $h\ge2$ distinct labels and a nonempty set $A$ of inputs. At each $a\in A$ there is an output $c(a)$ such that for every $j\in J$ we have a triangle
$$
          (a,j,t_j(a)),\qquad (i_j(a),b,t_j(a)),\qquad
          (i_j(a),j,c(a))
$$
with all three missing outer pairs, in the notation of common outputs. In particular $c$ is injective on $A$, $t_j(a)=P_j a$ and $i_j(a)=T_j c(a)$. Set $\alpha=|A|/n$. Retain full denominators for $p\in X$, and take uniform probability on $a\in A,j\in J$.

On $p\in A_b$ write $z=P_b p$ and use indicators
$$
   L_j(p)=F(p,j),\qquad H_j(p)=H(j,z),\qquad
   I_j=\{p\in A_b:L_j(p)H_j(p)=1\},\qquad U=\bigcup_{j\in J} I_j .
$$
Here $I_j$ is $I_{bj}$ in the previous notation. Define
$$
    \theta_p=\mathbb E_j(L_j(p)+H_j(p))/2,\qquad
    v=|U|/n,\qquad D=\mathbb E_p 1_U(p)(1-\theta_p).
$$
All $i_j(a)$ lie in $I_j$. For $a\in A$ let $e_a$ count, over **unordered** pairs $\{j,k\}\subseteq J$, the following two events separately:
$$
 \begin{split}
       F(i_j(a),k)=F(i_k(a),j)=1,\\
       H(k,t_j(a))=H(j,t_k(a))=1.
 \end{split}
$$
Then
$$
     \boxed{\quad \frac{h-1}{2h}\alpha
          \le D-D^2/v+\frac{\sum_{a\in A}e_a}{2h^2 n}.\quad}      \tag{1}
$$
Indeed at each $a$ the sum of $\theta_{i_j(a)}$ over $j$ is at most $(h+1)/2+e_a/(2h)$. The diagonal contributes one to this sum, and each unordered pair contributes at most $1/h$ plus its recorded errors divided by $2h$. Let $d_p$ be $1/h$ times the number of pairs $(a,j)$ with $i_j(a)=p$. By injectivity at each $j$ we have $d_p\le h^{-1}\#\{j:p\in I_j\}\le\theta_p$ on $U$, and zero elsewhere. Hence
$$
   \frac{h-1}{2h}\alpha-\frac{\sum_a e_a}{2h^2 n}
         \le \mathbb E_p d_p(1-\theta_p)
         \le \mathbb E_p 1_U(p)\theta_p(1-\theta_p)
         \le D-D^2/v
$$
by Cauchy–Schwarz. This estimate itself uses no centre hypothesis.

## 2. A lower bound on the comparison

Use the half setting with $N=o(n^3)$ and $K_\sigma=o(1)$ for either fixed sign. For the moment take $h$ fixed and $\alpha$ bounded below by a positive constant. Define
$$
 W_a(p)=g(p,c(a))g(a,P_b p),\qquad Q_a=2\mathbb E_p1_{A_b}(p)W_a(p),
                         \qquad Q=\mathbb E_{a\in A}Q_a.
$$
Assume the following local conditions.
1. $|A_b|/n=1/2+o(1)$ and for each $j$ the sizes of the two incidence sets $\{L_j=1\}$ and $\{H_j=1\}$ in $A_b$ are $n/4+o(n)$ each.
2. On $p\in A_b$ put $X_{aj}(p)=g(p,t_j(a))$. For each $j$ the baseline
$$
  B_{aj}(p)=L_j(p)1_{\{X_{aj}(p)=\sigma\}}
                  +H_j(p)1_{\{X_{aj}(p)=-\sigma\}}
$$
has $B_{aj}=1,W_a=-1$ on only $o(n^2)$ pairs of input and test row.
3. $\sum_a e_a=o(n)$.

The next section explains how these hypotheses are enforced when sampling. In this setting
$$
   \boxed{\quad \frac{2(h-1)}h\alpha
              \le \frac{Q}{1+Q}+o(1).\quad}                      \tag{2}
$$
In particular at $h=2$ the mean $Q$ is at least $\alpha/(1-\alpha)-o(1)$. The same lower bound applies to each positive-density portion of the common inputs with its own relative size in place of $\alpha$. This assertion does not bound every individual $Q_a$ by the original full-set mean.

On each of the $h$ incidence sets $I_j$ we have $B_{aj}=1$ for every input. Hence $W_a=1$ on $U$ up to $o(n^2)$ errors across inputs and rows, since $h$ is fixed. The total positive mass with weight $1/(n|A|)$ is $(1+Q)/4+o(1)$, giving
$$
              v\le(1+Q)/4+o(1).
$$
The mean baseline mass for each $j$ is $1/4+o(1)$ by the two sizes and cut of $G$ on test rows against $P_j(A)$. The average proportion of $U$ missed by the baseline, using denominator $n$ on rows, is $D+o(1)$ by the very same cut estimate with the row sets intersected with $U$. These missing positives therefore cost at least $D-o(1)$ in excess of the baseline. This proves $D\le Q/4+o(1)$ and $Q\ge-o(1)$. Also $Q\le1+o(1)$ by degree concentration at $b$.

The function $D-D^2/v$ is increasing in $v$. With $v$ replaced by $(1+Q)/4$, the allowed endpoint $D=Q/4$ is at most half the new $v$ in the limit. The resulting upper bound is $Q/(4(1+Q))+o(1)$. Formally pass to convergent subsequences, noting $v\ge\alpha$ by the injection $a\mapsto i_j(a)$. Substitute in (1). This proves (2). The bound uses the union of the positive sets across the same ordered input-output pairs, not independent samples from the individual triangle lists.

## 3. Existence, count and typicality of these arrays

Take the assumptions and notation of [common outputs §7](common-outputs.md), in particular $N=O(n^2)$, $K_{\min}\to0$ and positive squared mass on a fixed bounded singular scale of $g$. Take dense $S,C$, use its $\xi_C$, and work along a fixed vanishing sign. For each fixed $h\ge2$ there are
$$
                   \Omega_h(n^2/\xi_C^{h-1})                     \tag{3}
$$
ordered tuples $(b,j_1,\ldots,j_h)$ of distinct labels in $S$ with the following simultaneous properties. Constants may also depend on the sequence and the minimum set densities.
* They have a set $A$ of $\Omega_h(n)$ common inputs with the same output at each, belonging to $C$. All these triangles lie in the intermediate list $\mathcal U$ of common outputs §7, in particular with restricted multiplicity $\Omega(1/\xi_C)$.
* The intersection of their $I_j$ has size $\Omega_h(n)$. For every ordered pair of distinct chosen labels, $|I_j\setminus I_k|=\Omega_h(n)$.
* The three conditions of §2 hold with uniform errors tending to zero. Consequently (2) holds on these lists.

For the proof use the same contradiction-subsequence convention as in common outputs §7. The lower bound on the pairing with one bounded-scale matrix gives, by §2.1 of that note, a set of roots of total $m_*$ weight $\Omega(n^3)$ with at least $\rho m_*n/2$ good pairs $(s,a')$ per root. There are at most $Kn$ keys $(a',d)$ there, with $d$ the predicted output at $a'$. Every incidence with such a key is in the selected list, with $|I_s|\ge\delta'n$. We can and do trim away $o(n^2)$ bad label pairs **before** choosing these roots. Namely discard pairs $b,s$ failing the degree and common-neighbour estimates of condition 1, or with more than $o(n^2)$ baseline failures at a uniform slowly vanishing tolerance. The latter uses [centre split (3)](../centre-split.md) and its angle error with $K_\sigma=o(1)$, followed by Markov over $b,s$. Trimming costs $o(n^3)$ triangles and hence $o(1)$ in the pairing. Continue to measure $m_*$ in the original list before trimming.

At a retained root choose $h$ independent labels uniformly among its $m_*$ labels. For a key $(a',d)$ and a row $p$, let $r(a',d,p)$ be the fraction of these labels which have that good key and also contain $p$ in $I_s$. Then
$$
               \sum_{a',d,p} r(a',d,p)\ \ge\ \rho\delta'n^2/2 .
$$
There are at most $Kn^2$ summands. Thus the sum of their $h$th powers is $\Omega_h(n^2)$ by convexity. This is the expected product of the number of common keys and the size of the common row intersection. The product is at most $n^2$ since any one chosen column determines $d$ at $a'$. With probability bounded below, both factors are therefore linear. The common keys give precisely the required input-output list. Equal labels cost $O_h(1/m_*)=o(1)$ since $m_*\ge\epsilon_0/\xi_C$ at these roots and $\xi_C=o(1)$.

Now choose a retained root with probability proportional to $m_*$. For each of the $h(h-1)$ ordered pairs, the mass with $|I_j|\ge\delta'n$ and $|I_j\setminus I_k|\le\lambda n$ tends to zero in the iterated limit $\lambda\downarrow0$, by the unilateral fresh-symbol argument of common outputs §7.3. We can therefore enforce all the stated differences with a fixed sufficiently small constant, losing less than half the positive probability above. To check condition 3, any prescribed ordered pair of sampled labels has atom $O(\xi_C/n)$ by the single-label marginal bound and $m_*\ge\epsilon_0/\xi_C$. In either of the two axes there are at most $12N$ ordered label-pair and pivot records with both crosses positive and distinct labels. For a given pair the sum of the costs over the common inputs is bounded by the number of these bad pivots, because both $a'$ and $d=c(a')$ are injective in the list. Thus the expected cost over distinct pairs is $O_h(\xi_C N/n)=o(n)$. Markov gives the required typicality, including after restriction to the positive-probability event.

To count tuples, each root and ordered $h$-tuple has sampling mass at most $O_h(\xi_C^{h-1}/n^3)$. A fixed $b$ and tuple determine the root up to the input there, with at most $n$ choices, since its output is prescribed by any one of the labels. This proves (3). All chosen labels differ from $b$ by the missing outer pairs. For $k\ge1$ fixed, retaining $k$ distinct ordered common inputs raises the count to $\Omega_{h,k}(n^{k+2}/\xi_C^{h-1})$. This last count does not demand that vertices arising at different labels of the same array be pairwise distinct outside the constraints stated above.

It matters that $h$ is fixed. The lower bound for $\alpha$ in this argument deteriorates with $h$. In particular one cannot let $h$ grow in (2) while holding $\alpha$ fixed by this proof.

## 4. Packing the internal images across different inputs

There is a stronger estimate for the arrays of §3. It uses bad pivots outside the original lists of common outer vertices. Write $V_j=i_j(A)$, and
$$
     E=\sum_{a\in A} e_a,\qquad
     B=\sum_{\{j,k\}\subseteq J}\#\{z\in B_j\cap B_k:
                             T_j z\in A_k,\ T_k z\in A_j\}.
$$
Each unordered pair is counted once. Put $D,v$ as in §1. The finite inequalities are
$$
     \sum_{\{j,k\}}|V_j\cap V_k|\le B,\qquad
     h\alpha\le v+B/n,\qquad
     (h-1)\alpha/2\le D+ B/n + E/(2hn).                         \tag{4}
$$
In fact if $p=i_j(a)=i_k(a')$, then $z=P_b p=P_j a=P_k a'$. Here $a\ne a'$ by linearity, and both inputs are incident with **both** labels. This gives one of the bad pivots in $B$. The map $p\mapsto z$ is injective. This also proves the same packing of the $P_j(A)$ within $P_b(U)$. Both statements use the same collisions and cannot be added as independent charges.

Let $w_p=h d_p$ be the number of images containing $p$. Then $\sum_p(w_p-1)_+\le\sum_p\binom{w_p}{2}\le B$, which proves the middle assertion. The estimate before Cauchy–Schwarz in §1 gives
$$
       (h-1)\alpha/2-E/(2hn)
           \le\mathbb E_p w_p(1-\theta_p)\le D+B/n,
$$
proving the last assertion. In particular it would be incorrect to infer this improvement using condition 3 of §2 alone. That condition counts crosses at the particular pivots $a,c(a)$, whereas the collision test uses $P_b p\in B_b$.

In the law of §3 the entire count $B$ has expectation $O_h(\xi_C N/n)=o(n)$ for distinct pairs by the same atom bound, so we may require $B=o(n)$ on the sampled arrays. Also (1) of [activation cap](activation-cap.md) applies **without** an assumption on the sum of the two centre statistics. Indeed $M=o(n)$ by [octahedron diamonds (6)](octahedron-diamonds.md), whence $m/n\to0$ in triangle probability. Thus at quadratic count we may remove $o(n^3)$ entries with $Q_\tau>7/9+\eta_n$ for a slowly decreasing $\eta_n\to0$. This is done before the bounded-list step, retaining the old $m_*$, as for the other trimmings in §3. Alternatively trim $o(n^2)$ pairs with too many exceptions and remove $o(n)$ inputs from each list.

Combining (4) with §2 now gives, on the same supply in (3),
$$
      \boxed{\quad Q\ge \max\{4h\alpha-1,\ 2(h-1)\alpha\}-o(1),
             \qquad Q\le7/9+o(1).\quad}                           \tag{5}
$$
In particular $\alpha\le\min\{4/(9h),\,7/(18(h-1))\}+o(1)$. The argument applies on every positive-density sublist with the new size and mean. After removing $o(n)$ inputs one can even take all $h$ internal images exactly disjoint by deleting inputs involved in any collision. To do so remove at most $2B$ inputs, counting both sides of each pair. The simultaneous intersection of the $I_j$ in §3 is still large. It concerns all their occupied positions, whereas $V_j$ uses only central rows visited by common inputs.

[DATA] [check_shared_output_arrays.py](check_shared_output_arrays.py) used 114 inherited boards and six partial binary addition tables of orders 4, 8 and 16. For the latter the cells of label zero were deleted on either a singleton or a half set of inputs. There were 1,954 pairs, 1,997 triples and 2,347 quadruples of labels with common inputs at a specified outer label, including 292 arrays with more than one common input. The test recorded 5,026 image collisions and 30,058 opposite-cross errors, checked 77,148 signed cut expansions, 12,596 baseline inequalities, and 1,320 power identities with 190,411 samples including repetitions. All counts in this check are exact. No finite board is being used as an example attaining the asymptotic hypotheses.


## 5. A second incidence count and distinct vertices

The following finite observation is inspired by [root incidence §§1–3](../root-incidence.md). Use its arbitrary partial Latin host and retained list of triangles with three missing outer pairs, with $m$ now the **retained** multiplicity. Write $M_0=n^{-3}\sum m^2$, $P=n^{-3}\sum m\le1$, and $P_h=\sum (m)_h$ for the sum of falling factorials. At fixed $b$ join each root to each of its internal **labels**. This changes the array obtained from that note, where a root is joined to its central edges.

Let $h,k\ge2$. The new array, with $b$ fixed within the array, consists of
$$
      (a_l,j_u,t_{ul}),\qquad (i_{ul},b,t_{ul}),\qquad
      (i_{ul},j_u,c_l) \qquad(1\le u\le h,\quad 1\le l\le k).
                                                                    \tag{6}
$$
Require all $hk$ triangles retained and all named vertices distinct within each part, so in particular the $hk$ central rows are distinct. Then the number of ordered arrays is at least
$$
     \boxed{\quad n^{h+1}\left(P_h/n^{h+1}-(k-1)h^2\right)_+^k.\quad}        \tag{7}
$$
For each ordered $b,j_1,\ldots,j_h$ of distinct labels take the number $L$ of common roots. Sum $L$ to obtain $P_h$. In one root all the $i$'s are distinct by injectivity at $c$ and all $t$'s by $b$. Across distinct roots the $a$'s are distinct by the table property and the $c$'s are distinct by injectivity at any one of the chosen labels. Missing outer pairs exclude every equality of an $a$ with an internal row and of a $c$ with an internal symbol. Each already selected root excludes at most $h^2$ choices for the next root. Prescribe one of its $h$ internal rows and one of the $h$ new labels there. This fixes the new $c$, hence the new root. Equalities of internal symbols are equivalent to equalities of internal rows by $b$. Greedy selection gives at least $(L-(k-1)h^2)_+^k$ choices. Pad with zeros to $n^{h+1}$ and apply convexity. This argument requires no control of bad pivots.

The array has exactly $3hk$ distinct edges on $1+h+2k+2hk$ vertices, a saving of $(h-2)(k-1)$ below three more vertices than edges. For fixed $h,k$ the number of ordered descriptions of any edge set is bounded in terms of these two integers alone. For $h=2$ and $M_0\to\infty$, using $P_2=n^3(M_0-P)$ this gives
$$
  \Omega_k(n^3 M_0^k)\quad
          \text{distinct sets of $6k$ edges on $6k+3$ vertices}. \tag{8}
$$
Also there is an array with $k=\Omega(M_0)$ by taking a maximum $L$ before greedy selection. For general $h$, $P_h\ge n^3(M_0-h+1)_+^{h-1}$ by Jensen with weights $m/\sum m$ when $P>0$, as in root incidence. In the half regime, at $N=o(n^3)$ and a vanishing bit, $M_0\to\infty$ even on each fixed-density set of labels restricting both $b,j$ by [root incidence §4](../root-incidence.md). Thus (8) applies without the additional spectral hypothesis of §3 above.

The abstract edge set in (6) itself contains no four edges spanning at most seven points. Such a set in a linear system contains a loose triangle. Indeed it saves at least five vertices, so it has at least five intersecting edge pairs. If three edges meet at a point the fourth must meet all three away from that point to save five, giving a loose triangle. Otherwise any triangle of the intersection graph suffices. Here triangles among arms alone can only be stars, since arms at different labels meet only through the same outer input or the same outer output, and a pair of different kinds can meet only at a common label. Two middle edges cannot be in a loose triangle since each arm meets exactly one middle edge. With one middle edge the triangle must have exactly the arms of its own cell. Every other edge meets those six vertices in at most one vertex. This also explains why these counts cannot in themselves refute a vanishing centre sign.

### 5.1. The stronger count in the presence of a bounded singular scale

Under the assumptions of §3, for fixed $h,k\ge2$ the number of **distinct edge sets** in (6) with all their occurrences in the intermediate list is
$$
                        \Omega_{h,k}(n^{k+2}/\xi_C^{h-1}).        \tag{9}
$$
Indeed use the tuples in (3) and select $k$ roots from the linear common list by the same greedy bound. Section 4 even packs the whole list up to $o(n)$ deletions. This improves the dependence on the common list size compared with using (7) alone when $1/\xi_C$ is small relative to $n$. There is no threshold condition $M_0^{h-1}\gg n^{h-2}$ in (9). The two lower bounds are separate and use different parameters.

### 5.2. Growing arrays under the same hypothesis

Uniformly at any prescribed positive lower densities of $S,C$, some arrays in (6) can be taken with
$$
        h\ \ge\ c\min\{\log n,1/\xi_C\},\qquad k\ge\lfloor\sqrt n\rfloor
                                                                    \tag{10}
$$
for a constant $c>0$. This concerns the incidences in the intermediate list and distinct vertices. It does not extend the uniform error estimates in §2 to a growing number of labels.

For clarity about uniformity, first work along any subsequence of choices of $S,C$. The argument in [common outputs §7.1–7.3](common-outputs.md) gives on a further subsequence some $\epsilon_0,\rho>0$ and $K<\infty$ and a single root with $m_*\ge\epsilon_0/\xi_C$ labels and at least $\rho m_*n$ good incidences on at most $Kn$ keys. All good entries are in the intermediate list at $\epsilon_0$, reducing $\rho$ to include the factor of two there. This follows by the positive pairing and the bounded-list argument before selecting a star. Keep keys with at least $\lambda m_*$ neighbours where $\lambda=\rho/(2K)$. There are at least $\rho n/2$ such keys. Choose $h$ distinct labels uniformly without replacement, with
$$
        h=\left\lfloor\min\left\{\frac{\lambda\epsilon_0}{2\xi_C},
                            \frac{\log n}{4\log(2/\lambda)}\right\}\right\rfloor .
$$
Each kept key survives with probability at least $(\lambda/2)^h\ge n^{-1/4}$. Thus for some choice $L\ge(\rho/2)n^{3/4}$. Since $h^2\sqrt n=o(n^{3/4})$, the greedy deletion above gives the result. To obtain uniform constants, if the conclusion failed for every common tolerance on $c$ and the intermediate list, take violating sets at tolerances tending to zero. The fixed constants on the further subsequence contradict these choices by monotonicity. Here $\xi_C=o(1)$ uniformly, so $h\to\infty$ in this argument. The selected edge sets have ratio of edges to vertices tending to $3/2$. This says nothing about the absence of additional host edges on these vertices.


[DATA] [check_label_incidence.py](check_label_incidence.py) tested 262 host and selection combinations, 9,068 greedy deletion bounds, 1,572 convexity estimates and 10,725 without-replacement comparisons. It counted 84,644 ordered arrays and rejected 12,042 candidate input sets because of repeated internal positions. Exhausting 4,064,667 four-edge subsets in 14 abstract templates found no four-edge witness.

**Continuation.** [Mixed incidence](mixed-incidence.md) uses labels and central edges in the same counting argument, giving all fixed sizes $e\ge9$ when the retained moment diverges.

