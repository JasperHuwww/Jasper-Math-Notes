# Replacing the list of triangles on all four faces at once

[PROOF, provisional hand proof] The inputs are [rooted triangle chains](rooted-triangle-chains.md), [catalogue rounding §1](crossing-catalogue.md) and [star integrals §§1–5](crossing-integrals.md). This version gives each **position** its own capacity. In [disjoint packings](triangle-chain-packings.md) all positions drew on the very same capacity. The distinction permits near-full replacement on four projections simultaneously.

## 1. Four links of the original cube

Let $A$ be partial Latin on three $n$-sets and use any list of loose triangles, identified with flags $(r,p)$ in the notation of [three root tests](three-root-tests.md). Record the list by the following subset of $Y\times Z\times Y\times Z$, using separate copies of the repeated parts:
$$
 \mathcal D=\{(b,t_p,s_p,z):(r,p)\text{ in the list},\
                         r=(a,b,z)\}.                            \tag{1}
$$
Call a set of quadruples a partial Latin cube when any three coordinates determine the fourth. This is automatic in (1). In fact each record satisfies the equality
$$
                         T_b t=N_zs=p
$$
between two partial Latin outputs. A link means the triple table at a fixed value of one coordinate. Every link of (1) is a relabelled subtable of $A$.

For instance fixing $b$ relabels $t\mapsto T_b t=p$, changing the triple $(t,s,z)$ to $(p,s,z)$. Fixing $t$ gives the same cell by relabelling $b$. Fixing $s$ or $z$ uses the other equality and gives $(p,b,t)$. All relabellings are injections on their domains. If $|A|\gg n^2$, the list of all triangles has $|\mathcal D|\gg n^3$ by the shadow triangle count.

## 2. Simultaneous statement

Fix $h\ge2$ and $\epsilon>0$. Give the flags a bounded palette of arbitrary colours. There is a family of chains indexed by $\omega$, with the notation of rooted triangle chains, such that
$$
 |\mathcal D|-\epsilon n^3\le\#\{\omega\}\le|\mathcal D|,
 \qquad
             T_{ij}=\{(b,t_i,s_j,z)_\omega\}.                     \tag{2}
$$
All $h^2$ positions (1) of triangle-chain-packings in each chain have the same colour. A flag is used at most once in **each** position. If all witnesses in a containing table are subcubic we can require the reverse holes of rooted triangle chains (2) as well. If the original input has the repeated-rectangle bound of that note §4, the last two extra rows on each pair can also be taken distinct.

* $T_{ii}$ is a sublist of $\mathcal D$ of size $\#\{\omega\}$ for every $i$.
* For every $i<j$, $T_{ij}$ is a partial Latin cube of this same size disjoint from $\mathcal D$. Each of its four triple projections is contained in the corresponding projection of $\mathcal D$, missing at most $\epsilon n^3$ triples. Moreover the four completions in $\mathcal D$ have the same colour. Each individual quadruple of $T_{ij}$ modifies the output of the equality in §1 from $p_i$ to $p_j\ne p_i$.
* For all $i<j$ these cubes are pairwise disjoint as quadruple sets. Equality would determine the same two ordered points in both chains, but their assigned index positions need not be the same. To obtain this **additional** disjointness we use the small-collision deletion in §4 below. Without that deletion the other assertions still hold.
* After omitting $o(n)$ values on each of the four axes, **all** the links at retained values of **every** $T_{ij}$ with $i<j$ have the hereditary linear estimate
$$
          \mathbb E_s b_\square(g\overline{f_s})
              \le C^4 \min(b_\square(f),b_\square(g))+o(1)       \tag{3}
$$
  at every pivot. Here $b_\square$ is the alternating box fourth power, $s$ denotes the link pivot regardless of its original name and $f_s$ is its matched pullback extended by zero. The estimate holds uniformly for complex arrays of modulus at most one and every partial subtable. It implies (H) with $\|W h_f\|_2^2\le C^4 b_\square(f)+o(1)$ as in star integrals §4. The constant $C$ depends on $h,\epsilon$ and the palette bound. One may discard from each chain family the chains incident to the exceptional values in any used slot, at a cost $o(n^3)$, and start with $\epsilon/2$. Then (3) holds on all links.

At fixed $b,z$ even a reverse $T_{ji}$ for $i<j$ is a partial matching $t_j\mapsto s_i$. Its (3) holds at fixed $b$ with pivot $z$ and at fixed $z$ with pivot $b$. There is no claim of the other projections or the other link tests on the reverse. In the actual free case both triples $(b,t_j,s_i)$ and $(t_j,s_i,z)$ are outside the corresponding projections of $\mathcal D$ by the reverse holes. In contrast, the other two triples come from the main flags.

To verify the forward projection assertions, for $(b,t_i,s_j,z)$ the faces omitting $s_j$ and $t_i$ come from the main flags $i,j$ respectively. The other two come from the extra flags $ij,+$ and $ij,-$. Each position is used injectively, and each triple in $\mathcal D$ has a unique completion there. These facts also show that all mappings at fixed $b,z$ just used are matchings, using the two main positions.

## 3. Bounded fractional weights

Use one vertex for each (flag, position) and an edge of size $d=h^2$ for each permissible chain, respecting its colour, the distinctness requirements and the applicable extra conditions. Give each vertex capacity one and each edge capacity $K n^{1-h}$. For any fixed $\eta>0$ the maximum fractional weight is at least $|\mathcal D|-\eta n^3$ with $K$ a sufficiently large constant. The assertion is immediate for $|\mathcal D|\le\eta n^3$.

