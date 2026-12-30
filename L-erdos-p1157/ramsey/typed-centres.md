# Locating the remaining reversal sign

[JOINT PROOF, provisional hand proof] We distinguish centre types from probe types and do not assume that swapping the two tests leaves their centre unchanged. The setting is [typed probes §§1–3](typed-probes.md), with the additive quotient and the stated spectral hypotheses. We suppose $N=o(n^3)$, half density, and $K_\sigma^Y=o(1)$ for either one sign. In §1 there is no saturation requirement.

## 1. Support of the failures of antisymmetry

Use row and symbol centre $p,t$ of types $P,T$. Let $b,s$ of types $B,S$ be active at both. Call a failure the equality of signs
$$
                 g(T_b t,P_s p)=g(T_s t,P_b p).
$$
Order the two labels so that $F(T_b t,s)=1$, unique up to angular errors. Then, outside $o(n^4)$ exceptions, every failure has
$$
 \boxed{\quad g(p,t)=-\sigma,\qquad
    H(s,P_b p)=0,\quad H(b,P_s p)=1,\qquad
    \begin{cases}
     \chi(P+S)=0\ \text{or }T=B=0,\\
     \chi(T+B)=0\ \text{or }P=S=0 .
    \end{cases}\quad}                                              \tag{1}
$$
In the last two lines we require $\chi(P+T)=0$. The first three conclusions apply at all centre types.

Indeed take $i=T_b t,a=T_s t,c=P_s i,z=P_b p$. There is an original triangle with missing outer pairs by the three angle flips, and the extra edge $(p,b,z)$. Its comparison $W=g(p,c)g(a,z)$ is negative exactly on failures, by the flip at $s$ on $p,i$. The baseline at $I=F(p,s)=1$ forces $g(p,t)=-\sigma$ on failures, and $J=H(s,z)=1$ would then force $W=1$. The row flip now gives the other incidence. Here $[i]=T+B$ and $[a]=T+S$. Unless $T=B=0$, [typed probes (2)](typed-probes.md) gives $m>CL/r$ outside negligible mass, enough for the high test since $r\sqrt n=O(L)$. The outer tag at $p,t$ is $\chi(P+T)$. With this tag zero and $\chi(P+S)=1$, the first implication in typed probes (9) makes $W=1$. This proves the first spectral restriction.

Transpose the system, using new centre $t,p$ and the same labels in the **reverse** order $s,b$ by the row flip just proved. The sign of this centre is still $g(p,t)$. This is an application of the first test to a different triangle. It is not the second test at the original triangle, which would have centre $(i,z)$. The transposed mask hypotheses hold with the same ranks, since $f,h$ exchange roles and $g$ transposes. The first spectral restriction there gives the last line of (1). All triangle exceptions have at most $n$ lifts and all erroneous edges at most $O(n^2)$ lifts in either order. The proof uses full multiplicities independently in the two orders.

For the exceptional table $\chi^{-1}(0)=\{0\}$, (1) gives the following rule on $P=T=v$:
$$
 \begin{array}{ll}
 v\ne0 &\Longrightarrow\quad B=S=v,\\
 v=0   &\Longrightarrow\quad B=0\text{ or }S=0 .
 \end{array}                                                       \tag{2}
$$
In particular at a nonzero diagonal type every mixed pair of label types gives opposite crosses off negligible mass. This is a restriction on the two signs' equality at one centre, including the case of two negative crosses. No control of the off-diagonal centre types follows from the spectral part of (1).

## 2. Lower-tail saturation forces both a discrepancy and an actual reversal

Suppose now that [saturation blocks (1)](saturation-blocks.md) holds with ceiling $L$ as in [unequal cutoffs (2)](unequal-cutoffs.md), and along some subsequence a positive original fraction of the witness has
$$
                              m\le C L^2/n                        \tag{3}
$$
for fixed $C$. Work on that subsequence. By unequal cutoffs §4 the only remaining table has $\chi^{-1}(0)=\{0\}$. As in that proof both adjacent signs on zero rectangles are flat through every $k=o(n/L)$ and through $r$. Fix a nonzero $v$, and any $S_0\subseteq Y_v$ of density bounded below in the full label set.

Use two blocks with labels in $S_0$ as in [opposite charts (1)](opposite-charts.md):
$$
               (X_0,S_0,Z_v),\qquad (X_v,S_0,Z_0).
