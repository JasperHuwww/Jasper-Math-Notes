# Fixed-length replacements preserving the symbol and the colour

[PROOF, provisional hand proof] The positive excess on **one**
projection suffices at arbitrary density. The row comparison and
the two physical arms can all be taken within the original colour.
The holes are in the whole table, shared between all colours.
Compare [nearby tips §1](ramsey/nearby-tips.md) for a different
scale condition and a length depending on the page norm, and
[fixed-length owners](fixed-length-owners.md) for sharper multiplicity
bounds, extra owners and two hole marginals near half.

## 1. Statement

Let $T$ be a nonempty order-$n$ partial Latin table. Write $F$ for
its $XY$ projection. Take any disjoint marks $E_1,\ldots,E_l\subset T$,
with $l$ fixed, allowing unmarked entries. The marks can be selected
after seeing $T$. Choose $j_i\in\{1,2\}$, and write
$$
 B_i=A_X(E_i)^{j_i},\quad R=\max(1,\max_i\operatorname{tr} B_i),
 \qquad v=n^3/Q_Z(T),                                                \tag{1}
$$
where $A$ is the [raw page matrix](negative-capacity.md) and $Q_Z$
counts ordered pairs of actual arms at a common $z$ with both
$XY$ crosses in $F$, including repetitions. The traces are bounded
above by the respective whole-table traces by entrywise domination.

Given $\epsilon>0$, there is an increasing function $M=M_{\epsilon,l}$
with $\log^* M(R)\le\log^*R+O_{\epsilon,l}(1)$ such that if $v>M(R)$,
one can assign all but $\epsilon n^2$ marked entries simultaneously
to **distinct** original holes as follows.
$$
 (x,y,z)\in E_i\ \mapsto\ (s,y),\qquad
             F(s,y)=0,\quad (s,p,z)\in E_i,\quad B_i(x,s)>0.        \tag{2}
$$
Thus $s\ne x$ and $p\ne y$. In the word presentation of $E_i$ alone,
$xs^{-1}$ costs at most $8j_i$ and $syz$ costs at most $8j_i+1$.
Indeed a common page key gives a comparison of cost eight, and
two successive such comparisons give cost sixteen. Repetitions are
allowed in the proofs. No assumption on $Q_X$ or $Q_Y$ is needed.

Increasing $M$ by a factor depending only on $\epsilon,l$ if necessary,
one may forbid in advance up to $\lfloor n/M(R)\rfloor$ destinations
per marked entry. In particular at least $1+\lfloor n/M(R)\rfloor$
assignments can be made with no source-destination edge repeated.
The number of rounds here can be much smaller than the $n/L$ scale
at half in fixed-length owners. Equivalently, if (2) fails by a
fixed fraction, $12N+|T|\ge n^3/M(R)$ for the actual four-set count
$N$. For bounded traces this is a cubic lower bound, even if the
marks and the forbidden lists depend on the input. A growing $M$
can make the bound vacuous after removing repetitions.

## 2. A common experiment on rows

Use $0<\epsilon<1$ and put $\theta=\epsilon/(32l)$.
Write $a_i(x)=\sum_s B_i(x,s)\le1$. For any row set $W$ the density
$d_{i,W}=|E_i\cap(W\times Y\times Z)|/n^2$ satisfies
$$
 d_{i,W}^{8j_i}\le \mathbf1_W^\top B_i\mathbf1_W/n
                  \le n^{-1}\sum_{x\in W}a_i(x).
$$
This is the rectangle bound of [fixed-length owners §2](fixed-length-owners.md).
Call colour $i$ active at $x$ if $a_i(x)\ge\theta^{16}$.
At most $l\theta n^2$ marked entries have inactive own colour.
Drop them from the demands only. All page and symbol tests continue
to use the original marks.

Each $B_i$ is a sum $\sum_k w_k p_k p_k^\top$ with nonnegative
weights and probability vectors $p_k$. For $j_i=1$ normalize the
nonzero page vectors, absorbing squared masses into the weights.
For $j_i=2$ do this to the columns of $A_X(E_i)$.
At active $x$ draw $k$ with probabilities $w_k p_k(x)/a_i(x)$.
At inactive $x$ use a null symbol separate from all real keys.
Reject a real draw if $n p_k(x)>D$, where
$D=32l R/(\epsilon\theta^{16})$.
Under a uniform row the rejection probability is at most
$$
   \frac{\sum_k w_k\|p_k\|_2^2}{D\theta^{16}}
                       \le\frac{\epsilon}{32l}.
