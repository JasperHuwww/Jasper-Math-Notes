# Reversing the column masks at a large opposite fibre

**Update.** The [octahedron estimate](ramsey/octahedron-diamonds.md) with [scale transfer](scale-transfer.md) now rules out the simultaneous assumptions of a vanishing bit and uniform integrability in the half regime, even at subcubic count. The conditional implications below predate that step.

[PROOF, provisional hand proof] The switch of [opposite centres §2](opposite-centres.md) and the threshold case of [column masks §§2–6](column-masks.md) work together. The variable column masks are now the discrepancies of the **opposite** roots, tested on the outer rows of an arbitrary family of forward triangles. This rules out a low-correlation family sharing a dense set of ordered label pairs with a reverse family of linear multiplicity.

**Continuation.** [Prism overlaps](prism-overlap.md) uses the full multiplicity law here to force simultaneous overlaps and ordinary Latin octahedra in every dense edge subset.

## 1. Statements

Use the half regime of [centre split §1](centre-split.md) with $N=o(n^3)$ unless a stronger bound is specified. We use $K_-=o(1)$ throughout. At a triangle $\tau$ and its outer triple $\omega$ write
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\quad
 \omega=(a,b,c),\qquad F(a,b)=G(a,c)=H(b,c)=0,
$$
$$
 W_\omega(p)=g(p,c)g(a,P_b p),\quad B_\omega=\{p\in A_b:W_\omega(p)=-1\},
 \quad Q_\tau=\frac2n\sum_{p\in A_b}W_\omega(p).
$$
Here $P_b:A_b\to B_b$ is a real matching, so $B_b$ and $B_\omega$ have different index types. Write $m_\tau$ for the number of representations of $\omega$, and
$d_{bs}=(2/n)\sum_{p\in A_b}f(p,s)h(s,P_b p)$.

For any family $\mathcal L$ with $\sum_{\tau\in\mathcal L}|Q_\tau|=o(n^3)$ and any fixed $\epsilon>0$, put
$$
 L_{bs}=\#\{\tau\in\mathcal L\text{ at }b,s\},\qquad
 R_{sb}=\#\{\rho\text{ at }s,b:m_\rho\ge\epsilon n\}.
$$
We will prove
$$
                       \sum_{b,s} L_{bs}R_{sb}=o(n^4).           \tag{1}
$$
This strengthens (8) of opposite centres on linear multiplicities. There is no assumption that $Q_\rho$ tends to one.

For the main application take $N=O(n^2)$ and assume
$$
 \lim_{L\to\infty}\limsup_n
        \sum_{\lambda_i>L/\sqrt n}\lambda_i^2=0,\qquad
                                  \lambda_i=\sigma_i(g/n).       \tag{2}
$$
This includes $\sum_i\lambda_i^4=O(1/n)$. Under these hypotheses, with the uniform triangle law,
$$
 \boxed{\quad K_-=o(1)\quad\Longrightarrow\quad
       \lim_{\epsilon\downarrow0}\limsup_n
              \Pr_\tau(m_\tau\le\epsilon n)=0 .\quad}             \tag{3}
$$
Thus the reciprocal of the normalized multiplicity is tight on the **whole** triangle law. We do not obtain a fixed positive lower bound on $m/n$ outside a vanishing fraction, and we do not assume one.

Another consequence, with $Q_* = n^{-3}\sum_\tau Q_\tau$ and $e_Y=\mathbb E_{bs}d_{bs}^2$, is
$$
 \mathbb E_\tau\left[\frac{1+d_{bs}}2-Q_\tau\right]_+=o(1),
 \qquad 16Q_* \ge 1+e_Y-o(1).                                    \tag{4}
$$
The plus sign before $d_{bs}$ differs from [reverse words (15)](reverse-words.md), which used vanishing of the sum of the two centre bits.

## 2. A local restriction on discrepancies

Fix $\epsilon>0$. Write $\mathcal R$ for the outer triples with $m\ge\epsilon n$ and $S_\omega$ for the full set of their internal labels $s$. We have
$$
     \sum_{\omega\in\mathcal R}\ \sum_{s\in S_\omega}
       \#\{p\in B_\omega:
               f(p,s)\ne g(p,P_s a)\ \text{or}\
               h(s,P_b p)\ne-g(p,P_s a)\}=o(n^4).                 \tag{5}
$$
This is [opposite centres (10)](opposite-centres.md) without a restriction on $Q$. For clarity, on $B_\omega$ the negative-centre tests of [centre split (3)](centre-split.md) exclude $F(p,s)=1,G(p,P_s a)=0$ and $H(s,P_b p)=G(p,P_s a)=1$ up to $o(n^4)$ errors. On $B_\omega\times S_\omega$ each of the three bits has count half the area up to $o(n^2)$ uniformly, by cut discrepancy and injectivity. Subtract the counts to get the other two exclusions. There are at most $n^2/\epsilon$ roots since the total number of triangles is at most $n^3$.

