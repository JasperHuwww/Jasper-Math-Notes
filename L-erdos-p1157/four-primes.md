# Four prime-power tests for a prescribed matching direction

[PROOF mod local transfers, provisional hand proof] The application is the **one**-pivot problem on finite group tables. The reduction of density bounds in §§2–4 needs no assumption on perfect groups or on Sylow classes. In particular it bypasses the small projective image lemma of [seven images](seven-images.md).

## 1. Statement

For a family of finite groups write (D) for
$$
 \forall\delta>0\quad\exists c(\delta)>0\quad
 \Pr_{x,y,g}\{(x,y),(xg,y),(x,yg),(xg,yg)\in A\}\ge c(\delta)
                    \quad\text{if } |A|\ge\delta |G|^2,            \tag{1}
$$
where $x,y,g$ are independent uniform on $G$. In the table $xy^{-1}$ the matched cells are on the main diagonal. We include all steps, even the identity.

**Density reduction.** Fix $d$. For finite groups $H$ embeddable in products of unitary groups of degrees at most $d$, it suffices to have (D) uniformly on their $p$-subgroups for each prime $p\le d$. In particular the following are equivalent.

* All finite groups separated by unitary representations through degree $d$ have (D).
* For each prime $p\le d$, the finite $p$-groups separated by such representations have (D).
* For each prime $p\le d$, the single sequence of finite groups constructed in §4 has (D).

The first assertion with specified subgroups is relative to the given family. It requires no closure under arbitrary direct products in its hypothesis.

**One-pivot consequence.** For an arbitrary family of finite groups $G$ it suffices to have (D) on the $p$-subgroups of $G$ for $p=2,3,5,7$ to get both a uniform cubic two-colour lower bound and a strict half gap with cubic supersaturation on marks at one prescribed pivot. In fact one only needs the condition for the $p$-subgroups of the simultaneous quotient $Q_7$ from [quotient vectors §5](quotient-vectors.md). The universal four sequences in §4 for $d=7$ also suffice. We do **not** prove (D) on these four sequences. This sufficiency for the one-pivot conclusion is not claimed to be an equivalence with that conclusion.

## 2. Bounded normal series

We give the transfer in detail. Take a collection of finite groups $H$, each equipped with an ascending series of normal subgroups of length at most $\ell$, all terms normal in $H$. Assume its factors are abelian or direct products of groups of order at most $b$. Suppose all nilpotent subgroups of the groups $H$ have (D) with a common bound. Then the groups $H$ themselves have (D) with a bound depending only on the nilpotent bound, $\ell,b$.

The tool is [product steps §2](ramsey/product-steps.md). If a subgroup $L$ has (D), in any four tests a step $u h v$ with $h$ uniform in $L$ may be replaced by $u h' v$ with any probability law on $L$, when deducing vanishing for the new step from vanishing for the original one. Here $u,v$ and the law may depend on the outside data. The two starts must be independent uniform, also independent of the outside data and of the step. In the common-step convention, a test of success at a fixed $t$ gives the dense set of successful starting pairs $(p,q)$ at $t$. From a square in this set with step $h$, select the four tests at $(p,q),(ph t,q),(p,qh t),(ph t,qh t)$. This gives step $h t$. To work on $u L v$, partition $xu,yu$ into left cosets of $L$, absorbing $u^{-1}$ and $v$ in the unshifted and shifted slots respectively. The conditional form follows by averaging over outside data. Equivalently a conditional success $\delta$ after replacement gives at least $(\delta/2)c(\delta/2)$ before it in aggregate. Thus a bounded number of such replacements is valid. In particular for $J=L_1L_2$ a set product of two subgroups satisfying (D), the product of independent uniform steps is uniform on $J$, since every fibre has size $|L_1\cap L_2|$. Replace both by identities to get (D) for $J$.

Induct on the series length. Let $N$ be the penultimate subgroup. It satisfies (D) by induction. Every $N\le J\le H$ with $J/N$ abelian has (D) uniformly. In fact choose a minimal supplement $U$ to $N$ in $J$. Then $A=U\cap N$ lies in every maximal subgroup of $U$. Since $U/A$ is abelian every maximal subgroup of $U$ is normal, hence $U$ is nilpotent. To see the last step, if a Sylow subgroup has proper normalizer choose a maximal subgroup containing its normalizer. This maximal subgroup is normal, so Sylow conjugacy inside it would give the entire group as its product with that normalizer, impossible. Now $J=NU$ gives the assertion.