$$
For each colour use the reference law putting mass $w_k/(2n)$ on
each real key and the remaining mass on the null symbol. This is a
probability law since $\sum_k w_k=\sum_x a_i(x)\le n$. Every retained
draw has density at most $C=2D/\theta^{16}$ relative to this law.

Draw these keys independently given $x$, keeping only joint success.
Also record the class of $x$ in **any** partition into $m$ classes.
Denote an outcome by $u$, its subprobability by $\lambda_u$ and
the posterior row law by $\rho_u$. Put
$$
 P(x,s)=n\sum_u\lambda_u\rho_u(x)\rho_u(s),\qquad
 a(x)=\sum_sP(x,s),\qquad S=m C^l .
$$
Then
$$
 0\le a\le1,\qquad \mathbb E_x(1-a(x))\le\epsilon/32,\qquad
     \operatorname{tr}P\le n\sum_u\lambda_u\max_x\rho_u(x)\le S.     \tag{3}
$$
In fact $n\lambda_u\rho_u(x)$ is the conditional outcome probability
given the row. Its maximum is at most $C^l$ times the product reference
probability of the key tuple. Summing over the $m$ class labels gives
(3), even with arbitrarily many keys. The matrix is positive
semidefinite and symmetric with both sums at most one. On its
support the two rows have the same class. If colour $i$ is active
at $x$ the common outcome requires a real $i$-key at both rows,
so $B_i(x,s)>0$. The separate null symbols let us impose several
comparisons without requiring all marks to have large degree everywhere.

## 3. Balancing all column cuts on these outcomes

Let $U$ be any matrix from an experiment satisfying (3), with the
same representation using $\lambda,\rho$ and trace cap $S\ge1$.
For any $\eta>0$,
$$
 \sum_u\lambda_u\mathbb E_y(\rho_u(F_y)-1/2)_+\le\eta,
       \qquad F_y=\{x:F(x,y)=1\},                                  \tag{4}
