# A density increment at equality of the two rank tests

[JOINT PROOF, provisional hand proof] The inputs are [two-way switch §§1–3,8](two-way-switch.md), [band quotient §§3–4](../band-quotient.md) and [single sign factors §§2–4](single-sign-factors.md). The last input can be used just on a finite table. We need no compact singular-coordinate argument in this application.

**Strengthening.** Sections 6–7 give $q^3\rho\le\rho_\sigma$, a restriction to a single block and exclusions of saturation in terms of the full multiplicities and the configuration count.

## 1. Statement

Use $|E|/n^2\to1/2$, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either one fixed sign, as in [centre split](../centre-split.md). With $M_0=(1/8+o(1))n^3$ the original number of triangles with three missing outer pairs, let $\rho_\sigma$ be the supremum of possible limiting fractions of small-score lists in such sequences with this sign. A small-score list has positive lower fraction of $M_0$ and vanishing mean $(Q_\omega)_+$. Use zero for the supremum if none exist.

Let $m$ be the remaining tip multiplicity after arbitrary prior occurrence deletion, and $\mathcal S$ any further small-score sublist, without updating these multiplicities. Write
$$
   w_r=(B_f(r)+B_h(r))/2,\qquad
   b_*=B_g(Ar\max(m,n/m)),\qquad A\to\infty .
$$
Here $r$ may be any prescribed integer rank sequence in $[1,n]$. Suppose
$$
   |\mathcal S|/M_0\to\rho>0,\quad w_r\to w\in(0,1),\qquad
                     \mathbb E_{\mathcal S}(b_*-w_r)_+=o(1).      \tag{1}
$$
After passage to a subsequence there is a fixed integer $d\ge1$ with $q=2^d$ such that
$$
             \boxed{\quad qw\in\{1,\ldots,q-1\},\qquad
                    q\rho\le\rho_\sigma\le1.\quad}               \tag{2}
$$
In fact the host has an approximate quotient by $\mathbb F_2^d$ on the three vertex sets. All but $o(n^3)$ selected triangles have the two label vertices in the same class, the two row vertices in the same class and the two symbol vertices in the same class. Some induced half host of relative size $1/q+o(1)$ retains a small-score list of fraction at least $q\rho-o(1)$ in its own normalization.

In particular, when $w_r$ tends to a nondyadic point of $(0,1)$, equality is excluded even on positive sublists. For survivors in original units,
$$
  \lim_{\epsilon\downarrow0}\limsup_n\sup_{\rm deletions}
     M_0^{-1}\#\{\tau:Q_\omega\le\epsilon,\ b_*\le w_r+\epsilon\}=0.    \tag{3}
$$
For $w$ dyadic of reduced denominator $q_0\ge2$ the left side is at most $\rho_\sigma/q_0$. Indeed a larger value in either case gives a contrary list for (1) by diagonal extraction. This does not exclude very small scores with a strict positive excess of outer energy. In view of [two representation tests §§1–4](../two-representation-tests.md) the hypotheses are only of interest beyond the quadratic-count case.

## 2. Two internal symbols with the same profile

Increase $r$ to a common separated adjacent rank $k$ between $r$ and $\lceil A^{1/3}r\rceil$ as in [joint head charge §1](joint-head-charge.md). The comparison of two-way switch (1) at $k$ with multiplier $A^{1/3}$ and monotonicity show $w_k=w_r+o(1)$ and saturation also at $k$. Use the working outer rank $l$ and the binary arrays $C_f,C_g,C_h$ given by two-way switch §8 after discarding $o(n^3)$ occurrences. In particular their global means tend to $w$, their column and row means converge to $w$ in absolute mean, and each binary array represents the head times its sign up to vanishing normalized squared error.

Write the triangles as $(a,s,t),(i,b,t),(i,s,c)$, with probe $p\in A_b$ and $z=P_b p$. We have
$$
       \mathbb E_{\mathcal S}\mathbb E_p
           |C_f(p,s)-C_g(p,c)|=o(1)
