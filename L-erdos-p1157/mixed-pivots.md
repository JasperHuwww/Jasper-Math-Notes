# Two symbol matchings exclude active agreement

[PROOF, provisional hand draft for audit] Adopt the half regime, $N=o(n^2)$ and active agreement in [four options](four-options.md). No other vanishing reversal probability is needed. The input is [finite actions (1)–(2)](finite-actions.md) with $q=4096$ colours. The same proof uses any fixed number $q$ of such choices.

**Main conclusion.** Active agreement is impossible under $N=o(n^2)$ in the half regime. Thus a positive fraction of triangle and active-test records fail agreement. The final diagonal test in §7 and the necessary correction to the rectangle count are due to the parallel Ramsey thread. We must impose $H(i,t)=H(i,u)=1$ on every rectangle used below. This extra condition was missing in the initial version.

## 1. An intermediate counting assertion

For a subfamily $D$ of the actual edges let $d=|D|/n^2$. For $t,u,v,w\in Z$ let $B_D(t,u,v,w)$ count the ordered rectangles in $D$ with array of symbols
$$
                      \begin{pmatrix}t&v\\u&w\end{pmatrix}.
$$
Allow repetitions. We prove
$$
         \sum_{t,u,v,w} B_D(t,u,v,w)^2
                  \ \ge\ \big(d^8/(128q^2)-o(1)\big)n^5.           \tag{1}
$$
This is uniform in $D$. It forces the octahedron side of [the earlier dichotomy, §3.2](attack-log.md) in every fixed positive-density subfamily. More precisely, among rectangles whose first-column edges have the same colour and whose second column supports both first-column symbols, there are at most **eight** choices for the last symbol given $t,u,v$, after deleting $o(n^4)$ rectangles in total. The lists work at once for every $D$.

We use the original orientation with repeated middle label $j\in Y$ in the first column and $i\in Y$ in the second. The octahedron here is an ordered pair of rectangles with the same four-symbol array. No external inverse theorem is used. We will use the multiplicity of the **specified arrays** in the proof, not just the numerical lower bound.

## 2. A sign identity with two different symbols

For $t\in Z$ and $H(i,t)=1$ write $x_i^t=T_i t$ for the actual row, $l_i^t$ for the colour of the edge, and $\Phi_i^t=\Phi_{i,l_i^t}$. Define signs
$$
             W_i^t(x,p)=f(x,i)g(p,\Phi_i^t x).
$$
They are skew in $x,p$ up to the errors of (2) in the cited note. They can be switched from $t$ to $u$ at no cost when the two colours agree, or when $F(x,i)=1$. They can also be switched when $F(p,i)=1$ after applying skew twice.

For an actual pair at $t$ put
$$
            v_{ij}^t=\Phi_i^t x_j^t=\Phi_j^t x_i^t .
$$
This equality holds outside $o(n^3)$ choices of $t,i,j$. Indeed when $F(x_j^t,i)=1$ the first entry is real and the second is predicted by (1) of the cited note on the triangle having middle edge $(x_j^t,j,t)$ and third edge $(x_j^t,i,v_{ij}^t)$. The other orientation interchanges $i,j$. The ordinary angle rule handles all but $o(n^3)$ pairs and ensures the signs of the two marks are opposite. Thus for all $p$ on the retained pairs,
$$
             W_i^t(x_j^t,p)=-W_j^t(x_i^t,p).                      \tag{2}
$$

Now take $t,u,i,j,k$ with all three labels $i,j,k$ present at both symbols. Assume
$$
 \begin{array}{ll}
  l_j^t=l_j^u\ \text{or}\ F(x_i^t,j)=1,\\
  l_k^t=l_k^u\ \text{or}\ F(x_i^t,k)=1\ \text{or}\ F(x_j^u,k)=1,\\
  l_i^t=l_i^u\ \text{or}\ F(x_j^u,i)=1.
 \end{array}                                                       \tag{3}
$$
Then, with $o(n^5)$ exceptions,
$$
  f(x_j^t,i)g(x_k^u,v_{ij}^t)
                  = f(x_j^u,i)g(x_k^t,v_{ij}^u).                 \tag{4}
$$
The calculation is
$$
 \begin{aligned}
   W_i^t(x_j^t,x_k^u)
      &=-W_j^t(x_i^t,x_k^u)= W_j^u(x_k^u,x_i^t)\\
      &=-W_k^u(x_j^u,x_i^t)= W_k^t(x_i^t,x_j^u)\\
      &=-W_i^t(x_k^t,x_j^u)= W_i^u(x_j^u,x_k^t).
 \end{aligned}
$$
In each line the first equality is (2) and the second uses skew and (3). For skew the three middle-label indices are distinct formal variables. At fixed $t,u$ the two rows come from the two other labels by separate partial injections. The tested colour may be selected adaptively since the sum of errors over the fixed list of colours is $o(n^3)$. This costs $o(n^5)$ overall. An exception in (2) leaves at most $n^2$ choices. This explains the error even with the two different matching symbols.

