# Two cuts on the union of the supports and an improved omission estimate

[JOINT PROOF, provisional hand proof for independent audit] This follows the local [round 2 audit](../literature/round2/agentF/score-gap-audit.md) of [minority cuts](minority-cuts.md). The audit noted the disjoint label supports when paying for a minority endpoint. We also use both shadow cuts on the whole active support, and a second split at small minority size. This improves the retained cyclic-agreement gap by a factor $4.8$.

## 1. Statements and inputs

Use the half regime, $N=o(n^3)$, and the original uniform law on all $M_0=(1/8+o(1))n^3$ occurrences
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all three outer pairs missing. For arbitrary fractional omissions $D\in[0,1]$, put $e=\mathbb E D$, $R=1-D$. Write $q_X,q_Z$ for the conditional cyclic agreement probabilities in [opposite cuts §1](opposite-cuts.md), $\bar q=(q_X+q_Z)/2$, and $H_X,H_Z$ for the consecutive omission products as in [common cuts §1](common-cuts.md). Then without either centre hypothesis
$$
      \boxed{\quad\mathbb E R\bar q+(e-1/4)_+
                       \ge 1/12+3/10^7-o(1).\quad}               \tag{1}
$$
Under **both** $K_+^Y=o(1)$ and $e\le1/4+o(1)$, the bound $1/12+3/10^7-o(1)$ holds for $\mathbb E RQ_Y$. Consequently in the notation of minority cuts (2)
$$
      \liminf\sqrt{D_4M_R}\ge 1/192+3/160000000 .                 \tag{2}
$$
For $e=1/4+o(1)$, $K_+^Y=o(1)$ and $\limsup(H_X+H_Z)\le 1.21\cdot10^{-6}$ we obtain for every fixed $C>0$
$$
   \boxed{\quad\liminf M_0^{-1}
           \sum_\omega(m_R(\omega)-\lfloor Cv_*^{1/120000}\rfloor)_+
                                   > 1/1000 .\quad}              \tag{3}
$$
At exponent $1/100000$ the same conclusion holds with $1/1300$ on the right. The path hypothesis is needed here for (3). Neither (1) nor (2) implies the unrestricted power bound.

The inputs to (1), with the usual half-regime cuts and angle errors, are:

* [Active six-cycles (4)](active-six-cycles.md) on any two dense label sets.
* The injective simultaneous tests and negative-bit cut of [opposite cuts §§2,6](opposite-cuts.md), with the pair law just below.
* The arc marginals, closing-arc and matching cut bounds of [common cuts §2](common-cuts.md) used in [minority cuts §2](minority-cuts.md), the small-set degree test in minority cuts (5), and the two-label matching argument of [common cut rates §4](common-cut-rates.md).
* The cyclic parity identity in opposite cuts §1. The bound on consecutive omissions used below follows from it directly.

For the transfer (2) also use opposite cuts §7 and [centre split (3),(3a)](../centre-split.md). For (3) use [label cycles (11)](label-cycles.md). No pre-existing rounded partition, rank estimate or spectral hypothesis is needed for (1).

**Ordered-pair law.** Write $m_{bs}$ for the full count at the ordered pair $b,s$, $d_{bs}=(2/n)\sum_{i\in A_b}f(i,s)h(s,P_bi)$ for its sign product. Uniformly against all bounded pair weights,
$$
            8m_{bs}/n=1+d_{bs}+o_{L^1}(1),\qquad
                  d_{bs}+d_{sb}=o_{L^1}(1).                      \tag{4}
$$
Indeed, a middle edge $(r,b,t)$ with $F(r,s)H(s,t)=1$ determines the two end cells. Repetitions and failures of an outer hole cost $o(n^3)$ in total by the angle errors, since an offending angle with its occupied cross determines the triangle. Expand the two indicators on this matching. Its size divided by $n$ tends to $1/2$ in mean, the two linear sign sums divided by $n$ vanish in absolute pair mean by common-neighbour counts, and the mixed term gives $d_{bs}/8$. For skew, every common row of $b,s$ has exactly one of its two symbols active at the other label up to the summed angle error. Thus the two $11$ counts sum to $n/4+o_{L^1}(n)$ by the row common-neighbour count. This proves (4), also [reverse words (7)](../reverse-words.md). Replace by the clipped skew part at negligible absolute mean cost. Arbitrary host-dependent pair selectors are allowed because the errors are absolute before selection.

## 2. A smaller minority term

Work with scalar limits, extracting a subsequence as needed. Put
$$
        s_0=(1/4-e)_+,\quad h=H_X+H_Z,\qquad
                 r^2=3s_0/2+4h .
