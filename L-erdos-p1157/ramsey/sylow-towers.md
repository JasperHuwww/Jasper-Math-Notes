# Word patterns for groups with bounded Sylow classes

[JOINT PROOF mod local inputs and literature, provisional, 2026-12-30] The inputs are [word towers §§2–4](../word-towers.md), [normal factors §3](../normal-factors.md) for the optional nonsoluble layer, and [nilpotent pivot §§1–6](../nilpotent-pivot.md) for the relative assertion only. The new group step is elementary and does not require a split extension.

## 1. Statements

Fix positive integers $c,h$. Let $G$ have a normal series of length at most $h$ with nilpotent factors, each term normal in $G$. Suppose **all Sylow subgroups of $G$ have nilpotency class at most $c$**. In particular this covers soluble groups of bounded Fitting height with that Sylow condition. A bound on derived length is sufficient in place of a bound on Fitting height. No restriction is imposed on the primes, exponents, orders or ranks.

For any finite palette, fixed $d$ and fixed finite list of pairs $(u_j,v_j)$ of words in $d$ letters, any colouring of $G^2$ has one common colour on
$$
                  (x u_j(g),y v_j(g))_{j}                          \tag{1}
$$
with probability bounded below by a positive constant depending only on the fixed parameters. Here $x,y,g_1,\ldots,g_d$ are independent uniform on $G$. This includes the four slots $(1,1),(g,1),(1,g),(g,g)$ at one specified pivot. At growing orders we get cubically many distinct monochromatic matched four-sets, using the $1/|G|$ cost of an identity step and bounded multiplicity. A sufficiently small fixed omitted fraction of cells is allowed by a union bound after completing the colouring.

A variant allows a possibly nonsoluble $G$, still with the Sylow bound. Suppose $B$ is a product of pairwise commuting subgroups $B_i$, each normal in $G$ of order at most a fixed $b$, and $G/B$ has the required nilpotent series. Then the same conclusions hold with additional dependence on $b$.

In both assertions if $G$ is instead a quotient of some growing group $\widetilde G$ by a normal subgroup $K$, and every nontrivial complex irreducible type of $K$ of degree at most seven has a conjugation orbit under $\widetilde G$ of size tending to infinity uniformly, the two-colour cubic theorem and strict half gap hold in $\widetilde G$ at the specified pivot. The relative assertion concerns two colours and near-half marks. No arbitrary-density conclusion on $\widetilde G$ is asserted.

## 2. Passing through a minimal supplement

Let $N\lhd G$ be nilpotent, and choose a subgroup $U$ minimal by inclusion among those mapping onto $G/N$. Then $G=N U$. Put $D=N\cap U$. Each maximal subgroup of $U$ contains $D$, since otherwise its product with $D$ is $U$ and it still maps onto $G/N$.

If $D\le H\lhd U$ and $H/D$ is nilpotent then $H$ is nilpotent. Indeed for any Sylow subgroup $P$ of $H$, its image is the unique Sylow subgroup at that prime of $H/D$. Thus $P D$ is normal in $U$. For every $u\in U$ the conjugate of $P$ by $u$ is a Sylow subgroup of $P D$. Sylow conjugacy inside $P D$ gives
$$
               U=(P D)N_U(P)=D N_U(P).
$$
The maximal-subgroup property gives $N_U(P)=U$. This holds at every prime, proving the assertion. This argument also proves nilpotence of $D$ for a minimal supplement to **any** normal subgroup, by taking $H=D$.

Take $N$ to be the first nontrivial term of the given normal series in §1. If $G=N$, use $U=1$. Otherwise $G/N$ has a series of length at most $h-1$. Pull it back to $U$. Its first nontrivial term, taken with the full inverse image of the identity included, is nilpotent by the preceding paragraph. Every higher factor is unchanged. Hence $U$ has such a series of length at most $h-1$ as well. This is the step keeping the height from increasing at each lift.

The Sylow bound passes to subgroups by containment in Sylow subgroups. Every nilpotent subgroup is the direct product of its Sylow subgroups, so $N$ has class at most $c$. The multiplication map $N\rtimes U\to G$ for the actual conjugation action is a surjection. Induction now represents $G$ as a quotient of a tower of at most $h$ nilpotent groups, each of class at most $c$, in the sense of word towers (1). Actions at later stages can be pulled back along a covering surjection. This proves the first assertion by [word towers §§2–3](../word-towers.md). The word input there uses [Bergelson–Leibman, Theorem 0.22, p. 5](https://people.math.osu.edu/bergelson.1/NilGPHJ.pdf#page=5).

For example any soluble subgroup of a product of groups of order at most $b$ satisfies the hypotheses uniformly. Its projections are soluble of derived length at most $b$, so the subgroup has derived length at most $b$. Each Sylow subgroup embeds in a product of $p$-groups of order at most $b$, hence has class at most $b$. Quotients of these soluble subgroups still satisfy both bounds. Normal factors internal to the subgroup need not be visible as individual coordinates.

## 3. Bounded normal factors under the soluble quotient

Choose a minimal supplement $U$ to $B$ as in §2. If $G/B\ne1$, the same argument gives the series bound $h$ on $U$ and the Sylow bound is inherited. When $G/B=1$ take $U=1$. The group $G$ is a quotient of
$$
                     \left(\prod_i B_i\right)\rtimes U
$$
with the product now external and the action preserving every factor. For the simultaneous word argument take the candidate list of [word towers §2](../word-towers.md) on $U$. In [normal factors §3](../normal-factors.md) the outside candidate list was obtained for a nilpotent group. Only the following two properties of the list are used there.

* Each fixed candidate has independent uniform starts and arguments on $U$.
* For every realization every colouring has a working candidate, with a fixed bound on the number of candidates.

Both hold here. The internal product-law palette argument then applies without change. In particular the internal direction entries all being identities at one coordinate still has probability $|B_i|^{-d}$ and makes the slots at that coordinate identical across the entire list. This proves the nonsoluble variant. The palette input for this step is the one in [dense fillings §§1–3](dense-fillings.md).

## 4. The relative assertion

For §2 one can apply [word towers §4](../word-towers.md) directly. For §3 take the joint image of the countably generated free group under all evaluations in the displayed covers. Its projection to the outside evaluations has a normal series with at most $hc$ abelian factors by the tower construction. Its kernel is locally finite, since it is contained in a product of groups of bounded order. Every fixed finite generating set has only boundedly many different coordinate readings up to an identification of the bounded groups. Thus this countable group admits a symmetric two-sided invariant mean with fresh steps by [nilpotent mean §§1,4–5](../nilpotent-mean.md). The estimate for the mean follows also from [mean interchange](mean-interchange.md). All substitutions into $G$ are permitted by lifting each generator. The proof in nilpotent pivot now applies with the word selection in §§2–3. This uses the orbit hypothesis on the actual kernel $K$, without a splitting assumption on $\widetilde G$.

The full Sylow condition in §1 is sufficient. The proof only needs the class bound on the nilpotent groups used in §2. In particular the theorem does not claim that towers always have bounded Sylow classes.

## 5. Checks

[DATA] [Local checker](check_sylow_towers.py) enumerated 282 subgroups on 19 finite multiplication tables and tested 258 minimal supplements, 75 with nontrivial overlap. There were 36 nonsplit choices of normal subgroup. Direct descent of the lower central series checked 652 nilpotent preimages in the supplement argument, of which 137 had both kernel and quotient nontrivial. The same file tests the finite signed permutation model of [mean interchange §2](mean-interchange.md) through degree five with 979 tensor entries and 1146 diagonal compression comparisons. It does not test the invariant-mean limit.
