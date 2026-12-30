# Colours of the two new cells after selecting a prism

[PROOF, provisional hand proof] The finite estimate is for arbitrary partial Latin tables. The last application uses the conditional half-regime input from [prism loads](prism-loads.md). The randomness can be on individual cells. A fourth trace controls the choices of old incidences made **after** the colours are exposed. Compare the independent-block walk method in [block moments §1](../block-moments.md). Entries of the matrices below can share a colour variable, so independence of blocks would not apply directly.

## 1. Completions as a family of matrices

Use the full list at three holes in a partial Latin table $E$ on three parts of size $n$. An incidence at $\omega=(a,b,c)$ has cells
$$
             (a,j,t),\quad (i,b,t),\quad(i,j,c).
$$
Use $m_0(\omega)$ for the full multiplicity. We have $\sum m_0\le n^3$ since $i,j,t$ specify the cells, and $m_0\le n$ by injectivity of each internal coordinate at a tip.

An ordered pair of distinct incidences at one tip is a record. Its six cells cover nine vertices. Consider all extensions to eight host cells on **exactly eleven** vertices in which every cell belongs to a loose triangle. There is a bounded list of rules for the two new cells.

* The first must be allowed to use one of the six ordered internal crosses, for example $ij'$, completed by a point $z$ outside the nine old vertices. Every unused old pair is a cross or one of the three holes. For $ij'$ the already used pairs $it,j't',ic$ exclude all three old symbols. Thus no new edge is entirely old. At least one of the two new edges uses just one new vertex, since otherwise they share both new vertices. Choose such an edge first. It forms a loose triangle with the two old cells through the opposite outer pivot, so the first seven cells already have the required coverage and exact span.
* The other edge either uses another one of the six crosses, or uses $z$ and a specified old point in one of the other two parts, with a second fresh point. There are at most six choices in the latter case. Each choice determines the edge by linearity.

Hence there are at most 72 rules. For a fixed rule and tip, put a one on each ordered pair where the rule gives a valid extension, and a zero elsewhere. These matrices use the **full list**, before any colours or deletions. The following two observations hold also if one chooses just one valid rule per extendible record before colouring.

1. For a fixed rule and either new role, a specified cell appears at most once in any row or any column of the matrix. For a cross, fixing one incidence leaves an injectively varying other endpoint. The fresh point of that cross is itself injective by linearity. In the remaining kind of second role the cell contains this fresh point.
2. Across all tips, a specified cell appears at most $n^2$ times per rule in a given new role. For $ij'$ fixed, choose $a,b$, giving $t$ at $i,b$ and $t'$ at $a,j'$, then $j$ at $a,t$ and $i'$ at $b,t'$, and finally $c$. For the other kind of second role, the specified cell gives $z$ and a specified one of $a,b,i,i',j,j'$. There are at most $n$ choices for the first cross at $z$. If $a$ or $b$ is known, choose the other. If $i'$ is known, find $c$ at $i',j'$ and then $j$ at $i,c$. Now $t$ determines $a,b$. If $j$ is known proceed in the same way using $c$ at $i,j$. The old points $i,j'$ of the first edge cannot be used with $z$ in a distinct edge. These arguments also apply after permuting the parts.

Each final set has bounded description multiplicity, since one can choose the six old cells and assign all their roles in boundedly many ways. In particular any lower bound for $A_8$ gives the same order of lower bound on descriptions. A fixed seven-set arising as the prefix admits only boundedly many descriptions of the entire extension, by assigning the old roles and then the second rule.

## 2. A finite discrepancy inequality

Assign to each cell a colour in a fixed finite palette. Consider a prescribed ordered pair of colours for the two new roles. More generally, let each cell $e$ have prescribed probabilities $p_e(k)$ of colour $k$. At a valid entry of a matrix from §1, if the two new cells are $e_1,e_2$, put
$$
   Z_{\alpha\beta}=1_{\{\chi(e_1)=k,\ \chi(e_2)=l\}}
                         -p_{e_1}(k)p_{e_2}(l)
