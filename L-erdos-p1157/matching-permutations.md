# Prescribing the whole list on each base matching

[PROOF, provisional] This replaces the block independence in [independent internal tables](independent-internal-tables.md) by sampling without replacement. In particular at one base letter the empirical distribution is now exact, even when it has $m$ different atoms.

## 1. Statement

Use the base, internal order, internal count and mean operator assumptions there, with $\log r=o(m^2)$ and the same three alternatives. At each letter $s$ fix a list of exactly $m$ internal Latin tables. Use its uniform law, including repetitions, for the one-point operators $M_{st}$. Independently over $s$ assign each list by a uniform permutation to the $m$ cells carrying that letter. In the third alternative the preliminary permutation of the lists and its separate size restriction still apply.

The simultaneous conclusion for dense subsets holds. For example, prescribe **one** list of $m$ arbitrary isotopes of order-$r$ abelian group tables. Use it at every letter, with fresh order at that letter. The family of possible internal tables can grow, no one-point marginal need be uniform, and this includes exact stratification by $m$ distinct output shifts.

## 2. Selecting one random endpoint of a pair

We give one argument for both tests in §§2–3 there. For each $s$ use the set of its $m$ cells as positions, with table tokens assigned by $\pi_s$. Regard repeated tokens as distinct. A summand uses either $q=1$ position or $q=4$ distinct positions, all at one $s$. In the second case the restrictions and discarded transitions are as in independent internal tables §3. Choose one designated slot. In it the factor of the summand is
$$
                  P_{\pi_s(e)}-\bar P,\qquad
                   \bar P=m^{-1}\sum_{a=1}^m P_a,                 \tag{1}
$$
where $e$ is the position in that slot. Here $P_a$ is a matching operator, its adjoint, or the permutation for the fixed-row test, for token $a$ at this letter. It may depend on the internal letter being averaged. It has norm at most one. Every other slot uses either its current token or a fixed mean. The $q=4$ summands arise by telescoping the tensor product **about the product of means**, without assuming it is the expectation.

Independently of all assignments pair the positions of each letter uniformly, with a uniformly chosen singleton when $m$ is odd. Independently designate each pair as free with probability $1/2$, and give it a uniform orientation. Singletons are fixed. Keep a summand when its designated position is the first endpoint of a free pair and the other positions all lie outside free pairs.

For any ordered tuple of $q$ distinct positions the retention probability $p_q$ is the same. For all sufficiently large $m$ it is at least $1/64$. Indeed with probability at least $1-4/m$ the designated position is paired to a position outside the tuple. Given this, being first and free costs a factor $1/4$, and fixing the other pairs costs at worst $1/8$. Conditional on retention, the partner $e'$ is uniform outside the tuple by symmetry. In retained summands replace (1) by
$$
                         P_{\pi_s(e)}-P_{\pi_s(e')}.               \tag{2}
$$
For each **fixed** assignment, average over the auxiliary choices and divide by $p_q$. In every summand this recovers (1) up to operator norm $2q/m$, since the uniform average outside the tuple omits at most $q$ tokens. The other factors have not changed. For the four-coordinate operator the resulting overall norm error is at most $2q/m$ per telescope term by contraction at a fixed base letter, using that the underlying base move is a partial permutation. For the one-coordinate test it is at most $2q/m$ by the scalar block row and column sums, since each entry block has the additional factor $1/m$.

## 3. Independent blocks after conditioning

Now fix the auxiliary choices and reveal all assignments on nonfree positions, and the unordered pair of tokens on each free pair. At the remaining pairs the assignments are independent fair swaps. The designated factor (2) is centred, with norm at most two. The other factors in each retained move are fixed. Group the matrix by the base source and target indices of the designated coordinate as in independent internal tables. For $q=1$ these are the letter and column. For $q=4$ they are the two opposite base vertices of the chosen move. A matrix block uses at most one remaining free pair because these indices identify the cell $e$. **Different nonzero matrix blocks cannot share a free pair**, since only its first endpoint can be designated and that endpoint determines the same two indices in every move of this telescope term. They are conditionally independent and centred with norm at most $2/m$. A fixed $s$ again supplies an injective partial permutation of the remaining base coordinates for the four-coordinate test.

Apply [block moments (2)](block-moments.md) and Jensen over the auxiliary choices. The fixed factor $1/p_q\le64$ and error $2q/m$ do not affect the tail $\exp(-c m^2+O(\log(mr)))$ at each fixed tolerance, allowing adjusted constants. The sign and row union bound in independent internal tables §2 remains valid. The product reference in (1) of that note is therefore justified in exactly the pairings used there. The internal count exceptions are known from the prescribed lists. The deterministic proof of [varying column model](varying-column-model.md) finishes the argument.

## 4. A limited-independence variant

For any positive integer $h$ the trace of the $h$th power of the squared norm matrix of the original centred comparison, before taking its operator norm, expands using at most $2qh$ token locations. Here the squared norm matrix means $Z^*Z$ of the comparison operator $Z$. In §3 the moment comparison was stated for norms, but the same bound on the expected trace holds by multiplying by the matrix dimension. Thus if the joint assignment law agrees with the independent within-letter permutations on every set of at most $h_m$ locations with
$$
                      (m+\log r)=o(h_m),
$$
the conclusion still holds. In fact for each fixed tolerance use an integer $h$ with $m+\log r=o(h)$, $h=o(m^2)$ and $8h\le h_m$, possible under the growth assumptions. At this $h$ the elementary moment factor in block moments (2) is $o(1)$ to the power $2h$, and so is the $O(1/m)$ deterministic error. The dimensions and the $2^m r$ choices of row tests are absorbed. This observation concerns the permutations **within** the letters, conditional on any preliminary permutation of the lists.
