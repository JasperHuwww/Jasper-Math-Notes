# An explicit stability estimate for the two common cuts

[JOINT PROOF, provisional hand proof] The qualitative rigidity statement and the polynomial consequence at zero error were proved in [common cuts §§1–4](common-cuts.md). Here a comparison on the common neighbours of **two** labels replaces triangle removal in the rounding step. It gives an explicit modulus for the quarter-deletion result. We use both orientations of the actual same occurrence.

## 1. Statement

Use the half regime, $N=o(n^3)$, and the original law of the $M_0\sim n^3/8$ occurrences with three outer holes. Write an occurrence as three actual cells
$$
          v=(i,b,t),\quad v_X=(a,s,t),\quad v_Z=(i,s,c).
$$
Use any omission weights $0\le D_\tau\le1$. Let $e=\mathbb E D$, and let $H_X,H_Z$ be the two means of products of consecutive omission weights around uniform directed three-cycles as in common cuts §1. Define
$$
        h=H_X+H_Z,\qquad
        z=\sqrt{(1/4-e)_++\sqrt h}.
$$
If $\limsup z\le 1/10000$, there is a partition of the labels into $B,L$ with
$$
 \boxed{\quad
   \mathbb E_\tau |D_\tau-1_{\{b\in B,\ s\in L\}}|
                       \le 2z^2+48z+o(1),\qquad
   \big||B|/n-1/2\big|\le25z+o(1).\quad}                          \tag{1}
$$
This part has no reversal hypothesis. All computations with limiting quantities can be made on an arbitrary subsequence on which the bounded parameters have limits.

## 2. A single cell mark

Take the source set $S$ of actual cells from common cuts §2. Explicitly at cell $v$ let $x_v$ be its outgoing omitted proportion, common to the two orientations, and $y_v^X,y_v^Z$ the incoming proportions. Use $S=\{x_v\ge y_v^X+y_v^Z\}$ and $T=E\setminus S$. Closing the paths by the tournament cuts as there gives $\mathbb E_v x_v(y_v^X+y_v^Z)=h+o(1)$ in the uniform cell law. The omitted mass failing at least one of the two cuts
$$
                 C_j=\{v\in S,\ v_j\in T\},\qquad j=X,Z,
$$
is at most $\mathbb E_v\min(x_v,y_v^X+y_v^Z)+o(1)\le\sqrt h+o(1)$. Here both cell endpoint marginals of each arc are within $o(1)$ in total variation of the cell law, by the degree cuts.

Each $C_j$ has mass at most $1/4+o(1)$ and at least $e-\sqrt h-o(1)$. Thus
$$
            \mathbb E|D-1_{C_j}|\le 1/4-e+2\sqrt h+o(1)
                                  \le2z^2+o(1).                   \tag{2}
$$
The mean squared departure from $1/2$ of the source fraction on either kind of matching is at most $z^2+o(1)$ by the forward cut formula. In particular for $A$ the $XZ$ projection of $S$,
$$
      \mathbb E_i|\mathbb E_t A(i,t)-1/4|\le z/2+o(1),\qquad
                   \big||S|/|E|-1/2\big|\le z+o(1).
$$
Use row degrees $n/2+o(n)$ in absolute mean for the conversion. The probability of a source middle cell with different marks on the two ends is at most $4z^2+o(1)$ by (2).

## 3. What one label imposes

At label $s$ write $R_s^\pm,Z_s^\pm$ for row and symbol sets of its cells of signs $+,-$ representing $S,T$ respectively. Write $a_s=|R_s^+|/n=|Z_s^+|/n$ and $b_s=|R_s^-|/n=|Z_s^-|/n$. Let $u_s=\min(a_s,b_s)$. Their sum is $1/2+o_{L^1}(1)$. Denote the two partially defined signs by $\alpha_s(i),\gamma_s(t)$ and put $c(i,t)=2A(i,t)-G(i,t)$ on occupied positions.

Use full product measure on $(i,t)$. With both end signs required to exist, let $M_s$ be the mass where $A=1$ and the signs differ, and let $\phi_s$ be the mass where $G=1$ and
$$
                         c(i,t)\ne\alpha_s(i)\gamma_s(t).
