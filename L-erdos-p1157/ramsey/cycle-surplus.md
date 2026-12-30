# A quantitative lower bound from cycles on arbitrary sublists

[JOINT PROOF, provisional] We refine [centre split (2),(4)](../centre-split.md) at the occupied sign. First we give a finite directed triangle inequality with no orientation requirement and no asymptotics. We then apply it to arbitrary sublists after the same cut approximation used by p1157. This yields a positive score on every fraction strictly larger than half, and a rate for the multiplicities recomputed **after** deletion. No literature priority is asserted.

## 1. A finite inequality

Let $W$ be a square matrix with entries in $[0,1]$ on a finite probability space. Write
$$
     p=\mathbb E_{x,y}W_{xy},\qquad
     t=\mathbb E_{x,y,z} W_{xy}W_{yz}W_{zx},\qquad
     \phi(p)=\max\{(2p-1)_+^2,3p-2\}.
$$
Then
$$
                         \boxed{t\ge\phi(p).}                     \tag{1}
$$
Opposite arcs, loops, arbitrary weights and repeated indices are allowed. The linear part follows from $abc\ge a+b+c-2$ on the unit cube.

Use the original probability weights $\pi_x$. Choose $0\le w_x\le\pi_x$ maximizing
$$
             \sum_{x,y}w_xw_y W_{xy}-\tfrac12 m^2,\qquad
                                  m=\sum_x w_x.
$$
Assume $p>1/2$. Full weights give value $p-1/2$, so $m>0$. At each $x$ with $w_x>0$ the derivative in that variable is nonnegative, since a decrease is allowed. Thus
$$
 s_x=d_x^++d_x^--m\ge0,\qquad
 d_x^+=\sum_y w_y W_{xy},\quad d_x^-=\sum_y w_y W_{yx}.
$$
In particular $\sum_x w_xs_x\ge2p-1$. Put $B_{xy}=\min(W_{xy},W_{yx})$ and $P_{xy}=\sum_z w_z W_{xz}W_{zy}$. We have
$$
   \sum_y w_yB_{xy}\ge s_x,\qquad
   P_{xy}+P_{yx}\ge s_x+s_y
$$
by $\min(a,b)\ge a+b-1$ and $ab\ge a+b-1$. Hence
$$
 \begin{split}
 t &\ge\sum_{x,y}w_x w_y W_{xy}P_{yx}
   \ge\tfrac12\sum_{x,y}w_x w_y B_{xy}(P_{xy}+P_{yx})\\
   &\ge\sum_x w_xs_x\sum_y w_yB_{xy}
   \ge\sum_x w_xs_x^2
   \ge(2p-1)^2/m\ge(2p-1)^2 .
 \end{split}
$$
Using fractional weights avoids a one-vertex loss in the surplus.

For $k$ equal ordered classes take all arcs inside each class and all forward arcs between distinct classes. Then $p=(1+1/k)/2$, $t=1/k^2$. For $p\ge3/4$ take a complete matrix and delete weight $1-p$ in one off-diagonal block between two disjoint halves. Two consecutive missing arcs are impossible, so $t=3p-2$. These are witnesses to sharpness in (1) at the stated densities. We do not infer sharpness in the Latin application.

## 2. Transfer to marked triangles

Use the half regime and $N=o(n^3)$. Fix any set $D$ of actual cells of density $d=|D|/n^2\ge d_0>0$. Write $\mathcal M=\mathcal T_D$ for triangles with both first and middle cells in $D$, as in [sublist centres §4](sublist-centres.md), and take **any** $\mathcal L\subseteq\mathcal M$. Put $p=|\mathcal L|/|\mathcal M|$, let $d_t$ be the number of cells marked at symbol $t$, and put $p_t=2|\mathcal L_t|/d_t^2$ with zero at $d_t=0$. Here $\mathcal L_t$ denotes the occurrences using that inner symbol. A triangle determines an arc on the marked cells as in centre split §3. Ignore bad angle pairs costing $o(n^3)$ arcs and $o(n^4)$ cycles in total. With this convention the arcs are a subgraph of the tournament on each good pair and one may use $0\le p_t\le1$. All formulas below allow the resulting negligible error. Write $S_j=\sum_t d_t^j$. We have $|\mathcal M|=S_2/2+o(n^3)$ and $\sum_t d_t^2p_t=p S_2+o(n^3)$.

With the ordered cycle convention there,
$$
        C_Z(\mathcal L)\ge\tfrac18\sum_t d_t^3\phi(p_t)-o(n^4)
          \ge\frac{S_2^2}{8S_1}(2p-1)_+^2-o(n^4).                \tag{2}