There is a uniform local consequence. After deleting $o(n^2)$ roots of $\mathcal R$, (5) has $o(n^2)$ errors per remaining root uniformly. For every fixed $\delta>0$ there is some $\eta>0$ such that at **each** label $b$ and for **each** $A\subset A_b$ of size at least $\delta n$, all but fewer than $\delta n$ of these remaining roots at $b$ satisfy
$$
                         |B_\omega\cap A| < (1/2-\eta)|A|.        \tag{6}
$$
Indeed, if not, along a subsequence choose $b,A$ and at least $\delta n$ roots with the reverse inequality for $\eta\to0$. A fixed $a,b$ has at most $1/\epsilon$ such roots because $s$ determines the representation given $a,b$. Keep one per $a$. Use the following auxiliary table with at least $\epsilon\delta n$ columns,
$$
 \begin{array}{ll}
     \text{column }a & \text{mask }D_a=B_{(a,b,c)}\cap A,\\
     \text{rows }j\in S_{(a,b,c)}
                     & C(j,a)=P_j a .
 \end{array}
$$
Every column has at least $\epsilon n$ entries. Each row is injective by the matching property at $j$, and each column is injective by linearity at $a$. On $D_a$ the column relation is
$$
                   g(p,C(j,a))= f(p,j)\cdot 1
$$
apart from $o(n^3)$ errors by the per-root trimming. Thus the hypotheses of [column masks §§2–6](column-masks.md) hold with multiplicity one, common domain $A$, and mean mask density at least $1/2-o(1)$. The impossibility there uses arbitrary masks, even at equality. This proves (6). The tolerance need not be uniform in $\delta$ or in $\epsilon$. The set $A$ may depend on the label and on any additional data.

## 3. Opposite tests

Suppose (1) fails. At some fixed $\delta>0$ there are $\Omega(n^2)$ ordered pairs $b,s$ with both lists of size at least $3\delta n$, since each list has length at most $n$. Deleting the roots of §2 from the reverse lists costs $o(n^3)$ representations in total. Thus we can retain $\Omega(n^2)$ pairs with both lists of size at least $2\delta n$.

Write a pair of triangles in the order
$$
 \begin{array}{lll}
       (a,s,t),&(r,b,t),&(r,s,c),\\
       (k,b,u),&(i,s,u),&(i,b,w).
 \end{array}
$$
On this pair we have
$$
      W_{(k,s,w)}(a)=W_{(a,b,c)}(i)=-g(i,t)                       \tag{7}
$$
apart from $o(n^4)$ choices in total. For the switch use the two flips $g(i,c)=-g(r,u)=g(k,t)$. For the last sign use $F(i,s)=1,H(s,w)=0$ and the low-$Q$ baseline identity [opposite centres (7)](opposite-centres.md). Its error bound applies since $\mathcal L$ has total absolute $Q$ of order $o(n^3)$ and $i$ specifies the opposite triangle given $s,b$. In particular the error count is used before choosing the ordered pair of labels.

Choose one of our pairs with $o(n^2)$ failures of (7). Let $A$ be the set of its forward $a$ coordinates, so $A\subset A_s$ and $|A|=L_{bs}$. Each of $a,t$ separately indexes the forward list, and $i$ indexes the reverse list. The cut estimate on $G$ at the set of forward $t$ coordinates gives
$$
           \#\{a\in A:W_{(k,s,w)}(a)=-1\}=|A|/2+o(n)
$$
for all but $o(n)$ reverse entries, also using Markov's inequality for (7). These entries have distinct roots since a root with given internal label $b$ has at most one representation. This contradicts (6) at label $s$ and proves (1).

## 4. The full multiplicity law

Assume (2) and $N=O(n^2)$. Along any subsequence, any family with $m/n\to0$ uniformly has $\sum |Q_\tau|=o(n^3)$ by [opposite centres (9)](opposite-centres.md), taking the cutoff $L$ fixed first and then arbitrarily large. Also [fibre descent (15)](fibre-descent.md) applies, since (2) gives vanishing energy above $n^{-\alpha}$ for any fixed $0<\alpha<1/2$. Consequently for a sufficiently slowly decreasing $\eta_n\to0$ we have
$$
 \lim_{\epsilon\downarrow0}\limsup_n n^{-3}
     \#\{\rho:d_{sb}\ge-\eta_n,\ m_\rho\le\epsilon n\}=0.         \tag{8}
$$
Indeed a contrary diagonal family of positive mass would have $Q=o(1)$ in mean absolute value, contradicting (15) there.

