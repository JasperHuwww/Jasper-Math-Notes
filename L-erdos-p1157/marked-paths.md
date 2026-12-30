# Swapping at opposite ends of two marked paths

[PROOF, provisional hand proof] Work in the one-colour half regime $|E|=(1/2+o(1))n^2$, $N=o(n^3)$ as in [reverse words](reverse-words.md). This is an alternative to the last use of the configuration rate in [adaptive triangles §6](adaptive-triangles.md). We use the [two-path count](two-path-count.md) with its three extra host signs. The point of the seventh variable $t$ is that one can certify a swap at either end of a word. We never infer anticommutation on an unrestricted pair of inputs from an identity on one active rectangle.

## 1. Statement

Use $F_E,G_E,H_E$ for host projections and $f,g,h$ for their signs. Put $X_x=g(x,\cdot)$, a function on $Z$, and $Z_t=g(\cdot,t)$, a function on $X$. For a label $b$ let $\Phi_{b,q}:X\to Z$ be a permutation extending the real matching, with a choice $q$ from a bounded nonempty set possibly depending on $b$. On the disjoint sum of the two function spaces define the signed involution
$$
 B_{b,q}|_{L^2(Z)}=V_{b,q},\qquad B_{b,q}|_{L^2(X)}=V_{b,q}^*,
 \qquad (V_{b,q}v)(p)=-f(p,b)v(\Phi_{b,q}p).
$$
Hence the underlying vertex permutation interchanges $p,\Phi_{b,q}p$ with the same sign on both. Write $\simeq$ for an $o(1)$ probability of unequal signs in the indicated full normalization, including a uniform independent test coordinate in vector statements.

**Claim.** On a set $J$ of $\Omega(n)$ labels the following requirements are impossible together.

* All branches have signed transport
$$
                V_{b,q} X_x\simeq f(x,b) Z_{\Phi_{b,q}x}             \tag{1}
$$
in mean over $b\in J,x$ (sum errors over the boundedly many choices).
* Assign a branch $\chi(e)$ to each real edge $e$ with label in $J$. On triangles
$$
       (a,s,u),\quad (y,b,u),\quad (y,s,c)
$$
with all three outer pairs missing and $b\in J$, one has
$$
                   V_{b,\chi(y,b,u)} X_a\simeq -Z_c                 \tag{2}
$$
in full denominator $n^3$ for the triangle. Only the branch of the indicated middle edge is used. It is enough to require (2) when also $s\in J$.

In (1) substituting the inverse permutation gives the inverse transport $V_{b,q}^* Z_t\simeq h(b,t)X_{\Phi_{b,q}^{-1}t}$. This follows also on any subevent of the original uniform law. With the same cost in (2) we have $V_{b,\chi(y,b,u)}^* Z_c\simeq-X_a$ by applying the inverse. Throughout, individual branch choices can depend on all sampled data. Errors are bounded by summing over choices, with a fixed branch per formal letter throughout each sequence of swaps. We justify one reset between two sequences.

## 2. A swap available from one end

Suppress branch indices. Call a vertex incident to a letter if the corresponding edge is real. Use two different letters $b,d\in J$. There are two sufficient tests at a vertex $p$ of either $X$ or $Z$.

1. Both letters are incident to $p$. Their two edges have one occupied cross by the ordinary angle rule. Add the edge of this cross to obtain a triangle. Require that the letter of its middle edge uses the branch specified by that edge. Here the middle edge is the edge joining the internal row and internal symbol, with its label outer.
2. There is a two-step real walk from $p$ by $b$ then $d$ (or vice versa), with the other letter absent at $p$. Add the third real edge given by the ordinary flip on this pair. Require the prescribed branch on its middle edge. It suffices that both steps use their edge branches.

Outside $o(n^3)$ exceptional choices of the two letters and vertex, a successful test at $x\in X$ gives
$$
           (B_b B_d+B_d B_b) X_x \simeq 0,                         \tag{3}
