# Rotating discrepancies at a symbol

**Update.** [Fresh flip](fresh-flip.md) now rules out the joint hypotheses $K_3^Y=o(1)$ and $N=O(n^2)$ at half density. The conditional arguments below are retained for their methods. Statements at arbitrary density or with weaker count hypotheses have separate scope.

[PROOF, joint inputs, provisional hand proof] Use the half regime, $N=O(n^2)$ and $K_3^Y=o(1)$ as in [variable tests](variable-tests.md). In particular all three cut discrepancies from $1/2$ vanish. Call a matrix approximable if its normalized $L^2$ distance to real matrices of rank at most $k_n$ tends to zero for some $k_n=n^{o(1)}$. There is no entrywise bound on the approximants. Write $f=2F-1$.

## 1. Statement

There is a sequence $0\le V\le1$ on $X\times Y$ such that **both** $V$ and $fV$ are approximable,
$$
 \lim_{\epsilon\downarrow0}\limsup_n
              n^{-2}\#\{(x,y):V(x,y)\le\epsilon\}=0,               \tag{1}
$$
and for the moves $T_t(x,y)=(M_t^{-1}y,M_t x)$ of [reverse words §1](reverse-words.md),
$$
      n^{-3}\sum_{x,y,t:\ T_t(x,y)\ {\rm defined}}
                   |V(x,y)-V(T_t(x,y))|^2=o(1).                   \tag{2}
$$
The same result holds on $YZ$ for $h$ by exchanging $X,Z$. Thus on each incident shadow one can realize the signs outside $o(n^2)$ entries by matrices of rank $n^{o(1)}$. Indeed first remove cells with $V\le\epsilon$ and then bound wrong signs on the others by the squared approximation error divided by $\epsilon^2$. No exact sign rank bound follows from this argument.

For the proof use $A=n^{-1}\sum_t T_t$ acting on functions, with undefined terms zero. The moves are partial involutions. Thus $A$ is self-adjoint and substochastic, $A1=1/4+o_{L^2}(1)$, and $f$ flips across moves except for $o(n^3)$ steps. These facts are recalled in [reverse words §§1–2](reverse-words.md). The operator preserves approximability. Each step on a matrix is a transpose and two partial relabellings, hence does not increase rank or Frobenius norm. Apply the steps to an approximant and average. For a bounded original $L^2$ norm the nuclear norm after division by $n$ is $O(\sqrt{k_n})$. Truncation at $\lceil k_n\log n\rceil$ incurs $o(1)$ normalized $L^2$ error. We use only this bounded-norm case.

## 2. Arbitrary dense marks and a third visible row

Write a triangle and a test as
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad (p,b,z),
                \quad z=P_b p.
$$
The triangle has three missing outer pairs at $\omega=(a,b,c)$. A discrepancy is $p\in B_\omega$, i.e. $p\in A_b$ and $g(p,c)\ne g(a,z)$. Here $P_b:X\to Z$ is the actual partial matching at $b$, of domain $A_b$. By [reverse words (6)](reverse-words.md), $F(p,s)=H(s,z)=0$ apart from $o(n^4)$ such records.

Fix **any** $D\subseteq E$ with $|D|\ge\delta n^2$ for a fixed $\delta>0$. We claim that $\Omega(n^4)$ discrepancy records satisfy
$$
         (r,b,t),(r,s,c),(p,b,z)\in D,\qquad G(p,t)=1.           \tag{3}
$$
All positive lower bounds can depend on the given sequence and on $\delta$. They hold on every subsequence.

By the parallel [marked pivots (2)](ramsey/marked-pivots.md) with $X,Z$ interchanged, there are $\Omega(n^3)$ triangles with the **last two** edges marked and $m=m(\omega)\le M_n=o(n)$, where $m$ is the number of representations of $\omega$. Use $D_b=\{p:(p,b,P_b p)\in D\}$ and $d_b=|D_b|/n$. Triangles with $d_b<\eta$ cost at most $\eta n^3$ since their middle edge is marked and fixes all but at most $n$ choices. Fix $\eta>0$ small enough. The parallel [simultaneous weights (5)](ramsey/simultaneous-weights.md) then gives
$$
          |B_\omega\cap D_b|/n\ \ge\ d_b^2/(4+d_b)-o(1)