$$
Let $\Delta_{01},\Delta_{10}$ count their two orders of unmasked discrepancy in $n^4$ units. For $p\in X_v,t\in Z_v$, let $K_v(S_0)$ count, in these same units, **ordered** $b,s\in S_0$ active at both $p,t$ with $g(p,t)=-\sigma$ and both crossed signs positive. Then
$$
          \boxed{\qquad \Delta_{01}=\Delta_{10}+o(1)
                   =2 K_v(S_0)+o(1),\qquad
                     \liminf K_v(S_0)>0.\qquad}                    \tag{4}
$$
In particular every such square supplies genuine reversals of the other sign, localized to the sole permitted label class in the first line of (2).

To prove this, take the order $01$, with $[a]=0,[b]=[s]=v,[p]=v$. Thus $[c]=[t]=v,[z]=0$. Use $I,J$ as before and $X=\sigma g(p,t)$. Both outer tags are zero. The $h$ tag is one, the $f$ tag zero. In order $10$ the two adjacent tags are interchanged. On either triangle type all but negligible original mass has $m_{\rm full}>b_nL$ for a common slowly diverging $b_n$, by typed probes (7)–(8). This remains true by restriction to the indicated labels, retaining the **full** multiplicities.

In order $01$, $W=1$ on $J=1$ by typed probes (9). Also
$$
                   \int f(p,s)1_{\{W=-1\}}=o(1),\qquad
                   \int X1_{\{W=-1\}}=o(1),                      \tag{5}
$$
where the integrals count all indicated tests divided by $n^4$. The first identity follows by testing the matrix of $W$ at fixed $a,b$, of rank at most $n/(b_nL)$, against the flat $f$. The second uses the same rank bound against $g(p,t)$ with injective $t$ and $n/(b_nL)=O(L)$. Both unweighted means vanish by the two cuts. The argument works on arbitrary further selections of the triangles made before the probe. For order $10$ use $h(s,z)$ in the first identity instead of $f(p,s)$, and $W=1$ on $I=1$.

Let $E_{01}$ be the discrepancy set in order $01$, and $E_{10}$ that in order $10$. In the first, $I=1$ forces $X=-1$, and both have half the discrepancy mass by (5). In the second, $J=1$ forces $X=1$, and again both have half that mass. Thus, outside negligible errors,
$$
 \begin{array}{c|cc}
     &\text{constant on the discrepancy set}&\text{balanced relation}\\ \hline
     E_{01}&J=0& f(p,s)=-X\\
     E_{10}&I=0& h(s,z)=X .
 \end{array}                                                       \tag{6}
$$
For each set, half its mass therefore has $I=J=0$. On either order the strip score satisfies $Q_\omega^P\ge1/2-o(1)$ in mean positive deficit. Indeed in order $01$ the half of the discrepancy in $I=1$ is contained in $I=1,J=0,X=-1$. This pattern has strip mass $1/8+o(1)$ in absolute triangle mean by [typed probes (11)](typed-probes.md) and the cut in $X$. Use (5) with arbitrary further selections. The same proof in order $10$ uses $I=0,J=1,X=1$. Consequently $Q_\omega\ge1/(2q)-o(1)$ on these types by nonnegative mean deficits on the other strips.

To count failures at centres of type $v,v$ with both labels in $S_0$, take the order at $t$ as in §1. The failures are exactly the $I=1$ part of $E_{01}$, counting unordered label pairs once. Conversely orienting the transposed problem at $p$ gives precisely the $J=1$ part of $E_{10}$, with the original second test now at centre $(i,z)$ of type $v,v$. Thus ordered failures have mass $\Delta_{01}+o(1)=\Delta_{10}+o(1)$. Both-positive and both-negative crosses have equal mass up to $o(1)$ here. At each $p,t$ with the required types and sign, the eligible label set is fixed, and the difference of the two counts is the sum of the two crossed signs divided by two. Each sum has magnitude $o(n^2)$ uniformly by the cut of $g$ on the two injective images of that set. This proves the equalities in (4). Strict positivity follows from opposite charts (1).


## 3. The selected label has to be a zero

