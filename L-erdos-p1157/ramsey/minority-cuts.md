# Low incident omission and the minority cost on a restricted label cut

[JOINT PROOF, provisional hand proof] We strengthen [common cut rates](common-cut-rates.md) in two ways. The squared balance error can be taken linear in the adjacent omission product, by removing low-activity vertices in an auxiliary count. In the score argument one can ignore the mixed labels when selecting opposite tests and still charge their completions on the **full cell cut**. In particular the mixed-label fraction need not be paid as a score error.

[Minority refinement](minority-refinement.md) gives a stronger margin, a larger allowed adjacent omission product, and the precise inputs and orientation convention.

## 1. Statements

Use the half regime, $N=o(n^3)$, and the original law of occurrences from [common cuts §1](common-cuts.md). Let $0\le D\le1$ be arbitrary fractional omissions of mean $e$. Define
$$
      s_0=(1/4-e)_+,\quad h=H_X+H_Z,\qquad
                  r^2=3s_0/2+4h.
$$
Here $H_j$ is the product mean on two consecutive arcs in the matching orientation $j$. With $\bar q$ the average of the two cyclic agreement probabilities from [opposite cuts §7](opposite-cuts.md),
$$
 \boxed{\quad\mathbb E(1-D)\bar q+(e-1/4)_+
              \ge \frac1{12}+\frac1{16000000}-o(1).\quad}         \tag{1}
$$
This strengthens [active six-cycles (6)](active-six-cycles.md). It uses neither centre count. To replace $\bar q$ by the actual score $Q$ subtract the retained failure count, bounded by $64K_+^Y+o(1)$. In particular under $K_+^Y=o(1)$ every quarter deletion gives
$$
        \liminf\sqrt{D_4M_R}\ge 1/192+1/256000000                 \tag{2}
$$
by the same Cauchy estimate as in opposite cuts, with the original fourth moment and the remaining multiplicity second moment.

A separate structural estimate applies when $\limsup r\le 1/1000$. There is a label partition $Y=B'\sqcup L'$ such that
$$
        \boxed{\quad
       \mathbb E|D-1_{\{b\in B',s\in L'\}}|
                         \le20r+122r^2+o(1).\quad}               \tag{3}
$$
For example at $e=1/4$, $K_+^Y=o(1)$, and $\limsup h\le10^{-10}$ this retains more than $1/1200$ excess above any fixed multiple of $v_*^{1/100000}$ in original units. Section 6 strengthens this to more than $1/1000$ at $\limsup h\le1/4000000$. The earlier sufficient condition in common cut rates was $10^{-20}$ for $1/1200$. This power statement still requires the extra hypothesis on $h$.

All subsequent estimates with scalar limits can be made on any convergent subsequence, extracting further as needed. We use $o(1)$ for mean degree, cut and angular errors, including the total variation errors in the arc and cell laws.

## 2. A linear estimate before rounding

At every actual cell use the common outgoing omitted fraction $x$ and let $y=(y^X+y^Z)/2$ be the average incoming omitted fraction in the two matching orientations. The closing-arc cut replacement in [common cuts §2](common-cuts.md) gives $\mathbb E_v xy=h/2+o(1)$ in the uniform cell law. Use the **averaged incoming** fraction for the mark, so $S=\{x\ge y\}$ and $T$ is its complement. Write $M=\max(x,y)$ and $m=\min(x,y)$. The average over orientations of the omitted mass outside $C_j=\{v\in S,v_j\in T\}$ is at most $\mathbb E_v m+o(1)$, by the two endpoint marginals.

In a separate count discard vertices with $M<1/4$, calling them low. The omitted mass meeting them in the two-orientation average is at most $\mathbb E_v 1_{\rm low}(M+m)+o(1)$. Among the remaining vertices the omitted mass outside their forward cut is at most $\mathbb E_v 1_{\rm high}m+o(1)$. On a matching with remaining vertex proportion $t$ the forward cut has mass at most $t^2/4+o(1)$ in the matching denominator by the tournament cut, hence at most $t/4+o(1)$. Average using the original matching weights. This gives
$$
   e-1/4\le \mathbb E_v\big[1_{\rm high}m+
                      1_{\rm low}(M+m-1/4)\big]+o(1).
$$
Pointwise,
$$
 m+\tfrac12\big[1_{\rm high}m+1_{\rm low}(M+m-1/4)\big]\le8Mm .
$$
For $M\ge1/4$ this is immediate. Otherwise maximize the difference over $0\le m\le M$ at an endpoint. At $m=0$ it is nonpositive and at $m=M$ it is $-8(M-1/8)^2$. Therefore
$$
                    \mathbb E_v m\le s_0/2+4h+o(1).              \tag{4}
$$
The discarded cells were used only to prove (4). Both $C_j$ are the cuts of the original cell set.

