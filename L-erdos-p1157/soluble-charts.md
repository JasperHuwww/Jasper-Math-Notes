# Commuting directions in a metric product chart

[PROOF, provisional hand proof, uses density Hales–Jewett] We work at **arbitrary positive density**. The tolerance in this note tends to zero. The result at fixed tolerance in [quotient predictions](quotient-predictions.md) has different hypotheses.

## 1. Statement

Let $A$ be a partial Latin table on three sets of order at most $n$, with at least $\delta n^2$ cells for a fixed $\delta>0$. Suppose there are coordinates in a group with bi-invariant metric such that
$$
          \operatorname{dist}(X_x Z_z,Y_i)\le\epsilon_n=o(1)
                          \qquad ((x,i,z)\in A),                   \tag{1}
$$
with separation at least one within each part. The group may vary with $n$, and can be infinite. Count unordered four-element subsets of $A$ with at most seven vertices. Write $N_A$ for this count.

**Claim.** If the derived length of the groups is bounded then
$$
                              N_A/n^2\longrightarrow\infty .       \tag{2}
$$
In fact the four cells can be required to form a rectangle of rows and symbols with equal labels on one diagonal. No obstruction on the opposite diagonal is imposed. One may prescribe any of the three parts as the label part by rearranging (1). The claim applies to every positive-density restriction, hence to a largest colour class for a fixed finite palette. It is not necessary to know how the cardinality of a finite model group compares to $n$.

The proof first finds a normalized row set $R$ of order comparable to $n$ whose bounded products admit small covers. Let $B=R\cup R^{-1}\cup\{1\}$. In **any** model group it suffices to find in some fixed $B^k$ a set $S$ of size tending to infinity with fixed positive separation and
$$
           \max_{s,t\in S}\operatorname{dist}(st,ts)=o(1).        \tag{3}
$$
In this case the proof gives $\gg n^2 |S|$ rectangles, with constants allowed to depend on the fixed parameters. For (2) we establish this condition on a further subsequence of every subsequence. In §6 we give a version using approximate identities instead of a bound on derived length.

We use the empirical averaging and word method in [metric, covers and directions](ramsey/metric.tex). Here the normalization of the initial products, the order in the sampling step and the use of a possibly very small set of commuting directions are important. Only the directions need to commute with one another. They need no commutation property with arbitrary row and column coordinates.

## 2. A normalized set with covers of all fixed powers

In what follows a cover of order $O_j(n)$ means at most $C_{\delta,j} n$ balls of radius $o(1)$ for fixed $j$. Replacing a centre by a point covered there at most doubles the radius. Identify rows with their coordinates, and likewise on the two other axes.

Discard rows of degree less than $\delta n/2$. Call two surviving rows poor if they share fewer than $\xi n$ symbols. Over the symbol neighbourhoods the total number of ordered poor pairs, counted with multiplicity, is at most $\xi n^3$. Neighbourhoods of size at least $\delta n/4$ account for at least $\delta n^2/4$ incidences. Thus, for sufficiently small $\xi=\xi(\delta)>0$, some such neighbourhood of size $a$ contains at most $a^2/8$ ordered poor pairs. Keep its rows having at most $a/4$ poor partners within that neighbourhood. Write $U$ for the resulting set, of size at least $a/2$.

Any two rows $x,y\in U$ have $\gg_\delta n^3$ length-four walks between them through the row-symbol graph of $A$. Choose a middle row of the old neighbourhood good with both, then the two symbols. The four cell labels in traversal order $i_1,i_2,i_3,i_4$ satisfy
$$
             xy^{-1}\simeq_{4\epsilon_n}Y_{i_1}Y_{i_2}^{-1}
                                           Y_{i_3}Y_{i_4}^{-1}.
$$
Here and below $\simeq_b$ denotes distance at most $b$. With the first row fixed the four labels recover the walk. Thus a maximal list of values $xy^{-1}$ at pairwise distances greater than $8\epsilon_n$ has disjoint lists of label quadruples and size $O_\delta(n)$. This covers $UU^{-1}$.