If the final quotient is abelian this finishes the induction. Otherwise write $H/N=\prod_i S_i$ with $|S_i|\le b$. Keep a probability law on $H$ uniform in the fibres of $H\to H/N$ and independent across coordinates **in the quotient**. Initially take the uniform law. Use the cyclic-subgroup rounds of [product steps §3](ramsey/product-steps.md), in the form suggested by [rank steps §5](ramsey/rank-steps.md) but with a single kernel $N$ shared by all factors. At each coordinate list all nontrivial cyclic subgroups in decreasing order, padding to $b$ rounds. When $C_i$ is processed the law contains $(|C_i|/|S_i|)U_{C_i}$, since no previously removed generator can belong to $C_i$. In that sublaw move just the generators to the identity. Independently sample the flags for the selected sublaws, leaving idle coordinates unselected. Keep all other mass as it was.

Condition on the flags and the unselected quotient entries. The old full step is uniform in a single translate of
$$
             J=\pi^{-1}\left(\prod_{\text{selected }i}C_i
                         \ \times\!\!\prod_{\text{unselected }i}1\right),
                   \qquad \pi:H\to H/N .
$$
This follows from uniformity on the full fibres and uniformity on the selected subgroups. The new law is supported on that very translate. We have $J/N$ abelian, so the preceding comparison applies in one round, uniformly even with arbitrarily many selected coordinates. After at most $b$ rounds the law is uniform on $N$. One last comparison gives the identity law, for which the success in a mark of density $\delta$ is $\delta$. This proves the claimed induction. There was no need for a homomorphic section or for independent coordinates in the kernel.

## 3. Applying the series argument

A subgroup of a product of groups of order at most $b$ has a series as in §2 of length bounded by $b$. Take actual projections $J_i$ and for each nontrivial projection choose a minimal nontrivial normal subgroup $B_i$. Pass to the image in $\prod_i J_i/B_i$, in which the order bound drops. The kernel projects to a normal subgroup of each $J_i$ contained in $B_i$, hence to either $1$ or $B_i$. By the elementary minimal normal subgroup argument of [seven images §2](seven-images.md), each $B_i$ is a direct product of simple groups of order at most $b$. The kernel thus embeds as a subdirect product of simple groups after discarding trivial projections. It is itself a direct product of simple groups from the list. Indeed in adding one more simple coordinate, the subgroup supported only on it is either full or trivial. In the latter case projection onto the preceding image is an isomorphism, and in the former case the new factor splits off. This proof includes the cyclic simple groups. Pull back the inductive series.

Take now $H\le\prod_i U(d_i)$ as in §1. We may restrict to finitely many coordinates by finiteness of $H$. By [independent groups §2](independent-groups.md) each actual projection has an abelian normal subgroup of index bounded by $b(d)$. Apply the preceding paragraph to the joint quotient image. Its kernel is abelian, so §2 applies with one more term.

For a nilpotent subgroup use its direct product decomposition into Sylow subgroups. At primes $p>d$ each coordinate image of a $p$-group is abelian by the monomial argument below. All these primes together therefore require just one abelian step. Abelian groups have (D) by the tetrahedron argument of [product steps §2](ramsey/product-steps.md), using [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6). At each of the boundedly many other primes use the given (D) bound on the actual Sylow subgroup. This proves the relative density assertion by the set product comparison. In fact the nilpotent subgroup input to §2 can be replaced by its Sylow inputs in this way whenever the other primes together are abelian.

## 4. Explicit universal sequences

A complex irreducible unitary representation of a finite $p$-group has a monomial basis and degree a power of $p$. Here is an induction. Pass to the faithful image. If it is nonabelian take a noncentral element of the second centre. It generates together with the centre an abelian normal subgroup. There are at least two simultaneous eigenspaces since the element does not act by scalars, and the group permutes them transitively. Choose one eigenspace and use its stabilizer, a proper subgroup. This acts irreducibly there since the translates of an invariant subspace give an invariant subspace in the full representation. By induction take a monomial basis there and transport it by coset representatives. This yields a monomial basis on the full space. The degree is multiplied by a power of $p$. The abelian case is immediate.