$$
outside negligible triangle mass. The two extra missing-pair requirements there only reduce the left side. Keep a positive mass of triangles with $|B_\omega\cap D_b|\ge\rho n$ for fixed $\rho>0$. This last set of rows is common to every representation of $\omega$.

We may ensure that the number of retained representations at each remaining $\omega$ tends uniformly to infinity. Indeed $m\to\infty$ in triangle probability by [three reversals §3](three-reversals.md). Remove entire fibres with less than a sufficiently small fixed fraction of representations retained, and those with $m<L_n$ for $L_n\to\infty$ sufficiently slowly. Denote the minimum remaining count by $l_n\to\infty$.

Draw a uniform retained triangle, then resample a second one independently conditional on $\omega$. Its internal row $r'$ has atoms at most $1/l_n$ given the whole first draw, since the internal row determines the representation at fixed $\omega$. The first row $r$ has atoms $O(1/n)$. Thus in the two row matchings from $Y$ to $Z$ the expected number of common inputs with both opposite crosses occupied, divided by $n$, is
$$
                   O(1/l_n)+O(N/(n^2 l_n))=o(1),                 \tag{4}
$$
charging repetitions in full. This is the same count as in [variable tests §2](variable-tests.md).

Restrict outputs to $Z_\omega=P_b(B_\omega\cap D_b)$, of density $d\ge\rho$. Put $v=\mathbb E_r |G(r,\cdot)\cap Z_\omega|/n$ at this fibre, identifying a shadow row with its positive set. By Cauchy–Schwarz two independent restricted matchings have at least $v^2n$ common inputs in expectation. Except for the charge in (4), at least one of the outputs must be missing from the other matching. Each missing output costs at most one by injectivity. Thus
$$
                  \mathbb E v^2\le 2\mathbb E(d-v)+o(1).
$$
Consequently $\mathbb E(d-v)$ stays bounded away from zero. There are $\Omega(n^4)$ records as desired with $G(r,z)=0$. At the matching $b$ the opposite cross $G(p,t)$ is then one except on $o(n^4)$ records, since each exceptional angle extends in at most $n$ ways by choosing $s$. This proves (3).


## 3. Rotation and the count per step

In (3) write $(p,d,t)$ for the third matching edge at $t$. Its three rows $a,r,p$ can be taken distinct, as repetitions cost $O(n^3)$. Orient $i\to j$ on these rows when $F(i,M_t j)=1$. All pairs have exactly one direction outside $o(n^4)$ choices. The orientations include $r\to a$ and $p\to r$. Since $F(p,s)=0$ apart from $o(n^4)$ records, the third direction is $a\to p$. Write $(a,d,u)$ for that cross.

Every rotation of the directed triangle again gives a triangle with missing outer pairs apart from $o(n^4)$ choices. To see the error count, for two rows at $t$ with one occupied cross, each additional occupied outer pair is a second occupied cross at one of the three angles of the resulting loose triangle. There are $o(n^3)$ such triangles, and a third row at $t$ costs at most $n$. The rotated record is determined by $t$ and its ordered three rows, just as the original is.

The three signs
$$
                 X_1=g(p,c),\quad X_2=g(r,u),\quad X_3=g(a,z)
$$
satisfy $X_1\ne X_3$. There are two possibilities.

* If $X_1\ne X_2$, take the triangle $(p,d,t),(a,s,t),(a,d,u)$ with test edge $(r,s,c)$. The discrepancy lies at $(r,d)$, and $T_t(r,d)=(p,b)$ is marked.
* If $X_2\ne X_3$, take the triangle $(r,b,t),(p,d,t),(p,b,z)$ with test edge $(a,d,u)$. The discrepancy lies at $(a,b)$, and $T_t(a,b)=(r,s)$ is marked.

