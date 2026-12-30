# Matched groups of at most four and extension of the local permutations

[PROOF, provisional hand draft for audit] Adopt the half regime of [three reversals](three-reversals.md) with $N=o(n^2)$ actual configurations. Assume the active agreement (7) of that note. Thus for a uniform triangle
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with missing outer pairs and an independent uniform $p$,
$$
        F(p,b)=1\quad\Longrightarrow\quad g(p,c)=g(a,P_b p)        \tag{1}
$$
apart from negligible mass, where $P_b$ is the actual matching from $X$ to $Z$ at $b$. We use $T_b$ for the inverse. The argument through §4 needs no short reversal assumption in addition to (1). The joint-activation argument giving bounded options was also found in the parallel Ramsey thread.

## 1. Uniform small balls on both sides

Let $A_b,B_b$ be the domain and image of $P_b$. At $b$ use sign vectors on $A_b$, with distances counting disagreements divided by $n$. Attach
$$
         \big(g(a,P_b p)\big)_{p\in A_b}\text{ to }a\notin A_b,
       \qquad
         \big(g(p,c)\big)_{p\in A_b}\text{ to }c\notin B_b .
$$
Except for $o(n^2)$ positions $b,c$ the number of $y$ with $T_y c\in A_b$ is $n/4+o(n)$ by the common-neighbour estimate in $G,F$. Similarly there are $n/4+o(n)$ choices with $P_y a\in B_b$ outside $o(n^2)$ positions $b,a$. Require these estimates at one uniform vanishing tolerance.

One may also discard $o(n)$ symbols so that **every** two distinct remaining symbols $c,c'$ have only $o(n)$ choices of $y$ for which they are both active and both crosses are occupied. Indeed the total of these counts is $O(N)=o(n^2)$. Discard the endpoints of pairs above a sufficiently slowly vanishing threshold times $n$. Do the same for rows.

After these deletions every ball of radius $1/200$ at any $b$ contains at most four symbol vectors, counting indices. Indeed if $c,c'$ have distance at most $1/100$, the above two sets of eligible $y$ meet in at most $(2/100+o(1))n$ points. At a common $y$ the two crossed signs are positive unless one of the tested rows is in the difference set. Each row has at most one preimage in $y$ for each of the symbols. Five sets would therefore have union of size at least
$$
             (5/4-10\cdot 2/100-o(1))n>n .
$$
The row assertion is identical using the matched coordinates $P_b p$. These arguments concern only **actual positive** crosses.

## 2. Bounded groups

On the remaining holes of each $b$ make a bipartite graph by joining rows to symbols if the displayed vectors have distance at most $\epsilon_n$, with $\epsilon_n\downarrow0$ slowly enough in (1). Except for $o(n^3)$ triangles the two outer positions belong to this graph and are joined. In fact (1) gives the distance estimate in mean, and each outer pair accounts for at most $n$ triangles. Each connected component contains at most four vertices on either side. Otherwise grow a connected set of nine distinct vertices there. They are within $8\epsilon_n$ of the first and five are on the same side, contradicting §1 for large $n$. In particular all vectors in one component are within $8\epsilon_n$ of one another.

Give every missing pair $a,c$ at $b$ weight $4m(a,b,c)/n$. The row and column sums are one up to $o(n^2)$ total absolute error over all $b$, by the common-neighbour and angle counts in [reverse words §9](reverse-words.md). Removing deleted vertices and missing pairs not joined costs $o(n^2)$ total weight. The sum of the absolute differences of the two part sizes of the components is at most the total marginal error after restriction, hence $o(n^2)$. Discard unbalanced components, losing only $o(n^2)$ vertices overall by the size bound. We have groups
$$
             (X_i,Z_i),\qquad 1\le |X_i|=|Z_i|\le4                \tag{2}
$$
at each $b$, covering all but $o(n^2)$ holes in total. Isolated vertices count as unbalanced. For a uniform triangle the two outer positions are in the same retained group with probability $1-o(1)$. It follows that
$$
           \lim_{\lambda\downarrow0}\limsup_n
                        \Pr_\tau(m\le\lambda n)=0.              \tag{3}