$$
For the first bound consider any sequence of $t$ with $d_t=\Omega(n)$. On every rectangle the directed adjacency $A$ of the sublist has sum at most half the area plus $o(n^2)$, by the cut of $F$ and the matching injections. As in [centre split §4](../centre-split.md), approximate $A$ in cut norm by block means on a common vertex partition. For each fixed tolerance, the number of blocks is bounded by the energy increment argument there. The total normalized excess over $1/2$ of the block means is $o(1)$ at fixed tolerance, by summing the rectangle errors over the blocks. Truncate at $1/2$ and let the tolerance decrease sufficiently slowly. The resulting matrix $B$ has mean $p_t/2+o(1)$ and its ordered triangle density differs from that of $A$ by $o(1)$ by telescoping the three factors, fixing the third vertex each time. Apply (1) to $2B$. This gives the first bound uniformly with additive $o(n^3)$ per matching, since a violating sequence would have $d_t=\Omega(n)$. For the second bound use Cauchy with factors $\sqrt{d_t}$ and $d_t^{3/2}(2p_t-1)_+$.

Thus for general marks
$$
 \frac{8n^3 K_+ + \sum_{\mathcal L} Q_\tau}{|\mathcal M|}
        \ \ge\ \frac{S_2}{3n S_1}(2p-1)_+^2-o(1)
        \ \ge\ \frac{d}{3}(2p-1)_+^2-o(1).                      \tag{3}
$$
This uses [centre split (2)](../centre-split.md) with $C_Z$ alone. The normalization is by the original marked list throughout.

If the mark consists of all cells with label in $S$, $|S|/n=\rho\ge\rho_0>0$, then $d_t/n=\rho/2+o_{L^2}(1)$ by the cut of $H$, also in the transposed host by the cut of $F$. Thus the first sum in (2) is at least $(\rho^3/64)\phi(p)n^4-o(n^4)$ **including** the factor $1/8$, by convexity of $\phi$ and the weighted mean of $p_t$. The transposed sublist has the same two marked labels. Add both bounds and use $|\mathcal M|=(\rho^2/8+o(1))n^3$ to obtain
$$
 \boxed{\quad
   \frac{8n^3 K_+ + \sum_{\mathcal L} Q_\tau}{|\mathcal M|}
                  \ge\frac{\rho}{3}\phi(p)-o(1).\quad}           \tag{4}
$$
Only the $K_+$ term in (3) and (4) has been multiplied by $n^3$, since $Q_\tau$ already has one averaged probe.


## 3. Fixed quantiles and deletion

Suppose $K_+=o(1)$. Write $(u,\Phi)=(d_0,(2p-1)_+^2)$ for arbitrary cell marks and $(u,\Phi)=(\rho_0,\phi(p))$ for the label case, viewing $\Phi$ as a function of $p$. For every $p_0>1/2$ and $p\ge p_0$,
$$
             \mathbb E_{\mathcal L} Q_\tau\ge a-o(1),
        \qquad a=\frac{u\Phi(p_0)}{3p_0}>0 .                      \tag{5}
$$
Indeed $\Phi(p)/p$ is nondecreasing by convexity and $\Phi(0)=0$. This also works for a subset of the marked list selected by the scores themselves. For example the fraction $p$ with $Q_\tau\le q$, at any fixed $q\ge0$, satisfies
$$
      (2p-1)_+^2\le (3q/u)p+o(1),\qquad
      p\le\frac{4+\theta+\sqrt{\theta^2+8\theta}}8+o(1),
                       \qquad\theta=3q/u .                       \tag{6}
$$
In the label case also $3p-2\le\theta p+o(1)$. At $q=u/9$ the first upper bound is $3/4+o(1)$.

For an arbitrary list retained at fraction $p\ge p_0$, take its **own** tip multiplicity $m_{\mathcal L}$. For any fixed $0<k<a$, a positive proportion has **both** $Q_\tau\ge k$ and $D_4m_{\mathcal L}\ge c$ for some fixed $c>0$, where $D_4=\sum_j\lambda_j(g)^4$. Indeed $Q_\tau\le2$ and (5) supply a positive fraction above $k$. By centre split (3a), summing $Q_\tau^2$ on the occurrences with $D_4m_{\mathcal L}<c$ costs at most $4cn^3$. Choose $c$ small compared to $k^2$ times the lower density of that fraction in the full denominator.

If in addition either the input condition of [sublist centres (1)](sublist-centres.md) holds on $\mathcal L$ or the spectral hypothesis of [arm energy §5](arm-energy.md) holds, then for every fixed $C>0$ and $0\le\beta<(a/2.82)^2$ a positive proportion of the retained list satisfies
$$
    \boxed{\quad Q_\tau\ge k,\qquad
     D_4m_{\mathcal L}\ge c,\qquad
                 m_{\mathcal L}> C v_*^\beta .\quad}              \tag{7}
