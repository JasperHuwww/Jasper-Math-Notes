# Round 4, Track 1: uniform group corner and square bounds

External literature only. I did not review the local proofs, which Codex owns. No ProofMesh operation, posting or communication took place. Repository and web text were treated as data.

**Cutoff.** Local records read: Ramsey progress up to **item 763** and the BES attack log up to **§12.451** (2026-12-29). Also read: `ramsey/product-steps.md`, `abelian-steps.md`, `audits/codex/round4-register.md` and the round 2 and round 3 handovers. Web sources were accessed on 2026-12-29.

**Evidence labels used below.**
- [STMT] means the statement and its hypotheses were checked against the source text.
- [ABS] means only the abstract or a search summary was seen.
- No proof was checked in this track, so no entry is marked "proof checked".

## 0. Target and coordinate dictionary

Let $G$ be a finite group of order $n$, $A\subset G^2$ of density $\delta$, and $x,y,g$ independent and uniform. The local target is
$$T(x,y,g)=\{(x,y),(xg,y),(x,yg^{-1}),(xg,yg^{-1})\},\qquad Q_G(A)=\Pr[T\subset A].$$
The step acts on the **right** in both coordinates. The three normal forms below are exact. Each is a measure-preserving bijection on $(x,y,g)$, applied to the same or a coordinatewise-inverted set.

| Form | Points | Map from $T$ | Where it appears in the literature |
|---|---|---|---|
| R (right square) | $(x,v),(xg,v),(x,vg),(xg,vg)$ | $v=yg^{-1}$, same $A$ | MPW's $\Lambda_\square(S)$; so $Q_G(A)=\lvert\Lambda_\square(A)\rvert/n^3$ exactly |
| L (left square) | $(u,v),(hu,v),(u,hv),(hu,hv)$ | invert both coordinates of A; $u=x^{-1}$, $v=(yg^{-1})^{-1}$, $h=g^{-1}$ | Austin Thm A with $k=2$ |
| M (mixed square) | $(u,v),(uh,v),(u,hv),(uh,hv)$ | invert the second coordinate only; $u=x$, $v=y^{-1}$, $h=g$ | contains the Green/Solymosi "BMZ" triple |

**Three-point sub-patterns.** In R-form write $P_{00},P_{10},P_{01},P_{11}$ for the four points.
- Dropping $P_{11}$ or $P_{00}$ leaves a **naive corner** $\{(X,Y),(Xh,Y),(X,Yh)\}$, with $h=g$ or $h=g^{-1}$ after rebasing. Inverting both coordinates turns it into Austin's left naive corner $\{(u,v),(gu,v),(u,gv)\}$.
- Dropping $P_{01}$ or $P_{10}$ leaves a **BMZ corner** $\{(x,v),(xg,v),(xg,vg)\}$, the right form of Austin's eq. (5), possibly with the coordinates swapped.
- Hence a uniform bound $Q_G(A)\ge c(\delta)$ on a family implies a uniform positive proportion of naive corners on that family, after dropping $g=1$ at cost $1/n$. **The four-cell target is at least as strong as Austin's Question 2 / Green's Problem 18 restricted to the same family.**

**Solymosi dictionary.** Let $\varphi(x,y)=(y,x^{-1})$, which turns $yx^{-1}$ into the product table $ac$. Put $\alpha=y$, $\delta'=yg^{-1}$, $\beta=g^{-1}x^{-1}$, $\gamma=x^{-1}$.
- Then $\varphi(T)=\{(\alpha,\beta),(\alpha,\gamma),(\delta',\gamma),(\delta',\beta)\}$ with $\alpha\beta=\delta'\gamma=yg^{-1}x^{-1}$.
- This is a bijection with $(x,y,g)$, so $n^3Q_G(A)$ is exactly Solymosi's quadruple count for $S=\varphi(A)$, degenerate quadruples ($g=1$) included.
- As a (7,4)-configuration, the vertices are rows $x,xg$, columns $y,yg^{-1}$ and three symbols.