$$
Indeed at most four choices per $a,b$ can each carry $\le\lambda n$ triangles within the groups. We require no positive lower bound on each individual branch.

There is an extra restriction within a group. Apart from $o(n^3)$ total occurrences, no two of its triangles with outer positions at $b$ have the same internal label $s$. For fixed $b,s,c$ the whole triangle is determined, and its actual row $T_s c=r$ lies in $A_b$. For two different $c,c'$ in that group the joint occurrence costs $o(n)$ choices by the intersection argument in §1 now at distance at most $8\epsilon_n$. Sum over $O(n^2)$ such pairs with $b$ specified, using the bounded group sizes.

## 3. Simultaneous permutations on visible groups

For $t\in B_b$ and $a\notin A_b$ with $G(a,t)=1$, let
$$
            c_a(t)=L(T_b t,M_t a),
$$
where $M_t$ maps a row to its middle column at $t$, and $L$ denotes the symbol of a real cell. These are precisely the triangles above, with $s=M_t a,r=T_b t$, up to $o(n^3)$ exceptions by the flips. Given $b,t$ the map $a\mapsto c_a(t)$ is injective on its domain. For each group $i$ take one representative $a_i$. Call the group visible if $G(a_i,t)=1$. All its rows have the same visibility except on $o(n^3)$ choices of $b,i,t$ since the row profiles in §1 are close on $B_b$. A triangle leaves its group only $o(n^3)$ times in all. Hence, after omitting exceptional groups at each $b,t$ of total size $o(n^3)$, the actual candidate map gives a permutation from $X_i$ to $Z_i$ on **every visible group**, by (2).

For two visible rows $a,p$ the actual candidates satisfy
$$
                         g(p,c_a(t))=-g(a,c_p(t))                 \tag{4}
$$
outside $o(n^4)$ choices. This is the transitive comparison [three reversals (14)](three-reversals.md) at the common letter $t$. Explicitly the row $r=T_b t$ beats both rows on the $t$-matching. If $a$ beats $p$, its real cell at $M_t p$ with symbol $v$ gives $g(a,c_p(t))=-g(r,v)$ by the angle there. The triangle with outer $(p,M_t a,v)$ and active test $(r,M_t a,c_a(t))$ gives $g(p,c_a(t))=g(r,v)$ by (1). Interchange $a,p$ in the other case. The angle leaves at most $n$ choices of $t$, and the second triangle with its test determines the record. One may assign arbitrary permutations on the exceptional visible groups just omitted, at negligible additional cost.

## 4. Extending permutations on a sampled intersection

Take independent uniform $t,t'\in B_b$ at a typical $b$, ignoring $b$ of degree below $n/4$. On the intersection of their visible groups we obtain **two** permutations per group. We claim they can be replaced by two full permutations $\Phi_{b,0},\Phi_{b,1}:X\to Z$ extending the actual matching and respecting all retained groups, with the following properties in mean over the sample.

* Both satisfy
$$
              f(p,b)g(a,\Phi_{b,l}p)=-f(a,b)g(p,\Phi_{b,l}a)       \tag{5}
