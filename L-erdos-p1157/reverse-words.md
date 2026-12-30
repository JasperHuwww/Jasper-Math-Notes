# Reversal on the actual domains and a test at a missing triangle

**Update.** [Approximate abelian labels §§5–7](binary-labels.md) applies (23) before invoking the extra inner-product conditions of §10. In particular its §6 improves the conclusion of §9 under a further condition on the other projections. The case at the end of §10 with both sets of assumptions is thereby excluded.

[PROOF, local draft, unrefereed] Work in the single-colour equality case of [half-cap §7](half-cap.md). There are $(1/2+o(1))n^2$ edges of a partial Latin square on $X,Y,Z$, and $o(n^3)$ four-edge sets on at most seven points. The indicators $F,G,H$ of the $XY,XZ,YZ$ shadows have cut discrepancy $o(1)$ from $1/2$. Write $\widehat J=2J-1$ for any of the three. On each matching exactly one cross is occupied apart from $o(n^3)$ ordered steps in each orientation. All estimates are for fixed word lengths. Every norm and inner product on functions uses uniform probability. Traces are ordinary traces.

## 1. Two orders of the same word

Let $M_t:X\to Y$ be the partial matching at $t\in Z$. As in [half walks](half-walks.md) write
$$
 T_t(x,y)=(M_t^{-1}y,M_t x),\qquad A=\mathbb E_t T_t
$$
for the associated partial involutions and their mean on functions, with undefined terms zero. Put $\beta=1/4$. For an odd word $w=(t_1,\ldots,t_k)$, apply $M_{t_1}, M_{t_2}^{-1},\ldots,M_{t_k}$ successively to $x$ and denote the partial result by $P_w x$. Write $w^*$ for the reversed word and put
$$
 K_k=\Pr_{w,x}(P_w x,\ P_{w^*}x\ \text{both defined})
$$
with independent uniform letters and input. For every odd $k\ge3$,
$$
 K_k=\operatorname{tr}(R A^k),\qquad
 \Pr_{w,x}(\text{both defined and } F(x,P_wx)=F(x,P_{w^*}x))=o(1),
 \tag{1}
$$
where $R$ averages the second coordinate, retaining the first. In particular the two outputs differ on all but $o(1)$ of the **unconditional** mass of simultaneous definitions. A single order is defined with probability $2^{-k}+o(1)$, by the ordinary length-$k$ path count in $F$. Each occupied step determines its letter.

Indeed the word of moves takes $(x,P_{w^*}x)$ to $(x,P_wx)$, and these are all paths having equal initial and final rows. The trace weights each path by $n^{-k-1}$. On an odd path with both signs equal some step is exceptional. Fix its position and the actual oriented exceptional step. If it is not last, specify all other letters except the last, reconstruct the initial cell backwards and the penultimate cell forwards. The prescribed final row determines the last letter from the penultimate column by linearity. For an exceptional last step omit the first letter instead. Consequently $E$ exceptional steps cost at most $k E n^{k-2}/n^{k+1}=o(1)$. This count is needed because equal endpoint rows have been imposed.

## 2. A spectral alternative

Let $J$ be the constant projection, $R_0=R-J$, $\delta=\|A R_0\|_{\rm op}$. Then
$$
 \delta=o(1),\qquad \|A R\|_{\rm HS}^2=\beta+o(1).
$$
For the first assertion take a mean-zero row function $r$ of norm one. Then
$$
 (Ar)(x,y)=\mathbb E_t G(x,t) H(y,t) r(M_t^{-1}y).
$$
Replacing $G$ by $1/2$ costs $o(1)$ in $L^2$. The normalized operator with kernel $G-1/2$ has norm $o(1)$, and for each $y$ the weights in $t$ have squared mean at most one by injectivity. The remaining term is $\tfrac12\mathbb E_u F(u,y)r(u)=o_{L^2}(1)$. Here and below a bounded cut-small kernel has small normalized operator norm, for instance by counting the four-cycle with that kernel and taking fourth roots. For the second assertion $\operatorname{tr}R A^2$ counts exactly the two-step paths repeating the same letter. Equality of endpoint rows forces the repetition. Their normalized mass is the mean degree of $A$, which is $\beta+o(1)$.

