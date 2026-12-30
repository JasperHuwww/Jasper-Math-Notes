# Two ways to share an internal coordinate

**Later result.** [Weighted descent (12)](weighted-descent.md) gives a positive unsigned count on every dense label square at $N=O(n^2(\log n)^C)$ for fixed $C$. Its last step uses [finite options (2)](finite-options.md).

[PROOF, provisional hand proof] The following localizes [two paths](anticommuting-paths.md) and [marked paths](marked-paths.md) to an arbitrary dense square of labels. It also simplifies the latter application by synchronizing first at a shared internal label and then at a shared internal symbol. We use both skew identities from the parallel [local completion §4](ramsey/local-completion.md) and [one branch](ramsey/one-branch.md), and the convention of [synchronization §1](ramsey/synchronization.md) for comparing the two possible column products. A label graph with edges only between two different parts is not included in this argument.

## 1. Statement

Let $E\subset X\times Y\times Z$ satisfy the half regime with $N=o(n^3)$ as in [reverse words](reverse-words.md). Use its notation $F,G,H$ for the three shadows and $f,g,h$ for their signs. Fix any moving $S\subset Y$ with $|S|/n=\rho\ge\rho_0>0$. Use full denominators throughout. Restrict the sum in [reverse words (3)](reverse-words.md) to $b,s\in S$, calling it $K(S)$. Let $B_J(r)$ be the sum of the first $\lceil r\rceil$ squared singular values of $J/n$. Define
$$
             b_S(r)=\min(B_{f1_S}(r),B_{h^\top1_S}(r))
$$
by zeroing the columns outside $S$. We prove
$$
 \begin{split}
 K(S)=o(1),\quad b_S(r)=o(1)&\ \Longrightarrow\ B_g(r)=o(1),\\
 b_S(r)=o(1),\quad B_g(n/r)=o(1)&\ \Longrightarrow\ \liminf K(S)>0
 \qquad(1\le r\le n).
 \end{split}                                                       \tag{1}
$$
In particular $b_S(\sqrt n)=o(1)$ suffices for $\liminf K(S)>0$. If one full adjacent head at that scale tends to zero then this holds uniformly over all $S$ of density at least $\rho_0$, since restricting columns cannot increase singular values. The proof of the second assertion will use the abstract marked-path obstruction only for **one** branch on $S$.

Write $P_s x=t$ and $T_s t=x$ at a real edge $(x,s,t)$. Throughout a contrary subsequence assume $K(S)=o(1)$. The two active tests of [reverse words (6)](reverse-words.md) hold on the list
$$
      (a,s,t),(r,b,t),(r,s,c),\qquad b,s\in S,\qquad
                   F(a,b)=G(a,c)=H(b,c)=0.                        \tag{2}
$$
This follows as in [adaptive triangles §7](adaptive-triangles.md), since the cut on $G$ balances the single crosses uniformly over each fixed label pair. Thus for $s,j\in S$ and $x,t$ with both labels incident to both vertices,
$$
            g(T_s t,P_j x)=-g(T_j t,P_s x)                        \tag{3}
$$
outside $o(n^4)$ choices. The two orders have the same joint constraint on their labels.

## 2. Domains and coverage

Let $A_b=\{x:F(x,b)=1\}$. For a hole $a\notin A_b$ write $a\in I_{bs}$ if it gives (2) at the indicated $b,s$, and then write $c_a(s)$ for its symbol $c$, suppressing $b$. Up to $o(n^3)$ errors this membership is exactly
$$
           (1-F(a,b))F(a,s)H(b,P_s a)=1.                          \tag{4}
$$
Indeed $t$ and $r$ are then determined. The flip at $t$ provides the edge at $r,s$ and the other flips give the remaining holes, with at most bounded lifts of each error. Dually $b,c$ and $s$ determine $a$ if present.

For all but $o(n^2)$ hole pairs $a,b$ with $b\in S$, the number of $s\in S$ is $(\rho/4+o(1))n$. At fixed $a$, the symbols $P_s a$ for available $s\in S$ are distinct. Their number is $(\rho/2+o(1))n$ for typical $a$ by the cut of $F$, and the cut of $H$ gives the count in mean over $b$. The same statement holds on holes $b,c$ by transposition.

We use two further lower tails. A normalized nonnegative quantity on a specified family stays away from zero in measure if the full mass where it is below $\epsilon$ has vanishing upper limit as $\epsilon\downarrow0$. Equivalently, on every positive-mass restriction on a subsequence its unnormalized integral has positive lower limit.

* For a fixed number of holes $a_1,\ldots,a_m$ at $b\in S$, the proportion of $s\in S$ common to their lists stays away from zero in measure over $b,a_1,\ldots,a_m$.
* For fixed $m$ and $b,s_1,\ldots,s_m\in S$, the proportion of common rows in $\bigcap I_{bs_i}$ stays away from zero in measure over those labels.