## 3. Bounding the possibilities on a restricted set of tests

Keep the rectangles of §1 with first-column colours equal and $H(i,t)=H(i,u)=1$. For each,
$$
   F(x_j^t,i)=F(x_j^u,i)=1,\qquad v=v_{ij}^t,\quad w=v_{ij}^u .
$$
Let
$$
 K_{tu}=\{k:H(k,t)H(k,u)=1\},\qquad
 J_{tu}=\{k\in K_{tu}:l_k^t=l_k^u\}.
$$
The first and third lines of (3) hold. Thus
$$
                   g(x_k^u,v)=g(x_k^t,w)                         \tag{5}
$$
on the tests in $J_{tu}$ up to $o(n^5)$ total failures. A fixed $t,u,i,j$ determines the rectangle. Further, for fixed $t,u,v$ the pairs $i,j$ giving that value form a matching. Indeed $j$ determines $x_j^t$ and hence $i$ by $v$, and $i$ determines $x_j^t$ and then $j$. The same statement holds with $w$ in place of $v$.

We give the small-ball argument explicitly. At fixed $t,u$ take any $L\subseteq K_{tu}$ of size $\ge\delta n$ for fixed $\delta>0$, chosen independently of $v,w$. For all but $o_\delta(n)$ symbols $w$ the number of $y$ with $T_y w$ defined and in $X_L=\{x_k^t:k\in L\}$ is
$$
             \sum_{x\in X_L}G(x,w)=|L|/2+o(n)
$$
by cut discrepancy, with a uniform vanishing tolerance. The exceptions cost $o_\delta(n^4)$ rectangles over $t,u$ by the matching property. Delete also $o(n)$ symbols so that every two distinct remaining ones have only $o(n)$ both-positive angles at a common $y$, uniformly, as in [four options §1](four-options.md).

For fixed $t,u,v$, consider any symbols $w$ left for which (5) holds on $L$ except $o(n)$ errors, uniformly. Their sets of $y$ above have pairwise intersection $o(n)$. On a common $y$ the two crossed signs would be positive except when one of the tested rows lies in the difference set of their profiles on $X_L$. Each such row costs at most one $y$ per symbol by linearity. Consequently only $O_\delta(1)$ symbols are possible, by taking a fixed number greater than $2/\delta$ in the two-term inclusion-exclusion bound.

With $L=J_{tu}$, discard temporarily $|J_{tu}|<\delta n$. These pairs cost at most $\delta n^4$ rectangles, since $j\in J_{tu}$. On the other pairs apply the argument with a common vanishing tolerance for the errors in (5), using Markov. This gives a bounded number of possibilities at each $t,u,v$ after the stated losses, for each fixed $\delta$.


## 4. Extending to every common test up to vanishing error

For fixed $\delta$, group the retained rectangles by $t,u,v,w$. For each such group let $I$ be the set of its $i$ indices, in bijection with the rectangles by §3. Let $B\subset K_{tu}$ be the tests where (5) fails. This set is independent of the chosen $i,j$ in the group. By the second line of (3), every $i\in I$ and $k\in B$ satisfying $F(x_i^t,k)=1$ incurs an error of (4). Their number is
$$
                          |I|\,|B|/2+o(n^2)
$$
uniformly by cut discrepancy of $F$ and injectivity in $i$. There are just $O_\delta(n^3)$ groups. The total cost in (4) is $o(n^5)$, so $\sum |I|\,|B|=o_\delta(n^5)$. Restoring all discarded rectangles costs at most $(\delta+o_\delta(1))n^5$. Letting $\delta$ decrease to zero proves
$$
        \sum_{\substack{\text{rectangles with }l_j^t=l_j^u\\ H(i,t)=H(i,u)=1}}
            \#\{k\in K_{tu}:g(x_k^u,v)\ne g(x_k^t,w)\}=o(n^5).   \tag{6}
$$
This avoids any lower bound on the number of representations of an individual array.

Now use §3 once more with $L=K_{tu}$. Its size is $n/4+o(n)$ except on $o(n^2)$ pairs by the common-neighbour bound in $H$. Delete rectangles with atypical $t,u$ and impose one vanishing tolerance in (6). The resulting sets of activating $y$ for candidate symbols have size $n/8+o(n)$ and pair intersections $o(n)$. Nine different symbols would have union larger than $n$. This proves the claimed eight-element lists. All deletions have been made in the original family, prior to choosing any subfamily $D$.

## 5. Counting

For fixed $j,i$ let $m_{ji}$ count rows $x$ at which both positions in $D$ are occupied **and** $H(i,P_j x)=1$. With $I_x$ and $Z_x$ the incident middle labels and symbols at $x$ in $D$, the exact sum is
$$
 \sum_{j,i}m_{ji}=\sum_x\sum_{i\in I_x,t\in Z_x} H(i,t)
   =\frac12\sum_x |I_x|^2+o(n^3)\ge(d^2/2-o(1))n^3 .
