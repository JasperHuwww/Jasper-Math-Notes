# Automatic supply and short extensions from one input strip

[PROOF, provisional hand proof for independent audit] This combines the cut extension with an observation about transporting ideal norms from a strip. The parallel Ramsey thread supplied a version of the short extension with a strip and a separate supply assumption. We use its transposed localization in §4 with a restriction on the **internal row only**. This permits matching the row entering the spectral assumption to the one used in the supply count.

## 1. Statement

Use the half regime of [centre split §1](centre-split.md) with $Y$ the output, $N=o(n^3)$ and $K_\sigma=o(1)$ for either sign. Denote the shadows by $F,G,H$ on $XY,XZ,YZ$, and the signs by lower case. At $b$ write $P_b:A_b\to B_b$ for the matching, $T_b$ for its inverse. Restrict triangles to
$$
     (a,s,t),\ (r,b,t),\ (r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0,
                 \qquad r\in I,\quad b,s\in S .
$$
Here $I\subset X,S\subset Y$ are arbitrary sets of densities bounded below. Write $\rho=|I|/n$, and $m_0(a,b,c)$ for the number of these restricted representations.

Suppose $1_I f$ has uniformly integrable squared singular values at scale $\sqrt n$ in the sense of [one flat side (1)](one-flat-side.md). Define
$$
             d=D_4(1_Ig),\qquad
             w=1+n\beta(1_I f)+N/n^2.
$$
The fourth moment uses singular values divided by $n$, and the signed cut norm uses denominator $n^2$. Then for some constants $\epsilon,\delta>0$
$$
 \boxed{\quad\sum_{m_0\ge\delta/d} m_0\ \ge\epsilon n^3,\qquad
                     d=O(w/n).\quad}                              \tag{1}
$$
In particular, if
$$
               \beta(1_I f)=O(n^{-1/2}),\qquad N=O(n^{5/2}),       \tag{2}
$$
we obtain $\Omega(n^{7/2})$ seven-edge and eight-edge sets on at most ten and eleven vertices respectively, each containing two restricted triangles at the same root. Also the count of [mixed incidence §1](ramsey/mixed-incidence.md) is $\Omega_e(n^3d^{1-\lfloor e/3\rfloor})$ for $e=6$ and each fixed $e\ge9$ under the first hypothesis alone. The extra edges at sizes seven and eight need only belong to the full square.

One may interchange $X,Z$ throughout. This result uses a strip on the **input** side of the adjacent sign. Condition (2) on $f1_S$ alone controls a different fourth moment and is not substituted in (1).

## 2. A whole-matrix approximation preserving the strip rate

Use normalized $L^2$ on the full array. Let $J_b$ be the zero-one $X$ by $Z$ matrix of the matching. Define
$$
        \widetilde g=-(4/\rho)\mathbb E_b J_b(1_Ig)^\top J_b .
$$
Then
$$
        \|g-\widetilde g\|_2=o(1),\qquad
        D_4(\widetilde g)\le(4/\rho)^4 d,\qquad
        |\widetilde g|\le 4/\rho.                                  \tag{3}
$$
Indeed at $(p,z)$ the summand before scaling equals $g(T_b z,P_b p)$ when $p\in A_b$ and $z\in B_b$ with $T_b z\in I$, and is zero otherwise. The angle flip changes the active value to $-g(p,z)$ up to $o(1)$ in mean absolute error. The activation probability
$$
       \mathbb E_b F(p,b)1_{\{z\in B_b,\ T_b z\in I\}}
                  =\tfrac12\mathbb E_x1_I(x)G(x,z)+o_{L^1(p,z)}(1)
                  =\rho/4+o_{L^1(p,z)}(1)
$$
uses the cut of $F$ at each $z$, matching uniqueness and the cut of $G$. This uses the qualitative half-regime estimates only. Boundedness gives the first assertion. Each matching restricts and injectively relabels, which contracts every singular value, and the Schatten fourth norm is convex. This proves (3). The argument is the one-step supported transpose of [local centres (6)](local-centres.md). In particular we need no rate for the angle errors, and do **not** infer $D_4(g)=O(d)$ for the unmodified matrix.

For fixed $b$ put
$$
 Q_I(a,b,c)=\frac2n\sum_{p\in A_b\cap I}g(p,c)g(a,P_b p).
$$
Replace the second factor by $\widetilde g$, giving $\widetilde Q_I$. The absolute error is at most twice the row $L^1$ error at $a$ uniformly in $b,c$. Every $a$ occurs in at most $n^2$ triangles, since $b,s$ determine the rest. Thus
$$
      n^{-3}\sum_\tau|Q_I-\widetilde Q_I|=o(1),\qquad
      n^{-3}\sum_{a,b,c}\widetilde Q_I^2\le 4(4/\rho)^2 d.          \tag{4}
$$
For the second assertion use $(2/n)\widetilde g J_b^\top(1_Ig)$ at each $b$ and Frobenius Cauchy on the two Gram matrices as in [centre split (3a)](centre-split.md). The two sums in (4) have different index sets.

## 3. Multiplicities on favourable restricted orders

Put
$$
 d^I_{bs}=\frac2n\sum_{p\in A_b\cap I} f(p,s)h(s,P_b p).
$$
With errors tending to zero in mean over the ordered pair,
$$
  n^{-1}|J_{ij}(b,s)\cap I|
       =\big(\rho+(2i-1)(2j-1)d^I_{bs}\big)/8+o_{L^1}(1),
       \qquad d^I_{bs}+d^I_{sb}=o_{L^1}(1),                     \tag{5}
$$
where $J_{ij}$ uses the two indicators on $p\in A_b$. Expand them and remove the linear terms by cut, first fixing $b$. For skew, the $11$ counts in both orders add to $|I\cap A_b\cap A_s|$ up to $o(n)$ in mean by the angle flip at the common row. This last number is $\rho n/4+o_{L^1}(n)$. The $11$ count in the forward order counts precisely the restricted triangles at $b,s\in S$ up to angle exceptions. In particular with $\eta_n\downarrow0$ sufficiently slowly,
$$
                 d^I_{bs}\ge-\eta_n                              \tag{6}
$$
carries positive triangle mass, since at least one order per pair qualifies up to negligible exceptions.

For completeness, on (6) the **restricted** multiplicity escapes any fixed bound $K$. At $m_0\le K$ the full comparison $Q$ is $o(1)$ in absolute triangle mean with original denominator by [centre split (3a)](centre-split.md), since $D_4(g)=o(1)$ qualitatively. The baseline tests therefore exhaust the positive comparisons there. On the agreement set $\Gamma_{bs}=(J_{11}\cup J_{00})\cap I$ this implies $g(p,c)=f(p,s)g(a,P_b p)$ with negligible errors for either sign. By (5)–(6), $|\Gamma_{bs}|\ge |A_b\cap I|/2-o(n)$ in the retained mean. If the contrary family has positive mass, take a good $b$ supporting $\Omega(n^2)$ cells $a,s$ with these properties. Each column has distinct entries $c$ by injectivity of $P_s,T_b,P_s$ in succession. Each row has multiplicities at most $K$ within the table. The common set $A_b\cap I$ has linear size and the masks are indexed by $s$. This is precisely the contradiction of [column masks §§2–7](column-masks.md). It works with the restricted table and needs no rate on $N/n^3$.

Choose $l_n\to\infty$ slowly to retain positive mass with (6) and $m_0\ge l_n$. At each such root sample its **whole restricted list**, before imposing (6), and write $B=\{p\in A_b\cap I:g(p,c)g(a,P_b p)=-1\}$. By [one flat side (3)](one-flat-side.md) applied to $1_I f$, the first comparison is
$$
    \frac1n\sum_{p\in B}F(p,s)=\frac{\rho-Q_I}{8}+o_{L^1}(1).
$$
Indeed the atoms of $s$ given the root are at most $1/l_n$, and the unconditional atoms in this law are $O(1/n)$. As in that note, on these incidences the other bit $H(s,P_b p)$ must be zero and $g(p,t)=-\sigma$ outside negligible error by the two baselines. The count divided by $n$ on this last mask is $(\rho-d^I_{bs})/16+o_{L^1}(1)$ by (5) and the cut of $G$ at fixed $b,s$ as $t$ varies injectively. Thus
$$
                 Q_I\ge (\rho+d^I_{bs})/2-o(1)
$$
in probability, in particular on (6). From (4) we obtain $\widetilde Q_I\ge\rho/3$ on positive triangle mass. The portion there at $m_0<\delta/d$ costs $O_\rho(\delta n^3)$ by (4). This proves the first inequality of (1). The second follows by [strip transfer (1)](strip-transfer.md) with shared part $X$. Since $d=o(1)$, the restricted second moment diverges at least as fast as $1/d$, which proves the mixed-incidence assertion.


## 4. Counting the extensions

Here is the strip argument, with the orientations made explicit. Write $E_I$ for the edges whose row is in $I$, and write $d_I(b),d_I(t)$ for their degrees. Count as bad the ordered pairs of distinct edges of $E_I$ sharing a label or sharing a symbol and having equal cross bits, using the original square for the crosses. Both counts are $O(n^2w)$.

At a common symbol $t$ the signed sum of the first cross over ordered pairs including the diagonal is bounded by $n^2\beta(1_I f)$ in absolute value, by testing on the rows and labels of this restricted matching. At a common label use the sum of the **indicator** of the first cross over all labels, including the diagonal:
$$
 \sum_{(r,b,t)\in E_I}\ \sum_{p\in I} F(p,b)G(p,t)
              =\tfrac12\sum_t d_I(t)^2+O(n^3\beta(1_I f)).
$$
Indeed at each $t$ apply the same cut test to the two sets of the previous calculation. The total identity at a common label now follows by subtracting twice this count from $\sum_b d_I(b)^2$ to obtain the both-negative count minus the both-positive count. We have $\sum_b |2d_I(b)-|I||\le n^2\beta(1_I f)$, so $\sum_b d_I(b)^2\le \rho^2 n^3/4+O(n^2w)$ and $\sum_t d_I(t)^2\ge |E_I|^2/n\ge\rho^2 n^3/4-O(n^2w)$. At both axes the both-positive count is at most $12N+n^2$. No quantitative estimate at the common **row** has been used.

Under (2), $w=O(\sqrt n)$ and $1_I f$ has the required uniform integrability by [short extensions §§7–8](short-extensions.md), which apply to real matrices for the trimming estimate. Thus (1) gives the supply at $\ell=\sqrt n$. More generally suppose this supply is given at any $\ell\le n$ with $w=O(\ell)$, without assuming (2). Apply the trimming of that note to $1_I f$, deleting from the list incidences using discarded $r,s$. Also delete incidences when $(r,b,t)$ has more than $Dw$ bad partners in $E_I$ at $b$ or $(r,s,c)$ has more than $Dw$ such partners at $c$. The cost is $O(n^3/D)$ for the partner deletions. The chunk proof in §§3–4 there uses just the bad partners at $b$, and its $\Lambda$ is now restricted to retained rows in $I$. It gives $\Omega(n^3\ell)$ ordered pairs having an occupied internal cross.

When there is just one such cross, switch the indices to put it in one of the following forms. Denote the two incidences by $i,j$, so the root is $a,b,c$ and internal coordinates are $r_i,s_i,t_i$ and $r_j,s_j,t_j$.

| Sole occupied cross | New edge | Old edge used at the pivot | Pair forced by a good angle | Old pair of edges with both crosses missing |
|---|---|---|---|---|
| $F(r_i,s_j)$ | $(r_i,s_j,z)$ | $(r_i,b,t_i)$ | $(b,z)$ | at $b$ |
| $H(s_i,t_j)$ | $(x,s_i,t_j)$ | $(r_j,b,t_j)$ | $(x,b)$ | at $b$ |
| $G(r_i,t_j)$ | $(r_i,d,t_j)$ | $(r_i,s_i,c)$ | $(d,c)$ | at $c$ |

In the first two lines the faulty angle fixes one middle edge and the label of the other incidence, leaving $O(w)$ possibilities for the other middle edge at $b$. The row and internal label of that other edge's incidence give $c$, the symbol and internal label give $a$, and the remaining internal label is determined. In the third line the angle fixes $r_i,s_i,c,t_j$. It leaves $O(w)$ choices for $(r_j,s_j,c)$ at $c$, which determine $b$ from $r_j,t_j$ and $a$ from $s_j,t_j$. Recover $t_i=P_b r_i$. A forced pair always gives a new edge because the third vertex of the completing edge was new and that edge does not contain its other required endpoint.

The counted faulty angles can use edges outside $E_I$. Their **global** count is $o(n^3)$ by the qualitative half regime, so this costs $o(n^3w)=o(n^3\ell)$. For two occupied crosses use [short extensions §5](short-extensions.md) unchanged. This establishes the claimed counts. The argument does not imply a four-edge witness.


## 5. Spectral consequences of the averaging

In fact (3) works on either strip of **any** of the three signs by relabelling. For a matrix $A$ write $\mathcal B_j(A)=(\sum_{i\le j}\sigma_i(A/n)^2)^{1/2}$. Then
$$
      \mathcal B_j(A)\le (4/\rho)\mathcal B_j(1_I A)+o(1)
$$
uniformly in $1\le j\le n$. Use (3) with the corresponding matching family, convexity of $\mathcal B_j$ by [local centres (5)](local-centres.md), and contraction under supported transposition. In particular uniform integrability of the singular squares at scale $\sqrt n$ on a positive strip implies the same property on the whole sign, since it is equivalent to vanishing $\mathcal B_j$ for every $j=o(n)$. This implication was also observed in the parallel review. It does not imply a comparable cut rate outside the strip.

Consequently [one flat side §§4–6](one-flat-side.md) applies globally under the hypothesis of (1) at quadratic count, including the global bias bound. For the upper endpoint the parallel [flipped activation](ramsey/flipped-activation.md) supplies $Q\le0.659010+o(1)$ in probability. No upper endpoint was used for (1).

[DATA] [check_codex_strip_supply.py](code/check_codex_strip_supply.py) tested 82,539 nonempty strips, 247,508 Gram inequalities and 301 recoveries of ordered one-cross pairs across the three orientations. The estimates on approximation errors and the existence of the triangle supply are hand arguments.