Here we drop (3). Assume interior saturation as in [saturation blocks (1)](saturation-blocks.md), with the translated types and ceiling $L$ of typed probes §5. In particular the dense small-score witness is of type $A=B=S=0$ apart from negligible mass. Then
$$
                          \boxed{\chi(0)=0.}                       \tag{7}
$$
This eliminates the other sign choice for a binary quotient. It also says that the selected child is flat through $L$ on the outer side and through $r$ on both adjacent sides, regardless of the total number of types.

Here is the strip form of (1). Use $A=[a],B=[b],S=[s],D=A+B+S$ for the triangle and $P=[p]$ for the probe. Suppose $\chi(P+A+S)=0$. Then a negative comparison requires
$$
 \begin{split}
   I=1 &\quad\Longrightarrow\quad
                    \chi(D)=0\ \text{or } P=S=0,\\
   J=1 &\quad\Longrightarrow\quad
                    \chi(A+S)=0\ \text{or } P+B=S=0               \tag{8}
 \end{split}
$$
up to negligible errors. For $I=1$ use the second spectral condition of (1) at the centre $p,t$ with $T=A+S$. For $J=1$ use the same condition on the transposed triangle with centre $z,i$, so $P'=P+B$ and $T'=D$. The ordered middle label of that triangle is still $b$. The additional reversal of label order is already built into (1).

If $\chi(0)=1$, choose a zero $v\ne0$ and use $P=v$ on the witness. By (8) both mixed types have $W=1$ off negligible mass. Yet $W=W_0$ up to negligible probe mass on this list by [typed probes §2](typed-probes.md). Both mixed types have positive mass and $X$ is balanced on each. This contradicts $W_0=X$ on $10$, for example. All uses of (8) are in the full host, so the opposite triangle need not survive the deletion. This proves (7).

## 4. An additional numerical contribution after deletion

On **every** original type
$$
                         A=B=0,\quad S=v,\quad \chi(v)=1,
$$
take $P=v$. Then $\chi(P+A+S)=\chi(0)=0$, and (8) gives $W=1$ whenever $I=1$ or $J=1$, outside negligible mass. The square in [typed probes (11)](typed-probes.md) contains $0,v$ and hence is nonconstant. Thus $d_{bs}^v=o(1)$ in absolute pair mean and the $00$ mass is $1/4+o(1)$ in strip units. Consequently
$$
              Q_\omega^v\ge1/2-o(1),\qquad Q_\omega\ge1/(2q)-o(1)
                                                                    \tag{9}
$$
in mean positive deficit. Also $D=v\ne0$, so $m>CL/r$ outside negligible surviving mass by typed probes (2) for any new deletion. This argument supplies a positive score even though the direct high test on this strip has **neither** adjacent rank approximation.

Let $d_\chi$ count the ones of $\chi$. Among the $q^3$ type triples, the proofs of [typed probes (2)–(3)](typed-probes.md) already cover all but $2q-1$ triples at the smaller multiplicity cutoff and vanishing score threshold. The $d_\chi$ new types are distinct members of the excluded set with $A=B=0$, $D\ne0$. Thus after any deletion of at most $\delta M_0$, the fraction in original units with $m>CL/r$, $Q_\omega>\epsilon_n$ satisfies
$$
        \boxed{\quad \Pr_{\rm orig}\ge
          1-\delta-\frac{2q-1-d_\chi}{q^3}-o(1)\quad}              \tag{10}
$$
for every $\epsilon_n\downarrow0$. This gives at least $1/2$ in lower limit after quarter deletion for **every** $q$, since $q\ge2$ and $d_\chi\ge1$. Any strictly smaller fraction is available at a sufficiently small fixed positive score threshold by diagonal extraction.

For $q=2$ and quarter deletion we also have, for every fixed $C,\epsilon>0$,
$$
 \boxed{\begin{split}
 \Pr_{\rm orig}(\text{survives},\ m>CL/r,\ Q_\omega>1/8-\epsilon)
                     &\ge 7/18-o(1),\\
 \Pr_{\rm orig}(\text{survives},\ m>CL,\ Q_\omega>1/8-\epsilon)
                     &\ge 1/72-o(1).
 \end{split}}                                                      \tag{11}
