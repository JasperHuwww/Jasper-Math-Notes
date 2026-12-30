# Overlap of exceptional pairs on the six-cycle

[PROOF, provisional hand proof] We sharpen the local bias bound and the directed prediction exponent in [square bias](square-bias.md). Keep its hypotheses and notation. At $N=o(n^3)$,
$$
            \boxed{\quad\mathbb E_{j,o\in S}d_{jo}^2\le3/4+o(1).\quad}       \tag{1}
$$
Under the stronger count bound below, the unsigned reversal count satisfies
$$
     \boxed{\quad N=O(n^{2+1/14501})
        \quad\Longrightarrow\quad
           \liminf_n\inf_{|S|\ge\rho_0 n}K(S)>0
                      \qquad(\rho_0>0\ \text{fixed}).\quad}                \tag{2}
$$
Only the lower constant in the conclusion depends on the fixed density. All entropies use natural logarithms. We use both active comparisons in the second assertion.

## 1. Three retained edges

Use the row classes, densities $p_C$ and truncated reciprocal weights $w_C$ of square bias §§2–3. Write $a=\rho/2$, and give $E_S$ inside $C\times Z$ the measure $\nu_C$ induced by uniform $x\in C,z\in Z$ restricted by $B(x,z)=G_S(x,z)$. Its mass $a_C$ is $a+o(1)$ in class mean at fixed depth. Put
$$
  P(e,f)=1_{\{\xi(e,f)=+1\}},\qquad
  p_C^* = a_C^{-2} \int P(e,f)\,d\nu_C(e)d\nu_C(f),\qquad
  p=\sum_C m_C p_C^*,
$$
setting the quotient to zero at zero mass. For the weighted cycle measure $\mu$, let $\simeq$ denote errors bounded by $O(\delta)+o_{{\rm it},\delta}(1)$, with the three limits in the order $n$, partition depth, then inverse cutoff. By (3)–(4) there,
$$
 \int 1\,d\mu\simeq a^3,\qquad
 \int P(e,f)\,d\mu\simeq a^3 p,\qquad
 p\le\frac{1-\mathbb E_{j,o\in S}d_{jo}^2}{2}+o_{\rm it}(1)                 \tag{3}
$$
for any disjoint formal pair. For a slot $e$ and any two distinct slots $f,g$ both disjoint from $e$, we claim
$$
               \int P(e,f)P(e,g)\,d\mu\ \ge\ a^3 p^2
                               -O(\delta)-o_{{\rm it},\delta}(1).          \tag{4}
$$
In this section $e,f,g$ denote **slots**, not the threshold or the shadow signs.

Keep these three edges and replace the other three by their class means. Fixing the three labels in $S$ contracts the six-cycle to a simple triangle. Indeed the kept pieces are three separate edges or one edge and a path of length two, with any isolated vertex left free. Each path is parametrized by one vertex using the fixed matching labels. Every recovered vertex varies injectively in that parameter. The two $P$ factors are functions of separate contracted vertices after fixing labels, by expanding the two signs. Each term in this bounded expansion admits the cut replacement on every other edge since no parallel edge is present. In the probability normalization a kept path on $k$ edges uses the parameter and $k$ freely summed labels with the path-domain restriction. At fixed depth the conversions of restricted class denominators cost bounded constants on positive classes. For the $L^1$ error use the original variables before fixing labels exactly as in square bias. Thus the replacement costs $o_{{\rm it},\delta}(1)$ in all three cases.

If $f,g$ have no common vertex we obtain three independent edges given $C$, each with measure $\nu_C$ up to a cutoff of mass at most $\delta$. Jensen at $e$ gives at least $a_C^3(p_C^*)^2-O(\delta)$.

If $f,g$ share a row, their common row is uniform in $C$. At that row the two symbols are integrated independently with their own incidences. Again a symbol with one kept incidence loses at most $\delta$ in the full class integral. All three symbols are used. The isolated row integrates to one, and $e$ has measure $\nu_C$ after removing its cutoff. For each fixed $e$, Jensen over the common row gives a lower bound $(\int P(e,f)d\nu_C(f))^2$ for the remaining two factors. Applying Jensen over $e$ gives the same answer.

If $f,g$ share a symbol $z$, define
$$
            l_e(z)=\mathbb E_{x\in C} B(x,z) P(e,(x,z)).
$$
The pair integral is now $\mathbb E_z w_C(z)l_e(z)^2$. By Cauchy, for $a_C>0$, this is at least
$$
             \frac{(\mathbb E_z 1_{\{p_C(z)\ge\delta\}}l_e(z))^2}{a_C}.