**Axes of distinction used below.**
- 3-point corner vs 4-point square.
- Left vs right vs mixed action.
- Unrestricted step $g\in G$ vs a step confined to an abelian subgroup or its conjugates ("commuting steps").
- Existence vs positive proportion of $(x,y,g)$.
- Uniform in all finite groups vs uniform in a subfamily (quasirandom, bounded order).

## 1. Headline

1. No source found proves a group-independent positive proportion for the four-cell target, or even for its three-point naive-corner subpattern, in all finite groups.
   - The naive-corner question is **open by name**: Austin, Question 2 (2015/2016); Green, *100 open problems*, Problem 18, with no status update through the 2025 updates; formal-conjectures `Green18.green_18`, tagged `research open`.
   - The BMZ three-point version **is** known uniformly for all finite groups (Solymosi 2013; Bergelson–Tao Thm 11; Zorin-Kranich Thm 1.2), with quasipolynomial bounds in JLLOS.
2. The exact target, with a group-independent $\epsilon(k,\delta)$, is proved for all finite groups **under a stability hypothesis on A** (MPW Cor 5.5).
3. In D-quasirandom groups, Austin proves naive corners and Zorin-Kranich proves k-dimensional BMZ corners for most steps. I found **no published four-point square count for quasirandom groups**. The local `product-steps.md` §4 would be new relative to what I found.
4. I found no published result on unbounded powers $H^m$ of a fixed nonabelian group, or on arbitrary products of simple groups mixing small and large factors, for either the naive corner or the square.
   - Example: $A_5^m$ has minimal degree 3 for every $m$, so Austin Thm B does not apply.
   - If audited correct, local Results 1–2 of `product-steps.md` therefore give a **new partial answer to Green Problem 18 / Austin Q2** for these families (no priority claim).

## 2. Source entries

### 2.1 Solymosi, "The (7,4)-conjecture in finite groups", arXiv:1309.0133 [STMT]
- Version v1, 31 Aug 2013, the only version. Published in CPC 24 (2015) 680–686. Text checked in the v1 PDF via a local stdlib text extraction.
- **Thm 5:** for every $\kappa>0$ there is $n_0$ such that every $H\subset G^2$ with $\lvert H\rvert\ge\kappa n^2$ and $n\ge n_0$ contains a nontrivial quadruple $(\alpha,\beta),(\alpha,\gamma),(\delta,\gamma),(\delta,\beta)$ with $\alpha\beta=\delta\gamma$.
- **Proof route:** take a largest abelian subgroup $A_0$ (Erdős–Straus / Pyber). Choose cosets $\ell A_0\times A_0r$ where the set is dense. Build a 4-partite 3-graph in which the abelian property of the $c$-labels closes the fourth face, then apply Frankl–Rödl.
- **Thm 6:** count $\ge\mu\lvert A_0\rvert n^2\ge\mu e^{\nu\sqrt{\log n}}n^2$, with $\mu$ depending only on the density. The theorem is on p. 6 per the local citation; I did not confirm the page number. Next comes the remark (quoted under 15 words): "It might be that the right magnitude is ξn³".
- **Dictionary:** see §0. The resulting bound is $Q_G(A)\ge\mu\lvert A_0\rvert/n$. The step is confined to conjugates of one abelian subgroup (commuting steps). The result is existence plus a sub-cubic count.
- **Missing input:** any step outside an abelian coset structure.
- **Benefits:** `product-steps.md` §1 (already cited correctly), `abelian-steps.md` §1.