We need **inner** differences as well. Assign each ordered pair to one of these centres. Cauchy gives $\gg_\delta n^3$ coincidences
$$
           ab^{-1}\simeq_{16\epsilon_n} a'b'^{-1},
       \quad\text{equivalently}\quad
           (a')^{-1}a\simeq_{16\epsilon_n}(b')^{-1}b .
$$
For each $a',a$ there are at most $n$ choices on the right for large $n$, by separation. Consequently for some fixed $a_*\in U$ there are $\gg_\delta n$ partners $a\in U$ for which $r=a_*^{-1}a$ has $\gg_\delta n$ representations to this accuracy by $x^{-1}y$ with $x,y\in U$. Let $R$ consist of these $r$. Multiply all row and label coordinates on the left by $a_*^{-1}$. This preserves (1) and the separation. In the covering argument retain $U$ in its old coordinates.

Every element of $B$ has $\gg_\delta n$ such representations, using the reversed pairs or the identity pairs if needed. For a fixed product of $j$ such elements choose their representations independently. Record the two endpoints $x_1,y_j$ and the $j-1$ centres for
$$
                y_1x_2^{-1},\ y_2x_3^{-1},\ \ldots,\
                y_{j-1}x_j^{-1}.
$$
The word is approximated to $O_j(\epsilon_n)$ by $x_1^{-1}$, the ordered product of those centres, and $y_j$ in that order. The record recovers all choices for **the fixed factors**. From $x_1$ obtain $y_1$ by the first factor, then $x_2$ by the first centre, and continue by separation. There are $\gg_{\delta,j} n^j$ records per word from a total of $O_{\delta,j}(n^{j+1})$. A maximal separated list as above gives the desired order $O_j(n)$ cover of $B^j$.

The rows $R$ retain their original degrees. Restrict to symbols $z$ having at least $\delta |R|/4$ incident rows in $R$. Write $Z$ for their coordinates and $A_0$ for the retained cells. We have $|A_0|\gg_\delta n^2$. A maximal selection $P\subset Z$ whose label sets on $R$ are pairwise disjoint has bounded size. Sharing a label means $r z\simeq_{2\epsilon_n}r' z_0$ with $z_0\in P$. Therefore
$$
         Z\subseteq (B^2 P)_{2\epsilon_n},                        \tag{4}
$$
where a subscript on a set denotes its closed neighbourhood. The location of $P$ on the right is useful.

## 3. Uniform covers for long words from a smaller set

Fix $k$ and take $S\subseteq B^k$ as above. For every fixed positive integer $p$ there is $T\subseteq S$ with $|T|\gg_{\delta,k,p}|S|$ such that
$$
                     (TT^{-1})^p\subseteq (B^4)_{\lambda_n},
              \qquad \lambda_n=\sqrt{\epsilon_n}+1/n.           \tag{5}
$$
The proof here does not use (3). It also works if $S$ has only one element. All sets $S$ used below are finite. Our final covers of $R(TT^{-1})^p$ and $(TT^{-1})^p Z$ use at most $C_\delta n$ balls each, with **the same constant for all fixed $p$**, by the covers of $B^5,B^6$ and (4). The radii tend to zero for each fixed $p$.

Define
$$
 f(z)=(1-\operatorname{dist}(z,R^{-1}R)/\lambda_n)_+,
          \qquad h(z)=\mathbb E_{a\in R} f(a^{-1}z).
$$
Then $h=1$ on $R$. For an independent uniform list $\mathbf a$ of length $l$ in $R$ let $h_{\mathbf a}$ be the empirical mean. On a net of order $O_{2kp+1}(n)$ and radius $O_{k,p}(\epsilon_n)$ covering $B^{2kp+1}$, the expected sum of squared deviations from $h$ is at most the net size divided by $l$. Thus at least half the lists have at most twice this bound. For each such list and **all** $u\in B^{2kp}$,
$$
        \mathbb E_{a\in R}|h_{\mathbf a}(ua)-h(ua)|
                 \ \le\ \sqrt{2C_{\delta,2kp+1} n/(l|R|)}
                      +O_{k,p}(\epsilon_n/\lambda_n).
