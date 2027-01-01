# Small joint orbits force bounded orbits on both boards

[PROOF, provisional hand proof] This extends [flat words](flat-words.md) from individual words to the action of any fixed number of generators. The order and orbit size bounds in this note are coarse. For a single word the arithmetic bound there is stronger.

## 1. Fixed rows control opposite orbits

Let $U=P/\sqrt m$ as in flat words, and suppose $W_i U-U V_i$ has Frobenius norm $o(\sqrt m)$ for $1\le i\le s$ with $s$ fixed and $W_i,V_i$ signed permutations. Products use the same word on the two sides, and inverses are allowed. The same estimate holds for every fixed product, and after transposing $U$ and exchanging the two sides. An orbit means an orbit on the **underlying letters**, ignoring signs.

Suppose a set of $a_m m$ row letters, $a_m\to a>0$, is fixed pointwise with sign $+$ by each $W_i$. Then, except for $o(m)$ letters, every joint orbit of the $V_i$ has size at most $\lfloor 1/a\rfloor$. On every remaining orbit the signed permutations preserve a common vector with entries in $\{-1,1\}$, after dropping at most $o(m)$ more letters.

To prove this let $X$ project onto the fixed rows. Then
$$
             \|X U(I-V_i)\|_F^2=o(m).
$$
Take $b=\lfloor 1/a\rfloor+1$. The bounded-degree graph of the generators and inverse generators on each orbit of size at least $b$ has a vertex partition into connected pieces of sizes between $b$ and $(2s+1)b$. Indeed on a rooted spanning tree detach deepest subtrees of size at least $b$ while possible. Each detached piece has size at most $1+2s(b-1)$. Merge a final nonempty remainder of size less than $b$ into one adjacent piece. Paths within the pieces have bounded length.

On each piece choose a root and a spanning tree and propagate signs along the tree. The columns of $XU$ in that piece differ from signed copies of the root column by total squared error bounded by a constant depending on $s,b$ times the sum of squared edge differences with the indicated signs. This follows by Cauchy along each tree path. Summing costs $o(m)$ since interiors of the pieces are disjoint. Thus on the set $Y$ of these columns, the squared Frobenius mass is at most $|Y|/b+o(m)$, by projecting on one signed constant direction per piece and using $\|U^\top U-I\|_*=o(m)$. It is at least $a_m |Y|-o(m)$ by flatness as in (3) of flat words. Hence $|Y|=o(m)$.

For the bounded orbits, if a propagated sign fails on some edge, the root column is close to its own negative with squared error bounded by the same kind of sum on the orbit. Such orbits therefore have total squared mass $o(m)$ on these rows. This proves the final assertion. Replacing the generators by fixed signs times themselves handles rows with any common prescribed sign character.

For one fixed nonempty word with limiting **signed** agreement with $+I$ strictly above $1/2$, the opposite signed word is therefore the identity off $o(m)$ letters. Exchanging sides gives the same on the first side. The same is true with $-I$ on both sides. A threshold of exactly one half would be false by the Walsh example.

## 2. A small orbit is enough

Assume a positive fraction of row letters have joint orbit size at most $b$ for a fixed $b$. There are finitely many signed action types on at most $b$ letters. For example their number is at most
$$
                       C=\sum_{j=1}^b (2^j j!)^s.
$$
Pass to a subsequence on which one such type occupies a limiting fraction $a>0$. Let $Q$ be its signed permutation group with the specified generators. The kernel of the map from the free group on these generators onto $Q$ has a fixed finite generating set. Explicitly take representatives $r_q$ with $r_1=1$. The words $r_q g r_{qg}^{-1}$ for generators and their inverses suffice by telescoping along a word. They fix all the letters of this type with positive sign. By §1 their opposite kernel orbits have size at most $\lfloor1/a\rfloor$ except on $o(m)$ letters. The kernel is normal, so orbits of the full group are unions of at most $|Q|$ kernel orbits of **equal size**. All but $o(m)$ opposite letters therefore have orbit size at most
$$
                         |Q|\lfloor1/a\rfloor .                  \tag{1}
$$
Applying the same argument from right to left finishes. If the initial fraction is bounded below by $\delta$, one can use $a\ge\delta/C$ and $|Q|\le 2^b b!$ for uniform bounds via subsequence extraction. This argument also applies to an arbitrary fixed tuple of word values in the original generators.

## 3. Limiting actions

Pass to convergent frequencies for each finite signed orbit type on both sides. Either almost every letter escapes every fixed bound on orbit size on both sides, or each side has a finite list of supported types accounting for full mass. In the latter case the finite signed groups acting on the disjoint unions of the supported types agree as **marked** groups, identifying corresponding generators. Indeed the word kernels agree. A fixed word equal to the identity on the supported types fixes all but $o(m)$ letters with positive sign, so §1 applies. More generally the signed word traces divided by $m$ agree up to $o(1)$ by telescoping in (1) of flat words and taking the trace against $U^\top$. A finite marked group need not have identical orbit laws on the two sides.

The signed actions of any two supported types, one on each side, satisfy an additional pointwise constraint. If a word fixes a letter of each type, its sign on these two letters is the same. Otherwise the corresponding rectangular sets of rows and columns both have positive density and the entries of $WU-UV$ there are $\pm2$ times the entries of $U$. This contradicts flatness. Equivalently, for the two actions on these orbit types there is a rectangular **sign matrix** $E$ intertwining the two signed actions exactly. To see the converse construction, propagate any initial sign over each diagonal orbit on letter pairs using the product of the two move signs. Every closed move sequence has sign product one by the fixed-letter constraint, so this is well-defined. In matrix form $W_i E V_i^\top=E$.

## 4. Latin consequence

Use one high-degree list of [return cycles §1](return-cycles.md) as the positive diagonal. Take a fixed number of other high-degree lists and denote their normalized signed completions by $M_i$. The two tuples are $M_i$ and $M_i^\top$. Their joint orbit sets are identical even before passing to the limit. In the bounded case the finite marked group therefore has an involutive automorphism (possibly the identity) simultaneously sending every distinguished generator to its inverse. Each positive-mass type $A_1,\dots,A_s$ separately admits a sign matrix $E$ satisfying
$$
                            A_i E=E A_i^\top .                    \tag{2}
$$
This criterion only needs approximate oddness. It does not assert invertibility or symmetry of $E$. In the bounded case, the $o(m)$ missing positions per list touch only $o(m)$ letters of the bounded orbits. Thus all but $o(m)$ letters are in actual connected components of uniformly bounded order, without depending on the arbitrary completions.

For example, on any supported type it is impossible to have an odd-length word in the generators acting by a scalar sign and with all generators in that word skew. Otherwise (2) moves the word to its negative, forcing $E=0$. For a fixed number of lists all having transpositions relative to the reference off $o(m)$ letters, even without any orbit bound, every fixed odd-length word has vanishing unsigned fixed fraction. Indeed $V=-W$ off $o(m)$ letters for that word. If the fixed fraction is positive then one signed class has positive mass on each side with opposite signs in the same positions, contradicting §3's rectangular argument.

With exact matched comparisons a further obstruction applies by [repeated subtables §§1–3](repeated-subtables.md). On a supported bounded type, the pattern using these lists cannot have a nonbipartite component in the graph of switches with all four positions present. In particular with $b\ge3$ lists the minimum possible orbit size $b$ has vanishing mass. The other alternative, escape of orbit sizes, remains possible under the present argument.
