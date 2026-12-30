# Local spectral fractions on ordinary rectangles

[JOINT CONSEQUENCE, provisional hand proof] This uses p1157 [rectangle residuals (10)](../rectangle-residuals.md) on arbitrary lists. It adds a spectral fraction on every list, a conditional estimate from empty rectangles, and a bound on the number of low-multiplicity completions of almost every three-coordinate choice. We impose no cut hypothesis on the selected projection.

## 1. Statement

Use the half regime, $N=o(n^3)$, and $K(S)=o(1)$ for $S\subset Y$ of density $\rho=|S|/n$ bounded below. Write $G_S(y,z)=1$ when $(y,e,z)\in E$ for some $e\in S$, $G=G_Y$, $g=2G-1$. Define $B(l)=\sum_{i\le\lceil l\rceil}\sigma_i(g/n)^2$, extended by $1$ beyond $n$. Select any list $\mathcal L$ of ordinary rectangles without repeated occurrences, with repetitions of coordinates allowed,
$$
  \begin{array}{c|cc}
     &u&v\\\hline
   j &x&a\\
   o &y&r
  \end{array}
  \qquad j,o\in S,\quad
      x=T_j u,\ a=T_j v,\ y=T_o u,\ r=T_o v .
$$
Here $T_e$ inverts the matching $P_e$ of rows to symbols at label $e$. Write $q$ for the multiplicity of $(x,a,y,r)$ **in this list**, counted at each occurrence. For every $A_n\to\infty$ we have
$$
             \boxed{\quad n^{-4}\sum_{\mathcal L}
                         (\rho-B(A_n q))_+=o(1).\quad}             \tag{1}
$$
If $G_S$ meets every dense rectangle, in the sense of a positive lower limit in the full denominator for any two sets of relative sizes bounded below, one may replace $\rho$ by $1$ in (1). In particular uniform cut convergence of $G_S$ to $\rho/2$ suffices, as in rectangle residuals (2). All results transpose to entries in $Z$.

For a fixed $0\le b<1$, call an occurrence low if $B(A_n q)\le b$. Write $m=\min(1-\rho,b)$. At almost every admissible $(j,o,u)$, the number of $v$ completing a low occurrence is at most
$$
                         \left(\frac{m}{4}+o(1)\right)n.       \tag{2}
$$
The corresponding unrestricted count in the full square is $(1/4+o(1))n$. Here and below almost every means with $o(n^3)$ exceptions, or equivalently that the normalized positive excess has vanishing mean. The bound also holds when fixing $(j,o,v)$, by column exchange. In particular
$$
        n^{-4}\#\{\text{low occurrences}\}
                         \le\frac{\rho^2}{16}m+o(1).              \tag{3}
$$
If $b$ is bounded below $\rho$ by a fixed gap, (1) gives the stronger $o(1)$ in (3).

For example in the full square let $d_\epsilon=\min\{l:B(l)\ge 1-\epsilon\}$, $0<\epsilon<1$. Then except on $o(n^3)$ admissible triples, at least a fraction $\max(\rho,\epsilon)-o(1)$ of all completions have $q\ge d_\epsilon/A_n$. This improves a merely positive average proportion. The slowly diverging $A_n$ is arbitrary. It cannot simply be replaced by a fixed constant with the same exceptional-set conclusion.

## 2. What the weighted residual estimate implies

Take a sublist $\mathcal B$ with multiplicities at most $M$, and a separated rank $k$ with $M/k\to0$, $\sqrt k\,\sigma_{k+1}(g/n)=o(1)$. Write $D$ for the first $k$ singular terms of $g$ in entry units, $U=g-D$, and put
$$
  W(y,r)=n^{-2}\#\{\text{occurrences in }\mathcal B
                      \text{ with bottom entries }y,r\},\qquad
  \Delta=\mathbb E W.
$$
The labels $j,o$ suffice at fixed $y,r$, so $0\le W\le1$. The input [rectangle residuals §§2–4](../rectangle-residuals.md) is
$$
                \mathbb E_{y,r,z} W(y,r)G_S(y,z)U(r,z)^2=o(1).    \tag{4}
$$
All expectations use the full parts. The graph $G_S$ has row and column densities $\rho/2+o_{L^1}(1)$ by the cuts of $F,H$ and Latin uniqueness. It is dominated by $G$, of cut density $1/2+o(1)$. The row squares of $D$ have means $B(k)+o_{L^1}(1)$, by [adaptive triangles §2](../adaptive-triangles.md). The complementary row squares of $U$ have means $1-B(k)+o_{L^1}(1)$, since in every row the two pieces are orthogonal. All row norms are at most one.

Here is a short proof of (1). In the weighted square norm of (4), $D$ and $g$ differ negligibly. Thus
$$
  \tfrac{\rho}{2}\Delta+o(1)
   =\mathbb E W G_S D^2
   \le \mathbb E W G D^2
   = \tfrac12\Delta B(k)+o(1).                                   \tag{5}