If (3) fails, pass to a subsequence and a family $\mathcal L$ of size $\ge\gamma n^3$ with $m/n\to0$ uniformly. Delete $o(n^3)$ members to have $d_{bs}<-\eta_n$ on this family, by (8) with the forward indices. Choose $\eta_n$ slowly enough also to have $|d_{bs}+d_{sb}|\le\eta_n$ off $o(n^2)$ pairs, using [reverse words (7)](reverse-words.md). Then $d_{sb}\ge0$ at the reverse orders after negligible losses. Their unrestricted triangle counts are $n(1+d_{sb})/8+o_{L^1(b,s)}(n)$. Thus the weighted pair count with unrestricted reverse triangles is at least $(\gamma/8-o(1))n^4$. By (8) choose a fixed $\epsilon>0$ so that omitting the reverse triangles of multiplicity below $\epsilon n$ costs at most $\gamma n^4/16$ for all large $n$ on this subsequence, since $L_{bs}\le n$. This contradicts (1).

## 5. A strict form of the correlation bound

For every fixed $\epsilon,\delta>0$ the linear fibres already satisfy
$$
 \lim_{u\downarrow0}\limsup_n n^{-3}
  \#\{\tau:m_\tau\ge\epsilon n,\ d_{bs}\le1-\delta,\
                       Q_\tau\le(1+d_{bs})/2+u\}=0 .              \tag{9}
$$
This part of the proof uses only subcubic count and $K_-=o(1)$.

Write $J_{10}(b,s)$ for the $p\in A_b$ with $F(p,s)=1,H(s,P_b p)=0$ and use the same convention for the other three quadrants. By [reverse words §5](reverse-words.md),
$$
              |J_{10}|,|J_{01}|=n(1-d_{bs})/8+o_{L^1(b,s)}(n).
$$
By (5), except for $o(n)$ errors in triangle mean on $m\ge\epsilon n$, the whole discrepancy lies in
$$
             (J_{10}\cap G_t)\ \cup\ (J_{01}\setminus G_t),
                       \qquad G_t=\{p:G(p,t)=1\}.                 \tag{10}
$$
The two sets have sizes $|J_{10}|/2+o(n)$ and $|J_{01}|/2+o(n)$ respectively in the same sense, by cut discrepancy at fixed $b,s$ as $t$ varies injectively. Since $|B_\omega|=|A_b|/2-nQ_\tau/4$, this gives the lower bound $(1+d_{bs})/2$ for $Q_\tau$ up to $o(1)$ in mean negative part on this range. Under (3) it applies to the full triangle law, by sending $\epsilon$ down to zero. Averaging $d_{bs}$ with triangle counts $n(1+d_{bs})/8+o_{L^1(b,s)}(n)$ gives $e_Y+o(1)$, proving (4).

If (9) fails we have a positive mass of linear entries where the excess above this lower bound tends to zero. Thus both sets of (10) are filled up to $o(n)$ losses after negligible deletions. Choose a pair $b,s$ with $\Omega(n)$ such entries still present after the trimming in §2, with $|A|=|J_{10}(b,s)|\ge\delta n/9$. Each has a distinct root and its mask on $A$ has size $|A|/2+o(n)$. This violates (6), choosing its parameter smaller than both the retained density and $\delta/9$. No uniformity as $d_{bs}$ tends to one is asserted.

Under (2) and the quadratic bound we therefore have the strict inequality
$$
                \liminf_n(16Q_*-1-e_Y)>0.                         \tag{11}
$$
Indeed the mean of $1-d_{bs}$ in the triangle law is $1-e_Y+o(1)\ge 2/9-o(1)$ by [reverse words (12)](reverse-words.md). Hence the event $d_{bs}\le1-1/10$ has probability bounded below. Fix a sufficiently small $\epsilon$ by (3), then a sufficiently small $u$ by (9), leaving a fixed positive mass with excess at least $u$. Its contribution cannot be cancelled by the negligible mean negative part.

## 6. Consequences for marks and for a direct test

With the hypotheses of (3), any family of $\Omega(n^3)$ triangles inherits (3) even for multiplicities **within the family**. For fixed $\epsilon>0$ there are at most $n^2/\epsilon$ roots of full multiplicity at least $\epsilon n$. Those with restricted multiplicity below $\theta n$ cost at most $\theta n^3/\epsilon$. First choose $\epsilon$ by (3), then send $\theta$ to zero. In particular every dense subfamily of real edges contains $\Omega(n^3)$ triangles with the three holes in the full square, by the usual graph triangle removal lemma applied to its shadow with its edge-disjoint triangles, and the $o(n^3)$ full angle errors. Thus for each fixed $q\ge2$ it contains $\Omega_q(n^{q+2})$ unions of $q$ such triangles with a common missing outer triple, by the [factorial count](ramsey/wp-map.md). The constants can depend on the sequence and the density lower bound. These unions need not contain a four-edge witness.

