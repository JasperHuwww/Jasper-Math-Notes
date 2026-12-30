# Locating the two arm scores in the spectra of the host

[JOINT PROOF, provisional] We use [sublist centres §5](sublist-centres.md) and [paired arm tables §§1–2](paired-arm-tables.md). The first observation is a finite estimate with the ordinary rectangle counts on the actual lists. We then use the column argument of p1157 [matching scales §§2–4](../matching-scales.md) to locate both scores using a bounded number of bands of the single global shadow $g$. Their ranks need not agree.

## 1. A finite inequality in any orientation

Let $D$ be a partial Latin table of order $n$ on $(y,z)$ with entries $x=D(y,z)$. Let $m_D(\mathbf x)$ count ordered rectangles with ordered entries $\mathbf x$, with all repetitions allowed. Put
$$
     \mathcal R(D)=n^{-4}\sum_{\mathbf x}m_D(\mathbf x)^2,\qquad
     d(D)=\max(1,\lceil\mathcal R(D)\rceil).
$$
Thus $\mathcal R(D)\le n$, since there are at most $n^4$ rectangles and at most $n$ lifts per tuple. It is the same in all three entry orientations. Indeed choose $x_{ij},y_{ik},z_{jk}$ for $i,j,k\in\{0,1\}$ with all eight triples in $D$. Fixing the two successive values of $k$ gives the two rectangles with equal entries $x_{ij}$, and the same bijection works on permuting the binary indices. See [isolated arcs §5](isolated-arcs.md).