$$
For the last equality at each fixed $y$ replace $D^2$ by $Dg$. The error is a pairing of $U$ with $D$ weighted on each axis separately, so it costs at most $\sqrt k\,\sigma_{k+1}(g/n)$ by nuclear norm duality. At each $r$ the weights $W(y,r)$ and $D(r,z)g(r,z)$ have probability norms at most one. Hence the vanishing probability operator norm of $G-1/2$ removes it. Apply row orthogonality and spread to conclude (5).

On any contrary subsequence for (1) select a positive-mass list where $B(A_n q)\le\rho-\eta$ for a fixed $\eta>0$. Let $M$ be the largest original $q$ on this list. Thus $A_n M<n$ and the new multiplicities are at most $M$. A dyadic $k$ between $\sqrt{A_n}M$ and $A_n M$ is separated, because the sum of $k\sigma_{k+1}^2$ on dyadic ranks is bounded by an absolute constant using the preceding intervals. This contradicts (5). For the low list in §1 choose $M,k$ the same way, with $B(k)\le b$. We can ignore empty lists.

## 3. Empty rectangles and the support of low completions

For any $I\subset X,J\subset Z$ of relative sizes $\alpha,\beta$ bounded below with $\int_{I\times J}G_S=o(1)$, the following bounds hold:
$$
           \alpha,\beta\le1-\rho+o(1),\qquad
                         \alpha+\beta\le1+o(1).                   \tag{6}
$$
Indeed $I$ has incident mass $\rho\alpha/2+o(1)$, which outside $J$ is at most $\alpha(1-\beta)/2+o(1)$ by domination and cut. Exchange the parts. Also that mass must fit inside the total mass incident to $Z\setminus J$, at most $\rho(1-\beta)/2+o(1)$.

Use (4) on the low list. Choose $\eta_n\downarrow0$ sufficiently slowly and write
$$
 I_r=\{y:W(y,r)\ge\eta_n\},\qquad J_r=\{z:|U(r,z)|\ge\eta_n\}.
$$
For all but $o(n)$ rows $r$ we obtain
$$
       \int_{I_r\times J_r}G_S=o(1),\qquad
               |J_r|/n\ge1-B(k)-o(1)\ge1-b-o(1).                 \tag{7}
$$
The first follows from (4) with loss $\eta_n^{-3}$ and Markov. For the second let $t_r=\mathbb E_z U(r,z)^2=\mathbb E_z U(r,z)g(r,z)$. Then $t_r\le\eta_n+\sqrt{t_r|J_r|/n}$. Use row spread and $1-b>0$. In particular no entrywise bound on a singular projection has been assumed.

By (6) we have $|I_r|/n\le m+o(1)$ for almost every $r$. Otherwise a contrary sequence of rows violates (6) using (7). When $G_S$ meets every dense rectangle we instead have $|I_r|/n=o(1)$ for almost every $r$, hence $\Delta=o(1)$ for every fixed $b<1$. This proves the strengthening of (1). More generally (7) only requires testing empty rectangles whose symbol side has relative size at least $1-b-o(1)$ to exclude that low list. The total mass of low occurrences off $y\in I_r$ is $o(1)$ by the definition of $W$. Apply the same proof after exchanging $u,v$ and the two entry columns. This gives sets $R_y$ of size at most $(m+o(1))n$ for every $y$, after setting exceptional ones to the empty set, with
$$
        \#\{\text{low occurrences with }r\notin R_y\}=o(n^4).      \tag{8}
$$
In this exchange the original multiplicities are unchanged under the bijection on ordered tuples.

## 4. Localizing to three fixed coordinates

At fixed $y$ the cut of $F$ gives
$$
    \mathbb E_o\left|n^{-1}|A_o\cap R_y|-|R_y|/(2n)\right|=o(1)
$$
uniformly, with $A_o=\operatorname{dom} P_o$. Hence for almost every $(o,u)$ with $y=T_o u$ defined the set $V_{ou}=P_o(A_o\cap R_y)$ has size at most $(m/2+o(1))n$. Indeed the change $(o,y)\mapsto(o,u)$ is injective. For each $(o,u)$ the cut of $H$ now gives $|B_j\cap V_{ou}|=|V_{ou}|/2+o(n)$ for almost every $j$, uniformly in the initial choice, with $B_j=\operatorname{im}P_j$.

This calculation gives a bound $(m/4+o(1))n$ on the number of symbols $v$ at fixed $(j,o,u)$. The unrestricted number at these three coordinates is $|B_j\cap B_o|=(1/4+o(1))n$ by the cut, since the free symbol is in $Z$ and ranges over all symbols. The two labels are already fixed. All low completions by (8) lie in $B_j\cap V_{ou}$ apart from $o(n)$ errors for almost every admissible triple. There are $(\rho^2/4+o(1))n^3$ admissible triples by the cut of $H$. This gives (3).

## 5. Finite checks

[DATA] [Integer checks](check_rectangle_fractions.py), seed 1157356, used 112 partial tables in both input orientations. They checked 36,977 list occurrences, including 14,562 selected by an upper multiplicity cutoff, 2,016 empty-rectangle estimates retaining finite discrepancy terms and 23,862 three-coordinate completion bounds. The row test uses exact block projections, including 83 nonzero weighted tests with both pieces present. This checks the new finite accounting. It does not test the asymptotic transfer (4) or the spectral separation argument.

