# Recovering pencil counts at the individual block

[PROOF, provisional hand deduction] This follows [partial faces](partial-faces.md). The main input is [full angle §§2–3](full-angle.md). All the local statements §2–§4 concern one colour at a time. They also apply to a partial host with no other colours supplied.

## 1. Which integer cases remain in that test

At $t=4,5$ with $\ell\ge t-2$ the integer values of
$$
     q_*=\binom{\ell+t}t\frac{t\ell+1}{(\ell+1)^2}
$$
occur at $(t,\ell,q_*)=(4,2,15),(5,3,56),(5,5,182)$. Indeed $s=\ell+1$ must divide $(t-1)!(t-1)$ by reducing $(\ell+2)\cdots(\ell+t)(t\ell+1)$ modulo $s$. Check these divisors directly.

The four-face implication by itself cannot give the propagation lemma at either of these strengths. Mark a subset of the ground set red and colour a $t$-set by whether it has at least three red points. Only a boundary with exactly three red points can be mixed. It has colour multiplicities $2,3$ or $3,3$ respectively. Both classes can have positive density. This shadow example lacks the required regularity of extension counts and supplies no design or witness obstruction.

## 2. Two measurements and one exact identity

Let $t\ge4$, $r=t+\ell$ with $\ell\ge t-2$, $s=\ell+1$. Work in any partial $S(t,r,n)$ in one colour. Write $F$ for the active $t$-sets. Treat an entire angle component as good if it is a tight full simplex or a tight full pencil with transversal on $t+1$ blocks. All other angles are bad. For a block $E$ and $T\in\binom E{t-1}$, let $d_T$ be the block degree and $b_{E,T}$ the number of bad angles at $E$ intersecting in $T$. Then $\sum b_{E,T}=2B$ with $B$ unordered bad angles.

Use the graph on $\binom E{t-1}$ joining $T,T'$ when $K=T\cap T'$ has size $t-2$. Each edge $g$ also specifies $Q=T\cup T'$ and conversely $K\subset Q\subset E$ specifies the edge for these sizes. Define two integers from face information.

* $c_Q$ counts $z\notin E$ for which every face of $Qz$ is active.
* $e_g$ counts $z\notin E$ for which **exactly** the three faces $Q,Tz,T'z$ are active in $Qz$.

In the second test, no other colours are consulted. The owner of $Q$ is determined by $Q$, so the exclusion of internal extensions is unambiguous. Define
$$
    \widehat m_T=\frac{d_T-1-\sum_{Q\supset T,\ Q\subset E} c_Q
                               -\sum_{g\ni T}e_g/(t-1)}{t-2}.        \tag{1}
$$
Here and below inclusions preserve the specified sizes. Let $m_T$ count the good pencils in which $E$ is a pencil member and the common $(t-1)$-set of the pencil members is $T$. Then
$$
       |\widehat m_T-m_T|\le\frac{s^2-1}{t-2}b_{E,T}.                 \tag{2}
$$
Thus the face measurements recover the count exactly at every incidence with no bad angle, regardless of errors elsewhere in the block.

To prove this fix another block $D$ through $T$. Possible boundaries in (1) are $Txy$ with $x\in E\setminus T$ and $y\in D\setminus T$. Conversely every term counted at $T$ uses the unique such $D$ owning $Ty$. Each cell contributes at most one. A full boundary costs one, a boundary with just three active faces costs $1/(t-1)$, all others cost zero. At three or more faces every other owner is in this angle component by the common omitted point, and the repeated points of three owners recover $Txy$.

* On a good simplex there is one full cell and no other positive cell.
* On an angle between two pencil members, $T$ is the pencil core including its centre. Only the two hits on the transversal give a positive cell, of cost $1/(t-1)$. Any third pencil member would have just $T$ repeated with these two.
* On an angle between the transversal and a member there are $t-1$ positive cells, one for each other hit, each of cost $1/(t-1)$. The centre lies on the member side and the $t-1$ hits are distinct on the transversal side.

Hence the deficit from one is zero except for two members, where it is $(t-2)/(t-1)$. At $E,T$ a pencil counted by $m_T$ gives $t-1$ such partners. A bad partner has cost between zero and $s^2$. This proves (2).