$$
Here $r$ denotes a scalar, separate from the vertex used in the occurrence. Suppose $r\le.0022$. Use the actual cell mark of minority cuts §2, source set $S$ given by outgoing omission proportion at least the average incoming proportion, and the forward cell cuts $C_j$ in the two matching orientations $j$. Their mean added mass $\mathbb E1_{C_j}(1-D)$ over the two orientations is at most $r^2$, their mean omitted mass outside the cuts is at most $r^2$, and their mean squared imbalance is at most $r^2$. The overall source density on cells differs from $1/2$ by at most $r$. Choose the orientation with mean squared imbalance at most $r^2$. We call its matching vertices rows. If they were symbols, exchange $X,Z$ for the degree test and interchange the orientations back for the paired tests. The proof of common cut rates §3 uses the cross cut of the other side and the degree error on this chosen side only. Both label counts and all source marks are unchanged by this exchange.

At label $s$ let $u_s$ be the smaller of the two cell counts by mark, divided by $n$. As in minority cuts §3, $M_s$ counts source mismatches of the end marks in full $XZ$ units, and $\phi_s$ counts failures of the product sign equation on the occupied common support. Write $A(i,t)$ for the source projection in $XZ$. The first bound of minority cuts (5) and the mismatch bound give
$$
     \tfrac12u_s(1/4-u_s)\le M_s+r\sqrt{u_s}/4+o_{L^1}(1),
                    \qquad\mathbb E_s M_s\le r^2/2 .               \tag{5}
$$
Put $J=\{s:u_s\ge1/8\}$, $\alpha=|J|/n$, $\mu=\mathbb E_s1_{s\notin J}u_s$ in limiting notation. We have
$$
                              \mu\le14r^2 .                       \tag{6}
$$
Indeed multiply (5) by 18. For $0\le u\le1/8$ the excess over the $18M_s$ payment is bounded by
$$
                     (-1.25+9u)u+4.5r\sqrt u .
$$
For $u\ge.01$ this is nonpositive since $4.5r/\sqrt u\le .099<.125$. Otherwise use $-1.16u+4.5r\sqrt u\le(4.5)^2r^2/(4\cdot1.16)<5r^2$ for positive $r$, with the weak inequality at zero. Integrate and use $18\mathbb E M_s\le9r^2$.

## 3. Replacing the whole support test

For the second inequality of minority cuts (5) the row set is the union of the two sign classes at a label. Thus it has indicator $F(i,s)$ without any further mark. We can replace **both** factors:
$$
 \mathbb E_{i,t}A(i,t)F(i,s)H(s,t)
       =\tfrac14\mathbb E_{i,t} A(i,t)+o_{L^1(s)}(1)
       \ge 1/16-r/8-o_{L^1(s)}(1).
$$
For the first replacement test by any sign depending on $s$ and freeze $i$. Use the cut of $H$ between $s,t$ with the other factors separated at fixed $i$. Next freeze $t$ and use the cut of $F$. The table $A$ can depend on the host and all omissions, and is a single fixed projection in this sum. The area of $A$ is at least $(1/2)(1/2-r)-o(1)$. Counting as in common cut rates (3) therefore gives
$$
             \phi_s\le(1/4-u_s)^2+2M_s+r/8+o_{L^1}(1).
$$
On $J$, (5) gives $(1/4-u_s)_+\le16M_s+2r+o_{L^1}(1)$. Multiply the positive excess above $2r$ by at most $1/8+2r$ to bound the square as in minority cuts (7). With $\Phi=\mathbb E1_J\phi_s$ this yields
$$
       \alpha^2/32\le(1+32\alpha)\Phi,\qquad
              \Phi\le(2+16r)r^2+\alpha(r/8+4r^2).                \tag{7}
$$
The first inequality is common cut rates (6) for the actual cell mark. For $r=0$ it forces $\alpha=0$. Otherwise $\alpha\ge18r$ would give
$$
       1\le32\left((2+16r)/18+1/8+4r\right)(1/18+32r)<1
$$
by $r\le.0022$. Thus $\alpha\le18r$. Outside $J$ take the two label sets $B,L$ according to majority source or majority sink. Their densities $\beta,\lambda$ sum to at least $.9604$. Each is at least $1/2-r-\alpha-2\mu>.45$ by the cell degrees, source density, and (6).

## 4. The score gain

Write $u=\mathbb E D(1-\bar q)$, let $\pi_j$ be the monochromatic cycle probability in orientation $j$, and put $g_0$ equal to the limiting left side of (1) minus $1/12$. The three cyclic agreements sum to one plus twice the monochromatic indicator. On a nonmonochromatic cycle at least one of two consecutive arcs fails to agree. Bound the product of their omission weights by the sum of those weights on failed agreements there. Rotation gives
$$
        g_0=s_0+u+(\pi_X+\pi_Z)/3,\qquad
                h\le\pi_X+\pi_Z+4u,\qquad r^2\le16g_0.
