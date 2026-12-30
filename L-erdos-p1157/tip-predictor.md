# Global prediction of the input sign from a single list of tips

[PROOF, provisional hand proof] The moving-mask observation of the parallel Ramsey thread in [moving glue §§1–3](ramsey/moving-glue.md) gives more than the positive scalar comparison of [adaptive triangles (4)](adaptive-triangles.md). We get an almost everywhere sign prediction with a margin bounded away from zero in probability. We use a Latin table of **actual edges** in the moving test, so the two variables of that table are independent before testing for presence. No independence of the two outer coordinates of a triangle is needed.

## 1. Statement

Use the half regime with $N=o(n^3)$. Fix any list of at least $\delta n^3$ distinct triangles with missing outer pairs as in adaptive triangles §1, $\delta>0$ fixed. Require the two tests (2) there, allowing $o(n^4)$ errors. These hold in particular for a list on a symmetric graph of label pairs having negligible total unsigned reversal mass, by §7 there. Write $m(a,b,c)$ for the **list** multiplicity and
$$
          M=\frac1{n^3}\sum_{a,b,c}m(a,b,c)^2 .
$$
There is a matrix $V(p,z)=\langle u_p,v_z\rangle$ in a real Hilbert space, with
$$
 |V|\le1,\qquad \|u_p\|\le1,\qquad \|v_z\|\le\sqrt{2M/\delta},
 \qquad
 \lim_{\eta\downarrow0}\limsup_n
        \Pr_{p,z}\{g(p,z)V(p,z)\le\eta\}=0 .                      \tag{1}
$$
This is on the **whole** input sign $g=2G-1$ with independent uniform row and symbol. The factorization only asserts a bound on vector lengths. It need not have low dimension.

In particular for every fixed $\epsilon>0$ there is an integer $d$ independent of $n$ such that
$$
       \limsup_n \sum_{j>(1+M)^d}\sigma_j(g/n)^2\le\epsilon.       \tag{2}
$$
If the second moment in this normalization is $n^{o(1)}$, the full input sign is approximable to normalized Frobenius error $o(1)$ in rank $n^{o(1)}$. This applies if even one positive-mass list has maximum own multiplicity $n^{o(1)}$. One can always trim to maximum at most $2M/\delta$, since the removed occurrence mass is at most $\delta/2$. The conclusion is meaningful at slow growth of $M$. A large polynomial in a large $M$ can already exceed $n$.

## 2. A positive signed average on every moving set

First perform the trimming just described. All multiplicities below are for the retained list, called $\mathcal L$, and $M$ still denotes the original moment. At fixed $(b,c)$ let $S_{bc}$ be the participating labels $s$. Each gives exactly one occurrence, since $r=T_s c$ determines $t=P_b r$ and $a=T_s t$. Define
$$
 J_{bc}(p)=1_{A_b}(p)\frac1n\sum_a m(a,b,c)g(a,P_b p),\qquad
     q_{bc}(p)=g(p,c)J_{bc}(p),\qquad
     \rho_{bc}=|S_{bc}|/n .
$$
We claim for every fixed $\gamma>0$ that
$$
 \lim_{\eta\downarrow0}\limsup_n
   \Pr_{b,c,p}\{\rho_{bc}\ge\gamma,\ p\in A_b,\ q_{bc}(p)\le\eta\}
           =0,\qquad
                   \mathbb E_{b,c,p}(q_{bc}(p))_-=o(1).          \tag{3}
$$

To see this take arbitrary sets $R_{bc}\subseteq A_b$. For a triangle on $b,c,s$ the product $W=g(p,c)g(a,P_b p)$ satisfies, up to the two charged errors,
$$
                  W(p)\ge f(p,s)+2(1-F(p,s))H(s,P_b p).
$$
Integrate over $R_{bc}$, sum over the list and divide by $n^3$. The $f$ term vanishes by cut **at each $b,c$** on $R_{bc}\times S_{bc}$. Thus
$$
 \mathbb E_{b,c,p}1_{R_{bc}}(p)q_{bc}(p)
 \ \ge\ 2\mathbb E_{b,c,p,s}1_{R_{bc}}(p)1_{S_{bc}}(s)
                       (1-F(p,s))H(s,P_b p)-o(1).                \tag{4}
$$
In particular choosing the negative set proves the second assertion of (3).

