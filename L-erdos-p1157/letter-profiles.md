# Additive translations with arbitrary letterwise Fourier means

**Scope.** [Common pruning](common-pruning.md) removes the invariant good-set gap from the counting applications. [Partial profiles](partial-profiles.md) gives the corresponding partial-base hypotheses and normalization.

[PROOF, provisional, independent audit wanted] This treats intermediate biases, including many simultaneously. The test only sees a single marked base cell. No pair or four-cell condition on the assigned offsets is needed. The unweighted assumptions on the base are stronger than in [character transfer](character-transfer.md).

## 1. Statement

Let $B$ be Latin of order $m\to\infty$ with the two unweighted hypotheses of [separated weights §1](separated-weights.md). In particular one may take any fixed-exponent twisted family by [many tracks](many-tracks.md). Take any finite abelian group $A$, $r=|A|$, and arbitrary $b:X\times Y\to A$. Use
$$
          L((i,x),(j,y))=(B(i,j), y-x-b(i,j)),\qquad n=mr.
$$
Assume, in the notation of separated weights, that
$$
   \sup_{\chi\in\widehat A}\mathcal D\big(\chi(b)-\mu_\chi\circ B\big)=o(1),
   \qquad
   \mu_\chi(s)=\mathbb E_i\chi(b(i,H_s i)).                         \tag{1}
$$
Then every subset of fixed positive density has $\Omega(n^3)$ ordered boxes on exactly seven vertices. There is no bound on $r$. By the last paragraph of separated weights, the functions $\mu_\chi$ can equivalently be replaced by any specified unit-bounded profiles giving the discrepancy bound. They may change with the letter and need have no gap in modulus between zero and one. The condition may also be checked after subtracting arbitrary row, column and letter translations, since these are relabellings.

## 2. Diagonal control

Take the simultaneous rectangle walk of $L$, first on the preimage of the good base rectangle set. At base letter $s$ and internal letter $t$ each forward coordinate goes to $x+t+b(e)$, and each backward coordinate to $y-t-b(e)$ on its matched cell $e$. On Fourier modes of the four internal coordinates, identify the target with the swapped space. The common $t$ kills the sector unless the two forward characters multiply to the same character as the two backward ones. On a surviving sector the scalar weight at each move is the product over the four positions of $\chi_\nu(b(e_\nu))$, using conjugate characters in the two backward slots.

By [separated weights (5)](separated-weights.md) every such block is within $o(1)$ in norm of the constant projection on base rectangles times $\mathbb E_s\prod_\nu\mu_{\chi_\nu}(s)$. The uniform error in (1) is essential. Distinct modes map to distinct modes, so the operator error on the whole preimage is still $o(1)$. The reference operator has norm at most one and both its domain of dependence and its range consist of functions of the internal rectangle alone.

Use real unit-bounded arrays $f,k$ on the full square with
$$
      \Delta(f)=\sup_{|U|,|V|,|Z|\le1}
      |\mathbb E f(i,x,j,y)U(i,x)V(j,y)Z(x,y)|=o(1).
$$
For $X_f$ the product of $f$ on the four corners of an independent rectangle, the average over the four base indices has $L^1$ norm at most $\Delta(f)$. Indeed insert its sign depending only on the four internal variables, and freeze the second full row and column. The sign becomes a test on $x,y$ and the other corners provide separate row and column tests. Restriction to good rectangles changes this bound by $o(1)$, hence the $L^2$ norm of the restricted mean is $o(1)$ as well.

It follows that the pairing of $X_f$ and $X_k$ through the full walk is $o(1)$, including the $o(1)$ loss on omitted states. This pairing equals the average over full letters of the box fourth power of $f$ times the crossed $k$ inside the box. At a fixed letter the two antidiagonal inputs are a row test and a column test. The box inequality and Hölder therefore give the relative diagonal estimate of [varying column model §1](varying-column-model.md). In this argument the scalar of a balanced block need not be small.

## 3. The single-row estimate

Fix an internal row $x$, a unit-bounded base function $u$ of mean zero and $|v(j,y)|\le1$. In the second hypothesis of varying column model use Cauchy and expand in $t$. The squared test is bounded by
$$
    \sum_{\chi\in\widehat A}
       \mathbb E_s\left|\mathbb E_i u(i)\widehat v_\chi(H_s i)
                                      \chi(b(i,H_s i))\right|^2,  \tag{2}
