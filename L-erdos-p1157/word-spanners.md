# Small sets of actual entries proving all the others

[PROOF, provisional hand proof] Use the unpinned free word cost of [missing triples](missing-triples.md). There are no assumptions on cube counts, on witnesses or on density. For each of the following pairs $(L,p)$, a table on three alphabets of size at most $n$ has a subset of $O(n^p)$ entries from which **every** entry has word cost at most $L$.

| $L$ | $p$ |
|---:|---:|
| 17 | $17/9$ |
| 19 | $11/6$ |
| 35 | $9/5$ |
| 51 | $16/9$ |
| $13^a(17+1)-1$, $a=0,1,\ldots$ | $p_a$, with $p_0=17/9$, $p_{a+1}=2p_a/(p_a+1/4)$ |

In particular $p$ can be taken below $7/4+\epsilon$ at a fixed cost depending only on $\epsilon$. The same bounds hold for the size of **any ordered list** of entries each having cost strictly greater than $L$ in the preceding entries. These statements even allow arbitrary sets of triples in place of partial Latin tables. The subset conclusion follows at once by scanning the entries, keeping a triple only if it has cost greater than $L$ in the previously kept triples. This is an existence argument.

The proof below works with distinct free letters on the three sides. A triple represents the word $xyz$ in that order. Cost counts conjugated relators and their inverses with multiplicity. Conjugators are free. All bounds apply also to proofs obtained by abelianizing. They do not reconstruct membership in a table from the word problem.

## 1. Cutting down to a partial Latin list

Call a list satisfying the strict ordered test above $L$-independent. Any sublist in its original order stays $L$-independent. In particular there are no repeated triples. When $L\ge7$, for each pair of parts, the number of occurrences after the first of a given pair, **summed over the pairs**, is $O(n^{3/2})$.

Indeed for each $xy$ join the first $z_0$ at this pair to each subsequent $z$ by an edge on the third alphabet, stamped with the time of this subsequent triple. It proves equality of the endpoints at cost two. There are no parallel edges and no cycles of length three or four. In any such cycle, remove the latest edge and use the others to compare its endpoints. This proves the latest triple using the first occurrence of its pair and at most six earlier relators. All stamps are distinct and both occurrences for each other edge precede the latest stamp. The ordinary two-path count $\sum_v\binom{\deg v}{2}\le\binom n2$ proves the assertion. The same applies to the two rotations. Delete all later occurrences on any pair, at total cost $O(n^{3/2})$ triples, obtaining a partial Latin sublist. Hence it suffices to prove all stated exponents for partial Latin lists.

## 2. Earlier rectangles at one letter

Work in a partial Latin $L$-independent list, $L\ge7$. For $s\in X$ use pages of the form
$$
      (s,p,t),\quad (u,p,l),\quad(v,q,l),\quad(w,q,t),
      \qquad p\ne q,\quad t\ne l .
$$
The key $d=(u,v,w)$ represents $W_d=wv^{-1}u$. A page proves $sW_d^{-1}$ using each of its entries once. In fact with $[a,b,c]=abc$ and $C_g(h)=ghg^{-1}$ the identity is
$$
 s u^{-1}v w^{-1}
   =[s,p,t][w,q,t]^{-1}\cdot
                 C_{wql}\!\left([u,p,l]^{-1}[v,q,l]\right).
$$
For the other parts use cyclic rotations of the triples. The four entries on a page are distinct. At **fixed** $s,d$ there are at most 16 pages over the whole list. Two pages with disjoint entry sets would give a product of eight conjugated words equal to the identity, using every entry once. Isolating the last one would contradict the ordered test. Fix one page. Any other must use one of its four entries in one of four roles. Specifying that entry and role determines the rest by pair uniqueness, following the given label sequence around the rectangle. This includes pages with equal opposite labels.

For a triple $e$ and part $X$, let $A^X_e$ be the set of keys at the $X$ letter of $e$ with a page **strictly before** $e$. Fix $0<\tau\le1$. Then
$$
           \#\{e:|A^X_e|<\tau n^3\}
                  \ll n^2\tau^{1/4}+n^{5/3}.                      \tag{1}
$$
Call the indicated sublist $B$, of size $b$. Its $YZ$ projection has at least $b^4/n^4$ ordered rectangles by two Cauchy inequalities, counting repetitions. At most $2nb$ have a repeated coordinate. Put a latest corner of each remaining rectangle first by interchanging either pair of coordinates, at most four choices of orientation. For each possible first label $s$ consider the **last** occurrence of $s$ in $B$. If the latest corner precedes that occurrence, the whole oriented page existed before that last occurrence. There are at most $16\tau n^3$ such pages for this $s$. If the latest corner is the last occurrence itself, there are at most $b$ choices by specifying the opposite entry. A label absent from $B$ contributes nothing. Therefore
$$
                  b^4/n^4\le 6nb+64\tau n^4 ,