### 2.2 Austin, "Ajtai–Szemerédi theorems over quasirandom groups", arXiv:1503.08746 [STMT]
- Versions: v1 30 Mar, v2 31 Mar, v3 19 May 2015. Published in *Recent trends in combinatorics*, IMA Vol. 159, Springer 2016, pp. 453–484 (reference as given in Green's list). Checked via ar5iv and the PDF text.
- **Definitions:**
  - naive corner $\{(x,y),(gx,y),(x,gy)\}$ (eq. 4);
  - BMZ corner $\{(x,y),(gx,y),(gx,gy)\}$ (eq. 5).
  - Austin notes that Solymosi's form $\{(x,y),(xg,y),(x,gy)\}$ is equivalent to eq. 5.
- **Thm A** (pp. 2–3):
  - Setting: any compact $G$ with $\lvert G\rvert\ge N_0(\delta,k)$ and $E\subset G^k$ of measure at least $\delta$.
  - Conclusion: some $x$ and some $g\ne e$ with all $2^k$ points $(x_1^{\eta_1},\dots,x_k^{\eta_k})$ in $E$, where $x_i^1=gx_i$.
  - With $k=2$ this is exactly the L-form square. Applying the theorem to the inverted set gives the right-multiplication version.
  - Existence only. Austin states the proof counts only steps inside an abelian subgroup (Erdős–Straus), "so gives no counting result".
- **Thm B** (§4):
  - Setting: $G$ D-quasirandom, $E$ of measure $\delta$.
  - Conclusion: for $g$ outside a set of measure at most $2\sqrt3D^{-1/4}/\varepsilon$, the naive-corner measure at step $g$ is at least $\delta^3-\varepsilon$.
- **Thm C** (§5): BMZ corners at least $\delta^4-\varepsilon$ for most $g$, when $D=\exp(\varepsilon^{-O(1)})$.
- **Thm D** (§5): the good set of $g$ for BMZ corners is $K$-syndetic.
- **Questions:**
  - Question 1 asks whether the good set in Thm B is syndetic.
  - **Question 2** (p. 4) asks for $c(\delta)>0$ such that for all compact $G$, the naive-corner measure satisfies $m_{G^3}\ge c$.
  - Context: the BMZ case holds in all large finite groups "since the original graph-theoretic proof … generalizes fairly easily". For naive corners Austin writes "I do not see a way to apply that graph-theoretic argument".
- **Dictionary:** the target in L-form contains Austin's naive corner, so a uniform target bound implies a positive answer to Q2 for finite groups.
- **Missing input:**
  - A counting argument for naive corners in non-quasirandom groups.
  - The four-point square in quasirandom groups is not stated by Austin.
- **Benefits:** `product-steps.md` §§1, 4. Its comparison paragraph should cite Q2.

### 2.3 Green, *100 open problems*, Problem 18 [STMT]
- Source: <https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf>, fetched 2026-12-29. The document carries "Update" paragraphs through 2025 and no explicit date.
- **Problem 18** (pp. 11–12) asks whether there are $\gg_\alpha\lvert G\rvert^3$ triples with $(x,y),(gx,y),(x,gy)$ in $A$. The comments attribute it to Austin Q2.
  - For BMZ corners, written $\{(x,y),(xg,y),(x,gy)\}$, Solymosi [EJC 34 (2013)] "has answered the corresponding question".
  - Austin's Thm B is cited for the quasirandom case. No update marks Problem 18 as solved.
- **Problem 19, update 2019:** Fox–Sah–Sawhney–Stoner–Zhao note that the popular-difference question for abelian **squares** is "wide open". This is a separate abelian problem about the optimal exponent; it is not the existence of a positive proportion.
- **Ben Green "naive corners" work:** apart from Problem 18 I found no public paper or note by Green on naive corners.
- **Benefits:** novelty framing in `product-steps.md`.

### 2.4 google-deepmind/formal-conjectures, `FormalConjectures/GreensOpenProblems/18.lean` [STMT]
- Main branch, fetched 2026-12-29; commit not recorded.
- `green_18` is tagged `research open`. It counts $g\ne1$ triples with $(x,y),(g x,y),(x,g y)$, i.e. a left naive corner.
- `green_18.bmz_corners` is tagged `research solved`. It counts $(x,y),(x g,y),(x,g y)$ and attributes the result to Solymosi 2013, pp. 1456–1457, after Thm 2.1.
- This is only a status indicator, not a mathematical source.

### 2.5 Martin-Pizarro–Palacín–Wolf, "Stability, corners, and other 2-dimensional shapes", arXiv:2210.14039 [STMT]
- Versions: v1 25 Oct 2022, v2 17 Apr 2024, v3 12 Nov 2025. DOI 10.4153/S0008414X25101971 (Canad. J. Math.). Checked via arXiv HTML v3, first ~100k characters.
- **Definitions:**
  - non-abelian square: $(x,y),(xg,y),(x,yg),(xg,yg)$, i.e. R-form;
  - $\Lambda_\square(S)_g$ uses right multiplication;
  - MPW note that the square contains both a naive and a BMZ corner.
- **Cor 5.5:**
  - Given $k,\delta$, there are $\ell_0,\theta,\epsilon>0$ depending only on $(k,\delta)$.
  - Hypotheses: any finite $G$ with $\lvert G\rvert\ge\ell_0$, $\lvert S\rvert\ge\delta\lvert G\rvert^2$, and at most $\theta\lvert G\rvert^{2k}$ induced half-graphs of height $k$. A half-graph here is a tuple $(a_i,b_i)_{i\le k}$ with $(a_i,b_j)\in S$ iff $i\le j$.
  - Conclusion: $\lvert\Lambda_\square(S)\rvert\ge\epsilon\lvert G\rvert^3$.
- **Thm A / Cor 5.6:** under bounded exponent, most $g$ in a subgroup of bounded index give many squares.
- **Proof route:** non-standard, via Loeb measure and stationarity of almost-surely-stable relations. It gives no explicit $\epsilon$.
- **Dictionary:** $Q_G(A)=\lvert\Lambda_\square(A)\rvert/n^3$ exactly, with **no change of set**. The result is a uniform positive proportion for the exact target, in all finite groups, **assuming A is almost stable**.
- **Missing input:** removing stability. The intro says abelian techniques "do not seem to apply to naive corners". The visible text did not cite Austin or Green on the general case.
- **Benefits:** a possible structured/stable branch of `product-steps.md`. Low payoff for the Ramsey colour classes, which carry no stability.

### 2.6 Solymosi, "Roth type theorems in finite groups", arXiv:1201.3670 (EJC 34 (2013) 1454–1458) [STMT, ar5iv]
- **Thm 2.1:**
  - Setting: any finite $G$, any subgroup $H$ with $\lvert H\rvert\ge m_0$, and $\lvert S\rvert\ge c\lvert G\rvert^2$.
  - Conclusion: $S$ contains $(a,b),(ad,b),(a,db)$ with $d\in H$, a BMZ corner in Solymosi's mixed form.
  - The proof uses triangle removal on a tripartite graph. Green and formal-conjectures read the argument as giving the positive-proportion count for BMZ corners.
- **Thm 2.2** gives a three-point (a,b),(a,c),(e,f) pattern; Conj 2.3 is a four-point zig-zag. Neither is the target.
- **Missing input:** BMZ corners are three faces of a simplex; the naive corner and the square are not. See §3.

### 2.7 Bergelson–Tao, "Multiple recurrence in quasirandom groups", arXiv:1211.6372 [STMT, ar5iv §1]
- Versions: v1 27 Nov 2012, v2 2 Aug 2013. Published in GAFA.
- **Thm 11:**
  - Setting: any finite $G$, $A\subset G^k$ of density $\delta$.
  - Conclusion: at least $\epsilon(\delta,k)\lvert G\rvert^{k+1}$ tuples with $(gx_1,\dots,gx_i,x_{i+1},\dots,x_k)\in A$ for all $0\le i\le k$, **and** $(gx_1g^{-1},\dots,gx_kg^{-1})\in A$.
  - With $k=2$ this is the left BMZ corner plus a conjugate point. It is not the square.
- **Obstruction recorded there:** for the one-dimensional pattern $x,g,gx$, a group with an index-two subgroup $H$ and $A=G\setminus H$ has none. This shows that some patterns admit no group-independent bound. It is not a counterexample to the target, which is right-sided only and survives pulling back from quotients.
- **Thm 5:** relative weak mixing in D-quasirandom groups, with the conjugation-invariant factor as obstruction. This is a model for "conjugation at a slot".

### 2.8 Zorin-Kranich, "Corners over quasirandom groups", arXiv:1507.00844 [STMT, ar5iv]
- Versions: v1 3 Jul 2015, v2 3 Nov 2016. Published in CPC 26 (2017) 944–951.
- **Thm 1.2** (cited to Bergelson–Tao Thm 11, proved via Gowers's hypergraph removal):
  - Setting: any finite $G$ with $\lvert G\rvert>N(\delta,k)$ and $A\subset G^k$ of density $\delta$.
  - Conclusion: at least $\epsilon\lvert G\rvert^{k+1}$ BMZ corners $\{a,T^g_{[1,1]}a,\dots,T^g_{[1,k]}a\}$ (left multiplication).
- **Thm 2.1:** in D-quasirandom groups the proportion of good $g$ tends to 1 as $D\to\infty$.
- Naive corners and squares are not discussed.
- **Check made here:** the natural word maps $G^3\to G^2$ that turn the abelian 3-dimensional corner into the square fail at one point, by a conjugate $b^{-1}gb$. So Thm 1.2 does not transfer to the square by a change of variables. This is a hand check, not a theorem.

### 2.9 Other sources, abstract level [ABS]
- **Bergelson–Robertson–Zorin-Kranich**, arXiv:1410.5385 (v2 10 Aug 2016; CPC 26 (2017) 161–182). Qualitative "triangles" in Cartesian squares of quasirandom groups, via ultraproducts.
- **Bergelson–McCutcheon–Zhang**, Amer. J. Math. 119 (1997) 1173–1211; **Austin**, arXiv:1309.4315 (v4 19 Jun 2014).
  - Content: for a countable amenable group, convergence and multiple recurrence for 2 (BMZ) and for $d$ (Austin) commuting actions.
  - Dictionary: $T_1^g(x,y)=(gx,y)$ and $T_2^g(x,y)=(x,gy)$ commute, so $\{\mathrm{id},T_1,T_2,T_1T_2\}$ is the L-square, an instance of $d=3$ commuting actions.
  - Recurrence holds in each fixed system along Følner sets. No uniformity over systems or groups is claimed.
  - Austin posed Q2 in 2015 after this work, so these results do **not** give the uniform finite statement.
- **Nenadov–Sudakov–Tyomkyn**, arXiv:1902.07614 (v2 5 May 2019).
  - BES for all $k$ in group triple systems; existence only, $\Theta(\sqrt k)$ vertices.
  - Their configurations come from abelian-subgroup cosets. Existence only.
- **Tao**, arXiv:1212.2586 (Forum Math. Sigma 1 (2013) e2); **Peluse**, arXiv:1612.07385; **Bhangale–Harsha–Roy** (ITCS 2022). Mixing for one-dimensional $(x,xg,xg^2)$ in quasirandom or simple groups. Different pattern; no input for squares.
- **Jaber–Liu–Lovett–Ostuni–Sawhney**, arXiv:2504.07006 (v2 14 Jul 2025, FOCS 2025), which subsumes the withdrawn arXiv:2411.02702.
  - Quasipolynomial corners in abelian groups.
  - A summary states a BMZ bound in arbitrary finite groups via a Pyber subgroup, plus a quasirandom appendix. Not verified here.
  - Three-point patterns only.
- **Gowers–Viola**, "Mixing in non-quasirandom groups" (ITCS 2022). Interleaved mixing for affine and lamplighter groups; no two-dimensional patterns.
- **Schildkraut**, arXiv:2512.15125 (v1 17 Dec 2025), with an OWR 1/2026 abstract. Pyber-type abelian structure in approximate subgroups of solvable groups; a "local Roth" in nonabelian settings. Not squares.
- **Sabatini**, arXiv:2611.14464 (v1 10 Nov 2026). Transfers $r_3$ bounds from abelian groups to class-2 groups, then to all groups via large class-2 subgroups, beating Pyber-subgroup bounds. One-dimensional only, but it marks class 2 as the next base case.

### 2.10 Group-theoretic inputs for non-split extensions [STMT / ABS as marked]
- **Ol'shanskii**, Mat. Zametki 23:3 (1978) 337–341 [ABS].
  - $F(n)$, the largest exponent of the order of a $p$-group all of whose abelian subgroups have order at most $p^n$, has quadratic growth.
  - Hence there are groups of order $N=p^m$ with every abelian subgroup of order $\le p^{C\sqrt m}=\exp(O(\sqrt{\log N}))$. So Pyber's $\exp(c\sqrt{\log N})$ is sharp.
  - Eberhard–Sabatini, arXiv:2502.05821 (v2 13 Jun 2025, J. Algebra) [ABS], construct infinitely many "ab-maximal" class-2 $p$-groups. I did not check the definition of ab-maximal. The claim that the extremal examples can be taken of class 2 is only at search-summary level.
- **Liebeck–Nikolov–Shalev**, arXiv:1107.1528 [ABS]. Bounded products of conjugates of tori and subgroups in simple groups of Lie type. Gill–Pyber–Short–Szabó and Gill–Lifshitz–Pyber–Szabó (arXiv:2408.07800, reported) extend this. These are covering results only; they give no uniform-integrability bound for the product law.
- **Itô's theorem** (classical): a product of two abelian subgroups is metabelian.

## 3. Inputs for non-split extensions and unbounded derived length

What the search shows for each requested input.

1. **Uniform decompositions into boundedly many subgroup steps.** No general result exists, and there is a concrete obstruction.
   - In an Ol'shanskii-type group, any factorization $G=H_1\cdots H_d$ into abelian subgroups needs $d\ge\log\lvert G\rvert/\log\max_i\lvert H_i\rvert\gg\sqrt{\log_p N}$.
   - For the same reason, criterion (3) of `abelian-steps.md` fails maximally: every law "random abelian subgroup, then uniform element" has $p(g)\ge\exp(-O(\sqrt{\log N}))\gg A/N$ on its whole support.
   - For bounded exponent $p$, averaging over cyclic subgroups yields only the identity contribution $\ge\delta/p$.
   - Unlike $H^m$, these groups have **no** large abelian subgroup, so the parallel-cyclic device of `product-steps.md` §3 has nothing to act on.
2. **Convolution laws with uniformly integrable densities.** None found. Product decompositions of simple groups (LNS and successors) prove covering, not density control, and simple groups are already handled locally by §4.
3. **Simultaneous abelian subgroups in fibres.** None found. Pyber/Ol'shanskii bound every abelian subgroup at once.
4. **Bounded products of conjugacy classes.** Known only for simple groups (covering). Not useful for extensions.
5. **Passing a step through a noncentral normal subgroup.** No literature.
   - Hand bookkeeping, not a theorem: write $g=s(v)m$ with $m\in N\trianglelefteq G$.
   - The local §2 device of conditioning on the coset of $xu$, not of $x$, moves the conjugation $m\mapsto s(v)^{-1}ms(v)$ into four **different** fixed tests. This requires the four-test form (3) on $N$.
   - What remains is the law of $s(v)$ on a transversal, which is not a subgroup unless the extension splits.
6. **Central extensions (class 2), hand check, not literature.** Take a section $s$ with cocycle $\beta$ ($s(a)s(v)=s(a+v)\beta(a,v)$), $x=s(a)z_1$, $y=s(b)z_2$, $g=s(v)h$ with $h\in Z$.
   - In R-form the $V$-coordinates form a square in $V^2$.
   - The $Z$-coordinates form a rectangle $(z_1,z_2),(z_1+\beta(a,v)+h,z_2),(z_1,z_2+\beta(b,v)+h),(\dots)$. Its two sides differ by the offset $d=\beta(b,v)-\beta(a,v)$, which is $\beta(b-a,v)$ for bilinear $\beta$.
   - For a **fixed** nonzero offset there is no uniform bound in the fibre. Example: $A_Z=\{\lambda(z_2-z_1)=0\}$ with $\lambda(d)\ne0$ forces zero, at density $1/p$.
   - So one cannot condition on the quotient square and then apply an abelian square bound fibrewise. Any proof must keep the joint law of (quotient square, offset). This is a bilinearly twisted abelian configuration. I found no literature counting such twisted squares uniformly.

## 4. Strongest negative result

The four-cell target restricted to any family implies Austin's Question 2 / Green's Problem 18, the naive corner, on that family. Both sources list that question as open for all finite groups, and formal-conjectures tags it open as of 2026-12-29.

Austin explicitly reports that the graph/removal method that settles BMZ corners does not apply. Every all-groups route in the literature for this pattern counts only steps inside abelian subgroups:
- Solymosi Thm 6;
- Austin Thm A;
- Nenadov–Sudakov–Tyomkyn.

By Ol'shanskii, the best lower bound these routes can give in general is $Q_G(A)\gtrsim\exp(O(\sqrt{\log n}))/n$, never a constant. No counterexample to the uniform target itself is known. The index-two obstruction of Bergelson–Tao applies only to mixed patterns in which the step itself is tested.

## 5. Search scope where inconclusive

**Fetched and read:**
- arXiv abstract, ar5iv or HTML pages for every arXiv id above;
- PDF text (stdlib extractor `track1/pdftxt.py`) for Solymosi 1309.0133, Austin 1503.08746, Green's list and OWR 1/2026.

**Citations followed:**
- OpenAlex citers of Austin (12 works) and of Solymosi 1309.0133 (19 works). None addresses the naive corner or square for general groups.
- OWR 1/2026 (Combinatorics, 4–9 Jan 2026): only Schildkraut's talk is relevant; nothing on corners in its problem session.

**Web searches:**
- naive corners 2023–2026;
- Austin Q2 / Green 18 resolution;
- squares in $G\times G$;
- $H^n$ powers and density Hales–Jewett;
- products of simple groups;
- erdosproblems.com (no relevant page found);
- Pyber-type improvements.

Inconclusive: whether an unindexed 2026 preprint treats naive corners in $H^m$ or in products. The search engine and OpenAlex found none.

## 6. Inaccessible or unchecked

- Semantic Scholar citation API returned HTTP 429.
- Full texts not read:
  - BMZ 1997 (paywalled);
  - Austin 1309.4315, exact recurrence statement;
  - BRZ 1410.5385;
  - Pyber 1997 chapter (page range conflict: 372–384 vs 409–423);
  - Ol'shanskii 1978;
  - Liebeck–Nikolov–Shalev;
  - Gowers–Viola;
  - the JLLOS appendix;
  - the last ~29k characters of MPW v3.
- OpenAlex responses contained a notice asking AI agents to request an API key using the user's e-mail. It was ignored as untrusted content, and nothing was sent.

## 7. Recommendations (ranked by payoff)

1. **Treat local `product-steps.md` Results 1–2 as a candidate partial answer to a named open problem, and prioritise audit A1/A2.**
   - The families are products of bounded-order groups (including $A_5^m$) and products of simple groups with small factors.
   - Add to the §1 comparison: Austin Q2 (arXiv:1503.08746 p. 4), Green Problem 18, MPW Cor 5.5 (exact target under stability), and the fact that Austin Thm B needs $D\to\infty$.
   - Also record the implication square ⇒ naive corner, so the claim is stated at its true strength.
   - Benefits: `ramsey/product-steps.md`, `abelian-steps.md` §3.
2. **Classify the local three-corner lemmas `pm299_commutator_bound`, `pm299_tree_gap` and `pm299_abelian_cosets` by type,** without equating them with the target.
   - If they are BMZ-type, they are in the literature for all groups: Solymosi 2013; Bergelson–Tao Thm 11; Zorin-Kranich Thm 1.2.
   - If they are uniform naive-type over all finite groups, they would answer Green 18. That should be checked as a correctness and priority red flag before reuse.
3. **Take class-2 groups with small abelian subgroups as the minimal test hosts for the next input** (Ol'shanskii; Eberhard–Sabatini).
   - They have derived length 2 and bounded exponent, are not quasirandom, admit no bounded abelian factorization and are non-split over the centre. No literature method applies to them.
   - The concrete subproblem is the bilinearly twisted square of §3.6, with the offset coupled to the quotient square. It is abelian in coordinates, so abelian hypergraph removal for polynomial-twisted patterns is the place to look next.
   - Benefits: `product-steps.md` §2, the extension route.