The average over $j$ of $\mathbb E 1_{C_j}(1-D)$ is at most $r^2+o(1)$, since each $C_j$ has mass at most $1/4+o(1)$. The average of $\mathbb E|D-1_{C_j}|$ is at most $2r^2+o(1)$. The average over $j$ of the mean squared deviation of the source fraction in a matching from $1/2$ is at most $r^2+o(1)$ by the forward cut formula. Exchange the parts if necessary so the row matching satisfies this bound. For the $XZ$ projection $A$ of the source cells it follows that
$$
   \mathbb E_i(\mathbb E_t A(i,t)-1/4)^2\le r^2/4+o(1),\qquad
                  \big||S|/|E|-1/2\big|\le r+o(1).
$$
A source middle cell with different marks on the two ends of an occurrence costs at least one unit of the sum of the two cut distances, so its original probability is at most $4r^2+o(1)$.

## 3. Separating the mixed labels without paying their full mass

Use the notation of [common cut rates §§3–4](common-cut-rates.md) with the mark of §2. At $s$ let $a_s,b_s$ be the source and sink counts divided by $n$, $u_s=\min(a_s,b_s)$, $M_s$ the full $XZ$ mass of source mismatches of the two end marks at $s$, and $\phi_s$ the mass of sign-equation failures. Then $\mathbb E M_s\le r^2/2+o(1)$. Repeating its (3) gives
$$
 \begin{split}
 \tfrac12 u_s(1/4-u_s)&\le M_s+r\sqrt{u_s}/4+o_{L^1}(1),\\
 \phi_s&\le(1/4-u_s)^2+2M_s+r/4+o_{L^1}(1).
 \end{split}                                                       \tag{5}
$$
Indeed, after the $H$ cut, test the row degree error on the **smaller** row set of size $u_s n$. By §2 and Cauchy this costs at most $r\sqrt{u_s}/4+o(1)$ including the factor $1/2$ from the cut. For the union of both row sets use $r/4$. The translation from end marks to $M_s$ is unchanged.

Put $J=\{s:u_s\ge1/8\}$ and $\alpha=|J|/n$. On its complement put $\mu=\mathbb E_s1_{s\notin J}u_s$. The first inequality of (5) gives
$$
       \mu\le8r^2+4r\sqrt\mu+o(1),\qquad
                              \mu\le30r^2+o(1).                   \tag{6}
$$
On $J$ set $d_s=(1/4-u_s)_+$. Then $d_s\le 16M_s+2r+o_{L^1}(1)$ since $u_s\le 1/4+o_{L^1}(1)$ and $u_s\ge1/8$. Thus
$$
     d_s^2\le (2+32r)M_s+4r^2+o_{L^1}(1)
$$
by factoring $d_s^2-4r^2$ and using $d_s\le1/8$. The negative part of $1/4-u_s$ costs $o(1)$ in mean. If $\Phi=\mathbb E_s1_J\phi_s$, this gives
$$
      \Phi\le(2+16r)r^2+\alpha(r/4+4r^2)+o(1),\qquad
                      \alpha^2/32\le(1+32\alpha)\Phi+o(1).        \tag{7}
$$
The second bound is the two-label disagreement count of common cut rates (6), valid for any mark.

For $r\le1/1000$ in the limit, $\alpha\le20r$. At zero use (7) directly. Otherwise if $\alpha\ge20r$, then
$$
       \alpha\le 32\big(2.016/20+.254\big)r(1+32\alpha),
$$
which implies $\alpha<20r$. This uses the new squared bound on $d_s$. The weaker estimate of common cut rates (4) did not justify the same range.

Rounding every label by majority changes the uniform cell mark on mass at most $2(\mu+\alpha/4)+o(1)$. The mean over the two cut distances before rounding was at most $2r^2+o(1)$. Both endpoint marginals are uniform up to vanishing errors, and the rounded forward cut is the same in both orientations. Hence the final distance is at most $2r^2+4\mu+\alpha+o(1)$, proving (3).

## 4. Use only the pure part for the opposite tests

Pass to limits and let $g_0$ be the excess of the left side in (1) over $1/12$. Write $\pi_X,\pi_Z$ for the probabilities of a monochromatic triple of cyclic signs. As in [two-class loss §5](two-class-loss.md) put $u=\mathbb E D(1-\bar q)$. Then
$$
     g_0=s_0+u+(\pi_X+\pi_Z)/3,\qquad
      h\le\pi_X+\pi_Z+4u,\qquad r^2\le16g_0 .
$$
Suppose $g_0\le 1/16000000$. Then $r\le1/1000$. Use $B,L$ for the source-majority and sink-majority sets **outside** $J$ only. Both densities $\beta,\lambda$ are at least $1/2-r-\alpha-2\mu\ge .47$ by §2 and (6)–(7), since the mixed labels have at most $\alpha+o(1)$ of the cells. Let $P$ denote the label event $(b,s)\in B\times L$ and $P^-$ its reverse. Write $\delta=\mathbb E_{B,L}(1-d^2)$ as before.

