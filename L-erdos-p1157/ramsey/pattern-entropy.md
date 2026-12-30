# Arbitrary fixed partite patterns in products

[PROOF, provisional, using item 845] This gives one finite optimization for the exponential rate of the minimum number of genuine copies of a fixed pattern. A bounded set of coordinates handles injectivity even if every entropy-maximizing law is supported on collapses. The method gives sharper orders on edge-transitive hosts. See [five entropy](five-entropy.md) and [five palette](five-palette.md) for different refinements when the number of edges is five.

## 1. Statement

Take a finite nonempty $s$-partite $s$-uniform host $T$, with parts distinguished and one vertex in each part per edge. An edge is a letter of the alphabet $C=E(T)$, of size $m$. In $T^d$ the vertices of each part are words of length $d$ on the corresponding part, and edges are words in $C^d$. Take a fixed nonempty $s$-partite pattern $F$ with no isolated vertices. Maps and embeddings preserve parts, and an embedding is injective within each part. Extra host edges are allowed.

Let $\mathcal E$ be the set of all homomorphisms $F\to T$, allowing identifications. Ordering the $p$ edges of $F$ identifies each homomorphism with its $p$ edge letters in $C$. The labels of all vertices are recoverable from the edge letters. All $m$ constant descriptions belong to $\mathcal E$ by collapsing each part to one point. Put
$$
 h_T(F)=\max\{H(\lambda):\lambda\text{ is a probability on }\mathcal E,
                  \ \lambda_s=\operatorname{Unif}(C)
                        \text{ at every edge slot }s\}.             \tag{1}
$$
Call a pair of different vertices of $F$ in one part separable if some member of $\mathcal E$ gives them different images.

* If any such pair is inseparable then no power admits an embedding.
* Otherwise, for fixed $0<\delta<1$ and fixed $r\ge1$, let $M(d)$ be the minimum number of monochromatic embeddings among all markings of at least $\delta m^d$ edges with $r$ colours. As $d\to\infty$,
$$
      d h_T(F)-O_{F,T,\delta,r}(\sqrt d)
      \le \log M(d)
      \le d h_T(F)+O_{F,T,\delta}(\sqrt d\log(2d)).                \tag{2}
$$
If some feasible law has full support, the upper error is $O(\sqrt d)$. If uniform counting on $\mathcal E$ is feasible, the two sides match up to bounded additive constants and this conclusion includes $\delta=1$. In particular this holds if the part-preserving automorphisms of $T$ are transitive on its edges.

Counting unlabelled copies or minimizing the largest single-colour count only changes bounded factors. For a finite family take the largest entropy among the separable patterns. If no pattern survives, the count vanishes. All constants may depend on the fixed family. The minimization concerns markings and colourings together. The upper construction below limits even the uncoloured count.

## 2. A finite reserve for injectivity

Coordinate projection proves necessity of separability. Conversely, concatenate a separating homomorphism per pair, or one constant description if there are no pairs. This embeds $F$ in $T^u$ for a fixed positive $u$. This criterion concerns arbitrary homomorphisms, with no margin constraints.

