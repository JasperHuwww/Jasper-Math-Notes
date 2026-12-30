# Repeated rectangles force both centre signs

[PROOF, provisional hand proof for independent audit] This links [diamond links §9](diamond-links.md) to the ordinary Latin octahedra in [prism overlaps](../prism-overlap.md). It eliminates the linear-multiplicity case whenever either centre sign vanishes. The argument through §3 needs only the half regime and a subcubic count. No upper bound on the fourth singular moment or on the number of prisms is imposed.

## 1. Statement

Use parts $X,Y,Z$ of size $n$, a partial Latin square $E$ with $(1/2+o(1))n^2$ edges, and $N=o(n^3)$ four-edge sets spanning at most seven vertices. Use the shadows $F,G,H$ on $XY,XZ,YZ$, their signs $f,g,h$, and the matching $P_s:A_s\to B_s$ with inverse $T_s$ at $s\in Y$. The two centre counts $K_+,K_-$ use output $Y$ and the normalization of [centre split §1](../centre-split.md). Write $K_{\min}=\min(K_+,K_-)$. For any $D\subseteq E$ let $\mathcal N_D$ be the number of ordered pairs of ordered rectangles of $D$ with identical ordered entries, allowing repetitions. The definition is independent of which axis supplies the entries by [isolated arcs §5](isolated-arcs.md). Then
$$
          \boxed{\quad \mathcal N_E/n^5\le 96 K_{\min}+o(1).\quad} \tag{1}
$$
In particular $\mathcal N_E=o(n^5)$ if either bit vanishes. This includes all three choices of the rectangle entry axis even though the hypothesis on centre bits involves only one output part.

The key is to view $Y$ as the set of **entries** of a rectangle on $X\times Z$. In this orientation one of the four corners, when active in the sense below, puts three other entries on a transitive triangle in a single tournament. It matters that the same corner is active in both copies. Counting arbitrary octahedra does not directly ensure this.

## 2. Activating the same corner twice

Write an ordered rectangle of $D$ as
$$
 \begin{array}{c|cc}
     & u & w\\ \hline
   y & s & c\\
   x & b & d
 \end{array}
 \qquad
 (y,s,u),(y,c,w),(x,b,u),(x,d,w)\in D.
$$
Call its top left corner active if $F(x,s)H(s,w)=1$, always using the **host** for the activation. For each ordered entry tuple $\lambda=(s,c,b,d)$ let $r_\lambda$ count rectangles and $a_\lambda$ count those active at this corner. We have
$$
 \sum_\lambda r_\lambda a_\lambda=\tfrac14\mathcal N_D+o(n^5),
 \qquad
 \sum_\lambda a_\lambda^2\ge\tfrac1{16}\mathcal N_D-o(n^5).       \tag{2}
$$
This holds uniformly in $D$. It suffices to prove the first equality since the second follows by expanding $\sum_\lambda(a_\lambda-r_\lambda/4)^2\ge0$.