$$
Indeed (7) lets us retain the stronger of the two bounds of typed probes §9. The original mass before subtracting deletions consists of $1/2$ from $B=1$, $1/72$ from the child $A=1,B=S=0$, and the new $1/8$ from $A=B=0,S=1$ in (9). They are disjoint, and the score is measured in the full host. Only the first bound of (11) receives the new contribution. For the larger cutoff keep the $B=S=1$ types and the child contribution. The numerical estimates (10)–(11) still require an interior saturation witness in the host, although the subsequent deletions are arbitrary.


## 5. Three product spectra on the same reverse occurrences

Return to (3) and its single-zero table. In particular both adjacent signs in the $000$ block are flat through every $k=o(n/L)$. We give a column-level version of [product heads §§3–4](product-heads.md). The input here is spectral and subcubic. The test on the $00$ discrepancies is essential for obtaining all three conclusions separately.

Take the original triangles
$$
          \rho=((a,s,t),(i,b,t),(i,s,c)),\quad
                   [a]=[i]=[t]=[c]=v\ne0,\quad [b]=[s]=0 .
$$
Test $p\in X_0\cap A_b$, so $z=P_b p$ is in $Z_0$ up to negligible exceptions. Put
$$
          e_\rho=\frac{2q}n\sum_{p\in X_0\cap A_b}1_{\{W=-1\}}.
$$
Here $m_{\rm full}>b_n L$ off negligible mass for a slowly diverging $b_n$, by the common-zero exclusion of typed probes §4 for $B=S=0,A=v$ (use strip $P=v$ for that exclusion). Both $f(p,s)$ and $h(s,z)$ pair negligibly against the discrepancy on $P=0$: repeat (5) with the two flat adjacent signs and use the rank at most $1+n/(b_n L)$ of the discrepancy indicator. Thus $I$ and $J$ each occupy half of this discrepancy. Since $11$ is forbidden by the two baselines, $00$ is negligible too. On the discrepancy we have
$$
                        f(p,s)=-h(s,z)=-\sigma g(p,t)              \tag{12}
$$
apart from negligible errors. In particular $e_\rho\le(1-d_{bs}^0)/4+o(1)$ in mean positive excess by the cut in $X$ on each mixed type.

Define the following zero-padded matrices with columns restricted to $s\in Y_0$. Undefined matching values give zero:
$$
 \begin{split}
 J_b(p,s)&=1_{p\in X_0\cap A_b,\ P_b p\in Z_0} f(p,s)h(s,P_b p),\\
 U_a(p,s)&=1_{p\in X_0} f(p,s)g(p,P_s a),\\
 V_c(z,s)&=1_{z\in Z_0} h(s,z)g(T_s c,z).
 \end{split}
$$
On the discrepancy their values are $-1,-\sigma,-\sigma$, respectively, by (12) and the angle $g(i,z)=-g(p,t)$. Choose the same $k=\lceil n/(\sqrt{b_n}L)\rceil=o(n/L)$ for all three leading singular projections at entry scale, denoted by a superscript $[k]$. In original triangle mean positive deficit,
$$
  \boxed{\quad\frac{2q}{n}
       \min\{\|J_b^{[k]}(:,s)\|_2^2,\|U_a^{[k]}(:,s)\|_2^2,
                         \|V_c^{[k]}(:,s)\|_2^2\}\ \ge e_\rho-o(1).\quad}  \tag{13}
$$
The column norms in (13) use counting measure. Indeed for any sublist fix $a,b$ and use the discrepancy columns on the selected $s$. They have at most $n/(b_n L)$ different nonzero values as vectors since each such column is fixed by $c$. Against either of the first two matrices the normalized tail costs at most $\sqrt{n/(b_n L)}\,k^{-1/2}=o(1)$ by rank and the Frobenius bound. For the third fix $c,b$, pull rows through $P_b$ and count the distinct $a$ instead. Thus replacing any of the three products by its projection has negligible **absolute** error in the signed discrepancy average per triangle, in original mean, by selecting the sign of that error. Use $2xy\le x^2+y^2$ with the appropriately signed projected column and the discrepancy indicator. This proves (13).

### Transfer from the witness

Write $\ell_{sb}$ for the number of selected $000$ witness triangles at middle label $s$ and internal label $b$. We obtain on the same $\rho$
$$
                       e_\rho\ \ge\ 2q\ell_{sb}/n-o(1)             \tag{14}
$$
in original mean positive deficit. In particular (13) is nontrivial on a positive fraction for every $v\ne0$.

