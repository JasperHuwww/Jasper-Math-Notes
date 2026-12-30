# Distances and class sizes under a dense list of signed comparisons

[PROOF, provisional hand proof] The metric argument below needs no fourth trace bound. It applies to the inputs of [transport obstruction §§1–3](ramsey/transport-obstruction.md) even when the four-edge count is only subcubic. The classes are defined on one entire sign matrix at a time. There is no assumption of uniform integrability of its spectrum.

## 1. Hypotheses and distances

Write $U(x,k)=f(x,k)$ for the sign of the $X,Y$ shadow of a partial Latin square in the half regime of [half cap §7](half-cap.md). We use the three shadow cuts and the angular transposition
$$
          f(x,l)=-f(T_t l,N_t x),                                  \tag{1}
$$
where $N_t:X\to Y$ is the partial matching at symbol $t\in Z$ and $T_t$ its inverse. The domain mask is $G(x,t)$, the range mask $H(l,t)$. There are $o(n^3)$ errors on defined triples. All parts have order $n$.

Let $V$ be any sign matrix of order $n$ with the same column indices. Use a random index $w$ supplying partial bijections $P_w:X\to Z'$ with masks $a_w,b_w$. Assume for fixed $\rho>0,C>0$
$$
 \Pr(P_w x=z)\le C/n,\qquad
 \sup_{A\subseteq X}\mathbb E_w|\langle a_w-\rho,1_A\rangle|
 +\sup_{B\subseteq Z'}\mathbb E_w|\langle b_w-\rho,1_B\rangle|=o(1). \tag{2}
$$
The first probability includes definedness, and inner products use probability. For arbitrary signs $c_w(x),s_{wk}$ and selection bits $I(w,k)$ suppose
$$
 \mathbb E_{w,k}I(w,k)\ge\alpha>0,\quad
 \mathbb E_{w,k,x} I(w,k)a_w(x)
      1_{\{U(x,k)\ne c_w(x)s_{wk} V(P_w x,k)\}}=o(1).              \tag{3}
$$
The sign $c_w$ must be shared between probes. This includes both families of [tensor packing §1](tensor-packing.md) by taking $w=i$ or $w=(i,j)$, with the matching at $i$. We only need a positive-density set of high-degree probes on **one** axis.

Distance $d$ between two rows or two columns means the normalized Hamming distance on the **full** other axis. All arguments work also in projective distance $\min(d,1-d)$, using a fixed better orientation separately for each pair. The partitions below use ordinary distance.

## 2. A gap on overlapping probes

Delete $o(n)$ exceptional columns to have uniformly $o(1)$ error in (3) per remaining column. For $k,l$ remaining let $d_{kl}=\mathbb E_w I(w,k)I(w,l)$. If $p$ is the distance of their $U$ columns, then
$$
             \rho\,d_{kl}\,p\le C p^2+o(1) \quad (p\le1/4) .       \tag{4}
$$
The error is uniform, with no union bound over pairs.

Indeed put $q$ equal to the full distance in $V$. At $w$ selecting both columns, their two products agree after transport with scalar $s_{wk}s_{wl}$ up to the two individual errors. The normalized size of the discrepancy in the domain is $\rho p$ in absolute mean up to $o(1)$ by (2). In the range it is $\rho q$ or $\rho(1-q)$ according to the scalar, with the same error convention. Thus on the two classes of common selections the respective masses times $|p-q|,|p-(1-q)|$ are $o(1)$. Choose the closer orientation in $V$, of discrepancy size $q'=\min(q,1-q)$. The other class has mass $o(1)$ when $p\le1/4$. The domain discrepancy is therefore transported into the oriented range discrepancy in mean up to $o(1)$. By (2) its total transported mass is at most $Cpq'$. If $q'\ge 2p$ and $q'-p$ is non-negligible, the common selection mass is negligible. More directly, along any sequence of pairs either $d_{kl}\to0$ on a subsequence or it is bounded below there, in which case $q'=p+o(1)$. This proves (4) uniformly by the subsequence criterion.

In particular for every fixed $\xi>0$, whenever $d_{kl}\ge\xi$ and $p\le\min(1/4,\rho\xi/(2C))$, we have $p=o(1)$ uniformly. This also follows if the orientation chosen on $U$ was negative, by changing the scalar signs of one probe.


## 3. Covering columns from their values on a random matching

Keep the good columns of §2 with $d_k=\mathbb E_w I(w,k)\ge d_0=\alpha/2$. Call this set $K$ and write $\kappa=|K|/n$, so $\kappa\ge\alpha/3$ for large $n$. We show the following statement for constants $\delta>0,L<\infty$ depending only on $\alpha,\rho,C$.

For all but $o(n^2)$ pairs $(t,k)$ with $k\in K$, mark $k$ as usable at $t$. At each $t$, and for **any** template $q:X\to\{\pm1\}$, the usable $k$ satisfying
$$
          \mathbb E_x G(x,t)1_{\{U(x,k)\ne q(x)\}}\le\delta         \tag{5}
$$
can be covered by at most $L$ sets of full $U$-column diameter $o(1)$, uniformly in $t,q$. The corresponding $V$ diameters can also be taken $o(1)$.

For the proof put
$$
 \nu_{kt}(z)=\mathbb E_w I(w,k)b_w(z)G(P_w^{-1}z,t).
$$
Undefined terms are zero. Then
$$
         \mathbb E_{k,t,z}|\nu_{kt}(z)-\rho d_k/2|=o(1).           \tag{6}
$$
Indeed, for given $k,z$ the weight at $x$ is at most $C/n$ by (2). Apply the cut estimate on $G$ to this weight, averaging absolute errors over $t$. The remaining function $\mathbb E_w I(w,k)b_w$ is within $o(1)$ of $\rho d_k$ in normalized $L^1(z)$ uniformly in $k$, by (2) with the positive and negative deviation sets. Declare a pair usable if the error of (6) in $L^2(z)$ is uniformly small, using boundedness and Markov. This declaration is independent of the template.

Given $q,t$, use the operator from probability $L^2(w)$ to probability $L^2(z)$ with kernel
$$
         B(z,w)=b_w(z)\,G(P_w^{-1}z,t)\,
                         c_w(P_w^{-1}z)q(P_w^{-1}z).
$$
It has Hilbert-Schmidt norm at most one. For each usable $k$ in (5), using $\psi_k(w)=I(w,k)s_{wk}$,
$$
          \|B\psi_k-(\rho d_k/2)V_k\|_2
                                 \le 2\sqrt\delta+o(1).            \tag{7}
$$
First put $\nu_{kt}V_k$ in place of the second term. Jensen over $w$ bounds the squared error by four times the transport error at $k$ plus four times the mismatch in (5), using injectivity. Now use (6). In particular all these $V_k$ are within $4\sqrt\delta/(\rho d_0)+o(1)$ of the image of the ball of radius $2/(\rho d_0)$ under the **same** operator.

Fix $\xi=d_0^2/2$ and $\lambda=\min(1/8,\rho\xi/(4C))$. Make $\delta$ small enough so that the last image bound is below $\sqrt\lambda/4$. Truncating $B$ at a fixed positive singular threshold and taking a fixed Euclidean net of the image of the ball gives boundedly many cells of $V$-Hamming diameter at most $\lambda$. Indeed choose the truncation and the net each at vector error $\sqrt\lambda/4$. The needed rank is bounded by the inverse squared threshold. For two members of a cell with $d_{kl}\ge\xi$, apply (4) on the $V$ side using inverse maps, and then the comparison of the two discrepancies in its proof. We get $V$-distance $o(1)$ and $U$-distance $o(1)$ **in ordinary orientation**. For the latter, in principle the $U$ columns could be opposite. But (5) excludes this on typical $t$ since $\mathbb E_x G(x,t)=1/2+o(1)$. Discard the atypical $t$ in the usability rule and take $\delta<1/10$.

A family of $m$ probes with mutual $d_{kl}<\xi$ satisfies
$$
                  m^2 d_0^2\le m+m(m-1)\xi                        \tag{8}
$$
by squaring the sum of the selection indicators. Thus greedily taking probes with pairwise overlap below $\xi$ in each cell, up to maximality, covers the cell by boundedly many classes each close on both sides to its centre. This proves the assertion. For a template comparison up to sign, separate the orientations first. The proof does not double a measured distance on a matched half. The choice of columns in such a comparison can depend on that very half.

## 4. Local packing on the full row and column spaces

For both full axes there exist constants $\delta_0>0$ and $L_0<\infty$, a tolerance $\epsilon_n\downarrow0$, and sets of all but $o(n)$ good vertices such that **every** ball of radius $\delta_0$ contains at most $L_0$ good points at pairwise distances above $\epsilon_n$. Here distances are Hamming fractions, and multiplicities of identical vectors count only once in a separated set.

First consider rows. At a row $x$ use $t$ with $G(x,t)=1$ and $k=N_t x\in K$ usable at $t$, with at most $o(n)$ exceptions in (1) at $x,t$ uniformly. All but $o(n)$ rows have at least $\kappa n/3$ such symbols. Indeed the number before the two exception tests equals $\sum_{k\in K}F(x,k)$, and the total lost is $o(n^2)$ by injectivity at $t$ and (1). Take these rows as good. Suppose $m$ of them lie at radius $\delta/2$ from a common sign row $q$. Each usable image column satisfies (5) with template $y\mapsto-q(N_t y)$ on $G(\cdot,t)$, extended arbitrarily. This follows by the flip and injectivity.

For any two fixed good rows their discrepancy on the labels matched at $t$ equals half their full discrepancy up to $o(1)$ for all but $o(n)$ choices of $t$, uniformly over the pair, by the cut of $H$. For any **fixed** $m$, discard these exceptions for all pairs at once. There is a symbol $t$ usable for at least $\kappa m/4$ of the rows. At this $t$, two images in one class of §3 force their original rows to have distance $o(1)$ by (1) and the discrepancy estimate. Taking $m>4L/\kappa$ gives the claim with a uniform vanishing tolerance. The constant $m$ can be chosen using $\kappa\ge\alpha/3$.


Here is the extra step needed for the full column axis and for comparing sizes. We show that for all but $o(n^2)$ pairs $(t,x)$, the row $x$ is usable at $t$ in the following sense. In each fixed $t$, for every template $q$ on $Y$, the usable rows satisfying
$$
          \mathbb E_l H(l,t)1_{\{U(x,l)\ne q(l)\}}\le\delta_1        \tag{9}
$$
are covered by at most $L_1$ classes of vanishing full row diameter. Both $\delta_1>0,L_1<\infty$ are fixed.

Draw a second independent symbol $u$. Put
$$
         D_{tu}(y)=G(y,u) H(N_u y,t)
$$
with undefined terms zero. The mask in (5) may be replaced by $D_{tu}$ with $o(n^3)$ exceptional triples $(t,u,k)$ and possibly different fixed constants $\delta',L'$. Indeed for fixed $k,z$ test the weights $\Pr_w[I(w,k)=1,P_w y=z]\le C/n$ on $D_{tu}(y)$. At fixed $u$ use the cut of $H$ and injectivity of $N_u$ to remove the second mask at factor $1/2$ in absolute mean over $t$. Then use the cut of $G$ to remove the first at factor $1/2$ in absolute mean over $u$. This proves (6) with constant $\rho d_k/4$. The new mask has density $1/4+o(1)$ in mean by the same calculation with uniform weights. Use the proof of (7)–(8) with $\delta'$ sufficiently small.

Now at a row $x$ require a symbol $u$ usable as in the row argument, and also require that $(t,u,N_u x)$ passes this new column test. For all but $o(n^2)$ pairs $t,x$ at least $\kappa n/4$ such $u$ exist, by injectivity at $u$ and the earlier row count. This defines usability in (9). Take any fixed number $m$ of these rows, each satisfying (9) with $\delta_1=\delta'/2$. At each allowed $u$ its image column satisfies (5) with mask $D_{tu}$ and template $y\mapsto-q(N_u y)$ by the angular comparison at $u$. As before, outside $o(n)$ choices of $u$ all full pairwise row distances of this fixed tuple are halved to vanishing additive error on $H(\cdot,u)$. At least $\kappa m/5$ of the rows have a common allowed $u$ outside these exceptions. If $m>5L'/\kappa$ two rows have distance $o(1)$. A greedy maximal separated set proves (9). All constants can use the uniform lower bound on $\kappa$.

For the full column conclusion, discard $o(n)$ columns so that at least $n/3$ symbols $t$ are active, satisfy (1) with $o(n)$ erroneous rows, and give $T_t k$ usable in (9). The loss follows by injection and degree concentration. Test a fixed tuple of columns in a ball of radius $\delta_1/2$. For a positive fraction of $t$, at least one quarter of the tuple has all these properties. Their rows are close on $H(\cdot,t)$ to the same template by (1). At almost every $t$ their original column distances are halved to vanishing additive error on $G(\cdot,t)$, by the cut of $G$ on each fixed pair. Thus (9) gives two columns at distance $o(1)$ whenever the tuple has more than $4L_1$ members. This proves §4 with common constants and one vanishing tolerance, enlarged as necessary. The extra fresh symbol in (9) avoids any claim of independence after conditioning on image columns.

## 5. Classes at a single size scale

Pass to partitions of the good rows and good columns into classes of vanishing full diameter. They may be chosen so that every ball of radius $\delta_0/2$ meets at most $L_0$ classes. Indeed choose maximal $\epsilon_n$-separated centres using strict separation and assign each vertex to one centre at distance at most $\epsilon_n$. For a vertex $v$ write $b(v)$ for the size of its class.

There is a common sequence $a=a_n$ with $1\le a=o(n)$ such that $b(v)/a$ is tight and bounded away from zero in probability, for both uniform rows and uniform columns. More precisely, for some constant $C_1$ and every fixed $J\ge1$ the mass outside $[a/J,Ja]$ has limsup at most $C_1/J$. Removed vertices of mass $o(1)$ do not enter these statements.

Indeed at each $t$, for any one row class, its active row members with $o(n)$ errors in (1) and image in the usable part of $K$ map to a bounded number of column classes by (5). In the reverse direction, members of any one column class can be taken from **all** good columns. Their good images fall in boundedly many row classes by (9). The direction from rows to columns requires membership in $K$, since (5) was proved only there. The bounds hold simultaneously, after discarding $o(n^2)$ matching edges in total. The templates use an arbitrary class representative in the full sign array. They require no good-angle assumption on the representative itself.

Take $a$ to be a median of $b(k)$ for $k\in K$, retaining only good columns in this median. No full class can have linear size, by testing the cut against its common sign vector. For any thresholds $b_{\rm big},b_{\rm small}$ the proportion of matching edges, in units of $n^2$, from classes of size at least $b_{\rm big}$ into classes of size at most $b_{\rm small}$ is at most
$$
                 C_2 b_{\rm small}/b_{\rm big}+o(1)               \tag{10}
$$
in either allowed direction. Indeed at each $t$ there are at most $n/b_{\rm big}$ source classes and each contributes at most $C_2 b_{\rm small}$ edges by injectivity. On fixed sets of rows and columns the same proportion is half the product of their densities up to $o(1)$ by the cut of $F$. Thus using the upper and lower halves of $K$ gives both row tails at scale $a$. Using the typical row sizes then bounds the **upper** tail on all columns.

For the remaining lower tail on columns we need the forward estimate for all columns. It follows by a further application of the mask argument below.

In (9) replace the mask by
$$
                     H(l,u)G(T_u l,t)
$$
for independent $t,u$. Its proof uses one more independent symbol $v$ and hence the column test (5) with mask $G(y,v) H(N_v y,u)G(T_u N_v y,t)$. This test holds for $K$ with $o(n^4)$ exceptional quadruples $(t,u,v,k)$, since in (6) the three cuts can be applied successively in $t,u,v$ at factors $1/2$ each. The two intermediate maps at fixed symbols are injections. The same row argument then gives (9) for this new mask up to $o(n^3)$ exceptional $(t,u,x)$. Repeat the final column argument of §4 with template agreement measured only on $G(\cdot,t)$, first sending columns to rows at $u$ and then using this new (9). All but $o(n^2)$ pairs $(t,k)$ have at least $n/3$ choices of $u$ giving allowable images, again by injectivity. This extends (5) to all columns up to $o(n^2)$ unusable pairs, with new fixed constants. Only the upper bound on the template error changes. The test separating a fixed tuple still uses its full distances restricted to the fresh matching at $u$. This proves (10) with no membership condition.

Now choose a fixed $J_0$ so that at least half the rows have sizes in $[a/J_0,J_0 a]$ for large orders. Applying (10) against these rows in each direction gives the two asserted column tails, changing the constant by a fixed factor. This proves §5.

## 6. Consequences and scope

With $m=n/a\to\infty$, for either axis and any prescribed exception fraction $\beta>0$, all but $\beta n$ vertices are covered by $O_\beta(m)$ classes of diameter $o(1)$. Any set of density at least $2\beta$ has $\Omega_\beta(m)$ points separated by a fixed positive distance by §4, since every ball of radius $\delta_0/2$ hits only boundedly many retained classes. Both conclusions concern the full sign vectors.

The same assertions hold for the rows or columns of the other shadow $V$ if it too is in a half-regime host, applying (2) to inverse bijections. We make no identification between the two resulting size scales here. There is also no assertion yet that measuring row distances on an arbitrary dense **subset of the columns** preserves the packing. The random masks in the proof were removed by the cuts in reverse order. A fixed subset at the far end of the chain is a separate issue.

## 7. A criterion for preserving the packing on a fixed strip

Let $S\subseteq Y$ vary with $n$, $|S|\ge\gamma n$ for fixed $\gamma>0$. Put
$$
       G_S(y,t)=1_{\{N_t y\in S\}},
       \qquad
       \nu^S_{kt}(z)=\mathbb E_w I(w,k)b_w(z)G_S(P_w^{-1}z,t).
$$
Here and below a failed domain condition contributes zero. There is a constant $\eta>0$ depending only on the comparison parameters such that if for some fixed $h>0$
$$
           \Pr_{k,t,z}(k\in K,\ \nu^S_{kt}(z)<h)<\eta,             \tag{11}
$$
then after discarding at most $n/10$ rows, every ball of some fixed radius $\delta_S>0$ in **strip distance** contains at most a bounded number of classes from §5. Constants in this conclusion may also depend on $h,\gamma$. Strip distance divides the number of discrepancies on $S$ by $|S|$.

Here are details. Use $\xi,\lambda$ from §3, and choose $0<\theta<\lambda/32$. Except on at most $\eta n^2/\theta$ pairs $(t,k)$ with $k\in K$, the fraction of $z$ with $\nu^S_{kt}(z)<h$ is at most $\theta$. For any template $q$ and each such good pair satisfying (5) with $G_S$ and tolerance $\delta_2$, the operator $B$ of §3 with $G_S$ satisfies
$$
             \|B\psi_k-\nu^S_{kt}V_k\|_2 \le 2\sqrt{\delta_2}+o(1).
$$
Cover its unit-ball image by a bounded number of balls of radius $h\sqrt\lambda/8$ as before. Take $2\sqrt{\delta_2}<h\sqrt\lambda/8$. The sign of a ball centre has Hamming distance at most $\theta+\lambda/16+o(1)$ from every associated $V_k$, using arbitrary fixed signs at zeros. Thus each cell has diameter at most $\lambda$. By (8) and (4) it splits into boundedly many groups of vanishing projective $U$ distance, hence ordinary distance after at most one extra sign split per group. This argument uses no lower bound for $G_S(\cdot,t)$ at an exceptional pivot.

For the row test each $x$ has $\kappa n/3$ usable $t$ outside $o(n)$ rows before the extra deletion. By injectivity, the loss from the new exceptions exceeds $\kappa n/6$ in at most $6\eta n/(\kappa\theta)$ rows. Choose, for example, $\eta=\alpha\theta/1000$. On $S$-close rows the same flip at $t$ gives (5) with $G_S$ from strip radius $\delta_2/2$. Apply the fixed-tuple argument of §4, using the full $H$ cut for the **separation** test. It gives a bounded cover by sets of vanishing full diameter in every such strip ball. By §5 each such set meets at most $L_0$ row classes. This proves the criterion.

In particular (11) holds at some fixed $h$ if for each fixed $a>0$
$$
  \liminf_n\ \min_{|B|,|T|\ge an}
             n^{-2}\sum_{y\in B,\ t\in T}G_S(y,t)>0.              \tag{12}
$$
Indeed, for each $k\in K$ let $r_{kz}(y)=n\Pr_w[I(w,k)=1,P_w y=z]\in[0,C]$. Its normalized sum over $y$ is at least $\rho d_0/2$ apart from $o(n^2)$ pairs $k,z$ by (2). Take $B=\{y:r_{kz}(y)\ge\rho d_0/4\}$ of density at least $\rho d_0/(4C)$. If $\nu^S_{kt}(z)<h$ on a set $T$ of density at least $\eta/2$, the left side in (12) for this rectangle is at most $4h/(\rho d_0)$. Thus it is enough to assume (12) at the **single** scale $a=\min(\rho d_0/(4C),\eta/2)$. This calculation uses linear-size tests only.

## 8. Consequence for one-letter matching comparisons

Now specialize to $X,Y,Z$ in one half-regime host, $U=f,V=h^\top$ with $h=2H-1$ (distinct from the positive threshold of §7), and $P_w=P_i$ for a uniform label $i\in Y$ possibly with auxiliary randomness. Use $S_w=\{k:I(w,k)=1\}$. Then (2) holds at $C=1,\rho=1/2$. Assume only $N=o(n^3)$.

**Claim.** If (3) holds, then for every fixed $\gamma>0$ and every fixed $c>0$, outside $o(1)$ mass of $w$ with $|S_w|\ge\gamma n$ there are sets $B\subset X,T\subset Z$ of sizes at least $an$ as in §7 with
$$
                      |E\cap(B\times S_w\times T)|<c n^2.         \tag{13}
$$
Thus the minimum in (13) is $o(n^2)$ in probability on these indices in the full denominator. No such comparisons exist if every product of three sets of positive lower densities contains $\Omega(n^2)$ host edges. The sets may depend on $w$. The conclusion also applies, after exchanging the two input parts, to any reinterpretation of (3) with the same matching labels.

To prove this choose the classes in §5 and take $X_0$ the rows in classes of sizes in $[a_n/J,Ja_n]$ with a fixed sufficiently large $J$, retaining at least $9n/10$. Here $a_n$ denotes the median of §5, not the density $a$. The smoothing parameter is $m'=Jn/a_n\to\infty$. The full sign error of averaging within these classes vanishes. Apply [weighted grid §§2–3](ramsey/weighted-grid.md) with all matching labels, using the frame construction of [transport obstruction §§2–4](ramsey/transport-obstruction.md). These steps use no numerical rate on $N/n^3$. For clarity, for every fixed positive fraction of the $w$ with $|S_w|\ge\gamma n$ we may keep precisely those $w$ in (3) and clear the other selection sets. The same row averaging applies, and the smoothed fourth trace remains $o(m')$. The rank estimate there and [tensor packing (3)](tensor-packing.md) give some retained $w$ along the sequence for which all but $n/10$ rows of $X_0$ admit a cover in strip distance on $S_w$ by $o(m')$ balls at any prescribed fixed positive radius. This uses the row span of the tensor approximants and removal of the small exceptional set **before** packing.

On the other hand, if (13) fails on such a fraction, retain only these failures. Equation (12) at the one scale holds uniformly there by the definition of failure, and so does (11) at a common threshold. By §7 a sufficiently small fixed ball meets only boundedly many of the remaining classes outside at most another $n/10$ rows. Each retained class has size at most $Ja_n$. The resulting $o(m')$ balls cover at most $o(m')\,O(Ja_n)=o(n)$ of these rows, a contradiction. This proves (13). A slow diagonal choice allows $c\downarrow0$.

For example, a symmetric dense family of near-extreme pairs in [tensor packing §1](tensor-packing.md) forces (13) on its large neighbourhoods, even at subcubic count. The corresponding conclusion for ordered comparison triples uses the sets of allowed third labels. This statement concerns the sign comparisons themselves. Applying it to a graph of small unsigned reversals outside the quadratic regime still requires the separate first-load input of [triangle overlays §1](triangle-overlays.md). Neither the shadow cuts alone nor the unrestricted subcubic assumptions have been shown here to imply (12).

## 9. Checking the sampling assumptions of the proposed auxiliary estimates

[APPLICATION CHECK] These are independent mathematical checks of the toolkit suggestions relayed to this thread. No module is imported and no admission or verification is being claimed.

For the product-mixture bias proposal, let $n=ma$ and choose one of $m$ equal disjoint groups uniformly. Draw the row and column independently and uniformly in that group. Both marginal laws are uniform, and the conditional atom bound is $m/n$. For the stated injective joint cost at order $r\le a$, full weight one, the exact value is
$$
     n^{2r}\ m(a)_r^2\ (1/(ma^{2r}))^2
             =m^{2r-1}\big((a)_r/a^r\big)^2 .                       \tag{14}
$$
There are $m(a)_r^2$ ordered pairs of admissible lists with nonzero weight. Thus even with $m^2=o(n)$ and $m\to\infty$ the joint cost diverges at every fixed order. The same-group indicator minus $1/m$ has vanishing cut discrepancy but bias $1-1/m$ for this mixture. This obstructs applying a joint-cost lemma on the strength of the class sizes alone. For (6) the fresh-mask test instead has weights bounded by $C/n$ before the cut and uses no higher moments. In the proposed moment lifting step, if a normalized Gram variable $Z$ tends to one in mean square and $\mathbb E|Z|^{2r}=O(1)$, then $\mathbb E|Z^r-1|=o(1)$ by truncation. For the conditional densities $m1_{\text{group}}$ in (14) their pairwise normalized inner product for two independent groups is $m$ with probability $1/m$ and zero otherwise. Even its second moment diverges.

For the proposed spectral sweep, uniform weights $1/n$ and zero errors show that retaining a quarter of the mass can require linear rank. The rank savings in §8 use the trace estimate. For word transport one does have the elementary bound $\mathbb E\|\sum_{\ell=1}^b C_\ell e_\ell\|^2\le b^2\mathbb E\|e_1\|^2$ if the prefix and suffix actions combined into each $C_\ell$ are contractions and the errors have common second moment. This follows pointwise by Cauchy and does not require independent letters. The lazy kernel identification in [weighted grid §4.1](ramsey/weighted-grid.md) uses independent letters for a different purpose, namely to multiply the transitions. The latter identification need not hold for coupled words. See also [Gram weights](ramsey/gram-weights.md) for positive semidefinite tilts and the frame test with fixed probes.

## 10. Checks and subsequent use

[DATA] [check_codex_comparison_classes.py](code/check_codex_comparison_classes.py) uses seed 12222 and checked 11,876 partial Latin systems, 43,456 gap pairs, 111,634 masked predictions, 368,752 triple masks and 134,661 angular transfers. Formula (14) is included in [the parity checks](code/check_codex_comparison_parity.py). These runs concern finite accounting only.

For the necessary missing block of a typical strip, see [weighted grid §4](ramsey/weighted-grid.md). The component partitions may depend on the probe. [Comparison parity §5](comparison-parity.md) shows how to extract a common approximate binary cut on a positive subfamily without assuming a common partition, and [comparison saturation §4](comparison-saturation.md) treats the endpoint.