For any fixed even $q\ge2$ and $0<\theta<1$,
$$
 |K_k-\beta^k|\ \le\ (\beta+o(1))\theta^{k-2}
       +\delta^2\theta^{-q}\operatorname{tr}A^q+o(1).
 \tag{2}
$$
In fact $A1=\beta+o_{L^2}(1)$ by the first two moments of the common neighbourhood fraction in $G,H$, so the constant part of the trace is $\beta^k+o(1)$. For the rest, use an orthonormal eigenbasis $u_j$ of $A$. Its contribution is $\sum_j\lambda_j^{k-2}\|R_0 A u_j\|_2^2$. On $|\lambda_j|\le\theta$ sum the squared norms, and elsewhere use their individual bound $\delta^2$, the contraction property and the count $\theta^{-q}\operatorname{tr} A^q$.

Thus **one bounded fixed even trace gives $K_k=4^{-k}+o(1)$ at every fixed odd $k\ge3$**. A fixed deficit from this value requires $\Omega(\delta^{-2})$ eigenvalues below a fixed negative threshold, and the same assertion with positive signs holds for an excess. In particular each such deviation forces all fixed even traces to diverge. This does not assume any estimate on empty cells beyond the actual three shadow conditions.

## 3. The length-three statistic with specified output part

Write $K=K_3^Y$ to specify the output. Interchanging $X$ and $Z$ gives exactly the same number. Indeed for any $(x,t)\in X\times Z$, let $b,s$ independently range over $Y$ adjacent to both $x,t$. For $d=b,s$ put $x_d=M_t^{-1}d$ and let $z_d$ be the letter of $(x,d)$. Then
$$
 K=n^{-4}\sum_{x,t,b,s} G(x_b,z_s)G(x_s,z_b)
 \tag{3}
$$
over these choices. The two outer letters are $z_b,z_s$, and the middle one is $t$. Swapping $X,Z$ interchanges the two crosses. The arm mass before imposing the two crosses is $1/16+o(1)$. Each single cross has half this mass by the cut estimate on $G$ for the two sets of arm endpoints at each $(x,t)$. In particular $0\le K\le 1/32+o(1)$. If $K=o(1)$, exactly one cross occurs for almost all arm pairs including those based at holes.

For $p\in X$ put
$$
 B_p(x,y)=F(p,y)G(x,P_y p),\qquad D_p(x,y)=F(p,y),
$$
where $P_y p$ here denotes the letter at row $p$, column $y$, and the undefined product is zero. Then $B_p=n A1_{\{\mathrm{row}=p\}}$ and
$$
 \operatorname{tr} R A^k=\mathbb E_p\langle B_p,A^{k-2}B_p\rangle
 \quad(k\ge2).
 \tag{4}
$$
At $k=3$ we may replace both $B_p$ by $D_p-B_p$ at cost $o(1)$. For fixed $p,t$, the move supported on $D_p$ at both ends has a rectangle as its domain. On this rectangle $2B_p-1$ is a partial relabelling of $\widehat G$, and the same holds after applying the move. Both sums cost $o(n^2)$ uniformly. This proves the replacement by expanding the two products.


## 4. Two tests of the same discrepancy

