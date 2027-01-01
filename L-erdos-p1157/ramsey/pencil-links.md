# An obstruction to constant codegrees in the fifteen-colour case

[PROOF, provisional, high priority independent review] Uses the component facts in [pencil counts](pencil-counts.md). The limit steps below only need the elementary common-partition cut compactness in [link support §3](link-support.md). Sections 2–3 apply to a wider class of graphs. All probabilities in a graph use the full vertex denominator, except for explicitly specified conditional draws.

## 1. Statement

Consider partial $S(4,6,n)$ systems with fifteen block colours, missing fraction $\eta$ and $N_6$ monochromatic sets of six blocks on at most seventeen points. For a pair of vertices $K$ take the graph $G_{K,i}$ of pairs $xy$ off $K$ for which $Kxy$ is covered in colour $i$. Use $m=n-2$ vertices, and let
$$
      D_G(x,y)=m^{-1}\sum_z G(x,z)G(y,z).
$$
There is an absolute $\gamma>0$ such that at all sufficiently large orders
$$
 \eta+\frac{N_6}{n^5}+
   \inf_{\alpha\in[0,1]} \mathbb E_K\sum_{i=1}^{15}
      \mathbb E_{x,y}G_{K,i}(x,y)(D_{G_{K,i}}(x,y)-\alpha)^2
 \ \ge\ \gamma .                                                     \tag{1}
$$
In fact the infimum may be taken over one value $\alpha_K$ per anchor, common across its colours, **provided those values are at most $1/135$**. More generally one may use separate $\alpha_{K,i}\in[0,1/135]$. Section 5 gives restrictions if there is no such upper bound and the values vary. No numerical $\gamma$ is obtained.

Consequently the uniform real profile (6) in pencil counts cannot describe the actual incidence counts even approximately in mean at this endpoint. This is a necessary nonuniformity result. It leaves the unconditional fifteen-colour question open.

## 2. Isolating rows of the critical norm

Let $W$ be a symmetric graphon on a probability space with constant degree $d>0$, and let $D_W=\alpha$ on $\{W>0\}$, where $D_W(x,y)=\int W(x,z)W(y,z)\,dz$. If $\alpha>0$ put $\rho=\alpha/d$. The space admits a countable measurable partition into independent sets and classes with a common row and positive internal value. Each class of the second kind has internal value $\rho$ and is contained in an **isolated set of measure $d/\rho$**. At $\alpha=0$ only independent sets are needed. All assertions are up to null sets. We require no constancy within the entire isolated set.

Indeed points with squared row norm different from $\alpha$ can be covered by countably many independent sets using balls in the separable row space on which inner products avoid $\alpha$, as in link support §4. On the other points two positively joined rows must be equal. There are only countably many positive-measure classes of equal rows. Outside them the set of equal pairs has measure zero by Fubini, giving another independent set. Inside each class the internal value is constant by symmetry. Make the cover disjoint.

For a positive internal class write $f$ for its common row and $N=\{f>0\}$. Then $\int f=d$, $\int f^2=\alpha$ and
$$
     d^2\le |N|\alpha=\int f(z)\int_N W(y,z)\,dy\,dz\le d^2 .
$$
Here the first inequality is Cauchy and the identity integrates the common-neighbour relation on $N$. Thus $f=\rho 1_N$ and $N$ is isolated, meaning that $W=0$ between $N$ and its complement. The original class is contained in $N$ since its internal value is positive. If $|N|>1/2$, the complement $R$ has a countable independent partition. Indeed any positive internal class in the complement would have to see a set of measure $|N|$ there. A nonconstant kernel on $N^2$ itself is not excluded by this step.

## 3. A size bound for the independent part

Suppose $G$ is a sequence of graphs of growing order $m$ with cut limit $W$ as above. Its edges are partitioned into designated cliques of size $s+1$, $s\ge2$. At each pivot $a$ the designated cliques there partition the neighbours into groups of $s$ vertices. Assume all but $o(m^3)$ pairs of distinct groups over all pivots have between them either zero edges, a single edge, or **a full star of $s$ edges**. Either side can have the centre. This is the regime $s=t-1$ of the pencil geometry. For an isolated set $R$ of positive measure admitting a countable independent partition we claim
$$
 \int_R\!\int W(x,y)^2\,dy\,dx\le \frac{d|R|}{2(s-1)},\qquad
 |R|\ \ge\ \frac{(s+1)d}{\,1/[2(s-1)]+s\rho\,}.                      \tag{2}