$$
which proves (1). In particular we never require an incoming entry to have created a page before its own arrival.

## 3. Compression to an ordered problem on smaller alphabets

Choose $k$ axes, $1\le k\le3$, and set $m=\lceil1/\tau\rceil$. For entries outside the exceptional lists (1) on those axes, sample $m$ independent uniform keys per chosen axis with replacement, padding to size $n$ if necessary. Keep an entry in the experiment when all $k$ of its key sets are hit. The expected number kept is at least $(1-e^{-1})^k$ times the number of nonexceptional entries. Fix a choice with at least that many.

For each compressed letter select a sampled key which first became available at this letter, breaking ties in a fixed order. Only letters occurring on the kept list need a choice. The selected key proves the letter at cost four **before every kept occurrence** of this letter. Map the kept triples to the keys on the $k$ chosen axes, using an alphabet of size at most $m$ on each. Keep the unchosen axes unchanged. The new list can have repeated pairs.

For any integer $l\ge1$ this list is $l$-independent whenever
$$
                         L\ge 4k+(1+4k)l .                        \tag{2}
$$
Indeed substitute the words $W_d$ for the free letters of the smaller alphabets. Each earlier compressed relator is provable at cost at most $1+4k$ by its actual triple and its earlier pages, using the original list. At the target it costs at most $4k$ to pass back to the original letters. All entries used precede the target even when pages involve unselected triples. This proves (2). In particular there is no assumption of uniformity of physical letters within a compressed class.

## 4. Counting compressed triples

For $l=1$ the compressed triples are distinct. With $k=2$ this gives at most $nm^2$ of them. For $l=3$ the bipartite graph between a single part and the ordered pairs in the other two is simple and has no four-cycle. Indeed the two earlier entries on the same pair give a comparison at cost two of the two single letters, so the latest of a four-cycle would be provable at cost three. With sizes $a$ on the single side and $b$ on the pair side, counting two-paths between single letters gives at most $b+a\sqrt b$ edges. Thus the relevant choices are

| $k,l$ | $a,b$ for the four-cycle test | compressed upper bound | $\tau$ |
|---|---|---|---|
| $2,1$ | unused | $nm^2$ | $n^{-4/9}$ |
| $1,3$ | $n,nm$ | $nm+n\sqrt{nm}$ | $n^{-2/3}$ |
| $2,3$ | $n,m^2$ | $m^2+nm$ | $n^{-4/5}$ |
| $3,3$ | $m,m^2$ | $2m^2$ | $n^{-8/9}$ |

Combining each row with (1) and the constant selection fraction proves the first four bounds. For the recursion, take $k=3$ and any previously proved **arbitrary list** exponent $p>7/4$ at length $l$. Use the bound $O(m^p)$ and take $\tau=n^{-2/(p+1/4)}$. Including both exceptional terms of (1) and §1 gives exponent $2p/(p+1/4)$ at length $13(l+1)-1$. This decreases to $7/4$ under iteration.

## 5. Many disjoint proofs at almost every actual entry

For every fixed pair $(L,p)$ above and $\epsilon>0$, all but at most $\epsilon n^2$ entries of a partial Latin table have $\gg_{\epsilon,L} n^{2-p}$ word proofs of cost at most $L$ using pairwise disjoint sets of **other** entries. These proofs may have repeated occurrences internally.

In fact let $C n^p$ bound the ordered lists. Assign the entries independently to $b=\lfloor c n^{2-p}\rfloor$ classes with $c>0$ small. In one specified class $D$, the expected number of entries of the whole table having cost greater than $L$ in $D$ is at most $b C n^p$. To see this give every entry an independent uniform arrival time in $[0,1]$ and expose up to time $1/b$, obtaining the same law. Count entries arriving before $1/b$ which cannot yet be proved at cost $L$ just before arrival. There are at most $C n^p$ such entries, since they form an $L$-independent sublist. For each entry the probability of being counted is the integral from $0$ to $1/b$ of its nonrecoverability probability from the **other** entries exposed at that time. The integrand is nonincreasing and at the right endpoint dominates the probability of nonrecoverability from $D$.

Therefore some partition has total number of failures at most $b^2 C n^p$ over all classes. At most $2b C n^p$ entries fail on more than half the classes. Choose $c$ small and ignore each entry's own class, proving the claim. The classes are common to the entire table.

In particular, on the good entries a deletion of $o(n^{2-p})$ arbitrary entries can be tolerated simultaneously with the same length bound. This proof concerns entry deletion, with no bound on how frequently the same auxiliary vertex is used. It neither requires nor guarantees distinct vertices in a diagram.

## 6. A second reading of the ordered statement

For an assignment of the letters in any bi-invariant metric group, a relator error bound $e$ on the selected subset gives an error bound $Le$ on the full table by substitution. This implication also works on every class that proves an entry in §5. In particular approximate realizations on the symmetric group with normalized Hamming distance are allowed.
