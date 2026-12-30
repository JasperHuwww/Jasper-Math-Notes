# Local intercalates at the two remaining letters

[PROOF, provisional hand proof] We strengthen [four helpers §9](four-helpers.md) using local intercalates and graph triangle removal. The consequence is an upper bound strictly below one half on the intercalate fraction, even on any positive fraction of the label set. This concerns an odd sign array on a near-full partial Latin table, not a proof of the unrestricted density conjecture.

## 1. Statement

Use $f$ of four helpers §1, and its assumptions of $o(n^2)$ ordinary holes and one odd signing. Put $q_*=1/\sqrt 2$. For any two label sets $A_0,B_0$ of linear size we have
$$
          \limsup \mathbb E_{a\in A_0,s\in B_0} f(a,s)
                             \le q_* .                            \tag{1}
$$
This bounds the actual intercalate fraction on a rectangle, including contributions from pairs far below one. More strongly, for any linear set $V$ of labels,
$$
          \limsup \mathbb E_{a,s\in V} f(a,s)
              \le \frac18+\frac1{2\sqrt2}=0.478553\ldots .          \tag{2}
$$
In particular $\limsup 4I/n^3$ satisfies (2) for the total number $I$ of intercalates.

Use the dichotomy of [odd row sums §5](ramsey/odd-row-sums.md) to choose $\theta_n\downarrow0$ slowly enough that the symmetric graph $G$ on labels given by $f\ge1-\theta_n$ satisfies
$$
                    f\le 1/4+(3/4)G+o_{L^1}(1).
$$
For (2) we also use the vanishing triangle density of $G$ by [triangle overlap §§1–3](triangle-overlap.md), which relies on tetrahedron removal. The only other removal input below is ordinary graph triangle removal in §3, in its edge-disjoint triangles form as in [marked octahedra §1](marked-octahedra.md).

## 2. A local restriction on roots

Use the notation of [four returns](four-returns.md). A genuine row rectangle is written in order
$$
                    \begin{array}{c|cc}
                     &z&z'\\\hline
                    x&a&d\\
                    x'&b&c
                    \end{array}
$$
with all four labels different. Its word is $w=abcd$ and $Q$ is the completed action on columns, with sign $v$. Let $B$ be an arbitrary set of size at least $\beta n$ with $\beta>0$ fixed. For the middle letters put
$$
                D_{bc}=B\cap N(b)\cap N(c),\qquad
                D_w=D_{bc}\cap N(a)\cap N(d)
$$
using neighbourhoods in $G$. Write $L(x,a,s)$ for the indicator that row $x$ is in an actual intercalate on $a,s$. For every fixed $\delta,\kappa>0$, only $o(n^4)$ such rectangles satisfy both
$$
 \begin{split}
                 |D_w|&\ge\delta n,\\
     \sum_{s\in D_{bc}} L(x,a,s)L(x,d,s)
                      &>(1/2+\kappa)|D_{bc}|.                    \tag{3}
 \end{split}
$$
We will not require $a,d$ to be near-perfect with the helpers in the second test. Keeping $D_w$ large is a separate hypothesis.

To see the first reduction, start with the row walk closing at $x$ and slide a helper $s\in D_{bc}$ across $w$. At the first edge the interchange is available by $L(x,a,s)=1$. At the last it is available by $L(x,d,s)=1$, since the initial position of that last edge is the $d$-neighbour of $x$ and the intercalate contains both ends. At $b,c$ charge the ordinary high-pair failures at their respective starts. These cost $o(n^5)$ over all rectangles and helpers, by the oriented-edge load of at most $n^2$ per rectangle position. Thus off $o(n^4)$ records in (3), a proportion at least $1/2+\kappa/2$ of $D_{bc}$ send $x$ to genuine fixed columns of $w$ with the same sign as the closed row. At each successful swap the two replacement edges are genuine, so the transported walk is genuine.

We can restrict to $O_\delta(n^3)$ words. Indeed except on $o(n^4)$ records the fixed columns just obtained number at least $\delta n/2$. Moving back by $D_w$ as in [four helpers §5](four-helpers.md) gives $k_w\ge\delta n/2$ for large $n$. Here all letters have $o(n)$ missing edges since $D_w$ is nonempty, and the total swap loss at fixed word over $D_w$ and all vertices is $o(n^2)$. The word bound follows by $\sum k_w\le n^4$.