To see this pair $\rho$ with all these opposite witnesses
$$
                 \tau=((d,b,u),(j,s,u),(j,b,w)).
$$
The two probes $i,a$ of $\tau$ have types $10,01$ respectively, with corresponding probes $d,j$ of $\rho$ having types $01,10$. The two comparison signs agree respectively across this pairing, by [opposite centres (6)](../opposite-centres.md) and its reverse. Explicitly
$$
          W_\rho(d)=W_\tau(i),\qquad W_\rho(j)=W_\tau(a),
$$
since $g(i,w)=-g(j,t)=g(a,u)$ and $g(d,t)=-g(i,u)=g(j,c)$ by the two chains of angular flips. At the small-score witness, $W_\tau=W_0$ apart from $o(n^4)$ tests, so these two values are $\sigma g(i,u)$ and $-\sigma g(a,u)$ up to negligible errors. At fixed $b,s$, $u$ is injective over the witnesses, and both $i$ and $a$ individually are injective over the $\rho$ list. The cut of $g$ on the two rectangles therefore gives $\ell_{sb}/2$ negative comparisons in each test, with error $o(n)$ in full mean over $\rho$. The two probe sets are disjoint, since $d$ is a hole at $s$ and $j$ is active there. This yields (14). Failed flips have at most $n$ extensions and each witness with one specified probe fixes the other triangle.

For positivity, $\sum_{s,b}\ell_{sb}=\Omega(n^3)$, so a dense set has $\ell_{sb}\ge\kappa n$ for fixed $\kappa>0$. At each ordered $b,s$ the number of $\rho$ is the $11$ count in $X_v\cap A_b$ up to angular and type errors. On every such dense set the aggregate count has positive lower density by the two cuts and moving glue, as in typed probes §2, here with the label-pair mark directly in the masks. Thus (13) forces simultaneous leading energy on restricted columns of all three product families. In contrast the individual $f,h$ signs on $000$ are flat through this rank. Nothing in this conclusion forces a product of two individually flat signs to be flat.


## 6. A factor of two and two strict inequalities

Keep the notation and hypotheses of §5. In (13) one may replace the right hand side by **twice** $e_\rho$ while restricting the energy to the correct sign of the original product. For $U,V$ the inequality is strict on dense lists where $e_\rho$ is bounded below.

For clarity take the following three signed projected columns $R$ and row sets $D_0,D_1$. Brackets denote $(2q/n)\sum$ over the row coordinate, with the $J$ row domain already restricted to $X_0\cap A_b,\ P_b p\in Z_0$. For $U,V$ use all of $X_0,Z_0$ respectively. In all three rows let $E$ denote the discrepancy set on the matching at $b$, always retaining both type restrictions and pulled to the indicated row coordinate.

| $R$ | $D_0$ | $D_1$ |
|---|---|---|
| $-J_b^{[k]}(:,s)$ | $f(p,s)=-h(s,P_b p)$ | $f(p,s)=-\sigma g(p,t)$ |
| $-\sigma U_a^{[k]}(:,s)$ | $U_a(p,s)=-\sigma$ | $F(p,b)=1$ |
| $-\sigma V_c^{[k]}(:,s)$ | $V_c(z,s)=-\sigma$ | $H(b,z)=1$ |

For $C(R)=(2R-1)_+$, the following chain holds in original mean positive deficit at each inequality:
$$
 \boxed{\quad
   \langle R^2 1_{D_0}\rangle\ \ge\
   \langle C(R)1_{D_0}\rangle\ =\
       2\langle C(R)1_{D_0\cap D_1}\rangle+o(1)
                  \ \ge\ 2e_\rho-o(1).\quad}                      \tag{15}
$$
In the middle equality the error is in absolute mean. Indeed the signed pairing argument for (13) gives
$\langle R1_E\rangle=e_\rho+o(1)$ in absolute mean, and $\langle1_E\rangle=e_\rho+o(1)$. Thus $\langle C(R)1_E\rangle\ge e_\rho-o(1)$. By (12) one has $E\subseteq D_0\cap D_1$ apart from negligible errors. The column has uniformly bounded normalized second moment since each projected column is an orthogonal projection of the original column, so the exceptional rows cost $o(1)$ in mean. The first inequality is pointwise.