$$
apart from $o(n^2)$ pairs in mean per $b$.
* The sum of distances $d(g_{\Phi_{b,0}a},g_{\Phi_{b,1}a})$ on the groups is at least the analogous sum for $c_a(t),c_a(t')$ on the sampled intersection, minus $o(n)$ in mean. Here $d$ uses **all** rows. The prescribed choices on the intersection may be kept.

Here is a finite approximation argument. Each group has a state from an alphabet of size at most $24^2$, specifying its two permutations in a fixed ordering. Pad the alphabet by repeating states and partition first by group size so the interpretation of each state is fixed. For each ordered state pair make a matrix indexed by groups $i,j$ whose entry counts the failures of (5) between their rows, over both copies. Entries are in $[0,32]$. For any fixed $\epsilon>0$ these finitely many matrices admit a common partition into $O_\epsilon(1)$ parts, with each matrix within $\epsilon n^2$ in unnormalized cut norm of its block averages. To see this, whenever a rectangle exceeds that tolerance in a residual, refine the partition by both sides of that rectangle. Normalized squared projection energy increases by at least $\epsilon^2$ in the offending matrix by Cauchy–Schwarz. The sum of the energies is bounded solely in terms of the alphabet. This yields the partition independently of $t,t'$ for each $b$.

In every part the size of the sampled intersection differs from one quarter of its size by $o(n)$ in mean over $b,t,t'$, at fixed $\epsilon$. Indeed test $G$ on the fixed set of distinct representative rows of that part, then on the subset retained at $t$ with $t'$ free. The cut estimate is uniform over row sets, and restriction to $B_b$ costs a bounded factor. Thus the sum of absolute size errors over these boundedly many parts is $o(n)$ in mean. Fill the unassigned groups in each part so that for each state its final count differs from four times the sampled count by total $o(n)$ in mean over all parts and states. This is possible by giving up to three further copies of each used state for every sampled occurrence, trimming or filling to the required size. The total adjustment is bounded by the sum of the absolute part-size errors times four.

For block-constant matrices the full failure sum therefore differs from sixteen times the sampled failure sum by $o(n^2)$ in mean. On arbitrary assigned sets each matrix contributes at most $\epsilon n^2$ extra cut error per comparison of the two state classes, for both full and sampled sums. Equation (4) bounds the sampled sum by $o(n^2)$ in mean. Send $\epsilon$ to zero sufficiently slowly. Real-real tests in (5) follow from the angle rule. Real-hole tests hold by the within-group profile bound of §2 for **any** within-group permutation. The remaining holes and symbols are equal in number and may be matched arbitrarily at each $b$, as the total number is $o(n^2)$. This proves (5). The distance assertion follows by keeping the assigned states on the intersection and nonnegativity on the rest.

## 5. Consequence and limitation

In addition suppose $K_3^Y=o(1)$. By [five reversals (5)](five-reversals.md), on a positive proportion of $b$ there exist two full permutations as above, with
$$
       \sum_{a\notin A_b} d(g_{\Phi_{b,0}a},g_{\Phi_{b,1}a})\gg n .
                                                                    \tag{6}
$$
Indeed the independent choices $t,t'$ see both occurrences at a fixed sampled hole with probability bounded below for typical holes, since the number of choices is $n/4+o_{L^1}(n)$. More explicitly the weight per ordered pair of valid choices at each hole in the unrestricted $b,t,t'$ experiment, summing over rows and dividing by $n$, is comparable to $n^{-4}$ at typical $b$. The same holds in the resampling law at eligible holes. Exceptional groups have negligible weight. Use Markov's inequality at a slowly vanishing error tolerance for (5), then select the permutations at each of a linear number of good $b$ with positive gain.

Write $S_b=\Phi_{b,1}^{-1}\Phi_{b,0}$. These permutations have order dividing $12$ since they preserve each group of size at most four and may agree on the unused positions. The same holds for $R_b=\Phi_{b,1}\Phi_{b,0}^{-1}$. On retained inputs $S_b$ preserves the active profiles of rows at $b$ up to vanishing error. The difference
$$
          E_b(x,z)= D(S_b x,z)+D(x,z),\qquad D=1-G
$$
is negligible on the active rows or symbols at $b$. By (5) its mean weight is bounded below on the selected indices, since (5) transfers distances under the two maps by testing against a uniform row. In detail the distance between the columns at $\Phi_{b,0}a$ and $\Phi_{b,1}a$ equals that between the rows at $S_b a$ and $a$ up to $o(1)$ averaged over $a$, by (5) for $\Phi_{b,1}$ and equal marks. The bounded order of the permutations does not imply bounded binary rank of the matrices $E_b$. In particular this alone does not give the rank-one hypothesis (2) of [paired switches](paired-switches.md).