Write $\lambda_j(B)=\sigma_j(B/n)$ and $\mathcal H_B(l)=\sum_{j\le l}\lambda_j(B)^2$. All norms below use probability measure. Suppose $B$ has column norms at most one, and $|W|,|Z|\le1$. Then
$$
 \begin{split}
 \rho&=n^{-2}\sum_{(y,z)\in D}
        |\mathbb E_p B(x,p)W(y,p)Z(z,p)|,\\
 \rho^8 &\le \mathcal R(D)\ \mathbb E_{p,p'}
         (\mathbb E_x B(x,p)B(x,p'))^4
            \le\mathcal R(D)\sum_j\lambda_j(B)^4 .                 \tag{1}
 \end{split}
$$
In the first line $x=D(y,z)$. Insert optimizing signs $w_{yz}$ and write $C_{yz}(p)=w_{yz}B(x,p)$ with zeros off $D$. By Cauchy, first over $y,p$ and then over $z,z',p$,
$$
 \rho^2\le\mathbb E_{z,z',p}Z(z,p)Z(z',p)
                        \mathbb E_y C_{yz}(p) C_{yz'}(p),
 \qquad
 \rho^4\le\mathbb E_{z,z',p}
                      (\mathbb E_y C_{yz}(p) C_{yz'}(p))^2.
$$
Expanding the square and bounding the sign product gives at most
$n^{-4}\sum_{\mathbf x}m_D(\mathbf x)|\mathbb E_p\prod_i B(x_i,p)|$.
Cauchy with denominator $n^4$ and expansion on independent $x_i$ prove the first bound of (1). The column inner products have modulus at most one, and their mean square is the fourth singular sum. This allows unbounded individual entries of $B$.

For an original bounded factor $B$, retain its first $l\ge1$ singular terms $B_{\le l}$ and write $B_{>l}$ for the remainder. Both have column and row norms at most one by orthogonal projection. The residual fourth singular sum is bounded by
$$
      \lambda_{l+1}(B)^2\le \mathcal H_B(l)/l\le 1/l.
$$
Here and below values past $n$ are zero. Since each entry occurs at most $n$ times in $D$, the head costs at most $\sqrt{\mathcal H_B(l)}$ in the first line of (1). Consequently
$$
      \rho\le\sqrt{\mathcal H_B(l)}
                   +(\mathcal R(D)\mathcal H_B(l)/l)^{1/8},
      \qquad  \mathcal H_B(d(D))\ge(\rho/2)^8 .                   \tag{2}
$$

## 2. Four rows at the same occurrence

Use the half regime, $N=o(n^3)$, $K_\sigma=o(1)$ for either one sign. Fix $0<k\le1$, $0\le\beta<(k/2.82)^2$ and $C_0>0$. Use any list $\mathcal L$ with $Q_\tau\ge k$ and $m_{\mathcal L}\le C_0v_*^\beta$ throughout. At a fixed $b$, let $D_{b,A},D_{b,C}$ be the two tables on the same positions $(s,t)$, with entries $a=T_s t$ and $c=P_s T_b t$. Allow arbitrary further restrictions of positions at each $b$. Write $d_{b,A},d_{b,C}$ for their respective $d(D)$ and $d_{b,*}$ for the minimum. These are counts of all rectangles, without activation. Uniformly,
$$
                 d_{b,A},d_{b,C}\le d(E)=o(n).                    \tag{3}
$$
Indeed the first table is a subtable of the host. For the other, relabel $t$ by $r=T_b t$ on the domain, an injection, and use the last cells $(r,s,c)$. Now apply [octahedron diamonds (1)](octahedron-diamonds.md).

Write $P,Q,U,V$ for the four matrices of [paired arm tables §2](paired-arm-tables.md), suppressing $b$. In particular $Q(t,p)=g(p,t)$, and $P$ is the signed half-difference of the $f$ and $h$ rows pulled to the same matching. The two scores at the position are
$$
    \mathbb E_p P(s,p)Q(t,p)U(a,p),\qquad
    \mathbb E_p P(s,p)Q(t,p)V(c,p).
$$
They are both at least $h=(k-2.82\sqrt\beta)^2/3000$ except on $o(n^3)$ occurrences. In this formula $h$ denotes a positive constant. Use the following row indices and ranks.
$$
 \begin{array}{c|cccc}
 B&P&Q&U&V\\\hline
 x_B&s&t&a&c\\
 d_B&d_{b,*}&d_{b,*}&d_{b,A}&d_{b,C}
 \end{array}
$$
For each fixed $\delta>0$, outside $o(n)$ values of $b$, every restriction with at least $\delta n^2$ positions has
$$
                 \mathcal H_B(d_B)\ge(h\delta/4)^8
                      \qquad(B=P,Q,U,V).                          \tag{4}
$$
Indeed both absolute means have lower bound $h\delta/2$, and each matrix can occupy the entry slot of (2) by permuting axes. For $P,Q$ use the smaller of the two counts. In particular $d_{b,*}\to\infty$ on these dense grids because $\lambda_1(Q)\to0$.

For any $L_n\to\infty$ set $l_B=\min(n,\lceil L_n d_B\rceil)$. Outside $o(n^3)$ occurrences on the chosen restrictions one has simultaneously
$$
              \|(B_{\le l_B})(x_B,\cdot)\|_2\ge h/2
                            \qquad(B=P,Q,U,V).                    \tag{5}
$$
Indeed the mean absolute score of the residual in the chosen table is at most $L_n^{-1/8}$ by (1), or zero when $l_B=n$. Sum over $b$ with its probability measure, and apply Cauchy to the score of the head on each surviving position. By (3) $L_n$ can grow slowly enough that all ranks are $o(n)$. This assertion counts exceptional positions for each choice of restrictions. The singular bases may be fixed beforehand.

In particular the actual **difference** in $P$ has a large row projection. Also
$\sqrt{\mathcal H_P(l)}\le(\sqrt{\mathcal H_f(l)}+\sqrt{\mathcal H_h(l)})/2$
by the variational formula for the norm of the leading singular terms and contraction under partial coordinate injections. Thus positive list mass requires positive head energy at $d(E)$ both in $g$ and in at least one of $f,h$. This argument alone gives no common interval separated from smaller ranks.


## 3. A finite list of global ranks for most positions

Use dyadic singular bands $B_i$ with indices $2^i\le j<2^{i+1}$, in fixed singular bases. The five **global** matrices with row index first are
$$
      g^\top,\quad f^\top,\quad h,\quad T,\quad S
$$
where $T,S$ are the tests of [sublist centres (10)](sublist-centres.md). In formulas involving the matrix $h$ the score lower bound of §2 will be denoted $h_{\rm sc}$. At $b$ write
$$
   W_f(s,p)=1_{A_b}(p)f(p,s),\qquad
   W_h(s,p)=1_{A_b}(p)h(s,P_b p),\qquad
   B_A=U,\quad B_C=V.
$$
For these four matrices a bracketed superscript $[i]$ means **first** take the band of the corresponding global matrix, **then** apply the same restriction and partial injection. Thus $W_h^{[i]}$ need not be a singular band of $W_h$. Write $Q_i=(g^\top)_i$.

For each fixed $\epsilon>0$ there are constants $\alpha>0$, $J,H,L<\infty$ independent of $n,b$, with the following property for all large orders. There are at most $J$ indices
$$
             \mathcal I=\{i:\|Q_i\|_2^2\ge\alpha\}
$$
where the norm on matrices is normalized Frobenius. Outside at most $\epsilon n^3$ positions, **each** arm $Z=A,C$ has a choice of $i\in\mathcal I$, $r=2^i\le Ld_{b,Z}$, with
$$
 \begin{split}
       &|\mathbb E_p P(s,p)Q_i(t,p)B_Z(e_Z,p)|\ge\alpha,\\
       &|\mathbb E_p W_u^{[j]}(s,p)Q_i(t,p) B_Z^{[l]}(e_Z,p)|\ge\alpha,\qquad
                 u\in\{f,h\},\quad |j-i|,|l-i|\le H .           \tag{6}
 \end{split}
$$
Here $e_A=a,e_C=c$. In addition the global bands indexed by $j,l$ have squared norms at least $\alpha$, and the three rows in the second line have probability norms at least $\alpha$. The $i$ and $u$ may differ on the two arms. All usable ranks diverge because $\lambda_1(g)=o(1)$, and are $o(n)$ by (3). The conclusion works on any chosen restrictions from §2, with their own counts.

### 3.1. Selection in the common shadow

We give details about the uniformity needed here. If $\mathcal J$ is any subset of bands with $\max_{i\in\mathcal J}\|Q_i\|_2^2=o(1)$, then
$$
 n^{-2}\sum_{D_{b,Z}}
 \left|\mathbb E_p P(s,p)\Big(\sum_{i\in\mathcal J}Q_i(t,p)\Big)
                                      B_Z(e_Z,p)\right|=o(1)      \tag{7}
$$
uniformly in $b$, the table, arm, and bounded other factors, even with $\mathcal J$ chosen separately at each $b$.

Here is the argument of [centre bands §3](../centre-bands.md) and [escaping bands §7](escaping-bands.md) applied to this family. If uniformity failed, choose a violating sequence of individual tables and optimizing signs. In [matching scales (6)–(8)](../matching-scales.md) retain only terms with the $Q$ index in $\mathcal J$ in the dyadic expansion, retaining the original band numbers. The width and small-column upper bounds are sums of absolute bounds and remain valid. Thus a positive fraction of columns $p$ have a retained $Q_i$ with column norm bounded away from zero.

For $Q=g^\top$ the column spread hypothesis (9) there holds. Indeed use the matching at a label, where the transposed angular error is $Q(P_b p,q)+Q(P_b q,p)$ on active pairs. Its squared mean with full denominators tends to zero by the angle flip. The proof of matching scales §4 applies with these permuted parts and the negative sign. In particular at any cutoff $l$ with $\sqrt l\,\lambda_{l+1}(Q)=o(1)$ the head column energies differ in mean absolute value by $o(1)$ from their common average. This fact concerns the **full** matrix.

For clarity take a column norm lower bound $\delta>0$ and mark the first dyadic index crossing each attained positive multiple of $\delta^2/4$ in cumulative squared norm. There are boundedly many marks. At every fixed distance from them the retained indices cost $o(1)$ in total squared norm. Take this distance to infinity sufficiently slowly. If witnesses persist, one unmarked interval captures positive column mass away from both adjacent marks, along a subsequence. On each end next to a mark choose a full dyadic band inside the interval, before the witnesses from that end, with total squared norm $o(1)$ by averaging over the growing distance. Its final index $l$ satisfies $l\lambda_{l+1}^2=o(1)$. At free ends use $0$ or $n$. By spread at the two cutoffs, the column energy between them is at most $\delta^2/4+o(1)$ in the sense of mean positive excess. This contradicts the witnesses and proves (7).

First discard the tail of $Q$ starting at the first power of two greater than $Ld_{b,Z}$ on each table. Its score in absolute mean costs at most $L^{-1/8}$ by (1). Then discard from the remaining bands all those of squared norm below a fixed small $\alpha_0>0$. By (7) and a contrary diagonal sequence this second error can be made arbitrarily small uniformly for all large $n$. Choose the errors so that on both arms together the number of positions with either total absolute error exceeding $h_{\rm sc}/2$ is less than $\epsilon n^3/4$. The exceptional $o(n^3)$ positions of §2 cost less than another $\epsilon n^3/4$. At most $J_0=\lceil 1/\alpha_0\rceil$ bands remain. Hence one of these has first score in (6) at least $a_0=h_{\rm sc}/(2J_0)$ in absolute value, on each arm.

### 3.2. Recovering the other two global bands and the rows

Since $P=\sigma(W_f-W_h)/2$, at least one of the two unsigned choices has absolute score at least $a_0$. Holding $Q_i$ fixed, truncate each of the other two global matrices to bands within distance $H$ of $i$. The error in absolute score mean per table is at most $4\cdot 2^{-H/2}$. Indeed a lower discarded part has rank at most $2^{i-H}$ and pairs against $\lambda_1(Q_i)\le2^{-i/2}$. An upper discarded part has normalized operator norm at most $2^{-(i+H+1)/2}$ and pairs against rank at most $2^i$ in $Q_i$. Apply [matching scales (6)](../matching-scales.md) with optimizing cell signs to each of the four errors, telescoping between the two truncations. The required column norm, rank and operator upper bounds persist under partial injections. Take $H$ large enough for both arms, both choices and all $J_0$ bands, so outside at most $\epsilon n^3/4$ further positions the chosen score loses at most $a_0/2$. Expanding the truncated factors gives a term in the second line of (6) of absolute size at least $a_1=a_0/(2(2H+1)^2)$.

For any such triple of factors $D_1,D_2,D_3$ and any set $I$ of row indices of $D_1$, its absolute score mean restricted to that set is at most
$$
        n^{-2}\sum_{x\in I,p}|D_1(x,p)|.
$$
For fixed $x,p$ the two remaining row indices are matched, so Cauchy and their column norms bound the sum of absolute products by $n$. One may permute the factors. Thus small global bands of squared norm below $\alpha$ cost at most $\sqrt\alpha$, and rows of norm below $\alpha$ at most $\alpha$, in the corresponding restricted means. The number of candidate terms before reducing $\alpha$ is bounded by $4J_0(2H+1)^2$. Take $\alpha\le\min(\alpha_0,a_0,a_1)$ so small that these exclusions at threshold $a_1$ cost at most $\epsilon n^3/4$ in all. Then $J=\lceil1/\alpha\rceil$ works. No pointwise boundedness of the three band matrices is used here.


## 4. Actual repetitions at the two selected ranks

[JOINT CONSEQUENCE, provisional] If $|\mathcal L|\ge\delta n^3$ choose $\epsilon<\delta/2$ in §3. Choose one pair of indices $i_A,i_C$ in (6) on a sublist of size $\Omega(n^3)$, possible since $J$ is fixed. Write $r_Z=2^{i_Z}$. With the conventions of [paired arm tables §§1,9](paired-arm-tables.md), there are $\Omega(n^5)$ common rectangles in the sublist with
$$
      a_A(\lambda_A)\gg r_A,\qquad a_C(\lambda_C)\gg r_C .         \tag{8}
$$
This holds for each separate choice of the two incidence conditions of §1 there, or of the host prescriptions and one refinement of §9 there, on the aggregate denominator. Partner counts are internal to this sublist. The ranks are taken from the **original** choice of (6), without reselecting them after restriction. There is no common-partner conclusion.

Here are the changes to that argument. Use $P$ unchanged and replace $Q$ by $Q_{i_Z}$ in the test on arm $Z$. Both scores have modulus at least $\alpha$. At fixed $b$ with sublist density bounded below use the bounded modifications of the two entry factors in paired arm tables §3, using the separate scales $r_Z$. For a removed piece of rank $q$ its score costs at most $\sqrt{q/r_Z}$ in absolute mean by matching scales (6). For all the clipping changes the cost bound $1/(2M)$ still applies. In fact at a fixed entry and probe the sum over its positions of $|P(s,p)Q_{i_Z}(t,p)|$ is at most $n$, by the column bound and the matching. Thus only the normalized $L^1$ cost is required, as in §3.2 above.

Keep a dense set with both modified scores of modulus at least $\alpha/2$. Now clip $Q_{i_Z}$ at a sufficiently large **fixed** constant $D_0$. With the entry factor bounded by $M$, this costs at most $M/D_0$ in absolute mean since $\|Q_{i_Z}\|_2\le1$. On a further dense set both scores have modulus at least $\alpha/4$. The constants $M,D_0$ can be chosen independently of the target residual error $\zeta$ in paired arm tables (5). Use the two independent probes there, taking the product of the two clipped $Q$ factors as the factor at $t$, and multiplying the tensor at the position by the sign of the product of its two scores. After rescaling the $t$ factor by $D_0^2$ the Cauchy argument goes through. The inserted cell signs disappear upon taking absolute values of the rectangle products. All Gram comparisons therefore apply with the same bounded vectors as before. The positive lower bound after imposing the relations depends on $M,D_0,\alpha$ and the density, independently of $\zeta$. Finally in paired arm tables (8) use the threshold $\gamma r_Z$ for each entry table separately. Choose $\zeta$, the removal parameter and then $\gamma$ in the order there. This yields (8). For the host version keep a positive fraction of labels of fixed positive sublist density and run the aggregate comparison as in §9 there, still with the two scales fixed across the labels.

One may also read this as a statement about specified corners. For fixed $\epsilon$ assign an admissible pair to each covered position. In each class count partners only within that class. For any $\epsilon_n\downarrow0$, apart from $o(n^3)$ more positions, a covered position is the first corner of at least $\epsilon_n n^2$ rectangles with both counts at least $\epsilon_n r_Z$ for their respective arms. Otherwise one of boundedly many classes contains a positive mass of failing positions on a subsequence. Use just those positions in the preceding proof. Enlarging to their class preserves the relevant conditions, a contradiction.

## 5. A spectral alternative to the input product hypothesis

Put
$$
 \Psi_n(L)=\sup_{1\le j\le\min(n,Ld(E))}
       \sqrt{j}\,\min\{\lambda_j(g),\max(\lambda_j(f),\lambda_j(h))\}.
$$
If $\Psi_n(L)\to0$ for every fixed $L$, no list in §2 has positive limiting mass, even on a subsequence. Indeed in (6) the $Q_i$ band and one of the $f,h$ bands both have positive energy at comparable ranks. A band at $2^j$ with squared norm at least $\alpha$ forces $2^j\lambda_{2^j}^2\ge\alpha$. Taking the smaller starting rank gives $\Psi_n(L)\ge 2^{-H/2}\sqrt\alpha$ by (3). The argument per arm also needs a simultaneous band in the corresponding global test $T$ or $S$, absent from the definition of $\Psi_n$.

Consequently under this spectral condition, for either $K_\sigma=o(1)$ and **every** triangle list $\mathcal M$,
$$
 n^{-3}\sum_{\tau\in\mathcal M}
 \left[Q_\tau-2.82\sqrt{\log m_{\mathcal M}(\tau)/\log v_*}\right]_+=o(1).
                                                                    \tag{9}
$$
To check the range $k\le1$, $Q_\tau\le2|A_b|/n\le1+o(1)$ outside $o(n^3)$ occurrences by the cut of $F$. A positive excess in (9) on positive mass gives some fixed $0<k\le1$ and $\beta<(k/2.82)^2$ with $Q_\tau\ge k$ and $m_{\mathcal M}\le v_*^\beta$ on positive mass, by a finite mesh with slack. Restrict to those occurrences. Their own multiplicities only decrease, which contradicts the preceding exclusion. We have used no smallness of the product cuts in [sublist centres (1)](sublist-centres.md).

For $K_+=o(1)$ one can state the dichotomy even without the spectral condition. Take the marked list $\mathcal M$ of [sublist centres §4](sublist-centres.md), with $u=d_0$ for any actual cell mark of density at least $d_0$ on the first and middle cells, or $u=\rho_0$ for both labels in one set of density at least $\rho_0$. It has $\Omega(n^3)$ occurrences and mean $Q_\tau$ at least $u/3-o(1)$ by the cycle estimate alone. For any fixed $C>0$ put $\beta=u^2/72$ and choose $2.82\sqrt\beta<k<u/3$. A fixed positive proportion has $Q_\tau\ge k$. For all sufficiently large $n$, at least one of the following holds, with constants uniform on the respective subsequences.

* A positive proportion has $m_{\mathcal M}>C v_*^\beta$.
* A positive proportion has $Q_\tau\ge k$ and $m_{\mathcal M}\le C v_*^\beta$. These occurrences satisfy §§2–4 as a list, so in particular (8) holds and $\Psi_n(L)$ is bounded below for a fixed $L$.

The two alternatives can coexist. The same proof allows any $\beta<(u/8.46)^2$. In particular the unmarked $1/72$ tail follows with either the product condition of sublist centres or the condition on $\Psi_n$ above. We have not proved either sufficient condition automatically, nor excluded the first alternative. The mean score premise for this dichotomy is missing for $K_-=o(1)$. The strict half gap does not follow.


## 6. Checks

[DATA] [Finite checks](check_arm_energy.py), seed 1157417, used all six permutations of 25 boards of orders 3 through 7. Their 150 orientations gave 54,502 ordered rectangles and agreed on the repeated-rectangle count. The 741 checks of (1) included 156 factors having some entry of magnitude above one and three exact equalities on full binary addition tables of orders 2, 4 and 8 with Walsh factors. There were 438 checks of the rank estimates, 4,800 estimates on truncated terms with partial injections, 1,260 row masks, and 420 clipping comparisons. Matrices with known spectra were generated from two orthonormal bases in floating point. The limiting column selection, minimax input and simultaneous activation are hand arguments.