## 3. Coupling through the same actual block

Write $w_g=e_g/(t-1)$ and $W_E=\sum_g w_g$. Each good pencil containing $E$ determines either a directed edge or a clique in the graph of §2.

* If $E$ is a member with core $T=Kp$ and hit $x$, direct one unit from $T$ to $Kx$. Its $t-1$ other hits yield the $t-1$ marks on this edge.
* If $E$ is the transversal, let $K$ be the common $(t-2)$-set and $Z\subset E\setminus K$ the $t$ hits. Write $J(K,Z)=\{Kx:x\in Z\}$. Every edge in this clique gets $1/(t-1)$ from the common centre, giving $t/2$ in total.

There is no other good source. In fact a mark in $e_g$ has its three pair angles all in the same component. Distinct listed contributions cannot use the same mark by unique ownership. If $l_E$ counts good pencils with transversal $E$, we have
$$
       W_E=\sum_T m_T+\frac t2 l_E+R_E,\qquad
       0\le R_E\le\frac{s^2}{2(t-1)}\sum_T b_{E,T}.                   \tag{3}
$$
Each remaining mark uses two bad partners at $E$, one through each endpoint of $g$. Equation (3) and (2) also recover the transversal count up to a total error bounded by a constant times $\sum_T b_{E,T}$. Summing over blocks, $\sum_{E,T}m_T=t\sum_E l_E$ exactly. In particular with $B=o(n^{t+1})$ the recovered total outgoing count is $\frac23\sum_E W_E+o(n^{t+1})$.

Here is a test allowing an arbitrary independent choice of weights in every actual block. For $0\le f_g\le1$ let $f_T^-,f_T^+$ be the minimum and maximum over edges incident to $T$, and $f_*^-,f_*^+$ the minimum and maximum of the average of $f$ on the edges of a permitted $J(K,Z)$. Put $M_E=\sum_T\widehat m_T$. Then
$$
 \sum_T\widehat m_T f_T^-+(W_E-M_E) f_*^- -L_E
 \ \le\ \sum_g w_g f_g\ \le\
 \sum_T\widehat m_T f_T^++(W_E-M_E) f_*^+ +L_E,                       \tag{4}
$$
where
$$
      L_E=\left(\frac{s^2-1}{t-2}+\frac{s^2}{2(t-1)}\right)
                                \sum_T b_{E,T}.
$$
Indeed use the two sources, each with its own weight range. Substituting $\widehat m_T$ costs at most its absolute error times $|f_T^\pm-f_*^\pm|\le1$. The remaining mass costs at most $R_E$. Nonnegativity of the true variables is a separate restriction. For instance, for any set of vertices $I$ in this graph, the actual total outgoing demand $\sum_{T\in I}m_T$ cannot exceed the sum of $w_g$ on edges meeting $I$.

## 4. A minimum over the whole transversal

At $\ell=t-2$, the hits exhaust $E\setminus K$. Thus each $K$ gives just one possible clique $J_K$. Every transversal occurrence with this $K$ contributes to **every** $e_g$ in it. Consequently
$$
       \sum_E\sum_{|K|=t-2,\ K\subset E}\min_{g\subset J_K} e_g
       \ \ge\ \frac{2}{3t}\sum_E W_E-
                    \frac{s^2}{3t(t-1)}\sum_{E,T}b_{E,T}.             \tag{5}
$$
Indeed the left side is at least $\sum_E l_E$ and (3) gives the result. In terms of the sums of the corresponding clique **means**, the main coefficient is $1/3$. For $\ell>t-2$ one needs the actual choice of $Z$ as in (4).

If a near-complete sequence ($\eta=o(1)$) at one of the three integer endpoints has $o(n^{t+1})$ monochromatic witnesses at $k=t+2$, then (3) and (6) of partial faces with the full list of both types give $B=o(n^{t+1})$ in total across colours. These two counting inequalities need no rank restriction on the face test. On the other hand (5) there with the simplex-only list gives a positive density of nonsimplex angles. Thus the pencils have order $n^{t+1}$ in total, so $\sum_E W_E=\Omega(n^{t+1})$ by (3). Equations (1)–(5) are nonvacuous necessary conditions in the indicated ranges. No contradiction with the full set of conditions has been proved here.