$$
and zero at all invalid entries. Here $\alpha,\beta$ are the incidences at that tip. Define
$$
   \mathcal D_{kl}=\sum_{\omega,\ {\rm rules}}
                     \operatorname{tr}((ZZ^\top)^2).
$$
This is a nonnegative, computable quantity for any prescribed colouring and probabilities.

For **any** retained incidence sublist write $m$ for its actual multiplicities, $T=\sum m$, $J=\sum m^{3/2}$. Over all descriptions whose first and second incidences both survive, the count $C_{kl}$ with new colours $k,l$ satisfies
$$
 \boxed{\quad
   \left| C_{kl}-\sum_{\rm surviving\ descriptions}p_{e_1}(k)p_{e_2}(l)\right|
                 \le 72^{3/4} T^{1/4}J^{1/2}\mathcal D_{kl}^{1/4}.
        \quad}                                                     \tag{1}
$$
In each matrix test the indicator of the retained incidences on both sides. The cost is at most $m\|Z\|_{\rm op}\le m\operatorname{tr}((ZZ^\top)^2)^{1/4}$. Apply Hölder, then $\sum m^{4/3}\le T^{1/3}J^{2/3}$. Thus the displayed comparison is deterministic and simultaneous over all sublists. In particular it involves no conditional claim about colours given a chosen list.

## 3. Eight-wise independence is sufficient

Suppose any at most eight distinct cell colours are independent with the stated marginals. At a given tip and rule put $s=m_0(\omega)$. Then
$$
       \mathbb E\operatorname{tr}((ZZ^\top)^2)\le24s^3,\qquad
       \mathbb E\mathcal D_{kl}\le 1728 n^5.                       \tag{2}
$$
To see this, expand the trace as the sum over ordered $2\times2$ rectangles with repetitions. Each corner involves two distinct cells. When all eight cells are distinct the product has zero expectation. For any two of the four corner positions and one of the two roles in each, coincidence costs at most $s^3$ choices. Indeed fix three indices, leaving a row or column used by just the second corner of the comparison free. The first cell is fixed and by §1 there is at most one choice of the free index. This also handles actual equal row or column values since the positions of the indices in the sum are separate. There are $6\cdot4$ comparisons and products have magnitude at most one. Sum using $\sum m_0^3\le n^5$.

For example with probability $1-o(1)$ all pairs of colours satisfy $\mathcal D_{kl}\le n^{41/8}$, by Markov. For each fixed $\gamma>0$ the right side of (1) is then $o(J^2/T)$ uniformly on all lists with
$$
                             J\ge\gamma n^{27/8}.                  \tag{3}
$$
Indeed the ratio is $O_\gamma(n^{-1/32})$ by $T\le n^3$. More generally the deterministic test is $\mathcal D_{kl}T^5=o(J^6)$. Only the moment estimate uses independence. In particular an arbitrary initial colouring may be subjected to random changes, with the new marginal probabilities depending on the initial colours.

## 4. A conditional result robust to selecting the old cells

Take a half-regime sequence with output $Y$ satisfying
$$
     K_+^Y=o(1),\qquad d=D_4(g)=O(n^{-3/4}),\qquad
                         N=o(n^{23/8}).                            \tag{4}
$$
All three hypotheses are on the ambient host. Use a fixed finite palette, eight-wise independence and a constant $\pi>0$ with $p_e(k)\ge\pi$ for every cell and colour. With probability tending to one the following holds simultaneously for every fixed choice of lower density $\delta>0$ in the sense that the high-probability event of §3 does not depend on $\delta$. For each colour $j$ and **every** $D\subseteq\chi^{-1}(j)$ with $|D|\ge\delta n^2$, at least
$$
                           \Omega_{\delta,\pi}(n^3/d)
$$
exact covered eight-sets have the six prism cells in $D$ and the two new cells of any prescribed colours $k,l$ in a valid order. Take $k=l=j$ to get monochromatic eight-sets and, by the prefix in §1, monochromatic seven-sets in the same number scale. The statement permits arbitrary selection of $D$ after colouring. The two added cells of colour $j$ need not be in $D$.