$$
by two-way switch (13). We claim the same assertion with $t$ in place of $c$.

Indeed with the integral, $X,W,W_0,R,Z,K_t$ of that note, its high-rank test gives $\int R XW(1-K_t)=o(1)$. Replace $W$ by $W_0$ by (7) of that note and the small score. On equal types the resulting term vanishes in the limit. The part with $X$ uses the cut of $g$ and the part with $XK_t$ uses the vanishing operator norm of the head, since $t$ is distinct at $b,s$. On the mixed types $XW_0=Z$. Use the squared approximations to replace the head entries in $R$ by their masked signs and $K_t$ by $C_g(p,t)$. Cauchy applies since each matrix coordinate of these replacements has at most $n^2$ lifts to a triangle with probe. We obtain
$$
       \int_{\rm mixed}
           \frac{C_f(p,s)+C_h(s,z)}2\, (1-C_g(p,t))=o(1).        \tag{4}
$$
In particular this nonnegative integrand controls the mismatch $C_f=1,C_g=0$ on $10$.

At each fixed $t$ use the table $(p,b)\mapsto P_b p$ with test point $s$. The two masks are
$$
    F(p,s)C_f(p,s)(1-C_g(p,t)),\qquad
             1_{\{(b,s,t)\text{ is a selected key}\}} .
$$
There is at most one occurrence at this key. The contribution with $H(s,P_b p)=0$ is negligible in mean over $t$ by (4). By [moving glue §1](moving-glue.md) the contribution before the $H$ test is also negligible, as otherwise some sequence of $t$ has positive total mass and vanishing missing mass. Remove $F(p,b)$ by cut at fixed $s,t$ using the two independent weights in $p,b$. This leaves the average over the selected occurrences and all rows of $F(p,s)C_f(p,s)(1-C_g(p,t))$.

To remove the factor $F(p,s)$, use that $f C_f$ is cut-small. It differs from the adjacent head by $o(1)$ in normalized squared norm, and that head has vanishing normalized operator norm. At fixed $t$ the remaining weights are on $p$ and on $s$ separately, the latter obtained by counting the possible $b$ with denominator $n$. Thus the indicator $F=(1+f)/2$ can be replaced by $1/2$ in this product. The one-direction mismatch tends to zero, and equality of the two column masses in list mean gives the other direction. We have proved
$$
        \mathbb E_{\mathcal S}\mathbb E_p
                    |C_g(p,t)-C_g(p,c)|=o(1).                     \tag{5}
$$
The extra cut step is needed because (4) only imposed the mismatch on mixed probes.

## 3. Finite classes

The binary array $C_g$ is approximately invariant under angular transposition by the ordinary projected flip. It has a positive density of columns within vanishing normalized Hamming distance of a single common vector by two-way switch §8. Thus [band quotient §§3–4](../band-quotient.md) applies with $X,Z$ the table axes and $Y$ the pivots. To recall why its hypotheses suffice, let $C$ be the dense set of nearly identical columns with common vector $u$, and put $R(x,b)=1_{\{x\in A_b,\ P_b x\in C\}}$. Whenever $R(x,b)H(b,z)=1$ we have $C_g(x,z)=u(T_b z)$ up to $o(n^3)$ errors by the flip. Hence for row distance $d_X$ of $C_g$,
$$
            \mathbb E_{x,y}d_X(x,y)\mathbb E_b R(x,b)R(y,b)=o(1).
$$
Here $H(b,z)$ can be removed by cut at fixed $x,y$. Almost every $R$ row has positive density $|C|/(2n)+o(1)$ by the cut of $G$. A bounded number of balls of slowly vanishing radius covers almost all rows, by the pairwise-negligible-intersections argument of band quotient §3. Since the alphabet is finite, after passing to limits this gives a fixed finite table $A$ with distinct rows and distinct columns on types of positive mass, agreeing with $C_g$ off $o(n^2)$ entries.