## 3. No fixed dense set favours either signed return class

Fix ordered $b,c$. Let $J$ be an **arbitrary** set of rows of size at least $\lambda n$, fixed before the choice of $a,d$, where $\lambda>0$ is constant. For words with $|D_w|\ge\delta n$, let $F_w^\sigma$ denote the genuine fixed rows of sign $\sigma$. We claim that for every fixed $\nu>0$, the number of records $(x,w)$ with $b,c$ fixed and
$$
            x\in J\cap F_w^\sigma,\qquad
            |J\cap F_w^\sigma|>(1/2+\nu)|J|                       \tag{4}
$$
is $o(n^2)$ uniformly when $b,c$ have $o(n)$ missing edges and the row and column paths below meet the good-vertex conditions. We detail the error convention since some of the holes need an aggregate charge.

Use only words with $k_w\ge\lambda\nu n$ (automatic in (4)). In every such word discard a row start if more than $o(n)$ helpers from $D_w$ fail to swap across the word there, or if more than $o(n^2)$ two-helper choices from $D_w$ fail in succession there. Uniform tolerances tending to zero slowly suffice by the fixed-word swap error $o(n^2)$ and prefix injectivity. Starting at any retained row in $F_w^\sigma$, all but $o(n^2)$ pairs of helpers in $D_w^2$ lead to genuine fixed rows of the same sign. The number of discarded row records is $o(n^4)$ over **all** middle labels by the word bound. Also impose the first-column conditions of four helpers §4, with the same total discard $o(n^4)$. In particular the walk starting at $z$ is genuine, its visited vertices all have missing degree $o(n)$, and for $y=Qz$,
$$
 \begin{split}
               H(x,z)H(x,y)&=-\sigma v_z,\\
               H(t,z)H(t,y)&=\sigma v_z
                          \quad(t\in F_w^\sigma\text{ except }o(n)).
                                                                    \tag{5}
 \end{split}
$$
All $o$ tolerances here are uniform. The second assertion follows from the paired walks with at most four collision starts and the small missing degrees along the column walk. The exceptional set need not be the same for different words.

For each fixed $z$ there are only $O_{\lambda,\nu}(1)$ possible columns $y$ among the retained records of (4). In fact (5) gives $|\langle 1_J H_z,H_y\rangle|\ge \nu|J|$ for large $n$. The eligible columns are pairwise orthogonal up to $o(n)$ by [four returns (5)](four-returns.md). Taking any fixed $j$ of them, signing to make the inner products positive and applying Cauchy gives $j^2\nu^2|J|^2\le |J|(jn+o(n))$. This bounds the list.

Fix $z,y$ and one value $e=\sigma v_z$. Put $U=\{x:H(x,z)H(x,y)=-e\}$. Every retained row of this type lies in $U$, and its two-helper returns land outside $U$ up to $o(n^2)$ exceptional ordered pairs. Indeed the final row lies in $F_w^\sigma$ off that error, and each exceptional row in (5) has at most $n$ preimages among actual two-helper paths from a fixed row. The sets $D_w$ can vary from row to row.

There can be only $o(n)$ such rows. Otherwise choose a witnessing word at each of linearly many rows $x$ and keep its set $S_x\subseteq D_w$ of successful first helpers, with $|S_x|\ge\delta n-o(n)$. On parts rows, labels, columns put the triangles
$$
                          (x,r,M_r x),\qquad r\in S_x ,
$$
where $M_r$ denotes the matching. They are edge-disjoint by Latin uniqueness. Graph triangle removal gives $\Omega(n^3)$ graph triangles. Each has the form $(x,s,v)$ with $s\in S_x$, $v=M_r x$ for $r\in S_x$, and $v=M_s t$ for a selected row $t\in U$. Thus $r,s$ carry $x$ back to $U$, with at most one triangle per $(x,r,s)$. This contradicts the preceding $o(n^2)$ bound at each row. This argument is uniform over the chosen columns and sign by taking a subsequence in any failure.