Take every loose triangle in the form
$$
 (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad (a,b,c)\ \text{its outer vertices}.
 \tag{5}
$$
Insist that $F(a,b)=G(a,c)=H(b,c)=0$. Write $m(a,b,c)$ for the number of these triangles at the indicated outer triple. There are $(1/8+o(1))n^3$ triangles retained. In fact the step $(a,b)\to(r,s)$ at $t$ has one occupied end almost always, and orientation from hole to occupied gives half the steps. Each of the two remaining outer pairs is a missing cross except for $o(n^3)$ choices by the other angle conditions. Each failing angle determines the triangle since the occupied opposite pair determines its edge.

Adjoin an arbitrary edge $(x,b,z)$. Denote the resulting set of records by $\mathcal U$. We allow repetition of the added edge. Its size is $(1/16+o(1))n^4$ since the degree at $b$ is $(1/2+o(1))n$ on average in absolute normalized error and a given $b$ supports at most $n^2$ triangles. On these records put
$$
 I=F(x,s),\quad L=H(s,z),\quad B=G(x,c),\quad C=G(a,z).
$$
The following identities use the uniform distribution on $\mathcal U$,
$$
 \mathbb E_{\mathcal U} I\,1_{B\ne C}
 =16K+o(1),\qquad
 \mathbb E_{\mathcal U} L\,1_{B\ne C}
 =16K+o(1).
 \tag{6}
$$

To see the first identity, orient the step in (4) at $k=3$ from the hole to the occupied cell, multiplying by two. Steps for which orientation fails cost $o(1)$ even after the free choice of $p$. Take $p=x$. On the hole side $B_x(a,b)=C$, with $(x,b,z)$ required. On the occupied side $B_x(r,s)=I(1-B)$ up to exceptions by the flip at $s$ on $(r,s,c)$ and $(x,s,P_s x)$. Every exceptional pair here costs at most $n$ choices of $t$, which recovers the first two edges of (5). Thus $K=2n^{-4}\sum_{\mathcal U} I C(1-B)+o(1)$. The replacement at the end of §3 likewise gives $K=2n^{-4}\sum_{\mathcal U} I(1-C)B+o(1)$. Adding and dividing by two proves the assertion. Exchange $X,Z$ in this argument to get the second assertion, since $B,C$ swap, $I,L$ swap and (3) is unchanged.

## 5. The correction for sampling a central edge

Define for every ordered pair $b,s\in Y$
$$
 d_{bs}=\frac2n\sum_{(x,b,z)}\widehat F(x,s)\widehat H(s,z),
 \qquad e_Y=\mathbb E_{b,s} d_{bs}^2 .
$$
We have $|d_{bs}|\le1+o_{L^1}(1)$ in the sense of a vanishing mean positive excess, $e_Y\le1+o(1)$, and
$$
 d_{bs}+d_{sb}=o_{L^1}(1),\qquad
 \Pr_{\mathcal U}(I=L=0)=\frac{1+e_Y}{4}+o(1).
 \tag{7}
$$
Indeed at fixed $b,s$ let $N_{ij}$ count the edges $(x,b,z)$ with $(I,L)=(i,j)$. Each marginal is $n/4+o_{L^1}(n)$ by two common-neighbour estimates, and the total is $n/2+o_{L^1}(n)$. Thus
$$
 N_{11},N_{00}=\frac n8(1+d_{bs})+o_{L^1}(n).
$$
Every $11$ is a central edge of the $b$-matching in the overlay with the $s$-matching, except for the negligible diagonal and exceptional paths. By [half-cap §7](half-cap.md) the two central counts in opposite orders sum to $n/4+o_{L^1}(n)$. This proves approximate skew symmetry. The $11$ edges at $b$ are exactly the choices of $(r,b,t)$ completing (5) at this pair of columns before excluding the bad outer pairs and coincidences. Removing these costs $o(n^3)$ edges in total. Hence the numerator for the probability in (7) is $\sum_{b,s}N_{11}N_{00}+o(n^4)$. All normalized terms are bounded and the mean of $d_{bs}$ tends to zero, proving (7). Replacing this probability by $1/4$ without the second moment would ignore the bias in choosing $(b,s)$.

By (6) and (7),
$$
 \rho_Y:=\mathbb E_{\mathcal U}\widehat G(x,c)\widehat G(a,z)
 \ \ge\ \frac{1-e_Y}{2}-64K-o(1).
 \tag{8}
$$
Indeed a disagreement costs at least one unit of $I+L$ unless both vanish.

## 6. Multiplicity or a sign relation

Let $\gamma$ be the operator norm of the normalized kernel $\widehat G$ and let $M=n^{-3}\sum m(a,b,c)^2$. Then $\gamma=o(1)$ and
$$
 |\rho_Y|\le(16+o(1))\gamma\sqrt M .
 \tag{9}
$$
For each $a,b$ use the vectors $c\mapsto m(a,b,c)$ and $x\mapsto F(x,b)\widehat G(a,P_b x)$. Their bilinear form with kernel $\widehat G$, averaged over $a,b$, is exactly $n^{-4}|\mathcal U|\rho_Y$. Cauchy–Schwarz proves (9). The same $M$ works in all three orientations. Two different choices of (5) at a fixed outer triple have disjoint internal vertex sets, since any internal vertex recovers both others by linearity. Thus $n^3M$ counts the ordered pairs of preimages, including the identical pairs.

In particular
$$
 128 K_3^Y + e_Y + 32\gamma \sqrt M \ \ge\ 1-o(1).
 \tag{10}
$$
Here the harmless normalization error in the coefficient of $\gamma\sqrt M$ can be absorbed by multiplying (8) by $16|\mathcal U|/n^4$. Thus if $K_3^Y=o(1)$ and $e_Y\le1-\epsilon$, then $M\gg_\epsilon\gamma^{-2}$, a diverging mean multiplicity when sampled at a random triangle. The same conclusion holds when $128K_3^Y+e_Y$ stays below one by a fixed amount.

If $K_3^Y=o(1)$ and $\gamma\sqrt M=o(1)$, then $e_Y=1+o(1)$. There is a tournament sign matrix $D$ on $Y$ (arbitrary diagonal) such that
$$
 \widehat F(x,s)\widehat H(s,z)=D(b,s)
 \tag{11}
$$
for all but $o(n^3)$ choices of an edge $(x,b,z)$ and a test vertex $s$. Indeed round $d_{bs}$ to the nearer sign, enforcing skew symmetry using (7). The mean absolute rounding error tends to zero, and summing disagreements on the $b$-matching proves (11). The matrix $D$ itself has cut norm $o(1)$. Test $d_{bs}$ against two bounded factors of $b,s$, fix $s$, and observe that the $b$-factor on the edges is a single bounded kernel on $X\times Z$ independent of $s$. The mean over $s$ of the absolute bilinear form against $\widehat F(\cdot,s),\widehat H(s,\cdot)$ is $o(1)$ by the Hilbert–Schmidt bound on that kernel and the vanishing operator norm of $\widehat F$.

The alternative (11) has substantial additional structure, but it does not identify a positive overlap of actual transitions with commuting permutations. Distinct vertices could have almost identical sign vectors. Nor does (9) bound $M$ from above. Neither (1) nor (10) resolves the half-density case.


## 7. A six-cycle rules out the skew limit

In fact (11) is impossible. More quantitatively,
$$
 e_Y\le 7/9+o(1),\qquad
 128 K_3^Y+32\gamma\sqrt M\ge 2/9-o(1).
 \tag{12}
$$
In particular $\gamma\sqrt M=o(1)$ gives $K_3^Y\ge1/576-o(1)$, and if $K_3^Y=o(1)$ then $\gamma\sqrt M\ge1/144-o(1)$.

For an occupied $XZ$-edge $e=(x,z)$ let $b_e$ be its label in $Y$. Put
$$
 h_e(s)=\widehat F(x,s)\widehat H(s,z),\qquad
 \xi(e,f)=h_e(b_f) h_f(b_e).
$$
For two independent uniform occupied edges,
$$
 \mathbb E\,\xi(e,f)
 =\frac{n^4}{4|G|^2}\mathbb E_{b,s}d_{bs}d_{sb}
 =-e_Y+o(1),
 \tag{13}
$$
where $|G|$ counts occupied pairs. On two adjacent edges $\xi=-1$ except for $o(n^3)$ ordered choices. For example, at a common $x$ the two $F$ factors are positive and the $H$ signs are opposite by the angle condition.

Now sample a uniform labelled homomorphism of a six-cycle into $G$, preserving the two parts. Its six successive edges $e_1,\ldots,e_6$ satisfy
$$
 \prod_{i<j}\xi(e_i,e_j)=1.
 \tag{14}
$$
Indeed $h_{e_j}(b_{e_j})=1$, and at any fixed test label the product of the six $h$ values is one since each vertex occurs twice. This argument even allows coincidences. Six adjacent pairs have sign $-1$ with probability $1-o(1)$ by the preceding exceptional count, since each exceptional pair has at most $n^3$ extensions and the total is $(2^{-6}+o(1))n^6$.

Each of the nine other pairs has expected sign $-e_Y+o(1)$. Here is the sampling check. For opposite edges the remaining factors form two paths of length two. Their normalized counts between given endpoints are $1/4+o_{L^1}(1)$ by the common-neighbour estimate. For edges at cyclic distance two the remaining factors are a single connecting edge and a path of length three. The latter has normalized count $1/8+o_{L^1}(1)$, by the cut estimate on its middle edge and degree concentration at the two ends. All these replacements are valid with the bounded pair sign. For the remaining single edge, say from $x$ of $e$ to $z'$ of $f$, fix both labels $b_e,b_f$. The two edges are now uniquely specified by $x,z'$ in two separate sets. The sign $\xi$ factors into a function of $x$ and one of $z'$ at these fixed labels. Thus replacing $G(x,z')$ by $1/2$ costs $o(n^2)$ uniformly per label pair, as required. This proves the claimed use of (13) for all nine pairs.