Fix the two ordered column pairs $u,w$ and $u',w'$ of a pair of rectangles. Let $J$ be the set of pairs of rows $(y,y')$ with identical entries $s,c$ at these column pairs in $D$. The four coordinates $y,y',s,c$ are each injective functions on $J$. For example, given $s$ we recover $y,y'$ using $u,u'$ and then $c$. Any ordered two elements of $J$ give a pair of rectangles with the prescribed columns, the first element furnishing the top rows. Thus $\sum |J|^2=\mathcal N_D$ over the four columns. At these fixed columns the mixed count on the left in (2) is
$$
 \sum_{(y,y'),(x,x')\in J} H(s,w) F(x,s)
        = \tfrac12 |J|\sum_{(y,y')\in J}H(s,w)+o(n^2)
$$
uniformly, by the cut estimate on $F$ and the injections. Summing costs $o(n^6)$ if one simply counts four free columns. We give the needed sharper estimate below.

**Scale check.** Let $\epsilon_n$ bound the normalized cut discrepancy of $F$. For lists of size at least $\eta n$, the error is at most $\epsilon_n |J|^2/\eta^2$. For smaller lists the trivial bound is $\eta n |J|$. Also
$$
                       \sum |J|\le n^4 .
$$
Indeed prescribe the two top rows $y,y'$ and the two entries $s,c$, which recover all four columns in the respective rows. Hence the total error is at most $\epsilon_n n^5/\eta^2+\eta n^5$, using $\sum |J|^2\le n^5$. This is $o(n^5)$ by choosing $\eta\downarrow0$ slowly.

Swap $u,w$ and simultaneously $u',w'$. This keeps $J$ and exchanges $H(s,w)$ with $H(c,u)$. Their sum is one up to the angle error at $y$. Each exceptional first angle $(y,s,u),(y,c,w)$ has at most $n$ choices of $y'$, determining $u',w'$, and at most $n$ choices of the bottom pair. By [half cap §7](../half-cap.md), even including repetitions this costs $o(n^5)$. Averaging gives the factor $1/4$ in (2).

There is also a version without cut estimates, with a weaker constant. Group the elements of $J$ by which one of $H(s,w),H(c,u)$ is one. Two elements of the same group force at least one active corner of the first rectangle by the row-label flip at the preferred column. At least half the ordered pairs lie in the same group up to angle errors. The cut estimate above gives the stronger constant and works for oriented marks.

## 3. Three equal-colour comparisons

At $s$ put $S_s(i,k)=g(i,P_s k)$ on $A_s$. An active top left corner gives three directed arcs
$$
       x\longrightarrow y\quad(b),\qquad
       y\longrightarrow z\quad(c),\qquad
       x\longrightarrow z\quad(d),\qquad z=T_s w.                 \tag{3}
$$
The parenthesis gives the colour, determined by $P_b x=P_s y$ and likewise for the other two arcs. This uses $x\in A_s$ and $w\in B_s$ from activation. Conversely these vertices and $s$ recover the rectangle. Use the host arcs even for $D\subseteq E$.

For ordered arcs $i\to j,i'\to j'$ of the same colour at $s$, the diamond comparison in [centre split §5 (8)](../centre-split.md) reads
$$
                          S_s(i,i')=-S_s(j,j').                  \tag{4}
$$
The total number of ordered failed comparisons is at most $2K_{\min}n^4+o(n^4)$, summing over all $s$ and colours. We can include discarded, coincident or nonmatching arcs in the failures. There are $o(n^3)$ discarded arcs with at most $n$ partners per placement, and $O(n^3)$ equal arc pairs, including the cost of loops arising from the diagonal.

Take two rectangles active at the same corner with identical entries. If (4) holds at each of their three paired arcs, it yields
$$
    S_s(x,x')=-S_s(y,y'),\qquad S_s(y,y')=-S_s(z,z'),\qquad
    S_s(x,x')=-S_s(z,z'),
$$
an impossibility. For a fixed bad ordered arc pair in the $b$ placement there are at most $n$ completions. Choose $z$, which determines $c$ by the arc from $y$, and then $z'$ is determined by $c,y'$ and $s$. For the $c$ placement choose $x$, recovering $b$ and then $x'$. For the $d$ placement choose $y$, recovering $b$ and then $y'$. This also works for repeated vertices since we keep the actual positive diagonal entry and its unique colour. Therefore
$$
          \sum_\lambda a_\lambda^2
                 \le 3n(2K_{\min}n^4+o(n^4)).                    \tag{5}
$$
Combining (2) and (5) with $D=E$ proves (1). In contrast to an arbitrary odd colour word, here the lower bound on repetitions comes from an observable four-entry statistic.

## 4. Consequences for prisms and spectra

Write $m_\omega$ for the number of representations of a missing outer triple $\omega$ in the triangle convention of [shared labels §1](shared-labels.md), $M=n^{-3}\sum m_\omega^2$. The inequality [prism overlaps §1 (2)](../prism-overlap.md) gives, with $d_b$ the label degrees,
$$
      (M/n)^2\le\frac{\sum_b d_b^2}{n^3}\frac{\mathcal N_E}{n^5}
                       \le 24 K_{\min}+o(1),                     \tag{6}
$$
since $d_b/n\to1/2$ in mean square. Thus $K_{\min}=o(1)$ implies $M=o(n)$ and $m_\omega/n\to0$ in triangle probability, by Markov. Even a positive mass at one fixed linear scale would give positive lower bounds for **both** centre bits by (6). The tightness condition of [shared labels §2 (2)](shared-labels.md) is consequently incompatible with vanishing of either bit at subcubic count. There is no need to iterate its §7 under such a vanishing hypothesis.

At $N=O(n^2)$ this proves
$$
 \boxed{\quad
   \lim_{L\to\infty}\limsup_n
        \sum_{\lambda_i(g/n)>L/\sqrt n}\lambda_i(g/n)^2=0
           \quad\Longrightarrow\quad \liminf_n K_{\min}>0 ,
 \quad}                                                          \tag{7}
$$
where $\lambda_i$ denotes singular values. A short proof avoids any linear-scale classification. Suppose $K_{\min}\to0$ on a subsequence and fix a vanishing sign after another extraction. The hypothesis gives vanishing squared mass above $n^{-1/4}$. By [fibre descent §5 (15)](../fibre-descent.md), $Q_\omega>1/400000$ on a positive triangle mass at $d_{bs}\ge-\eta_n$ for suitably slow $\eta_n\downarrow0$. This fact applies to either sign, and uses the quadratic count. On the other hand, (6) and [opposite centres §3 (9)](../opposite-centres.md) give vanishing mean square of $Q$ in the triangle law. Indeed the estimate on $m\le u n$ with normalization $n^{-3}$ is $8uL^2+8\sum_{\lambda_i>L/\sqrt n}\lambda_i^2$, and the complementary mass is negligible for each fixed $u>0$ by (6). Send $u$ to zero and then $L$ to infinity. This is a contradiction.

For $K_+$ alone the conclusion of (7) also follows at subcubic count by the same upper bound on $Q$ and [centre split §1 (1)](../centre-split.md), which gives $8K_++n^{-3}\sum Q\ge 1/24-o(1)$. At subcubic count for either vanishing bit, the absolute six-sign mean in [isolated arcs §6 (9)](isolated-arcs.md) is negligible if either fourth entry moment is $O(1/n)$. These statements do not yield a strict half gap or a spectral condition automatically.

## 5. A direct spectral test under subcubic count

We can remove the quadratic assumption in (7). In the rest of the note assume only $N=o(n^3)$. For an integer $k\ge1$ put
$$
          B_g(k)=\sum_{j\le k}\lambda_j(g/n)^2,
      \qquad b_L=\sum_{\lambda_j(g/n)>L/\sqrt n}\lambda_j(g/n)^2.
$$
We will prove
$$
 \boxed{\quad K_{\min}=o(1)\quad\Longrightarrow\quad
      \liminf_n b_L\ge 10^{-8}\quad\text{for every fixed }L>0.
       \quad}                                                     \tag{8}
$$
In particular (7) holds in this regime. The proof uses [column masks §7](../column-masks.md), [reverse words §§5,7](../reverse-words.md) and [missing paths §§2–4](../missing-paths.md), all at subcubic count. No fibre descent or fresh flip is used in this strengthening. The main idea is to test the matching product against the **whole** outer sign, without any restriction to its negative entries.

For triangles write
$$
   (a,s,t),(r,b,t),(r,s,c),\qquad \omega=(a,b,c),
         \qquad F(a,b)=G(a,c)=H(b,c)=0 .
$$
Write $z=P_b p$ at $p\in A_b$ and put
$$
 W_\omega(p)=g(p,c)g(a,z),\quad Q_\tau=2\mathbb E_p 1_{A_b} W_\omega,
 \quad Q_* = n^{-3}\sum_\tau Q_\tau,\quad
 d_{bs}=2\mathbb E_p1_{A_b} f(p,s)h(s,z).
$$
All expectations at free indices have denominator $n$ per index. Undefined terms are zero. Use
$$
 U_a(p,s)=F(a,s)f(p,s)g(p,P_s a),\qquad
                  m_a(p)=2\mathbb E_s U_a(p,s)
$$
where this last symbol with one index is an input bias, different from the triangle multiplicity $m_\omega$.

Let $\Delta$ be the number of failed tests, divided by $n^4$, of the rule
$$
     W_\omega(p)=
       \begin{cases}
           f(p,s),&g(p,t)=-1,\\
           h(s,z),&g(p,t)=+1
       \end{cases}
                 \qquad(p\in A_b).
$$
Then
$$
         \Delta=Q_*/4+4K_-+o(1),\qquad
              \mathbb E_{a,p}|m_a(p)|\le64\Delta+o(1).           \tag{9}
$$
These are precisely missing paths (2) and the input bias bound of its (1). Its other test uses $g(r,z)=+1$ for the first branch, which differs on only $o(n^4)$ choices by the ordinary flip at $b$.

### 5.1. A weighted rectangle estimate

For arbitrary matrices $C_a$ with entries of modulus at most one and rank at most $k$,
$$
     \left|\mathbb E_{a,p,s} C_a(p,s)U_a(p,s)\right|
                  \le16\sqrt{B_g(k)}+64\Delta+o(1).              \tag{10}
$$
The error is uniform over the tests, allowing $k$ to vary. Here is the full substitution. At $a,j$ with $F(a,j)=1$ write $u=P_j a$ and put
$$
  L_{aj}(p)=F(p,j)(1-G(p,u)),\qquad
  R_{aj}(s)=F(a,s)H(s,u).
$$
On this rectangle use the triangle $(T_s u,s,u),(a,j,u),(a,s,P_s a)$ and extra edge $(p,j,P_j p)$. Its three outer holes fail for at most $o(n^4)$ choices including the extra test row, since each failed angle determines the triangle. Thus
$$
                 U_a(p,s)=g(T_s u,P_j p)
$$
except for at most $(\Delta+o(1))n^4$ choices. Indeed the first branch of (9) applies. These records are recovered uniquely from the triangle and test. At each $a,j$ the right hand side is an injectively relabelled rectangle of $g$ up to transpose. The masked $C_a$ has rank at most $k$ and normalized Frobenius norm at most one, so its normalized pairing with this rectangle has magnitude at most $\sqrt{B_g(k)}$ by the singular value inequality. Consequently
$$
 \left|\mathbb E_{a,j,p,s}
        F(a,j)L_{aj}(p)R_{aj}(s) C_a(p,s)U_a(p,s)\right|
                 \le\sqrt{B_g(k)}+2\Delta+o(1).
$$
In this expression replace $H(s,P_j a)$ by $1/2$ at cost $o(1)$ by fixing $a,p$. The weights in $j,s$ separate, and $P_j a$ is injective in $j$. Remove the duplicate $F(a,s)$. As in missing paths (4),
$$
        \mathbb E_j F(a,j)F(p,j)(1-G(p,P_j a))
                           =(1-m_a(p))/8+o_{L^1(a,p)}(1).
$$
For the two linear terms in the expansion, fix $a$ and apply the cut estimates of $F,G$ in absolute mean over $p$, using injectivity for $G$. The constant term uses degree concentration. The negative product term is $-m_a(p)/8$ exactly. We have therefore bounded the pairing weighted by $1-m_a(p)$ by $16\sqrt{B_g(k)}+32\Delta+o(1)$. The cost of the missing term is bounded by
$\mathbb E_{a,p}|m_a(p)|\,|Y_a|/n\le32\Delta+o(1)$,
where $Y_a=\{s:F(a,s)=1\}$. This proves (10).

### 5.2. Testing by the full outer sign

For **any** family $\mathcal L$ of triangles with $m_\omega\ge l$, $1\le l\le n$, we obtain
$$
       n^{-3}\sum_{\tau\in\mathcal L}\frac{1-d_{bs}}4
           \le16\sqrt{B_g(\lfloor n/l\rfloor)}+66\Delta+o(1).    \tag{11}
$$
At each fixed $a,b$ put $1_{A_b}W_\omega$ in the $s$-column of a test matrix for each selected triangle, and zero otherwise. The key $a,b,s$ determines the triangle, since $t=P_s a$, $r=T_b t$ and $c=P_s r$. There are at most $n/l$ possible roots at this $a,b$ counted before selection. Thus (10) applies for every $b$ with $k=\lfloor n/l\rfloor$ and we may average in $b$.

To compute the pairing put $D_{bs}=\{p\in A_b:f(p,s)=h(s,P_b p)\}$. On the good tests of (9) we have exactly
$$
          W_\omega(p)U_a(p,s)=
             \begin{cases}
                  g(p,t),& p\in D_{bs},\\
                  -1,&p\in A_b\setminus D_{bs}.
             \end{cases}                                        \tag{12}
$$
The first contribution is negligible even for the selected family. At fixed $b,s$, $t$ varies injectively and $D_{bs}$ is fixed, so cut discrepancy of $G$ gives $o(n^2)$ uniformly there. The second has magnitude $|A_b\setminus D_{bs}|/n=(1-d_{bs})/4+o_{L^1(b,s)}(1)$ per triangle by degree concentration. Each $b,s$ has at most $n$ triangles, and the total cost of the failed comparisons in (12) is at most $2\Delta$. This proves (11).

### 5.3. Completing (8)

Take a subsequence with a fixed vanishing sign. By (6), for every fixed $L$,
$$
                     |Q_*|\le\sqrt{b_L}+o(1).                    \tag{13}
$$
To verify this directly, split the first factor of $g(p,c)g(a,z)$ at $L/\sqrt n$. The low part has sum of squared $Q$ values over $c$ at most $4L^2$ for fixed $a,b$ by the operator bound. Its normalized triangle second moment on $m\le u n$ is at most $4uL^2$. The remaining triangle mass is negligible for every fixed $u>0$ by (6), and each individual low column has norm at most one by projection. Send $u$ down to zero. The high part is bounded at a triangle by twice the high column norm at $c$. The number of triangles with prescribed $c$ is at most $n^2$, by choosing $s,b$. Cauchy–Schwarz and the triangle mass $1/8+o(1)$ bound its absolute mean with denominator $n^3$ by $(1/\sqrt2+o(1))\sqrt{b_L}$. This proves the indicated looser bound.

If $K_+\to0$, (13) and centre split (1) give $\liminf b_L\ge 1/576$. Now suppose $K_-\to0$. Choose $\eta_n\downarrow0$ slowly enough that almost every $b,s$ has $d_{bs}\ge-\eta_n$ or $d_{sb}\ge-\eta_n$, using $d_{bs}+d_{sb}=o_{L^1}(1)$. By column masks §7, for any fixed $l$ all but $o(n^3)$ triangles at $d_{bs}\ge-\eta_n$ have $m\ge l$. Hence for a slowly growing $l_n\to\infty$ the same assertion holds. Use these triangles as $\mathcal L$. By the count $n(1+d_{bs})/8+o_{L^1(b,s)}(n)$ and [reverse words (12)](../reverse-words.md),
$$
 \begin{split}
 n^{-3}\sum_{\tau\in\mathcal L}(1-d_{bs})/4
   &=\tfrac1{32}\mathbb E_{b,s}1_{\{d_{bs}\ge-\eta_n\}}(1-d_{bs}^2)+o(1)\\
   &\ge\tfrac1{64}(1-\mathbb E d_{bs}^2)-o(1)
      \ \ge\ 1/288-o(1).
 \end{split}
$$
The negative excess of $1-d_{bs}^2$ is negligible by degree concentration. For $k_n=\lfloor n/l_n\rfloor$, $B_g(k_n)\le b_L+L^2/l_n$. Insert (9) and (13) in (11) to obtain
$$
             1/288\le(16+66/4)\sqrt{b_L}+o(1).
$$
Since $288(16+66/4)=9360<10^4$, this proves (8) for the other sign as well. If the smaller sign alternates, take a fixed-sign subsequence attaining the lower limit.

The rank test (11) also works directly at intermediate thresholds, with no restriction on the spectral shape. In particular at $K_-+|Q_*|=o(1)$ it forces a positive head at rank $n/l$ whenever a positive triangle mass has $m\ge l$ and $d_{bs}$ bounded away from one. The argument does not assert that this rank is bounded independently of $n$.

## 6. Follow-up and audit

[Pivot transfer §§1–2](pivot-transfer.md) improves (8) to $1/529$ for either vanishing bit and $1/3$ for the occupied bit, using the paired estimate in [scale transfer §3](../scale-transfer.md) as well as (6). The p1157 [local centres](../local-centres.md) argument gives the qualitative spectral obstruction even on an arbitrary fixed-positive-area rectangle.

[DATA] [check_octahedron_diamonds.py](check_octahedron_diamonds.py) enumerated 410,840 ordered octahedra including repetitions, on 114 boards tested both unmarked and with an edge restriction. There were 35,098 nonempty column lists, 347,762 pairs with the specified first corner active, 326,629 with both active, and 939,535 failed comparison placements counted with their loads. The checks include agreement under changing entry axis, injectivity, the exact finite cut and angle remainders, parity of the three comparisons, and the bound of $n$ on each load per placement. The p1157 session independently reviewed the counting argument in [§12.188](../attack-log.md). See the pivot-transfer audit for §5.
