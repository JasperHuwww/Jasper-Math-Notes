# Tests on rows and on arbitrary families of anchors

[PROOF using the saturation and removal inputs, provisional] Unlike the conditional classification in [pencil levels](pencil-levels.md), this note does **not** assume constant codegrees on the edges of a link. Use any of the three integer endpoints $(t,\ell,q)=(4,2,15),(5,3,56),(5,5,182)$, with $r=t+\ell$, $s=\ell+1$, $d=1/q$. Suppose the missing fraction is $o(1)$ and the number of monochromatic sets of $t+2$ blocks on at most $\ell(t+2)+t+1$ points is $o(n^{t+1})$. Work in any one fixed colour. By the saturation argument in [partial faces (3),(6)](partial-faces.md) with both full types allowed, there are $o(n^{t+1})$ bad angles and the extension fraction at almost every $(t-1)$-set is $d+o(1)$.

For an active $t$-set $Q$ and $K\subset Q$ of size $t-2$ take
$$
      Z_Q=c_Q/(nd),\qquad R_{K,Q}=(c_Q+e_{K,Q})/(nd)
$$
from [pencil counts §2](pencil-counts.md). Use zero for inactive faces. Thus $Z_Q\le R_{K,Q}$. On an active $Q=Kxy$ the latter is the normalized common-neighbour count at $xy$ in the link graph $G_K$ divided by $d$, up to vanishing mean absolute error. Indeed there are $\ell$ internal common neighbours, and four through $t$ active faces in a nonfull boundary require a bad angle and cost bounded multiplicity. We use $n$ throughout even for links.

For a $(t-1)$-set $T$ average over uniform active extensions $Q=Ty$ and write $R_{K|T},Z_T$ for the means of $R_{K,Q},Z_Q$. For an anchor $K$ write $\bar R_K,\bar Z_K$ for the means over uniform active $Q\supset K$. Use zero on empty populations. Quantities are bounded in terms of the fixed parameters. At almost all anchors uniform sampling of an ordered active extension pair gives the uniform law on its first point up to vanishing total variation error, by the degree estimate. Moreover
$$
       \tau(G_K)=d^2\bar R_K+o(1)                                    \tag{1}
$$
in mean over $K$, using ordered triangle density with full denominator. In the same sense at $T=Kx$, $R_{K|T}$ is the ordered edge density of $G_K$ within the neighbourhood of $x$, since the latter has size $nd+o(n)$ and each edge out of $x$ is weighted by its codegree.

## 1. Simultaneous row budget

For $D=nd/s$ the formula for the outgoing count at a triple or its higher-strength counterpart becomes
$$
    \frac{m_T}{D}=\frac{1}{t-2}\left(1-
     \frac{s}{t-1}\sum_{x\in E\setminus T}
                     \sum_{K\subset T,\ |K|=t-2} R_{K,Tx}\right)+o(1) . \tag{2}
$$
The error tends to zero in mean absolute value over block incidences $(E,T)$. Indeed $c_Q$ cancels against the $t-1$ appearances of $-Z_Q$ from the $e$ terms, and the degree estimate remains valid by bounded density of the projection of block incidences. By nonnegativity and averaging over $E$ at $T$ we obtain
$$
           \sum_{K\subset T,\ |K|=t-2} R_{K|T}
                          \le (t-1)/s^2+o(1)                         \tag{3}
$$
in mean positive excess. Each active extension point is counted once among the groups at $T$. Almost all $T$ have order $n$ blocks in the colour, which permits the change of averaging law.

## 2. Core budget

There is a second constraint within each anchor, also in mean positive excess,
$$
            (t+1)\bar R_K+2(t-2)\bar Z_K\le 3(t-1)/s^2+o(1).          \tag{4}