For the first use [local completion §2](ramsey/local-completion.md) with $D_b=S$. For the second, before the $H$ tests in (4), the proportion of rows is $2^{-m-1}+o_{L^1}(1)$ by the cut of $F$, exposing the independent labels in turn. On any positive-mass restriction on the labels add each $H$ test using [moving glue §§1,3](ramsey/moving-glue.md). Freeze the other $s_j$. Use the actual position $(a,s_i)\mapsto P_{s_i}a$ with test $b$. The restriction on the labels is on $s_i,b$ after freezing, and the other conditions are on $a,b$. This gives the second lower tail. All these counts tolerate the discrepancy in (4) by freeing the other indices.

## 3. Shared label and shared symbol

At fixed $b,s$ and $a,p\in I_{bs}$ one has
$$
                    g(p,c_a(s))=-g(a,c_p(s))                     \tag{5}
$$
with $o(n^4)$ errors. This follows by the three ordinary flips of local completion §4. In detail let $t=P_s a,\ u=P_s p,\ r=T_b t,\ r'=T_b u$. Then $c_a(s)=P_s r$ and $c_p(s)=P_s r'$. At $s$ replace the two sides' entries by $-g(r,u)$ and $-g(r',t)$, which are opposite at $b$. A failed flip at $s$ leaves at most $n$ choices of $b$, and a failure at $b$ leaves at most $n$ choices of $s$. For any separated projection $D$ of $g$ as in [adaptive triangles §2](adaptive-triangles.md), the same formula holds in mean absolute error with $D$ in both places, by projected skew and exactly the same loads.

There is a different identity when $s,j\in S$ need not be equal but the two internal symbols coincide. Let $(r,b,t)$ be real, $a=T_s t\in I_{bs}$ and $p=T_j t\in I_{bj}$. Then
$$
                    g(p,c_a(s))=-g(a,c_p(j)).                    \tag{6}
$$
Indeed this is (3) at $r,t,s,j$ and $r,t$ determine $b$. The normalization for (6) is $n^4$ over $b,t,s,j$. The formula uses the small count on $S^2$ even when the middle label itself is fixed by the centre.

## 4. Synchronization reduces two alternatives to one

At each eligible hole $a,b$ sample two independent uniform internal labels $s,j$ from (2), where eligibility means at least $\rho n/8$ choices. Assume
$$
   \mathbb E\min\{\operatorname{dist}(g_{c_a(s)}g_{c_a(j)},1),
                    \operatorname{dist}(g_{c_a(s)}g_{c_a(j)},f_b)\}
                  =o(1),                                        \tag{7}
$$
using normalized Hamming distance and uniform eligible holes. Then in fact
$$
       \mathbb E\operatorname{dist}(g_{c_a(s)},g_{c_a(j)})=o(1).   \tag{8}
$$

To prove this choose the closer exponent $\sigma_a(s,j)\in\{0,1\}$ of $f_b$. The product on the left in (7) equals $f_b(p)^{\sigma_a(s,j)}$ up to $o(n^5)$ errors for free $b,s,j,a,p$ on the domain. The resampling law and uniform full-denominator law on valid $b,s,j,a$ are comparable on eligible holes, and the ineligible ones are negligible. Restrict also $p\in I_{bs}\cap I_{bj}$. By (5) at both internal labels the product is the same when interchanging $p,a$. Since both rows are holes, their exponents agree. By the second lower tail in §2 the exponents agree with a common majority $\sigma_b(s,j)$ apart from $o(n^4)$ errors. Indeed the count of disagreeing pairs at a list of size at least $\epsilon n$ is at least $\epsilon n$ times the minority size.

On triples $s,j,l$ the three pair bits sum to zero modulo two apart from $o(n^4)$ label quadruples. Multiply the three product relations, using $a$ in the triple intersection and $p$ an arbitrary hole at $b$. Errors lift by at most $n$ and the triple intersection has the lower tail of §2. Choose a reference $l$ at each $b$ by averaging. This gives
$\sigma_b(s,j)=\lambda_b(s)+\lambda_b(j)\pmod 2$ in mean. Coordinatewise majority now gives vectors $w_{ab}$ such that on (2)
$$
             g(p,c_a(s))=w_{ab}(p) f_b(p)^{\lambda_b(s)}
                          \quad\text{up to }o(n^4)\text{ errors}.  \tag{9}
$$
At two holes, (5) and the **first** lower tail of §2 give $w_{ab}(p)=-w_{pb}(a)$ up to $o(n^3)$ errors, as the same bit occurs twice. At a shared symbol, (6) and (9) therefore give
$$
                       \lambda_b(s)=\lambda_b(j)                  \tag{10}