For the middle equality fix $b,s$ for $J$, $a,s$ for $U$, and $c,s$ for $V$. In each case $C(R)1_{D_0}$ is fixed. The remaining variable runs injectively over $t,b,b$ respectively on the selected triangles. The $g,F,H$ cuts therefore give the factor $1/2$, even with arbitrary signs on the triangles to take absolute errors. To use the cut, truncate the row weight at a fixed height first. The discarded first moment is uniformly small by the column bound, and we let the height tend to infinity afterwards.

For each of $U,V$, and each fixed $\xi>0$, any positive-density sublist with $e_\rho\ge\xi$ has
$$
     \liminf\ \mathbb E_{\rm sublist}
          \langle C(R)1_{(D_0\cap D_1)\setminus E}\rangle>0.        \tag{16}
$$
For $U$, the mass before removing $E$ is positive by (15). Pass to a positive level set of $C(R)$ retaining positive counting mass, using the uniform second moment. Split by the bit $F(p,s)$, retaining a positive piece. With $a$ fixed, the level and bit and $D_0$ are a mask on $(p,s)$, the triangle selection a mask on $(b,s)$, and $D_1$ requires the position $(p,b)$ of the partial Latin table to exist. The output is $P_b p$. We can also require the two type restrictions on this position up to negligible errors. By [moving glue §§1,3](moving-glue.md), the outcome $H(s,P_b p)=F(p,s)$ has positive counting mass on this piece. The conclusion after averaging over $a$ follows by applying the uniform positive lower bound on a positive proportion of the slices. This outcome excludes $E$ by (12), proving (16). For $V$ fix $c$ and use the inverse table $(z,b)\mapsto T_b z$, splitting instead by $H(s,z)$.

Consequently for these two products the original mass with $e_\rho\ge\xi$ and $\langle R^2 1_{D_0}\rangle\le 2e_\rho+\epsilon_n$ tends to zero for every $\epsilon_n\downarrow0$. This proof supplies no numerical gap. It gives no such strict assertion for $J$ since the fixed mask for that test already observes both bits. For $J$ we have the exact slack
$R^2-C(R)=\min(R^2,(R-1)^2)$, so equality in the unrestricted column bound would force the signed projection close in mean square to a binary column supported on the mixed positions.

### Multiplicity on the other two orders

In §2 one can also bound the discrepancy on $m_{\rm full}>s_n R_0$ by $o(1)$ for every $s_n\to\infty$, where $R_0=1+N/n^2$. Indeed work on the **full** types with $S_0=Y_v$. For either order the negative set on the prescribed strip is fixed by the tip. On the first order $J=0$ there off negligible mass and on the second $I=0$. The internal label type need not be fixed by the tip. Discard tips where the selected representations in that order are fewer than $s_n^{-1/2}$ times the full multiplicity, at a cost of at most $s_n^{-1/2}M_0$ selected occurrences. Likewise discard tips having fewer than half good labels in the selected list, at cost $o(n^3)$ since any one bad label has at most $n^2$ occurrences. On the remaining tips of the tail, the selected multiplicity divided by $R_0$ diverges. A positive contribution requires positive-density negative sets at a positive mass of tips in occurrence units. The corresponding uniform positive test [negative probes (1)](../negative-probes.md) applied to their good labels forces a positive activation mass, a contradiction. This bound passes by domination to every $S_0$. Along with (4) and $m_{\rm full}/L\to\infty$ in occurrence probability, it requires $R_0/L\to\infty$ under (3). It does not impose either missing activation on the reverse occurrences of §5.


## 7. Finite accounting and refinement

[DATA] [Checks](check_typed_centres.py) verify 755,744 ordered support calculations on 194 reduced masks. On 114 small boards there were 3,323 oriented comparisons after incidence and sign exceptions, 265 reversed orders passing the requisite baseline tests, and 2,144 opposite pairs, including 1,988 with both angular chains intact. There were 14,784 column tests retaining the cap, target, cut and signed-pairing errors and 3,343 projection tests, including 1,290 above a nontrivial multiplicity cutoff. These checks cover finite identities only.

[UPDATE] [Tournament cuts (8)](tournament-cuts.md) adds $1/37632$ to each of the two lower bounds in (11). It uses the two orders of the child's directed cycle test and a reference tournament on the label set.
