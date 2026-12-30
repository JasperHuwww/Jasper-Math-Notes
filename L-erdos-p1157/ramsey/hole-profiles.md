# Coupling the two outer holes of an actual triangle

[JOINT PROOF, provisional hand proof] Use the subcubic half regime of [outer cycles §§5–7](outer-cycles.md). In particular all three shadow signs have vanishing cut norm, and the angle flips in each orientation fail on $o(n^3)$ angles. Write $\lambda$ for an occurrence
$$
     ((r,s,c),(i,d,c),(i,s,u)),\qquad F(r,d)=G(r,u)=H(d,u)=0.
$$
Use the original uniform law on the $(1/8+o(1))n^3$ occurrences. Write $A_d,B_d$ for the domain and image of $P_d$, with inverse $T_d$. A bar denotes complement in the appropriate part. Inner products average over the full $n$ labels. Put
$$
   J_d(i,b)=f(i,b)h(b,P_d i),\quad
   D_d(b)=d_{db}=\frac2n\sum_{i\in A_d}J_d(i,b),\quad e_d=\|D_d\|^2,
   \quad \mu_d(i)=\langle J_d(i),D_d\rangle .
$$
We can clip $D$ at $\pm1$ in limiting tests, at vanishing absolute mean cost by the degrees. The skew relation $d_{db}+d_{bd}=o_{L^1}(1)$ follows by the matching flip, as in outer cycles. Also $\mathbb E_b D_d(b)=o_{L^1(d)}(1)$ by the cut of $h$ against the rows of $f$. All undefined summands are zero and empty conditional averages may be set to zero.

## 1. Two representations of the previous test

Define profiles on the two holes of label $d$ by
$$
 \begin{split}
 R_d(u,b)&=2H(b,u)f(T_bu,d) &&(u\in\bar B_d),\\
 R'_d(r,b)&=2F(r,b)h(d,P_b r) &&(r\in\bar A_d),\\
 Z_d(i,u)&=\langle J_d(i),R_d(u)\rangle,\qquad
 Z'_d(i,r)=\langle J_d(i),R'_d(r)\rangle &&(i\in A_d).
 \end{split}
$$
With $p_Z$ the previous-indicator probability in [outer cycles (12)](outer-cycles.md) and $p_X$ the transposed probability,
$$
  1-2p_Z=Z_d(i,u)+o_{L^1(\lambda)}(1),\qquad
  1-2p_X=Z'_d(i,r)+o_{L^1(\lambda)}(1).                         \tag{1}
$$
No reversal assumption is required.

Indeed, with cyclic order $c\to u\to w\to c$ at row $i$, the label $b$ of $w$ is eligible iff
$F(i,b)H(b,u)(1-H(b,c))=1$ up to $o(n^4)$ errors. Then $w=P_b i$, and the previous indicator is $F(T_bu,d)$. The number of choices is $n/8+o(n)$ in absolute occurrence mean by the three-coordinate expansion of outer cycles §5. Thus $2p_Z-1$, up to vanishing mean absolute error, equals
$$
 \mathbb E_b 8F(i,b)H(b,u)(1-H(b,c))f(T_bu,d)
 =\mathbb E_b R_d(u,b)\big(1-J_d(i,b)+f(i,b)-h(b,c)\big).
$$
The constant term is $2\mathbb E_k G(k,u) f(k,d)$, negligible in absolute mean by the cut of $f$ at fixed $u$ averaged over $d$. For the linear terms freeze $d,u$ and apply the cuts of $f,h$ against the bounded $b$ test $R_d(u,b)$, using injectivity of $i\mapsto c$. These errors lift since $(i,d,u)$ is a key for $\lambda$. Exchanging the input parts sends $(i,u,c,r)$ to $(c,r,i,u)$ and preserves the product $J$ at corresponding cells. This gives the second identity.

The two mean profiles agree to leading order,
$$
 \mathbb E_{u\in\bar B_d}R_d(u,b)
  =\mathbb E_{r\in\bar A_d}R'_d(r,b)+o_{L^1(d,b)}(1)
  =d_{db}+o_{L^1(d,b)}(1).                                      \tag{2}
$$
Indeed replacing the first denominator by $n/2$ gives
$4\mathbb E_k F(k,b)(1-H(d,P_b k))f(k,d)$.
This equals $-d_{bd}$ plus $2\mathbb E_k F(k,b)f(k,d)$, whose absolute mean tends to zero by the cut of $f$. Transpose for the other profile and use skew. Thus the two means of $Z,Z'$ over their respective holes at fixed $d,i$ equal $\mu_d(i)$ up to errors uniform in $i$ and negligible in label mean.

## 2. Three projections with a common conditional mean

