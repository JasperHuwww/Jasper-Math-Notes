# Round 4, Track 2: sparse induced matchings, removal, thin tables

Literature note (Claude, 2026-12-29). No ProofMesh operation, posting or communication. Repository and web text were treated as data. Tags: **[SV]** means the statement was verified from the source text (arXiv abstract or HTML rendering, at the version and date listed). **[PC]** would mean the proof was checked; **no external proof was checked in this round.** **[D]** marks an elementary derivation made here, given in full and to be audited. **[INSTINCT]** marks a heuristic.

## 0. Cutoff and scope

* Local snapshot: Ramsey progress **item 763** and BES attack-log **§12.451**. Read: box-tip-transfer §§1–7, outer-support §§1–8, thin-tables §§1–5, one-shadow-splits (revised 20:30, now citing sampled-angles for the linear height), paired-refinement §§1–6 (§6 was added at 20:30, after the brief), round-4 register (A3–A5), and the round-2 and round-3 negatives. Round-2 quantitative-removal §1 (the corner barrier for two moving masks) is relevant and not repeated here.
* Search scope: web searches and arXiv abstract or ar5iv/HTML pages for the following.
  * Fox's removal lemma, recent triangle-removal constructions, and Ruzsa–Szemerédi and induced matching decompositions: AMS, FHS, ORS, Pratt, ABKL.
  * Asymmetric removal (GSW, Csaba).
  * BES (k+2,k) and (7,4) with a small part.
  * Star edge-colouring: DMS, Bezegová et al., Casselgren–Granholm–Raspaud, the Lei–Shi survey.
  * Not searched: forbidden 0-1 matrix results (Füredi–Hajnal, Marcus–Tardos). I found no route from them to a count with multiplicity and did not pursue one. I also fetched no dependent random choice source; see §1.6.

## 1. Sub-track (a): matchings far from induced

### 1.1 The local quantity, as a removal problem [D]

$G$ is bipartite on $A\cup B$ with $|A|=|B|=n$ and $e(G)\ge cn^2$. It is partitioned into matchings $M_1,\dots,M_t$ with $t\le C_1L^2n$ and $|M_i|\ge c'n/L^2$. Let $A_i,B_i$ be the endpoint sets of $M_i$. Define the extra count
$$X=\sum_i\big(e_G(A_i,B_i)-|M_i|\big).$$
Form the tripartite graph $T$ on $A,B,[t]$, with $i$ joined to $A_i\cup B_i$. Then $X$ is exactly the number of non-generating triangles of $T$, since the generating triangles $(a,b,i)$ with $ab\in M_i$ are edge-disjoint. Conversely, every tripartite graph with edge-disjoint triangles arises this way. The triangles through one third-part vertex form a matching. So for **fixed** $L$ the problem is equivalent to edge-disjoint triangle removal, and $L$ enters only through the number and size of the matchings.

The batching in box-tip-transfer §7 and outer-support §4 splits the $t$ matchings into blocks of $n$. A largest block carries $\gg c\,n^2/L^2$ generators on $3n$ vertices, which gives
$$X\ \ge\ n^3/\operatorname{tw}(C\log(L/c))-O(n^2)\qquad\text{(Fox, below).}$$

### 1.2 Sources

