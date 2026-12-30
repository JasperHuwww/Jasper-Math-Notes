# Inheritance of (H) and random translations on abelian fibres

**Later counting results.** [Uniform relabellings](mixed-lifts.md) need no aspect ratio condition. [One-point uniform relabellings](transitive-lifts.md) include group shifts when $\log r=o(m^2)$ by [block moments](block-moments.md). Both use arbitrary partial blocks and just supersaturation on the quotient.

[PROOF, local draft] A second way to transfer counting, complementary to [mixed-lifts.md](mixed-lifts.md). Here the quotient itself satisfies (H). Only one random group element per quotient cell is used. There is a growth restriction.

## 1. Relative operator bound

Use the quotient notation of the mixed-lifts note, now for full squares $Q,L$ of orders $m,mr$. All norms are normalized. Let $\Pi$ average a function on pairs of cells over the four internal coordinates, i.e. the projection onto functions of the quotient rectangle $B$ alone. The simultaneous matching walk $W_L$ preserves the range of $\Pi$ with restriction $W_Q$. Its orthogonal complement is invariant as well, by self-adjointness.

Suppose that, except on rectangles with a repeated quotient row or a repeated quotient column,
$$
\|W_L(I-\Pi)\|_{\rm op}\le\rho=o(1).
\tag{1}
$$
This exception set has measure at most $2/m$ and is invariant since the row and column equalities swap. Assume $m\to\infty$. If $Q$ satisfies (H) uniformly then $L$ does too. In normalized notation for real or complex $|k|\le 2$, write
$$
B_k(i,i',j,j')=k(i,j)\overline{k(i,j')k(i',j)}k(i',j'),\qquad t=\mathbb E B_k.
$$
Assume the quotient bound for every $|f|\le 2$ is
$$
\|W_Q B_f\|_2^2\le\Gamma(\mathbb E B_f)+\eta_m,\qquad
\Gamma(s)\downarrow0\ \text{as }s\downarrow0,\quad\eta_m=o(1),
$$
with nondecreasing $\Gamma$. Then the same kind of bound holds upstairs.

Indeed let $R(B)=\Pi B_k$. Sample one independent internal coordinate for each quotient row and one for each quotient column, and write $f$ for the resulting sampled quotient test. On nonexceptional rectangles $\mathbb E_{\rm sample} B_f=R(B)$ exactly. On the other rectangles the discrepancy is at most 32, so $\mathbb E_{\rm sample}\mathbb E B_f\le t+64/m$. By Jensen and Markov, for any $s>0$ the squared norm contribution of $W_Q R$ on the nonexceptional part is at most
$$
\Gamma(s)+\eta_m+256(t+64/m)/s.
$$
Use here $\|W_Q B_f\|_2^2\le256$ even on bad samples, and $\mathbb E B_f\ge0$. The orthogonal part costs at most $256\rho^2$ on the nonexceptional region by (1), and the entire exceptional region at most $512/m$ by contraction. This proves inheritance by first fixing $s$ then taking $t$ small. More explicitly take $s=\max(\sqrt t,m^{-1/2})$, and bound $\Gamma(s)$ by the sum of its values at the two arguments.

This sampling argument is necessary since the average of a four-corner product on a quotient rectangle does not factor into four independent cell averages. The hypothesis (1) is also implied by the stronger **uniform** version of (2) in the mixed-lifts note on nonexceptional rectangles, by Jensen.

## 2. Random translations

Let $G$ be any finite abelian group of order $r$. In each quotient cell $(y,Q_x(y))$ use the matchings
$$
H_{x,y,a}(b)=b+a+e_{x,y},\qquad a,b\in G,
$$
where $e_{x,y}$ are independent uniform group elements. Thus one may begin with any deterministic offsets and add random translations. If $\log r=o(m)$ then (1) holds with high probability. Consequently every dense subset of the lift has a positive normalized box count with high probability whenever the quotient satisfies (H), by §1 and [one-part counting](one-part-counting.md).

Here is a proof of (1). Discard the repeated-row or repeated-column quotient rectangles as allowed there. On a remaining rectangle $B=(y_1,y_2,z_1,z_2)$ skip the at most four letters $x$ for which $y_i=Q_x^{-1}(z_j)$ for some $i,j$. The skipped transitions have combined operator norm at most $4/m$, as both their row sums and column sums are bounded by $4/m$. Indeed the collision condition is symmetric under reversing the move.

Use the Fourier basis of the four internal coordinates on $G^4$. For each nontrivial character tuple $\xi$ the remaining operator takes that mode to its swapped mode, by (1) of the mixed-lifts note. It is the average of $m$ independent random matrices $U_{x,\xi}$ between the two corresponding quotient-rectangle spaces, with operator norm at most one. For each fixed $x$, a source rectangle has just one possible target and the motion is injective. The scalar is the average over $a$ of a unit phase. The four offsets occurring in it are independent, and at least one carries a nontrivial character, so every matrix entry has mean zero. Independence between different rectangles is unnecessary. Distinct $x$ use disjoint sets of offsets. Distinct modes go to distinct modes, so it suffices to bound the maximum over at most $r^4$ such norms.

For clarity put $V_x=\left(\begin{smallmatrix}0&U_{x,\xi}\\U_{x,\xi}^*&0\end{smallmatrix}\right)$. These are independent mean-zero Hermitian contractions of dimension at most $2m^4$. For fixed Hermitian $C$ and a Hermitian contraction $V$, the trace-exponential calculation in [mixed-lifts §4](mixed-lifts.md) gives $h''(t)\le h(t)$ for $h(t)=\operatorname{tr}\exp(C+tV)$, since $V^2\preceq I$. For $t\ge0$ this gives
$$
h(t)\le h(0)\cosh t+h'(0)\sinh t
$$
by integrating $h''-h$ against $\sinh(t-s)$ for $0\le s\le t$. At each independent step the linear term averages to zero. Thus
$$
\Pr\left(\left\|m^{-1}\sum_x U_{x,\xi}\right\|\ge\delta\right)
\le 2m^4\exp(-m\delta^2/2)
$$
by the trace bound on the largest dilation eigenvalue, taking $t=\delta$ and using $\cosh t\le e^{t^2/2}$. A union bound over the nonzero frequencies proves (1), for example with $\rho=4/m+\sqrt{12\log(mr)/m}$. The case $r=1$ has no nonconstant modes.

## 3. Limits

This result differs from the independent permutations theorem. The latter allows arbitrary quotients with the supersaturation input, arbitrary Latin blocks and no aspect ratio constraint. Here only the offsets are random and the argument depends on (H) for the quotient. A large cyclic or elementary abelian quotient cannot simply be assumed to have that property. In fact (11) in the mixed-lifts note can fail for translations: nontrivial additive characters of the three internal coordinates can be chosen to cancel on the equation $t=b+a+e_{x,y}$, and the per-cell factor cancels the offset. The independent internal expectation is zero. Real tests follow by expansion. Hence the two proofs use different information.