$$
Assume $g_0\le3/10^7$, so $r\le.0022$. At $P=B\times L$ and its reverse $P^-$, (4) gives $\sum_{(b,s)\in P}m_{bs}m_{sb}=(\beta\lambda\delta+o(1))n^4/64$ for $\delta=\mathbb E_{B,L}(1-d^2)$. The negative-bit comparisons in opposite cuts §§2,6 select half of these up to negligible error by the cut on the two injective axes at each $b,s$. Each costs a forward failure or a reverse agreement with injective cycle charges in the two orientations. Each ordered cycle count is asymptotic to $n^4/64$. Averaging with the transposed comparison gives
$$
          \beta\lambda\delta/2
                \le\mathbb E1_P(1-\bar q)+\mathbb E1_{P^-}\bar q .
$$
For each orientation $P$ outside $C_j$ costs at most $2\mu$ in occurrence units. The first minority endpoint must have a label in $B$ and the second one in $L$, so the two marginal charges together count at most the total nonmixed minority mass on cells. This mass is $2\mu$ in cell units. The same holds for $P^-$ outside the reversed cell cut. On rotating a reverse agreement to the unique forward cut of its cycle we pay a forward failure or a monochromatic triple. Use the whole cell cut in this rotation. Replacing both forward failure payments by the omitted failure cost uses at most $2r^2$ in the orientation average. Thus
$$
       \beta\lambda\delta/2\le2u+2r^2+(\pi_X+\pi_Z)/2+4\mu
                             \le2g_0+58r^2 .
$$
But [active six-cycles (4)](active-six-cycles.md) gives a lower bound $\beta^2\lambda^2\max(\beta,\lambda)/84\ge.48^5/84$. For fixed sum $s$ and smaller argument $x\ge.45$, the function $x^2(s-x)^3$ is nonincreasing up to $s/2$ since $x>2s/5$. Use $s\ge.96$. Now $.48^5/84>2(3/10^7)+58(.0022)^2$, a contradiction. This proves (1).

By the retained comparison in opposite cuts §7, replacing $\bar q$ by $Q_Y$ on the retained list costs at most $64K_+^Y+o(1)$ in the original denominator. For the hypotheses of (2) the omission surcharge also vanishes. Apply $\mathbb E RQ_Y\le(16+o(1))\sqrt{D_4 M_R}$ from centre split (3a) to conclude.

## 5. The conditional power branch

At the stated path tolerance and $e=1/4+o(1)$ we have $r\le.0022$ in the limit. Within the two squares $B^2,L^2$ any forward cut has at least one nonmixed minority endpoint. This costs at most $4\mu$ by both marginals here, because either endpoint could now come from either label set. One can sharpen this to $2\mu$ by distinguishing the squares. In $B^2$ only the end must be a minority sink, in $L^2$ only the start must be a minority source. Thus omissions in the squares cost at most $2\mu+r^2\le29r^2$ in original units.

Apply label cycles (11) before omission on each square with its own density. That bound allows any sequence of label sets bounded below in density. In its proof all marked errors are absolute cut or angle estimates with bounded domination at the specified density floor. The posterior bin argument uses only this floor and fixed tolerances. Equivalently a failure of uniformity would select one violating sequence of sets to which the same proof applies. This permits sets depending on $D$. The two squares have disjoint outer label sets. Each unit omitted from either costs at most one unit of the excess, while other survivors can only increase it. With $b_0=2.867\sqrt\gamma$ and $t=.48$, this gives a lower bound in (3) of
$$
     \frac{2t^2(2t^2/(36+3t)-b_0)}{1.60-b_0}-29(.0022)^2 .
$$
Indeed $x^2(2x^2/(36+3x)-b_0)_+$ is nondecreasing and convex on $[0,1]$, by multiplying the nonnegative nondecreasing convex factors. For the inner function use $(x^2/(a+bx))''=2a^2/(a+bx)^3$. Apply Jensen and $\beta+\lambda\ge.96$. The real threshold gives a lower bound at its floor. Use $b_0\le.008277$ for $\gamma=1/120000$ and $b_0\le.009067$ for $\gamma=1/100000$. The respective bounds are above $.0010265$ and $.0007982$. This proves both claims.


## 6. Checks

[DATA] [Refined minority checks](check_minority_refinement.py) verified the margins with rational powers and products, including the multiplier below $.995016$ in (7) and the contradiction margin above $.000022$. They include 8,142 small-label comparisons, 36 endpoint cases and, on 114 boards, 684 whole-support expansions and 4,560 pair expansions with 2,410 nonzero skew corrections. The older [minority checks](check_minority_cuts.py) still give $.0010104561342987753$ as the numerical value of the rational lower estimate in minority cuts §6. Reran the active six-cycle, opposite cut, common cut rate and label cycle tests. No asymptotic error was set to zero in the finite board identities.

