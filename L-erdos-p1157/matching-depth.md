# Repeated transfer with a growing number of matching steps

[PROOF, provisional hand proof] The likelihood estimate in
[matching information §1](matching-information.md) applies to general
iid mixtures. To use it at growing depth we change the mixture between
successive steps. All tests are still on the same partial Latin table.
The lower bound for the initial information has a term quadratic in
the logarithm of the inverse error at the longest stated depth.

## 1. Statement

Use $d=|T|/n^2$, $w$ the largest mean absolute line error from half,
$K$ the ordinary cube count divided by $n^4$, and on one chosen part
the raw page transition $A$ of [negative capacity §1](negative-capacity.md).
Write
$$
 M=n^{-1}\sum A\ge d^8,\qquad P=A/(nM),\qquad
 I=I_P(x;s),\qquad r=\operatorname{tr}A^2 .
$$
Fix a path of $l$ changes of part starting on this axis.
Let $\mathcal E_0$ be the support of $A$.
Form $\mathcal E_{j+1}$ from $\mathcal E_j$ by transporting both ends
through the same actual matching to the next part, taking the union
over the possible pivot letters. Let $U^{\rm path}_l$ count the
**distinct originally missing triples with all three pair owners**
obtained from an entry by changing a single coordinate along
$\mathcal E_j$ for $0\le j\le l$ or its relational square for $0\le j<l$.
This permits repetitions within the proof. Only that one part is
changed in each test. The tests have word cost at most $13+4l$ in
the unpinned presentation. Unrestricted counts at this length can
include many other shapes, in particular [the two-axis supply](one-source-nineteen.md).

Use either of the two parts different from the last one as terminal
pivot. Let $\nu$ count its ordered minus records in units of $n^3$.
These use actual matched entries with both opposite crosses absent.

Suppose $L\to\infty$ is real, $l$ an integer, $1\le l\le L$, and
$$
              w+K/n+\sqrt{rU^{\rm path}_l/n^3}\le 2^{-L}.               \tag{1}
$$
Then $\nu>0$ eventually. Outside $o(1)$ probability under the **original**
$P$,
$$
     \log_2(n A(x,s))\ge
          \log_2(1/\nu)+\frac{lL}2-\frac{l(l-1)}4
                           -O((l+1)\log_2 L).                   \tag{2}
$$
In particular
$$
 \log_2(\nu r)\ \ge\ \frac{lL}2-\frac{l(l-1)}4-O((l+1)\log_2 L),   \tag{3}
$$
and $I$ is at least $1-o(1)$ times the right side of (2) up to
an additive $O(1)$. When $l=\lfloor L\rfloor$ the leading increment
is $L^2/4$. The estimate keeps the negative budget in addition to
the initial squared mass. It says nothing about sequences on which
the short missing targets in (1) are abundant.

## 2. A normalization that retains the mixture

In this proof a state on a part is a symmetric nonnegative matrix $R$
with row sums at most one, admitting a finite factorization
$R=\sum_i u_i u_i^\top$ with nonnegative vectors. This suffices
for all the mixture arguments. Indeed sample the probability vector
$u_i/b_i$, $b_i=\sum_x u_i(x)>0$, with probability $b_i^2/n$,
and the zero vector with the remaining probability. The resulting
$\lambda$ satisfies $R=n\mathbb E\lambda\lambda^\top$ and
$n\mathbb E\lambda(x)=\sum_s R(x,s)\le1$. The argument below permits
a different factorization at every step.

Put $\gamma=L^{-2}$ and omit on each part the letters with normalized
degree above $1/2+\gamma$. Their fraction is at most $w/\gamma$.
Restrict $A$ on both indices accordingly to get $R_0$. This deletes
at most $2w/\gamma$ of its mass in units of $n$. Choose a path of
$$
             b=\min(l,\lfloor L-50\log_2 L\rfloor)
$$
matching steps by following the prescribed prefix. For terminal tests
on a fixed path we require the prescribed pivot to differ from the
part at step $b$. If it is that part, shorten the prefix by one
further step and use this new value of $b$. The final part then differs
from the pivot. This extra change only occurs when the cutoff is
active and costs $O(\log L)$ in the leading sum.

At step $j$ write the current part as $X$, the next as $Y$ and the
pivot part as $Z$, permuting notation afresh. Set $M_z(x,y)=T(x,y,z)$,
and form
$$
          B=\frac1n\sum_z M_z^\top R_j M_z,\qquad C=4B.
$$
This $B$ is exactly the image in matching information §1. Restrict $C$
on both indices to the retained letters of $Y$, obtaining $C_0$.
Put $D_{yy}=\min(1,1/\sum_t C_0(y,t))$, using one at zero rows, and
$R_{j+1}=D C_0 D$. This is a state since the nonnegative factorization
persists and every row sum is at most one. It is dominated entrywise
by $4B$. No changes are made to which entries may serve as witnesses.

Each retained row (and each retained column) of the operator carrying
ordered input pairs to ordered output pairs before the factor four has
sum at most $1/2+\gamma$. Indeed after restriction each possible common
pivot is counted at most once and must occur at either specified letter.
Cauchy with these two sum bounds gives
$$
 \|R_{j+1}\|_F\le (2+4\gamma)\|R_j\|_F,\qquad
 \operatorname{tr}R_{j+1}\le(2+4\gamma)\operatorname{tr}R_j.         \tag{4}
$$
For the trace, a surviving diagonal comes from a diagonal by matching
injectivity. Both statements allow the final diagonal scaling.

## 3. Uniform control of the errors and the clipped mass