$$
By the preceding bound, $\mathbb E_s M_s\le z^2/2+o(1)$ since the full occurrence law has density $1/8$ on the three free coordinates. Repetitions and angular errors cost $o(n^3)$.

Set $\epsilon_s=M_s+z/4$. For each sign of size $w=a_s$ or $b_s$, the $G$ mass on its same-sign rectangle is $w^2/2+o_{L^1}(1)$. The $A$ mass from its row set to **both** symbol sets differs from $w/8$ by at most $z/4+o_{L^1}(1)$. Indeed replace $H(s,t)$ by $1/2$ against $A(i,t)$ and the row indicator at $s$ by the cut of $H$ with $i$ fixed and arbitrary signs on $s$. Then apply the row degree estimate. The same estimate with error $z/4$ applies to the union of both row sets as one test. Since $A\le G$ we obtain
$$
    \frac{u_s}{2}(1/4-u_s)\le\epsilon_s+o_{L^1}(1),\qquad
    \phi_s\le (1/4-u_s)^2+2M_s+z/4+o_{L^1}(1).                    \tag{3}
$$
For the second inequality count all same-sign $G$ positions, subtract the total $A$ on the two supports, then add twice the opposite-sign $A$. The constant part is $(a_s^2+b_s^2)/2-(a_s+b_s)/8$.

On $J=\{s:u_s\ge1/8\}$ we have $(1/4-u_s)^2\le u_s(1/4-u_s)+o_{L^1}(1)$. Thus, with $\alpha=|J|/n$ and $\Phi=\mathbb E_s1_J(s)\phi_s$,
$$
       \Phi\le4\mathbb E_s1_J(s)M_s+3\alpha z/4+o(1)
                    \le 2z^2+3\alpha z/4+o(1).                   \tag{4}
$$
On the complement, $u_s\le16\epsilon_s+o_{L^1}(1)$ by (3).

## 4. A matching inside two common supports