Let $k$ be the largest power of $p$ at most $d$ and $P$ a fixed Sylow $p$-subgroup of the symmetric group on $k$ letters. For $r\ge1$ put
$$
                  B_r=(C_{p^r})^k\rtimes P .
$$
Every finite $p$-group separated in degrees through $d$ embeds in a product of copies of some $B_r$. Use one coordinate per irreducible constituent in the separating family, pad the dimension to $k$ and conjugate the permutation image inside $P$. The scalars in the transported basis are roots of unity of $p$-power order by the construction from the one-dimensional case, so a sufficiently large $r$ works.

Define $T_r$ to be the subgroup of $B_r^{B_r^r}$ generated by the $r$ evaluation functions $(z_1,\ldots,z_r)\mapsto z_j$. In other words take the joint image of the free group on $r$ letters under all evaluations in $B_r$. It is a finite $p$-group separated in degrees through $k$. Every group just considered is a quotient of some $T_r$, by increasing $r$ to bound the number of generators too. Evaluate the $r$ formal generators at a generating list, padded by identities. Any two words equal in $T_r$ are equal at that list in every coordinate of the embedding, so this is well-defined and onto. Increasing $r$ permits the old $B_r$ as a subgroup and unused generators can be ignored. Since (D) descends along quotients by pullback, this proves all the equivalences in §1.

For $d=7$ the four bases are
$$
\begin{array}{c|c|c}
p& k &P\\ \hline
2&4&D_8\\
3&3&C_3\\
5&5&C_5\\
7&7&C_7 .
\end{array}
$$
Here $D_8$ has order eight. The $T_r$ are subgroups of large products. A theorem about the unrestricted direct powers of $B_r$ alone does not give the needed conclusion for the $T_r$.

## 5. The single matching direction

Apply §§2–4 to $H=Q_7$, the simultaneous image of the irreducible representations of an arbitrary $G$ of degrees two through seven. Each $p$-subgroup of $Q_7$ is a quotient of a $p$-subgroup of $G$ by taking a Sylow subgroup of its preimage. Thus either sufficient hypothesis of §1 gives (D) on $Q_7$. Apply [quotient vectors §4](quotient-vectors.md) and [local flips §5](local-flips.md), including the crossing estimate of [group crossing](ramsey/group-crossing.md). This proves the stated one-pivot consequence.

Conversely, from a sequence defeating that one-pivot conclusion, at least one of the four sequences $T_r$ above must fail (D) at some fixed positive density. Indeed otherwise $Q_7$ has (D) and the contradiction applies. Bounded $r$ cannot carry a failure because of the identity step. The new reduction does not identify the density of a possible bad mark with one half. It gives no converse from failure of (D) to failure at half.

## 6. An unconditional criterion using just one commutator layer

Here is a sufficient hypothesis on the **original** arbitrary groups $G$, without any representation conditions on them. Write
$$
      a(P)=\dim_{\mathbb F_p}\ P'/\big((P')^p\gamma_3 P\big)