A positive pair in $R_j$ has a word comparison of cost at most $8+2j$.
This holds initially by the split cube. A move conjugates a difference,
possibly inverted, using two further cell relations at the common
pivot. Scaling and deleting cannot create support.
For $S_j,e_j$ in [projected negatives §1](projected-negatives.md)
at state $R_j$, the single and squared tests therefore use targets
of cost at most $9+2j$ and $17+4j$ respectively. Test the latter
only at $j<b$. The diagonal costs at most $\operatorname{tr}R_j/n$
also for the square, by the spectral interval $[0,1]$. Off the diagonal
the two unchanged coordinates determine the base entry. Hence the
squared target mass is at most $\|R_j\|_F^2/n^3$ for either test by
contraction. By (1) and (4),
$$
       S_j+w\ll 2^{j-L},\qquad e_j\ll 2^{j-L}\quad(j<b),           \tag{5}
$$
with the first estimate valid also at $b$. Here
$(1+2\gamma)^b\le \exp(2/L)$ and $S_j$ uses the full table.

Define $\mu_j=R_j/n$ and $c(x,s)=\mathbb E_z G(x,z)G(s,z)$ for
the current step. As in matching information §3,
$$
         \sum\mu_j|c-1/4|\ll 2^{(j-L)/2}\ll L^{-25}.               \tag{6}
$$
The same applies to the minus fraction at the terminal pivot.
Thus $\sum C/n=\sum\mu_j+O(L^{-25})$. We must check that the step
clipping loses little. The vector of row sums of $C$ differs in mean
absolute value by $O(\sqrt{S_j+w})$ from
$$
        \frac2n \sum_{x,z} T(x,y,z) \sum_s R_j(x,s)
$$
as a function of $y$. To see this, expand the actual row sum with
$4 G(s,z)$ in place of the factor two. After taking absolute values
and using uniqueness of $y$, the error is bounded by
$$
 \frac4{n^2}\sum_{x,z}\left|\sum_s R_j(x,s)(G(s,z)-1/2)\right|
 \le 4\mathbb E_\lambda\mathbb E_z
             \left|\sum_s\lambda(s)(G(s,z)-1/2)\right|.
$$
Use the signed degree bound in projected negatives §2. The reference
vector is at most $2d_y$, whose excess above one has mean at most
$2w$. Moreover $C$ has row sums at most four. The first restriction
costs at most $8w/\gamma$ in units of $n$, and the diagonal scaling
costs at most twice the mean positive excess by $1-D_{yy}D_{tt}
\le (1-D_{yy})+(1-D_{tt})$. Consequently
$$
                     n^{-1}\sum (4B-R_{j+1})\ll L^{-25}.          \tag{7}
$$
This also proves that the total masses stay $M+o(1)$.

## 4. Keeping the original starting law

Start with the unnormalized $\mu_0$. Maintain a path submeasure with
current marginal at most $c_j\mu_j$, where $c_0=1$ and
$c_{j+1}=c_j/(1-4\gamma)$. All $c_j\le1+O(1/L)$. Discard the pairs
with common fraction below $1/4-\gamma$, at cost $O(L^{-23})$
by (6). From every remaining pair choose a uniform common pivot and
use its actual images. The record measure is dominated by
$4c_{j+1}$ times $\Pi$ of matching information §1 at this step.
Discard also all records with
$$
      R_j(x,s)/B(y,t)\le L^{-16}/\delta_j,\qquad
      \delta_j=\min(1,e_j+\sqrt{S_j+w_j}),
$$
where $w_j$ is the current part's line error. This costs $O(L^{-4})$
by (1) there. Positivity of $\delta_j$ follows from the mass limits.
Finally keep the new pair with probability $R_{j+1}(y,t)/(4B(y,t))$
when the denominator is positive. By (7) the loss is $O(L^{-25})$,
and the desired marginal domination holds. Thus all steps together
lose $o(1)$ mass. On every surviving path,
$$
          \log_2\frac{R_j(x,s)}{R_{j+1}(y,t)}
                 \ge (L-j)/2-16\log_2 L-O(1)                      \tag{8}
$$
by (5). This comparison only involves positive entries.

At the last part discard pairs with minus fraction below $1/8$,
costing $O(L^{-25})$. There are at most $8\nu n^2$ remaining
ordered pairs, necessarily a nonempty set. Discard also those with
$nR_b\le1/(L\nu)$ at cost $O(1/L)$ by marginal domination.
Telescope (8). Replacing $b$ by $l$ in the leading sum costs
$O((\log L)^2)$ when the cutoff is active and zero otherwise.
The starting projection is dominated by $A/n$ and has mass $M-o(1)$.
This proves (2) even for the untrimmed starting probability. Taking
the first moment of $nA$ gives (3). For information the negative
part of $\log_2(nA)$ has bounded expectation by
$\Pr_P(n A<2^{-u})\le2^{-u}/M$ and the marginal divergences cost
$O(1)$, just as in matching information §4.

## 5. A formulation with a supplied vacancy budget

For each fixed $a>0$, put $H=\log_2(2+\nu r)$ and
$L=(2+a)\sqrt H$. Fix any path of $\lfloor L\rfloor$ steps ending off the chosen pivot. If $H\to\infty$ and $w+K/n\le 2^{-L-1}$, then
$$
              U^{\rm path}_{\lfloor L\rfloor}>
                         \frac{n^3}{4r}\,2^{-2L}                   \tag{9}
$$
eventually. Otherwise (1) holds along a subsequence and (3) gives
$H\ge L^2/4-O(L\log L)$, a contradiction. This tradeoff concerns
original missing triples with the indicated path restriction. It is
the restriction to one history of axes and one changed coordinate that
matters here. The unrestricted count at length nineteen already has
the lower bound of [one source](one-source-nineteen.md) in this regime. The history proof only needs
the bounds on the single and squared tests in (5), which may be
imposed directly in place of the count in (1), with $w\le 2^{-L}$.