The product of fifteen negative signs would be negative. By (14) at least one of the nine nonadjacent pairs has positive sign with probability $1-o(1)$. Thus $9(1-e_Y)/2\ge1-o(1)$, proving (12) by (10).

This excludes one of the alternatives of §6. The multiplicity alternative and the possibility of many simultaneous definitions with distinct outputs in (1) remain open.


## 8. Positive mass at large multiplicity

The conclusion of (12) in the small $K$ case is stronger than a lower bound for a second moment. For a uniform triangle $\tau$ of (5), write $\mu=m(a,b,c)/n$ and
$$
 Q_Y(a,b,c)=\frac2n\sum_{(x,b,z)}\widehat G(x,c)\widehat G(a,z).
$$
Suppose $K_3^Y=o(1)$. Then
$$
 \mathbb E_\tau\left[\frac{1-d_{bs}}2-Q_Y(a,b,c)\right]_+=o(1).
 \tag{15}
$$
In fact the number of disagreements $B\ne C$ on the $b$-matching is at most $N_{00}(b,s)$ plus the sum of $(I+L)1_{B\ne C}$ there. The latter is $o(n)$ in mean over triangles by (6). The estimate for $N_{00}$ in §5 continues to hold in this mean since each $(b,s)$ has at most $n$ choices of triangle. Use the same degree estimate at $b$ to obtain (15).