$$
In this case there is one unused symbol, supplying $a_C+O(\delta)$. The cutoffs cost $O(\delta)$ since $0\le l_e\le p_C$ and the pair integral is at most $a_C$. Jensen over $e$ gives the same lower bound as in the other two cases. Average over $C$, replace $a_C^3$ by $a^3$ using (3) of square bias, and apply Jensen once more. This proves (4).

## 2. Counting overlaps

On the six slots retain the disjoint pairs with $P=1$ as edges of a graph. Its full set of possible edges is the complement of the six-cycle, a connected cubic graph. Write $m$ for the number retained and $w$ for the number of unordered pairs of retained edges sharing a vertex. The parity calculation of square bias gives odd $m$ except on negligible mass at fixed depth and cutoff. For odd $m$,
$$
                           m-1\ge 4w/9.                            \tag{5}
$$
For $m=1,3$ use $w\le\binom m2$. For $m=9$ there is equality. For $m=5,7$, at least one vertex has degree one or two by connectedness of the full graph. Summing $\binom{d_i}2$ gives $w\le2m-1$, which suffices.

There are nine choices of a disjoint pair and eighteen choices of two of them sharing a slot. Integrate (5) with (3)–(4). Thus $9p-1\ge8p^2$ up to errors tending to zero in the specified order since $a$ stays positive. It follows that $p\ge1/8$ up to these errors. The last part of (3) proves (1).

## 3. An information bound for an active comparison

We detail the exponent calculation so it can also be used with other directed thresholds. Suppose $K(S)=o(1)$ and select a triangle list of density bounded below in units $n^3$, with both labels in $S$. Use the notation of [pair charts §2](pair-charts.md):
$$
        (a_0,s,t),\quad (x,b,t),\quad (x,s,c),\qquad d_{bs}\le1-e
$$
with all three outer pairs missing. Here $a_0$ is a row. Write $A=a_0$ and $T=(b,c)$ in a uniform occurrence. Let $M$ be the maximum own tip multiplicity on this list. The joint law has density $O(M)$ against uniform on $X\times (Y\times Z)$. Consequently
$$
                       I(A;T)\le\log M+O(1).                       \tag{6}
$$
Indeed the relative entropy against uniform product is the mutual information plus the two marginal relative entropies.

Take $m=\lfloor1.44\log v_*\rfloor$ independent uniform probe symbols, independent of the occurrence. At one step write $z$ for the current probe, $X_0=g(A,z)$, $H_0=H(b,z)$ and $Y_0=H_0 g(T_b z,c)$. Denote by $\mathcal H$ all probe coordinates and the previous row bits. Put
$$
   \nu=\mathbb E(X_0\mid\mathcal H),\quad q=(1-|\nu|)/2,\quad
   B_0=\frac{X_0-\nu}{2\max(q,\lambda)}
                   \qquad(0<\lambda<1/2\ \text{fixed}).
$$
We use the actual row law throughout. For each fixed choice of the earlier probe coordinates, prior histories with probability below $v_*^{-.9995}$ have negligible combined probability, since $2^m\le v_*^{.999}$. The retained conditional row laws have atom bound $O(v_*^{.9995}/n)=o(1/R)$ and their averaged marginal atoms are $O(1/n)$. The current symbol is still fresh before its sign is read. In particular (2),(4) of [probe gains](ramsey/probe-gains.md) apply with errors uniform over all steps by testing any sequence of step indices:
$$
 \mathbb E q\ge 4-\sqrt{15}-o(1)>1/8,\qquad
 \mathbb E(\lambda-q)_+\le \frac{3\lambda^2}{2(1-\lambda)}+o(1).
$$
The first estimate takes the whole test set in $1\le\mathbb E q+\sqrt{6\mathbb E q}+o(1)$. The second also holds at any fixed $s$ in place of $\lambda$. Thus
$$
 \mathbb E B_0^2\le V_\lambda+o(1),
       \qquad V_\lambda=5/2+3\log((1-\lambda)/\lambda).            \tag{7}
$$
Indeed the conditional variance $q(1-q)/\max(q,\lambda)^2$ is at most
$1+4(1/2-q)+\int_\lambda^{1/2}2(s-q)_+\,ds/s^3$, by the tangent bound used there. Integrate on this fixed compact interval using boundedness.

Here are two cut estimates valid against **any** bounded function of the input row and the probe coordinates. In these pairings we may replace $H_0$ by $1/2$ and $H_0 h(s,z)$ by zero, at cost $o(1)$. For the first, the list key $(A,b,s)$ bounds the counts at each $A,b$ by $n$, so use the cut of $H$ at fixed $A$ and other probes. For the second fix $A,b$ and use the same key and the cut of $h$ in $s,z$, keeping $H_0$ as part of the test on $z$. In particular $H_0(1-H(s,z))$ may be replaced by $1/4$ in such pairings.