For the specified $b,c$, each $x,z$ determines $a,d$ by the actual rectangle. Summing the bounded lists proves the retained $o(n^2)$ claim. In particular for **any bounded list of sets** $J$ per pair $b,c$, only $o(n^4)$ records in total occur in (4), including the earlier discards. The same holds for column starts and sets of columns by transposition with the same word order and the same two middle letters.

## 4. Deducing the local restriction

If (3) fails as an upper restriction, §2 gives $\Omega(n^4)$ retained records. Since only $O_\delta(n^3)$ words occur, on $\Omega(n^3)$ words there are at least $\xi n$ such rows of a common sign $\sigma$, for some fixed $\xi>0$. Denote these rows by $R$ and all genuine fixed columns of that sign by $F$. For the incidence matrix $J_{bc}$ of positions labelled in $D_{bc}$ we have
$$
             \sum_{R\times F} J_{bc}
                \ge (1/2+\kappa/2)|D_{bc}|\,|R| .
$$
For each pair $b,c$ take a bounded partition of the column set, independent of $a,d$, whose column-class averages of $J_{bc}$ have cut error less than $\xi\delta\kappa n^2/8$. The usual energy increment works with just one side partitioned. A violating rectangle refines by its column set, after which the test is measurable with all row information and the new partition, increasing the normalized squared norm by at least $(\xi\delta\kappa/8)^2$.

Consequently on at least one class $J$ of size at least $\lambda n$ we have $|J\cap F|>(1/2+\kappa/4)|J|$. Indeed if $K$ bounds the number of classes take $\lambda<\xi\delta\kappa/(8K)$. The smaller classes cost less than $\xi\delta\kappa n^2/8$ and the total row mass is at most $|D_{bc}|\,|R|$. Each such word now supplies at least $\lambda n/2$ column records of type (4) for a bounded list. This contradicts §3 after transposition and proves (3).

## 5. Choosing a helper set before the edge restriction

Suppose (1) fails by a fixed positive margin. Fix a constant $q_0$ strictly between $q_*$ and the limiting lower bound, passing to a subsequence as needed. We use a one-sided averaging argument so that all row-edge densities retained below have a fixed lower bound **before** the accuracy parameter is chosen.

For a nonempty pool $B\subseteq B_0$ set
$$
         p_a=\mathbb E_{s\in B}G(a,s),\qquad
         q_{xa}=\mathbb E_{s\in B}L(x,a,s).
$$
For any fixed accuracy $\epsilon>0$ there is a pool of size at least $\beta n$ with $\beta>0$ allowed to depend on $\epsilon$, with the following properties.

* For at least $\omega n$ labels $a\in A_0$ we have $\mathbb E_x q_{xa}\ge q_0$, where $\omega>0$ is independent of $\epsilon$.
* For every function $0\le g\le1$ on $B$ we have
$$
     \mathbb E_{a\in A_0}
       \left|\mathbb E_{s\in B}(G(a,s)-p_a)g(s)\right|\le \epsilon .
                                                                    \tag{6}
$$

To see this partition $B_0$ starting with the trivial partition. The energy is the weighted mean of $\mathbb E_{a\in A_0}p_a^2$ over the current pools. In every pool failing (6) split by a level set witnessing failure, which exists by integration and the triangle inequality. This increases the local energy by at least $\epsilon^2$ by Jensen, since the local correlation is a block mass times the change of the block mean. Stop when failing pools have combined relative mass below a fixed small fraction of the margin. The number of parts is bounded in terms of the margin and $\epsilon$. Throw away also pools of sufficiently small relative size with combined mass below the same tolerance. Since $\mathbb E_x q_{xa}=\mathbb E_{s\in B} f(a,s)$, a remaining pool has average above $q_0$ by a fixed positive amount, proving both claims. No regularity of the local indicators $L$ is needed.