$$
Here $j\mapsto P_j x$ bijects $I_x$ onto $Z_x$, and the cut estimate on the **original** $H$ is uniform over these rectangles, independently of $D$. The count of rectangles in $D$ with equal first-column colours and both supports at $i$ is at least
$$
              \frac1q\sum_{j,i}m_{ji}^2\ge(d^4/(4q)-o(1))n^4.
$$
Use Cauchy–Schwarz first on the sizes of the colour classes of these rows at $j$, then over $j,i$. Discarding $o(n^4)$ leaves this count up to the stated error and at most $8n^3$ arrays of labels. A final application of Cauchy–Schwarz proves (1).

One may count only proper pairs of rectangles on four distinct rows, four distinct columns and four distinct symbols at cost $O(n^4)$. A degenerate single rectangle has at most $O(n^3)$ choices, including coincidences of opposite symbols by linearity. With the array fixed a second rectangle has at most $n$ choices, since its first row recovers the first and second columns and then the second row. If a row or column is shared with the first rectangle there are only $O(1)$ choices for the second by the same recovery with that coordinate specified.

## 6. A second sign

The proof through §4 also works for the opposite orientation
$$
             F(x_j^t,i)=0,\qquad F(x_j^u,i)=1
$$
with $v$ supplied by the actual position at $x_i^t,j$ and $w$ by that at $x_j^u,i$. The ordinary angle rule costs $o(n^4)$ exceptions. The first and third lines of (3) now hold by actual incidence alone. The transfer sign in (5) is **negative**. At a fixed $t,u$ the representations of a given $v$ still form a matching between $i,j$ by decoding the real edge, and so do the representations of any $w$. Thus (6) with a negative sign holds on these records whenever $j\in J_{tu}$, or more generally after restricting to $|J_{tu}|\ge\delta n$ for any fixed $\delta>0$. Each of these alternatives has at most eight possible $w$ for given $t,u,v$ after negligible deletions. When both positive and negative transfers are imposed for the same $t,u,v$, their lists are disjoint up to the deletions because $|K_{tu}|=n/4+o(n)$.

The equal-colour condition in the positive transfer cannot be dropped by this argument. In particular these estimates do not show that the full partial Latin square satisfies the quadrangle criterion or that its surviving choices are unique.


## 7. The actual angle gives the opposite sign

Apply §5 with $D=E$. There are $\Omega(n^4)$ eligible rectangles. On each one the two actual edges in the second column are
$$
                     (x_j^t,i,v),\qquad (x_j^u,i,w).
$$
Hence outside $o(n^4)$ such rectangles the angle at $i$ gives
$$
                   g(x_j^u,v)=-g(x_j^t,w).                        \tag{7}
$$
Indeed an exceptional angle has at most $n$ choices of $j$, which then specifies $t,u$. Degenerate rectangles cost $O(n^3)$ as in §5. But (7) says precisely that the test $k=j$ fails in (5).

It would be invalid to insert $k=j$ directly into a statement with $o(n^5)$ exceptions. Instead use the retained arrays of §4. There are at most $8n^3$ of them. At each array the exceptional $k$ in (5) form a **single set** of size $o(n)$ at a common tolerance. Every retained rectangle with that array and (7) uses a different exceptional $k$, since $j$ determines $x_j^t,x_j^u$ and then $i$ by $v$. Thus only $o(n^4)$ retained rectangles satisfy (7), a contradiction.

Equivalently one can stop at §3. Choose fixed $\delta$ smaller than half the density of eligible rectangles in §5. The remaining arrays number $O_\delta(n^3)$ with $o(n)$ failures on $J_{tu}$ per array, and $j\in J_{tu}$ because its real edges have equal colour. Alternatively two rectangles on the same array satisfying (7) give different failing tests for each other. In that proof the sum of squares is bounded by the total number of failures on $J_{tu}$ after discarding the rectangles violating (7).

Consequently for a uniform triangle and a uniform active row $p\in A_b$ one has
$$
         \liminf_n\Pr\big(g(p,c)\ne g(a,P_b p)\big)>0              \tag{8}
$$
in the half regime with $N=o(n^2)$. If the liminf were zero a subsequence would satisfy active agreement. Therefore if also $K_3^Y=o(1)$, a positive proportion of triangles must have sublinear multiplicity (on some scale $m\le M_n=o(n)$), by [reverse words (18)](reverse-words.md). In fact on a positive proportion their $Q_Y$ is below $1$ by a fixed amount, forcing the same assertion by taking a sufficiently slow diagonal. This excludes the all-linear alternative only. It does not settle the intermediate-correlation case or the general density question.