$$
where $\widehat v_\chi(j)=\mathbb E_y v(j,y)\overline{\chi(y)}$. The constant $\chi(x)$ drops out.

For a nonzero coefficient normalize its base-column $L^2$ norm to one. The inner expression for this normalized function is bounded by one at every $s$. Its first absolute moment is $o(1)$ uniformly in the character. Indeed truncate the column function at height $K$, paying at most $1/K$ in absolute mean by bijectivity. The bounded part costs at most $K$ times the discrepancy in (1) upon replacing the phase by $\mu_\chi(s)$, since the argument of the absolute value can be tested by any letter phase. The remainder is $o_K(1)$ by base (Q) and centring of $u$. Let $K$ grow. This proves a uniform $o(1)$ second moment after normalization. Restoring the coefficients in (2) costs just $\sum_\chi\|\widehat v_\chi\|_2^2\le1$.

Each individual table is an output translate of the additive difference table, with a uniform lower bound by [abelian steps §1](abelian-steps.md). Thus varying column model gives the cubic count. As in [all scalar assignments §2](all-scalar-assignments.md), the unweighted base gap bounds the probability of equal diagonal letters on the base by $o(1)$, using independent random signs on the letters and one dummy cell. Their lifts have total mass $o(1)$ even before marking. This proves §1.

## 4. A converse for a stronger gap

On the same bases the following are equivalent for these additive lifts.

1. The full Latin table has (Q).
2. $\sup_{\chi\ne1}\mathcal D(\chi(b))=o(1)$, with the empty supremum zero.
3. The full rectangle average on the preimage of the good set has norm $o(1)$ off constants.

Indeed test (Q) by $u(i)\chi(x)$, $v(j)\overline{\chi(y)}$, $w(s)\chi(t)$ to obtain the discrepancy for $\overline{\chi(b)}$. Each full test has mean zero for nontrivial $\chi$. Complex tests follow by splitting into real and imaginary parts. For $2\Rightarrow3$, any nontrivial surviving sector in §2 has a factor of discrepancy $o(1)$, so has norm $o(1)$ by separated weights §3. The zero sector has the original base gap. The converse $3\Rightarrow1$ is the usual one-cell Cauchy test using bounded functions and the negligible exceptional set.

In particular (Q) implies (H) on this family by the good-set estimate of [fixed exponents §3](fixed-exponents.md). The implication is special to these lifts. The [counterexample to QH](qh-counterexample.md) varies the linear part with the letter. Neither (Q) nor the stronger gap is required in §1.

## 5. Deterministic recoding of a growing seed

Here is a way to verify (1) with arbitrary dependence on $s$ and many different intermediate biases. Let $G$ be another finite abelian group and $a(i,j)\in G$. Assume
$$
 \sup_{\psi\in\widehat G\setminus\{1\},\ |u|,|v|\le1}
  \mathbb E_s\left|\mathbb E_i u(i)v(H_s i)\psi(a(i,H_s i))\right|^2
       \le \rho,\qquad |G|\rho=o(1).                               \tag{3}
$$
For each $s$ choose an **arbitrary** map $\phi_s:G\to A$. Then $b(i,j)=\phi_s(a(i,j))$ satisfies (1). Indeed for each $\chi$ expand $\chi\circ\phi_s$ in characters of $G$. Remove the constant coefficient as the letter profile. At fixed $s$ the remaining coefficient vector has squared norm at most one by Parseval. Cauchy over the characters and $s$ bounds the discrepancy by $\sqrt{|G|\rho}$. In fact this proves the same discrepancy bound for every unit-bounded scalar test of the pair $(s,a)$ after subtracting the mean in uniform $a$ separately for each $s$.

For a concrete family on the twisted base take $a(i,j)=\lambda(ij)$ with $\lambda:F\to G$ any surjective additive map. We can take
$$
              \rho=O_{P,Q}(q^{-1/20}),\qquad |G|=o(q^{1/20}).
$$
Use [twisted translations (2)](twisted-translations.md) with one polynomial equal to one, independent modulo $1-W$. Its lift by $F$ has gap $O(q^{-1/20})$ off constants on the good set. For the test in (3) take the full row and column functions $u(i)\overline{\psi(\lambda(x))}$ and $v(j)\psi(\lambda(y))$. At a fixed full letter $(s,t)$ their matching correlation is the inner average times $\psi(\lambda(t))$. Its mean square is a one-cell crossing pairing, with conjugations on the second occurrences, as in [all scalar assignments §2](all-scalar-assignments.md). The single-cell test is a mean-zero product of unit-bounded functions. The gap applies by adding a dummy cell, with exceptional cost $O(1/q)$. This proves (3). There are similar examples from any lift with a quantitative one-cell gap. In particular no algebraic requirement is imposed on the maps $\phi_s$ or on the characteristic of the destination group.