Indeed [prism loads §5](prism-loads.md) on the list of all triangles in $D$ at original holes gives $J\gg_\delta n^3/\sqrt d$, hence (3), and gives $\Omega_\delta(J^2/T)$ host eight-sets. The constants can also depend on the bound in (4). Every description has product probability at least $\pi^2$. Apply (1)–(3) to that same sublist. Bounded description multiplicity gives the conclusion. Each colour class itself has positive density with probability tending to one, by pairwise independence and the variance bound. An example is to start with any fixed colouring and independently resample each cell with a fixed positive probability from the uniform palette, leaving all other cells unchanged.

The same conclusion holds for any selected triangle list satisfying [prism loads (11)](prism-loads.md) with a fixed positive lower bound and all its cells of the prescribed old colour. Moreover one can forbid $o(n/d)$ arbitrary cells as **new** cells throughout by §1(2), losing only $o(n^3/d)$ descriptions. This allows perturbations of the colouring on $o(n/d)$ cells as well. In detail, for a dense old-colour set after those changes, remove changed cells from the old set, apply the result at half the density, and forbid the changed cells as new cells.

This does not prove a statement for arbitrary unperturbed colourings or the general BES problem. The original host assumptions remain conditional. In a random colouring the uniformity over dense old-cell sets uses (1). Concentration of the count on a single preselected list would not give that uniformity.

## 5. Changes on an arbitrary fixed multiple of the previous scale

The monochromatic conclusion of §4 survives **any** $O(n/d)$ cell changes after the colouring. The constant in the count may depend on the bound for the number changed. We give a slightly more general statement because the two hosts in the proof play different roles.

Keep the full host hypotheses (4) and fix an old colour $j_0$. Let $B$ be an arbitrary set of at most $K n/d$ forbidden cells, with $K$ fixed. Consider a sublist of original incidences whose cells are all of colour $j_0$ outside $B$, and assume
$$
      T\gg n^3,\qquad J\gg n^3/\sqrt d .
$$
On the same event as in §3, there are $\Omega(W_*)$ monochromatic covered extensions of both sizes avoiding $B$, where $L=(J/T)^2$ and $W_*=TL$. This assertion is uniform for fixed lower constants. The forbidden set need not be chosen in advance. In §4 take any dense old-colour set after the changes, discard changed cells from it and forbid those cells. This loses $o(n^2)$ old cells provided $nd\to\infty$. Under (4) this follows, for example, from [octahedron diamonds (1)](octahedron-diamonds.md), [prism overlap (2)](../prism-overlap.md) and [prism loads (12)](prism-loads.md) on the full list, which give $n^3/d\ll W_{\rm full}=o(n^4)$. Alternatively one may simply impose that the old set outside the changes still has the prescribed positive density.

**Proof.** Write $E'=E\setminus B$ and $H$ for the colour-$j_0$ subhost of $E'$. The discrepancy matrices always refer to the unaltered $E$ and the original colouring. If $L/n$ stays bounded below on a subsequence, apply [prism containers §7.1](prism-containers.md) inside $H$ directly since $W\ge W_*\gg n^4$. On a contrary subsequence assume $L=o(n)$. For the proof name the spectrally controlled plane $XY$ as in prism loads §§1–3, permuting $Y,Z$ from (4). The total negative angles of $E'$ at these two parts are
$$
        O(n^2+N+n^3d^{1/4}+n|B|)=o(J/\sqrt n).                   \tag{5}
$$
Indeed use [shadow transfer (3)](shadow-transfer.md) in $E$. Each lost shadow pair creates at most $2n$ new ordered negative angles at the opposite part by choosing the pivot and the order. The new term satisfies $n|B|=O(n^2 L)=o(n^{5/2}\sqrt L)$, and $J=T\sqrt L$.