As in band quotient §4, typical matchings pair the row and symbol types by bijections $\pi_b$ from row types to symbol types up to $o(n^2)$ total edge errors. The cut bounds give full support on both margins for almost every matching. Two positive pairs of types $(x,z),(y,u)$ in its limiting type law must satisfy $A(x,u)=A(y,z)$. Distinct rows and columns therefore force a bijection. Every type pairing occurs by the cut of $G$, so all types on both sides have mass $1/q$ for some common $q$. Each row and column of $A$ has $qw$ ones. In particular $q>1$. The first flip gives
$$
               A(x,\pi_b y)=A(y,\pi_b x)                          \tag{6}
$$
for every limiting positive-frequency permutation and all types $x,y$.

## 4. All permutations are translations

Since $C_g$ is a bounded-complexity step array up to vanishing squared error and approximates the outer head times the sign, take it for $L$ in [single sign factors (1)](single-sign-factors.md). That proof uses only §§2–4, not the limiting coordinate argument. For every two positive-frequency permutations $\pi_b,\pi_s$ this gives
$$
        A(i,\pi_s p)=A(\pi_s^{-1}\pi_b i,\pi_b p)
                    = A(p,\pi_b\pi_s^{-1}\pi_b i)                 \tag{7}
$$
on all row types $i,p$. Indeed the first equality is the second swap with $t=P_b i$, and the second uses (6). The two free inputs at $b,s$ can be chosen independently in each required type. Their common-domain densities are $1/(4q)+o(1)$ in absolute pair mean by the cuts on $F,H$. The changed entries and edge exceptions have negligible full mass by injectivity at $b,s$.

Using (6) on the left side and distinct columns yields $\pi_s=\pi_b\pi_s^{-1}\pi_b$. Identify the two type sets by one positive-frequency permutation. Then all permutations square to the identity and commute. The generated group is transitive because every type pairing occurs, and its faithful action is regular. Hence $q=2^d$. Label both type sets by this group. Write $\gamma(x),\zeta(z)$ for the two type maps, and $\nu(b)$ for the translation of a label. All maps have asymptotically uniform fibres, the last by the cut on $G$. Apart from $o(n^2)$ edges,
$$
                 \gamma(x)+\nu(b)+\zeta(z)=0.                    \tag{8}
$$

## 5. Restriction and counting

By (5) and distinct columns of the table, $\zeta(t)=\zeta(c)$ on the list apart from $o(n^3)$ occurrences. The loads on $t,c$ are bounded by $n^2$ each. The three actual edges of a triangle each have at most $n$ extensions in their specified role. Thus by (8), except on negligible mass,
$$
              \gamma(i)=\gamma(a),\qquad \nu(b)=\nu(s).
$$
Each retained triangle belongs to one of the $q^2$ blocks
$$
        X_u\times Y_v\times Z_{u+v},