$$
provided $\log^*v\ge\log^* S+O_\eta(1)$ with sufficiently large
constant. This assertion is uniform in the experiment. Indeed take
a row partition of $F$ with means $F'$ at individual columns and
$\|(F-F')/n\|_{\rm op}\le\eta/(2\sqrt S)$. As in
[matching trace tests §1](matching-trace-tests.md) this uses at most
$2^{1+O_\eta(S^4)}$ classes. Apply [pivot loads (1)](pivot-loads.md)
to bound $\mathbb E(F'-1/2)_+$ by $\eta/2$. This pays for the same
positive part averaged under the posteriors, by Jensen and $a\le1$.
With $g=F-F'$ the mean square residual is
$$
 \sum_u\lambda_u\mathbb E_y(\rho_u g_y)^2
                  =n^{-2}\operatorname{tr}(Ugg^\top)
                  \le S\|g/n\|_{\rm op}^2\le\eta^2/4.
$$
This proves (4). In particular the outcome space itself needs no
bounded partition complexity.

## 4. A partition chosen before the experiment

Write $G_i$ for the $XZ$ shadow of $E_i$. Set
$\beta=\epsilon^2/16$ and $\gamma=\epsilon^4/(4096l)$.
There are nested row partitions with means $G_i^0,G_i^1$
at individual symbols, such that with $m$ the **coarse** class
count and $S=m C^l$,
$$
 \|(G_i-G_i^1)/n\|_{\rm op}\le\gamma/S,\qquad
                   \mathbb E|G_i^1-G_i^0|\le\gamma                 \tag{5}
$$
for every $i$. Start with one class. Given a partition, refine
for all $l$ cuts at accuracy $(\gamma/S)^4/32$, using that same $S$
throughout the step. At most $O_l((S/\gamma)^8)$ binary splits
suffice by the sum of the $l$ squared energies. If any second
inequality fails, the same sum grew by more than $\gamma^2$.
Thus at most $1+\lceil l/\gamma^2\rceil$ steps are needed.
In particular $\log^*S\le\log^*R+O_{\epsilon,l}(1)$, with a
deterministic increasing upper bound $S_*(R)$ of this height obtained
by taking the maximal class growth at each step. Now perform §2
with the coarse partition. Take $v$ large enough for (4) at
$\eta=\epsilon/16$, using $S_*(R)$ instead of $S$.

## 5. Counting edges across a deficient cut

For each $y$ choose any subset $D_y$ of the remaining demands in
that column, identified with rows, and any subset $J_y$ of the
**whole-table** holes there. Write $H_y=X\setminus(F_y\cup J_y)$.
Suppose
$$
                \sum_y (|D_y|-|J_y|)\ge \epsilon n^2/2 .            \tag{6}
$$
On each outcome and column put
$$
  u_0=\rho_u(D_y)-\rho_u(J_y)-2(\rho_u(F_y)-1/2)_+ .
$$
Then $\rho_u(D_y),\rho_u(H_y)\ge(u_0)_+$, using $D_y\subset F_y$.
By (3),(4),(6) the integral of $u_0$ against $\lambda$ and uniform
$y$ is at least $\epsilon/2-\epsilon/32-2\epsilon/16\ge\epsilon/4$.
Consequently
$$
             n^{-2}\sum_y\sum_{x\in D_y,s\in H_y}P(x,s)
                 =\sum_u\lambda_u\mathbb E_y\rho_u(D_y)\rho_u(H_y)
                 \ge\epsilon^2/16.                                 \tag{7}
$$
For the next step we retain the stronger lower bound
$(11\epsilon/32)^2$ from the preceding line.

For $x\in D_y$ let $z=z(x,y)$ be the actual symbol and $i=i(x,y)$
its colour. Insert the factor $G_i(s,z)$ into (7) and denote the
resulting left side by $W$. Replacing $G_i$ by $G_i^1$ costs at
most $l\gamma$. For each $y,i$ restrict $P$ to the corresponding
demand rows and to $H_y$. Its trace norm is at most $S$ as a
submatrix of a positive semidefinite matrix of trace at most $S$.
The symbols on those demands are distinct, so the transposed error
submatrix has norm at most $n\gamma/S$ by (5). Trace duality and
summation prove the bound. Replacing $G_i^1$ by $G_i^0$ costs at
most another $l\gamma$, since at fixed $i,s,z$ each $x$ supplies
at most one $y$, and $\sum_x P(x,s)\le1$.

Now $G_i^0(s,z)=G_i^0(x,z)$ on the support. For the low values
$G_i^0(x,z)<b$, there are at most $lb n^2$ marked entries in total,
by summing the actual symbol degrees on the coarse classes.
Take $b=\beta/l$. The row sum bound therefore gives
$$
 W\ge b((11\epsilon/32)^2-\beta)-2l\gamma
                            \ge\epsilon^4/(512l).                  \tag{8}
$$
This is where it matters that the test retains the original symbol.
A positive summand gives precisely (2) with $s\in H_y$.

## 6. Forbidden lists and matching

The squared sum of the unnormalized coefficients $P(x,s)$ over
source and destination pairs is at most $n\|P\|_F^2\le nS$ by
substochasticity. Excluding $k$ destinations per source costs at most
$\sqrt{k S/n}$ in (8). Take $M(R)$ larger than
$(1024l/\epsilon^4)^2 S_*(R)$ and large enough for §4.
With $k\le n/M(R)$ the retained edge weight in (8) is positive.
If a maximum matching misses more than $\epsilon n^2/2$ of the
remaining demands, start alternating searches from all its unmatched
sources. The reached demands and their full allowed neighbourhoods
give $D_y,J_y$ satisfying (6) with no edge to $H_y$, a contradiction.
Restoring the discarded inactive demands as possible exceptions proves
the statement. Repeating while forbidding previous assignments proves
the batch claim.

The conclusion provides two actual arms and an ambient hole. It
does not ensure that the reverse cross is occupied, nor that any
two chosen assignments complete an actual four-set.

[DATA] The [same finite checks](code/check_codex_seven_transfer.py)
exercise the product law, null symbols, likelihood clipping, the
posterior trace bound and the Hall cut lower bound on 288 component
laws and 36,864 cuts. The check of rejection uses the sum over rows
with its factor $n$, while §2 states the average. No test realizes
the height regime of §4.
