# Logarithmically many probes with exact three-bit patterns

[PROOF, provisional hand proof] This strengthens the refinement
bound in [tip patterns §7](tip-patterns.md). The binary choices
are made using actual entries. A blank entry compatible with a
chosen binary completion need not supply either choice. The
argument also combines finitely many different kinds of columns
on the same rows.

**Strengthened subset range.** [Exceptional pairs §4](exceptional-pairs.md)
allows $L=m_\omega D^{-\alpha}$ with any fixed $0<\alpha<1$
for all kinds together after further degree pruning. The original
argument in §2 below uses just tip patterns §5 for the positive kinds.

## 1. A finite selection lemma

Let $\mathcal R$ have $m'$ elements, called rows, and let probes
be sampled uniformly from $n$ positions. At every row and probe
there is one letter from an alphabet of size $a\ge 2$.
There are $k$ fixed kinds of requests. A request at a position
asks for an ordered pair of distinct letters, with a prescribed
list of allowed pairs for that kind and position. The list
can be empty. We also allow a row to be unusable at a probe,
with this restriction allowed to depend on the kind.

Suppose that for every kind, on every row subset of size at
least $L$, at least a fraction $\delta>0$ of probes admit an
allowed pair for which **each** letter occurs on usable rows of
relative size at least $\delta$ in the subset. Decrease $\delta$
if necessary so that $\delta\le1/2$. Then there exist constants
$b,c>0$ depending only on $a,k,\delta$ with the following
property. For any integer
$$
                       1\le h\le b\log(m'/L),                     \tag{1}
$$
at least an $\exp(-ch)$ fraction of the ordered $kh$-tuples of
independent uniform probes have the property below.

* All probes are distinct. There are $h$ for each kind in the
  given order. One allowed pair is chosen **once per probe**.
  Each of the $2^{kh}$ choices of one letter from every pair
  is realized by at least $L$ rows usable at every chosen probe.

This is also true if labels are given only on usable slots, provided
that for each row and physical probe the letter is the same in
all kinds where it is usable.

### 1.1. Counting in a tree

First take a binary tree of fixed depth $t$ whose nodes test indices
in a pool of $r$ sampled probes. The indices on each branch
increase strictly. Each split specifies an allowed pair at its
index and the two edges record its two letters. Mark any subset
of the leaves. Call a certificate a set of indices with an
allowed pair at each, such that every choice from the pairs is
recorded along some marked path. Thus each index requested
must actually have been tested with the requested letter on
that path. One can even require the split there to use exactly
the pair in the certificate.

The number of certificates is at least the number of marked
leaves. A marked leaf contributes the empty certificate and
an unmarked leaf contributes none. At a node take the union
of the child families, and for every member of their intersection
also adjoin the current index with its pair. The two classes
obtained are disjoint by strict increase. Their sizes sum to
the sum of the two child sizes, proving the assertion inductively.
Unused branches may simply have empty families. This proof
counts certificates on **indices**, including when probes
were sampled with replacement.

### 1.2. Pools for several kinds

Put $A=a(a-1)$. Choose positive integer constants $R_i$,
$i=1,\ldots,k$, from last to first, and use pools of sizes
$r_i=R_i h$. Put $t_i=\lfloor\delta r_i/4\rfloor$. Require
for every $h\ge1$
$$
 \begin{split}
 \sum_i e^{-\delta r_i/8}&<1/8,\\
 t_i&\ge4(k+2),\qquad
 (1+A)^{\sum_{j>i}r_j}\le 2^{t_i/4},\\
 \sum_{j<h}\binom{r_i}{j}A^j&<2^{t_i/2}.
 \end{split}                                                     \tag{2}
$$
These are possible since the last sum is at most
$(e A R_i)^h$, and all the $R_j$ with $j>i$ are already fixed
at the choice of $R_i$. Take $b$ sufficiently small that
$m'\delta^{\sum_i t_i}\ge L$ under (1).

Sample the pools independently. Process the kinds in order,
building a tree with $t_i$ splits for kind $i$ on every
successful branch. At each node scan the remaining indices
of this pool until a qualifying probe is found. Choose its
pair by a deterministic rule and restrict the rows to its
two usable letter classes on the two branches. After $t_i$
splits start the next pool. Failure to find enough indices
ends that branch unsuccessfully. A successful leaf has at
least $L$ rows by (1).

For each fixed binary instruction string the scan in a block,
given its past, has success probability at least $\delta$ at
each trial until the target is met. Only indices examined
on this branch need to be exposed. A binomial lower tail
bounds the failure probability by $e^{-\delta r_i/8}$.
For instance continue after success with independent Bernoulli
trials of mean $\delta$ and apply Markov to
$2^{-S}$ for the number $S$ of successes. Its expectation is at
most $(1-\delta/2)^{r_i}$. By (2) the expected fraction of failures
over all instruction strings is below $1/8$. Thus with
probability at least $1/2$, at least half the leaves succeed.
This uses no independence between branches.

On such a tree seek a common certificate from block $i$
onwards at any node entering that block with successful leaf
fraction at least $2^{-i}$. At least a fraction $2^{-i-1}$ of
its block-$i$ paths have successful suffix fraction at least
$2^{-i-1}$, counting aborted paths as zero. Each such path
admits a suffix certificate with $h$ indices per later block,
by backwards induction. At the end take the empty suffix.
By (2) some one suffix certificate is shared by at least
$$
                    2^{t_i-i-1-t_i/4}\ge 2^{t_i/2}
$$
paths. Mark just these paths and apply §1.1 to block $i$.
The last line of (2) gives a certificate of at least $h$
indices in this block. Trim it to $h$ and append the common
suffix. Every pattern then reaches a successful leaf.
The induction gives the desired certificate at the root.

A physical probe cannot occur twice in the final certificate.
Some choice of the two bits would require unequal letters
there on the same row. Finally, take the indices in increasing
order within their blocks. The fraction of successful
independent tuples of length $kh$ is at least
$$
             \left(2\prod_i\binom{r_i}{h}\right)^{-1}
                  \ge \tfrac12\prod_i(eR_i)^{-h}.
$$
Indeed, success of the pools implies success on one of those
subtuples. This proves §1.

## 2. At a tip

Use the half setting, $N=o(n^3)$, and notation of
[negative probes](negative-probes.md). For each surviving tip put
$D=m_\omega/R_0$, where $m_\omega$ counts the given list before
the exceptional deletions below. We work on $D\to\infty$ in
original occurrence measure. Alternatively apply the results
on $D\ge D_n$ for any $D_n\to\infty$. At $N=O(n^2)$ and
$K_\sigma^Y=o(1)$ no such restriction is needed.

A row is a representation $s$. Its letter at a probe $p\in A_b$
is
$$
                         (I_s,J_s,V_s).
$$
All other probes are unusable. The following kinds can be used
together, with finitely many choices of strips. Constants may
depend on their number and on $\kappa,\delta>0$ below.

* For the first kinds take a strip $S_b\subseteq A_b$, fixed
  at $b$, and assume every representation of the list has
  at least $\kappa n$ positions of $11$ on that strip.
  With $j=1$ or $2$ prescribe one letter with $I_s=J_s=1$
  versus one letter with
$$
    I_s=0,\ V_s=\sigma\quad(j=1),\qquad\text{or}\qquad
    J_s=0,\ V_s=-\sigma\quad(j=2).
$$
  The choice of $j$ is part of the kind. No vanishing centre
  statistic is needed for these kinds. With $K_\sigma^Y=o(1)$
  require all chosen probes to have $W=1$.
* For the second kinds assume $K_\sigma^Y=o(1)$ and allow
  **arbitrary tip-dependent** sets of at least $\delta n$ probes
  with $W=-1$. Require the two exact letters
  $(1,0,-\sigma)$ and $(0,1,\sigma)$ from negative probes (3),
  including the indicated centre and crossed signs. The order
  may be switched at each probe so that the first option
  always gives the actual reversal. No $11$ threshold is
  needed for these kinds alone.

Except on negligible tip mass, take any $1\le h\le b_0\log D$.
At least $\exp(-c_0 h)$ of the ordered probe tuples with $h$
positions per kind admit the stated exact refinements. **Every**
choice across all kinds is realized by at least $m_\omega D^{-1/4}$
representations of this tip. In particular one may select
arbitrary numbers at most $h$ per kind and reorder the columns,
by discarding the surplus columns of the original request.
The fraction bound for this version still uses $h$ in the exponent.

To prove this choose $L=m_\omega D^{-1/4}$. Use the individual
pruning in [tip patterns §5](tip-patterns.md) for all first
kinds and that in [negative probes §3](negative-probes.md)
for the second kinds. The union costs $o(n^3)$, so outside
negligible tip mass at least $m_\omega/2$ rows remain.
For the first kinds every subset of at least $L$ rows has
average product of the two class fractions at least $\gamma>0$
by tip patterns (3) and §5 there. A fraction at least
$\gamma/2$ of probes then have both fractions at least
$\gamma/2$. Refine each class to its most frequent usable
letter at that probe. This costs a fixed factor only.

For the second kinds use negative probes §3 on any subset
of at least $L$ rows, since $L/R_0=D^{3/4}$. For either
letter, fewer than $\delta n/3$ probes in the chosen set
can have usable fraction below $\chi(\delta/3)/4$, for
otherwise test on those probes. Thus at least $\delta n/3$
positions have both fractions above that cutoff or equal to
it. This gives the splitting hypothesis of §1 simultaneously
on all qualifying row subsets. Since
$\log(m'/L)\ge \frac14\log D-\log 2$, §1 proves the result.

For the second kinds alone one can replace $1/4$ in the
multiplicity exponent by any fixed $\alpha\in(0,1)$, with
constants depending on $\alpha$. For the first kinds the
same proof allows any $\alpha\in(0,1/3)$ as in tip patterns §5.

## 3. Application with a common initial strip

Suppose $N=O(n^2)$ and $K_\sigma^Y=o(1)$. On any given list
work at strips $S_b$ with size at least $\delta_0 n$ on that
list. By [strip products §2](strip-products.md) one may impose
the $11$ threshold on finitely many such strips at an
arbitrarily small fixed cost in original occurrence mass.
Discard also tips losing more than half their fibres, at
most doubling that cost. Now (4) of negative probes supplies
both choices of $L=g(a,P_b p)$ inside the negative part of
each strip at positive density outside negligible tip mass.
Thus one and the same set of representations can be used to
select positive and negative comparison probes and realize
every combined pattern in §2. Here the multiplicity threshold
uses the list after imposing the $11$ tests, at least half
the initial number on the retained tips.

The simultaneous letters do not assign arbitrary centre
signs. In the negative columns both choices of tested
centre have sign $-\sigma$, and the centre itself changes.
The result gives no power lower bound on $m_\omega$ in terms
of $n$.

## 4. Finite checks

[Certificate checks](code/check_codex_common_probe_patterns.py)
enumerate marked subsets of small trees, use random larger trees,
test the combined certificates on two pools, and check that
repeated physical probes cannot support all the required letters.
These are finite checks of the counting steps. The existence of
the initial split in the Latin application uses asymptotic
estimates.
