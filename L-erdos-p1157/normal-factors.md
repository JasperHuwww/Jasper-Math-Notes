# Bounded normal factors below the nilpotent quotient

[PROOF mod LIT, provisional hand proof] This extends [nilpotent pivot](nilpotent-pivot.md). The group structure below is imposed on the **quotient** in that theorem. The kernel of the original group need not be split or nilpotent.

## 1. Statement

Let $G_n$ have order tending to infinity and $K_n\lhd G_n$ satisfy [nilpotent pivot (1)](nilpotent-pivot.md). In $Q_n=G_n/K_n$ suppose there are pairwise commuting normal subgroups $B_i$ of orders at most a fixed $b$, such that $Q_n/B$ has nilpotency class at most a fixed $c$, where $B=\prod_i B_i$ denotes their setwise product. No bound on the number of factors is required. Then the one-pivot cubic two-colour and strict half-gap conclusions of nilpotent pivot hold.

We can also take any quotient of a group of the displayed form for $Q_n$. Indeed the images of the normal factors have the same properties. One can group normalizing actions on boundedly many factors into a single normal subgroup of bounded order. The order bound applies to each such grouped factor.

## 2. A cover with bounded nilpotency class

Suppress $n$. Choose a subgroup $U\le Q$ minimal by inclusion among those mapping onto $Q/B$. Put $A=U\cap B$. Every maximal subgroup of $U$ contains $A$, since otherwise its product with $A$ would be $U$, contrary to minimality. Thus every maximal subgroup of $U$ is normal, as this holds in the nilpotent group $U/A$. For completeness every proper subgroup of a finite nilpotent group is properly contained in its normalizer, by the first upper central term not contained in it. Conversely if all maximal subgroups are normal, then a Sylow subgroup $P$ with proper normalizer would give a maximal subgroup $M$ containing that normalizer. Conjugacy of the Sylow subgroups of $M$ and normality of $M$ would give $U=M N_U(P)=M$. Thus all Sylow subgroups are normal and $U$ is nilpotent.

In fact the class of $U$ is at most $c+b$. Take a Sylow $p$-subgroup $P$ of $U$ and extend it to a Sylow $p$-subgroup $S$ of $Q$. Then
$$
      \gamma_{c+1}P\le S\cap B=\prod_i(S\cap B_i).
$$
For the equality, each intersection on the right is Sylow in the corresponding normal subgroup. Their product is Sylow in $B$ by induction using the product-order formula. At a binary product of normal subgroups the intersection of their Sylow subgroups chosen this way is also Sylow in their intersection. The groups $S\cap B_i$ are normalized by $P$. Their successive commutators with $P$ become trivial in at most $b$ steps since they lie in a finite $p$-group and a nontrivial stationary term is impossible. The same holds for the product by taking commutators coordinatewise. Apply the bound to all Sylow factors of $U$.

Consequently $Q$ is covered by
$$
                      (\mathop{\textstyle\prod}\limits_i B_i)
                                 \rtimes U,                        \tag{1}
$$
where this time the product is external, and $U$ acts on each coordinate by conjugation. The map multiplies the $B_i$ entries in $Q$ and then the $U$ entry. This covers overlaps both among the $B_i$ and with $U$. No section of $Q/B$ into $Q$ has been assumed.

## 3. Simultaneous words in the cover

Fix any finite list of word pairs $(w_j,w'_j)$ in $d$ letters. On the cover in (1), with a fixed palette, two independent uniform starts $x,y$ and independent uniform inputs $g_1,\ldots,g_d$, we claim a uniform positive probability that all
$$
                           (x w_j(g),y w'_j(g))                   \tag{2}
$$
have one colour. This passes to $Q$ by pullback. The proof uses the **palette** result for joint laws of bounded alphabet size, with no density hitting assumption.

First use the finite template for $U$ in [nilpotent pivot §3](nilpotent-pivot.md), with the original palette and class $c+b$. More explicitly sample the common raw $U$ increments and the two independent $U$ starts there. One obtains a fixed finite set $\mathcal D$ of candidate choices of a translator and a common nonempty index set. Each candidate $D$ gives starts $x_D,y_D$ and directions $g_{D,l}$ in $U$, with the correct independent uniform law for that fixed $D$. For any realization, **every** colouring of $U^2$ admits a candidate whose slots (2) in $U$ have a common colour. This property follows by applying the universal template to the colouring pulled back through the realization, allowing the two outside left translations.

Freeze this entire environment. Write $B_{\rm ext}$ for the external product in (1). For each $z\in B_{\rm ext}^2$, hold the two internal coordinates equal to $z$ and choose a working candidate $D(z)$ for the resulting colouring on $U^2$. Colour $z$ by the pair of its candidate and its common colour. We now realize the internal coordinates for **all** candidates with shared random starts and shared random direction coordinates in $B_{\rm ext}$, all $d+2$ draws independent uniform. Each fixed candidate uses these same inputs as the internal parts of its two starts and $d$ arguments.

Conditional on the environment this gives a product over $i$ of joint laws with $|\mathcal D|$ times the original number of slots. At factor $i$ the common marginal of every slot is uniform on $B_i^2$ by the fresh starting entries. With probability $|B_i|^{-d}$ all internal increments at this factor are identities. Every slot for every candidate then reads the same pair of starting entries. Both facts use the factorwise action and the split formula in (1). By [dense fillings §§1–3](ramsey/dense-fillings.md), using [Hubička–Konečný–Sokić–Todorčević, Theorem 1](https://arxiv.org/pdf/2612.30251#page=2), the internal outputs have a uniformly positive probability of one common new colour. Take the candidate named by that colour. Its own outputs then all have the indicated original colour, as desired. Remove the conditioning and sum over the finite possible candidates. For each fixed candidate the complete inputs have the required independent uniform law. This proves the claim without conditioning that law on success.

## 4. A common group of words

To apply nilpotent pivot use a countable group $W$ with a list of free inputs and the following two projections. Start with the free group on countably many letters. Project it simultaneously to

* the free nilpotent group of class at most $c+b$ on these letters,
* the product of every evaluation into every group of order at most $b\cdot b!$, using one model per isomorphism type.

Take $W$ to be the joint image. Its kernel over the first group is locally finite. In fact on any fixed finite list of generators there are only finitely many distinct evaluations on the second side. Every assignment of the inputs in (1) factors through $W$, because that cover embeds into
$$
                        U\times\prod_i (B_i\rtimes\operatorname{Aut}(B_i))
$$
by keeping $U$ and the internal coordinates together with their actions. Therefore every assignment in $Q$ factors through $W$ as well, by lifting the inputs first.

Now use [nilpotent mean §§1,4](nilpotent-mean.md). This $W$ has the required symmetric two-sided invariant mean with fresh steps, and the same inverse translation lower bound $-1/2$. For the fresh generator construction one may approximate independently on each finite test list as there. The reading with a fresh generator always works under every substitution into $Q$ by the preceding paragraph. In [nilpotent pivot §§2–6](nilpotent-pivot.md) the only other use of the nilpotent quotient is the word selection in §3 there. The claim (2) supplies exactly this, and hence proves §1.

This route tolerates arbitrary interactions in the colour between the normal factors and the nilpotent coordinates. Simply selecting a successful candidate separately for each internal slot would fail to synchronize the outside inputs.