Indeed otherwise finite linear programming duality gives nonnegative vertex prices $a_{v,j}$ and edge prices $q_e$, truncated at one, of total cost
$$
            \sum_{v,j}a_{v,j} + K n^{1-h}\sum_e q_e
                        < |\mathcal D|-\eta n^3 ,
$$
covering each edge by prices of sum at least one, including its own price. At least $\eta n^3/2$ flags have $\sum_j a_{v,j}\le1-\eta/2$, since $|\mathcal D|\le n^3$. Bin each of the $d$ prices at accuracy $\eta/(4d)$ and use the largest class of a single original colour. The list still has positive density. It produces $\Omega_{\eta,h}(n^{h+2})$ chains, with dependence also on the palette bound, by rooted triangle chains. The selected vertex prices on any one sum to at most $1-\eta/4$ by comparison to the price vector of any one member of the class. Thus $q_e\ge\eta/4$ there, impossible for large enough fixed $K$.

By the two-flag bound of [triangle-chain packings §2](triangle-chain-packings.md) the summed pair load is $O_h(K/n)$. Different positions with the same underlying flag cannot be used together. Apply catalogue rounding with $N=n^3$. For concentration tests on the resulting matching we may specify in advance $\exp(o(n^3))$ bounded functions on chains and preserve their fractional integrals up to $o(n^3)$ simultaneously. Include the constant.

## 4. Extra deletions and link tests

A fixed output quadruple at any specified $i\ne j$ allows at most $n^{h-2}$ candidate chains. It specifies $b,z,p_i,p_j$. We may arrange that different selected chains do not supply identical quadruples even across the distinct off-diagonal positions. Here are details of the modification of catalogue rounding. In the independent proposals of that proof at each of its fixed number of rounds, the conditional proposal probabilities are at most $O(K n^{1-h})$, with constants also depending on the rounding parameters. Hence two different candidates are both proposed in the entire process with probability $O(K^2 n^{2-2h})$, by conditioning in chronological order or by independence in a common round. There are $O_h(n^4 n^{2h-4})$ candidate pairs sharing an output, so the expected number is $O(n^2)$ for fixed rounding parameters. The successful rounding event has probability bounded below for fixed tolerance by [catalogue rounding §4](crossing-catalogue.md). We can delete every colliding candidate at loss $o(n^3)$ there, letting the fixed tolerance decrease slowly afterwards. Within a chain the two index values are read separately from the two injections. This establishes the additional disjointness.

At a fixed off-diagonal position put $K_{ij}(b,t,s,z)$ equal to $n$ times the sum of fractional edge weights supplying that quadruple. The candidate bound gives $0\le K_{ij}\le K$. With $\nu_{ij}=n1_{T_{ij}}$, the catalogue comparison says
$$
             \sup_\phi|\mathbb E(\nu_{ij}-K_{ij})\phi|=o(1)
$$
on the prescribed lists of tests. For each choice of link axis and each of its $n$ values, use any member of the star-integral catalogue at scale $n^2$, chosen separately at each value. The total log size is $n\,o(n^2)=o(n^3)$. Include phases from $\{1,-1,i,-i\}$ independently to measure absolute discrepancies. The mean over link values of the supremum of the single-link discrepancy is then $o(1)$. Discarding $o(n)$ values makes the supremum $o(1)$ uniformly, for the finite list of positions and orientations. By the one-endpoint hypotheses and [star integrals §§1–4](crossing-integrals.md), (3) follows. For the reverse positions use only the two stated link/pivot choices, where the endpoint hypothesis is immediate. The optional final deletion of exceptional values is legitimate by heredity. Each fixed value at each used position occurs on at most $n^2$ chains by its main flag.

## 5. The composition constraint

Let $L_{ij}$ at fixed $b,z$ be the matching $t_i\mapsto s_j$. For $i<j<k$ on the whole indicated domain one has
$$
                      L_{jj}=L_{ij} L_{ik}^{-1} L_{jk} .          \tag{4}
$$
Composition is right to left. Start at $t_j$, move to $s_k$, back to $t_i$, then to $s_j$. The intermediate matching identities use the uniqueness in each main position at that root. In particular with $h=3$ each link of the middle diagonal in the $b$ or $z$ direction is recovered as a three-factor composition using only **forward** cubes, each with (3) on all four link families. The $b,z$ matchings are synchronized across the two directions of this construction.

If the original input were dense and free, use its full triangle list and any fixed loss below half its normalized size. The middle diagonal has positive density, and **all** its links are free. The same holds with a subcubic input and mean normalized witness counts tending to zero in its links. Conversely BES would force a witness in a link of every positive-density middle diagonal, since some link is dense. This gives another equivalent existence question, now with three individually controlled factors having nearly the same four projections. It supplies no rule for transferring (3) to the composite. Taking a vanishing coverage loss does not give a uniform bound on $C$.

For obstructions to both improvements even with no Pasches and subcubic counts, see [coverage loss](triangle-cube-loss.md). Section 5 there also explains the role of the stronger balance request in [disjoint packings](triangle-chain-packings.md).

**Sharper coefficient.** In (3) and its walk consequence one may take $C^4=K$ for the fractional cap multiplier of §3. See [linear cap §§1–3](crossing-linear-cap.md).