$$
and a successful test at $t\in Z$ gives the same on $Z_t$. Here (3) means the two summands are opposite. For example take $(x,b,u),(y,d,u)$ real. If $x,d$ is present, let $v=P_d x$ in the host. The triangle has middle edge $(x,b,u)$. One order takes $X_x$ to $Z_u$ to $X_y$, and the other to $Z_v$ to $-X_y$ by (2). If $x,d$ is absent, the cross $y,b$ is present with symbol $v=P_b y$. The middle edge is $(y,d,u)$. The first order is unchanged, and the other takes $X_x$ to $-Z_v$ to $-X_y$. This covers both tests by choosing the occupied cross for the first case. Exchanging the vertex parts proves the other assertion. An ordered angle determines the triangle, with bounded reverse multiplicity. A failed transfer at an actual edge has at most $O(n)$ lifts, and removing non-missing tips costs $o(n^3)$ by the other flips.

The **coordinate** version is also valid. At $t\in Z$ passing either test,
$$
            [(B_b B_d+B_d B_b) X_x](t)=0                          \tag{4}
$$
apart from $o(n^4)$ choices in full units, with the analogous statement at $x$ on $Z_t$. In fact, the two operators on functions of $Z$ are $V_b^*V_d,V_d^*V_b$. At $t$ their sum acting on $X_x$ equals
$$
  h(b,t) f(\Phi_b^{-1}t,d)g(x,\Phi_d\Phi_b^{-1}t)
  +h(d,t) f(\Phi_d^{-1}t,b)g(x,\Phi_b\Phi_d^{-1}t).
$$
By (1) and its inverse these terms agree up to negligible error with the two summands on $Z_t$ in (3) evaluated at $x$, in reversed operator order. This calculation also proves the dual assertion. We use both (3) and (4) in full-denominator error form.

For a word of bounded length with independent formal letters, allowing a letter to occur twice, consider a swap of two **distinct formal** letters. Apply the word to $X_x$ from the right and read the value at a coordinate $t$ from the left (even total length). The input index reached by the suffix is the image of $x$ under the corresponding vertex permutations and the test index reached by the prefix is the image of $t$ in prefix order. A successful test at either of these indices gives a sign change. Indeed transport through the suffix by (1), allowing the common sign, then use (3) or (4). Conditional on all letters both indices are independent uniform before restrictions, since the maps are permutations. Each intermediate (1) is charged in the same way. All assertions remain true for measures dominated by a constant times the joint uniform law of $x,t$ and the formal letters in the word, even if other data are present. Equal values of distinct formal letters cost $o(1)$. No use of (1) on an isolated prescribed diagonal coordinate is implicit here.

## 3. The two paths

Choose a positive-density marked square $L$ consisting of edges on $J$ with one common prescribed branch, called the default (number the choices from one to a fixed bound). Use [two-path count §§1,5](two-path-count.md) with its notation. Thus in units $n^7$ we have positive mass of the following arrays:
$$
\begin{array}{c|cccc|cc}
 &\multicolumn{4}{c|}{\text{rectangle}}&\multicolumn{2}{c}{\text{test}}\\
 1&(x,j,u)&(y,o,u)&(y,i,z)&(x,d,z)&(r,i,t)&(r,o,v)\\
 2&(x,k,u')&(y',o,u')&(y',l,z')&(x,e,z')&(r',l,t)&(r',o,v')
\end{array}
$$
All displayed edges are marked. In addition the following positions are marked:
$$
 (d,t), (e,t), (d,u'), (e,u), (y',j), (i,v'), (k,v').
$$
The first four and last two use the label-symbol shadow. With $w=P_j y'$ and $a=T_i v'$ in the marked square, require in the host
$$
 \begin{split}
   H_E(j,u')=F_E(r',i)=0,\qquad
   F_E(a,k)=H_E(k,u)=F_E(r,l)=H_E(l,w)=1.                        \tag{5}
 \end{split}
$$

Use the default branches for the first sequence of swaps. In the second sequence, at $l$ use the branch of the real edge at $(r,l)$ and at $k$ use the branch of the real edge at $(k,u)$. These positions exist by (5). Every other branch stays at the default.

As in [two independent paths (9)](anticommuting-paths.md), in the counting law just obtained each of
$$
 (x,t,o,d,e),\quad (x,t,o,d,l,k),\quad
 (x,t,o,e,i,j),\quad (x,t,o,i,j,l,k)
$$
is dominated by the uniform law. Each rectangle uses two free input labels, and prescribing its closing label leaves at most $n$ choices, by prescribing the first input label. The extra conditions only delete choices. In particular we may use the swap tests in exactly these four laws, including the repeated $o$ as a single formal variable.

## 4. Word calculation

Write a word for the value on $X_x$ at $t$, omitting the $B$'s. An arrow below costs one minus sign. Expanding a closing letter at the right end, $d\rightsquigarrow i o j$ or $e\rightsquigarrow l o k$, costs no sign by (1) on the real edges of the rectangle. Indeed both vectors in the first expansion are $Z_z$ up to vanishing mean error, and likewise $Z_{z'}$ in the second. For each rectangle the individual edge transfers have the same $n^2$ lift bound as in [two independent paths §4](anticommuting-paths.md). To use the vector equality after a prefix, fix both rectangles first, then the free $t$ still has full-denominator load at most one per value. The prefix permutes the coordinate and there are only boundedly many branch choices even if the choices depend on $t$.