## 5. A consistent fractional profile and a forced triangle excess

The local identities alone allow a constant fractional solution. Normalize the leading value of $d_T-1$ to one. Let $P=\binom r{t-1}$, $\sigma+\pi=1$, $\sigma,\pi>0$. At each block take
$$
     c_Q=\sigma/s,\quad e_g=3\pi/[s(t+1)],\quad
     m_T=\pi/(t+1),\quad l_E=P\pi/[t(t+1)] .                           \tag{6}
$$
In (1) there are $s$ faces and $(t-1)s$ incident edges. Substitution gives $\widehat m_T=m_T$. Send each demand uniformly along the incident directions and split the transverse mass uniformly over all $(K,Z)$. The respective contributions to $w_g$ are $2\pi/[s(t-1)(t+1)]$ and $\pi/[s(t-1)(t+1)]$, the latter by transitivity and total weight. This realizes (3) and (4) with zero residual. The test in (5) holds too in its range. Thus the abstract incidence equations permit perfect uniformity. This is only a real-valued local assignment.

There is a different global restriction on the actual links. Consider any hypothetical sequence at a residual endpoint as at the end of §4. Write $q=q_*$ and $d=1/q$. Pass to a subsequence so that the fraction of good angle components that are simplices tends to $\sigma$ and set $\pi=1-\sigma$. Both numbers must be positive. The pencil assertion is §4. The simplex assertion follows by taking a fixed Ramsey order for a monochromatic $(t+1)$-set in the $t$-shadow and double counting, losing $o(1)$ to holes. Internal boundaries have fraction $O(1/n)$, and each bad angle can affect only $s^2$ boundaries. A full monochromatic boundary on good angles gives a simplex component and determines it uniquely.

For a uniform anchor $K$ of size $t-2$, let $G_{K,i}$ be the link graph of active faces in colour $i$, with full ground set outside $K$. Write $\tau(G)$ for the probability of a triangle on three uniform vertices sampled with replacement. Then
$$
      \mathbb E_K\sum_{i=1}^q \tau(G_{K,i})
        =\frac{d}{s^2}\left(\sigma+\frac{3\pi}{t+1}\right)+o(1).      \tag{7}
$$
Indeed, with $V=\binom n{t+1}$, the number of good components over all colours is $(d/s^2+o(1))V$ by the adjacent-face identity and saturation in partial faces. A triangle on three distinct vertices specifies a boundary and a triple of equal-coloured faces. A simplex contributes $\binom{t+1}3$ choices and a pencil contributes $\binom t2$, one for each pair of members with the transversal. No triple can be charged twice even if a boundary has two different repeated colours. Divide by $V\binom{t+1}3$ and allow the same internal and bad errors plus repeated vertices. This proves (7).

Relative to the constant-link prediction $qd^3=d^2$ the limiting ratio is
$$
       \frac q{s^2}\left(\sigma+\frac{3\pi}{t+1}\right).
$$
It is strictly larger than $1,7/4,91/36$ respectively at $(4,2,15),(5,3,56),(5,5,182)$, using $\sigma>0$. In particular a positive fraction of anchors have some colour at positive normalized cut distance from the constant $d$. Indeed telescoping the three edge factors bounds the absolute triangle difference by three times the rectangle cut norm, by conditioning on the opposite vertex and using layer cake. This implication also excludes convergence in the mean over anchors. Positive cut discrepancy by itself is compatible with regular degrees. The fractional profile (6) makes no assertion of cut convergence.

[DATA] [check_pencil_counts.py](check_pencil_counts.py) uses 32 rooted systems with examples sharing a root and examples with a deleted block, including both roles of a pencil and a simultaneous simplex. It directly builds the face set, verifies that prescribed intact components are complete in the actual angle graph, and tests 256,660 boundary incidences, 4,416 recovered counts, 640 weighted inequalities and 300 exact rational profiles. Fixed seed 1525. These finite checks give no existence assertion about a dense family.
