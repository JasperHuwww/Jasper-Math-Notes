# Single-subtable witnesses at the two unshuffled pivots

[PROOF, provisional hand proof] This strengthens the two-colour
conclusion of [paired endpoint witnesses](paired-endpoint-witness.md).
In particular no mark is assumed on the complement.

## 1. Statement

Use the full abelian base $s=j-i$ and the host assumptions of
[paired endpoint witnesses §1](paired-endpoint-witness.md).
The two endpoint pair partitions are required, with lower
fraction $\tau>0$. Permute only the output inside each box, with
two uniform images and independence on any eight different
boxes. For some $\epsilon_\tau,c_\tau>0$, with high probability
every subtable with at least $(1/2-\epsilon_\tau)n^2$ entries
has at least $c_\tau n^3$ unordered four-sets using **exactly
seven** physical letters. The matched pivot can be taken from
$X,Y$ together. Both orders grow at arbitrary relative rates.

As in that note, the constants are by contradiction and
diagonalization as the exceptional proportions in the hypotheses
tend to zero. The only outside combinatorial input here is the
base recurrence by tetrahedron removal, as recorded in
[abelian steps §1](abelian-steps.md). There is no assumption of
a comparison at the randomized pivot. We first prove the
following deterministic implication on the good events. At
**one** endpoint pivot, vanishing normalized four-mark count
at density at least $1/2-o(1)$ implies vanishing normalized count
for the complement too. In this implication the pair partitions
are unnecessary.

## 2. Two uncoloured comparisons

Use the notation of [the relative cap](lift-shadow-cap.md), taking
$V$ to be the shuffled part. Write $H_{r,j,a}:U_j\to V_s$ for
the within-box matching at $p=(r,a)$ and $s=Q_r(j)$. On a
fixed source state use the tensor pushforward averaged over the
common $a$. Denote this average by $P_r$ and its Gram by
$G_r=P_r^*P_r$. We need the following two walks.

1. From $V_s,V_t$ move by the two inverse matchings to
   $U_j,U_l$, with $s\ne t$. Use the type centered separately
   in both coordinates.