The dichotomy of §1 and the linear pool size give $\mathbb E_x q_{xa}\le 1/4+3p_a/4+o(1)$ outside $o(n)$ labels, for fixed accuracy. In particular on the selected labels $p_a\ge p_0$ after removing those exceptions, for some constant $p_0>1/2$ independent of $\epsilon$. Choose $q_1\in(q_*,q_0)$ and choose a small interval width $\tau>0$ with
$$
                  p q_1 > (p+\tau)/\sqrt2\qquad(p\ge p_0).         \tag{7}
$$
Keep a linear set of selected labels with $p_a\in[p,p+\tau]$ by binning. For each of them keep just positions of the label in rows $x$ with $q_{xa}\ge q_1$. These are actual positions and there are at least $(q_0-q_1)n$ per label. Let $M$ be the resulting indicator, of density at least a constant $\gamma>0$ independent of $\epsilon$. All subsequent expectations on positions use the full denominators.

## 6. Counting over the other three edges

From (6), if a label $i\in A_0$ is free and the remaining data are fixed, its factor $G(i,s)$ can be replaced inside the $s$-average by $p_i$, with mean absolute error at most $\epsilon$ over $i$. Here the other factors depending on $s$ must be independent of that free label. Arbitrary restrictions on the records **outside** the absolute value cost nothing.

In particular on all but $O_{p_0}(\epsilon)n^4$ rooted rectangles of $M$ with four distinct labels we have $|D_w|\ge\delta n$ for some $\delta>0$ depending on $\beta,p_0$. Indeed on the triples $(a,b,c),(b,c,d)$ and pair $(b,c)$ replace the common neighbourhood fractions in $B$ by the products of the $p_i$. Each error is $O(\epsilon)$ in mean absolute value with denominator $n^4$, by telescoping over independent labels. Any prescribed three of the four labels cost at most $n$ choices of root, so no independence of the entire word is used. By inclusion-exclusion the fourfold fraction is at least
$$
                        p_b p_c(p_a+p_d-1)
$$
minus the three absolute errors. The displayed quantity is at least $p_0^2(2p_0-1)>0$. Take $\delta=\beta p_0^2(2p_0-1)/2$.

For $s\in B$ write $M_s$ for $M$ restricted by $G(a,s)=1$ at its edge label $a$, and $N_s$ for $M$ restricted by $L(x,a,s)=1$ at that row and label. Use normalized matrix products, averaging over a contracted coordinate, and the mean-square norm over the two free coordinates. Put $C=\|MM^\top\|_2^2\ge\gamma^4$. On the first row of the rectangle test both $N_s$ edges and on the second both $M_s$ edges. By (3) this gives
$$
 \begin{split}
         U=\mathbb E_s\|N_s M_s^\top\|_2^2
             &\le(1/2+\kappa)\,(p+\tau)^2 C
                              +O_{p_0}(\epsilon)+o(1).             \tag{8}
 \end{split}
$$
Indeed on every other genuine rectangle sum the local restriction over $D_{bc}$, then replace the normalized size of this pool by $p_b p_c$ in mean absolute error as above. Repetitions cost $O(1/n)$. The $o(1)$ may depend on all fixed parameters.

Test the same matrices against $MM^\top$. Only **one** edge in each row is now tested against $s$, in the same column $z$. With $a$ on the first and $b$ on the second, replace the $s$-average of $L(x,a,s)G(b,s)$ by $q_{xa} p_b$. The total error is at most $\epsilon$ in units $n^4$. In fact fix $x,a$ and the other column $z'$. The first column is determined and $b$ determines the second row, so (6) applies with $g(s)=L(x,a,s)$. Consequently
$$
       \sqrt{U C}\ \ge\ \mathbb E_s
                 \langle N_s M_s^\top,MM^\top\rangle
                      \ge q_1 p C-\epsilon.                      \tag{9}
$$
Choose $\kappa$ small in (7), then $\epsilon$ sufficiently small in terms of that strict gap and $\gamma,p_0$, and finally take $n$ large. Equations (8) and (9) contradict one another. The dependence of the pool size and $\delta$ on $\epsilon$ does not change $C\ge\gamma^4$. This proves (1).

## 7. The whole-table bound and its hereditary form