At $N=O(n^2)$ under (2), a sublinear multiplicity family of positive mass on **every subsequence** suffices for positive lower limits at both centre signs. It suffices to find dense subfamilies with $o(n^4)$ two-copy counts in the preceding paragraph. Another sufficient condition is $\limsup_n(16Q_*-1-e_Y)\le0$. The occupied-centre lower limit in each case uses [occupied diagonal §9](occupied-diagonal.md). None of these tests is asserted automatically at half density.

## 7. A cyclic consequence

Under (3) and $K_-=o(1)$, all but $o(n^4)$ tests with $W=-1$ satisfy both signs in (5), by first fixing the multiplicity threshold and then sending it down to zero. On such tests exactly one of $F(p,s),H(s,P_b p)$ is one. Thus by [reverse words (6)](reverse-words.md)
$$
             2(K_++K_-)=1/32-Q_*/4+o(1).
$$
Here the right side is the mass of all negative tests divided by $n^4$. In particular under (2) and the quadratic bound, (11) gives $\limsup_n(128K_++e_Y)<1$ when the missing bit vanishes.

Use the tournament on the active rows at $t$ with $b_i=M_t i$ and $i\to j$ for $F(i,b_j)=1$, writing $z_{ij}=P_{b_j}i$ there. For a directed cycle $p\to r\to a\to p$ we have
$$
                 g(p,z_{ra})=g(a,z_{pr})=g(r,z_{ap})              \tag{12}
$$
apart from $o(n^4)$ cycles in total. Indeed use the triangle of $r\to a$ and test at $p$ as in [centre split §3](centre-split.md). Here $G(p,t)=1$ but $F(p,b_a)=0$, so a negative test contradicts (5). Repeat cyclically. The triangle and test recover the ordered cycle, and missing angle conditions cost only $o(n^4)$ cycles as there. This upgrades the elementary fact that the product of the three cyclic comparisons is one to equality of all three individual signs. It holds in the dual order as well.

[DATA] [check_codex_reverse_masks.py](code/check_codex_reverse_masks.py) checked 12,296 partial squares, 41,534 quadrant bounds, 10,840 selected opposite pairs and 8,330 nonempty tables, with 2,063 tests of repeated roots. It kept the sign errors, including 3,566 errors in 7,364 restricted evaluations. These are finite bookkeeping checks.

## 8. The doubly missing overlay and all six signs

At $K_-=o(1)$ with (3), the last mask of [the parallel six-sign calculation §§6–7](ramsey/six-signs.md) also has negligible absolute mean. In full, for $e=(p,b,z)\in E$ and $s$ uniform in $Y$ put
$$
     M(e,s)=\frac{n}{|E|}f(p,s)h(s,z)
      \sum_{x\in A_s} f(x,b)h(b,P_s x)\,g(x,z)g(p,P_s x).
$$
Then
$$
                      \mathbb E_{e,s}|M(e,s)|=o(1).               \tag{13}
$$
This symbol $M(e,s)$ is unrelated to the normalized second moment. In particular under (2) and $N=O(n^2)$ a positive lower limit of this absolute mean suffices for both centre bits.

For a direct proof subtract the term obtained on replacing $f(x,b)h(b,P_s x)$ by one. Its absolute mean is negligible by cut discrepancy of $G$ varying $z$ for fixed $p,s$, since $p,z$ determine $e$. The nonzero differences pair up along triangles at $b,s$, with $x=r$ and $x=a$. This is the pairing of the $10,01$ endpoints in the $s$-matching relative to $b$. At $r$ the symbol $c=P_s r$ is missing at $b$, so the flip at $r$ gives $H(s,P_b r)=1$ and hence $a=T_s P_b r$. The flips at $P_b r$ and $s$ give both remaining holes. The reverse goes from $a$ with $P_s a\in B_b$ and $a\notin A_b$ to $r=T_b P_s a$. Every bad angle costs at most $n$ choices of the extra edge after the corresponding pair is specified.

The paired sum, before the multiplier $-2$, is
$$
      g(r,z)g(p,c)+g(a,z)g(p,t)
                   =g(p,t)\big(g(a,z)-g(p,c)\big).
$$
The equality holds up to the flip at $b$. By (5) and (3), whenever the difference is nonzero we can replace $g(p,t)$ by $f(p,s)$, with total error $o(n^4)$. On either agreement quadrant the difference itself vanishes in this same sense, including the double hole. At fixed $b,s$ the two terms in parentheses now each have sum $o(n^2)$ against arbitrary bounded separate marks on the extra edge and the triangle. This uses cut discrepancy of $G$ and the four injections $p,z$ on one side and $a,c$ on the other. In particular choose the first mark to take the sign of the inner sum. This proves (13).