## 6. An example outside the earlier weighted implication

Let $G$ in the concrete example have order $h\to\infty$ with $h=o(q^{1/20})$. Use $A=\mathbb F_2^{S\times G}$ and
$$
                      \phi_s(g)=e_{s,g}
$$
where $e$ denotes a standard basis vector. The theorem applies. For every letter the character profiles can separately assume any value in $\{1-2j/h:0\le j\le h\}$ before passing from uniform seeds to actual means. The average in $s$ of the total variation distance from uniform of the actual seed laws is $o(1)$ by §5 applied to indicators of arbitrary subsets of $S\times G$.

Here even passing to any subgroup of bounded index in the dual does not give [character transfer (2)](character-transfer.md). Choose a character with negative values on $\lfloor h/4\rfloor$ of the basis vectors per letter. To impose $O(1)$ binary linear restrictions alter at most $O(1)$ bits by solving for pivot columns. These characters have actual profiles $1/2+o_{L^1}(1)$. Their $(\chi,\bar\chi,1,1)$ norm is at least $1/4-o(1)$ by testing constants as in character transfer §6. But (1) implies $\mathcal D(\chi(b))\le 1/2+o(1)$, whereas pair norm tending to one would give $\mathcal D(\chi(b))\to1$ by character transfer §2 and the ordinary pair and triple gaps. The latter gaps follow here from many tracks §1.

Even agreement on a positive fraction with a sum of row, column and letter translations is impossible in these coordinates. All the sums are in a linear space of dimension at most $3m$, containing at most $3m$ of the distinct basis vectors. Their total probability is at most $3/h+o(1)$ by the joint seed law. The same proof allows any bounded number of extra constant shifts. This comparison does not address arbitrary isotopies of the whole Latin square.

## 7. Random noise with no bias restriction

A deterministic assignment $b_0$ satisfying (1) can be perturbed by independent $A$-valued offsets $Z_{ij}$, of arbitrary laws common within each letter, provided $\log |A|=o(m^2)$. With probability tending to one the conclusion holds for $b=b_0+Z$ simultaneously for all dense marks. It also holds with prescribed length-$m$ lists of offsets in each matching, ordered by independent uniform permutations. In either version the expectations $\alpha_\chi(s)=\mathbb E\chi(Z_{ij})$ may be arbitrary. The expected phases have profiles $\alpha_\chi\mu_\chi$ since the additional factor can be included in the letter test in (1).

For the centred part it suffices to test real signs at the three base vertices and both real and imaginary parts, by splitting complex inputs into real parts and using convexity in each test. At one fixed test and character, a fixed positive deviation has probability at most $\exp(-c m^2)$ up to an absolute factor. In the independent case this is the bounded differences estimate. In the list case expose the ordered tokens successively, treating repeated tokens as distinct. The remaining completions after two possible choices are paired by a transposition, which can change the normalized test by at most $4/m^2$. The exposure martingale has at most $m^2$ increments with this bound, giving the same estimate. Union over $2^{3m}$ sign tests and all characters, then take the tolerance to zero slowly. The proof also allows $\log|A|$ to be replaced by the logarithm of the number of different data of one character on all the initial offsets and the possible noise values.

For example, above the twisted base one may take $b_0$ to be the rational offset of [rational translations](rational-translations.md) after the gauge there. In the split coordinates of its §6, nontrivial characters of the complementary lift have discrepancy $o(1)$ uniformly by its (Q), using §4 here. Trivial ones on that lift see only the constant assignment away from $o(m^2)$ original cells. Arbitrary original values on that exceptional set cost $o(1)$ in (1). Additional noise coordinates are allowed, and independence within the coordinates of a single draw is unnecessary. The same proof works with §5 as the deterministic assignment. A one-letter-dependent law on a subgroup suffices. For arbitrary representatives above a prescribed quotient this argument still needs (1) for the representatives or its expected-phase version. [Random kernel](random-kernel.md) has different hypotheses for nonsplit examples.