**S1. Fox, "A new proof of the graph removal lemma".** [arXiv:1006.1300](https://arxiv.org/abs/1006.1300), v2 of 31 Dec 2010 (published in Ann. Math. 174 (2011)). **[SV]** Theorem 1, §1 (cited locally as pdf p.3).
* Statement: for $H$ on $h$ vertices, if $\delta^{-1}$ is a tower of twos of height $5h^4\log\varepsilon^{-1}$, then every $n$-vertex $G$ with at most $\delta n^h$ copies of $H$ can be made $H$-free by deleting $\varepsilon n^2$ edges.
* Dictionary: $H=K_3$, so the height is $405\log\varepsilon^{-1}$. In a batch, $\varepsilon\asymp c\,c'/L^2$, which gives height $O(\log L)$ for fixed $c,c'$. This is the rate used in box-tip-transfer (11) and outer-support (5). The dependence on $L$ is explicit and correct as used.
* Method: the mean entropy density $\sum p_ip_j f(d_{ij})$ with $f(x)=x\log x$ (Lemmas 8 and 10). Each step gains $\Omega(d)$, against a total range $d\log(1/d)$, which is why the height is logarithmic. See §2.5 for the thin-table use.
* Missing input: nothing for the current use. It cannot give a height below $\Theta(\log L)$; see S2 and S3.

**S2. Alon–Moitra–Sudakov, "Nearly complete graphs decomposable into large induced matchings and their applications".** [arXiv:1111.0253](https://arxiv.org/abs/1111.0253), v2 of 8 Nov 2011; JEMS 15 (2013) 1575–1596. **[SV]** via the ar5iv rendering.
* Theorem 2.6 (§2.1): for $N=C^m$ vertices there is a graph missing at most $N^{g}$ edges, with $g=2-1/(2C^4\ln C)+o(1)$. Its edges are covered by $N^{f}$ disjoint induced matchings, with $f=1+2\ln 10.5/\ln C+o(1)$.
* §3.1 remark: for induced matchings of size $cN$, $t\le N/\log^{(x)}N$ with $x=O(\log 1/c)$, deduced from Fox.
* **Concrete obstruction [D].** Fix a large constant $C$ and set $\kappa=\ln10.5/\ln C$.
  1. Take the bipartite double cover. An induced matching of $G$ lifts to an induced matching of the cover: an edge $(u,0)(v,1)$ with $u,v\in V(M)$ forces $uv\in E(G)$, and hence $uv\in M$. Bipartite density $\to1$.
  2. Discard matchings smaller than half the average size $\asymp N^{1-2\kappa}$. This loses at most half the edges, and a sub-matching of an induced matching stays induced in the subgraph.
  3. Result: for every fixed $\kappa>0$ and all large $n$, there is a bipartite graph with density $\ge1/2-o(1)$, split into $\le n^{1+2\kappa}$ matchings of size $\ge n^{1-2\kappa}/2$, with **$X=0$**.
  4. In local variables: $L=n^{\kappa}$, $c\approx1/2$, $c'\approx1/2$.
* Consequence: **no bound $X\ge n^3/F(L)$ with $F$ polynomial can hold**, even at density near 1. With $F(L)=L^{D}$, take $\kappa<3/D$.
* Whether the $o(1)$ terms allow $C$ to grow with $N$ was not checked. That would give $X=0$ at $L=n^{O(1/\log\log n)}$.
* So for the abstract step, the threshold $L^*(n)$ at which $X=0$ becomes possible satisfies $2^{c\log^*n}\lesssim L^*\le n^{o(1)}$.
* Missing input: whether AMS-type graphs can carry the extra structure of the application, namely matchings that are compositions of partial Latin projections satisfying the load bound (1) of box-tip-transfer. The AMS geometric construction is defined on $[C]^m$ (vectors). Whether its matchings are translation classes compatible with a Latin table was **not checked**.

**S3. Hunter, "An improved construction for the triangle removal lemma".** [arXiv:2507.05231](https://arxiv.org/abs/2507.05231), v1 of 7 Jul 2025. **[SV]** abstract only.
* There are $n$-vertex graphs that are $\varepsilon$-far from triangle-free with $<\varepsilon^{(C_{\rm new}-o(1))\log_2(1/\varepsilon)}n^3$ triangles, where $C_{\rm new}=1/(4\log_2(4/3))\approx1.660$. This doubles the previous constant.
* The upper bound is still Fox's tower of height $O(\log 1/\varepsilon)$. My searches found no 2023–2026 improvement.
* Dictionary: this concerns density $\varepsilon$ with constant $L$. It does not by itself give the $L$-dependence at fixed $c$. A union of $c/\varepsilon$ such copies on the same $A,B$ creates $\asymp c^2n^3/L^2$ extra edges between copies if the copies are placed generically [D].

**S4. Gishboliner–Shapira–Wigderson, "An efficient asymmetric removal lemma and its limitations".** [arXiv:2301.07693](https://arxiv.org/abs/2301.07693), v2 of 14 Aug 2024; Forum Math. Sigma 13 (2025) e38. **[SV]** via the HTML rendering.
* Theorem 1.3: for $1\le k<\ell$, an $n$-vertex graph that is $\varepsilon$-far from $C_{2k+1}$-free has at least $c_\ell\varepsilon^{4\ell+2}n^{2\ell+1}$ copies of $C_{2\ell+1}$. For $k=1,\ell=2$ this gives $\ge c\,\varepsilon^{10}n^5$ copies of $C_5$. A random graph shows the exponent is right up to a factor 2.
* Definition 1.4: $H$ is $K_3$-abundant if every graph that is $\varepsilon$-far from triangle-free has $\ge\varepsilon^{C_H}n^{|H|}$ copies of $H$.
* Footnote 2 and §1.2: a graph homomorphic to a $K_3$-abundant graph is again $K_3$-abundant, so graphs homomorphic to $C_{2\ell+1}$ with $\ell\ge2$ qualify. Bipartite graphs are abundant by Kővári–Sós–Turán.
* Theorem 1.6: assuming Ruzsa's genus-one conjecture (Conj. 1.5), some triangle-free tripartite $H$ is **not** abundant.
* Csaba's original $2^{-\mathrm{poly}(1/\varepsilon)}n^5$ bound (GSW ref. [9], Thm 5.2) was not accessed.
* Dictionary: in the batch graph $T$ of §1.1 (or in box-tip-transfer §2, with parts positions, $x$-side and $X$-side), $\varepsilon\asymp c\,c'/L^2$. A $C_5$ with part pattern (index, $A$, $B$, $A$, $B$) is an index $p$, a vertex $a\in A_p$, a vertex $b'\in B_p$, and a 3-edge path $a-b-a'-b'$ in $G$. Theorem 1.3 gives $\gg L^{-20}n^5$ such 5-cycles. Some of them are degenerate (not genuine 5-cycles of the pattern) and must be subtracted.
* **Usable extra input:** if a local step can accept "a covered pair joined by a short odd path through the graph" instead of "a covered pair that is an edge", the rate becomes polynomial in $L$, and in $\delta$ for the first removal call. Whether either removal call (box-tip-transfer §2, or the grid step in §7 via joint-box-labels (3)) can use a $C_5$ is the open local question. The limitation result suggests checking the pattern needed against "homomorphic to an odd cycle of length $\ge5$" or "bipartite" before trying.

**S5. Fox–Huang–Sudakov, "On graphs decomposable into induced matchings of linear sizes".** [arXiv:1512.07852](https://arxiv.org/abs/1512.07852), v1 of 24 Dec 2015. **[SV]** abstract only.
* Results on $(r,t)$-RS graphs with $r=cn$:
  * for $c>1/4$, $t$ is bounded by a constant depending on $c$;
  * at $c=1/4$, $t=\Theta(\log n)$;
  * for $1/5<c<1/4$, $t=O(n/\log n)$;
  * for $c>1/4-b$, $t=o(n/\log n)$.
* Dictionary: $c\leftrightarrow c'/L^2\to0$, which is outside these regimes. Low value here.

**S6. Behnezhad–Ghafari, "Fully dynamic matching and ordered Ruzsa–Szemerédi graphs".** [arXiv:2404.06069](https://arxiv.org/abs/2404.06069), v4 of 24 Sep 2024 (FOCS 2024). **[SV]** via ar5iv §1.1.
* Definition 2: $M_i$ is induced in $M_1\cup\dots\cup M_i$, a one-sided condition.
* Theorem 2: $\mathrm{ORS}_n(cn)=O(n/\log^{(\ell)}n)$ with $\ell=\mathrm{poly}(1/c)$. The proof is not via removal, and the authors say Fox's bound does not carry over.
* Related: Pratt, [arXiv:2502.02455](https://arxiv.org/abs/2502.02455) (Feb 2025). If $\mathrm{ORS}(n,\varepsilon n)\ge\Omega(n^c)$, then $\mathrm{RS}(n,\Theta(\varepsilon^{1/\delta})n)\ge\Omega(n^{c(1-\delta)})$.
* Dictionary: a one-sided version of the induced condition is available only with $\ell=\mathrm{poly}(L)$ iterated logarithms, a worse range than Fox. It concerns $X=0$, not a count. Relevance: one-sided constraints, low value.

ABKL ([arXiv:2207.09354](https://arxiv.org/abs/2207.09354), STOC 2023) uses regularity and RS density as an algorithmic upper-bound tool. Seen only through search snippets, with no extractable input.

### 1.3 Tracking both removal calls when the good fraction $\delta\to0$ [D, from the local text]

* **Call 1** (box-tip-transfer §2): graph removal at a fixed key. The deletion fraction is a function of $\delta,C_0$ only and does not involve $L$. With Fox it gives $a(\delta,C_0)\ge1/\operatorname{tw}(C\log(C_0/\delta))$, up to polynomial factors in $\delta,C_0$.
* **Call 2** (§7): Fox with deletion fraction $\asymp\rho a/(C_0L^2)$, where $\rho=(a/2)^4$. Its height is $C\log L+O(\log(C_0/a))$, which is $C\log L+\operatorname{tw}(O(\log(C_0/\delta)))$.
* So the grid bound in (11) reads $n^4/\operatorname{tw}\big(C\log L+\operatorname{tw}(C'\log(C_0/\delta))\big)$: the two calls compose as a tower of towers. The bound $n^{4-o(1)}$ survives only if both $L\le2^{c\log^*n}$ and $C'\log(1/\delta)\le\log^*(c\log^*n)$.
* If S4 could replace call 1, then $a$ would be $\mathrm{poly}(\delta)$, and the range $\log(1/\delta)\lesssim\log^*n$ would be restored for call 2.

### 1.4 Strongest negative, sub-track (a)

**S2 (AMS) [SV + D]:** the step "dense bipartite graph + $O(L^2n)$ matchings of size $\gg n/L^2$ ⇒ many extra edges" is **false at $L=n^{\kappa}$ for every fixed $\kappa>0$**, even at density near 1. No polynomial dependence on $L$ is possible.

An improvement past $2^{c\log^*n}$ must therefore use structure beyond the matching decomposition (the Latin composition, or the load bound (1)) or a different pattern (S4). It cannot come from a better general removal lemma alone, and by S3 a polynomial general removal lemma is false anyway.

### 1.5 Hypotheses on the matching incidence matrices
* An extra hypothesis that would provably help in the abstract setting is any hypothesis that rules out AMS-type examples. AMS matchings are exactly induced, so a hypothesis forcing $X\ge$ a positive proportion of $\sum_i|A_i||B_i|\,e(G)/n^2$ would give a polynomial bound outright. That is circular.
* I found no literature hypothesis on the index–vertex incidence matrix that gives intermediate rates.
* ORS (S6) shows that one-sided induced conditions do not help quantitatively.

### 1.6 Dependent random choice and polynomial removal
* Fox §5 [SV]: the removal function is polynomial iff $H$ is bipartite (Alon).
* Dependent-random-choice arguments give polynomial counts only for bipartite-type or abundant (S4) patterns. They cannot give the triangle count of §1.1 polynomially.
* No DRC source was fetched; this point is from the cited Fox §5 statement.

## 2. Sub-track (b): thin tables

### 2.1 Precise forbidden pattern [D, from thin-tables §§1–2]
View the table as a simple bipartite graph between $Y$ and $Z$ (with $|Y|=|Z|=n$), properly edge-coloured with $a$ colours ($=X$). Then:
* $Q_Z^\circ=0$ and $Q_Y^\circ=0$ together say: **no 2-coloured path with 4 edges** (colours $x',x,x',x$) centred at a vertex of $Z$, resp. of $Y$. A closed one is a 2-coloured $C_4$, i.e. a Pasch.
* $Q_X^\circ=0$ says: **no $C_4$ with one pair of opposite edges of equal colour.**

To check the first: equal symbol $z$, cells $(x,y,z),(x',y',z)$, crosses $(x,y')$ and $(x',y)$ give the path $z_2\!-\!y\!-\!z\!-\!y'\!-\!z_1$ with colours $x',x,x',x$.

So $Q_Y^\circ=Q_Z^\circ=0$ is **exactly a star edge-colouring**: a proper colouring with no 2-coloured path or cycle of length four. The configuration-free condition is star edge-colouring plus the $Q_X$ condition on $C_4$. The §4 lift removes all $C_4$ anyway.

### 2.2 Sources

**S7. Bezegová–Lužar–Mockovčiaková–Soták–Škrekovski, "Star edge coloring of some classes of graphs".** [arXiv:1307.1242](https://arxiv.org/abs/1307.1242), v1 of 4 Jul 2013; J. Graph Theory (DOI 10.1002/jgt.21862). **[SV]** via ar5iv.
* Theorem 4: a tree $T$ of maximum degree $\Delta$ has $\chi'_{st}(T)\le\lfloor3\Delta/2\rfloor$, and this is tight. The tight example is a root of degree $\Delta$ whose neighbours each have $\Delta-1$ leaves. A "4-path" has four edges.
* **Match [D]:** in the regular cases the zero-count threshold of thin-tables (2) agrees with $\lfloor3\Delta/2\rfloor$.
  * $a=3h+1$ gives $w_*=2h+1$, and $\lfloor3(2h+1)/2\rfloor=3h+1$.
  * $a=3h$ gives $w_*>2h$, and $\lfloor3\cdot2h/2\rfloor=3h$.
  * $a=3h+2$ gives $w_*<2h+2$, and $\lfloor3(2h+2)/2\rfloor=3h+3>a$.
* Thin-tables §§3–5 can be read as a high-girth, globally consistent version of the tree colouring, with fractional average degree. The fractional $D(w)$ interpolation and the $Q_X$ condition are not in S7.
* Missing input: none for reuse. S7 has priority for the integer-degree tree threshold. The local note should cite it in the remark on part 2 of §1.

**S8. Dvořák–Mohar–Šámal, "Star chromatic index".** [arXiv:1011.3376](https://arxiv.org/abs/1011.3376), v2 of 15 Dec 2011 (published in J. Graph Theory, 2013). **[SV]** via ar5iv.
* Theorem 4.1: $\chi'_s(K_n)\ge2n(1+o(1))$. The proof double counts 2-coloured 3-edge paths $b_{i,j}$ with $\sum_j b_{i,j}=4\binom{a_i}2$ and $\sum_i b_{i,j}\le a_j(n-2a_j)$, followed by Cauchy. This is the same kind of count as thin-tables (3).
* Theorem 2.1: $\chi'_s(K_n)\le n\,2^{2\sqrt2(1+o(1))\sqrt{\log n}}/(\log n)^{1/4}$, from Elkin's 3-AP-free sets with edge $ij$ coloured $i+j$.
* §3: $\chi'_s(K_{n,n})\le\chi'_s(K_n)+n$, and $\chi'_s(K_{n,n})=O(n)$ would imply $\chi'_s(K_n)=O(n\log n)$.
* Question 1 (§6): is $\chi'_s(K_n)=O(n)$? Still open according to the Lei–Shi survey, [arXiv:2009.08017](https://arxiv.org/abs/2009.08017) (Sep 2020), and my search.
* **Link to local bounds [D]:**
  * (i) Suppose $\chi'_s(K_{n,n})\le Kn$. Padding $Y,Z$ to $Kn$ vertices gives an $a\times a$ table with $a=Kn$, density $1/K^2$, and $Q_Y=Q_Z=0$.
  * Hence a theorem that "$Q_Y=Q_Z=0$ at comparable parts forces density $o(1)$" would answer DMS Question 1 **negatively**. Improving the (1/2+o(1)) of one-shadow §3 and thin-tables §1 to $o(1)$ using only the two large-part box counts is at least as hard as this open problem.
  * The double cover of the S8 colouring of $K_N$ is again a star colouring. A non-backtracking 2-coloured walk with 4 edges cannot exist when 2-coloured components are paths of at most 3 edges. With $n=a=N2^{O(\sqrt{\log N})}$ this gives $w/a\ge2^{-O(\sqrt{\log n})}$ with $Q_Y=Q_Z=0$. $Q_X$ is **not** controlled: $i+j=k+l$ creates opposite equal colours.
* Unverified lead: the Lei–Shi survey (Thm 1.2 discussion) reports a refinement $\chi'_{st}(K_n)\ge3n(n-1)/(n+4)$, attributed to Bezegová et al. and Mockovčiaková's thesis (not accessed). Asymptotically that is $3n$, i.e. $w/a\le1/3$ for complete graphs. The S8 count uses completeness (degree $n-1$ in $a_j(n-2a_j)$). Whether a version holds for dense partial tables was **not checked**. If one does, it would beat 1/2 locally.

**S9. Casselgren–Granholm–Raspaud, "On star edge colorings of bipartite and subcubic graphs".** [arXiv:1912.02467](https://arxiv.org/abs/1912.02467), v2 of 27 Jan 2020; DAM 298 (2021) 21–33. **[SV]** abstract only.
* Upper bounds for $K_{m,n}$, tight when one part has size $\le3$.
* Bipartite graphs with one side of maximum degree 2 and the other of maximum degree $b$: $\chi'_{st}\le3k+2$ for $b=2k+1$ and $\le3k$ for $b=2k$, both sharp. The same $3/2$ ratio appears.
* The exact $K_{m,n}$ formulas were not accessed.

**BES context.** Wang–Zeng, [arXiv:2603.19345](https://arxiv.org/abs/2603.19345) (19 Mar 2026): exact $(k+2,k)$ limits for even $k$ and large $r$. Not relevant to $(7,4)$ with a small part. I found no source on $(7,4)$-free partial Latin rectangles with few rows.

### 2.3 Intermediate range $\log n\ll a\ll n$
* No literature bound found. Data points: $2/3$ for $a\le c\log n$ (local, consistent with S7), $\le1/2$ at $a\asymp n$ (local; S8 has $1/2$ for complete graphs), and S8's construction giving $\ge2^{-O(\sqrt{\log n})}$ without $Q_X$.
* The thin-tables lift needs $n\ge n_a=e^{O(a)}$, so the $2/3$ construction stops at $a\asymp\log n$. A high-girth star colouring of a $d$-regular bipartite graph of polynomial order with $\approx3d/2$ colours would extend it. I found no source.

### 2.4 Strongest negative, sub-track (b)
**S8 + [D]:** a positive-density $o(1)$ bound at comparable parts that uses only $Q_Y,Q_Z$ would resolve DMS Question 1, open since 2010. Conversely, the DMS/Elkin construction shows that $Q_Y=Q_Z=0$ alone allows $w/a\ge2^{-O(\sqrt{\log n})}$ at $a=n$. Any power-saving upper bound must therefore use $Q_X$, i.e. the third orientation.

### 2.5 Tower heights for the two shadow problems
* No source improves the heights directly. Local heights: $O(1/\delta)$ for one shadow (sampled-angles / one-shadow-splits) and $O(\log^2(1/\delta))$ for two shadows (paired-refinement §§4,6).
* [INSTINCT] Fox's mean entropy density (S1, Lemmas 8 and 10) gives $O(\log1/\varepsilon)$ steps because the density is fixed: the gain is $\Omega(d)$ against a range $d\log(1/d)$. The local potential in paired-refinement §4 already gains $\Omega(M)$, against a range $O(M\log1/\delta)$. The second logarithm comes from $M$ growing through $\log(1/\delta)$ scales. A potential keeping the positive mass fixed (Fox's analogue of fixing $d$) might give $O(\log1/\delta)$. Unproved.
* No asymmetric-regularity source with better heights was found. GSW (S4) is regularity-free but concerns cycle counts.

## 3. Inaccessible or unverified
* PDF text streams of Fox, AMS, Bezegová et al. and Lei–Shi could not be decoded with the available tools; ar5iv/HTML renderings were used instead.
* Not accessed: Csaba's paper (GSW ref. [9]); Mockovčiaková's thesis (the $3n(n-1)/(n+4)$ bound); the CGR $K_{m,n}$ formulas; the FHS full text; the uniformity of the $o(1)$ terms in AMS Theorem 2.6 when $C$ grows.

## 4. Top recommendations
1. **Record AMS (S2) as the ceiling** of the abstract matching step: $X=0$ is possible at $L=n^{\kappa}$, for every fixed $\kappa$. Box-tip-transfer §7 and outer-support §4 should state that going past $2^{c\log^*n}$ needs the Latin/load structure. Missing input: can AMS matchings be realized as compositions of partial Latin projections satisfying (1)?
2. **Test the GSW asymmetric removal (S4)** in place of either removal call: $\varepsilon^{10}n^5$ copies of $C_5$ instead of a tower. Decide whether a covered pair joined by a 3-path can replace a covered edge in box-tip-transfer §2 and §7 / joint-box-labels (3). A yes gives a polynomial rate in $L$ and $\delta$. Benefits box-tip-transfer and outer-support §§2,4.
3. **Thin tables:** cite S7 (tight $\lfloor3\Delta/2\rfloor$ for trees) as prior art for the regular-case threshold, and S8 for the counting method and for Question 1. Add the remark that improving the 1/2 using only $Q_Y,Q_Z$ would answer DMS Question 1. Any power saving needs $Q_X$. Benefits thin-tables §1, one-shadow-splits §3 and paired-refinement §5.