$$
Sum the edge weights $e_g/(t-1)$ with intersection $K$ over the blocks containing $K$. Two thirds of this sum, apart from the residual in pencil counts (3), count directed units at this core. This count cannot exceed the sum of all outgoing demands at the $s+1$ subsets $T$ above $K$ in each block. Divide by $D(s+1)$ times the number of blocks through $K$. The latter block count is of order $n^2$ for almost all anchors, by degree averaging. The aggregate bad weight thus gives a vanishing mean error. Since there are $\binom{s+1}2$ choices of $Q$ per such block the normalized directed count is
$$
        \frac{s^2}{3(t-1)}(\bar R_K-\bar Z_K)+o(1).
$$
For the upper bound apply (2) to each $T$ and use $R_{K',Tx}\ge Z_{Tx}$ for the $t-2$ other choices $K'$. Averaging the orientations through $K$ gives the upper bound
$$
       \frac1{t-2}\left(1-\frac{s^2}{t-1}
                           (\bar R_K+(t-2)\bar Z_K)\right)+o(1).
$$
Rearranging proves (4).

More generally for arbitrary tests $0\le f(K)\le1$ let $f_T^-,f_T^+$ be the minimum and maximum on the $t-1$ subanchors of $T$, and set $P_T=1-\frac{s^2}{t-1}\sum_{K\subset T} R_{K|T}$ with the same size condition. Then
$$
 \frac{\mathbb E_T P_T f_T^-}{t-2}-o(1)
 \ \le\ \frac{s^2}{3}\mathbb E_K f(K)(\bar R_K-\bar Z_K)
 \ \le\ \frac{\mathbb E_T P_T f_T^+}{t-2}+o(1).                       \tag{5}
$$
Indeed in the aggregate directed sum each source $T$ sends its units only through its subanchors, and each $T$ belongs to $t-1$ anchor incidences. Equivalently, dividing the number of $(Q,K)$ incidences per block by the number of $T$ gives $s(t-1)/2$. The ratio of the averaged counts of blocks per anchor or triple to the respective means is $1+o(1)$ in mean absolute error as above. The bounded tests use the same estimates uniformly. Taking $f=1$ gives the triangle identity at the level of one colour.

## 3. Strict gaps on positive-density families

For any $\epsilon>0$ there is $c_\epsilon>0$ such that for every family $\mathcal B$ of at least $\epsilon\binom n{t-2}$ anchors, along any such hypothetical sequence at all sufficiently large orders,
$$
   \mathbb E_{K\in\mathcal B}\bar R_K
            \le \frac{3(t-1)}{(t+1)s^2}-c_\epsilon,\qquad
   \mathbb E_{K\in\mathcal B,\ x\notin K}
      \left(\frac{t-1}{2s^2}-R_{K|Kx}\right)_+\ \ge\ c_\epsilon .      \tag{6}
$$
The first bound also holds when selecting the anchors with largest triangle counts by (1). For $t=4$ the two comparison levels for $\bar R$ and the row deficit are $1/5$ and $1/6$ respectively. A large average and a large lower bound on almost all rows are different hypotheses.

Indeed for any $\zeta>0$ there is $\kappa>0$ such that $Z_T\ge\kappa$ and $\bar Z_K\ge\kappa$ outside fractions $\zeta$ of their respective populations. Apply [marked face removal §1](marked-face-removal.md) at $b=t+1$ with a sufficiently small exceptional fraction, then average the exceptional faces over $T$ or $K$ and use Markov and the lower bounds on the typical numbers of extensions. Thus (4) proves the first assertion.

For the second, sample $T$ uniformly and an ordered pair of distinct subanchors $K_1,K_2$. With probability at least $\epsilon^2-o(1)$ both lie in $\mathcal B$, by Jensen at their common $(t-3)$-set, drawing distinct extensions. Write $a=(t-1)/(2s^2)$. On this event the sum of $(a-R_{K_j|T})_+$ over $j=1,2$ is at least $(t-3)Z_T$ less the positive excess in (3). Use the preceding lower bound on $Z_T$ with $\zeta<\epsilon^2/2$, and the fact that the marginal of each $(K_j,T)$ is uniform on the incidences. This proves (6) with a positive constant after shrinking it. These estimates do not show that the row deficit forces additional six-block witnesses.