$$
Indeed $uR$ is one-separated and so chooses distinct net points. Use Cauchy and the $1/\lambda_n$ Lipschitz bounds. Choose $l$ large enough that this is at most $1/(10p)$ for large $n$.

For each good list and $t\in S$ record the net points covering $t^{-1} a_i$ in $B^{k+1}$. Given the record and $t$ all $a_i$ are unique. Thus some record works for $\gg_{\delta,k,p}|S|$ distinct $t$. Use these as $T$, with the associated lists $\mathbf a(t)$. For $t,t'\in T$ we have uniformly in $z$
$$
           h_{\mathbf a(t')}(t't^{-1} z)
                       = h_{\mathbf a(t)}(z)+O_k(\epsilon_n/\lambda_n).
$$
This follows by comparing $t'^{-1}a_i(t')$ with $t^{-1}a_i(t)$ and inverting. Start at a uniform $a\in R$ and successively multiply on the left by any $p$ such differences. Each intermediate multiplier belongs to $B^{2kp}$. Comparing $h$ with the corresponding list at both ends of each step gives
$\mathbb E_{a\in R}|h(u a)-1|\le1/5+o(1)$ for the final multiplier $u$. In particular $h(ua)>0$ for some $a$, whence $ua$ is within $\lambda_n$ of $R R^{-1} R$. This proves (5).

## 4. A square with many possible steps

Use the [density Hales–Jewett theorem, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2) with the four-letter alphabet $\{0,1\}^2$. The word length $p$ will depend only on $\delta$. Use $T$ from (5) at this length and fix $t_0\in T$. Choose $t_1,\ldots,t_p$ independently and uniformly in $T$. For a binary vector $u$ put
$$
                   H(u)=\prod_{\ell=1}^p (t_\ell t_0^{-1})^{u_\ell}
$$
in increasing order. For every cell of $A_0$ with normalized row $r$ and symbol $z$, and every word $(u,v)$, assign
$$
                        r H(u)^{-1},\qquad H(v)^{-1} z
$$
to the two covers after (5). Inverses cause no change of the covered sets since $TT^{-1}$ is symmetric. For fixed word and pair of centres there is at most one assigned cell by separation. Mark the word at that pair if there is such an assignment.

The number of marks summed over pairs of centres is $4^p |A_0|$ for **every** generator choice. Since there are at most $C_\delta^2 n^2$ pairs, at least $c_\delta n^2$ pairs have word density at least $c_\delta$ for a common positive $c_\delta$ independent of $p$. Fix $p$ using the density theorem at this lower bound. Each such pair has a combinatorial line. Write $(u_0,v_0),(u_0,v_1),(u_1,v_0),(u_1,v_1)$ for its four words, with the same nonempty wildcard positions in both coordinates.

At a fixed pair of centres $L,R'$ these four marks give rows and symbols within $o(1)$ of
$$
                  L H(u_i),\qquad H(v_j) R' \qquad(i,j=0,1).
$$
Each row depends only on $i$ and each symbol only on $j$ by separation. By (3), for fixed $p$ we can reorder any bounded product of the generators and inverses at cost $o(1)$, by successive adjacent swaps and bi-invariance. The two words $H(u_0)H(v_1)$ and $H(u_1)H(v_0)$ have the same factors with multiplicities. Therefore the labels on these opposite corners coincide by (1) and separation. This argument never commutes a generator through $L$ or $R'$.

To count distinct squares, fix a prospective line and expose all but one unprimed generator $t_\ell$ at a wildcard position. The probability of a repeated row **anywhere** on that line is $O(1/|T|)$. Indeed it requires $H(u_1)$ and $H(u_0)$ within twice the covering radius, and $t_\ell$ occurs exactly once in $H(u_1)$ and never in $H(u_0)$. The same holds for columns. A union bound over the bounded number of lines leaves $\gg_\delta n^2$ nondegenerate line occurrences in expectation.