These are two cyclic permutations, so their total multiplicity as maps to new records is at most two. We conclude that $\Omega(n^4)$ discrepancy records in the original notation satisfy
$$
                 T_t(p,s)\text{ is a cell of }D.                  \tag{5}
$$
In (5) $t$ is the letter already present in the triangle. It is not a new independent choice.

Use the full family in [variable tests §§5–6](variable-tests.md). In that notation $n^2\bar W(p,s)$ counts all discrepancy records at $p,s$. The approximable weight $0\le\bar T\le\bar W\le1$ vanishes on $F=1$ and the $\bar W$ mass where $\bar T<\lambda$ becomes arbitrarily small for fixed $\lambda>0$ sufficiently small and $n$ sufficiently large. So $\Omega(n^4)$ of (5) still have $\bar T(p,s)\ge\lambda$. For a given **step** $p,s,t$ there are at most $n$ records, since $a=M_t^{-1}s$ is determined, $b$ has at most $n$ choices, and $r,c,z$ then follow. Thus there are $\Omega(n^3)$ distinct steps. By self-adjointness,
$$
            \langle 1_D,A\bar T\rangle=\langle A1_D,\bar T\rangle
                                        =\Omega(1).               \tag{6}
$$
Here $1_D$ denotes the mark on $XY$. This bound for arbitrary dense $D$ proves (1) on the real cells for $A\bar T$. Otherwise along a subsequence one could mark a fixed positive mass of real cells where $A\bar T$ tends uniformly to zero.

## 4. Both signs and an invariant modulus

Put $T_+=F A\bar T$ and $T_-=(1-F)A T_+$. The restrictions to the indicated sign incur $o(1)$ normalized $L^2$ error since the weights are bounded by one and the moves flip the sign except for $o(n^3)$ steps. Both weights are approximable. The lower tail holds also for $T_-$ on missing cells. In detail let $D'$ be any positive-density subset of missing cells. Then $\langle A1_{D'},1\rangle=|D'|/(4n^2)+o(1)$, almost all on real cells. Since $A1_{D'}\le1$, we can remove all real cells with $T_+$ less than a sufficiently small fixed threshold and retain a positive mass. Hence $\langle T_-,1_{D'}\rangle=\Omega(1)$.

Now $V_0=T_++T_-$ satisfies (1), and $V_0,fV_0$ are both approximable. To get (2) put $P=4A$. For each fixed $j$, $P^j1=1+o_{L^2}(1)$, and
$$
                    fP^j V_0=(-P)^j(fV_0)+o_{L^2}(1)
$$
by the flip and the fixed bound on the intermediate functions. Thus both $V_J=J^{-1}\sum_{j=0}^{J-1}P^j V_0$ and $fV_J$ are approximable for fixed $J$. Choose $J=J_n\to\infty$ sufficiently slowly to retain these approximations with rank $n^{o(1)}$ and to have $\max_{0\le j\le J}\|P^j1-1\|_2=o(1)$. Then $\|PV_J-V_J\|_2=o(1)$ by telescoping and $0\le P^J V_0\le P^J1$. Clipping $V_J$ at one costs $o(1)$ in norm, so its clipping $V$ retains these properties as $\|P\|_{\rm op}\le4$.

For any fixed $0<\kappa<1$ we have $V_0\ge\kappa(1-1_{\{V_0<\kappa\}})$. Apply the same Cesàro average. Its image of $1$ tends to one in $L^2$ and the image of the indicator is nonnegative of mean $\Pr(V_0<\kappa)+o(1)$ by self-adjointness. Thus $\Pr(V<\kappa/2)\le 3\Pr(V_0<\kappa)+o(1)$, proving (1). Finally the left side in (2) is
$$
         2\langle V^2,A1\rangle-2\langle V,AV\rangle=o(1).
$$

**Update.** [Unweighted shadows](unweighted-shadows.md) now removes the multiplier by a separate argument applying [filtered descent](filtered-descent.md) to actual joint occurrences.

The result concerns a necessary condition on both incident matrices under a vanishing three-step statistic. A bound for the unweighted $L^2$ approximation of $f$ does not follow just by dividing the two approximants. Their errors need not remain small under entrywise products or quotients.

