# Bounded ranks in the derived group suffice

[PROOF mod the inputs of rank steps, provisional hand proof, 2026-12-30] We first give a step decomposition on nilpotent groups, allowing arbitrary ranks on their abelianizations. The Sylow rank of a group at $p$ means the maximum of the minimum numbers of generators over all subgroups of a Sylow $p$-subgroup.

## 1. Statement

The uniform positive-density square theorem [rank steps (1)](rank-steps.md) holds on **all quotients of arbitrary finite products of groups $G$ with all Sylow ranks of $G'$ at most a fixed $r$**. In particular there is no restriction on the number of generators of $G/G'$ or on the number of factors in the product. This includes arbitrary products of extraspecial groups of any sizes, at either parity of the prime, by the class-two case below. No extension to general subgroups of such products is inferred.

In fact for a finite $p$-group $P$ of arbitrary class it suffices to bound the rank of $P'$. Then the uniform law on $P$ is a product of boundedly many independent uniform laws on abelian subgroups. We use both the cyclic steps and the power filtration of [rank steps §§2–3](rank-steps.md). The automorphism argument below is supplied in full to specify uniformity in $p$.

## 2. A rank estimate for automorphisms of a powerful group

Let $N$ be powerful of rank at most $r$ and use the series $N_i$ of rank steps §2. For every $p$-subgroup $B\le\operatorname{Aut}(N)$ we show
$$
                              d(B)\le 3r^2,                        \tag{1}
$$
where $d$ is the minimum number of generators. Define $B_i$ by acting trivially on $N/N_i$, with $B_1=B$. The quotient $B/B_2$ embeds in the general linear group of dimension at most $r$ over $\mathbb F_p$, hence has order at most $p^{r^2}$. For $i\ge2$ there is an injection
$$
 B_i/B_{i+1}\ \longrightarrow\
 F_i=\operatorname{Hom}(N/N_2,N_i/N_{i+1}),\qquad
       \alpha\mapsto(x\mapsto \alpha(x)x^{-1}\bmod N_{i+1}).
$$
Indeed $N_i/N_{i+1}$ is central of exponent $p$, so for fixed $\alpha$ this is a homomorphism killing $N_2$. In particular $\alpha$ acts trivially on $N_i/N_{i+1}$, proving additivity in $\alpha$. Write $W_i$ for the image. Each $F_i$ has dimension at most $r^2$. The power map (2) of rank steps gives a surjection $L_i:F_i\to F_{i+1}$ by postcomposition.

For $i\ge3$, taking $\alpha^p$ for $\alpha\in B_i$ lands in $B_{i+1}$, and the next image is exactly $L_i$ applied to the current image. To check this, $\alpha$ fixes $N_2$ modulo $N_{i+1}$ by the preceding paragraph. It fixes $N_3=N_2^p[N_2,N]$ modulo $N_{i+2}$. Indeed work modulo $N_{i+2}$, where $N_{i+1}$ is central of exponent $p$ and $N_i$ commutes with $N_2$ by the commutator homomorphism in rank steps §2. The correction to an element of $N_2$ is thus central and disappears after taking its $p$th power. In a commutator with an element of $N$, the latter correction lies in $N_i$ and commutes with $N_2$, so both corrections disappear. As $N_i\le N_3$, iterating $\alpha$ on $x$ multiplies the correction $\alpha(x)x^{-1}$ by itself $p$ times modulo $N_{i+2}$. This proves the claimed formula, also at two.

Choose generators up to $B_2$ and then lifts of a basis of $W_2$. Start at $W_3$ with a full basis and in each $W_{i+1}$ adjoin lifts of a complement of $L_i W_i$ for $i\ge3$. The power step shows that these choices generate through each successive quotient. The total number used from layer three onwards is
$$
 \dim W_3+\sum_{i\ge3}(\dim W_{i+1}-\dim L_i W_i)
       =\sum_{i\ge3}\dim\ker(L_i|_{W_i})
       \le\sum_{i\ge3}(\dim F_i-\dim F_{i+1})\le r^2.