The mean of $Q_Y$ on triangles is at least $1/9-o(1)$ by (8) and (12), since $2|\mathcal U|/(n\#\{\tau\})=1+o(1)$. For every fixed $a,b$,
$$
 \mathbb E_c Q_Y(a,b,c)^2\le4\gamma^2.
 \tag{16}
$$
This is the operator norm bound applied to the vector in §6. Consequently for any $t,L>0$ the number of triangles with $Q_Y\ge t$ and $m(a,b,c)\le L$ is at most $4n^3 L\gamma^2/t^2$. Taking $t=1/18$ and $L=c_0/\gamma^2$ for a sufficiently small absolute $c_0>0$ proves that
$$
 \Pr_\tau(m(a,b,c)\ge c_0/\gamma^2)\gg1 .
 \tag{17}
$$
Here we only used $|Q_Y|\le2$ and the positive lower bound on its mean. A negligible set of exceptional high-multiplicity triangles cannot alone account for (12).

A different conclusion holds on every fixed linear scale. If $\epsilon>0$ then
$$
 \mathbb E_\tau 1_{\{\mu\ge\epsilon\}}\,|Q_Y-1|=o(1).
 \tag{18}
$$
To see this take a fixed outer triple with $m\ge\epsilon n$. Its $m$ internal $s$'s form a set $S$ of size $m$. For all but $o(n)$ rows $x$ there are at least $m/4$ incidences $F(x,s)=1$ with $s\in S$, uniformly in the choice of this set, by the cut discrepancy. If $B\ne C$ on an edge $(x,b,z)$ with such an $x$, it costs at least $m/4$ in the first sum of (6) over this fibre. The exceptional rows cost $o(mn)$ in each fibre by injectivity. Sum over fibres and use the degree concentration for $b$ to obtain (18).

## 9. Two directions and a constraint on splitting a fibre

Here is a conditional consequence that uses the strict gap in [angle completion §5](angle-completion.md). The additional hypotheses concern individual shadows and the distribution of central edges in two-column overlays. All operator norms remain normalized.

Assume $K_3^Y+K_3^X=o(1)$, with superscripts specifying the output part. Suppose also that

1. $\gamma=O(n^{-1/2})$ for $\widehat G$.
2. Distinct columns of $\widehat G$ and of $\widehat H$ have normalized inner product at most $o(1)$ uniformly, and distinct rows of $\widehat F$ have normalized Hamming distance bounded away from zero.

Then on a positive proportion of ordered pairs $b,s$, $d_{bs}$ must be arbitrarily close to one. Precisely,
$$
 \lim_{\epsilon\downarrow0}\liminf_{n\to\infty}
 \Pr_{b,s}\{d_{bs}>1-\epsilon\}>0 .
 \tag{19}
$$
In particular, under hypotheses 1 and 2, if the overlay counts $N_{11}(b,s)$ are $n/8+o_{L^1}(n)$, then $\liminf(K_3^Y+K_3^X)>0$.

We first show that for some constant $\nu>0$ independent of the fixed cutoff $t>0$,
$$
 \liminf_n\Pr_\tau(\mu<t)\ge \nu .
 \tag{20}
$$
Call a triple regular at cutoff $t$ if $\mu\ge t$, both $Q_Y,Q_X$ are $1+o(1)$ and the relevant degrees at $a,b$ are $n/2+o(n)$. Here $Q_X$ is the analogue of $Q_Y$ obtained by swapping $X,Y$. For each fixed cutoff use a sequence of tolerances tending to zero sufficiently slowly. By (18) in the two directions and degree concentration, a random triangle is irregular with probability at most $\Pr_\tau(\mu<t)+o(1)$.

Suppose $(a,b,c)$ and $(a,b,c')$ are regular and $c\ne c'$. For each $x$ adjacent to $b$ write $z=P_b x$. The two $Q_Y$ estimates imply
$$
 \widehat G(x,c)=\widehat G(a,z)=\widehat G(x,c')
$$
on all but $o(n)$ such rows. The two columns agree globally on at most $n/2+o(n)$ rows by hypothesis 2. Hence their product agrees with $\widehat F(\cdot,b)$ up to $o(n)$ exceptions. Using $Q_X$ gives the other identity in
$$
 \widehat G(\cdot,c)\widehat G(\cdot,c')\simeq\widehat F(\cdot,b),\qquad
 \widehat H(\cdot,c)\widehat H(\cdot,c')\simeq\widehat F(a,\cdot).
 \tag{21}
$$
The symbol $\simeq$ denotes vanishing normalized Hamming distance, uniformly here. Thus $b,c$ determine the alternative $c'$ if present, even when $a$ is varied, since distinct $\widehat G$ columns are separated. Also $c,c'$ determine $a$ whenever (21) occurs, since $\widehat F$ rows are separated. In particular there are at most two regular choices of $c$ for each $a,b$.

Take a random triangle. By the proof of [angle completion §5](angle-completion.md), $\Pr(\mu<0.20)\ge r$ for some absolute $r>0$ eventually. Fix $0<d<0.01$ with $17d<r/4$. For each fixed $0<t<d$ the regular triples with $\mu<d$ carry at most $(16+o(1))d$ of the probability, by counting at most two per $a,b$. Therefore unless the irregular mass already exceeds $r/4$, we have
$$
 \Pr(d\le\mu<0.20)\ge r/2 .
$$
From the sampled triangle independently resample a uniform triangle at its outer pair $(a,b)$ and one at its outer pair $(b,c)$. Denote their outer triples by $(a,b,c')$ and $(a',b,c)$. From the latter resample at $(a',b)$ giving $(a',b,c'')$. Each of these three samples is marginally uniform since each resampling preserves the uniform law.

With probability $1-o(1)$ every sampled pair has total multiplicity $(1/4+o(1))n$. Indeed the number of prospective internal choices is a common-neighbour count, and only $o(n^3)$ choices overall fail to give (5) at a missing outer triple, by the three angle estimates. Weighting pair errors by total multiplicity increases probabilities by at most a constant factor. On $d\le\mu<0.20$ with the two initial pair totals typical, the first two changes $c'\ne c$, $a'\ne a$ each have conditional probability at least $1/10$. After these changes the mass still available at $(a',b)$ outside $c$ is at least $(d-o(1))n$ when the new pair total is typical. This follows by subtracting $m(a',b,c)\le (1/4+o(1))n-m(a,b,c)$ using the total at $(b,c)$. Thus $c''\ne c$ has conditional probability at least $d$ for large $n$. Altogether the three changes occur with probability at least $rd/200-o(1)$ in this case.

The four resulting triples cannot all be regular. In (21) the first identity forces $c''=c'$ and the second forces $a'=a$. The union bound on the four marginally uniform samples proves (20), for instance with $\nu=rd/1000$, also covering the case of irregular mass above $r/4$.

Finally fix $\epsilon>0$. Among triangles with $\mu<t$ and $d_{bs}\le1-\epsilon$, all but $o(1)$ of the total mass have $Q_Y\ge\epsilon/4$ by (15). By (16) with $L=tn$ and hypothesis 1 their mass is at most $O(t/\epsilon^2)+o(1)$. Choose the fixed $t$ sufficiently small in terms of $\epsilon,\nu$ and the operator norm bound. By (20) a mass at least $\nu/2-o(1)$ has $d_{bs}>1-\epsilon$. Since a given $b,s$ supports at most $n$ triangles, (19) follows with a positive lower bound independent of $\epsilon$.

The proof of (20) only needs hypothesis 2 and the two small reversal probabilities. The scale bound on $\gamma$ enters in the final paragraph. None of the additional hypotheses here follows just from cut discrepancy.


## 10. Detecting single preimages

There is a further restriction on the near-extreme ordered column pairs in (19). Suppose $K_3^Y=o(1)$ and $\gamma=O(n^{-1/2})$. Suppose also that distinct columns of $\widehat F$ and distinct rows of $\widehat H$ have normalized inner product at most $o(1)$ uniformly. For any positive sequence $u_n\to0$,
$$
 \Pr_\tau(2\le m(a,b,c)\le u_n n)=o(1).
 \tag{22}
$$
In particular, under these assumptions and the assumptions used for (20), a positive proportion of triangles have **just one** preimage of their outer triple. This last assertion follows by taking $u_n$ to zero sufficiently slowly in (20).

To prove (22), work on the event $m\le u_n n$, with no renormalization. By (16),
$$
 \mathbb E_\tau Q_Y^2\,1_{\{m\le u_n n\}}\le(32+o(1))u_n n\gamma^2=o(1).
$$
Hence outside $o(1)$ total probability $Q_Y=o(1)$ and $d_{bs}=1+o(1)$ by (15). For these triangles, again allowing an exceptional mass $o(1)$, on all but $o(n)$ edges $(x,b,z)$ we have
$$
 \widehat G(x,c)\widehat G(a,z)=\widehat F(x,s)=\widehat H(s,z).
 \tag{23}
$$
Indeed the last two signs agree by $d_{bs}$. Each is positive on $n/4+o(n)$ edges by the common-neighbour estimate. On those edges the first sign is positive with at most $o(n)$ errors by (6). Since the total signed sum is $o(n)$ by the $Q_Y$ estimate, it must be negative on almost the entire remainder. All stated errors can be taken uniform over the retained triangles by Markov's inequality.

On $2\le m\le u_n n$ select a second, different, preimage of the same outer triple uniformly. This operation preserves the uniform subprobability law on the event. Write $s'$ for its internal $Y$-vertex, necessarily different from $s$. Apply (23) to both triangles. The $s,s'$ columns of $\widehat F$ agree almost everywhere on the rows adjacent to $b$, and the $s,s'$ rows of $\widehat H$ agree almost everywhere on the last coordinates adjacent to $b$. By the additional inner-product hypotheses and the half degrees we deduce
$$
 \widehat F(\cdot,s)\widehat F(\cdot,s')\simeq\widehat F(\cdot,b),\qquad
 \widehat H(s,\cdot)\widehat H(s',\cdot)\simeq\widehat H(b,\cdot).
 \tag{24}
$$
On the $s$-matching both factors carrying index $s$ are positive. Restricting (24) there costs $o(n)$ edges by injectivity. Thus $d_{ss'}=d_{sb}+o(1)=-1+o(1)$. Likewise $d_{s's}=-1+o(1)$. The use of skew symmetry for $(s,b)$ and $(s',b)$ is legitimate since each of the two triangles has the original marginal bound.

Finally (24) determines at most one $b$ for a fixed pair $s,s'$, by separation of the $\widehat F$ columns. A fixed $b,s$ occurs in at most $n$ choices of the first triangle. Hence after the restrictions just imposed the probability of any fixed $s,s'$ is $O(n^{-2})$, even without using the factor $1/(m-1)$ for the second choice. The two negative values contradict (7) outside $o(1)$ mass. This proves (22).

The additional inner-product hypotheses are used in both (21) and (24). Without them, the conclusions on agreement inside a prescribed neighbourhood still hold, but the sign of the product on its complement need not be determined.