$$
where the parts are fibres of (8). Restrict to the actual edges in this block and pad to the largest class size $n'=n/q+o(n)$. This gives another half host by the shadow cuts and (8), with $N'=o((n')^3)$. Each shadow agrees with the original on its rectangle except at $o(n^2)$ positions. The remaining triangles have all three original holes and all three cells in the block. The vanishing sign condition persists. For the occupied sign this is immediate by restriction, and for the missing sign the exceptional changed centre cells cost $o(n^4)$ since each has at most $n^2$ label pairs.

The small score also persists on every block retaining positive mass. Use the vanishing integrated errors $W=W_0$ on the full selected list, which follow from the baseline and small score. Restrict probes and triangles to the block. Changing a shadow in these sign evaluations costs $o(n^4)$ tests because each changed coordinate has at most $n^2$ lifts. Apply the baseline count on the new half host to conclude vanishing mean positive score. This argument avoids assuming any invariance of $Q$ after changing the probe normalization.

At least one block thus retains $(\rho-o(1))M_0/q^2$ selected triangles, against its own total of $(1+o(1))M_0/q^3$. This proves (2). The bound concerns the fraction of occurrences. No assertion that the spectral comparison remains saturated on the smaller block is required.
## 6. In fact only one block survives

We strengthen (2) to
$$
                \boxed{\quad q^3\rho\le\rho_\sigma\le1.\quad}      \tag{9}
$$
In (3) the upper bound at reduced denominator $q_0$ is therefore $\rho_\sigma/q_0^3$. For the occupied sign $\rho_+\le1/2$ by [centre split §4](../centre-split.md) with all edges marked.

Indeed (6) at the identity translation gives symmetry, and at every translation it gives invariance under simultaneous translation. Write the limiting table as
$$
                 C_g(x,z)\simeq a_*(\gamma(x)+\zeta(z))
$$
where $\simeq$ for arrays denotes agreement off $o(n^2)$ entries. The translation stabilizer of the binary function $a_*$ is trivial by distinct columns.

Choose a triple of types $(u_0,v_0,w_0)$ with $u_0+v_0+w_0=0$ on whose block a positive mass of selected triangles lies. For these triangles $\nu(s)=v_0,\ \zeta(c)=w_0$. By the column comparison in §2,
$$
     C_f(p,s)\approx a_*(\gamma(p)+\nu(s)+u_0)
$$
in mean Hamming distance on these columns. The error replacing $C_g$ by its type table has bounded load since a symbol has at most $n^2$ lifts. The comparison for $C_h$ follows by transposing the host, using $C_g(a,z)$ instead of $C_g(p,c)$ and $\gamma(a)=u_0$. The working ranks and projections can be kept under transpose. In particular both displayed candidate arrays below are correct on a positive proportion of label columns in mean distance:
$$
 \begin{split}
 C_f(p,s)&\simeq a_*(\gamma(p)+\nu(s)+u_0),\\
 C_h(s,z)&\simeq a_*(\nu(s)+\zeta(z)+w_0).                        \tag{10}
 \end{split}
$$

To justify the global assertions in (10), take the mismatch indicator on each side. It is angularly invariant in full mean. For $C_f,C_h$ this follows from the projected flip and squared approximation by the head times its sign. For the proposed tables it follows from (8) on the two edges of the angle. For example, at a common symbol the two crossed sums of row and label types agree. Thus its column means at the labels are constant up to vanishing absolute mean error by the marked flip calculation of [two-way switch §8](two-way-switch.md). Each label has at most $n^2$ lifts to the chosen positive list, so the common mean tends to zero. This proves (10).

Apply both column comparisons again to the full selected list. The translate by $\nu(s)+u_0$ agrees with that by $\zeta(c)$, and the translate by $\nu(s)+w_0$ agrees with that by $\gamma(a)$, outside negligible mass. Distinct translates have strictly positive distance in the fixed table. But (8) and §5 give $\zeta(c)=\gamma(a)+\nu(s)$. Hence $\gamma(a)=u_0,\ \zeta(c)=w_0,\ \nu(s)=v_0$. All but negligible mass is in that one block. The restriction proof of §5 gives (9).

In particular any positive original fraction greater than $1/8$ excludes interior saturation, and for the occupied sign the cutoff is $1/16$. These are upper bounds for the mass of simultaneous small score and small spectral excess, with either event separately unrestricted.

## 7. A zero block forces both centre counts to vanish

Write $R_0=1+N/n^2$ and $M=n^{-3}\sum_\omega m_{\rm full}(\omega)^2$, both in the original host. Set $J_\tau=\lceil A r\max(m,n/m)\rceil$ with the surviving multiplicity in (1). Under (1),
$$
      \boxed{\quad J_\tau=o_{\Pr}\big(\min(R_0,M)\big)
                   \quad\text{on }\mathcal S .\quad}              \tag{11}
$$
In particular for *every* interior $w$ the left side of (3) is zero if either $R_0=O(A r\sqrt n)$ or $M=O(A r\sqrt n)$. The second condition can be replaced by tightness of $m_{\rm full}/(A r\sqrt n)$ on the original occurrence law. There is no reciprocal tightness requirement in this exclusion.

Here is the proof. After removing $o(n^3)$ occurrences in (1) we may assume $B_g(J_\tau)\le w+o(1)$ uniformly. Put $J_*=\max_{\mathcal S}J_\tau$. We have $J_*<n$ eventually and can take the separated working ranks in §2 with
$$
      k\le\lceil A^{1/3}r\rceil,\qquad
      k\max(U,n/T)\le l\le J_*,\qquad B_g(l)=w+o(1),
$$
where $U,T$ are the surviving extremes on this trimmed list. The upper endpoint for §2's outer rank may be taken to be $J_*$ since the ratio of available ranks diverges. Then $B_g(J_*)-B_g(l)=o(1)$ and
$$
           J_* \lambda_{J_*+1}(g)^2
            \le l\lambda_{l+1}(g)^2+B_g(J_*)-B_g(l)=o(1).
$$
The rank-$J_*$ head times its sign still agrees with $C_g$ in squared mean.

For a type block $X_u,Y_v,Z_{u+v}$ the three table values for $g,f,h$ are respectively
$$
       a_*(v),\qquad a_*(u+v+u_0),\qquad a_*(u+w_0).              \tag{12}
$$
Choose $v$ with first value zero and $u$ with second value one. This is possible since the table is nonconstant. The induced half host of §5, in its own normalization, has
$$
               B_{g'}(J_*)=o(1),\qquad B_{f'}(k)=1-o(1).
$$
Indeed the restricted outer head has vanishing normalized squared norm, and its restricted tail contributes at most $(n/n')^2 J_*\lambda_{J_*+1}(g)^2$. The adjacent sign is approximated by its restricted rank-$k$ head. All shadow changes and padding cost $o(1)$ in normalized Frobenius norm. In particular $J_*=o(n')$ since $g'$ is a sign matrix. Here $k\sqrt{n'}=O(J_*)$.

Apply [head upgrade §§1–3](head-upgrade.md) with $L=J_*$. This child has $K_3^Y=o(1)$, $R'_0/J_*\to\infty$ and $m'/J_*\to\infty$ in its full occurrence law. The ratio $n/n'$ stays bounded, $N'\le N$, and all but $o(n^3)$ of its triangles have the original holes and $m_{\rm full}\ge m'$. They supply a fixed positive fraction of the original law. Hence $R_0/J_*,M/J_*\to\infty$ and original $m_{\rm full}/J_*$ cannot be tight. For (11) a contrary positive mass remains after trimming on the contrary subsequence. The assertions about (3) follow by diagonal extraction.

One more restriction uses [square synchronization (1)](../square-synchronization.md). If there is a $v\ne v_0$ with $a_*(v)=0$, choose $u$ so the last two values of (12) are $1,0$. This is possible since the shift $v+v_0$ is nonzero and the two translates have equal weight and are distinct. As above, now $B_{h'}(k)=o(1)$ by separation of $k$ on both adjacent sides. If $k J_*$ were bounded below by a positive constant times $n$ on a subsequence, $B_{g'}(n'/k)=o(1)$ there. The second line of square synchronization (1) on the full child contradicts $K_3^Y=o(1)$. Thus in this case
$$
                 kJ_*=o(n),\qquad A r^2=o(\sqrt n).              \tag{13}
$$
The exceptional table for this inference has a single zero at $v_0$, hence $w=1-1/q$. We have not excluded arbitrary subcubic sequences realizing the necessary conditions.


[DATA] [Finite checks](check_single_sign_factors.py) include 16 mixed-mask assignments, 755,744 translation tests, 11,912 instances of uniqueness in §6 and 47,368 checks of the zero-block alternatives in §7. These enumerate the reduced masks in [single sign factors](single-sign-factors.md) and do not test realization by half hosts.