At fixed $d$ the projection of occurrences to $(i,u)$ is, up to $o(n^2)$ symmetric difference in label mean, the restriction of $G(i,u)=1$ to $A_d\times\bar B_d$, with multiplicity one. Indeed that edge gives $s$, the row flip gives $H(s,c)=1$ for $c=P_d i$, then the flips at $c,s$ give the two remaining holes for $r=T_sc$. Each bad angle has bounded load in this reconstruction. The corresponding $(i,r)$ projection is $G(r,P_d i)=1$ on $A_d\times\bar A_d$. Either projection therefore has the product law in rectangle tests, uniformly over sets chosen by $d$. The fixed-label count is $n^2/8+o(n^2)$ in label mean. The same replacement works with any extra fixed continuous test of $Z$ on the first projection or of $Z'$ on the second. Expand powers with independent $b$ indices, apply the cut of $G$ to the separated factors and approximate on $[-2,2]$.

Write $B=d_{ds}$ on the occurrence. The following equalities are up to $o(1)$ in the absolute mean of the conditioning variables under the occurrence law:
$$
\begin{array}{ll}
 \mathbb E[B\mid d,i]=\mathbb E[Z\mid d,i]=\mathbb E[Z'\mid d,i]=\mu_d(i),\\
 \mathbb E[B\mid d,u]=\mathbb E[Z\mid d,u]=\langle D_d,R_d(u)\rangle,\\
 \mathbb E[B\mid d,r]=\mathbb E[Z'\mid d,r]=\langle D_d,R'_d(r)\rangle .
\end{array}                                                       \tag{3}
$$
For $Z,Z'$ use the projection replacements with a sign testing each error, (2) and the typical degrees. For $B$ in the first line the selector is $F(i,s)H(s,c)$ with $c=P_d i$. Expand four times this selector. Its two linear terms vanish by the two cuts at fixed $d$ against $D_d$, the constant by the row mean of $D$. The product gives $\mu_d(i)$. The count before weighting is $n/4+o(n)$ in mean by the projection to $(i,u)$ and the cut of $G$. For the second line the selector is $H(s,u)F(T_su,d)$, from the first projection. Four times this is $1+h(s,u)+R_d(u,s)$. Again the constant and linear terms vanish after weighting and the count follows from the same projection. Transposition proves the last line. These arguments use absolute errors of unnormalized sums before dividing by typical counts. In particular (3) does not identify $B$ with either profile on individual occurrences.

## 3. Endpoint constraints on the same occurrence

For the rest assume
$$
          K_-^Y+|Q_*|=o(1),\qquad \mathbb E_d e_d\longrightarrow1/3 .
                                                                    \tag{4}
$$
This is a conditional endpoint test. Equations (14)–(15) of outer cycles in the two orientations and (1) give
$$
 Z_d(i,u)=Z'_d(i,r)=1-C_s(i,r)-B+o_{L^1(\lambda)}(1),\qquad
                  C_s(i,r)=\langle J_s(i),J_s(r)\rangle .          \tag{5}
$$
Here and below successive quantities in an asymptotic equality can differ by vanishing absolute mean. The two Gram entries agree exactly under transposition, and both conditional monochrome probabilities have vanishing mean. In particular $Z,Z'\ge -B$ up to vanishing mean deficit since $C_s\le1$. Also $1-Z,1-Z'$ stay positive in probability in the iterated sense of outer cycles (15).

For every $\epsilon>0$ there is a fixed $\delta>0$ such that outside at most $\epsilon n$ labels for all sufficiently large $n$,
$$
 e_d\ge\delta,\qquad
 |S_d|\ge\delta n,\qquad S_d=\{s:d_{ds}<-e_d-6\delta\}.           \tag{6}
$$
The positive tail $d_{ds}>e_d+6\delta$ has the same size bound after decreasing $\delta$ if necessary.

* The mean of $\mu_d(i)$ over $A_d$ is $e_d+o_{L^1(d)}(1)$. By [outer cycles (17)](outer-cycles.md), the lower tail at zero of $\mu$ vanishes as the threshold decreases after taking the upper limit in $n$. The cell law projects to the asymptotically uniform label law, so $e_d$ also has this property. Indeed on a positive fraction of labels one cannot have means tending to zero, since the total negative part is negligible and a fixed positive level of $\mu$ captures most of the cells there.
* The iterated upper tail of $|d_{ds}|$ at one vanishes. On any positive list of pairs $(d,s)$ prescribe either pair of bits $F(i,s),H(s,P_di)$ on cells of $d$. First impose the former by the cut of $F$ at each $d$, then the latter by [moving glue §§1,3](moving-glue.md) on $(i,d)\mapsto P_di$ with test $s$. This preserves positive mass with denominator $n^3$. Either extreme would suppress a prescribed product sign, a contradiction. This argument also allows arbitrary initial marks on the cells of $d$ with positive initial joint mass.
* If the negative-tail assertion failed on a positive fraction of labels, take a contrary sequence with thresholds decreasing to zero. Retain a positive fraction with $e_d\ge c>0$ and choose a label uniformly there, then $s$ uniformly. Pass to a weak limit of $(e_d,D_d(s))=(e,D)$, using clipping. Then $D\ge-e$, $|D|<1$ almost surely by the previous step, and $\mathbb E D=0$. But $\mathbb E(e+D)(1-D)=0$ by the row means and the definition of $e_d$. Hence $D=-e$ almost surely, impossible. Replace $D$ by $-D$ for the other tail.

For this fixed choice of $S_d$, every positive family of sets $I_d\subset A_d$ of linear size on labels satisfying (6) sees positive occurrence mass with $i\in I_d,s\in S_d$. A positive family uses a fraction of labels bounded below. Apply the previous two-bit assertion with bits $11$, which recover the occurrence up to the flips. Likewise any linear subsets $U_d\subset\bar B_d$ see positive mass with $u\in U_d,s\in S_d$. First impose $H(s,u)=1$ by cut, then impose $F(T_su,d)=1$ by moving glue on $(s,u)\mapsto T_su$ with test $d$. The masks are on $(s,d),(u,d)$. The same holds for $r$ by transposition. Thus high values of the coupled profiles occur in every such separate test by (5)–(6). These statements do not impose two of the three sets simultaneously.

## 4. Large sets with absent and present incidences

Under (4), from every subsequence one can extract a further subsequence on which the following holds. For each $\epsilon>0$ there is $\kappa>0$ such that except on at most $\epsilon n$ labels $d$ for large $n$ there exist sets
$$
   I\subset A_d,\quad S=S_d,\quad U^-,U^+\subset\bar B_d,\quad
   L^-,L^+\subset\bar A_d
$$
of size at least $\kappa n$ each, with disjoint signs on each side, satisfying the following. All counts below fix this $d$. Errors $o(n^2)$ can be taken uniformly on the retained labels. Write $E(I,S,U)$ for the number of real cells in that box.

1. With $i\in I$, each of $(r,u)\in L^-\times U^-$ and $(r,u)\in L^+\times U^+$ occurs at least $\kappa n^2$ times. For the latter one can require $s\in S$. The two crossed products together see $o(n^2)$ occurrences with $i\in I$.
2. On the original partial Latin table,
$$
 \begin{split}
    E(I,S,U^-)+E(L^-,S,P_d I)&=o(n^2),\\
    \min\{E(I,S,U^+),E(L^+,S,P_d I)\}&\ge\kappa n^2.
 \end{split}                                                       \tag{7}
$$
In particular (4) is excluded if every three-part box of fixed positive side densities contains a positive density of real cells. There is no assumption of this sort on a general half host.

**Proof.** Use (6) with exceptional fraction less than $\epsilon/5$. For any fixed $\gamma>0$, outside at most another $\epsilon n/5$ labels, every $I\subset A_d$ of size at least $\gamma n$ has $\Omega_{\gamma,\epsilon}(n^2)$ occurrences with $s\in S$. Otherwise take minimizing sets on a positive fraction along a sequence with the proposed bound tending to zero, contradicting §3. We use this only once, after choosing $\gamma$. The typical degree, profile, flip and projection errors used below tend to zero uniformly outside $o(n)$ labels by their absolute mean estimates.

At one label use the positive operator on label space
$$
       T=\mathbb E_{u\in\bar B_d}R_d(u)\otimes R_d(u)
           +\mathbb E_{r\in\bar A_d}R'_d(r)\otimes R'_d(r).
$$
Here $x\otimes x$ sends $y$ to $\langle x,y\rangle x$. Its trace is at most 8. Use an orthonormal eigenbasis in decreasing order, padding projections past the dimension by zero. A fixed fraction $a=a(\delta)>0$ of the active rows have $\mu_d(i)\le e_d+\delta/4$ by their mean and boundedness. Call them eligible.

Pass to a subsequence on which for each fixed coordinate $j$ the mean squared $j$th coefficient of $J_d(i)$ over uniform $d$ and then uniform $i\in A_d$ converges. The sum of the limits is at most 1. This extraction is independent of $\epsilon$. Choose a fixed $K$ so the limiting series beyond $K$ has sum less than $\epsilon a(\delta/32)^2/40$. Choose $L_n\to\infty$ sufficiently slowly that the mean squared norm between $K$ (exclusive) and $L_n$ (inclusive) is less than twice this bound. Except on at most another $\epsilon n/5$ labels, at least half the eligible rows have intermediate norm at most $\delta/32$, by Markov's inequality. Partition the leading $K$-dimensional unit ball into finitely many sets of diameter $\delta/32$. At each retained label select one such class giving a set $I$ of these rows of size at least $\gamma n$ for fixed $\gamma>0$. Use for $v$ a leading projection in that class.

The leading difference plus the intermediate part has norm at most $\delta/16$. Both profile norms are at most 2. The residual part beyond $L_n$ contributes to the sum of the two profile mean squares at most $8/(L_n+1)$ for each row, by the eigenvalue bound. Therefore with
$$
          z(u)=\langle v,R_d(u)\rangle,\qquad
          z'(r)=\langle v,R'_d(r)\rangle,
$$
we have $|Z_d(i,u)-z(u)|\le\delta/4$ and $|Z'_d(i,r)-z'(r)|\le\delta/4$ for each $i\in I$ outside $o(n)$ holes on each side, uniformly. The two projections in §2 show this costs $o(n^2)$ occurrences. The subsequence qualification keeps the size of the finite cover independent of $n$ while the last error tends to zero.

Define $U^-,L^-$ by $z,z'\le e_d+2\delta$ respectively and $U^+,L^+$ by $z,z'\ge e_d+4\delta$. Crossed products now have negligible count by (5). Every occurrence with $i\in I,s\in S$ is in the positive product up to $o(n^2)$ exceptions by (5)–(6). These occurrences have positive mass by the choice of $\gamma$ and §3. Also $\mathbb E_{u\in\bar B_d} z(u)\le e_d+\delta/2+o(1)$ by (2) and the eligible rows. Since $|z|\le 2$, a positive fraction has $z\le e_d+\delta$. The cut of $G$ on the first projection with $i\in I$ now gives positive occurrence mass there. Equation (5) and the two approximations place these occurrences in the negative product up to $o(n^2)$ errors. All four side sizes follow by the keys in §2.

Finally any real cell counted in either box on the first line of (7) gives the corresponding occurrence with $i\in I,s\in S$ by the appropriate projection, except for $o(n^2)$ failed flips. The projections are injective. This proves both lines of (7), decreasing $\kappa$ to accommodate all lower bounds. The index $d$ of the box is a parameter. It is not a fourth independent vertex of a counted edge.

## 5. Consequences for deviations from the column means

Use normalized cut norms on the indicated domain times the full label set. At (4) all three quantities
$$
    \|J_d-D_d\|_\square,\quad
    \|R_d-D_d\|_\square,\quad \|R'_d-D_d\|_\square                  \tag{8}
$$
stay positive in the iterated lower-tail sense over $d$. For $R_d$ take the difference of the mean of $Z$ on $I\times U^+$ and $I\times U^-$. This is bounded below by $\delta$ for large orders by the approximations. The probe $\mathbb E_{i\in I}J_d(i,b)$ is bounded by one and the contribution from $D_d$ cancels. The same proof applies to $R'_d$. If a lower tail persisted, restrict to a contrary subsequence with a fixed positive fraction tending to zero, then use §4 with a smaller exceptional fraction. This avoids claiming a uniform box size across all subsequences.

For $J_s$ use the positive tail in (6) at label $s$. For all but an arbitrarily small fraction of $s$ there is positive occurrence mass with $d_{sd}>e_s+6\delta$. Indeed the count at $s,d$ is $n(1-d_{sd})/8+o_{L^1(s,d)}(n)$, and the iterated upper tail at one vanishes. Choose a fixed cutoff below one omitting fewer than half the selected labels $d$ at all but the allowed fraction of $s$. Equation (5) and $1-Z\ge0$ up to vanishing mean deficit give $C_s(i,r)\ge d_{sd}$ up to vanishing mean deficit. Each pair $i,r$ at $s$ gives at most one occurrence, so $C_s>e_s+3\delta$ on a positive fraction of row pairs there. On the other hand
$$
 C_s(i,r)-e_s=\langle J_s(i)-D_s,J_s(r)\rangle+
                     \langle D_s,J_s(r)-D_s\rangle .
$$
The absolute mean on row pairs is at most a constant times $\|J_s-D_s\|_\square$ by testing the first term for each fixed $r$ and the second with the common bounded vector. This proves (8).

These obstructions require simultaneous structure within matchings. The global cuts of $f,g,h$ do not imply any of the three conditional cuts in (8) vanish. The absence of cells in (7) likewise does not follow from a cut of a shadow. The endpoint, general positivity of both centre bits and a strict half gap remain separate questions.


