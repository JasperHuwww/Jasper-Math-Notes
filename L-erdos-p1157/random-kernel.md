# Random translations over a deterministic quotient

[PROOF, provisional] This applies [character transfer](character-transfer.md) even when one random offset is shared across all the internal coordinates above a fixed base cell. We never assume independent choices for the different cells of the intermediate quotient lift.

## 1. Statement

Use the unweighted base hypotheses of character transfer. Take a finite abelian group $A$, a subgroup $J$, and a prescribed lift with quotient group $A/J$ and deterministic offsets there passing (2) of that note. Take any representatives $b_e^0\in A$ at the base cells $e$, and set $b_e=b_e^0+Z_e$, where the $Z_e$ are independent $J$-valued random variables with
$$
     \max_{e,\ \xi\in\widehat J\setminus\{1\}}
                             |\mathbb E\xi(Z_e)|=o(1).             \tag{1}
$$
This includes uniform translations, with no restriction on the representatives. If $\log |A|=o(m^2)$, with probability tending to one every fixed positive density mark has $\Omega((m|A|)^3)$ ordered boxes on exactly seven vertices.

For example take the twisted base and any quotient assignment of [rational translations](rational-translations.md), with arbitrary lifts to groups having that elementary abelian quotient. This permits $A=(\mathbb Z/p^j)^h$, the given rational assignment modulo $p$ and fresh independent higher digits at each **base** cell, even when $h,j$ grow under the stated size bound. The quotient need not have (H). A bounded extra factor with arbitrary offsets can be added by character transfer §7.

## 2. Proof

Balanced sectors whose four characters are trivial on $J$ are precisely the quotient tests and pass the implication by assumption. In every other balanced sector choose a nontrivial restriction to $J$. We show that even the largest such sector norm on the good base states is $o(1)$ in probability.

On base rectangles with distinct rows and distinct columns, omit moves using fewer than four distinct matched cells. The cost in norm is at most $4/m$, as in [independent internal tables §3](independent-internal-tables.md). Removing from the good set any rectangles with a repeated side costs $o(1)$ in the sector operator. Indeed the subset with a repeated side is invariant and of proportion $o(1)$, so an invariant good set with gap has no such states eventually. Alternatively entrywise domination by the base walk and the tail argument of character transfer §4 give the required estimate.

At a fixed source state the four phases for a fixed base move are the corresponding character evaluations at the four matched offsets with possible inversion. Their product is the whole weight since the internal letter cancels by balance. Replace the designated factor by its expectation, leaving the other three unchanged. The resulting operator has norm at most the maximum in (1) by entrywise domination. The centred difference has tail at any fixed positive tolerance bounded by
$$
                        \exp(-c m^2+O(\log m)) .                   \tag{2}
$$
Indeed use the four-colour conditioning of independent internal tables §3. Only one mean-zero factor is needed here. After the other colours are fixed, the matrix grouped by the source and target of that coordinate consists of independent centred blocks of norm at most $2/m$. The complex version follows by applying [block moments §1](block-moments.md) to real and imaginary parts separately, each of norm no greater than the complex block norm on real inputs. The colour average is handled before taking the tail by Jensen on the moment. The dimension in (2) is at most $m^4$.

A union bound over at most $|A|^4$ sectors proves the assertion. Thus any sequence on good events of probability tending to one passes (2) of character transfer. Its conclusion gives the desired simultaneous count. This also handles the growing example of character transfer §6 by projecting away the one biased bit as in §7 and then taking the whole remaining group for $J$.

## 3. Exact lists and the size parameter

Instead, at each base letter one may prescribe a list of exactly $m$ elements of $J$ whose uniform law satisfies (1) uniformly in the letter. Randomly order these independently on the base matchings. The same proof applies with the free-pair argument of [matching permutations §§2–3](matching-permutations.md) in place of four-colour independence. For a designated factor $\xi(b_e^0)\xi(Z_e)$ the deterministic first scalar stays attached to position $e$ even when evaluating the shift of its partner. The possible weight at the partner is therefore evaluated with the same deterministic scalar. This is the only change needed for that argument.

In either case $\log|A|$ in the union bound may be replaced by the logarithm of the number of different one-character data
$$
                 \left(\xi|_J,\ (\xi(b_e^0))_{e}\right).
$$
Indeed these determine every realized sector entry for a fixed orientation and placement, and we take at most the fourth power of their number. This permits very large ambient groups when the representatives and noise together generate a smaller subgroup. It says nothing about an adversarial assignment of the noise.