If the first assertion fails, take the indicated sets with $\eta_n\to0$ on a positive-mass subsequence. Then the right-hand counted mass in (4) vanishes. But the same count *without* $1-F(p,s)$ stays positive. Indeed at each $b,c$ the actual matching takes $R_{bc}$ injectively to a set of size $|R_{bc}|$ and the cut of $H$ gives
$$
        \tfrac12\mathbb E_{b,c}(|R_{bc}|/n)\rho_{bc}+o(1).
$$
Choose one $c$ at each order on which this mass stays positive and the missing count is negligible. Use moving glue (2) in the transposed $F$ shadow. The auxiliary partial Latin table is
$$
          (b,z)\mapsto p=T_b z
       \quad\text{restricted to }p\in R_{bc}.
$$
Its two moving test masks at $s$ are $1_{S_{bc}}(s)$ and $H(s,z)$. The absent count cannot vanish while the total stays positive. This contradiction proves (3). Only the first, one-orientation removal implication of moving glue is required. In particular it would be incorrect to take $(a,c)\mapsto s$ as a Latin table at fixed $b$.

## 3. From positive conditional margins to a global predictor

Put $U(p,c)=\mathbb E_b J_{bc}(p)$. Since $\mathbb E_{b,c}\rho_{bc}\ge\delta/2$, there is a set $C$ of symbols of density $\rho\ge\gamma=\delta/8$ such that $D_c=\{b:\rho_{bc}\ge\gamma\}$ has at least $\gamma n$ elements for each $c\in C$. Indeed otherwise the mean is at most $3\gamma$. By cut of $F$, for all but negligible pairs $p,c$ with $c\in C$, the fraction of $b$ in $D_c$ activating $p$ is at least $\gamma/3$ in full units. Hence
$$
    \lim_{\eta\downarrow0}\limsup_n
     \Pr_{p,c}\{c\in C,\ g(p,c)U(p,c)\le\eta\}=0.                  \tag{5}
$$
For details, outside a set of arbitrarily small measure at most $\gamma/6$ of the $b$ are counted in (3) at a sufficiently small fixed positive threshold $\eta_0$. This leaves a contribution at least $\gamma\eta_0/6$. The entire negative contribution has vanishing mean, by (3), so it rarely costs even half this fixed amount.

Apply the supported transpose on the symbol strip, as in [strip supply §2](strip-supply.md), with no division by the coverage. Take
$$
      V(p,z)=-\mathbb E_y 1_{A_y}(p)1_{B_y}(z)1_C(P_y p)
                                       U(T_y z,P_y p).
$$
For a typical $p,z$ the coverage is $\rho/4+o(1)$ in mean absolute error. First use the $H$ cut on the labels $y$ with $P_y p\in C$ for fixed $p$, then the $G$ cut for their size. The angle at $y$ gives $g(p,z)=-g(T_y z,P_y p)$ with negligible errors. At each $y$ the coordinate change is injective on the active positions, so the exceptional measure in (5) transfers without loss. The averaging argument for (5) again applies, since the total negative contribution is $o(1)$ by boundedness and (5). This proves the margin statement of (1).

## 4. Factor norms and powers

In probability Hilbert space on $(a,b)$ take
$$
    u_p^0(a,b)=1_{A_b}(p)g(a,P_b p),\qquad v_c^0(a,b)=m(a,b,c).
$$
Their inner product is $U(p,c)$. The first norm is at most one. Since $\sum_a m(a,b,c)\le n$ by the distinct $s$ and $m\le 2M/\delta$, the second squared norm is at most $2M/\delta$. Also $|U|\le1$ by the same sum bound. The supported transpose swaps the two vector families and adds a uniform coordinate $y$, multiplying each vector by its own domain indicator and one by the minus sign. Thus it preserves the product of the two length bounds. Rescale to obtain (1).

For clarity, the normalized nuclear norm of any entrywise power $V^{\circ j}$ is at most $(2M/\delta)^{j/2}$. Factor it by the $j$-th tensor powers of the vectors and bound the nuclear norm by the product of the two Hilbert-Schmidt norms, using probability scaling on the two matrix axes. Hence for any fixed polynomial $P$ of degree $l$ the normalized nuclear norm of $P[V]$ is at most $C_{P,\delta}(1+M)^{l/2}$.