$$
In the denominator read $\rho=0$ at $\alpha=0$.

### First-coordinate conditioning

It suffices for the first bound to take the first variable in an independent set $I$ and sum. Work after relabelling for cut convergence, using whole vertex representatives for fixed test parts as in link support §3. For clarity, one can take the compactness construction by ordered nested vertex partitions there, with whole vertices as the final order at each $m$. Every fixed measurable set is then approximable by unions of the equal vertex intervals by approximation with finite unions of intervals. The finite partitions below are fixed before taking the limit.

Partition $I$ into a fixed finite collection $I_j$. At pivot $a$ list all first endpoints $b\in I_j$ adjacent to $a$ and write $l_{aj}$ for the list length. Denote by $P_a(b)$ the other $s-1$ vertices in the group of $b$. Draw $b,b'$ independently from this same list and use weight $l_{aj}/m^2$. The total weight tends to $d|I|$. Discard lists with $l_{aj}<\epsilon |I_j|m$ at cost at most $\epsilon |I|$. Empty or null parts are omitted. On the retained lists, equal groups and exceptional pairs have total weight $o(1)$, by the list lower bounds and fixed number of parts. Apart from those exceptions,
$$
  \sum_{c\in P_a(b)} G(b',c)+\sum_{c'\in P_a(b')}G(b,c')
         \ \le\ 1+(s-1)G(b,b').                                    \tag{3}
$$
If the cross is a full star and the diagonal cell vanishes, its centre is neither first endpoint and exactly one mixed cell is hit. If the diagonal is present, the mixed count is at most $s-1$. A lone edge satisfies the inequality as well.

Replace the entries in the averaged tests by $W$ in mean using cut convergence. At a given list the two samples are independent and the uniform partner of a first endpoint has atom at most $1/l_{aj}$ by the group partition. Thus each rectangular replacement costs $o(1)$ uniformly at fixed parts and $\epsilon$, including the diagonal term whose replacement is zero. The two mixed sums have equal expectations. Let $P$ denote the average of $W$ on the first-variable parts $I_j$, leaving the second argument free. Replacing $W(b',c)$ by $P(b',c)$ in the weighted expectation with a uniformly chosen $c\in P_a(b)$ costs at most
$$
         \epsilon^{-1}\int_{I\times[0,1]} |W-P|+o(1).
$$
Indeed at part $j$ the conditional density of $b'$ is at most $1/(\epsilon |I_j|)$ there. The second marginal $c$ after summing the list weights over pivots has density at most $|I_j|+o(1)$, since each ordered edge $(b,c)$ has precisely $s-1$ available pivots in its designated clique and we divide by $s-1$. Moving the first-variable parts to whole vertex intervals costs $o(1)$ for fixed parts. This uses one refined endpoint only.

Now $P(b',c)=P(b,c)$ on the sampled list. Reinstate discarded lists with bounded error $O_s(\epsilon)$. The weighted ordinary average for $(b,c)$ is exactly the normalized ordered-edge test with first endpoint in $I$, by the same pivot count. It tends to $\int_{I\times[0,1]} WP$ by cut convergence against the fixed product tests in $P$. Thus (3) gives
$$
    2(s-1)\int_{I\times[0,1]} WP
      \le d|I|+O_s(\epsilon+\epsilon^{-1}\|W-P\|_{L^1(I\times[0,1])}).
$$
Refine the parts at fixed $\epsilon$ and then send $\epsilon$ to zero. This proves the first assertion. Conditioning on the fine types of **all** the other partners need not preserve the marginal estimate.

### Using the whole designated clique

Sample a uniformly ordered designated clique entirely in $R$ after transferring $R$ to the vertices. Only $o(m^2)$ cliques cross between $R$ and its complement since each uses a distinct cut edge there. The pair marginal in the sample therefore agrees up to $o(1)$ in total variation with the uniform ordered-edge law in $R$. In the interval representation take uniform points within the vertex intervals. For any fixed bounded measurable pair test the expectation then converges to the law $1_{R^2} W/(d|R|)$, by rectangular approximation in $L^1$ and uniform boundedness of the pair densities. In particular this works for the fixed function $D_W$ and for the squared row norms. The one-coordinate limit is uniform in $R$.

Write $x_i$ for the sampled points. Expand and apply Cauchy on $R$ to obtain
$$
 (s+1)|R|^{-1}\int_R\|W(x,\cdot)\|_2^2\,dx+(s+1)s\alpha
   = \lim \mathbb E\int_R \left(\sum_{i=1}^{s+1} W(x_i,z)\right)^2 dz
   \ \ge\ \frac{(s+1)^2d^2}{|R|}.
$$
The equality uses isolation in the pair tests and the lower bound uses the first marginal. Substituting the first bound proves (2). There is no assumption of independence within a designated clique.

## 4. Proof at fifteen colours

Suppose first that $\eta=o(1)$ and $N_6=o(n^5)$. Write $d=1/15$, $s=3$. The full-component budget in [partial faces (3),(6)](partial-faces.md) with both full types allowed gives $o(n^5)$ bad angles. The degree bound at equality gives mean squared error $o(1)$ in the fraction of extensions in each colour of a triple, around $d$. Indeed the Jensen loss in partial faces (3) is the extension variance summed over the colours up to a factor tending to one. In particular at almost all anchors $K$ all links have degrees $d+o(1)$ in normalized mean absolute error. All but $o(n^2)$ anchors have vanishing blank fraction and $o(n^3)$ bad angles in their links, with slow thresholds. The multiplicity of an angle in these links is three.

Each link graph in a colour is partitioned into designated copies of $K_4$ by the actual blocks. At a pivot $x$ take two distinct groups of three from this partition and put $T=Kx$. A joining edge supplies a third active face in a boundary $Tyz$. The good-angle test in pencil counts §2 says that on this axis there is either one joining edge for a simplex, one or three in a star for a pencil whose common pair is $K$, or none for a pencil on another axis. In the three-edge case the star uses the whole other group. Thus §3 applies to the typical sequences.

Now allow prescribed values $\alpha_{K,i}\in[0,d/9]$ and assume the average of the squared edge errors in (1) with these values tends to zero as well. If the links do not all approach the constants $d$ in mean cut error, select typical anchors witnessing the failure. Take a common cut limit $W_i$ and limits $\alpha_i$ of all the values. Then $\sum_i W_i=1$ by coverage, each degree equals $d$, and $D_{W_i}=\alpha_i$ on its support. The last implication uses the limit of $\int G(D_G-\alpha_{K,i})^2$ by telescoping simple graph integrals as in link support §3.

Refine the countable partitions from §2 simultaneously for the fifteen kernels. On the square of a positive-measure common part a given kernel is zero or a constant $\rho_i=\alpha_i/d$. In the positive case the isolated set has measure $d/\rho_i\ge9/15$. Its complement has an independent partition by §2 and measure at most $6/15$. If the complement has positive measure, (2) forces it to have measure at least
$$
     \frac{4d}{1/4+3/9}=\frac{48}{7}d>6d,
$$
a contradiction. Hence the isolated set has full measure and $\rho_i=d$. The fifteen values on the part square must sum to one, so **every** colour has a positive internal class there. Each corresponding row on the part equals $d$ on the entire space by §2. Applying this on all common parts proves $W_i=d$ almost everywhere, contrary to the selection.

Hence all links converge in mean cut error to the constants. This contradicts the strict triangle excess in [pencil counts (7)](pencil-counts.md). For completeness at this endpoint write $\sigma$ for a subsequential limiting fraction of the full components that are simplices. Counting triangles as there gives $d(3+2\sigma)/45$ instead of $d^2$. The strict excess uses $\sigma>0$ from ordinary finite Ramsey and coverage. This proves the claimed bound with separate capped values by a subsequence contradiction.

Finally suppose only a common value $\alpha\in[0,1]$ is supplied with vanishing error. Passing to limits, the triangle sum equals $\lim\alpha$ by Cauchy and coverage, so $\lim\alpha\le d/9$ by the same triangle count. Capping the approximating sequence changes the squared error by $o(1)$. This proves (1).

In the notation of pencil counts, the actual codegree of a covered edge $Q=Kxy$ is $\ell+c_Q+e_g$ up to extra common neighbours giving four active faces on a five-set. The latter cost $o(n^5)$ summed over all such records by the bad-angle bound. The internal contribution is $\ell=2$. In the uniform fractional solution there $d_T-1\sim nd/3$ and $c_Q+e_g$ would be asymptotic in mean to $nd(\sigma+3\pi/5)/9$. This would contradict (1). In particular the obstruction detects one **combined** codegree even if the two summands vary.

## 5. What unbounded variation across anchors would require

Still assume the same hypothetical low-count sequence. Suppose for this section that the link edge error is $o(1)$ for some values $\alpha_{K,i}\in[0,1]$, with no further cap. Put $\rho_{K,i}=\alpha_{K,i}/d$. For almost all triples $T$ one has simultaneously
$$
                     \sum_{K\subset T,\ |K|=2}\rho_{K,i}
                              \ \le\ \frac13+o(1)                     \tag{4}
$$
in every colour. Indeed at $T$ the colour-$i$ support $U$ is the set of points extending it to a covered face of this colour. For $K=T\setminus\{x\}$ this is the neighbourhood of $x$ in $G_{K,i}$. Summing the codegree counts on $xy$ over $y\in U$ gives precisely the number of ordered edges on $U$. For almost all triples the sum is $m|U|\alpha_{K,i}+o(m^2)$ by the edge-error bound and averaging over pivots. On the other hand, between two different groups of three at $T$, at most three cells are occupied **summed over the three axes** on a good angle, by the same classification. Intragroup edges cost $O(m)$ and almost all triples have $o(m^2)$ bad pairs. Thus the sum over axes is at most $3(|U|/3)^2+o(m^2)$. Use $|U|/m\to d$ to obtain (4).

Take $a_0=7/60>1/9$. The proof in §4 excluding any nonconstant link family on a typical anchor with every $\rho_i\le1/9$ still works through $a_0$. Indeed
$$
       \frac4{1/4+3a_0}=\frac{20}3>15-1/a_0=\frac{45}7,\qquad
       d/a_0>1/2.
$$
Thus the average cut error on anchors with all $\rho_{K,i}\le a_0$ vanishes, with full anchor denominator. On these anchors all $\rho_{K,i}=d+o(1)$ in the same sense by triangle counting. A positive fraction of all anchors must have some $\rho_{K,i}>a_0$ by (7) of pencil counts. Each of the fifteen graphs of such pairs for a fixed colour has $o(n^3)$ triangles by (4).

There must also be a positive fraction of anchors with **all** links approaching the constants. Otherwise colour every high pair by a witnessing colour and choose a uniform subset of order $R^{(2)}_{15}(3)$. With probability tending to one every pair is high and none of the fifteen high-pair graphs contains a triangle within this subset, a contradiction. Quantitatively the fraction with all values at most $a_0$ is at least $1/\binom{R^{(2)}_{15}(3)}2-o(1)$ by the union bound. This also applies inside any positive-density vertex subset. These are simultaneous constraints and give no contradiction as yet for unrestricted variation.

## 6. Only two possible common values per anchor

Assume instead the test errors tend to zero with no cap but one $\alpha_K$ common across colours at each $K$. Write $\rho_K=\alpha_K/d$. Then, up to $o(1)$ errors on all but $o(n^2)$ anchors,
$$
                   \rho_K\in\{1/15,\ 1/8\}.                          \tag{5}
$$
Call these two types low and high. A positive fraction of the anchors are high, they span $o(n^3)$ triangles, and the low anchors have all link cut errors from the constants $d$ tending to zero in mean. If the limiting simplex fraction is $\sigma$, the high proportion tends to $16\sigma/21$.

Indeed in any simultaneous cut limit at typical anchors, each common partition cell from §4 has $u$ positive internal colours with $u\rho=1$ because the row norms give a common internal value. Thus $u$ is a positive integer at most fifteen. If $9\le u\le15$ then §4 gives $u=15$ and the constant kernels. These alternatives hold up to vanishing errors for all typical anchors by subsequence selection. Values $u\le7$ occur on only $o(n^2)$ anchors. Otherwise two such edges occur at one vertex of a positive fraction of all triples by Cauchy. Even with the smallest possible third value, $2/7+1/15>1/3$, violating (4). Three high anchors on a triple would likewise give $3/8>1/3$. Finally $\mathbb E_K\rho_K\to(3+2\sigma)/45$ by the triangle sum divided by $d$ and the degree and edge-error estimates. This gives (5) and the displayed proportion, with $\sigma>0$.

At any typical high-anchor limit every colour has an isolated **constant** square of size $8/15$ and value $1/8$. Here the full constancy follows from all fifteen colours together. For colour $i$ let $I_i$ be the union of its positive internal classes in the common partition. If nonempty in measure, all these classes are contained in the same isolated set $N_i$ of measure $8/15$ by the complement argument in §2. On the other hand
$$
      8=\sum_i |I_i|\le 15\cdot 8/15=8 .
$$
Thus every $I_i$ has full measure in $N_i$ and §2 gives the constant square. The residual $R_i$ of mass $7/15$ is isolated and countably partitioned into independent sets. Each vertex is in exactly eight of the $N_i$ almost everywhere. In particular on two cells with self-colour sets $A,B$ of size eight, the remaining mass $1-|A\cap B|/8$ must be supplied by colours outside $A\cup B$. No subtraction of this form is used before the constancy argument.

## 7. A quantitative obstruction to step kernels

At every high-anchor limit as in §6, for every colour write $R=R_i$, $W=W_i$. Every nonnegative rectangular step kernel $P\le W$ almost everywhere on $R^2$ satisfies
$$
          \int_{R^2} W(W-P)\ \ge\ \frac{5}{168}d|R|.                  \tag{6}
$$
The rectangles may be arbitrary measurable products. In particular no high limit can be a finite step kernel, nor can it be approximated in $L^1$ from below by step kernels. This does not exclude arbitrary $L^1$ or cut approximation.

For the proof first note a strengthening of §3 with $s=t-1$ and the full-star hypothesis there, valid on any such residual. It gives
$$
                      \int_{R^2} WP\le \frac{d|R|}{s(s-1)}.           \tag{7}
$$
Use a common countable partition of $R$ into independent sets refining the finitely many step sets in both coordinates, and keep a finite initial segment missing measure at most $\delta$. At each pivot list the **ordered** groups of $s$ neighbours with all endpoints in this segment according to their $s$ respective parts. Sample two independent ordered groups from the same list. Use weight equal to the list size divided by $(s-1)!m^2$. The total weight is at most $d|R|+o(1)$ since each first endpoint on an edge out of the pivot permits $(s-1)!$ orders. Restrict to lists of size at least $\epsilon m$ at cost $O(\epsilon)$ for fixed parts. Exceptional or repeated group comparisons again cost $o(1)$. The expected number of occupied diagonal cells tends to zero after weighting, by cut convergence and independence of the parts in the sense of §2. Indeed the endpoints at any position have conditional atoms at most $(s-1)!/(\epsilon m)$. Every full star would hit a diagonal cell. Thus the weighted mean of the sum of all off-diagonal cells is at most $d|R|+o(1)$.

Cut replacement again gives the same estimate with $W$ between the sampled groups. Decrease to $P$. The new sum is exactly the sum of $P(x_i,x_j)$ over ordered distinct positions of the **first** group, since the two groups have the same part list. For these fixed tests use whole vertex intervals approximating the parts, or first replace their indicators in integrals at bounded density. Reinstate short lists at cost $O_s(\epsilon)$ with the parts fixed. Restore groups inside $R$ that met the omitted tail at cost $O_s(\delta)$, since each coordinate in the weighted lists has bounded marginal density before restriction. Only $o(m^2)$ designated cliques cross out of $R$. For each ordered position pair each ordered edge in a clique inside $R$ has $s-1$ possible pivots and $(s-2)!$ completions. The normalization therefore gives $s(s-1)\int_{R^2} WP$ in the limit. Sending $\epsilon$ and then $\delta$ to zero proves (7).

Now apply the whole-clique Cauchy bound in §3 before substituting the norm estimate. Since $|R|=7d$, $\rho=1/8$ and $s=3$, it gives
$$
       \int_{R^2} W^2\ge d|R|\left(\frac47-\frac38\right)
                                =\frac{11}{56}d|R|.
$$
Subtract (7) to obtain (6). In particular any proposed common-anchor solution whose simultaneous cut limits are all step kernels, even with no uniform bound on the number of parts of those limits, fails. A sequence of finite graphs itself consists of step kernels, which does not justify this extra property of its limits.

The one-endpoint estimate in §3 applies to $W$ itself. Replacing $P$ by an arbitrary two-sided step approximation in (7) would require an error estimate after conditioning on **all** the endpoint types. The earlier one-endpoint argument does not give that estimate. The distinction matters since $1/4>11/56>1/6$.

## 8. A spectral obstruction

At each of the residual kernels in §7 the operator with kernel $W|_{R^2}$ has **infinite trace norm**. More quantitatively, if $P$ is a bounded real rectangular step kernel on $R^2$, put
$$
     \beta(P)=\sup_\nu \left|\int_{R^2}(W-P)\,d\nu\right|
$$
where the supremum is over positive measures with bounded density (no fixed density cap) and both marginals dominated by Lebesgue measure on $R$. Then
$$
                         \beta(P)\ \ge\ 35d/336.                       \tag{8}
$$

To see this use the proof of (7) for this step test, keeping the diagonal estimate on the actual graph. In each ordered off-diagonal position, after summing all the retained list weights, the joint law of the two states has a bounded density at fixed lists of parts and fixed $\epsilon$, with both marginals bounded by $d+o(1)$ in the following sense. In the finite interval representation the marginal densities are dominated by the normalized vertex degrees, which tend to $d$ in $L^1$. For the density bound use the lower threshold on list sizes. Restrict to $R^2$, losing $o(1)$ to the fixed-part rounding. Thin to get both marginals at most $d$ by clipping the first marginal and then the second. The mass removed is $o(1)$ and the integrand is bounded. Thus replacing $W$ by $P$ on the cross tests in the argument for (7) costs at most $d\beta(P)+o(1)$ per position. Short lists and the omitted tail are restored only for $P$, so their errors vanish at fixed $P$. The conclusion is
$$
      \int_{R^2} WP\le\frac{d|R|}{6}+d\beta(P).
$$
The within-clique limiting edge test has density $1_{R^2} W$ in the unnormalized integral and both marginals at most $d$. It also costs at most $d\beta(P)$ to replace $P$ by $W$ there. Combine with the $11/56$ lower bound and $|R|=7d$ to get (8).

For a rank-one kernel $f\otimes g$ the absolute integral against any such $\nu$ is at most $\|f\|_2\|g\|_2$ by Cauchy. The same bound sums over an absolutely summable rank-one expansion, since for each fixed test measure convergence in $L^2$ of the kernel suffices by bounded density. For finite trace norm, truncate a singular value expansion, then approximate the finitely many factors by bounded step functions in $L^2$. The total sum of products of norms for the error expansion tends to zero, contradicting (8).

This spectral obstruction and the order obstruction (6) concern a stronger mode of approximation than cut convergence. For instance let $A$ be a symmetric closed nowhere dense subset of the circle of positive measure, obtained by deleting open intervals of small total length about the rationals and their negatives. The kernel $1_A(x-y)$ has constant degree and has no positive lower rectangular step approximation except zero. Indeed two sets of positive measure give a difference law with continuous density positive on some open interval, by continuity of translations in $L^2$. This interval meets the open complement of $A$ in positive measure. The example only distinguishes approximation notions and makes no claim to satisfy the codegree or design constraints.

## 9. A common-core count on the high pairs

In §6 let $h$ be a subsequential limiting density of high anchors, and $v$ the limiting probability that two adjacent pairs on a random triple are both high. Pass to further subsequences as necessary. The following joint restriction uses the **same block colour** for the measured face and its pencil demand. It gives
$$
          0<h<23/100,\qquad
          \sigma=21h/16<483/1600.                                    \tag{9}
$$

Round each typical pair to its type from (5), completing the exceptional pairs arbitrarily. Put $D=nd/3$. For a covered four-set $Q$ with actual owner $E$ define $Z_Q=c_Q/(nd)$ in its colour as in pencil counts §2. Use zero for holes. For each of its six pairs $K$, let $g$ be the corresponding graph edge in that block, with union $Q$ and intersection $K$. With $w_g=e_g/3$, §4 gives
$$
              w_g/D=\rho_K-Z_Q+o(1) ,
$$
where throughout this computation the errors tend to zero in mean absolute value over the indicated incidences. Use the rounded values for $\rho_K$. Almost every $Q$ has a low pair by triangle scarcity. Nonnegativity therefore gives $0\le Z_Q\le d$ up to vanishing mean excess. Also $\mathbb E Z_Q\to\sigma/9=7h/48$, since every full simplex supplies five completion marks, each bad angle affects boundedly many boundaries, and the number of good components is $(d/9+o(1))\binom n5$.

For $T\subset E$ of size three let $j_T$ count its high pairs. In pencil counts (1), the sum of the $c_Q$ terms cancels the $Z_Q$ terms from $w_g$ at $T$. Since there are three choices of $Q$ above $T$ in $E$, (2) there yields
$$
        m_T/D=\frac{1-3\sum_{K\subset T,\, |K|=2}\rho_K}{2}+o(1)
              =\frac15-\frac7{80}j_T+o(1).                           \tag{10}
$$
This is at the actual block, with mean error over blocks and triples. The needed degree estimate remains valid in this law, since each triple occurs in at most $n/3$ blocks in total.

Sum the weights $w_g$ **only** on edges whose intersection $K$ is high. Each good pencil uses a single common $K$ throughout its contributions in pencil counts §3. Hence the number of directed units from high pencils is exactly two thirds of the good part of this restricted weight across all blocks. The residual weight is negligible by (3) there. Such a unit must originate at a triple with $j_T\ge1$. Thus
$$
 \frac23\sum_{E,g:\ K\ {\rm high}} w_g
       \le \sum_{E,T:\ j_T\ge1} m_T +o(n^5).
$$
A uniform block and a uniform subface give the uniform covered-face law by packing. In particular sampled triples and four-sets here have the ambient distributions up to $o(1)$ in total variation, since coverage tends to one. Write $J$ for the number of high pairs in a uniform four-set $Q$. Dividing by $D$ times the number of blocks and using $\binom64=15$, $\binom63=20$ gives
$$
    10\,\mathbb E[J(1/8-Z_Q)]
          \ \le\ 20\,\mathbb E[1_{j_T\ge1}(1/5-7j_T/80)]+o(1).
$$
The limiting probabilities of $j_T=1,2$ are $3h-6v,3v$ respectively. It follows that
$$
          \liminf\mathbb E[J Z_Q]\ge 3h/40+6v/5.
$$
This forces a positive covariance. In fact $v\ge h^2$ by Jensen at a common vertex. Write $a=v/h$. The limiting covariance is at least $h(3/40+6a/5-7h/8)>0$ in lower limit. Also $\mathbb E J\to6h$ and $\mathbb E J^2\to6h+24v+6h^2$ by separating identical, adjacent and disjoint ordered pair choices. Using $Z_Q^2\le d Z_Q$ up to mean error and applying Cauchy yields
$$
 (3/40+6a/5-7h/8)^2\ \le\
         (6+24a-30h)(7/48)(1/15-7h/48).                              \tag{11}
$$
The left side minus the right equals
$$
  \frac{-506+2253h-211h^2}{9600}
   +\left(-\frac4{75}+\frac{3097h}{2400}\right)(a-h)
   +\frac{36}{25}(a-h)^2.
$$
For $23/100\le h\le1$ the first term is increasing and at least $3427/32000000$, and both other terms are nonnegative. This proves (9). In particular $Z_Q$ itself cannot be constant in mean square in this regime. The remaining small positive range is not excluded by (11).

[DATA] [check_pencil_links.py](check_pencil_links.py) passed 11,564 cell bounds, 8,736 ordered pivot multiplicities, 20,550 fixed-list comparisons, 101 mixtures, 5,151 exact covariance calculations and 90 finite pair moments. It also checks six failures for short stars and 39 two-sided error examples. The finite moment test counts disjoint ordered pairs exactly before the asymptotic replacement by $h^2$. These checks do not certify the cut convergence, conditioning or limit arguments.
