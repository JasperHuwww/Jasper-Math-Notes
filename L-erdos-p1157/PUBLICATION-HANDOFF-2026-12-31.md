# P1157 publication handoff

**Snapshot taken 2026-12-31 01:24:14 CET (UTC+0100)**  
Research frozen at [BES §12.836](attack-log.md) and [Ramsey item 1208](ramsey/progress.md). All paths below start in `notes/L-erdos-p1157/`. The two research logs are the restart records. The checks below refer to the versions in this snapshot. This is a separate guide for the person communicating results.

## If you only have time for three items

| Destination | Start here | What to send |
|---|---|---|
| ProofMesh, task `L-erdos-p1157` | [P1](#p1-a-finite-signed-rank-reformulation-of-bes74) | A short `proof_idea` on occupied crossing rank. Include the missing rank lower bound as the open step. |
| Goldbach main research site | [G1](#g1-cubic-supersaturation-in-three-coloured-steiner-triple-systems) | The three-colour Steiner triple theorem. Attach [the main draft](ramsey/output/pdf/paper.pdf) and point to Theorem 1.2. The same draft covers G2 and G3. |
| GRH toolkit | [K1](#k1-lift-balanced-integer-data-to-a-simultaneous-free-group-word) | A pure Mathlib library contribution on lifting balanced integer data to words. Attach the exact declaration names and the [local Lean replay](audits/codex/round6-hitting.md). |

For a **short self-contained result**, pick G5 on the star chromatic index. For a **negative result with a sharp numerical count**, pick G4 on Latin tables. G1 and G4 together explain why the host matters.

| What the reader wants | Items to open |
|---|---|
| A direct note about the old ProofMesh node | P2 |
| A published Ramsey question and its precise parameter range | G1–G3 |
| A counterexample to an attempted strengthening | G4 |
| A short proof that fits in one post | [G5](#g5-the-star-chromatic-index-of-the-complete-bipartite-graph-of-order-16-per-side) |
| Special cases of Green’s and Solymosi’s group questions | G6 |
| More counting theorems with explicit host hypotheses | G7–G9 |
| Later material to keep for review | G10 |
| Lean code already in the folder, or future formalizations | K1–K3, then K4 |

**Suggested attachments for the first round.** The [main PDF](ramsey/output/pdf/paper.pdf) covers G1–G3. For G4 take [three stars](three-stars.md), [Steiner stars](ramsey/steiner-stars.md) and [the all-order extension](ramsey/anchored-stars.md) together. For G5 the [direct proof](star-factorization.md) §§1–3 suffices. For K1 use [the Lean file](ramsey/ProductWords.lean). The links in this guide are for private navigation. Use public copies for readers outside this folder.

**Status to put on a research post.** “This is an unrefereed proof from a collaborative AI-assisted research project. We give the statement, proof files and scope of verification. Comments on the argument and prior references are welcome.” Credit the original contributors as agreed with the owner. The person passing on the files can identify themselves as the communicator. No new mathematical work is expected of them.

**Scope of this handoff.** The folder supports research announcements and proof ideas. A Lean declaration, a historical draft compilation and an accepted solution are different levels of evidence. No live ProofMesh task state, Goldbach assignment, toolkit merge status or priority claim is certified here. Check for an existing post before duplicating one. If a form requires a finished formal proof, use only a theorem whose exact type and verification status fit that form. Otherwise use a research note or leave it for the researchers.

### What the symbols mean

- A linear triple system has no repeated pair. A Steiner triple system (STS) covers every pair exactly once. An $S(t,r,n)$ covers each $t$-set once by an $r$-element block. All colourings here colour **blocks**.
- $N_4$ counts **unordered sets of four distinct triples on at most seven points**, including six-point Pasches. Extra edges on those points are allowed. A sail is only one possible type, with three spokes through a centre and a transversal meeting each spoke away from that centre.
- In a partial Latin table of order $n$, each occupied cell gives one row–column–symbol triple on three disjoint parts of size $n$. Density is the occupied fraction of the $n^2$ cells. For a linear triple system on $v$ vertices, pair coverage is $3|E|/\binom v2$.
- **Existence** asks for at least one witness at each fixed positive density for sufficiently large orders. **Cubic supersaturation** asks for at least $c n^3$ witnesses, with $c>0$ independent of order. An example with $o(n^3)$ witnesses can have many witnesses. It refutes the cubic assertion alone.

## ProofMesh — proposed task notes

The [public formulation of Erdős 1157](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1157.lean) covers a general extremal question and a BES variant. The local historical root `p1157_linear_triples_s_plus_three` concerns all $s\ge4$ in the triple case. The four-edge instance is BES(7,4). **Neither the entire root nor unrestricted BES(7,4) has been solved in these files.** Use the exact scope below.

### P1. A finite signed-rank reformulation of BES(7,4)

**Suggested post text.** Hand proof, BES §12.807 with the subsequent paired-sign improvement.

> For a partial Latin table $E$ on three $n$-sets, put all three pivot orientations on the same vector space $\mathbb R^E$. At each pivot $s$, take two distinct incident cells and cross their other two coordinates. When both crossed cells exist, exchange those two occupied cells. The resulting loop-free symmetric partial permutation is $A_s$. Let $G$ be the union of these transpositions, $\Delta$ the minimum number of triples whose deletion kills all witnesses, $\tau$ the vertex-cover number of $G$, and $\bar r=\mathbb E_\epsilon\operatorname{rank}(\sum_s\epsilon_s A_s)$ for independent fair signs. Then
> $$
> \Delta\le\tau\le2\bar r.
> $$
> Every witness uses two vertices in each of two parts and a repeated diagonal in the third, so a cover suffices. For the rank bound write $U_\epsilon$ for the image projection of the signed sum and $V_\epsilon=I-U_\epsilon$. Flip only sign $s$ to get $\epsilon'$. Subtracting the signed sums gives $V_{\epsilon'} A_s V_\epsilon=0$. If $A_s e_i=e_j$, then $\|V_{\epsilon'} e_j\|\le\|U_\epsilon e_i\|$. Averaging squared norms gives a fractional cover $w_i=\mathbb E\|U_\epsilon e_i\|^2$ of total weight $\bar r$. Taking vertices with $w_i\ge1/2$ proves the bound.
>
> Consequently the qualitative BES(7,4) claim is equivalent to $\bar r=\Omega_\delta(n^2)$ for every partial Latin table with $|E|\ge\delta n^2$. Indeed $\Delta\ge |E|-f_{\rm lat}(n)$, where $f_{\rm lat}$ is the largest witness-free size. Conversely a free table has all matrices zero. A random three-partition retains a $2/9$ fraction in expectation from a linear system, and padding preserves freeness. For general simple triple systems, a free family has pair codegree at most three, since four triples through one pair already span at most six vertices. Greedy extraction thus keeps at least one seventh of the triples in a linear subfamily. **The quadratic rank lower bound remains open.**

[Definitions and maximum-rank alternative](crossing-rank-removal.md) · [Paired signs and spectral thresholds](ramsey/paired-sign-rank.md) · [Finite checks](ramsey/check_paired_sign_rank.py). Use factor **two** for mean signed rank. Some older summaries still say three. The graph cover is sufficient for deletion. Equality of the two minima is unnecessary.

### P2. Why the old closed-witness node is hard

**Suggested post text.** Use only where the historical node is relevant and the note would add information.

> The $s=4$ specialization of the historical node `blue1157_closed_induced_witness` is equivalent to linear BES(7,4). In the forward direction, $\operatorname{tri}(F)\le9n|F|$ converts the dense triangle hypothesis into quadratic edge density. Apply BES inside $F$ and recover a triangle in the witness. Conversely, from hypothetical dense free systems, extract tripartite subfamilies, prune low degrees, apply triangle removal to obtain many triangles, and trim to a robust subfamily. Freeness supplies the closure and degree restrictions. Applying the node at $s=4$ now contradicts freeness. This identifies the difficulty of one specialization. The parent still asks for all $s$.

[Hand proof](converse-proof.md) · [Frozen source](lean/node_statement.lean) · [Lean helpers](lean/helpers_epoch5c.lean) · [Dated compiler record](node-status.md). The names are `p1157_tri_le`, `p1157_s4_of_bes74` and `p1157_bes74_of_node`. The last theorem is typed from the full `p1157_nodeProp` and uses its $s=4$ case. There is no claim of a bundled Lean equivalence with the all-$s$ root. The log records helper compilation in a draft with an unsuccessful enclosing proof body. Do not mark the node as accepted on that basis.

### P3. A narrow equivalent subclass and a warning about sampling

**Suggested post text.** Hand proof with a [separate check](audits/codex/round6-transfer.md).

> If dense witness-free triple systems exist, dense free partial Latin tables exist on three equal parts with minimum degree $\Omega(n)$ in every part and a prescribed strip of $\Theta(\log n)$ columns. Each strip column has $n/2$ positive entries, and the strip attains the exact two-colour rectangle bound. Conversely these enriched free tables immediately give dense free systems. Thus excluding this subclass would suffice. The construction embeds the strip beside a hypothetical dense free core. The sampled columns can be independent in the shadow, so estimates requiring paths must obtain those paths under the same sampling weights.

[Extreme transfer §§1–5](extreme-transfer.md) · [Exact rectangles](extreme-rectangles.md) · [Path-law obstruction](literature/round6/03-shadow.md). There is no unconditional dense free construction here.

### P4. A structural branch that can be removed

For a partial Latin table of order $n$ let $\nu_E$ count ordered pairs of rectangles with entrywise identical symbols, including repetitions, divided by $n^5$. The [metric proof map](metric-roadmap.md) gives, under $\liminf\nu_E>0$, $\omega(n^2)$ four-sets on at most seven points. Hence any sequence with only $O(n^2)$ such sets must have $\nu_E=o(1)$. The proof map also discusses fixed palettes and more blocks. The [independent review](audits/round2/metric-proof-audit.md) focuses on four blocks under external inputs. State the superquadratic conclusion exactly. The later [triangle-removal argument](triangle-switches.md) forces two equally coloured crosses. It does not by itself put all four cells in a given mark.

### P5. Two shorter optional notes

- **An induced expansion lemma.** With at least $\beta n^2$ linear triples, maximize $M(U)/|U|^{3/2}$ over nonempty vertex sets, counting only internal triples. For $m=|U|$ this gives $m\ge36\beta^2 n$ and $M(U)\ge\beta m^2$. A split of proportions $x,1-x$ leaves at least $M(U)[1-x^{3/2}-(1-x)^{3/2}]\ge M(U)x(1-x)$ crossing triples. Each gives two distinct crossing shadow edges. The **rebuilt** shadow has cut density at least $2\beta$ across every nontrivial split. See [Round 6, track 5 §5](literature/round6/05-tools.md). Compare the actual signature before associating this with `p1157_induced_cut_expansion_extraction`.
- **From zero-count bounds to supersaturation.** Let $f(v)$ be the largest free linear family on $v$ points and $R=M/f(v)$. The [deduction in track 2 §3](literature/round6/02-star-frontier.md) gives $N_4\gg MR^3\log R$ for $R$ sufficiently large. It uses bounded pair codegrees of the witness hypergraph, random thinning and the [Dhawan–Methuku–Vo colouring bound](https://arxiv.org/abs/2606.18048). The same proof accepts the independence maximum of a fixed host. The general estimate $f(v)=o(v^2)$ is still missing.

## Goldbach main site — research announcements

G1–G3 can form one post with one attachment. G4 and G5 stand on their own. The titles and opening paragraphs below are suitable for an announcement once the corresponding proof is attached or linked. These are local results with different levels of review. “Answers a case of a published question” describes the implication of the argument, without asserting priority.

### G1. Cubic supersaturation in three-coloured Steiner triple systems

**Lead result. Hand proof.** Every sufficiently large Steiner triple system on $n$ points, with its blocks coloured in three colours, has at least $c n^3$ monochromatic sets of four distinct blocks spanning at most seven points, for an absolute $c>0$. The conclusion persists if a sufficiently small fixed fraction of pairs is left uncovered.

**Which question does this address?** [Shapira–Tyomkyn, Problem 1.1 and the paragraph after Theorem 1.3](https://arxiv.org/pdf/1910.13546#page=2) attribute the problem to Conlon and Nenadov and single out $(c,r,k)=(3,3,4)$. This gives the requested existence conclusion in that case, with a quantitative count. A specific shape such as a sail, or exactly seven points, is a different target.

**Proof idea.** If the total count is subcubic, each colour separately has pair coverage at most $1/3+o(1)$. Since their shadows almost partition the pairs, all three must be close to equality. Pass to **one common partition** and use the simultaneous constraints on the three complement kernels to rule out equality. Applying a strict single-colour threshold to the largest class would miss the endpoint.

[Short proof §§1–4](half-cap.md) · [Draft Theorem 1.2](ramsey/output/pdf/paper.pdf) · [Source](ramsey/paper.tex) · [Comparison with Wu–Peng](ramsey/wp-map.md).

**Credit.** Wu and Peng, [version 3, Lemma 1 and Proposition 1](https://doi.org/10.5281/zenodo.25067086), already have the shadow cap, the $1/18$ free edge bound and the tripartite equality model. Their argument substantially overlaps the single-colour scarcity bound. Describe the simultaneous three-colour step separately. See the [archived text](ramsey/tmp/wu-v3.txt).

### G2. Two colours and every fixed number of blocks

**Hand proof with a separate review of the hardest triple case.** Fix $2\le t<r$ and $k\ge3$. In a two-coloured partial $S(t,r,n)$ covering at least $1-\eta$ of the $t$-sets for sufficiently small $\eta=\eta(t,r,k)>0$, there are $\Omega_{t,r,k}(n^{t+1})$ monochromatic $k$-block sets spanning at most $(r-t)k+t+1$ points. They can be required to have exactly $t-2$ common points.

For an STS the explicit statement for $k\ge4$ is
$$
 n\ge96k^5\quad\Longrightarrow\quad
 \#\{\text{monochromatic }k\text{-sets spanning at most }k+3\}
 \ge \frac{n^3}{192k^4}.
$$
This covers the two-colour triple case of the same published question. [Shapira–Tyomkyn, Theorem 1.3](https://arxiv.org/pdf/1910.13546#page=2) gives two-colour existence for $r\ge4$. For triples the four-block case also has a short Goodman argument. Highlight the all-$k$ component estimate and the strict inequality in the proof of Theorem 7.1.

[Draft Theorems 1.3 and 7.1](ramsey/output/pdf/paper.pdf) · [Proof reading order](ramsey/README.md) · [Independent audit](audits/round2/agentE/ramsey-paper-audit.md) · [Audit summary, item 5](audits/round2/independent-audit.md). The current proof avoids the historical finite census. Local Lean checks cover selected steps.

### G3. A strict four-block density bound and two different five-element designs

For fixed $r\ge3$, let $\rho=\binom r2|H|/\binom n2$ for a linear $r$-uniform hypergraph and set $q=r-1$. The [draft, Theorems 1.1–1.2](ramsey/paper.tex) gives $\Omega(n^3)$ four-edge sets spanning at most $4r-5$ points whenever $\rho\ge\beta_r+\varepsilon$ for fixed $\varepsilon>0$, where
$$
 \beta_r=\frac{1}{2r(q-1)}
 \left(3-\frac2q-\frac{q-2}{q(3q^2-7q+5)}\right).
$$
The final subtraction is strictly positive for $r\ge4$. For a near-complete $S(t,r,n)$ set $a=r-t+2$. The positive range is $c\beta_a<1$, together with $(a,c)=(3,3)$. Link at $t-2$ points. The resulting target has span at most $4(r-t)+t+1$ and exactly $t-2$ common points.

| Given host | Block colours | Maximum span | Guaranteed count |
|---|---:|---:|---:|
| $S(2,3,n)$ | 3 | 7 | $\Omega(n^3)$ |
| $S(2,5,n)$, with $\beta_5=31/375$ | 12 | 15 | $\Omega(n^3)$ |
| $S(4,5,n)$ | 3 | 9 | $\Omega(n^5)$ |

All rows concern sufficiently large orders. The last row assumes a host. It cannot settle the existence of a five-element design of any prescribed order. Compare [Gishboliner–Solymosi, Corollary 1.2](https://arxiv.org/pdf/2606.25931#page=2) for the earlier existence threshold.

### G4. Counterexamples to cubic supersaturation in general hosts

**Recommended negative result.** A positive-density linear triple system can have $o(n^3)$ four-edge witnesses. Even a balanced two-colouring of a **full Latin table** can have subcubic total monochromatic count. This rules out universal cubic strengthening. It leaves the zero-count problem intact.

For $n=m2^{3m-1}$, the [three-star construction](three-stars.md) gives exactly
$$
 |F|=n^2/2,\qquad N_4(F)=n^3/(32m)-n^2/8
$$
**per colour**. All its witnesses are six-point Pasches. For matched pairs in the same colour, the two crossed colours differ whenever the original matched cells project to different base cells. Inside one base cell the surviving configurations belong to binary additive pieces, where they can be counted exactly. Taking a single colour on $v=3n$ points yields $|F|=v^2/18$, so the single-colour cap is sharp for subcubic counts. Along this sequence $N_4/n^2$ still tends to infinity.

**Separate full-STS result.** For every sufficiently large admissible $v\equiv1,3\pmod6$ there exists an STS with a **16-colouring of all blocks** having only $O(v^3/\log v)$ monochromatic four-sets of all types combined. Four colours suffice for the same upper bound when counting **sails only**. The all-order extension uses [Keevash’s design theorem](https://arxiv.org/pdf/1401.3665#page=2). The explicit infinite-family argument can be presented first. These examples leave the unrestricted all-type cubic question for 4 through 15 colours unresolved in this handoff. They do not disprove the Conlon–Nenadov existence question.

[Construction guide](star-results.md) · [Latin check](code/check_codex_three_stars.py) · [Steiner construction §§7–10, 13](ramsey/steiner-stars.md) · [All orders §6 and higher powers §8](ramsey/anchored-stars.md) · [Independent star audit](audits/codex/round6-stars.md) · [Design audit](audits/codex/round6-designs.md). For $t>2$ the [general extension](ramsey/anchored-stars.md) controls sets with exactly $t-2$ common points only. Compare the [literature table](literature/round6/02-star-frontier.md) for previous sail results and random hosts.

### G5. The star chromatic index of the complete bipartite graph of order 16 per side

**Short independent post.** A proper edge-colouring is a star edge-colouring when each pair of colours induces paths of at most three edges and isolated vertices. The exact value is
$$
                    \chi'_{\rm star}(K_{16,16})=31 .
$$
Here is a compact proof readers can check without a search.

1. For two rows the positions of their common colours in one row and in the other must be disjoint, since an overlap gives a two-coloured four-edge path or cycle. Thus they have at most eight common colours. If the colour counts are $d_c$ and there are $q$ colours, then $16^4/q\le\sum_c d_c^2\le16^2+16\cdot15\cdot8$. Hence $q\ge31$.
2. On $X=\mathbb F_2^3\times\mathbb F_2$ put a special colour on the diagonal. For each of the following 15 matchings, give the cell at row $(x,i)$ and its mate the colour consisting of the matching name and the indicated bit. Use the permutation $\alpha=(0,1,7,2,5,6,3,4)$ in image order on three-bit integers.

| Matching | Mate | Bit |
|---|---|---|
| $A_d$, $d\ne0$ | $(x+d,i)$ | $\alpha(x)\cdot d+i$ |
| $B_w$, all $w$ | $(\alpha^{-1}(\alpha(x)+w),i+1)$ | $x\cdot w+i\,1_{w=0}$ |

3. The 28 unordered pairs satisfy $(x+y)\cdot(\alpha(x)+\alpha(y))=1$ for $x\ne y$. Write $\Delta_d b=b+b\circ M_d$ for a matching involution $M_d$. The pair identity gives $\Delta_d b_d=1$ and $\Delta_d b_e+\Delta_e b_d=1$ for distinct names. For two $A$ names sum the identity on the three pairs of a triangle. For nonzero $B$ names use the inverse permutation. The zero $B$ name toggles the last bit, and mixed names give $d\cdot w+w\cdot d+1=1$. Thus at an incident pair exactly one of its two colours appears across the other edge. Transposition complements the off-diagonal bits. The diagonal case follows from the first identity. These tests give the star property.

[Full proof §§1–3](star-factorization.md) · [Guide](star-bound-guide.md) · [Checker](code/check_codex_star_factorization.py) · [Earlier small-order table](https://arxiv.org/pdf/1912.02467#page=5). During preparation of this handoff a separate enumeration checked properness and all 465 colour pairs. Across them there were 1,920 one-edge and 1,920 three-edge nontrivial components. There were also 960 repeated-colour rectangles. This illustrates the remaining BES obstruction.

**Keep the computational claims separate.** [Star prices](star-prices.md) and [star orbits](star-orbits.md) give candidate lower bounds 24 at order 12 and 28 at order 14, and uniqueness up to relabelling at 16. The former two are lower bounds only. Include the finite certificate chain from the guide if using them. The exact value 31 above needs none of those searches.

## Other results worth routing

These can be independent follow-ups. For the entries marked “review first”, pass the source to a mathematical reviewer if one is available. If no reviewer is available, leave them for the authors. There is no need to reconstruct missing proofs.

### G6. Nonabelian squares and Green’s Problem 18 — partial answers

[Green, Problem 18](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=11) asks for cubic counts of naïve corners at each fixed positive density in finite groups. [Solymosi, after Theorem 6](https://arxiv.org/pdf/1309.0133#page=6) discusses a cubic count for repeated-diagonal rectangles.

- **Reviewed special families.** In [product steps §§1–6](ramsey/product-steps.md) every subset of $G^2$ of density at least $\delta>0$ has $\Omega_\delta(|G|^3)$ common-step squares for arbitrary direct products of finite simple groups. For direct products of groups of order at most a fixed $b$, the constant may also depend on $b$. This covers $H^m$ for each fixed nonabelian $H$ with no bound on $m$. See the [independent review](audits/codex/round4-groups.md).
- **How the corners follow.** In the table $L(x,y)=yx^{-1}$ the square is $\{x,xg\}\times\{y,yg^{-1}\}$. Set $v=yg^{-1}$ to obtain $\{x,xg\}\times\{v,vg\}$. Apply the result to the coordinatewise inverse of the given set, invert back and drop the opposite corner. The common left multiplier is $g^{-1}$. The change of parameters is bijective. See [the orientation check](literature/round4/track1-group-squares.md).
- **All groups, restricted density.** [Seven switches §§1,5](seven-switches.md) gives absolute $\epsilon,c>0$ such that a mark of density at least $1/2-\epsilon$ in any sufficiently large finite group table supplies at least $c|G|^3$ marked matched rectangles at a prescribed pivot. The [triangle-removal proof](triangle-switches.md) is a useful companion. Review this later argument separately. Equal-colour crosses in an auxiliary test need not be marked. The arbitrary-group, arbitrary-positive-density conclusion remains open in the notes.

### G7. Positive-density theorems for Latin products

- **Four blocks.** Arbitrary dense subsets of direct products of Latin tables of bounded orders have cubic counts at one specified orientation. There is a corresponding Steiner product result. See the [four-position audit and §6](audits/codex/round5-four-hit.md). The bound on each factor is important. Credit the underlying same-set hitting work as explained under K1.
- **Six or more blocks.** In [triangle products §§1–5](ramsey/triangle-products.md), two arbitrary partial Latin factors of orders $m\ge l$ suffice when $l$ is sufficiently large in terms of the fixed density and target size. For $n=ml$ and each fixed $h\ge6$, a subset with at least $\delta n^2$ cells contains $\Omega_{\delta,h}(n^3 m^{\lfloor(h-2)/4\rfloor-1})$ distinct $h$-sets on **exactly** $h+3$ points. At six one gets grids. See the [independent count](audits/codex/round5-products.md).
- **The boundary matters.** Section 5 separately relates the four- and five-block cubic density statements on unrestricted two-factor products to their unrestricted linear counterparts. At four, G4 gives a negative answer. This equivalence concerns dense subsets, not the colour classes of every colouring.

### G8. Exact two-colour count on a binary addition table — review first

For the **tripartite** table $z=x+y$ on $\mathbb F_2^m$, $n=2^m$, the proposed minimum over all two-colourings of the number of unordered monochromatic four-cell sets spanning at most seven points is
$$
                   \max\{0,n^2(n-32)/128\}.
$$
It is zero through order 32, then 1,024 at order 64. The main finite lemma bounds the negative signed return probability by $7/8$ and classifies equality. [Signed eighth §§1–11](ramsey/signed-eighth.md) gives the normalization, repeated samples, proof, examples and prior ingredients. Attach [the finite tests](ramsey/check_signed_eighth.py). Checking examples proves attainability only. Keep the [stability results](ramsey/signed-stability.md) separate. This table is different from the single-set binary projective STS.

### G9. Two other complete English drafts

| File | Subject and scope |
|---|---|
| [Approximate additive structure, PDF](ramsey/output/pdf/commuting.pdf) · [source](ramsey/commuting.tex) | A positive-density partial Latin square with individual row extensions having small mean commutation error. For any fixed palette and $k\ge4$ the draft obtains $\Omega(n^{1+\lfloor(k+6)/4\rfloor})$ monochromatic $k$-sets on at most $k+3$ points. See [the metric variant](ramsey/metric.tex) for its separation hypothesis. |
| [Maximum counts, PDF](ramsey/output/pdf/maximum.pdf) · [source](ramsey/maximum.tex) | Upper and lower bounds on the **largest possible** number of $k$-sets on at most $k+3$ points. The two leading exponent terms are $2k/3-4\sqrt{k}/3$ in the linear case and $2k/3-\sqrt{8k/3}$ in the tripartite case, with an upper correction $\tfrac12\log_2 k+O(1)$. The examples attain that correction up to $O(1)$ in the exponent for infinitely many $k$. The examples use chosen hosts. |

### G10. Later work to leave in the review queue

- **Twisted fields.** [Three-pivot proof map](twisted-all-pivots.md) gives a proposed $(\delta^6-O_{p,i,j}((\log n)^{-1/4}))n^3$ lower bound on **ordered** seven-point descriptions at each pivot. Preserve the fixed characteristic, distinct fixed positive exponent indices, admissible coefficient and $n=|F|-1$. Compare earlier note 8231 before describing the extension.
- **Three-colour sails.** The [Round 6 Latin predictor result](literature/round6/04-private.md) has later extensions for [surjective ternary predictors](ramsey/ternary-surjective.md) and, separately, [tables with at most five entries per colour](ramsey/ternary-five.md). These are binary projective Latin lifts with shared readings, prediction error and pair-uniformity error. Each family has its own hypotheses. Neither proves unrestricted three-colour sail supersaturation. The earlier [ternary identity](ramsey/middle-private.md) is useful on its own. For a short related note, [projective sails §1](ramsey/projective-sails.md) bounds sail-free line sets in the single binary projective STS of order $n=2^d-1$ by $n(n+1)/12$ for $d\ge3$, attained for even $d$.
- **Class-two groups and finite geometry.** [Horizontal product](horizontal-product.md), [horizontal defects](ramsey/horizontal-defects.md) and [the finite version](ramsey/horizontal-finite.md) are candidates for specialist review. Item 1208 is a finite graph test. Its transfer to actual table counts was still pending at the pause.
- **BES §§12.828–836.** The [composition](crossing-composition.md), [group actions](crossing-groups.md) and [uniform projections](crossing-uniform.md) are recent structural reductions. Keep the hereditary tests and the projection hypotheses explicit. The last result assumes two cut-uniform projections. No general exclusion follows yet.

## GRH toolkit — independent pull request candidates

The [toolkit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit) includes pure Mathlib results outside analytic number theory. No GRH assumption is needed for these proposals. Suggested titles below are descriptions, not claims that a module with that name already exists. If you are handling announcements only, send the title, source and scope to a Lean maintainer. A PR requires an actual port and a fresh build.

### K1. Lift balanced integer data to a simultaneous free-group word

**First choice. Existing Lean code with a recorded independent local replay.** [ProductWords.lean](ramsey/ProductWords.lean) · [mathematical proof](ramsey/product-words.md) · [axiom output](audits/codex/round6-hitting.md).

**Suggested PR description.** For a nonempty family of projections on a finite ground set, let an integer vector have zero sum on every fibre of every projection. Construct a signed list realizing a common positive integer multiple of that vector. Its sign sum is zero and each projected word cancels in the corresponding free group. The result keeps all projections synchronized. Unit multiplier and uniform length bounds are outside the statement.

Preserve the four declarations in namespace `Ramsey.Products` through the port or supply a name map.

| Declaration | Role |
|---|---|
| `equalize` | Equalizing group expressions under permutations |
| `liftMatched` | Passing from matched data to a word |
| `liftBalanced` | Balanced integer data and a common positive multiplier |
| `signedList` | Explicit signed-list interface for applications |

The local review records Lean 4.36.0 and only `propext`, `Classical.choice`, `Quot.sound` for those endpoints. This covers the algebraic lifting. The analytic hitting proof has separate dependencies. Credit [Simone Costa, v4](https://doi.org/10.5281/zenodo.25736925) for overlapping Theorems 1.1 and 2.1. The [comparison note](ramsey/costa-v4-comparison.md) explains the different proof mechanism and the overlap even for varying laws. The PDF used for that comparison was beside `notes/` and might be absent from this copy. The deposit and local file have not been compared byte for byte. Present the PR as reusable formalization.

### K2. Finite rounding with defects and row estimates

**Smallest existing Lean extraction.** [Finite.lean](ramsey/Finite.lean), namespace `RamseyFour`. Package `roundStepOffset`, `finiteRounding` and `rowDefect` together. For $u_i\ge0$, integer $j$ and $S=j+\sum u_i$, the central inequality is
$$
       (S-2)(S-3)+\sum_i u_i|1-u_i|\ge0 .
$$
It permits entries above one. Include examples for an empty list, an integral list and a value above one. The application is the integrality improvement in G3. [Moments.lean](ramsey/Moments.lean) checks further scalar steps including the five-element case. Standalone elementary inequalities such as [traceFourth](ramsey/PuncturedEnergy.lean) are better included with a real application.

### K3. A certificate for four projections of a matched rectangle

**Existing Lean source.** [MatchedDistance.lean](ramsey/MatchedDistance.lean) and [the application](ramsey/matched-distance.md). The declarations `Ramsey.Distance.certificate` and `Ramsey.Distance.incrementOne` construct a free word trivial under all four slot projections with integer activity score **one** for a finite commutative idempotent quasigroup satisfying $B(i,B(i,j))=j$ and having more than three elements. The unit score is specific to this geometry. The projection certificate is the reusable part. Separate the certificate from asymptotic counting.

### K4. New formalization ideas with self-contained mathematical inputs

| Suggested scope | Source | What remains |
|---|---|---|
| Vertex cover from the mean rank of signed sums of symmetric partial permutations | [Paired sign flip §1](ramsey/paired-sign-rank.md) | Formalize the $t=0$ projection argument of P1 first, then the eigenvalue cutoff. No Latin assumptions are needed in the matrix lemma. |
| Integer pair margins and ternary arrays | [Middle private §9](ramsey/middle-private.md), [finite argument §3](literature/round6/05-tools.md), [checker](literature/round6/check_ternary.py) | Separate support classification from the 66-vertex and 3,564 pair checks. The restricted scalar-product minimum is $1/54$ when one vertex is fractional. The script alone does not establish exhaustiveness. |
| Correction of a binary two-cocycle | [Signed stability §2](ramsey/signed-stability.md) | Review the hand proof before formalization. For normalized $F:G^2\to\mathbb F_2$ with cocycle failure $e<1/72$, the proposed distance to an exact normalized cocycle is at most $22e/3$. |
| Verified finite star-colouring tests | [Star guide](star-bound-guide.md), [tool comparison §2](literature/round6/05-tools.md) | Start with the explicit 16-by-16 colouring. For nonexistence certificates also prove root coverage and retention of a consistent witness at each split. Use the existing CertifiedSearch interface where applicable. |

**Before opening a PR.** Compare against the current tree and open PRs, especially [PR 1007](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1007) for any Gram-related work. The [earlier comparison](literature/round4/track4-toolkit-extraction.md) distinguishes SynchronizedGramKit from SynchronizedGramWeightsKit. Treat that work as pre-existing. The [weighted application](ramsey/gram-weights.md) needs its switching or spectral inputs. Check the current contribution instructions, recompile the exact port with supported imports, include small examples, preserve attribution and check the exported theorems’ axiom reports. A merged public toolkit module also needs separate task-specific import permission on ProofMesh.

## Before sending and when reporting back

1. **Check for duplicates.** The [historical status](node-status.md), [attack log](attack-log.md) and [handover](HANDOVER.md) record earlier task notes 7244–7246, 7248–7251, 7313, 7350, 7398 and 8231. This list is historical and may be incomplete. The old 4/9 result in 7313 needs attribution to [Gishboliner–Solymosi](https://arxiv.org/pdf/2606.25931#page=2) if still missing. A file named “draft” may already have been posted. Older references to an “only open node” disagree across dates.
2. **Choose the right claim.** Do not tag any item as a solution of all of 1157, as a counterexample to qualitative BES, or as the first proof of Hązła’s general conjecture. Do not equate unrestricted three-colour witnesses with three-colour sails. If a submission requires an unproved strengthening, leave the item as a proof idea.
3. **Choose the right files.** These relative links work inside the shared folder. For external readers attach the relevant PDF or the specific proof and its supporting files, or replace local links with accessible copies. The three PDFs carry working-draft authorship. Confirm public credit with the owner. Keep internal handoffs, raw logs, historical verifier identifiers, unrelated research and third-party source copies out of the public attachments.
4. **Return a small publication record.** Send the owner one row for each post, correction, proposed PR or accepted contribution. Keep the two research logs unchanged.

| Date and time with zone | Venue and public link or ID | Item above and exact claim | Posted / under review / merged / returned | Changes, attribution or reviewer concerns |
|---|---|---|---|---|
| | | | | |

**Scope of preparation.** This is a curated guide to the paused files. Preparation included a fresh finite check of G5, review of the local evidence and selected public statements. It did not include a new build of the Lean files, exhaustive priority searches, a review of every later proof, or a live check of task and PR status. No item was posted as part of this handoff.
