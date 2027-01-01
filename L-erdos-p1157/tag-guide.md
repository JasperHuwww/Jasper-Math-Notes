# Which two-cycle cores can be forced?

Research guide to [§§12.867–878](attack-log.md). Local hand arguments with finite checks, 2027-01-01. The arguments in this guide are provisional. No independent review, formal certification or priority claim. General BES(7,4) remains open.

## 1. Main point independent of the extension

[Latin three links](latin-three-links.md) proves a lower bound of $c_\delta n^4$ for the five-entry configuration $K_{2,3}$ in every partial Latin table $M$ with $|M|\ge\delta n^2$, at large $n$. Two disjoint branch entries $(x,y,z),(x',y',z')$ have intermediate entries on each of $(x,y'),(y,z'),(x',z)$. The nine original points are distinct within their parts, three on each axis. The six meetings are distinct.

The shortest proof uses the matching inequality (2) there, a common coarse class for $x,x'$, and ordinary triangle removal, proved in §6. At fixed values of one coordinate on each branch, the kernel left over from the other two tests is a product of two vectors, so one operator norm suffices. The common-class kernel only serves to compare a coarsened integral. Using literal equality of the two coordinates at this step would leave an uncontrolled error. Section 7 also gives a product example excluding a lower bound by an absolute positive multiple of $\delta^5 n^4$ over varying densities.

## 2. A simultaneous recording on the entire input

One can keep every entry and append any fixed positive number $b$ of names from new parts of size $J=\Theta_b(n)$. On a selected new column choose up to four names, take all records there, and draw the bipartite graph of records versus their points **outside that column**. Delete leaves until no more remain. Count independent cycles of a connected component by edges minus vertices plus one.

| Names allowed | Whole components before leaf deletion | Cores |
|---|---|---|
| Two | Trees | Empty |
| Three | At most one cycle per component | A cycle if nonempty |
| Four | At most one component of rank at least two | Its rank is two, except that an old Pasch gives rank three |

Each component in the table has $O_b(\log(2n))$ records. The same choice works on every new column, including meetings on every other column. Any four records span at least $4(3+b)-5$ points, except for original Pasches. Each actual witness is rainbow in every new column. Its unordered set of four names is an **injective** code in that column. The exact counting instruction is in [tag four §6](tag-four.md).

The route to all these conclusions is [tag resampling](tag-resampling.md), [tag triples](tag-triples.md), then [tag four](tag-four.md) including §§5–6. The proof of the resampling lemma uses symmetry for conditional means. Small Hamming changes of the streams and votes control the prefix scores on one common event, using second moments of the occurring bounded-size degrees. A weighted tree bound pays for subsequent repair. The main combinatorial estimate in its application is the pinned placement bound for arbitrary overlap, **including all previously pinned values**. At the last peeling step the apparently problematic five-record pattern is not three-axis colourable. An independent sequential alternative for the two-name conclusion is [tag forests](tag-forests.md), with $25n$ names on a single new column or $22n$ on a free input, and [tag columns](tag-columns.md) for all columns. The three- and four-name arguments use a larger constant.

[Tag profiles](tag-profiles.md) compares one common colouring with a splitting on actual old entries and independent tags. The two-sided uncoloured comparison against prescribed lists holds simultaneously with the core bounds. After padding, each triple projection using a tag has hereditary (H) at all pivots, with
$$
          \mathbb E_s b_\square(g\overline{f_s})
                     \le\min(b_\square(f),b_\square(g))+o(1).
$$
Here $f_s$ is the matched crossing pullback and $b_\square$ the alternating box fourth power. The proof uses [crossing integrals §4](crossing-integrals.md). We cannot require the same estimate of the original projection. The odd cyclic group and circle examples of [crossing extension §§8–9](crossing-extension.md) remain available even with all the new restrictions. Thus the restrictions still admit examples with no cubic lower bound on the number of original witnesses.

## 3. What is forced and what remains

Already with one new column, consider the nonempty cores of rank two. Lengths below count incidence edges. Each line in this table concerns **different** unordered four-name sets.

| Branch nodes | Lengths of the three connecting paths | Records | Conclusion |
|---|---|---|---|
| Two old points | $2,4,4$ | Five | $\Omega_\delta(n^3)$ codes by [tag five §2](tag-five.md) |
| Two records | $4,4,4$ | Five | $\Omega_\delta(n^3)$ codes by [Latin three links §5](latin-three-links.md) |
| Two records | $2,4,4$ | Four | Exactly the seven-point witnesses, existence unresolved |

For the last line the core uses only old meetings. With one new column this is automatic. The three paths there connect the two entries intersecting every other entry. For a Pasch-free input, forcing that last line in every sufficiently large dense extension in this class is equivalent to BES. A putative free sequence admits the extension, and conversely the original projection is itself partial Latin. Positive density is measured at fixed order ratio. An old Pasch would already be a witness on six points.

The first line has the desired path lengths but branches at points. The second has the desired branch type but both branch entries are disjoint and have the same tag. A proof must do more than guarantee two cycles. In particular it cannot simply identify the branch tag with their common old point. Properness requires the branch tags to differ if the entries meet.

## 4. Local finite checks

* [Resampling bookkeeping](code/check_codex_tag_resampling.py) checks 5,466 proper cyclic axis strings, 65,532 overlap patterns, 90 roots of small tables, 3,750 backward trees with 48,750 prefixes and 2,000 vote comparisons. These checks cover combinatorial steps, not the limiting concentration estimates.
* [Pinned core checks](code/check_codex_tag_cores.py) considers abstract cores through six records, using a dynamic programme for the least placement exponent over all deletion orders. It tests 987 pin sets at two or three classes, 13,708 on the free four-class test, and 12,578 with literal three-axis colourability for the old meetings. Counts include repeated shapes across tests. The negative control fails if both the free condition and the axis restriction are dropped. The abstract core tests are necessary-condition tests and do not assume actual realizability.
* [Links and codes](code/check_codex_tag_links.py) examines 53,640 name restrictions, with 110 accepted systems, 305 witnesses, 43 point-branch and 15 record-branch five-entry cores. It checks 288 common-class identities and bounds, 198 Walsh operator bounds and all 4,096 ordered sign-chart pairs in the example of Latin three links §7. This uses small sample assignments, not simulation of the asymptotic construction.

All three files passed locally. The previous [switch guide](crossing-guide.md) and [earlier research map](crossing-results.md) describe the other reductions. The main earlier algebraic proof path for the first three stages is [fixed-exponent twisted fields](twisted-all-pivots.md).