Fix $s,s'\in J$. On their common row and symbol supports put
$$
          r_i=\alpha_s(i)\alpha_{s'}(i),\qquad
          l_t=\gamma_s(t)\gamma_{s'}(t).
$$
The support sizes are both $n/4+o(n)$ in absolute pair mean by the cuts. Consider the positions of actual **sink** cells at $s$ in these common supports for which $r_i\ne l_t$, and write $j_{ss'}$ for their number divided by $n$. These positions form a matching. We have
$$
                     j_{ss'}/16\le \phi_s+\phi_{s'}+o_{L^1}(1).    \tag{5}
$$
Indeed in two supports of equal size $m$, let $x,y$ be the fractions with signs $r=+1,l=-1$ respectively. A matching of disagreements has at most $m(1-|x-y|)$ edges. The fraction of disagreeing pairs is
$$
 xy+(1-x)(1-y)\ \ge\ (1-(x-y)^2)/2\ \ge\ (1-|x-y|)/2 .
$$
Thus the complete product has at least $m/2$ times the matching size in disagreeing pairs. Equalize unequal supports by discarding excess vertices at a cost of at most the size difference in matching edges. The $G$ cut supplies half of the disagreeing pairs up to $o(n^2)$, using two rectangles. Every such occupied position violates at least one sign equation, proving (5).

Count next **all** sink cells at $s\in J$ on which the two signs at $s'\in J$ exist. In the denominator $n^3$ their mass is at least $\alpha^2/32-o(1)$. Indeed the number of these sink cells before choosing $s'$ is at least $\alpha n^2/8$. The fraction of $s'$ in the full label set passing both requirements with $s'\in J$ is $\alpha/4+o_{L^1(i,t)}(1)$ by the two cuts, and the occupied positions are distinct. At each counted position the product of the signs at $s$ is positive and $c(i,t)=-1$. Thus either $r_i\ne l_t$, or the sign equation at $s'$ fails on this position. For fixed $s'$ the latter failures cost at most $\phi_{s'}n^2$ **summed over** $s$ by Latin uniqueness. Integrating (5) now gives
$$
                \alpha^2/32\le (1+32\alpha)\Phi+o(1).             \tag{6}
$$
The error at the actual label $s$ alone need not be small on its own cells. The second independent label is essential to this count.

On any limit with $z=0$, (4) and (6) give $\alpha=0$. Otherwise if $\alpha\ge30z$, then
$$
               \alpha\le (24+64/30)(1+32\alpha)z ,
$$
which implies $\alpha<30z$ for $z\le1/10000$. Thus $\alpha\le30z+o(1)$. Combining the two ranges of (3),
$$
       \mathbb E_s u_s\le\alpha/4+8z^2+4z+o(1)\le12z+o(1).
$$
Round the cell signs to the majority at each label and put $B=\{s:a_s\ge b_s\}$. This changes at most $24z+o(1)$ in uniform cell probability. Use the two endpoint marginals for one cut and (2) to get the first bound of (1). The density of the rounded mark and the full label degrees give the second.

## 5. Effective tolerance for the multiplicity tail

Assume in addition $K_+^Y=o(1)$ and put $v_*=n/(1+N/n^2)$. Let $m_R$ sum the remaining weights $1-D$ at each tip. For fixed $C>0,\gamma>0$ with $b_0=2.867\sqrt\gamma<1/75$, (1) gives
$$
  \boxed{\quad
    \frac1{M_0}\sum_\omega(m_R(\omega)-\lfloor C v_*^\gamma\rfloor)_+
       \ \ge\ \frac{1/75-b_0}{2(1.60-b_0)}-48z-2z^2-o(1).\quad}   \tag{7}
$$
Apply [label cycles (11)](label-cycles.md) separately before deletion on $B^2,L^2$. A square of density parameter $\rho$ has original mass $\rho^2+o(1)$, and the untruncated lower numerator there is $\Delta(\rho)-b_0$, where $\Delta(\rho)=2\rho^2/(36+3\rho)$. After passage to limits one can use each limiting density by approximation from below. The sum of $\rho^2(\Delta(\rho)-b_0)_+$ at the two complementary densities is minimized at $1/2,1/2$ by convexity. Indeed $\Delta$ is increasing and convex, and products of nonnegative nondecreasing convex functions on this interval are convex. The outer labels are disjoint between squares. Each unit deleted inside them costs at most one unit of excess, and the total lost is bounded by the first part of (1). This proves (7).

For $\gamma=1/51200$ and $\limsup z\le10^{-7}$ the lower limit in (7) exceeds $1/5000$. For $\gamma=1/100000$ and $\limsup z\le10^{-5}$ it exceeds $1/1200$. In particular at an exact quarter deletion, destroying the latter excess requires $H_X+H_Z$ at least $10^{-20}$ in lower limit if the excess tends to zero. This quantifies a conditional branch only. The previous positive gap above $1/12$ for the score after arbitrary quarter deletion in [opposite cuts §7](opposite-cuts.md) remains qualitative.


## 6. Combining with a score at the same omission mask

For $K_+^Y=o(1)$ and the original normalization one has
$$
          \mathbb E (1-D)Q_\tau
                 \ \ge\ 1/3-e+(H_X+H_Z)/4-o(1).                   \tag{8}
$$
This is the cyclic parity charge of [opposite cuts §4](opposite-cuts.md). To see the coefficient directly, in one orientation let $\pi$ be the probability that all three cyclic tests agree positively. On the other cycles one of any two adjacent tests must fail. Their omission product is at most the sum of omitted failure indicators with the same fractional weights. Rotating and averaging gives $H_j\le\pi+2\mathbb E D(1-q_j)+o(1)$. Now $\mathbb E q_j=1/3+2\pi/3+o(1)$. Use [cycle bias (5)](cycle-bias.md) for the mean of the two conditional agreement probabilities.

Thus for omissions of mass $1/4$ at each order, either the excess in (7) for $\gamma=1/100000$ is at least $1/1200-o(1)$ or the retained score in original units is at least $1/12+10^{-20}/4-o(1)$. This explicit alternative by itself gives no effective unconditional improvement in the score and no guarantee of large multiplicity in its second branch. It does not replace the stronger qualitative score statement of opposite cuts.

[DATA] [Checks](check_common_cut_rates.py) enumerate 143,449 matching capacities, 342 cell markings on 114 boards, 4,277 common supports and 6,522 sink tests. Of these 2,327 were charged to matching disagreements and 4,195 to actual errors at the second label. The first proposed range $z\le10^{-3}$ failed the scalar bound after (6). The corrected range $z\le10^{-4}$ and both numerical margins in §5 pass exact rational checks. The limiting cut replacements are hand arguments.