Fix an error target. Choose a positive margin threshold losing a sufficiently small fixed fraction in (1). There is a bounded polynomial test agreeing with the sign to arbitrarily small fixed error outside that threshold. For example take the expected majority of an odd number $l$ of independent signs of mean the argument. Its absolute value is at most one on $[-1,1]$ and its error at arguments of absolute value at least $\eta$ is at most $2/(l\eta^2)$ by Chebyshev. Thus $P[V]$ approximates $g$ to the desired fixed accuracy. A matrix of normalized nuclear norm $H$ has squared normalized Frobenius tail at most $H^2/k$ past rank $k$. Choose $d$ large using $1+M\ge1+\delta$, and use the triangle inequality and best rank approximation for $g$ to prove (2). Slow diagonal choice proves the subpolynomial assertion. No product of unbounded low-rank truncations was taken.

## 5. A scale dichotomy for arbitrary lists

Keep both active tests. Write $R=1+N/n^2$, and use $M$ for the original list moment. Consider any sequence with a list of mass at least $\delta$ and $R=n^{o(1)}$. If the input sign has a fixed amount of squared normalized singular mass beyond some fixed polynomial rank, meaning
$$
      \liminf_n(1-B_g(n^\alpha))>0\quad\text{for some }\alpha>0,
$$
then there exists $\xi>0$ with
$$
 \begin{split}
 \limsup_n n^{-3}\#\{\tau:m(\tau)\le n^\xi\}&\le \delta/4,\\
 m/R\ \longrightarrow\ \infty,\quad Q\ \longrightarrow\ 1,\qquad
 \lim_{\eta\downarrow0}\limsup_n
        n^{-3}\#\{\tau:m(\tau)R/n\le\eta\}&=0.                  \tag{6}
 \end{split}
$$
In the first line $\delta/4$ can be replaced by any positive tolerance, with $\xi$ chosen accordingly. The two convergences in the second line use occurrence measure. In particular $M=\Omega(n/R)$ and the number of ordered Latin octahedra in the host is $\Omega(n^5/R^2)$ by [prism overlap (2)](prism-overlap.md). The last assertion allows degeneracies. At this scale their $O(n^4)$ contribution can also be dropped.

Indeed a failure of the first line with any positive tolerance lets us choose a subsequence and a positive-mass sublist with maximum multiplicity $n^{o(1)}$, contradicting (2). This proves the first convergence in the second line. The proof of [adaptive triangles (11)](adaptive-triangles.md) now applies from that point onward. The fresh flip uses just the two tests and the distinct internal labels at a tip. The final activation uses at most $n$ records per fixed hole, the two diffuse single marginals and the bound on the pair atoms. None of these needs a full list or a graph marking. In particular the $B_g(R)=o(1)$ assumption used to start that argument has been removed in (6).

In the reverse direction, if $RM=o(n)$ and $R=n^{o(1)}$, the input sign admits a global rank $n^{o(1)}$ approximation with vanishing normalized Frobenius error. Otherwise some fixed polynomial rank has unvanishing tail along a subsequence, contradicting (6). Vanishing tail at every fixed positive power gives the single moving rank by a diagonal choice. In fact a gap between the two scales holds without either spectral hypothesis. At any $R=1+N/n^2$ one has
$$
     \lim_{L\to\infty}\limsup_n n^{-3}
     \#\{\tau: LR\le m(\tau)\le n/(LR)\}=0.                      \tag{7}
$$
Otherwise choose a positive-mass sublist in such an interval at $L_n\to\infty$, retaining whole roots. The own multiplicities are unchanged. The two fresh-matching steps just used now contradict the upper endpoint directly. If $RM=o(n)$, the mass above $n/(LR)$ is $o(1)$ for every fixed $L$ by Markov, so $m/R$ is tight in occurrence measure. Apply (2) on a positive sublist with $m\le C R$ to get, for each fixed $\epsilon>0$, a tail at most $\epsilon$ in limsup at rank $(1+R)^{d(\epsilon)}$. These alternatives do not require a separate bound on the adjacent signs.

## 6. Finite accounting

[DATA] [Integer checks](code/check_codex_tip_predictor.py) on 96 partial Latin squares verified trimming and distinct labels, 63,695 test slots with 20,567 union errors retained, 25,002 supported transpose slots, and 10,752 direct vector factorizations. These checks do not certify the limiting removal or spectral statements.

**Rank update.** [Residual masks (3)](residual-masks.md) gives a sharper version of (2) with rank $A M$ for every $A\to\infty$. It uses the two active tests on the same list. The bounded factorization with a margin in (1) is separate.