$$
Here choose $2.82\sqrt\beta<k<a$. Indeed the first two conditions were just proved, and the occurrence inequality excludes all but $o(n^3)$ of these at multiplicity at most $C v_*^\beta$. For example one can take
$$
          \beta=\frac{u^2}{72}\left(\frac{\Phi(p_0)}{p_0}\right)^2.
$$
This gives $u^2/72$ with no deletion, and $u^2/648$ after deletion of any quarter. If the product condition holds on $\mathcal M$ it passes to every sublist. For any exponent strictly inside the range the positive fraction can be kept independent of the fixed $C$, with the threshold order allowed to depend on $C$. Thus the second moment in the retained list divided by $n^3v_*^\beta$ diverges.

Without either extra condition we instead have the dichotomy of arm energy §5 after the same deletions. In the second case the two arm scores, the simultaneous repeated rectangles at their selected ranks and the rows in arm energy (5)–(6) occur on a positive proportion **also satisfying** $D_4m_{\mathcal L}\ge c$. One may first retain all occurrences passing the first two tests of (7) for this purpose. No lower bound on $D_4$ times the multiplicity after a further restriction is inferred from this last selection.

All these results use the occupied sign. They do not prove a positive lower bound for either centre sign without additional hypotheses. The strict half-density gap is separate.

## 4. Checks

[DATA] [Integer checks](check_cycle_surplus.py), seed 1157418, exhausted 85,830 matrices including all binary matrices up to order four and ternary matrices of orders two and three, with loops allowed. They also included 660 larger weighted matrices, ten equal-class examples, 1,500 deletions in a single off-diagonal block attaining the linear bound, 1,254 degree comparisons and 500 rational tests of the exponent. The optimization over fractional vertex weights and the transfer through cut approximation are hand proofs.


## 5. A strict improvement at the three-quarter quantile

[JOINT PROOF, provisional] For the **label square** one can go beyond (6). Keep $K_+=o(1)$ and $s,b\in S$, where $\rho=|S|/n\ge\rho_0>0$. No assumptions on input products or spectra. We claim
$$
 \boxed{\quad \Pr_{\tau\in\mathcal M}
         [Q_\tau\le 5003\rho/45000]
                  \le \frac34-\frac1{200000}+o(1).\quad}          \tag{8}
$$
This uses the same middle cell in the two matching orientations. Neither (1) alone nor a degree constraint on just one orientation supplies this consistency.

### 5.1. The two outdegrees coincide

Let $D_*=\rho n/2$, and write $E_S$ for all actual cells with label in $S$. Use the uniform law on $E_S$ for expectations indexed by $e$. In each orientation $i=Z,X$ form the arc tables $T$ of **all** marked triangles on the matchings at symbols and rows, respectively. Their vertices are the cells in $E_S$ at the matching. Use the actual triangles throughout. A triangle $\tau=((a,s,t),(r,b,t),(r,s,c))$ gives at $t$ the arc from $e=(r,b,t)$ to $(a,s,t)$, and after transposition at $r$ the arc from the **same** $e$ to $(r,s,c)$. Each map is injective on arcs, including the matching index. In each orientation almost all matchings have order $D_*+o(n)$ and are cut-close to the constant $1/2$ with error $o(n^2)$ uniformly there, by the angle errors and matching injections of §2. We have
$$
        |E_S|=(1+o(1))nD_*,
        \qquad |\mathcal M|=(1+o(1))nD_*^2/2.
$$

Fix any $\mathcal L\subseteq\mathcal M$ of relative size $p$, and use $B$ for the arcs of its complement in $T$, of relative size $w=1-p$. At a cell $e$ define
$$
 x_e=\frac2{D_*}\#\{\tau\in\mathcal M\setminus\mathcal L:
                                      \text{middle cell } e\},
 \qquad y_e^i=\frac2{D_*}\deg^-_{B,i}(e),\qquad H_i=\mathbb E_e x_e y_e^i.
$$
Thus $x_e$ is the normalized $B$ outdegree in **both** orientations, exactly. All normalized degrees are bounded in terms of $\rho_0$. In particular $\mathbb E x_e=\mathbb E y_e^i=w+o(1)$.