$$
for a finite $p$-group $P$, where $(P')^p$ denotes the subgroup generated by the powers. Suppose that for each $p=2,3,5,7$ some subgroup $P$ of bounded index in a Sylow $p$-subgroup of $G$ has bounded $a(P)$. Bounds can vary with the prime. Then the prescribed-pivot cubic two-colour and strict half-gap conclusions hold. In particular it suffices to bound the number of generators of **the class-two derived layer** $P'/\gamma_3 P$. No rank bound on the abelianization, no bound on the nilpotency classes, and no condition at all on the other Sylow subgroups is needed.

This results from the next equivalence inside fixed-degree representations. For each fixed $d$ and $p$, on finite $p$-groups $P$ separated in degrees through $d$,
$$
        a(P)\text{ bounded}\quad\Longrightarrow\quad
               P\text{ has an abelian subgroup of bounded index}.    \tag{2}
$$
In particular allowing a bounded-index change on the left makes this an equivalence. We give all details since passing from a layer of the original Sylow subgroup to **all subgroups** of the image is important.

**Generating inside the group.** In any finite $p$-group choose $a=a(P)$ commutators whose images give a basis of the displayed space. Let $J$ be generated by their at most $2a$ arguments. Then
$$
                               J'=P'.                              \tag{3}
$$
Indeed $J'$ maps onto $P'/\gamma_3P$, since in this finite abelian $p$-group generation modulo $p$ suffices. For each $i\ge2$ we have
$$
                  \gamma_i P=\gamma_i J\ \gamma_{i+1}P .
$$
The base case was just proved. Given this identity, $\gamma_{i+1}P$ modulo $\gamma_{i+2}P$ is generated by differences under conjugation by $g\in P$ of weight-$i$ left-nested commutators in the generators of $J$. Replace each conjugated generator by its original value times an element of $J'$ modulo $\gamma_3 P$, using the base case. The discarded errors do not affect a weight-$i$ commutator modulo $\gamma_{i+2}P$. The difference of the remaining commutator from its original value belongs to $\gamma_{i+1}J$. These two substitution bounds follow by nesting the product identities for commutators, using $[\gamma_u P,\gamma_v P]\le\gamma_{u+v}P$ and likewise in $J$. This proves the induction. Descend from the last term of the finite lower central series to get (3). In particular no generating bound on $P$ itself has been inferred.

**Separating the derived group.** The abelian normal subgroups of bounded index in the matrix projections of $P$ give a joint abelian normal subgroup $A$ with $P/A$ embedded in a product of groups of order at most $b(d)$. Hence $|J/(J\cap A)|$ is bounded in terms of $a,d$. Indeed the number of distinct readings of $2a$ generators in groups of order at most $b(d)$ is bounded. The subgroup $J\cap A$ is abelian of bounded generator number by coset rewriting. For example take a list of representatives for its cosets in $J$ and telescope a word over generators and inverses one letter at a time. This gives at most $4a[J:J\cap A]$ generators. Therefore the elementary abelian group
$$
                     Z=\{z\in Z(P'):z^p=1\}
$$
has bounded dimension. Its intersection with $J\cap A$ has bounded dimension by the generator bound for that abelian group, and its quotient by this intersection has bounded order by (3).

Pick at most $\dim Z$ original matrix coordinates that jointly separate $Z$, each one reducing the dimension of the remaining kernel. They jointly separate **all** of $P'$. In fact any nontrivial normal subgroup of a finite $p$-group meets its centre in a nontrivial subgroup by the class equation, and hence meets the central elements of order $p$. Apply this to the joint kernel within $P'$. Now cut down $P$ to the preimage of the product of the abelian normal subgroups at these selected coordinates only. The index is bounded. The commutator subgroup of the resulting subgroup vanishes in every selected projection and is contained in $P'$, hence is trivial. This proves (2), including $a=0$.

**Application.** The quantity $a$ does not increase on passing to a quotient, by surjectivity on commutator layers. The image of a Sylow subgroup of $G$ is Sylow in $Q_7$, and the specified bounded-index subgroup maps to a bounded-index subgroup there. Apply (2) to that image. Every $p$-subgroup of $Q_7$ now has an abelian subgroup of bounded index by Sylow conjugacy and intersection. Such groups have (D) uniformly by restricting the step to that abelian subgroup and the starts to a densest pair of left cosets. This proves the criterion by §5.

For example, the criterion holds if each of the four Sylow subgroups can be generated modulo its centre by a bounded number $r$ of elements, since then $a\le\binom r2$ by bilinearity of commutators modulo the third term. It also permits extraspecial subgroups of arbitrarily large rank at bounded index, with $a=1$. The argument uses no rank theorem for powerful groups.

## 7. Local checks and limits

[DATA] [Checker](code/check_codex_four_primes.py) tested (3) on 230 subgroups in upper unitriangular groups of degrees four and five, including eleven where $J$ was proper and the discarded subgroup $(P')^p\gamma_3 P$ nontrivial. It separately tested the coordinate selection on 110 subgroups of a product of dihedral groups. The cyclic peeling step used the central product of two copies of $\mathrm{SL}_2(3)$, of order 288, over the two projective groups with a single common central kernel. All 139 selected translates and 384 corresponding quotient fibre readings passed. These finite checks address neither (D) on the universal sequences nor the strict gap transfer.

The additional candidate test of [residual words §4](residual-words.md) used 15 copies of the deleted permutation module of $A_5$ over $\mathbb F_2$. For conjugation by two selected module translations, the span of their differences under $A_5$ suffices for an invariant supplement to the module. All 153600 invariance checks passed on 80 lists. This tests that finite orbit argument, not the general Frattini estimate in [linear words](linear-words.md).