$$
up to $o(n^4)$ errors. For the use of skew here, $a,p,b$ and $t$ determine the two internal labels. For each use of (9) its triangle and the opposite row determine the other label at $t$.

Suppose a positive fraction of $b$ have both colors on positive fractions of the labels in $S$. At an actual $(r,b,t)$, the eligible internal labels of each color are precisely the $s$ of that color with $F(r,s)H(s,t)=1$, up to the ordinary flip errors. For each color separately this count divided by $n$ stays away from zero in measure over these edges. In fact on any positive edge subfamily first impose $H(s,t)=1$ by the cut of $H$ against the color class at fixed $b$, using distinct $t$. Now apply moving glue with position $(b,t)\mapsto r$, test $s$, the edge mark, the color mask on $b,s$ and $H(s,t)$. This inserts $F(r,s)=1$. The flip errors on these triples are negligible in mean. Both colors therefore occur with linear counts simultaneously on positive edge mass, contrary to (10). Hence the minority colors occupy $o(n^2)$ pairs $b,s$. This proves (8).

## 5. Rounding and the rank implications

First assume (7). By (8) the majority $w^0_{ab}$ of the actual $g_{c_a(s)}$ is within vanishing mean distance of them. Active agreement follows too. Indeed for any typical hole the internal labels form a dense set. On that set use the first active test of [reverse words (6)](reverse-words.md). The cut of $F$ at each hole against the internal labels removes $F(p,s)$ after replacing $g_{c_a(s)}$ by $w^0_{ab}$, since the disagreement set on $A_b$ is now fixed given $a,b$. Thus on the full law of (2) with $p\in A_b$,
$$
                        g(p,c)=g(a,P_b p)
$$
up to negligible error.

At $b\in S$ put weight $4m_S(a,b,c)/(\rho n)$ between the holes on the two sides, where $m_S$ is the number of (2) at the tip. Section 2 gives the two sum estimates needed for [two paths §2](anticommuting-paths.md): after deleting high-error pairs and trimming excess, bipartite matching integrality gives permutation extensions $\Phi_b$ with $g_{\Phi_b a}\simeq g_c$ on (2). The active agreement, the ordinary flip, and (5) with the first lower tail give
$$
        f(a,b)g(p,\Phi_b a)=-f(p,b)g(a,\Phi_b p)
$$
in mean over all $a,p,b$ with $b\in S$. Thus (1)–(2) of [marked paths](marked-paths.md) hold for **one** branch with $J=S$. This is impossible. In particular (7) alone contradicts $K(S)=o(1)$.

For the first line of (1) take $B_{f1_S}(r)=o(1)$ by transposition and subsequences. Choose a separated $k\ge r$ with $B_{f1_S}(k)=o(1)$ as in [projected resampling §1](projected-resampling.md). Its §§2–3 apply on (2): each test against $f$ has label index $s$ or $b$ in $S$, the keys and marginals are unchanged up to constants, and eligibility uses $\rho n/8$. Thus the projected active comparison (5) there and vanishing mean squared difference at resampled holes hold. Repeat the rounding above with the projected columns. At two holes the projected version of (5) here supplies the skew. The exceptional set with small common-label count costs $o(1)$ by Cauchy since the unrestricted mean square of each permuted entry is at most one. This yields (2) of [two paths](anticommuting-paths.md) for $b,s\in S$. Its §§3–4 apply using the restricted adjacent sign for the two mask deletions. The four-cycle count is now at least $(\rho/2+o(1))^4$ in full units, by Cauchy twice on the $XZ$ graph of edges with labels in $S$. Each of the four laws (9) there still has the same upper bound. This proves the first implication.

Finally suppose both head assumptions in the second line of (1) hold and $K(S)\to0$. Use [adaptive triangles §§4–6](adaptive-triangles.md) on (2) with its own multiplicities. In the estimate (9) there use the zero-padded $f1_S$, since all columns tested belong to $S$. This gives $m_S/(n/r)\to\infty$ in occurrence measure and $Q\to1$. In the two-product estimate use the residual partner bound for $f1_S$ on $b\in S$ and the unrestricted $g$. Resampling on eligible holes still gives both $(b,c)$ marginals bounded by a fixed multiple of the uniform law. This proves (7), already excluded. The transposed case uses $h^\top1_S$. This completes (1).

## 6. Finite checks

[DATA] [Integer checks](code/check_codex_square_synchronization.py) on 184 partial Latin systems with varying label sets counted 4,410 retained triangles, 5,986 ordered pairs at a shared label and 6,424 at a shared symbol, including diagonals. They verify the two recovery keys, the exact parity with the three flip errors in (5), recovery of the four indices of (3) and the separate error loads in (10). Another 192 exhaustive scalar tests check the three sign implications with errors. They do not verify the asymptotic removal or spectral arguments.