Use the ordered $XY$ test $ij'$ at a record and denote the hit by $e=(i,j',z)$. Call a record exceptional if the hit is in $E'$, both other planes are inactive there and $az$ is missing there. No condition on $bz$ is needed. The two negative angles
$$
            (a,j,t),\ (a,j',u),\ e
$$
at $a,j'$ are enough for the **second-arm** estimate in [prism loads (1)](prism-loads.md). Indeed $ju,j't$ are missing by inactivity of $YZ$, and $iu$ is missing by inactivity of $XZ$. The other missing pair at the second angle is precisely $az$. Apply that estimate to these records in $E'$ with $w=\min(1,\sqrt{L/m})$ at nonempty tips. The total weighted cost is at most $\sqrt{nL}$ times half the bound in (5), which is $o(W_*)$.

Select $\lfloor\sqrt w\,m\rfloor$ occurrences at each tip minimizing the number of these exceptional records. The hypergeometric comparison and [prism loads (6)](prism-loads.md), valid also at $\theta=1$, give squared sum at least $(3/4-o(1))W_*$ and at most $W_*$, with $o(W_*)$ exceptional records. Suppose there are only $o(W_*)$ monochromatic eight-sets avoiding $B$. In **$H$** there are only $o(W_*)$ records with two active planes.

Use [prism localization §§3–4](prism-localization.md) in $H$ with the symmetric relation comprising all shadow pairs of the forbidden cells on all three planes. Its size is at most $6|B|=O(nL)$, which is within the allowed order since the selected squared sum divided by $n^3$ is $\Omega(L)$. Assign types as there with tolerance tending slowly to zero. Retain a largest type at each tip. The new squared sum $V$ is still $\Omega(W_*)$ by the factor $1/9$. Except for $o(W_*)$ records **none** of the six crosses is a pair of a forbidden cell. Indeed a relation hit would have to connect the two assigned coordinates, and they belong to the same part whereas the relation has only between-part edges. The choices use the coloured host solely for the type assignment.

For this final sublist apply (1) to any fixed subset of rules. The same proof gives the displayed upper bound with the full $\mathcal D_{j_0j_0}$. Its first moment is at most $n^3$ and its three-halves moment at most $\sqrt{n^3 V}$. Thus the discrepancy is
$$
      O(n^{3/2} V^{1/4} n^{41/32})=o(V),
                \qquad V\gg n^3/d\gg n^{15/4}.                   \tag{6}
$$
In the full **$E$**, only $o(V)$ records on this sublist have two active planes. Otherwise use all rules consisting of two crosses in different planes. By (6) at least a constant fraction of their descriptions have both new cells of the old colour. Both avoid $B$ except on the $o(V)$ relation exceptions. This contradicts the monochromatic failure by bounded description multiplicity.

The full $XY$ sign in $E$ satisfies the hypothesis of [prism spectral §§1–3](prism-spectral.md) at the scale $V/n^3\gg1/d$, by $d=O(n^{-3/4})$. Apply its same-type count to this final list, now using the just proved two-plane scarcity in $E$. The new type assignment need not agree with the earlier one. There are $\Omega(V)$ ordered hits $ij'$ in $E$. Except for $o(V)$ of them the hit avoids $B$, both other planes are inactive in $E$, and the exceptional test of the second paragraph fails to occur. Therefore $az$ is occupied in $E'$ for these hits.

Apply (6) to the **fixed** rule using $ij'$ and then $az$ in $E$. All but $o(V)$ of the descriptions of this rule avoid $B$ in both roles, by the preceding paragraph. Thus $\Omega(V)$ give a monochromatic eight-set avoiding $B$, a contradiction. Taking the prefixes gives the seven-set assertion. No concentration estimate was applied to a matrix with entries individually masked by the adversarial set $B$.

## 6. Finite tests

[DATA] [Checker](check_prism_colours.py) passed 182 boards, 80,818 descriptions including 33,510 secondary roles, 80,662 global cell-load checks, 134 direct comparisons with enumeration of all admissible two-cell enlargements and 18,324 fourth-trace tests. It checked the vanishing fair-colour expectation by inclusion-exclusion on 71,344 rectangles with eight distinct variables, and 937 restricted probe Gram blocks for [prism loads (13)](prism-loads.md). The one-sided charge in §5 passed on 69 exceptions including 35 with the opposite secondary available. A separate order-four model was needed to exercise a second role through an internal old point, giving 12 descriptions in all permutations. These tests are finite and do not verify the asymptotic applications.

## 7. A common interval in each colour

[JOINT CONDITIONAL CONSEQUENCE] Under (4) and the colouring hypotheses of §4, fix $\epsilon>0$ and $K>0$. With probability tending to one, simultaneously for every colour and every deletion of at most $K n/d$ cells, the remaining class has the following numbers $A_e$ of covered sets of $e$ cells on **exactly** $e+3$ vertices.
$$
 \begin{split}
      A_e &\gg_e n^3 d^{\,1-\lfloor e/3\rfloor}
                         &&\text{for each fixed } e\ge6,\\
      A_e &\ge n^3\left(\frac{c}{d\log n}\right)^{\lfloor e/3\rfloor-1}
                         &&\text{uniformly for }6\le e\le(3-\epsilon)n .
 \end{split}                                                       \tag{7}
$$
Constants may depend on the fixed parameters. A covered set has every cell in a loose triangle of the set. It need not be connected. In particular any prescribed sequence of sizes in the displayed interval of total size at most $K n/d$ can be realized by edge-disjoint sets in the same colour, choosing them greedily. The conclusions survive an additional $O(n/d)$ changes of colours by including the changed cells in the forbidden set and increasing the fixed constant. This is a result under explicit host and colouring assumptions, with no conclusion here at four or five cells.

**Proof.** By §5, $n/d=o(n^2)$. Before the deletions every colour has at least $\eta n^2$ cells with probability tending to one for some fixed $\eta>0$. Use the unaltered cells of this colour outside the forbidden set as $D$. This still has at least $\eta n^2/2$ cells. For the list of all triangles in $D$ at original holes, [prism loads §5](prism-loads.md) gives $M=n^{-3}\sum m^2\gg 1/d$ uniformly. Now [mixed incidence §1](mixed-incidence.md) inside $D$ gives the first line at six and all fixed sizes at least nine. Section 5 above gives the two missing sizes, using as old triangles precisely those in $D$. For the second line through $\eta n/4$, use [covered prisms (1)](covered-prisms.md) at six and all sizes at least nine, since deleting at most $e+3$ vertices costs at most $(e+3)n$ cells. Here $M\le n$, so its logarithmic loss is at most $\lceil\log n\rceil$. Use §5 again at seven and eight.

For the remaining sizes use [star growth (2)](star-growth.md) on the monochromatic triangle list in $D$. In the original host, all but $o(n)$ vertices in each part are outer points of at least $n^2/16$ triangles on original holes, by [star growth §5](star-growth.md) and [triangle padding §6](triangle-padding.md). For any such vertex its monochromatic outer count before deletions has expectation at least $\pi^3 n^2/16$ and variance $O(n^3)$. Indeed two triangles with disjoint cell sets use at most six independent colours. Each cell belongs to at most $3n$ triangles, and the total number at the vertex in the indicated outer role is at most $n^2$. Chebyshev and Markov therefore give at least $\pi^3 n^2/32$ such triangles at all but $o(n)$ vertices with probability tending to one, simultaneously over the fixed palette. Any allowed deletion destroys $o(n^3)$ triangles in total. Thus all but $o(n)$ vertices still have at least $\pi^3 n^2/64$ of them, uniformly in the deletion. Apply star growth at $\alpha=\eta/4$ and outer support at least $(3-\epsilon/2)n$ for the nonempty large range. Its bound $(c' n/\log^2 n)^e$ implies the second line of (7) there since $1/d\le n$. All uses of growth operate inside the surviving colour.