2. From $U_j,V_t,V_{t'}$ move by one matching and two inverse
   matchings to $V_s,U_l,U_{l'}$, with $t\ne t'$. Use the
   space centered separately in the last two coordinates, with
   the first unrestricted.

All test fields in the respective source and target spaces
can depend arbitrarily on their own base tuples, with normalized
$L^2$ norm at most one per tuple. For the source require the
indicated centering. The average over names and $r$ of the
**absolute** pairing of the moved field with the other is $o(1)$
uniformly, with high probability.

Indeed all target permutations cancel in $G_r$, including
when a target box also occurs at a source. The two active
shuffles are in distinct boxes and the lists for different $r$
are disjoint. For different pivot tags $a,b$ the relative actions
on each of the two centered factors are random conjugates of
derangements. Each has expectation $-I/(h-1)$ by the two-image
law, and the remaining relative action is deterministic. Thus
$\mathbb E G_r\preceq 2I/h$. Four different Grams are independent.
In dimension at most $h^3$, [image requirements (1)](image-budgets.md)
gives
$$
     \mathbb E\|\mathbb E_r G_r\|^4\le 6/m+4/\sqrt h .
$$
Average over source states and apply Markov. Cauchy over $r$
now gives the absolute pairing bound. Omitted name equalities
cost $1/m$ per walk in full denominators.

The first walk gives [relative cap (1)](lift-shadow-cap.md).
Indeed subtract the $V$ mean in the trilinear test, take an
arbitrary sign weight per box and use Cauchy to drop the pivot
test at fixed $r,a$, before averaging over them. The square
expands with two independent names $s,t$ in the same pivot,
giving exactly the first walk against the $U$ tests. This is
also [lift profiles (2)–(3)](lift-profiles.md). Neither walk
uses a restriction on the prescribed Latin fillings.

## 3. A triple with only one matched mark

Suppose now that the mark $M$ has density at least $1/2-o(1)$
and the four-mark probability tends to zero at this pivot.
By [relative cap (3)](lift-shadow-cap.md), $f=2M-1$ satisfies
the uniform estimate there. We claim that
$$
             R=\mathbb E f(u,v) f(u,v') f(u',v)=o(1).             \tag{1}
$$
The endpoints $u,v$ are a matched arm. Define
$$
 A_{jt}(u)=\mathbb E_{v'\in V_t} f(u,v'),\qquad
 B_{ls}(v)=\mathbb E_{u'\in U_l} f(u',v).
$$
Replace $f(u,v')$ by $A_{jt}(u)$. To bound the error write
$g(u,v')=f(u,v')-A_{jt}(u)$ and use Cauchy to discard $f(u,v)$
at fixed $p,u$. Its squared bound is
$$
 \mathbb E_{p,u,v',v''}
   g(u,v')g(u,v'') f(H_p^{-1}v',H_pu)f(H_p^{-1}v'',H_pu),
$$
with all four variables independent. This is the second walk
of §2, up to bounded factors, since the first product is centered
in both $V$ variables separately. The error is $o(1)$ even for
an adaptive mark. After the replacement just integrate $v'$ in
its fibre. At fixed $p$ its preimage is uniform in $U_l$.
Then average $p$ in its fibre at fixed $u$, making $v$ uniform
in $V_s$ by Latin uniqueness. Thus
$$
 R=\mathbb E_{r,j,t}\mathbb E_{u\in U_j,v\in V_s}
            f(u,v) A_{jt}(u) B_{ls}(v)+o(1),                     \tag{2}
$$
where $s=Q_r(j)$ and $l=Q_r^{-1}(t)$. The names $j,s,t$ are
independent uniform, as are $j,s,l$. We do not make $l$ and
$t$ independently uniform at fixed $j,s$.

Here is why the relative cap applies despite the private indices
$t,l$. On each $U_j$ take the projection $D_j$ onto eigenvalues
at least $\lambda>0$ of the covariance
$\mathbb E_t A_{jt}\otimes A_{jt}$, using probability inner
products. Use $E_s$ on $V_s$ for $B_{ls}$ in the same way.
These ranks are at most $1/\lambda$, since each trace is at most
one. Each normalized retained eigenfunction is bounded pointwise
by $1/\lambda$, by its eigenvector equation. Replacing $A$ by
$D_j A$ costs at most $\sqrt\lambda$ in (2). In fact at fixed
$j,s$ the expected squared norm over $t$ of the contraction of
$f$ against $(I-D_j)A_{jt}$ is at most $\lambda\|f\|_2^2$
on that board, and $\|B_{ls}\|_2\le1$. The same argument for
$B$ uses $\|D_j A_{jt}\|_2\le1$. After both replacements the
remaining absolute average is $o_\lambda(1)$ by (3) of the
relative cap, assembling eigenfunctions of each index into one
global test on its axis and padding by zero. The expansion
coefficients are bounded by one even when they depend on all
the names. Now send $\lambda$ to zero to prove (1).

## 4. Recovering the other colour

The single sign means are $o(1)$ by the relative cap. A triple
with both matched arms and one cross has mean $o(1)$ by the
ordinary cut estimate for $f$. Indeed fix $p$, leave the two
endpoints of the cross free, and the remaining signs are separate
bounded tests on them. The two remaining triples have mean (1)
by swapping the arms. Hence if $q_+$ and $q_-$ count the two
colours as ordered probabilities, the expansion
$$
 8(q_+-q_-)=\sum_{\text{single slots}}\mathbb E f_i+
                 \sum_{\text{triples}}\mathbb E f_i f_j f_k
                 =o(1)
$$
proves the asserted one-pivot implication.

For both endpoint pivots take the intersection of the finitely
many good events. Vanishing four-mark counts at both would give
vanishing monochromatic counts at both, contradicting
[paired endpoint witnesses §§2–6](paired-endpoint-witness.md).
The uncoloured cost of repetitions and intercalates is $o(n^3)$
at both pivots by §1 there. This also applies if the initial
hypothesis is stated for unordered witnesses using exactly
seven letters. The positive constants follow by the same
sequence argument, taking the density deficit and the normalized
witness bound simultaneously to zero in a hypothetical sequence
of failures.

The proof gives a strict improvement from one half in this
randomized class. It supplies neither an arbitrary-density result
nor a conclusion for adversarial host tables in general.
