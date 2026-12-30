# Arbitrary quarter deletion at quadratic count

[JOINT PROOF, provisional hand proof for independent audit] The former small monochrome hypothesis in [arm baselines §6](arm-baselines.md) can be removed. The main additional inequality uses skew to transfer a weighted absolute bias to the other direction of the same pair. It charges large arm means against a conditional cycle inequality. We use both input parts of the same host and the **same occurrence mask** throughout.

## 1. Statement

Take a sequence of partial Latin tables in the half regime of [centre split §1](../centre-split.md) with $N=O(n^2)$ and $K_+^Y=o(1)$. Write $v_*=n/(1+N/n^2)$, of order $n$ here. Take all $M_0=(1/8+o(1))n^3$ occurrences
$$
      ((a,s,t),(r,b,t),(r,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0
$$
and let $m(\omega)$ denote multiplicity at the outer tip $\omega=(a,b,c)$. For every fixed $C>0$ and $\gamma=4\cdot10^{-10}$,
$$
       \boxed{\quad \liminf_n M_0^{-1}
                  \sum_\omega(m(\omega)-C v_*^\gamma)_+>1/4.\quad}            \tag{1}
$$
In particular, after any fractional deletion of at most one quarter of the original occurrence mass, a positive fraction of the original mass remains on tips whose **remaining** multiplicities exceed $C v_*^\gamma$. This holds separately at every fixed multiplier. A deletion of one unit loses at most one unit of excess. In particular the sum of squares of the remaining tip masses divided by $n^3 v_*^\gamma$ tends to infinity by letting the fixed multiplier increase. The assertion is unscored. No restriction on the other centre sign, the omitted path count, a rectangle statistic or the probability of monochrome cycles is imposed. There is no assertion that (1) holds at general subcubic count.

## 2. Inputs and reduction

Use the notation of [rotated arms](rotated-arms.md) and arm baselines. On both axes we may work with the same slowly growing partition sizes as in those notes, satisfying in addition
$$
 \mathbb E_{i,j}|H_i(j)-S_i|=o(1),\qquad
             D_i=\mathbb E_j |d_i(j)|\le S_i^2+o_{L^1(i)}(1).      \tag{2}
$$
All upper inequalities with an error on the right mean vanishing mean positive excess. The first is arm baselines (12) using [occupied diagonal §8](../occupied-diagonal.md). For the second, in every retained limiting row of that argument the law of $m$ is symmetric. Hence $\int m|m|=0$. By (8) of rotated arms and its tilted lift,
$$
   \int|m|\,d\mu=\int(1-m)|m|\,d\mu
        =\mathbb E_{b,y}|\langle v_b,v_y\rangle|
        \le\int\left(\int|u(x,b)|d\nu(b)\right)^2d\mu(x)=S^2 .
$$
Here $b,y$ are independent under $\nu$. The same convergence and row deletion argument as in arm baselines §6 proves (2), including this error coordinate in the choice of partitions. The symmetry is needed for this **rowwise** estimate. Global cancellation of the odd term alone would not give (2).

If (1) fails, pass to a subsequence and use the capped retention $R=\min(1,Cv_*^\gamma/m)$ and omission $D=1-R$ on each original occurrence. Thus $e=\mathbb E D\le1/4+o(1)$ and the entropy cost of arm baselines (8) is at most $\eta+o(1)$ for
$\eta=2.738\sqrt\gamma$. Use limits for all bounded scalar quantities, passing further as needed. For $J=X,Z$ write $T_J=\mathbb E Rq_J$, $\epsilon_J=2\pi_J/3$ and $s_J=\mathbb E_i S_i$ in that orientation. Put
$$
 b_X=\mathbb E D S_r,\quad b_Z=\mathbb E D S'_t,\quad
 x=s_X,\quad y=s_Z,\quad s=(x+y)/2,\quad T=(T_X+T_Z)/2 .
$$
Let $b,\epsilon,d$ be the equal averages of $b_J,\epsilon_J,\mathbb E_iD_i$ on the two axes. By cycle bias (5), $T$ equals the limit of $\mathbb E RQ$. Put $B=1/12$. The full agreement mean is $1/3+\epsilon_J$, and $q_X\ge S_r$, $q_Z\ge S'_t$ in mean deficit by rotated arms (2) and (2) above. Thus
$$
         T_J\ge\max(B+\epsilon_J,\ s_J-b_J),\qquad
         T\ge\max(B+\epsilon,\ s-b).                              \tag{3}
$$
In particular these are on the same retained occurrences as the upper charge.

The tangent of $f_4(u)=u(4-u)/(4+u)$ at $z=19/50$ in arm baselines (8) with $h=0$ gives
$$
       T\le c_0 s+\rho(d-s/2)+a(s-b)+\eta,\qquad
       a=\tfrac12 f'_4(z),\quad c_0=.225+4z^2/(4+z)^2,\quad \rho=.15 .
$$
Since $s\le T+b$, we therefore need
$$
        0\le c b+\rho(d-s/2)-kT+\eta,\qquad c=.25511,\quad k=.41088.          \tag{4}
$$
The rounding uses $c\ge c_0$ and $k\le1-a-c_0$. The key is to bound both positive terms in (4) simultaneously.

## 3. Same-axis pairs

In each orientation take independent uniform $i,j$, write $U=S_i,V=S_j$, $w=|d_i(j)|$, and
$$
        L_J=\mathbb E(U+V+w-1)_+,\quad
        p_J=\Pr(U>1/2),\quad l_J=\mathbb E(U-1/2)_+ .
$$
All definitions may be made before taking limits, in particular the strict threshold for $p_J$. Then
$$
             L_J\le 3\epsilon_J,\qquad
             \mathbb E(U+V-1)_+\ge2p_Jl_J .                       \tag{5}
$$
Indeed rotated arms (9) after (2) above gives $U+V+w\le1+2\pi_{ij}$ on the arc $i\to j$. Average the positive part over arcs to get an upper bound $2\pi_J$. The tilt $1-d_i(j)$ disappears **exactly in the limit** by skew against the symmetric positive part. This is stronger here than retaining the minimum tilt of rotated arms (10). The second assertion follows by taking both arguments above $1/2$.

Let $1/2\le A<1$. On $-1\le t\le1$, $0\le w\le1$,
$$
             tw\le A(t+w)_+-(2A-1)t_+ .
$$
This is immediate for $t\le0$, and otherwise the right side is $(1-A)t+Aw\ge tw$. Now use symmetry of $w$ in mean and (2). In the limit
$$
 \begin{split}
 d_J:=\mathbb E_i D_i
   &=2\mathbb E_i(1-U)D_i+\mathbb E(U+V-1)w\\
   &\le s_J/2-2\mathbb E U(U-1/2)^2
                  +3A\epsilon_J-2(2A-1)p_J l_J .                \tag{6}
 \end{split}
$$
Here $2(1-U)U^2=U/2-2U(U-1/2)^2$. In particular $d-s/2\le1.5\epsilon$ at $A=1/2$. Also $d\le1/2$ by [diamond transfer (7)](diamond-transfer.md). For the last term involving the vertex distribution in (6) use
$$
         \mathbb E U(U-1/2)^2\ge p_J(1/2+u_J)u_J^2,\qquad
         u_J=l_J/p_J\in[0,1/2]
$$
by convexity on the upper part, with $u_J=0$ when $p_J=0$.

## 4. The two middle vertices

The middle cell is asymptotically uniform by [path range §2](path-range.md), so the variables $U=S_r$ and $V=S'_t$ in this section have product expectations in the limit for any pair of bounded one-coordinate tests by the cut of $G$. No product law after deletion is used. We have
$$
 \begin{split}
 b&\le b_*=\min(1/4,1/8+xy/2),\\
 b&\le1/8+y l_X+x l_Z .
 \end{split}                                                     \tag{7}
$$
In fact $2b\le e+\mathbb E(U+V-1)_+$. Use first $(U+V-1)_+\le UV$ and then
$(U+V-1)_+\le 2V(U-1/2)_++2U(V-1/2)_+$. The latter holds when both are above the threshold by direct comparison and when only one is above by expanding the difference. Since $b_J\le1/4$, (3) gives
$$
     T\ge T_*=\max\{B,\ s-b_*,\
              (\max(B,x-1/4)+\max(B,y-1/4))/2\}.                 \tag{8}
$$

## 5. Two scalar upper bounds and a rational certificate

Denote by $E$ the right side of (4) before adding $\eta$. By (6)–(8) and $\epsilon\le T-B$,
$$
 E\le E_0=c b_*+\rho\min(1/2-s/2,1.5(T_*-B))-k T_* .             \tag{9}
$$
Indeed the expression before replacing $T$ by $T_*$ is decreasing in $T$. For $1/2<A<1$ and $3\rho A<k$, define
$$
 G_A(v)=\max_{0\le u\le1/2}
      \frac{u\,[cv-\rho u(1/2+u)]_+^2}{4\rho(2A-1)} .
$$
Using the second bound of (7) instead and applying (6) on each axis gives
$$
       E\le E_A=c/8+G_A(x)+G_A(y)+3\rho A(T_*-B)-kT_* .           \tag{10}
$$
Indeed on the $X$ axis the terms depending on $p_X,u_X$ sum to at most
$p_Xu_X[cy-\rho u_X(1/2+u_X)-\rho(2A-1)p_X]$. Maximize over $p_X\ge0$. This gives $G_A(y)$, and the other axis contributes $G_A(x)$. The monotonicity in $T$ follows from the strict slope condition.

[Exact scalar certificate](check_arm_quarter.py). On the entire square $0\le x,y\le1$,
$$
             \min(E_0,E_{.85},E_{.91},E_{.80})\le-.000060.         \tag{11}
$$
The checker uses only rational arithmetic. It suffices to cover $x\ge y$ by symmetry. For a dyadic box use the upper endpoints in $b_*,G_A$ and the lower endpoints in $s,x,y$ when computing a lower bound for $T_*$. Use the same lower $s$ in (9). Both right sides are decreasing in that bound for $T_*$. For $G_A$ the derivative on the positive branch changes sign at $cv-\rho u(3/2+5u)=0$. This root lies in $[0,1/2]$. Bisect 24 times and take the upper endpoint in the leading factor and the lower endpoint inside the positive part. This is an upper enclosure regardless of roundoff at equality. Accept a box if one upper bound is at most $-.000060$ and otherwise bisect both coordinates and check all children. The accepted counts are 656, 452, 13 and 767 respectively, at maximum depth 16. The checker verifies the slope and rounding inequalities and $\eta<.000060$ by squaring. Thus (11) contradicts (4) and proves (1).

The rational certificate checks the scalar conclusion only. The row transfer, posterior estimate and the prior result on atoms remain hand proofs. In the subcubic setting without (2), one cannot replace the tilted law of the absolute bias by the uniform law at a single vertex merely by global skew.


## 6. Subcubic transfer with only the profile deviation

A use of (2) in (6) can be removed entirely. This is useful because in the general subcubic case the rowwise odd moment need not have been controlled. In this section assume only $N=o(n^3)$ with the half and occupied hypotheses. Write $h_J=\mathbb E_{i,j}|H_i(j)-S_i|$ and $h=(h_X+h_Z)/2$ on the two axes. As before all limiting estimates use a common slow diagonal and the original laws. Then at $\gamma=10^{-10}$, (1) holds whenever
$$
                          \limsup h\le .000020.                   \tag{12}
$$
This criterion does not use a bound on $l$, a symmetry assumption on the row mean law or a bound on $N/n^2$.

Let $w=|d_i(j)|$, $g_{ij}=H_i(j)-S_i$, $t=U+V-1$ with $U=S_i,V=S_j$. By rotated arms (1), $w\le\min(U,V)$ up to negligible mean excess, using skew. The true tilted bound from the lift in §2 is
$$
       D_i-\mathbb E_j d_i(j)|d_i(j)|
          \le U^2+\mathbb E_j g_{ij}^2
$$
in mean excess by (8) and the transfer of (12) in rotated arms. Include this error coordinate in that diagonal. Multiply by $2(1-U)$ before averaging. The quadratic deviation costs at most $h_J/4$ since $|g_{ij}|\le U/2$ in mean excess. The extra signed term satisfies
$$
 2\mathbb E(1-U)d_i(j)|d_i(j)|=\mathbb E(V-U)d_i(j)|d_i(j)|
                                  \le\mathbb E |V-U|w^2 .
$$
It is absorbed without increasing the coefficient of $\epsilon_J$. In fact, for every $1/2\le A\le1$,
$$
     tw+|U-V|w^2\le A(t+w)_+-(2A-1)t_+.                           \tag{13}
$$
For $t<0$ use $w\le1/2$ and $tw+|U-V|w^2\le w(t+w)$. For $t\ge0$, $w\le A$, bound $|U-V|\le1-t$ and compare the affine expressions $tw+(1-t)w^2$ and $(1-A)t+Aw$ at $t=0,1$. For $w>A$, $t\le w$, use $|U-V|\le1-w$. The left minus the right is increasing in $t$, and at $t=w$ the left is at most $w^2(2-w)\le w$. For $w>A$, $t\ge w$, use $1-t$ again and compare at $w,1$. These estimates are stable under the stated integrated errors by clipping.

For (5), rotated arms (9) now controls $(t+w-g_{ij}+g_{ji})_+$ under the arc law. Transfer the symmetric part as before. The error under the tilted law is bounded by the uniform mean of $|g_{ij}|+|g_{ji}|$ because this sum too is symmetric. Hence $L_J\le 3\epsilon_J+2h_J$. This proves (6) with an added $(1/4+2A)h_J$ on the right, with no rowwise cancellation.

Finally $T_J\ge s_J-b_J-h_J$ by arm baselines §4. Thus $s\le T+b+h$ and $T\ge T_*-h$, while $T\ge B+\epsilon$ still holds. In (4) add $(c+a+\rho)h$ to the right by arm baselines (8). When applying (9) or (10) the new errors are bounded by $\rho(1/4+2A)h$ and $kh$ respectively for the changed bias estimate and the lower bound on $T$. For the minimum in (9) first use the bound with $T$ in both places, then use monotonicity and the absolute slope bound $k$. The total added error is at most $1.47h$ for all prices of the certificate. Now
$$
                1.47\cdot.000020+2.738\cdot10^{-5}<.000060 .
$$
This proves (12). In particular only the flatness conclusion in arm baselines §6 is needed to apply this version at quadratic count. Nothing in this argument shows (12) for every subcubic sequence.


## 7. A score threshold, residual mass and host deletions

Still in the subcubic occupied half setting, fix $\kappa\ge0$, $\gamma>0$ and $C>0$. Put
$$
     E_C=M_0^{-1}\sum_{\omega:\ Q_\omega>\kappa}
                        (m(\omega)-C v_*^\gamma)_+ .
$$
The score is constant on tips. For the profile deviation of §6,
$$
  \boxed{\quad \liminf E_C\ \ge\
          1/4+.000060-1.47\limsup h-2.738\sqrt\gamma-\kappa
            \quad}                                               \tag{14}
$$
**provided the right side is strictly larger than $1/4$**. In fact the underlying inequality is
$$
    (E_C-1/4)_+ + 1.47h+2.738\sqrt\gamma+\kappa\ge.000060-o(1).
$$
For the posterior upper bound use $R=1_{\{Q>\kappa\}}\min(1,Cv_*^\gamma/m)$, so $\theta\le p(\gamma+o(1))$. For the lower bound and all middle statistics take $D^*$ equal to the good-tip excess mask $1_{\{Q>\kappa\}}(1-Cv_*^\gamma/m)_+$ multiplied by $\min(1,1/(4E_C))$, using multiplier one at zero. Put $R^*=1-D^*$. Then $R\le R^*$ and
$$
    \mathbb E R^*Q\le\mathbb E RQ +\kappa+(E_C-1/4)_++o(1)
$$
by $Q\le1$ in mean excess. Retain the $b_J$ of $D^*$ throughout. The first charge $.15(s+d+h)$ holds for any $R$. In the second one $\mathbb E R S'_t\le\mathbb E R^* S'_t=s_Z-b_Z$, and similarly on the other axis. Hence the same upper and lower inequalities hold for $T=\mathbb E R^*Q$ with exactly the displayed surcharge. This proves (14) by (11) and §6. There is no information estimate for the added low-score mass in this argument.

For example, at $N=O(n^2)$ put $\gamma=10^{-10}$ and $\kappa=.000016$. The liminf is at least $.25001662$. In particular even after deletion of $.250008$ there is liminf remaining excess at least $.00000862$ on the original denominator and at the same score. For the exponent $4\cdot10^{-10}$ one may instead take $\kappa=.000002$, giving liminf at least $.25000324$. All scores here use the original table.

For deletion of actual host edges one may use a further conversion. Delete a set of density $d_0$ in $E$. Each of the three positions has deletion probability $d_0+o(1)$ by [path range §2](path-range.md). For any pair their joint deletion probability is at least $d_0^2-o(1)$, by the pair law there and Jensen on their shared vertex. The triple probability is at most the smallest pair probability. Thus the loss of original occurrences is at most $3d_0-2d_0^2+o(1)$. In particular
$$
        d_0\le (3-\sqrt7)/4
$$
costs at most a quarter up to negligible error. The original holes persist. This argument also applies to the occurrence list surviving the first two exponents in this section.

For a surviving **set** of occurrences restrict to the scored tips in (14) with positive remaining excess at every fixed multiplier in the asymptotic sense above. Equivalently take all surviving occurrences with $Q>\kappa$ and use the excess estimate at each multiplier on this one list. Its raw tip second moment divided by $n^3 v_*^\gamma$ tends to infinity. Therefore the gluing proof of [entropy centres (14)](entropy-centres.md) applies with $V=v_*^\gamma$. It gives the growing counts at six and at all sizes from nine through $V$, on exactly three more vertices than edges. In particular there are $\omega(n^3 V)$ distinct six-edge prisms. The seven- and eight-edge counts do not follow from that gluing. A host deletion may be chosen adversarially after seeing the table. Greedy choice gives mutually edge-disjoint examples of the indicated sizes as long as their total size is at most $(3-\sqrt7)|E|/4$. The proof uses real occurrence weights for (14) and actual sets for this counting consequence.


## 8. What failure would imply under a subcubic count

Here take $N=o(n^3)$ with the half and occupied hypotheses. If (1) fails for the displayed exponent there, one of the two axes has the following property after passage to a subsequence. There are $\delta,\beta_0>0$ and at least $\delta n$ typical outer vertices $I_n$ on that axis such that **every** convergent typical selection in those sets has $P\{1\}\ge\beta_0$ in [arm symmetry §3](../arm-symmetry.md). With $R_0=1+N/n^2$ we have $R_0\to\infty$ on this subsequence. In the $X$ orientation the original multiplicities satisfy, uniformly on $i\in I_n$,
$$
 \begin{split}
 n^{-2}\#\{\tau:a=i,\ m\le K\}&=o(1)\qquad(K\text{ fixed}),\\
 n^{-2}\#\{\tau:a=i,\ L_n R_0\le m\le v_*/L_n\}&=o(1)
                                  \qquad(L_n\to\infty).            \tag{15}
 \end{split}
$$
Transpose on the other axis. The second interval may be empty. Neither count is a claim about a posterior marginal or a row selected only after observing the deletion.

**Extraction.** Work along an offending subsequence, so $R_0\to\infty$ by (1). In the empirical compact vector of rotated arms §3 include the quantities
$$
      \int (1-j(1-V_{i,K}))_+\,d\mu d\nu_i
                         \qquad(j,K\text{ positive integers}),
$$
the deviation coordinates $\delta_{i,K}$ and the uniform odd moments of $d_i$ for all odd degrees. Include the same typicality tests as arm symmetry §9. At every limiting support point take first the limit of these additional projection integrals as $K\to\infty$, then as $j\to\infty$. Rotated arms (7) and bounded convergence show that this recovers $\beta=P\{1\}$ in **any** representing arm limit. It is a measurable scalar of the support point.

If $\beta=0$ almost surely on both axes then for every odd degree the limiting row moment is nonpositive almost surely by arm symmetry (14). Its overall mean is zero by skew. Hence almost surely all odd moments vanish simultaneously. By the argument of arm baselines §6 and bounded convergence, one can choose projections with $h=o(1)$ in the common diagonal. The proof of §6 above then works also at $4\cdot10^{-10}$ since $\eta<.000060$. This contradicts failure. Thus on one axis the empirical limit gives positive mass to $\beta\ge\beta_0$ for some $\beta_0>0$. Take a compact subset of positive mass inside this event by inner regularity. Retain typical rows with vectors in successively shrinking open neighbourhoods of that compact set, shrinking sufficiently slowly to retain at least half the limiting mass of the set. Every convergent selection has the required property by further extraction of its vector and uniqueness of the recovered atom.

**Multiplicity ranges.** The first line is [moving rectangles (8)](../moving-rectangles.md), which uses just subcubic count. For the second, the two resamplings of [occupied diagonal §7](../occupied-diagonal.md) work on the stated scales. Here are the changes. A failure supplies a convergent selection with positive original density in the interval, taking whole fibres at the chosen $i$. Use the approximating sets $D_s$ for the atom and a list $D^j$ with size $k_n\to\infty$ sufficiently slowly that $k_n=o(\sqrt{L_n})$ and the mean approximation error tends to zero. The first comparison of centre split (3) makes the occupied mass of $F(p,s)$ on
$$
        U_{bcj}=\{p\in D^j\cap A_b:g(p,c)\ne g(i,P_b p)\}
$$
negligible in full row units, since $f(p,s)=g(p,P_s i)$ there up to negligible errors. At fixed $b,c,j$ discard classes below $R_0\sqrt{L_n}$, losing at most $k_n/\sqrt{L_n}$ of the selected list by the lower multiplicity. Conditional atoms of $s$ are at most $1/(R_0\sqrt{L_n})$ and its marginal atoms are $O(1/n)$. Thus [fresh flip (12)](../fresh-flip.md) implies $\mathbb E |U_{bcj}|/n=o(1)$.

Now group by $b,j$ only and discard classes below $n/(k_n L_n)^{1/2}$, losing $o(n^2)$ records. The conditional atoms of $c$ are at most $\sqrt{k_n/L_n}/R_0$ by the upper multiplicity and their marginal atoms are $O(1/n)$. On the common subset with $g(i,P_b p)=-1$ in $D^j\cap A_b$, the mean occupied $G(p,c)$ mass is negligible by the first comparison. Fresh flip (12) applied to $G$ shows that this subset has negligible mean size. Thus $D^j\cap A_b$ has size $(\beta/2+o(1))n$ in mean absolute error by arm symmetry (17), and is almost entirely occupied at $c$ in mean. Two independent draws of $c$ at $b,j$ give $\Omega(n)$ common labels in expectation taking both into this set by Cauchy. The number with a missing cross is $o(n)$ in expectation by the two injections and the preceding error. Coincidences contribute $o(n)$, and distinct pairs have joint atoms $o(1/(nR_0))$. Their expected both-positive count is $o(n)$ by the transposed fresh flip (3), a contradiction. Both arguments are uniform by contrary selection. This proves (15).

The interval $1\ll m\lesssim R_0$ remains possible on such rows, as does mass near or above $v_*$. The argument does not force the combined fraction of high-multiplicity rows to exceed a quarter. The statistics-only choice $S\equiv0$ in [round 3 follow-up §6](../literature/round3/audit-656-681.md) cannot extend to the new posterior constraints at a failing quarter. It would give $T\le\eta$ by arm baselines (8), contradicting $T\ge1/12$. This is consistent with the older relaxation obstruction for the twin and cross prices.