$$
All series terminate. This proves (1) without a rank estimate on any ambient automorphism group.

## 3. General $p$-groups of rank at most $r$

For such a group $D$ take a powerful characteristic subgroup $N$ of index at most $p^m$ where $m=r(\lceil\log_2 r\rceil+3)$ by [Symonds, Theorem 4.1](https://arxiv.org/pdf/1902.02888#page=5). For any $p$-subgroup $B\le\operatorname{Aut}(D)$ its images on $N$ and $D/N$ need at most $3r^2$ and $mr$ generators respectively. For the latter, each automorphism is specified by its values on at most $r$ generators, so there are at most $p^{mr}$ possibilities. Apply the estimate on $D/N$ to the kernel of the first image as well.

An automorphism fixing both $N$ pointwise and $D/N$ is determined by the list of $\alpha(x)x^{-1}\in N$ at $r$ generators $x$ of $D$, padding as necessary. Each difference centralizes $N$, since $\alpha$ agrees with the identity on the conjugates of elements of $N$. The list therefore defines an injective homomorphism from this remaining kernel into $Z(N)^r$. This abelian group has rank at most $r^2$. Combining the estimates on a subgroup and its successive kernels shows that all Sylow $p$-subgroups of $\operatorname{Aut}(D)$ have rank at most
$$
                           R=4r^2+mr .                             \tag{2}
$$
Only the prime of $D$ is asserted here. We may assume $r\ge1$ throughout.

## 4. The centralizer is controlled by alternating forms

Let $P$ be an arbitrary finite $p$-group with $D=P'$ of rank at most $r$. Put $C=C_P(D)$. It is normal and $P/C$ embeds into $\operatorname{Aut}(D)$, so has rank at most (2). Also $C'\le D$ and $[C',C]=1$. Thus on the finite abelian $p$-group $A=C/C'$ the commutator is an alternating biadditive pairing into $C'$. The latter abelian $p$-group is a product of at most $r$ cyclic groups.

For any alternating pairing on an abelian $p$-group with cyclic target, two isotropic subgroups sum to the entire domain. If the pairing is zero take the entire domain twice. Otherwise choose $u,v$ with pairing value of largest order. This value generates a subgroup containing every pairing value by cyclicity and the prime power hypothesis. From any point subtract multiples of $u,v$ to kill its two pairings with $v,u$ respectively. Hence the domain is the sum of $\langle u,v\rangle$ and their common perpendicular, a proper subgroup. Apply induction in the perpendicular and add $u$ to the generators of its first isotropic subgroup and $v$ to those of the second. This proves the assertion, including degenerate forms and elements of different orders.

Apply the two-subgroup assertion successively to each cyclic projection of the commutator pairing, splitting **each** subgroup produced at the previous stage. This gives at most $2^r$ simultaneous isotropic subgroups summing to $A$. Their full preimages in $C$ are abelian. Multiplying independent uniforms on these preimages gives the uniform law on $C$. Indeed their images sum uniformly on $A$ by the surjective addition homomorphism. Conditional on the images, even just the first factor contains independent uniform central noise on $C'$, giving the full fibre law. This argument does not require the preimages to commute with one another.

Use the $b(R)$ cyclic steps of rank steps §3 for $P/C$, lifting a generator of each cyclic subgroup arbitrarily to $P$. The uniform law on each lifted cyclic subgroup projects to the required uniform cyclic law. Multiplying the resulting lift by an independent uniform draw on $C$ gives the uniform law on $P$. Thus at most
$$
                               b(R)+2^r                            \tag{3}
$$
independent abelian subgroup steps suffice. In class at most two we can simply take $C=P$ and use the last $2^r$ steps alone.

## 5. The reduction from general groups

The condition on $G'$ passes to subgroups $L$ since $L'\le G'$. Take a minimal supplement $U$ to $G'$ in $G$. Then $U$ is nilpotent by [Sylow towers §2](sylow-towers.md) applied to the whole preimage of the nilpotent quotient. This includes $G=G'$ by taking $U=1$. Each Sylow subgroup $P$ of $U$ has $P'\le G'$, of rank at most $r$. Apply §4 to these Sylow subgroups in parallel. Each position gives an abelian subgroup of $U$. The uniform law of $G$ is $U_{G'}*U_U$ by constant fibre size.

Do this simultaneously on an arbitrary finite list of factors $G_j$. The product of the $U$ steps can be replaced by the identity across the list in at most (3) rounds by [product steps §2](product-steps.md). With this law removed, the uniform step on $\prod_j G_j'$ gives the desired bound by [rank steps §§5–7](rank-steps.md) on pairs of its left cosets of density at least $\delta/2$, of total mass at least $\delta/2$. Apply the comparisons backwards to obtain the stated uniform result. Passage to quotients is by pulling back the set.

For another application, if a soluble group has a fixed bound $h$ on the length of a series of nilpotent factors as in Sylow towers, one may replace the rank assumption on $G'$ by a bound on the ranks of **the derived subgroups of its individual Sylow subgroups**. In the repeated minimal supplements of rank steps §4 every Sylow subgroup used in a nilpotent layer is contained in an original Sylow subgroup. Apply (3) to each layer, giving at most $h(b(R)+2^r)$ abelian steps and hence the same product and density conclusions. This last assertion assumes the height bound separately.

## 6. Finite checks

[DATA] [Derived-step checker](check_derived_steps.py), seed 11571002. Tests used actions by $5$ on cyclic groups of order 16 and 32 and by $4$ on the cyclic group of order 27, in each case by a cyclic group of the full order of that action. The script constructs actual automorphisms by testing the generator relations and generation, then checks the two-generator Cayley edges. For 177 automorphism and filtration-level pairs it tested 41,355 elementwise power identities, including 14,208 with nonzero next reading. The simultaneous pairing test used 72 random lists of one to three forms on groups of exponents $2,8,9,5$, including mixed orders. It checked 171 proper recursive splits and 336 isotropic parts, including the exact distribution of all 72 final sums. These are tests of the finite mechanisms. They give no independent verification of the full rank bound or density theorem.

## 7. Transfer to actual blocks

Fix $t\ge2$, $k\ge t+1$ and a fixed number of colours on a family of $k$-sets of an $n$-set, with each $t$-set contained in at most one block. Suppose at least $\xi n^{t-2}$ sets $T$ of size $t-2$ admit the following data, for fixed $\xi>0$. On at least $\xi n^2$ blocks containing $T$ choose one triple per block outside $T$, one point from each of three disjoint parts. Assume each part is injectively labelled in its own copy of a group as in §1 of order at most $C n$, so that all chosen triples obey the multiplication table in those labels. The constants $C,r$ are uniform. The groups, parts, labels and choices may vary with $T$.

Then there is a colour containing
$$
      \Omega(n^{t+1})
      \quad\text{distinct unordered four-block sets on at most}\quad
      4(k-t)+t+1\text{ points}.
$$
Indeed at each link a largest colour contributes a fixed positive density of the group board. Two chosen blocks cannot give the same cell by uniqueness on the two row and column points together with $T$. The group order is $\Omega(n)$ by the cell count. Thus §1 gives $\Omega(n^3)$ monochromatic four-sets at the link, after removing trivial steps. Their covered points number at most $(t-2)+7+4(k-t-1)$. A fixed four-block set can occur at at most $\binom{k}{t-2}$ choices of $T$, and the palette size is fixed. This is the link transfer of [product steps §6](product-steps.md) with the enlarged class of groups. It imposes a hypothesis on the selected link triples. General Steiner systems are not known to meet it.

The [four prime reduction §§3–5](../four-primes.md) concerns a different transfer. For fixed $p,k$ the groups $(C_{p^j})^k\rtimes P$ there have uniformly bounded Sylow rank since a subgroup meets the base in rank at most $k$ and has image of bounded order. Hence our bound covers unrestricted direct products of these groups. The group generated by the evaluation functions is a **subgroup** of such a product. The quotient argument in §5 does not pass to this subgroup.