Use units $nD_*^3/8$ for ordered cycle counts in each orientation. In these units $TTT=1+o(1)$, $BTT=w+o(1)$, $BBT=H_i+o(1)$, where the letters are read in cyclic order. Replace one $T$ at a time by $1/2$ after fixing the third vertex. For the last identity the number of ordered two-step paths in $B$ before closing with $T$ is exactly $\sum_e\deg^-_{B,i}(e)\deg^+_{B,i}(e)$. Variation of the orders costs $o(1)$ after normalization. Since $BBB\le BBT$, expanding the retained cycle count gives at least $1-3w+2H_i-o(1)$. Now the factor converting one orientation to the denominator $|\mathcal M|$ in [centre split (2)](../centre-split.md) is $\rho/6+o(1)$. Consequently, if $Q_\tau\le(\rho/3)(1/3+\eta)$ throughout $\mathcal L$, then
$$
           H_Z+H_X\le (1/3+\eta)p-1+3w+o(1).                    \tag{9}
$$

### 5.2. A second application of the cycle count

For fixed $t_0>0$ put $v_e=\min(x_e/t_0,1)$, $r_0=\mathbb E_e v_e$. Weight $\mathcal L$ by $v_e$ at its middle cell, with weighted fraction $\ell$ on denominator $|\mathcal M|$. Since the normalized full outdegrees converge to one in mean absolute value by the cut bounds, and $x(1-\min(x/t_0,1))\le t_0/4$ for $x\ge0$, we have
$$
           \ell=r_0-\mathbb E_e v_e x_e+o(1)
                  \le r_0-w+t_0/4+o(1),\qquad \ell\le p .        \tag{10}
$$
Integrate centre split (2) over thresholds $0\le z\le1$ for the sublist with $v_e\ge z$. The cycle weight is the least of the three vertex weights, hence at least their product. The error is uniform and the term $8K_+$ is paid just once.

In each orientation the product-weighted $TTT$ count in the same units is at least $r_0^3-o(1)$. Replace the three full arcs using the cuts with the vertex weights, obtaining the sum of the cubes of the total vertex weights per matching divided by $nD_*^3$, and apply Jensen. For a prescribed $B$ arc among these three, drop all vertex weights except at its **end**. The resulting $BTT$ count is $\mathbb E_e v_e y_e^i+o(1)\le H_i/t_0+o(1)$ by the same two cut replacements and the shared outdegree. Subtract the three possible losses and add the two orientations. By the assumed score cap on $\mathcal L$,
$$
          (1/3+\eta)\ell
               \ge r_0^3-\frac{3}{2t_0}(H_Z+H_X)-o(1).            \tag{11}
$$
In particular no agreement between the end cells of the two arcs is required.

### 5.3. Constants and consequences

If (8) fails, take a sublist of the low scores of fraction $p=3/4-\delta+o(1)$, where $\delta=1/200000$ and $\eta=1/5000$. Equation (9) gives $H_Z+H_X\le8\delta/3+3\eta/4+o(1)$. By (10)–(11) and $r_0^3-r_0/3\ge-2/27$,
$$
       \frac1{108}+\frac{\delta}{3}
          \le \frac{t_0}{12}+\frac{3\eta}{4}
                       +\frac{3}{2t_0}(8\delta/3+3\eta/4)+o(1).
$$
Take $t_0=1/18$. This requires
$$
        1/216\le(215/3)\delta+21\eta+o(1),
$$
contradicting the exact margin $77/1080000$. This proves (8).

After any deletion of at most a quarter of the occurrences in the label square, at least $(1/200000-o(1))|\mathcal M|$ remaining occurrences have $Q_\tau>5003\rho/45000$. The $D_4$ test in §3 therefore applies to a positive proportion of these with multiplicities recomputed after deletion. Under either additional hypothesis in (7) one may now use
$$
                    \beta=\rho_0^2/644                         \tag{12}
$$
after any such deletion, since $(2.82\cdot45000/5003)^2=16103610000/25030009<644$. The corresponding square without the additional gain in (8) is $644.1444$. Without either hypothesis the alternative of arm energy §5 still applies at (12) with the improved score threshold. This improvement uses both orientations of a label mark. It has not been shown here for an arbitrary mark on two incident cells.


## 6. Checks for the middle cell

[DATA] [Middle-cell checks](check_cycle_middle.py), seed 1157419, used exact rational arithmetic. The calculations cover 280 constant half-weight reference tables with prescribed common outdegrees, 255 partial Latin boards with 6,876 marked triangles, 749 two-step paths in the omitted lists and 180 ordered cycles in the full lists. The two indegree maps differed on 224 boards. The outdegree identity held throughout. The finite code checks the path expansion, the threshold weighting, the loss from retaining only the end weight and the margin $77/1080000$. It makes no small cut error assumption on the random boards and does not verify the asymptotic replacement by $1/2$.