Conversely, for given ordered cells and a fixed line the first corner determines its two assigned centres independently of $t_\ell$, using a fixed assignment rule for each cover. The second row determines at most one $t_\ell$ by the same separation test. Hence the expected number of these occurrences is at most $O_\delta(N_A/|T|)$ by the bounded number of orders and lines. We conclude $N_A\gg_{\delta,k} n^2 |S|$ as asserted. All uses of positive separation of $S$ are eventual, for sufficiently large $n$.

## 5. Bounded derived length

Here is a short way to obtain (3) without using covers on quotient groups. Suppose we have a growing finite set $V\subseteq B^j$ with fixed positive separation. Consider its commutators
$$
                 W=\{[a,b]=a b a^{-1} b^{-1}: a,b\in V\}
                        \ \subseteq B^{4j}.
$$
Either there is a further subsequence with a growing subset of $W$ at some fixed positive separation, or, for every fixed $\gamma>0$, $W$ has a bounded-size $\gamma$-net. In the second case order $V$ arbitrarily and colour each pair $a<b$ by the net point of $[a,b]$. By the finite Ramsey theorem and then a slow diagonal, there is a growing ordered subset on which all forward commutators have diameter $o(1)$.

For $a<b<c$ in this subset, $[a,c]\simeq_{o(1)}[b,c]$ means that $b^{-1}a$ commutes with $c$ to error $o(1)$. Choose disjoint ordered pairs in successive intervals so that the resulting differences $b^{-1}a$ are separated by a fixed positive constant. To obtain $h$ differences take $h$ consecutive intervals of length $h+1$. In each use the last element as $b$. The $h$ choices of $a$ give differences separated by the original separation, so the fewer than $h$ previous choices cannot forbid all of them at one third of that radius. This allows $h\to\infty$. Each earlier difference nearly commutes with both factors of every later difference. Thus (3) holds in $B^{2j}$.

Start with $V=R$. In the first case move to the separated subset of $W$ and repeat. At depth $d$ the set is in the $d$-th derived subgroup and lies in $B^{4^d}$. A fixed bound on derived length forces the second case after boundedly many steps. On any subsequence with $N_A=O(n^2)$ this contradicts §4. This proves (2).

## 6. Scope and quantifiers

It suffices that the values of the balanced derived word of some fixed depth on the normalized $R$ have bounded covering numbers at each fixed radius. At depth zero the word is one input, and at each new depth it is the commutator of two independent copies of the previous word. Indeed the iteration in §5 stays inside these values. In particular a uniformly $o(1)$ bound on the distance of these word values to the identity suffices. Another example is a subgroup of bounded index and bounded derived length in each model group. Restrict rows to a common left coset and columns to a common right coset retaining positive density, and remove their left and right offsets. Then the normalized rows in §2 belong to the subgroup. The label coordinates need not belong to it.

Equivalently, on a putative bounded-count sequence, for **every** fixed $j$ and separation $\sigma>0$ the cardinality of a $\sigma$-separated family in $B^j$ whose pairwise commutators all have distance at most some $c(j,\sigma)>0$ from the identity is bounded. Otherwise one obtains (3) along a subsequence. The bound can depend on the sequence. In contrast, the values of every fixed derived word on $R$ must contain unbounded separated sets along a further subsequence.

The assumption $\epsilon_n=o(1)$ can be replaced, at fixed $\delta$, derived length and desired lower ratio $N_A/n^2$, by some sufficiently small fixed tolerance by contradiction and diagonalization. The argument does **not** make this tolerance independent of $\delta$. In particular it cannot simply be substituted at the density obtained from [neighbour octahedra §3](neighbour-octahedra.md) by increasing the precision there. This is a sufficient criterion for a dense chart, not a proof of general BES.

## 7. Checks and a second route

[DATA] [Checks](code/check_codex_soluble_charts.py) passed 69,202 word encodings, 2,896 translated sample comparisons, 138,493 commutator quadruples and 39,798 proper squares on four small groups. Reversing the translation order produced 227 disagreements. These checks cover finite identities only.

[Local discretization](local-discretization.md) uses the covers of §2 in a different way to remove the derived-length hypothesis. Sections 3–5 here give a separate proof for growing commuting sets with an explicit linear factor in their size.
