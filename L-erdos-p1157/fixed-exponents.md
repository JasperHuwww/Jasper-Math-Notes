# Fixed-exponent twisted fields: a shorter route to (H)

[PROOF, local research draft, unrefereed] 2026-12-27. The auxiliary arguments are [odd characteristic](single-fold.md), [characteristic two](single-fold-char2.md), [pairs](twisted-pairs.md), [exceptional words](twisted-exceptional.md), and [one-part counting](one-part-counting.md). No ProofMesh verification or external publication is claimed.

**All three pivots.** [Proof map and quantitative conclusions](twisted-all-pivots.md) include a separate ten-letter argument for the input pivots. Ordinary (H) can fail at one input even though the count on exactly seven vertices remains cubic there. The theorem below tests the output pivot.

**Shorter exceptional estimate.** [Path differentials §§1–3](path-differentials.md) now gives dimension at most five uniformly at length ten. This can replace the earlier exceptional-word input in §2. [Many tracks](many-tracks.md) allows arbitrary fixed numbers of simultaneous coordinates by increasing the word length. Both are further local hand proofs.

**Extensions.** [Letter curves](letter-curves.md) treats the two orientations with different exponents and different letter coordinates. [Algebraic lifts](algebraic-lifts.md) applies it to blocks. [Centred packets §§3–6](centred-packets.md) gives the later curve budget and a separate (H) theorem for assemblies of independently relabelled matchings.

## Theorem

Fix a prime $p$ and distinct positive integers $i,j$. Up to transpose write $P=p^i<Q=p^j$, $D=Q/P-1$. Let $F=\mathbb F_{p^k}$, $n=|F|-1$, and take any
$$
c\in F^\times\setminus (F^\times)^{P-1}(F^\times)^{Q-1}.
$$
The table $L(x,y)=xy-cx^P y^Q$ on $F^\times$ is Latin. As $k\to\infty$ these tables satisfy (H) uniformly in admissible $c$. For each fixed density $\kappa>0$ every subset of at least $\kappa n^2$ cells has $\gg_{\kappa,p,i,j}n^3$ nontrivial ordered boxes with equal antidiagonal letters. Thus the corresponding linear triple system contains four distinct triples on at most seven vertices. The same conclusion holds after arbitrary relabellings of rows, columns and letters.

In characteristic two admissibility forces $P\ge4$ since $P=2$ would give $P-1=1$. The argument in this case uses the inseparable-residue calculation of [the characteristic-two note](single-fold-char2.md) at length ten. The condition on $c$ excludes nonzero zeros, and each map in one coordinate with the other fixed nonzero is additive with trivial kernel, hence a permutation. If $i=j$ the table is a relabelled group table via $z\mapsto z-cz^P$. If one exponent index is zero it is a group table after permuting one input. These reductions require the Latin condition. They do not predict (H) for group tables. Fixed indices are essential in the estimates below.

## 1. The ten-step trace

For each symbol $s$ let $H_s$ send a row to the column containing $s$ there. On cells $T_s(x,y)=(H_s^{-1}(y),H_s(x))$ is an involution. On ordered pairs of cells put $W=n^{-1}\sum_s T_s^{\otimes 2}$ acting by pullback. Write $M=\mu_D(F)$ and let $U$ consist of pairs whose two row coordinates have ratio outside $M$ and whose two column coordinates have ratio outside $M$. Its complement has size at most $2Dn^3$. Since $L(\lambda x,\lambda^{-1}y)=L(x,y)$ for $\lambda\in M$, each move preserves $U$ and its complement.

The trace of $W^{10}|_U$ is $n^{-10}$ times the number of ordered words of length ten with a starting pair in $U$ returning to itself. For a fixed word, the row track alternately applies $H_s,H_s^{-1}$ and the column track alternately applies $H_s^{-1},H_s$. After ten steps both tracks have to close individually. The data are exactly two R walks and two C walks of [single-fold.md](single-fold.md), with common letters and the stated initial inequalities. The ten edges of each cycle occur in word order. All other vertex inequalities follow on $F$-points by bijectivity. The two orientations of the cycle correspond to exchanging the colours, equivalently rotating the letters by one place.

## 2. Component count

Impose the ratio exclusions at the starting positions algebraically by $(x'/x)^D\ne1$, $(y'/y)^D\ne1$. Over an algebraic closure, on the generic word each is exactly the unrelated-pair condition by §3 of [twisted-pairs.md](twisted-pairs.md). The appropriate single-double-point argument and §4 of the pair note give one geometric orbit on the product of the two unrelated-pair sets. Hence there is exactly one irreducible component dominating word space, of dimension ten. Here one may first take the common open where the two separable lifted models are finite étale. Components dominating the base correspond to field factors of the generic fibre, or equivalently Galois orbits on its geometric points. The finite purely inseparable changes back to the original variables are universal homeomorphisms and preserve components.

By [path differentials §4](path-differentials.md), a positive-dimensional single-track fibre can only occur on a word locus of dimension at most five. Its four-track contribution has dimension at most $5+4=9$. Any other nondominant component has dimension at most nine by generic finiteness over its image. The earlier [twisted exceptional](twisted-exceptional.md) is an alternative for this step. Therefore the unique geometric top component is defined over $F$. Taking reduced structures, the affine variety (encode the nonvanishings by inverting their product) has bounded ambient dimension and degree in terms of $P,Q$ only, by the explicit equations and Bézout. The same is true of its components. By the uniform affine Lang–Weil estimate, e.g. [Ghorpade–Lachaud](https://arxiv.org/abs/0808.2169), and the elementary degree bound on the lower-dimensional union, the count is
$$
|F|^{10}+O_{P,Q}(|F|^{19/2}).
$$
Consequently $\operatorname{tr}(W^{10}|_U)=1+O_{P,Q}(n^{-1/2})$. No specialization in $k$ or choice of a particular nonsquare is required.

## 3. Contraction and counting

The operator is self-adjoint and fixes constants. All other eigenvalues on $U$ have absolute value $O_{P,Q}(n^{-1/20})$, since their tenth powers are nonnegative. Put $\xi=|U^c|/n^4$ and let $\rho$ bound these absolute values. For a function $f$ on cells bounded by two, set
$$
B_f(x,x',y,y')=f(x,y)\overline{f(x,y')f(x',y)}f(x',y'),\qquad
t=n^{-4}\sum B_f=n^{-4}\|f\|_\square^4.
$$
Expanding the square of the average gives exactly $\|f\|_G^8=n^2\|W B_f\|_2^2$ with counting measure as in [Theorem Q](theorem-Q.md). On $U$ project to constants and bound the orthogonal part by $\rho$, and use contraction on $U^c$. This yields
$$
n^{-6}\|f\|_G^8\le (t+16\xi)^2/(1-\xi)+256(\rho^2+\xi)
 \le 2t^2+O_{P,Q}(n^{-1/10})
$$
for large $n$. This is (H). Lemma 2 of Theorem Q and [one-part counting](one-part-counting.md) finish the proof. In a nontrivial box the rows and columns are distinct, and the four triples use two row vertices, two column vertices and at most three symbol vertices. Each unordered set of four cells has bounded ordering multiplicity.

The A-side is unnecessary here. In fact functions on $U$ depending only on the first cell form an invariant copy of the one-cell walk, with the same norm ratio because every first cell has exactly $(n-|M|)^2$ admissible partners. Hence its nonconstant spectrum also has absolute value $O_{P,Q}(n^{-1/20})$. This is independent of the old induction in §12.100.