For fixed $\rho>0$ there is $D$ such that every $\rho$-dense marking in $T^D$ contains an embedding. Indeed take $D=uL$, where $L$ is a [density Hales–Jewett dimension](https://arxiv.org/pdf/0910.3926v2#page=2) for alphabet $C^u$ at density $\rho$. A combinatorial line in the marked set copies the embedded $F$ at each active group of $u$ coordinates, with each fixed group collapsed to its own edge letter. At least one group is active. The singleton alphabet is immediate.

In $T^d$ take a largest colour class of the marking, at density at least $\alpha=\delta/r$. Fix $D$ as above for $\rho=\alpha/2$. For a fraction at least $\alpha/2$ of the outside words in $C^{d-D}$, the fibre on the first $D$ coordinates has density at least $\rho$ in this colour. There are finitely many embeddings in the reserve. Some **one** embedding works on a set $U$ of outside words of density bounded below in terms of $F,T,\alpha$. For every homomorphism on the remaining coordinates with every edge in $U$, concatenating this same embedding makes all edges of the original colour and guarantees injectivity. This avoids imposing injectivity by subtracting an uncontrolled family of degeneracies.

## 3. Entropy lower bound without full support

An optimizer $\lambda$ in (1) exists by compactness, and its support contains the union of the supports of all feasible laws. Indeed mixing in a law positive at an omitted coordinate would gain order $-t\log t$ against losses $O(t)$. In particular every constant description is present, using the uniform law on constant descriptions. Restrict the margin matrix to the support of $\lambda$. At the optimizer the derivative annihilates its kernel, since small perturbations in either direction there preserve feasibility. The constant vector lies in the row space. Thus, for centered functions $a_e$ on $C$ indexed by edges of $F$,
$$
           \log\lambda(w)=-h_T(F)+\sum_{e\in E(F)}a_e(w_e)
                         \quad(w\in\operatorname{supp}\lambda).    \tag{3}
$$
Here the expectation of the right side is fixed by the uniform margins.

Counting with the nonuniform law costs a possible $\sqrt d$ term. We prove
$$
               \log M(d)\ge d h_T(F)-O_{F,T,\delta,r}(\sqrt d).    \tag{4}
$$
On the outside words of §2 intersect $U$ with the condition that all $p$ sums of $a_e$ along the word have absolute value at most $K\sqrt d$. The uniform cell measure of the discarded part is at most $\sum_e\mathbb E a_e^2/K^2$ by Chebyshev. Choose a constant $K$ so at least half the lower density remains. Apply [general hitting §1](general-hitting.md) with law $\lambda$ to this one trimmed set. Each hit has probability at most $\exp(-(d-D)h_T(F)+pK\sqrt d)$, giving (4) by the reserve. If counting measure is feasible, all $a_e$ can be chosen zero, giving the bounded error. Transitivity of the host implies feasibility by acting on the values of any homomorphism.

When $\sum_e a_e=0$ pointwise one even has $\log M(d)\ge d h_T(F)-o(\sqrt d)$. After the cutoff use bins of width $\epsilon\sqrt d$ for all potential sums. A common bin retains fixed positive density for each fixed $\epsilon>0$. On a hit all slot words are in this bin, so replacing them with any one representative costs at most $p\epsilon\sqrt d$ in the total log weight and leaves zero potential sum. Send $\epsilon$ to zero after taking limits. Width one bins need not retain fixed density.

## 4. Upper bound via typical words

Mark exactly the words whose relative frequencies of all letters differ from $1/m$ by at most $K/\sqrt d$, with $K=K_{T,\delta}$ large enough by Chebyshev and a union bound to leave density strictly above $\delta$. Any marked homomorphism has an empirical law $q$ of its $d$ coordinate descriptions with every slot margin within $\eta=K/\sqrt d$ of uniform in each entry.

For this fixed finite matrix, any probability vector satisfying the margin constraints to error $\eta$ lies within $O_{F,T}(\eta)$ in total variation of an exactly feasible one. Here is a direct proof. The approximate polytope is cut out by the simplex and two inequalities per margin entry. A vertex solves a square independent subsystem of the tight constraints, whose unique solution is affine in $\eta$. There are finitely many choices of subsystem. If a candidate occurs for arbitrarily small positive $\eta$, its value at zero is feasible by closure. All other candidates disappear below a fixed positive threshold. Each vertex is therefore within the claimed distance for small $\eta$, and convex combinations give the result.

The modulus of continuity of $-x\log x$ on $[0,1]$ is $O(\eta\log(1/\eta))$ at this scale. Thus $H(q)\le h_T(F)+O(\eta\log(1/\eta))$. There are at most $(d+1)^{|\mathcal E|}$ types and the number of ordered words of a type is at most $\exp(d H(q))$ by giving its letters the type probabilities. This proves the upper bound in (2). In the full support case (3) and nonnegativity of relative entropy give $H(q)\le-\sum_w q(w)\log\lambda(w)=h_T(F)+O(\eta)$, yielding the better error. When counting measure is feasible the total number of homomorphisms is exactly $\exp(d h_T(F))$, including at $\delta=1$.

## 5. Steiner blocks, families and bounded products

**Unordered Steiner powers.** For a tripartite triple pattern and a Steiner table $T$, compute (1) with the three roles distinguished and the full idempotent relation. To count actual embeddings in the single point set, the lower bound first takes the ordered cells of the marking, at density at least $\delta(1-1/n)$, and restricts to cells crossing a single disjoint role partition. A fraction at least $1/27$ survives for some partition. The outside and reserve argument applies in the full ambient table to these marked cells. Within-part injectivity and the partition ensure that the images are globally distinct. For the upper bound every unordered embedding induces a part-respecting description by the chosen parts of the pattern. All six reorderings of each block have the same typicality since the roles permute the finite alphabet of cells, so the upper marking descends to blocks. Dropping point-diagonal cells costs at most $1/n$ of the ambient density. This argument makes no assertion for a prescribed nontripartite pattern.

**Finite families.** The same upper marking works for every pattern. In particular for tripartite Latin powers and fixed $k$, the rate for monochromatic sets of $k$ distinct edges on exactly (or at most) $k+3$ vertices is the maximum of (1) over the finitely many eligible partite incidence patterns with all pairs separable. Each copy is counted a bounded number of times. For single-set Steiner systems this statement directly covers the subcount of tripartite configurations. The lower bound still applies to the full count.

**Different recurrent factors.** Suppose a fixed finite list of factors $T_j$ occurs with multiplicities $d_j$ all tending to infinity. Replace $dh_T$ by $\sum_j d_j h_{T_j}$ and $d$ in the error bounds by $\sum_j d_j$. Now each pair must be separated in at least one type. Concatenating the chosen separating maps gives a reserve embedding in one fixed product, and taking a fixed number of copies of that product gives the same density Hales–Jewett argument. Use [general hitting §5](general-hitting.md) with the finite menu of maximizing laws. For the upper bound impose typicality separately in every type, then apply the type argument separately. A type of bounded multiplicity that alone separates a necessary pair requires an additional argument. For instance, restricting all marked words to one fixed cell in that type can make the embedding count zero at positive density.

**Finite core.** More precisely take a fixed additional partite host $C_0$ with $b$ edges. Call a coloured marking of $C_0$ good if it admits a monochromatic homomorphism of $F$ separating every pair inseparable in all recurrent types. If some marking of density at least $\delta$ is not good, repeating it constantly over the recurrent coordinates gives no copies. Conversely if all such markings are good, a positive fraction of outside words have a core fibre of density at least $\delta$. Indeed the maximum density below $\delta$ on the finite core is a fixed number smaller than $\delta$. A positive fraction of these fibres have one identical good marking, hence one core homomorphism. Use the reserve argument on this positive-density set of outside words, requiring only separation of the other pairs. This proves the lower estimate. For $0<\delta<1$ the typical-word upper bound needs no core restriction and gains at most a constant factor from the core. These assertions are for the partite host. No assumption on the colours of different fibres is made.