On $V$ take the bounded symmetric partition approximating $G$ at cut tolerance $\epsilon$ from [four helpers §9](four-helpers.md). Let $J$ be the block average of $G$, $W$ the block average of $f$. The triangle density of $J$ is at most $3\epsilon+o(1)$ by the input from §1 and the three cut replacements. For each fixed $\tau>0$ the indicator of $J\ge\tau$ therefore has triangle density at most $(3\epsilon+o(1))/\tau^3$. By the common-neighbour count in four helpers §9, its mass is at most $1/2+O(\epsilon/\tau^3)+o(1)$.

Where $J<\tau$ the mean positive excess of $W$ over $1/4+3\tau/4$ is $o(1)$ by the dichotomy. On the other blocks the mean positive excess above $q_*$ is $o(1)$ by (1), since there are boundedly many blocks and any block of nonvanishing mass has two linear sides. Let $n$ tend to infinity and then $\epsilon,\tau$ to zero in that order. This gives (2).

## 8. Verification scope

The [finite checker](code/check_codex_four_returns.py) uses the explicit signed examples in orders 4, 8 and 16 and both orientations. It tests 110400 rooted distinct-label rectangles, including the first-collision sign, 452736 injective load keys at the six paired positions of four returns, and 155904 successful local transports, 48384 of them beyond the four globally perfect interchanges. It also compares the row matrix products in (8) and (9) with entrywise enumeration on 48 restrictions, allowing deleted positions. These checks do not prove the limiting list, removal or energy arguments.

The signed-class estimate §3 and the local test (3) use only helpers coming from $G$ on the two middle labels and a linear common pool on the four labels. They remain valid with the pool $B$ chosen separately at each ordered middle pair. In particular at fixed $b,c$, the finite partition in §4 is not required to work at other middle pairs. Its independence of the two outer labels is essential to the final count in §3.

## 9. Removing the common-neighbour area

Using the full [local triangle conclusion](local-triangles.md) in place of its high-graph special case improves (2) to
$$
             \limsup\mathbb E_{a,s\in V} f(a,s)
                                    \le \frac{1}{2\sqrt2}.          \tag{10}
$$
This is the support-area argument of [signed lists §7](signed-lists.md), now using (1) on the actual fractions. We include the distinction between the two truncations. The graph-of-high-pairs bound of four helpers §8 by itself is another derivation of the earlier signed lists §1, and its numerical consequence in four helpers §9 is weaker than signed lists §7.

Use probability units on $V$. We have $\mathbb E f(a,c)G(a,b)G(b,c)=o(1)$, since on an actual local $ac$ edge the two high edges would complete a local triangle except at most $2\theta_n$ of the time. For $J$ as in §7 and $K=1_{J\ge\tau}$ put $d=\mathbb E K$ and $Z(a,c)=\mathbb E_b K(a,b)K(c,b)$. By two cut replacements and $J\ge\tau K$,
$$
                     \mathbb E f Z\le(2\epsilon+o(1))/\tau^2 .
$$
Thus the region $Z\ge\eta$ costs at most $(2\epsilon+o(1))/(\eta\tau^2)$ in $f$-mass. Its area is at least $d-2\lambda-\eta/\lambda$ by [chord cuts §7](chord-cuts.md). Indeed on vertices of degree $d_a\ge\lambda$ integrate $Z(a,c)/d_a$. Its integral is at least $d-2\lambda$ by restricting $b$ also to degree at least $\lambda$ and symmetrizing $d_b/d_a$ on edges. The ratio is at most one, and at most $\eta/\lambda$ on $Z<\eta$. The intersection of $Z\ge\eta$ with $K=1$ has area at most $(3\epsilon+o(1))/(\eta\tau^3)$ by §7.

On $K=1$ use (1). On $K=0,Z<\eta$ use $W\le1/4+3\tau/4$ in mean positive excess. Both sets are unions of blocks of the same partition. Therefore, sending $n$ to infinity, then $\epsilon,\eta,\lambda,\tau$ to zero in that order, the upper bound is at most
$$
                         \max_{0\le d\le1/2}
                       \{q_* d+(1-2d)/4\}=q_*/2.
$$
This establishes (10) without a metric group inverse theorem. For a stronger qualitative conclusion with additional inputs see [intercalate trace](intercalate-trace.md).
