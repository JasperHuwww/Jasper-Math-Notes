# P1157 publication handoff

**Snapshot taken 2027-01-01 23:05:26 CET (UTC+0100)**  
Reading cutoff at [BES §12.1203](attack-log.md) and [Ramsey item 1539](ramsey/progress.md). All paths below start in `notes/L-erdos-p1157/`. This is a standalone update of the [31 December handoff](PUBLICATION-HANDOFF-2026-12-31.md). The logs remain the research restart records. The recipient can route the results without taking over either research project.

**Publication record supplied by the owner.** The only released item from the previous list is [GRH toolkit PR #1115](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1115), contributed by the owner's collaborator. The [Round 8 repository check](literature/round8/05-repositories.md) records [merge c4087cdb](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/commit/c4087cdb4ed6740194d2f27c037e7c5771704e08) on 1 January at 01:58:48 UTC. It covers the **zero-threshold signed-rank cover lemma**, formerly the first row of K4. Cite it in P1. Do not send it again as a new PR. P1's BES application, K1's free-group construction and the research announcements are separate. No other release from that list was reported. Earlier project notes still need a duplicate check.

## If you only have time for three items

| Destination | Start here | What to send |
|---|---|---|
| ProofMesh, task `L-erdos-p1157` | [P1](#p1-a-finite-signed-rank-reformulation-of-bes74) | A `proof_idea` applying #1115 to occupied crossings. Give the reduction and identify the unproved quadratic lower bound. If that application is already on the task, use P6 instead. |
| Goldbach main research site | [G1](#g1-cubic-supersaturation-in-three-coloured-steiner-triple-systems) | The three-colour theorem with [the existing PDF](ramsey/output/pdf/paper.pdf), Theorem 1.2. Bundle G2 and G3 into the same post. |
| GRH toolkit | [K5](#k5-a-cubic-trace-gap-for-block-pinching) | One existing Lean file with a recorded 4.36.0 check. Present this as formalization of a matrix inequality. K1 remains a strong independent alternative. |

**Best new announcement.** [G11](#g11-dense-subsets-of-uniform-random-steiner-designs) gives a positive result for every fixed palette in a uniform random exact design. Pair it with G4 to show how the host changes the answer. [G14](#g14-six-colours-for-strength-four-quintuple-systems) is the highest-priority new computer-assisted claim for general hosts. Keep its revised proof and verification caveat together.

| What the reader wants | Items to open |
|---|---|
| An old node, a reduction, or a necessary condition on a counterexample | P1–P4, P6–P7 |
| A published Ramsey question and its precise parameter range | G1–G3 |
| A counterexample to cubic supersaturation | G4 |
| A short proof that fits in one post | [G5](#g5-the-star-chromatic-index-of-the-complete-bipartite-graph-of-order-16-per-side) |
| Special group and Latin-product results | G6–G8, G16 |
| Existing PDF drafts | G1–G3, G9 |
| Random exact designs, rooted Pasches and minimum counts | G11–G12 |
| Arbitrary partial designs and growing numbers of blocks | G13–G14 |
| Full Latin two-colourings, rank and finite examples | G15 |
| New work requiring specialist review | G10, G14–G17 |
| Lean sources awaiting a port | K1–K3, K5–K6 |
| A follow-up to #1115 | K4, positive threshold only |

**Suggested attachments for the first round.** The [main PDF](ramsey/output/pdf/paper.pdf) covers G1–G3 only. For G4 take [three stars](three-stars.md), [Steiner stars](ramsey/steiner-stars.md) and [the all-order extension](ramsey/anchored-stars.md) together. For G5 the [direct proof](star-factorization.md) §§1–3 suffices. For G11 the shortest route is [design prefix](ramsey/design-prefix.md) with the template in [typical paths §1](ramsey/typical-paths.md). For K5 use [PinchedSix.lean](ramsey/PinchedSix.lean). These local links are for private navigation. Replace them by accessible copies when communicating externally.

**Reading the status labels.** A hand proof may be shared as an unrefereed argument with its hypotheses. “Review first” means to leave the claim with the authors or a mathematical reviewer until the specified checks are done. Computer-assisted results need the stated proof version and code. Literature-dependent claims retain their external inputs. A local Lean check covers only its listed declarations. No verified solution of the general problem is being offered.

**Status to put on a research post.** “This is an unrefereed proof from a collaborative AI-assisted research project. We give the statement, proof files and scope of verification. Comments on the argument and prior references are welcome.” Credit the original contributors as agreed with the owner. The person passing on the files can identify themselves as the communicator. No new mathematical work is expected of them.

**Scope of this handoff.** The folder supports research announcements and proof ideas. A Lean declaration, a historical draft compilation and an accepted solution are different levels of evidence. The release ledger uses the owner's report and the dated Round 8 record. Live task status, import authorization and priority require separate confirmation. Check for an existing post before duplicating one. If a form requires a finished formal proof, use only a theorem whose exact type and verification status fit that form. Otherwise use a research note or leave it for the researchers.

### What the symbols mean

- A linear triple system has no repeated pair. A Steiner triple system (STS) covers every pair exactly once. An $S(t,r,n)$ covers each $t$-set once by an $r$-element block. All colourings here colour **blocks**.
- $N_4$ counts **unordered sets of four distinct triples on at most seven points**, including six-point Pasches. Extra edges on those points are allowed. A sail is only one possible type, with three spokes through a centre and a transversal meeting each spoke away from that centre.
- In a partial Latin table of order $n$, each occupied cell gives one row–column–symbol triple on three disjoint parts of size $n$. Density is the occupied fraction of the $n^2$ cells. For a linear triple system on $v$ vertices, pair coverage is $3|E|/\binom v2$.
- **Existence** asks for at least one witness at each fixed positive density for sufficiently large orders. **Cubic supersaturation** asks for at least $c n^3$ witnesses, with $c>0$ independent of order. An example with $o(n^3)$ witnesses can have many witnesses. It refutes the cubic assertion alone.

## ProofMesh — proposed task notes

The [public formulation of Erdős 1157](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1157.lean) covers a general extremal question and a BES variant. The local historical root `p1157_linear_triples_s_plus_three` concerns all $s\ge4$ in the triple case. The four-edge instance is BES(7,4). **Neither the entire root nor unrestricted BES(7,4) has been solved in these files.** Use the exact scope below.

### P1. A finite signed-rank reformulation of BES(7,4)

**Suggested post text.** Hand proof, BES §12.807 with the subsequent paired-sign improvement. Attribute the matrix lemma to the project's sign-flip argument and its public [SignedRankCoverKit implementation](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1115). The proposed note explains the application to P1157.

> For a partial Latin table $E$ on three $n$-sets, put all three pivot orientations on the same vector space $\mathbb R^E$. At each pivot $s$, take two distinct incident cells and cross their other two coordinates. When both crossed cells exist, exchange those two occupied cells. The resulting loop-free symmetric partial permutation is $A_s$. Let $G$ be the union of these transpositions, $\Delta$ the minimum number of triples whose deletion kills all witnesses, $\tau$ the vertex-cover number of $G$, and $\bar r=\mathbb E_\epsilon\operatorname{rank}(\sum_s\epsilon_s A_s)$ for independent fair signs. Then
> $$
> \Delta\le\tau\le2\bar r.
> $$
> Every witness uses two vertices in each of two parts and a repeated diagonal in the third, so a cover suffices. For the rank bound write $U_\epsilon$ for the image projection of the signed sum and $V_\epsilon=I-U_\epsilon$. Flip only sign $s$ to get $\epsilon'$. Subtracting the signed sums gives $V_{\epsilon'} A_s V_\epsilon=0$. If $A_s e_i=e_j$, then $\|V_{\epsilon'} e_j\|\le\|U_\epsilon e_i\|$. Averaging squared norms gives a fractional cover $w_i=\mathbb E\|U_\epsilon e_i\|^2$ of total weight $\bar r$. Taking vertices with $w_i\ge1/2$ proves the bound.
>
> Consequently the qualitative BES(7,4) claim is equivalent to $\bar r=\Omega_\delta(n^2)$ for every partial Latin table with $|E|\ge\delta n^2$. Indeed $\Delta\ge |E|-f_{\rm lat}(n)$, where $f_{\rm lat}$ is the largest witness-free size. Conversely a free table has all matrices zero. A random three-partition retains a $2/9$ fraction in expectation from a linear system, and padding preserves freeness. For general simple triple systems, a free family has pair codegree at most three, since four triples through one pair already span at most six vertices. Greedy extraction thus keeps at least one seventh of the triples in a linear subfamily. **The quadratic rank lower bound remains open.**

[Definitions and maximum-rank alternative](crossing-rank-removal.md) · [Paired signs and spectral thresholds](ramsey/paired-sign-rank.md) · [Finite checks](ramsey/check_paired_sign_rank.py). Use factor **two** for mean signed rank. Some older summaries still say three. The graph cover is sufficient for deletion. Equality of the two minima is unnecessary.

**What is already public.** The toolkit gives the zero-threshold finite matrix step through `SignedRankCover.matching_le_mean_rank` and `SignedRankCover.exists_cover`. The conversion between four-set deletion and the occupied crossing graph, the extremal equivalence and the desired rank lower bound do not come from those declarations. For the proposed positive-threshold extension see K4. For a limitation of fixed-degree global moment tests and a localized alternative see the [Round 7 audit §1](audits/codex/round7-synthesis.md).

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

- **An induced expansion lemma.** With at least $\beta n^2$ linear triples, maximize $M(U)/|U|^{3/2}$ over nonempty vertex sets, counting only internal triples. For $m=|U|$ this gives $m\ge36\beta^2 n$ and $M(U)\ge\beta m^2$. A split of proportions $x,1-x$ leaves at least $M(U)[1-x^{3/2}-(1-x)^{3/2}]\ge M(U)x(1-x)$ crossing triples. Each gives two distinct crossing shadow edges. The **rebuilt** shadow has cut density at least $2\beta$ across every nontrivial split. See [Round 6, track 5 §5](literature/round6/05-tools.md). The [Round 8 signature check](literature/round8/05-repositories.md) identifies `p1157_induced_cut_expansion_extraction` as an internal touching-edge bound for all subsets. The rebuilt-shadow cut statement above has a different conclusion.
- **From zero-count bounds to supersaturation.** Let $f(v)$ be the largest free linear family on $v$ points and $R=M/f(v)$. The [deduction in track 2 §3](literature/round6/02-star-frontier.md) gives $N_4\gg MR^3\log R$ for $R$ sufficiently large. It uses bounded pair codegrees of the witness hypergraph, random thinning and the [Dhawan–Methuku–Vo colouring bound](https://arxiv.org/abs/2606.18048). The same proof accepts the independence maximum of a fixed host. The general estimate $f(v)=o(v^2)$ is still missing.

### P6. An eight-entry diagram forced in a hypothetical dense free table

**Suggested post text.** This is a finite count followed by a separate asymptotic implication. The count is a good fallback if the task already contains P1.

> On two partial Latin tables $E,F$ with common parts of size at most $n$, put $\eta=n^{-3}\sum_y\deg_E(y)\deg_F(y)$. Let $\nu_E,\nu_F$ be their ordered ordinary octahedron counts including repetitions divided by $n^5$. Use the same column word of length four for a closed walk in $E$ and an open walk in $F$, both starting on rows. The number of ordered injective realizations of the split-cube diagram on thirteen vertices is at least
> $$
>              (\eta^4-\sqrt{\nu_E\nu_F}-14/n)n^5 .
> $$
> In one table of density $d$, $\eta^4\ge d^8$. Combined with P4, a hypothetical dense free sequence must therefore contain $\Omega_d(n^5)$ such eight-entry diagrams. The remaining step is to force a four-entry witness on at most seven physical vertices. An algebraic relation on the tips alone does not provide it.

[Diagram and relators](eight-relators.md) · [Finite proof](eight-count.md) · [Ordinary scarcity](ordinary-scarcity.md) · [Proof guide](extremal-guide.md). Attach the diagram definition. The estimate uses the original table entries. The application of P4 adds the metric and removal dependencies. For a structural follow-up see [shortest relations](shortest-relations.md).

### P7. A sufficient condition for a fourth actual entry

**Review first.** BES §§12.1146–1147. Use the normalization in [common answers §§1–6](word-mass-witness.md) and [the seven slots](letter-witness.md). This is a partial Latin table with one occupied colour. The full two-colour energy statement in G15 has different assumptions.

> Take the raw page matrices $A,B$ on the two input axes, $M=\sum A/n$, $m'=\sum B/n$, $r_X=\sum A^2$, $r_Y=\sum B^2$ with entrywise sums. Write $p$ for the probability of a defined three-step path. For $P=A/(nM)$ and $Q=B/(nm')$, let $\eta$ be $Mm'$ times the probability that rows drawn jointly from $P$ disagree on the product of their two occupancy signs at columns drawn independently of the rows as a pair from $Q$. At density bounded below, with the shared-pin projections, $K=o(n)$ for the ordinary page second moment of the source and $r_X\to\infty$, a fixed gap
> $$
>                 p\eta\log_2 r_X/M^3\le1-\epsilon
> $$
> forces $\Omega(n^3/r_Y)$ actual four-entry witnesses. At the occupied first arm a false positive has ordered bits $(1,0)$. Interchange columns only after passing to the symmetric dominating query law. This saves a factor of four in the charge.

The missing input is a bound on the displayed product or an alternative on the hosts that fail it. The [Round 8 derivation](literature/round8/04-actual-witnesses.md) is followed by the research session's [unthinned information argument](word-mass-witness.md) and [finite checks](code/check_codex_word_mass.py). The stronger half-density constant in §7 additionally assumes small one-shift success. Avoid dispensing with that hypothesis. If a reader asks why marginals alone are insufficient, use [the two affine laws in §4](literature/round8/04-actual-witnesses.md).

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

All rows concern sufficiently large orders. The last row records the common-core theorem from the PDF. G14 gives a stronger palette for the same host without prescribing a common core. The last row assumes a host. It cannot settle the existence of a five-element design of any prescribed order. Compare [Gishboliner–Solymosi, Corollary 1.2](https://arxiv.org/pdf/2606.25931#page=2) for the earlier existence threshold.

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

[Full proof §§1–3](star-factorization.md) · [Guide](star-bound-guide.md) · [Checker](code/check_codex_star_factorization.py) · [Earlier small-order table](https://arxiv.org/pdf/1912.02467#page=5). During preparation of the 31 December handoff a separate enumeration checked properness and all 465 colour pairs. Across them there were 1,920 one-edge and 1,920 three-edge nontrivial components. There were also 960 repeated-colour rectangles. This illustrates the remaining BES obstruction.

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
- **Class-two groups and finite geometry.** [Horizontal product](horizontal-product.md), [horizontal defects](ramsey/horizontal-defects.md) and [the finite version](ramsey/horizontal-finite.md) are candidates for specialist review. Item 1208 was a finite graph test. Later [orbit transfer](ramsey/horizontal-orbit-transfer.md) and [geometric component bounds](ramsey/horizontal-components.md) through 1219 develop its conditional analytic application. Keep the finite inequalities separate from those further hypotheses.
- **BES §§12.828–836.** The [composition](crossing-composition.md), [group actions](crossing-groups.md) and [uniform projections](crossing-uniform.md) are recent structural reductions. Keep the hereditary tests and the projection hypotheses explicit. The last result assumes two cut-uniform projections. No general exclusion follows yet.

### G11. Dense subsets of uniform random Steiner designs

**Recommended new hand-proof announcement.** This is a result about the uniform labelled distribution on exact designs. It needs no assumption that the colouring was chosen in advance.

> Fix $r>t\ge2$, $k\ge3$ and $\alpha>0$. Along admissible orders let $\mathcal D$ be a uniform labelled $S(t,r,n)$ and $M=\binom nt/\binom rt$. With probability at least $1-\exp(-\Omega_{\alpha,k,r,t}(M))$, every subset of at least $\alpha M$ blocks contains $\Omega_{\alpha,k,r,t}(n^{t+1})$ unordered sets of $k$ distinct blocks spanning **exactly** $(r-t)k+t+1$ points. In particular every colouring in any fixed number of colours has that many monochromatic witnesses with high probability.

The set can be chosen after the design is known. A largest colour class suffices. For a finite list of fixed sizes take the intersection of the events. The argument here gives no uniform rate when the palette or $k$ grows with $n$.

**More general form.** For a fixed simple $r$-graph $F$ without isolated vertices and with at least two edges, suppose each $j\ge2$ of its edges span at least $(r-t)j+t+1$ vertices. Every subset of at least $(\pi(F)+\epsilon)M$ blocks contains $\Omega_{F,\epsilon}(n^{v(F)-(r-t)|F|})$ copies with exponentially small failure probability. Here $\pi(F)$ is the ordinary dense Turán density. The path template is $r$-partite, so its threshold is zero. Relabelling an extremal $F$-free graph gives the lower side of the threshold. Six-point Pasches in an STS fail the strict subpattern test.

**An explicit four-block count.** For every subset of relative size $\alpha$ in the same model the [expanded split Pasch](ramsey/typical-four.md) alone contributes at least
$$
          \left(\frac{(r-t)^2\alpha^6}{4(t-2)!}-o(1)\right)n^{t+1}
$$
with high probability, simultaneously over subsets. This is the seven-point split type enlarged by a common core and private vertices. Keep the high-probability qualification for this explicit constant.

[Prefix proof](ramsey/design-prefix.md) · [Path and proof](ramsey/typical-paths.md) · [Design enumeration input](ramsey/design-entropy.md) · [Source checks, §§4–5](literature/round8/01-random-designs.md) · [Independent audit and alternative, §3.1](audits/codex/round8-designs.md). For the short proof cite Keevash, Theorem 6.1, and Schacht, Lemma 3.4, as specified in the source files. The alternative uses [ordered entropy §§1–3,7](ramsey/greedy-entropy.md) with a conditioning argument. The separate linear concentration estimate overlaps work of James Kurz. Give credit for that overlap and distinguish the simultaneous subfamily conclusion.

### G12. Pasch degrees and colour minima in a uniform STS

**Hand proof for the empirical law.** In a uniform labelled STS, choose a block and count the six-point Pasches containing it. The empirical degree distribution over all blocks converges in probability in total variation to Poisson$(1)$. In particular the proportion with degree $j$ tends to $e^{-1}/j!$. This law concerns the actual untrimmed host. Removing any prescribed vanishing fraction of blocks, even by a rule depending on the host, leaves the same limiting empirical law on the remaining blocks.

[Rooted proof §§1–4](ramsey/rooted-pasch.md) · [Counting argument](ramsey/greedy-entropy.md) · [Independent audit §3.2](audits/codex/round8-designs.md). The last source proposes an exponential failure bound at each **fixed** total-variation tolerance. The law by itself does not control a mean or a maximum over rare roots.

**Review separately.** [The limiting minimum](ramsey/typical-minimum.md) gives a variational constant $c_q$ for the minimum monochromatic fraction of all four-block witnesses of span at most seven in the uniform STS, at each fixed palette size $q$. The recorded two-colour bounds are $9/10\le 8c_2\le1-11/17280$. The upper comparison $N_2^{\min}\le (1-11/17280)N/8$ with $N$ the total count holds for every STS. It improves on the expected count under independent fair block colours. Use §5 for this last result on its own.

**Conditional follow-up only.** [Round 8 A §§1–3](literature/round8/01-random-designs.md) explains how Kurz's [prescription estimate, Corollary 1.4](https://hexagonmath.org/pdf/2612.09921v3#page=4) would remove the common trimming in the strict STS colour comparison. Fixed prescriptions suffice for the upper means. The proposed maximum Pasch degree $(2+o_{\mathbb P}(1))\log n/\log\log n$ also needs growing prescriptions, a tail argument and a two-root comparison. Hold that claim for independent checking. Do not describe a higher-design link as uniformly distributed by symmetry or reuse a Lean 4.37 report as a 4.36 check.

### G13. A sharp angle count and a growing Ramsey range

**First send the local theorem at $r=t+1$ for mathematical review.** It is the cleanest new deterministic result with a separate hand audit. In a partial $S(t,t+1,n)$ an angle consists of two blocks meeting in $t-1$ points. Join two angles at a common block when the other two blocks share a point outside it. A connected component of angles representing $m$ blocks is tight when those blocks span $m+t+1$ points. If $A$ counts its member angles, then
$$
  2A\le 2+L_t(m-2),\qquad
  L_t=t+1+\sqrt{(t+1)^2+\frac{2t(t+1)}{t-1}} .
$$
The limiting coefficient is sharp. A full construction fills all eligible old sets with distinct fresh points at each depth. The bound is hereditary within a depth. The [independent review §§2–3](audits/codex/round8-depth.md) proposes a deficit inequality and a characterization of exact equality for a nonempty tested subset. Keep this addendum distinct from the main theorem. The [tree calculation](audits/codex/round8-trees.md) explains why allowing branching in the earlier path model alone does not improve the slope.

[Main proof](ramsey/depth-layers.md) · [Nonmerger and projections](ramsey/old-points.md) · [Initial layer](ramsey/initial-faces.md) · [Independent small tests](audits/codex/round8-depth.py). The review reached item 1493. It did not certify the full generalization at 1494–1495.

**Generalization, review first.** For fixed $r>t\ge2$, put $\ell=r-t$, $s=\ell+1$, $B=\binom r{t-1}$. The [general proof §§1–8](ramsey/general-depth.md) gives $L=2D_*$ from its explicit fixed point and the same sharp local inequality, with tight span $\ell m+t+1$. The [finite-size refinement](ramsey/depth-gap.md) gives $Lm-2A_{\max}(m)=\Theta_{t,r}(m^\gamma)$, with $\gamma$ specified by the two growth eigenvalues. In particular the loss is bounded above and below by positive constants at $(4,5)$. This optimizes a local count. It gives no dense packing attaining the host threshold.

For partial systems of coverage at least $1-\eta$, write
$$
    C=(1-\eta)\frac{B}{s}\left(\ell+\frac1L\right).
$$
For an integer palette size $c<C$ and fixed $1<\lambda<C/c$, one largest class has at least $\delta n^{t+1}\lambda^k$ unordered sets of $k$ blocks spanning at most $\ell k+t+1$ points, simultaneously for $3\le k\le\delta n^t$, for some fixed $\delta>0$ and all sufficiently large $n$. Sufficient full-host palettes in §8 include 17 colours for $S(3,7,n)$, 24 for $S(5,7,n)$ and 145 for $S(4,11,n)$. The proof uses [the outside-point and sampling argument](ramsey/old-points.md). At $(4,5)$ this route alone gives five colours. Six requires G14.

### G14. Six colours for strength-four quintuple systems

**Computer-assisted, high priority for independent review.** This is the latest proposed all-size theorem, items 1514–1516. It is stronger than the finite-size results in the Round 8 reports. Ask the authors to approve the revised proof bundle before presenting the statement as established.

> Fix $0\le\eta<1/145$ and $1<\lambda<145(1-\eta)/144$. For some $\delta>0$ and every sufficiently large $n$, in a partial $S(4,5,n)$ covering at least $1-\eta$ of the four-sets, any largest class in any six-colouring has at least $\delta n^5\lambda^k$ unordered sets of $k$ distinct blocks spanning at most $k+5$ points, simultaneously for all integers $3\le k\le\delta n^4$.

The underlying single-colour hypothesis is four-set coverage at least a fixed $d_0>24/145$. The stronger local test is $5A\le12m+10(Z_*-1)$ with the simultaneous external and internal selections defined in [half requests §1](ramsey/half-requests.md). It uses the geometry of the requests in addition to the angle count. The higher-strength extension for $S(t,t+1,n)$ is in the source. Keep its extra common-set guarantee only through $k=n$.

**Required proof bundle.** Start with [coupled losses §§1–5](ramsey/joint-rate-five.md) and [the revised all-size proof §§1–9](ramsey/all-six-five.md). Include [closure forest](ramsey/closure-forest.md), [request forest](ramsey/request-forest.md), [internal selections](ramsey/independent-forest.md), [half requests](ramsey/half-requests.md), [free rows](ramsey/free-rows.md) and their cited inputs. The [stronger runner](ramsey/check_joint_rate.py), [combined runner](ramsey/check_all_five.py), [direct enumeration](ramsey/check_eight_direct.py), [tree budget](ramsey/check_tree_budget.py) and [regressions](ramsey/check_star_returns.py) require their local dependencies. Keep the source tree intact for reviewers.

**Version warning.** Item 1513 refutes the old cap of six nonfree blocks in 1511. The corrected argument allows seven and gives a nine-block example. Item 1514 restores the result at missing fraction below $1/1225$. Item 1515 changes the weights and improves this to $1/145$. The newer proof avoids the old large search logs. The recorded checks for the stronger version include 3,005 terminal representatives and 546 parameter ranges plus the tail. They have not had a complete independent replay here. The [earlier audit](audits/codex/round8-flags.md) regenerated three of 45 branches for **seventeen** blocks only. The [earlier literature reduction](literature/round8/02-steiner-components.md) stopping at eighteen is historical. Neither verifies this stronger argument.

**Separate six-block theorem.** At $k=6$ alone [the proposed strict gap](ramsey/six-block-gap.md) gives $\Omega(n^5)$ six-block witnesses on at most eleven points at single-colour coverage $4/25-\epsilon$ for some absolute $\epsilon>0$. See [link support](ramsey/link-support.md) and [component alternative](ramsey/component-alternative.md) for the exchangeability inputs and alternative argument. No numerical gap or seven-colour conclusion follows. In the separate **fifteen-colour, six-block** investigation the [row endpoint](ramsey/row-endpoint.md) and [single-support argument](ramsey/single-support.md) through item 1539 exclude restricted prediction models. The two-support alternative and unrestricted variation remain open.

### G15. Real rank, binary examples and the two-colour energy bound

**A short new result to review first.** In any two-colouring of a full Latin table of order $n$, form the real sign board on the pair of axes opposite a fixed pivot. Write $r$ for its ordinary rank and $Q_{\rm ord}$ for the number of ordered same-colour matched pairs whose two crosses have that colour, **including** repetitions. The [inertia proof §§4–6](real-shadow-inertia.md) gives
$$
       Q_{\rm ord}\ge n^3/(4r).
$$
There are $n^2$ repetitions, so absence of distinct hits at that pivot forces $n\le4r$. The examples attain $n=4r$ at all pivots for $n=4,8,16,32$. Taking products of the order-32 binary example and using the vector of signs as colour partitions the order-$m=32^j$ binary addition table into $2^j$ equal classes of $m^{9/5}$ entries each, each with **zero** four-entry witnesses on at most seven letters. Their density $2^{-j}$ tends to zero. See [§7](real-shadow-inertia.md) and [the example checks](code/check_codex_shadow_inertia.py). This rank belongs to the coloured sign board. P1 uses a different random matrix.

**Longer stability paper, review first.** For a full Latin table with $N=o(n^2)$ monochromatic four-sets, each sign board $f$ satisfies $\mathcal E_f=\|ff^\top\|_F^2/n^3\le4+o(1)$. If one energy tends to four, the larger of the other two tends to four and the smaller is at least $2-o(1)$. After designating the two saturated boards, the remaining normalized Gram is described in mean square by two levels $2(1\pm a_n)$ of multiplicity $(1+o(1))n/4$ each and a zero remainder. The parameter need not be one in finite examples.

Use the **corrected** [three-product proof §§7–9](three-gram.md), [one-board quartets](one-board-quartets.md), [majority](majority-board.md) and [remaining board](last-board.md). The [independent audit](audits/codex/round8-gram.md) found an exceptional-letter gap. BES §12.1145 incorporated a repair and retained the sharper headline estimates. The standalone middle estimate in (10) has the weaker error $O(Q+n^{-1/12})$ in that proof. Here $Q$ uses distinct hits normalized by $n^2$, unlike $Q_{\rm ord}$ above. The later [harmonic test](harmonic-balance.md) gives a sufficient host condition $\Lambda_1(1)\le41/400-\epsilon$ at one axis for $\Omega(n^2)$ witnesses. It supplies no universal host gap. The [joint-zero classification](clean-orders.md) below order sixteen imposes **both** $B=0$ and $Q=0$.

### G16. Random Latin fillings with two prescribed pivots

**Latest specialist review package, BES §§12.1200–1203.** Use the [eight-box guide](eight-box-guide.md) as the attachment index. A group table of order $m$ has a prescribed, possibly partial, Latin filling of order $h$ in each cell. Relabel the same output part in each filling by permutations with uniform ordered images of distinct pairs and independence across every eight distinct boxes. Write $n=mh$ and take $m,h\to\infty$ without prescribing their relative growth.

With high probability, at **each of the two unshuffled pivots**, every mark of density at least a fixed $\alpha>0$ over a full abelian group base has $\Omega_\alpha(n^3)$ four-entry witnesses on exactly seven physical vertices. For a general full finite group base the proposed result requires density at least $1/2-\epsilon$ for some absolute $\epsilon>0$. Density is relative to $n^2$, holes included. The mark can depend on the realized host.

[Profile comparison](eight-endpoint-profiles.md) · [Repeated names](eight-endpoint-bridge.md) · [Two-step bases](two-step-bases.md) · [Four-step alternative](four-step-bases.md) · [Partial fillings](old-tag-transfer.md). The two-way profile statement uses full fillings. For partial fillings only the direction from the actual host to a model is needed. Preserve the independence and pivot assumptions. G6 concerns deterministic group tables and a different set of hypotheses.

### G17. Four colours in a binary projective lift

**Hold for specialist review.** Start with the binary projective STS on $2^d-1$ nonzero points. Replace each point by three tags, prescribe the Latin table and a part to relabel on every base line, independently permute the chosen parts with uniform single images, and add the intrafibre triples. The resulting order is $N=3(2^d-1)$. Among four-colourings with $o(N^3)$ monochromatic **nonsails on exactly seven points**, the proposed limiting minimum number of monochromatic sails divided by $N^3$ is $1895/746496$ with high probability. The construction permits $O(N^2)$ such nonsails. There is no restriction here on six-point Pasches.

[Statement and proof map](ramsey/shifted-planes.md) · [Four-colour reduction](ramsey/four-palette.md) · [Bounded-fibre comparison](ramsey/random-steiner-descent.md) · [Nonsail costs](ramsey/fibre-nonsails.md). This conditional minimum is distinct from an unrestricted minimum over all four-colourings and from the uniform random STS model in G11.

## GRH toolkit — independent pull request candidates

The [toolkit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit) includes pure Mathlib results outside analytic number theory. **Already delivered** — [#1115](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1115), zero-threshold signed-rank cover. The remaining items are candidates. K1–K4 retain their identifiers from 31 December. No GRH assumption is needed for these proposals. Suggested titles below are descriptions, not claims that a module with that name already exists. If you are handling announcements only, send the title, source and scope to a Lean maintainer. A PR requires an actual port and a fresh build.

### K1. Lift balanced integer data to a simultaneous free-group word

**Existing Lean code with a recorded independent local replay. Still available for a separate PR.** [ProductWords.lean](ramsey/ProductWords.lean) · [mathematical proof](ramsey/product-words.md) · [axiom output](audits/codex/round6-hitting.md).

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
| Positive spectral cutoff for signed sums | [Paired sign flip §1](ramsey/paired-sign-rank.md) · [Round 8 repository comparison](literature/round8/05-repositories.md) | Extend #1115 only if the positive-cutoff statement is still absent. For $0<u<1$ let $h_u$ be the expected number of eigenvalues of absolute value above $u$. Prove $(1-u)\tau^*\le h_u$ and $\tau\le2h_u/(1-u)$ for the moves in the note. Separate the fractional cover argument from rounding. |
| Integer pair margins and ternary arrays | [Middle private §9](ramsey/middle-private.md), [finite argument §3](literature/round6/05-tools.md), [checker](literature/round6/check_ternary.py) | Separate support classification from the 66-vertex and 3,564 pair checks. The restricted scalar-product minimum is $1/54$ when one vertex is fractional. The script alone does not establish exhaustiveness. |
| Correction of a binary two-cocycle | [Signed stability §2](ramsey/signed-stability.md) | Review the hand proof before formalization. For normalized $F:G^2\to\mathbb F_2$ with cocycle failure $e<1/72$, the proposed distance to an exact normalized cocycle is at most $22e/3$. |
| Verified finite star-colouring tests | [Star guide](star-bound-guide.md), [tool comparison §2](literature/round6/05-tools.md) | Start with the explicit 16-by-16 colouring. For nonexistence certificates also prove root coverage and retention of a consistent witness at each split. Use the existing CertifiedSearch interface where applicable. |

### K5. A cubic trace gap for block pinching

**First new PR choice.** [PinchedSix.lean](ramsey/PinchedSix.lean) · [hand proof and literature comparison §§2,6](ramsey/pinched-six.md) · [recorded local result, item 1347](ramsey/progress.md).

**Suggested PR description.** For a real positive semidefinite matrix $G$ indexed by a finite type and any partition induced by a map $p$, let $D$ keep exactly the entries within a common part. Then
$$
      \sum_i |\lambda_i(G-D)|^3\le \operatorname{tr}(G^3)-\operatorname{tr}(D^3).
$$
The proof establishes positivity of the pinching and vanishing of the mixed trace, then proves a more general signed cubic inequality in an eigenbasis of the difference.

| Declaration in `Ramsey.PinchedSix` | Role |
|---|---|
| `signedCubic` | Hermitian $B$, positive $D$ and $D+B$, with $\operatorname{tr}(D^2 B)=0$ |
| `block_zero` | Vanishing mixed trace from the two support conditions |
| `pinch`, `pinch_pos` | Block projection and preservation of positivity |
| `pinch_gap` | Final absolute cubic eigenvalue bound |

Item 1347 records a Lean 4.36.0 build of `Ramsey.PinchedSix.pinch_gap` using only `propext`, `Classical.choice` and `Quot.sound`. The real cubic statement follows mathematically from [Ricard, Theorem 2.1](https://arxiv.org/abs/1601.07456) as explained in §6. Credit that result. The reusable contribution is a direct finite-dimensional Lean proof. Keep the application to random fillings separate. A port should test a single block and the singleton partition.

### K6. A group-word coupling and smaller companion files

**Second new extraction.** [SevenCoupling.lean](ramsey/SevenCoupling.lean) and [its application §1](ramsey/seven-coupling.md) construct a bijection on $G^3$ for an arbitrary group. In namespace `Ramsey.SevenCoupling`, keep `coords`, `turn`, `endPos`, `newSteps` and `adjacent` together. If the end position of $(a,b,c)$ is $(x,y)$, the transformed triple ends at $(x(ab),y(ab)^{-1})$. This couples two three-step walks while preserving the uniform law on a finite group. The declarations certify the bijections and adjacency. The probabilistic averaging step belongs to the accompanying explanation.

[TwoArmWedge.lean](ramsey/TwoArmWedge.lean), [DiagonalCost.lean](ramsey/DiagonalCost.lean) and [ThreeVolumes.lean](ramsey/ThreeVolumes.lean) contain scalar steps recorded at items 1319, 1323 and 1326. Package them only with a clear application. [PaschPuncture.lean](ramsey/PaschPuncture.lean) handles a normalized finite subcase of [Pasch gluing](ramsey/pasch-gluing.md). It does not formalize G17.

**Before opening a PR.** Compare against the current tree and open PRs, especially [PR 1007](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1007) for any Gram-related work. The [earlier comparison](literature/round4/track4-toolkit-extraction.md) distinguishes SynchronizedGramKit from SynchronizedGramWeightsKit. Treat that work as pre-existing. The [weighted application](ramsey/gram-weights.md) needs its switching or spectral inputs. Check the current contribution instructions, recompile the exact port with supported imports, include small examples, preserve attribution and check the exported theorems’ axiom reports. A merged public toolkit module also needs separate task-specific import permission on ProofMesh.

## Before sending and when reporting back

**Version control for the communicator.** Retain the identifiers P1–P7, G1–G17 and K1–K6 when reporting what was actually sent. For the six-colour theorem cite 1514–1516 together. For the Gram estimates use the version after §12.1145. The [Round 8 audit register](audits/codex/round8-synthesis.md) and [literature handover](literature/round8/HANDOVER.md) are dated checks with earlier cutoffs. Later results are identified separately above.

1. **Check for duplicates.** The [historical status](node-status.md), [attack log](attack-log.md) and [handover](HANDOVER.md) record earlier task notes 7244–7246, 7248–7251, 7313, 7350, 7398 and 8231. This list is historical and may be incomplete. The old 4/9 result in 7313 needs attribution to [Gishboliner–Solymosi](https://arxiv.org/pdf/2606.25931#page=2) if still missing. A file named “draft” may already have been posted. Older references to an “only open node” disagree across dates.
2. **Choose the right claim.** Do not tag any item as a solution of all of 1157, as a counterexample to qualitative BES, or as the first proof of Hązła’s general conjecture. Do not equate unrestricted three-colour witnesses with three-colour sails. If a submission requires an unproved strengthening, leave the item as a proof idea.
3. **Choose the right files.** These relative links work inside the shared folder. For external readers attach the relevant PDF or the specific proof and its supporting files, or replace local links with accessible copies. The three PDFs carry working-draft authorship. Confirm public credit with the owner. Keep internal handoffs, raw logs, historical verifier identifiers, unrelated research and third-party source copies out of the public attachments.
4. **Return a small publication record.** Send the owner one row for each post, correction, proposed PR or accepted contribution. Keep the two research logs unchanged.

| Date and time with zone | Venue and public link or ID | Item above and exact claim | Posted / under review / merged / returned | Changes, attribution or reviewer concerns |
|---|---|---|---|---|
| 2027-01-01 01:58:48 UTC | [GRH toolkit #1115](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1115) | Former K4 first row, zero-threshold signed-rank cover | Merged per Round 8 | Owner's collaborator. Cite in P1. The application and positive cutoff remain separate. |
| | | | | |

**Scope of preparation.** This edition consolidates the previous handoff, the two local logs, selected source statements and existing audit and literature records. No new proof audit, Lean build, search replay, priority search, live task check or publication was performed for this update. The two research logs and the previous handoff are unchanged.