Put $J=1_{\{H_0=1,\ H(s,z)=0,\ X_0Y_0=1\}}$. The two active tests give $\mathbb E J\ge e/8-o(1)$, using the $10$ matching entries in pair charts (2). The $H(s,z)=1$ active test also gives
$$
       X_0 Y_0= H_0h(s,z)+2J
$$
apart from negligible errors. Since $B_0X_0\ge1-(1-q/\lambda)_+$, using the baseline cut and bounding the loss against $J$ by the loss against $H_0(1-H(s,z))$ proves
$$
 \mathbb E B_0Y_0
    \ge e/4-\tfrac12\mathbb E(1-q/\lambda)_+-o(1)
    \ge e/4-\frac{3\lambda}{4(1-\lambda)}-o(1)=:L-o(1).             \tag{8}
$$

To lower bound the information revealed in this step define
$$
     m_X=\mathbb E[Y_0\mid X_0,\mathcal H,H_0=1],\qquad
     m_0=\mathbb E[Y_0\mid\mathcal H,H_0=1],
$$
zero for null conditioning events. Since $(H_0,Y_0)$ is a function of $T,\mathcal H$ and $Y_0$ is binary on activation,
$$
     I(X_0;T\mid\mathcal H)
       \ge \tfrac12\mathbb E H_0(m_X-m_0)^2.                      \tag{9}
$$
This follows by the chain rule, dropping the information in activation and applying the Bernoulli relative entropy inequality $D(p\|p')\ge2(p-p')^2$ on activation. The inequality follows from the second derivative in $p$ being at least four, with endpoints by limits. Now $\mathbb E B_0 H_0 m_0=o(1)$ by the first cut estimate and conditional centering. This use of cut is valid even though $m_0$ uses the conditional output law: its value only reads the history and probe coordinates. Also $\mathbb E H_0 B_0^2\le V_\lambda/2+o(1)$ by the same cut. Therefore
$$
 L-o(1)\le\mathbb E H_0 B_0(m_X-m_0)
       \le\sqrt{(V_\lambda+o(1)) I(X_0;T\mid\mathcal H)}.
$$
Summing by the chain rule, independence of the probes and (6) imply
$$
       \log M+O(1)\ \ge\ (1.44 L^2/V_\lambda-o(1))\log v_*
                                      \qquad (L>0).                \tag{10}
$$
The left side pays once for the complete transcript. In particular this argument uses no approximation rate measured relative to the number of probes.

## 4. Consequence for squares

Use $e=.1339$ and $\lambda=1/320$. Then $(1-e)^2>3/4$ and
$$
               1.44 L^2/V_\lambda >1/14500 .
$$
Thus the directed low-multiplicity part at any fixed multiple of $v_*^{1/14500}$ has negligible mass. Otherwise take just that part as the list in §3, using that own multiplicity can only decrease. For $N=O(n^{2+1/14501})$ we have $R=O(v_*^{1/14500})$. The fresh-flip argument at the end of pair charts §2 therefore gives full agreement on $L(j,o)=1_{\{d_{jo}\le1-e\}}$. The two orientations of the list in [square bias §4](square-bias.md) apply by (1), and the rest of its §5 gives (2). No conclusion on the presence of four edges on seven vertices in an arbitrary dense host follows from this argument.

## 5. Checks

[DATA] [Finite accounting](code/check_codex_cycle_overlaps.py) checked all 256 odd subsets of the nine possible pairs, the eighteen graph contractions and 53,874 terms in 540 projected sums after replacement. With $m_C'=|C|$, $A$ the number of kept cells in the class, and $d_z$ the class column counts, the sums scaled by $(m_C'n)^3$ at zero cutoff have the following form. For each fixed first cell let $n_x,n_z$ count its positive partners at row $x$ and at column $z$, respectively. The three contributions before summing the first cell are
$$
          \left(\sum_x n_x\right)^2,\qquad
           m_C'\sum_x n_x^2,\qquad A\sum_{z:d_z>0} n_z^2/d_z .
$$
The initial check caught an extra normalization in the common-row case. All three symbols occur there, so the isolated vertex is a row of mass one. The corrected expansions and all three Jensen inequalities passed, 180 examples each.

For (9) the tests used 2,000 ternary output laws including null events, evaluating the relative entropy numerically and the covariance bound in rational arithmetic. The numerical margin in §4 is rational using $\log 319<5.8$ and $1.44\log2<.999$, both checked by positive partial sums of the exponential series. With the larger variance bound $5/2+3\cdot5.8$ the certified exponent is $1419488764929/20250439000000000>1/14500$. No finite test proves the limiting statements.