By the opposite test on these two rectangles, first in the given host and then after transposing, we have
$$
       \beta\lambda\delta/2
          \le \mathbb E1_P(1-\bar q)+\mathbb E1_{P^-}\bar q.       \tag{8}
$$
This step in two-class loss §5 uses only the forward and reverse counts at the selected pairs. It requires no partition. In either orientation $P$ outside $C_j$, or $P^-$ outside the reversed cell cut $C_j^-$, costs an endpoint in the minority at a nonmixed label. Each of these losses is at most $4\mu$ by the two uniform endpoint marginals. Every cycle carrying a reversed cell cut has a unique forward cell cut. A reverse agreement forces either a forward failure or a monochromatic triple. This implication uses the full $C_j$, so the third vertex of the cycle can have **any** label. Averaging the rotated charges, the right side in (8) is at most
$$
     2u+2r^2+(\pi_X+\pi_Z)/2+8\mu\le2g_0+242r^2 .
$$
Here replacing each full forward cell cut by $D$ costs at most $r^2$ on average by §2. By [active six-cycles (4)](active-six-cycles.md), the left side of (8) is at least $.47^5/84$. But
$$
                 .47^5/84>2/16000000+242/1000000 .
$$
This is impossible, proving (1). No statement that omissions are determined by the two labels was made.

## 5. Consequence for polynomial multiplicity at small adjacent product

For $K_+^Y=o(1)$ keep the notation of [common cut rates §5](common-cut-rates.md), with the original occurrence denominator $M_0$, the surviving multiplicity $m_R$, and $v_*=n/(1+N/n^2)$. In the range of (3) both rounded labels have densities bounded below, by the same estimate as in §4. Use the two squares of the rounded partition and its (7) proof, subtracting (3). For fixed $C,\gamma>0$ with $b_0=2.867\sqrt\gamma<1/75$ this gives
$$
  M_0^{-1}\sum_\omega(m_R(\omega)-\lfloor Cv_*^\gamma\rfloor)_+
    \ge\frac{1/75-b_0}{2(1.60-b_0)}-20r-122r^2-o(1).
$$
At $e=1/4$ and $\limsup h\le10^{-10}$ use $r\le2\cdot10^{-5}$ in the limit. The bound at $\gamma=1/100000$ exceeds $1/1200$. This particular assertion is conditional on the path statistic. The score gain of §4 holds without it.

## 6. A stronger power branch by leaving the mixed labels unused

The same restriction as in §4 improves §5 without a new posterior calculation. Under $K_+^Y=o(1)$ and $\limsup r\le1/1000$, for each fixed $C>0$,
$$
  \boxed{\quad\liminf M_0^{-1}
           \sum_\omega(m_R(\omega)-\lfloor Cv_*^{1/100000}\rfloor)_+
                            > 1/1000 .\quad}                       \tag{9}
$$
In particular at an exact quarter, $\limsup h\le1/4000000$ suffices. This statement does not require the score to be close to its lower bound.

Use $B,L$ as in §4, taking only the nonmixed labels. Their densities are each at least $.47$ and sum to at least $.98$. Put $P_2=\{(b,s)\in B^2\cup L^2\}$. In either orientation, an arc in $P_2$ belonging to the full cell cut $C_j$ has a minority endpoint on a nonmixed label. Its mass is at most $4\mu$. The average omitted mass outside $C_j$ is at most $s_0/2+4h\le r^2$ by (4). Thus
$$
                        \mathbb E D1_{P_2}\le121r^2+o(1).
$$
Apply [label cycles (11)](label-cycles.md) to each square **before** omission. Their occurrence masses are $\beta^2,\lambda^2$ up to vanishing errors by the tournament and degree cuts. Their outer labels lie in different classes, so their tip sets are disjoint. Each omitted unit inside the squares costs at most one unit of excess, and the remaining occurrences outside can only increase the final excess. The real threshold gives a lower bound for the excess at its floor.

Write $b_0=2.867/\sqrt{100000}$ and $\Delta(t)=2t^2/(36+3t)$. The function $t^2(\Delta(t)-b_0)_+$ is nondecreasing and convex on $[0,1]$ as in common cut rates §5. Its sum on the two densities is at least twice its value at $.49$. The resulting lower bound for (9) is
$$
           \frac{2(.49)^2(\Delta(.49)-b_0)}{1.60-b_0}
                      -121\cdot10^{-6}>.0010104 .
$$
For the numerical inequality one can replace $b_0$ by $.009067$ from above. In particular (9) keeps the power while extending the sufficient path tolerance of §5. When the path statistic is unrestricted only (1) is asserted here.

## 7. Checks

[DATA] [Minority and flow tests](check_minority_cuts.py) cover 80,601 pointwise comparisons, 911 paired flow models with the same outgoing profile, including different incoming profiles and nonempty low sets, and all 64 cell mark and cyclic sign assignments. They check the scalar implications through (9) with rational arithmetic. The paired flow models have independent uniform endpoints, and do not simulate the Latin geometry or verify the cut replacements.