We have $de\to ed$ by the test at $x$. Move $d$ and $e$ past the opposite three-letter word as follows.
$$
\begin{array}{ccccccc}
 d l o k &\to& l d o k &\to& l o d k &\to& l o k d\\
 e i o j &\to& i e o j &\to& i o e j &\to& i o j e .
\end{array}
$$
For the first arrows test at $t$ using the marked incidences with $d,l$ and $e,i$. For the second test at $u'$ and $u$ respectively by the suffix $k$ and $j$, using the marked incidences with $d,o$ and $e,o$. For the last arrows test at $x$. All use default branches.

Expand the rightmost letters. The words $l o k i o j$ and $i o j l o k$ now have **opposite** signs up to negligible error, by the first swap and the two three-swap sequences.

Reset $l,k$ to the second choices of §3. In $i o j l o k$ the rightmost $l o k$ takes $X_x$ to $Z_{z'}$ in either choice by actual transport, with the same error accounting as the expansion. In $l o k i o j$ the leftmost $l o k$ sends the test coordinate through $t,r',v',T_k v'$ using only actual edges. The three scalar factors are the same in either choice, exactly. Thus the opposite signs persist. The reset uses the marked $H(k,v')$ and requires no skew test at a dependent coordinate.

Compare the six-letter words with these fixed new choices by the following two rows:
$$
\begin{array}{ccccccc}
 i o j l o k &\to& i o l j o k &\to& i l o j o k &\to& i l j k\\
 l o k i o j &\to& l o i k o j &\to& l i o k o j &\to& l i k j .
\end{array}                                                       \tag{6}
$$
The last arrows also cancel two adjacent $o$'s, exactly since the operator is an involution.

* The first arrow in the top row tests $j,l$ at $y'$ by the suffix $o k$. Since $H_E(l,w)=1$, the middle is at $y',j$, marked. The next arrow tests $o,l$ at $r$ by the prefix $i$. Both prescribed branches are used by construction. The last arrow tests $j,o$ at $u'$ by the suffix $k$. The walk goes through $y'$ to $w$, both edges marked and $j$ absent at $u'$.
* The first arrow in the bottom row tests $k,i$ at $v'$ by the prefix $l o$. Since $F_E(a,k)=1$, the middle is at $i,v'$, marked. The next arrow tests $o,i$ at $r'$ by the prefix $l$. The walk goes through $v'$ to $a$ and $i$ is absent at $r'$. The last arrow tests $k,o$ at $u$ by the suffix $j$, with both prescribed branches.
* Finally $i l j k\to l i j k\to l i k j$ by testing at $t$ and $x$. Since $F_E(r,l)=H_E(k,u)=1$, the middle edges are at $r,i$ and $x,j$, both marked.

Each row of (6) costs three minus signs. The last comparison costs two, so the two six-letter words must have equal signs. All exceptional sets have negligible mass by §2 and the four projection bounds. Since the retained mass is bounded below and the values are always signs, this is a contradiction.

## 5. A consequence for the two possible column products

Assume $K_3^Y=o(1)$ and the two hypotheses (1)–(2) of [synchronization](ramsey/synchronization.md): agreement on every active test up to vanishing mean error, and, on resampling at an eligible row-label hole, $g_cg_{c'}$ approaches either $1$ or $f_b$ in mean minimum Hamming distance. By §§1–2 there, on a set $J$ of positive label density we have two permutation extensions satisfying (8) there. This is (1) above. Take $\chi(y,b,u)=\lambda_b(u)$ from that note. On a triangle with middle edge $(y,b,u)$, formulas (6)–(7) there give $g_{\Phi_{b,\chi}a}\simeq g_c$. In using (7), the marginal on $a,b$ is bounded in full normalization and there are two branch choices. Equation (1) at the hole gives (2). The claim therefore excludes the two hypotheses together without any further rate on the four-edge count.

Consequently, throughout the half regime with $N=o(n^3)$,
$$
  \min(B_f(r),B_h(r))=o(1),\quad B_g(n/r)=o(1)
       \quad\Longrightarrow\quad\liminf K_3^Y>0.                  \tag{7}
$$
Indeed run [adaptive triangles §6](adaptive-triangles.md) up to the two-product conclusion, prior to the use of paired switches. This part requires no bound on $R=1+N/n^2$ other than the standing half regime. Apply the result above instead. In particular by [two independent paths (1)](anticommuting-paths.md), in the same regime,
$$
       \boxed{\quad\min(B_f(\lceil\sqrt n\rceil),B_h(\lceil\sqrt n\rceil))=o(1)
                \quad\Longrightarrow\quad\liminf K_3^Y>0.\quad}   \tag{8}
$$
This drops $N=O(n^{5/2})$ from (11) there. Conversely if $K_3^Y=o(1)$, **each** adjacent sign must carry a positive fraction of its energy at rank $\lceil\sqrt n\rceil$. These are statements on the unsigned sum of reversals. Neither positivity of both centre signs nor a strict bound below half for the occupancy follows.

## 6. Checks

[DATA] [Finite bookkeeping](code/check_codex_marked_paths.py) checks all 15 swaps by following the indicated prefix or suffix, including the two nondefault branch choices in (6). The symbolic test gives these two edges different branches from the default, so relying only on their default occurrences would fail the check. It also checks the two expansions and the coordinate path used at the reset. On 45 small partially marked Latin tables it enumerated 64,565 single paths, 1,671,567 pairs before crossing, 1,413,596 pairs after crossing and 1,014 with (7) of the counting lemma. The code checks the four projection bounds, changes of variables and the signs with flip errors retained. It does not test the asymptotic removal or compactness arguments.

## 7. A single partially valid branch

[JOINT PROOF, provisional] The following simplification of the reset is due to the parallel Ramsey thread. Assume $K_3^Y=o(1)$. It is enough to have **one** permutation per label on $J$ satisfying (1), and (2) just when the middle edge belongs to some positive-density mark $L$ on $J$. No validity of a second branch is needed.

Indeed keep the word calculation with this one branch and omit the reset. In addition to (5),
$$
                 H_E(o,w)=1,\qquad F_E(a,o)=1
$$
up to negligible mass. Flip at $y'$ with $j,o$ using $H_E(j,u')=0$, and at $v'$ with $i,o$ using $F_E(r',i)=0$. These charged angles have at most $O(n^4)$ lifts by the last law in §3 and the permutations through the prefix or suffix. When the two ends of a swap are incident to both letters, the swap works at that scalar test by [reverse words (3)](reverse-words.md): both actual crosses have opposite signs outside $o(n^4)$ exceptions by the unsigned count and the two marginal cut tests. After applying (1) on the first step, evaluation of the two orders on the reached input and coordinate gives minus the corresponding real cross sign in each order. The same full-denominator domination argument as in §2 applies.

Use this for the top middle arrow of (6), swapping $o,l$ between $r$ and $w$. The four required incidences hold by (5), the extra flip above and the real edge at $r,o$. In the bottom row use instead
$$
       l o k i o j\ \to\ l o i k o j\ \to\ l o i o k j\ \to\ l i k j .
$$
The second arrow swaps $k,o$ between $a$ and $u$, again with all four incidences present. The last arrow swaps $o,i$ at $r'$ as before, then cancels $oo$. All the other middle edges used by (2) in the calculation are in $L$, including at the first arrow of each row and the final two swaps. This proves the strengthening.

**Localization.** [Square synchronization](square-synchronization.md) collapses the two alternatives to a single branch using two different ways of sharing a coordinate. It needs only $K(S)=o(1)$ on a dense square, and uses no separate active-agreement hypothesis.
