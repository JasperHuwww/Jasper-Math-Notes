# Common prime budgets for sumsets and the distribution of four-term differences

Local proof draft. The independent collaboration thread proposed the actual-support radius bound, summing the active factors over auxiliary primes, the moving-threshold argument for exact products and a robust version counting possible common four-term differences. Below we keep the integer staircase in the prime budget and integrate the entropy directly. The collaboration thread then suggested applying this argument on a section in the product. This gives a bound for **each value** of the four-term difference without limiting the number of possible representations in the ambient sumset.

## 1. Parameters and results

Use the notation of [common vertices](common-vertex-slicing.md) and [nested supports](nested-prime-laws.md). In particular $L=\log(2N)$, $\ell=\log L$, $n=L/\ell$, $m=8/11$, $a=c_*/2$, and
$$
 \beta(b)=\frac{c_*}{2\ell-\tfrac12\log\log\ell+K}+\frac b{\ell^2},
 \qquad b(v)=-a\log v,\qquad
 \Psi(b)=m\int_0^b(1-2e^{-z/a})_+\,dz.
$$
Write $F_C(\beta)$ for the log maximum of $\mathcal E_{\mathbb Z}(f)$ over nonnegative functions supported in the finite set $C$ with $\|f\|_{4/(3-\beta)}=1$. A positive support is the set where a particular maximizing function is strictly positive. All asymptotics concern sequences with $N\to\infty$.

**Prime budget.** Assume only that $A\subseteq[1,N]$ occupies at most half the classes modulo every odd prime square. If a translate of $C_1+\cdots+C_k$ lies in $A$, where each $C_i$ is a non-singleton positive support at $\beta(b(t))$ for fixed $0<t<1/2$, then
$$
 t\sum_{j=1}^k\sqrt j\ \le\ k+o(1). \tag{1}
$$
In particular $k\le 9/(4t^2)+o(1)$. No injectivity of addition is needed. If the translate lies in the common vertex set $S$ of [§4 of the two-digit proof](common-vertex-slicing.md), then
$$
 t\sum_{j=1}^k\sqrt j\ \le\ k/2+o(1),\qquad
 \sum_{i=1}^k\log |C_i|\le
 m\left(k-2t\sum_{j=1}^k\sqrt j+o(1)\right)L . \tag{2}
$$
Here and below the assertions about $S$ use the hypotheses for its construction, including (3) in that note, or the stronger [nested hypothesis (1)](nested-prime-laws.md).

**A strict gap on a subset of a product.** Suppose $C+D\subseteq S$. A translation can always be absorbed into $C$. Let $\varnothing\ne\Gamma\subseteq C\times D$ with
$$
 R_\Gamma=\max_x|\{(c,d)\in\Gamma:c+d=x\}|=N^{o(1)}.
$$
There is no bound on the multiplicity in $C+D$ itself. Write $F_\Gamma$ for the log optimum with the equation in $\mathbb Z^2$. Fix $0<t<1/2$ and set $b_0=b(t)$. There is a positive gap
$$
 \frac{\ell^2}{L}F_\Gamma(\beta(b_0))
 \le \Psi(b_0)-\delta+o(1) \tag{3}
$$
under any one of the following conditions.

* Some optimizer on $\Gamma$ has both projections nonconstant on its positive support.
* Each of $C,D$ admits an optimizer with a non-singleton positive support at this parameter.
* For some fixed $\epsilon>0$, every row and column of $\Gamma$ has at most $\exp((m(1-2t)-\epsilon)L)$ entries. This holds in particular if both $C,D$ obey that size bound.

The gap depends on $t$ and, for the last criterion, on $\epsilon$. The proof is sequential, with no numerical value for $\delta$. For $\Gamma=C\times D$ the optimum is exactly $F_C+F_D$ in log units, by applying Fourier Hölder to four rows and then testing with product inputs.

**A bound on a single difference.** Let $T\subseteq S$ attain the limit at $b_0$, that is, $\ell^2F_T(\beta(b_0))/L\to\Psi(b_0)$. Let $\Pi$ be its maximizing quadruple law there. Fix any nonempty $U\subseteq T\cap(C+D)$ and choose **any** one representation $x=c(x)+d(x)$ for each $x\in U$. If the section $\Gamma=\{(c(x),d(x)):x\in U\}$ satisfies any of the three criteria above, then uniformly for $z\in\mathbb Z$,
$$
 \Pi\left(X_i\in U\ (1\le i\le4),\
       c(X_1)+c(X_2)-c(X_3)-c(X_4)=z\right)
 \le\exp\left(-(\delta-o(1))L/\ell^2\right). \tag{4}
$$
If the four slots all lie in $U$ with probability at least $\exp(-o(L/\ell^2))$, this forces at least $\exp((\delta-o(1))L/\ell^2)$ distinct values in
$$
 (C+C-C-C)\cap(D+D-D-D).
$$
A large one-slot probability alone would not justify conditioning all four slots this way. For a one-slot event one may instead reoptimize on $U$ as in §5.

## 2. Radius of the actual support

Fix $v\in(0,1)$ and a compact interval $[x_0,x_1]\subset(0,\infty)$. Let $B$ be the positive support of any optimizer at $\beta(b(v))$ on a set translating into $A$. At any prime $p\in[x_0 L,x_1 L]$ call $B$ active if it is nonconstant modulo $p$. Uniformly at such active primes,
$$
 |B\bmod p^2|\ \ge\ (v^2/2-o(1))L^2. \tag{5}
$$
Indeed, the law $\sigma$ modulo $p^2$ has vanishing maximum first-residue mass by [the exact quotient dichotomy](optimizer-small-primes.md). It satisfies the tilted energy lower bound by the four-indicator inequality. As in [nested supports, §3](nested-prime-laws.md), with $u=\log p$ its sorted Gaussian scale satisfies
$$
 \log s\ge c_*/\beta(b(v))-\tfrac12\log(\pi e)-o(1)
      =2\ell+2\log v-\tfrac12\log\log\ell-\log4-o(1).
$$
This part of the proof there uses only the one-prime law and $\log p=\ell+O(1)$. In detail, the projected quadruple entropy lies between $(3-\beta)H(\sigma)$ and $3H(\sigma)+\log(\kappa+o(1/u))$. The entropy upper bound for the vertex is $\log s+\tfrac12\log(\pi e)+o(1)$. The diffuse restriction of [the local comparison, (4)](sharp-slicing-constant.md) has real energy deficit $O((\log\log u)/u)$ and is supported, after sorting and rescaling, in the interval of radius $|B\bmod p^2|/(2s)$. Apply [the radius bound, (1)](sharp-slicing-radius.md) to this interval. Its radius is at least $(1-o(1))\sqrt{\log u}$. Multiplication gives (5). Sequential uniformity follows by choosing a violating prime and law along any putative counterexample.

For $k$ fixed, if $r_p$ summands are active, then by [the truncated sumset estimate, (4)](sharp-slicing.md) with truncation one, each additional summand of size $h$ modulo $p^2$ increases the projected sumset size by at least $h-1-p$ until saturation. Saturation is excluded by half occupancy, which holds also for partial sums by fixing the other coordinates. Thus
$$
 r_p t^2\le(p/L)^2+o(1).
$$
For two active summands at different parameters $v,w$, the corresponding necessary inequality is $v^2+w^2\le(p/L)^2+o(1)$.

## 3. Counting inactive factors

For fixed $k$ let $d_i$ be the positive difference gcd of $C_i$. Each is at most $N$. An inactive factor at $p$ contributes at least $\log p$ to $\log d_i$. For $x=p/L$ the number of inactive factors is at least $(k-\lfloor(x/t)^2\rfloor)_+$ away from the finitely many transition points. For a rigorous integral, omit fixed small neighborhoods of zero and of $t\sqrt j$ for $1\le j\le k$, apply (5) with uniform slack on the remaining intervals and use the prime number theorem for the log weights. Shrink the omitted neighborhoods after taking the lower limit. This gives
$$
 k\ge\liminf\frac1L\sum_i\log d_i\ge
 \int_0^{t\sqrt k}(k-\lfloor(x/t)^2\rfloor)_+\,dx
 =t\sum_{j=1}^k\sqrt j .
$$
This proves (1) for fixed $k$. Since $\sum_{j\le k}\sqrt j\ge 2k^{3/2}/3$, an unbounded $k$ is excluded by taking a fixed sufficiently large subfamily and translating by the remaining summands. Hence the same assertion holds with varying $k$.

For a translate in $S$, each $C_i$ translates into $S$ and remains an optimizing support on its own translate. For $p\in(L/\ell,L]$ inactivity then contributes **twice** the log weight outside $o(n)$ exceptions by [the common vertex test, §4](common-vertex-slicing.md). Consequently
$$
 \frac1L\sum_i\log d_i\ge 2\sum_{j=1}^k\min(t\sqrt j,1)-o(1).
$$
If $t\sqrt k\ge1$, the sum of the minima is at least $\sum_{j=1}^k\sqrt{j/k}\ge2k/3$, impossible. Thus all terms are untruncated. Reindex each summand by its own gcd and use
$$
 \log |C_i|\le m(L-\log d_i)+o(L). \tag{6}
$$
For clarity, if the reindexed length has log $o(L)$ the trivial bound suffices. Along a subsequence of positive limiting log length divided by $L$, omit at most $O(L)$ prime divisors of $d_i$ in the polynomial-sized band of [the three-prime bound](upper-eight-eleven.md). The other primes still see half occupancy by invertibility. This proves (6) by subsequences and finishes (2).

## 4. Integrating the entropy on the graph

Set $G(b)=\ell^2 F_\Gamma(\beta(b))/L$. For fixed $b\ge0$ put $v=e^{-b/a}$, take an optimizer on $\Gamma$ with law $\nu_v$ and positive support $P_v$, and write
$$
 C_v=\operatorname{pr}_1 P_v,\quad D_v=\operatorname{pr}_2 P_v,\quad
 W_v=\{c+d:(c,d)\in P_v\}.
$$
The three maps to the two coordinates and the sum are additive on graph equations. Their image laws need not themselves be optimizers in the integers. Nevertheless all have the four-indicator bound and equal marginals by Fourier Hölder and variation **on the graph**. Thus [the prime quotient dichotomy](optimizer-small-primes.md), the threshold test and (5) apply to each map. To use the common vertex test translate each coordinate into $S$ by one fixed element of the other factor. At all but $o(n)$ primes of $(L/\ell,L]$ the projected law assigns weight $1-o(1)$ to the lists of [the common vertex proof, §4](common-vertex-slicing.md) by averaging over its vertices. If its first digit is constant there, the second is an additive coordinate modulo $p$ and so is constant as well by the same prime-field argument. No maximality of the image law is used.

In particular each of $C_v,D_v,W_v$ has the forced prime squares up to $(v-\eta)L$ for every fixed $0<\eta<v$, outside $o(n)$ exceptions in the list. When $v>1/2$ both coordinates are constant and $P_v$ is a singleton. Otherwise reindexing $W_v$ as in (6) gives
$$
 H(\nu_v)\le\log|P_v|\le\log|W_v|+\log R_\Gamma
 \le m(1-2v)_+ L+o(L). \tag{7}
$$
This holds also in the singleton case. Using a section gives $R_\Gamma=1$ even for sumsets with large multiplicities.

We have $G(0)=0$ eventually. Its subgradients supplied by optimizers are $H(\nu_v)/L$, by [the optimizer variation](sharp-slicing-inverse.md), unchanged in $\mathbb Z^2$. The derivatives are bounded by two and exist almost everywhere simultaneously along a countable sequence. Integrating (7) by the upper-limit form of Fatou gives
$$
 \limsup (G(b_2)-G(b_1))\le\Psi(b_2)-\Psi(b_1)
 \quad(0\le b_1\le b_2).
$$
Suppose the gap in (3) fails. Passing to a sequence with $G(b_0)\to\Psi(b_0)$ gives $G(b)\to\Psi(b)$ at every fixed $0\le b\le b_0$. Taking left secants of $G$ at $b=b(v)$ and then shrinking their length gives the reverse bound in (7) up to $o(L)$ whenever $t\le v<1/2$. In particular
$$
 \log|W_v|=\log |P_v|+o(L)=m(1-2v)L+o(L). \tag{8}
$$
At $v=t$ choose a support with both projections nonconstant under the first criterion. The last criterion also forces this by (8). We handle a possible constant projection under the second criterion below.

For each fixed $v$ in this range, $W_v$ is nonconstant modulo all but $o(n)$ primes in $(vL,L]$. Indeed it has log difference gcd $2vL+o(L)$ by (8), the forced squares and (6). The squares below $(v-\eta)L$ already use $(2v-2\eta-o(1))L$ of that log gcd. Let $\eta\downarrow0$. At any of the remaining primes at least one of $C_v,D_v$ is active.

Choose
$$
 1/2<y<\sqrt{1/4+t^2}<1.
$$
For each fixed $v\in[t,1/2)$ and $p/L$ in the interval $(v,\sqrt{v^2+t^2})$ with fixed slack at the upper end, at least one of $C_t,D_t$ is inactive outside $o(n)$ exceptions. Indeed if $C_v$ is active then $D_t$ cannot be active by §2 applied to $C_v+D_t\subseteq S$. If $D_v$ is active then $C_t$ cannot be active. This argument requires **no nesting of the factor optimizers**. Finitely many such intervals cover $(t,y]$. For example choose $v_*\in(t,1/2)$ with $\sqrt{v_*^2+t^2}>y$ and a mesh from $t$ to $v_*$ finer than half the positive minimum of $\sqrt{v^2+t^2}-v$ on that segment. The upper ends can be shortened slightly while maintaining the cover.

Suppose first that both projections of $P_t$ are nonconstant. Apply the common vertex test separately to $C_t$ and $D_t$ in their translates. Almost every inactive prime here contributes its square to the corresponding gcd. Both also have the forced squares below $tL$ up to $o(n)$ exceptions, by first using $t-\eta$ and then shrinking $\eta$. Therefore
$$
 \log d_{C_t}+\log d_{D_t}\ge (4t+2(y-t)-o(1))L .
$$
By (6) the sum of their log sizes is at most $m(2-2t-2y+o(1))L$, strictly below (8) since $|P_t|\le|C_t||D_t|$.

If instead $C_t$ is a singleton, the row of $\Gamma$ containing $P_t$ has a second-coordinate set $D'\subseteq D$ attaining the limit at $b_0$. Indeed its translated graph has exactly the same optimal value as $\Gamma$. Reoptimize on $D'$ for each of the finitely many $v$ above. The same argument (7)–(8) on this row gives activity in its second coordinate for almost all primes above $vL$ up to $L$. By the second criterion there is a non-singleton positive optimizing support in $C$ at $t$. It must be inactive on $(tL,yL]$ outside $o(n)$ exceptions by the mixed capacity bound, and has the forced squares below $tL$. Its log gcd is therefore at least $(2y-o(1))L>L$, impossible. The other constant projection is symmetric. This proves the gap. If arbitrarily small positive limiting gaps were possible for fixed parameters, diagonal selection with the representation and common-vertex errors tending to zero would give the same contradiction.

## 5. The law of a prescribed four-term difference

Let $f$ be the maximizing input on $T$ of norm one at $\beta=\beta(b_0)$. Lift $f1_U$ to a function $g$ on $C\times D$ by putting its value at the chosen representative and zero elsewhere. Its $\ell^r$ norm is at most one, $r=4/(3-\beta)$. For any $z$, the numerator of (4) before division by $\exp(F_T)$ is the four-linear count on $\mathbb Z^2$ with inputs $g$ and sum difference $(z,-z)$. It is at most
$$
 \mathcal E_{\mathbb Z^2}(g)\le\exp(F_\Gamma). \tag{9}
$$
For the first inequality take absolute values in the Fourier integral of $|\widehat g|^4$ times the translating character. The second inequality uses the support on the section and its norm bound. Now (3) proves (4). The same estimate allows different sections and subsets at the four slots by mixed Fourier Hölder if each satisfies a gap criterion, with the corresponding signed sum of the four selected $C$ coordinates.

Consequences under the [nested hypothesis](nested-prime-laws.md) include the following.

* A positive support $B$ at $t$ attaining the limit there has no nontrivial Cartesian Freiman decomposition. Indeed if addition gives an isomorphism $C\times D\to B$ preserving and reflecting additive quadruples, then $R_\Gamma=1$ for the full product and the full-support optimizer on $B$ lifts to an optimizer on that product with both projections nonconstant. This contradicts (3). An abstract Cartesian Freiman isomorphism into the integers has the same form up to translation, by applying it to rectangles and fixing a base point.
* If $C+D\subseteq B$ carries $\mu$-mass $\exp(-o(L/\ell^2))$ or more, $R=R_{C\times D}=N^{o(1)}$ and $\min(|C|,|D|)\ge N^\epsilon$, (8) is not needed to check the last criterion. Indeed $|C||D|\le R|B|$ and $\log|B|=m(1-2t)L+o(L)$. Reoptimize on $C+D$, which attains the limit by [the one-slot restriction, §2](nested-prime-laws.md). For that optimizer (4) gives an exponential upper bound on the largest atom of the selected difference, hence the stated lower bound on the number of common four-term differences. The estimate (4) for the original optimizer also holds on the event that all four slots lie there, without a lower bound assumed for the probability of that event.

For arbitrary multiplicities the row and column criterion on a chosen section still suffices for (4). These conclusions use containment of the full mixed sumset in $S$. They do not address every possible hidden coordinate.

## 6. Common integer translates of an optimizer event

The collaboration thread also suggested the following consequence without any assumption on representations. Let $B$ be the positive support at $t$ of an optimizer on a set attaining the limit there, as in [nested supports, (2)](nested-prime-laws.md). Suppose $\varnothing\ne E\subseteq B$ itself attains the limit at $b(t)$, for example whenever its optimizing vertex probability in $B$ is at least $\exp(-o(L/\ell^2))$. Put
$$
 D=\{h\in\mathbb Z:E+h\subseteq B\}.
$$
For **every fixed** $b'\ge0$ and all sufficiently large $N$,
$$
 F_D(\beta(b'))=0,\qquad
 \mathcal E_{\mathbb Z}(1_D)\le |D|^{3-\beta(b')}. \tag{10}
$$
In fact all optimizers on $D$ are point masses.

For a contradiction take a non-singleton optimizing support $D'$ at $b'$. We may increase $b'$ if necessary to arrange $w=e^{-b'/a}\le t$. Indeed a nonpoint optimizer has strictly positive entropy subgradient, forcing a strictly positive log optimum at a larger parameter. Below $tL$ the common squared prime divisors of differences in $B$ already divide all differences in $D$ by fixing any element of $E$. For $v\in[t,1/2)$ the set $E$ attains the limit at $b(v)$ by [the transfer argument, §2](nested-prime-laws.md). Its new optimizer is active at all but $o(n)$ primes in $(vL,L]$ and has the lower bound (5) there. Thus $D'$ is inactive whenever $v<p/L<\sqrt{v^2+w^2}$ with fixed upper slack, up to $o(n)$ exceptions, by the mixed capacity bound for $E+D'\subseteq B$. Use the finite mesh in §4 with $w^2$ replacing the second $t^2$, covering $(t,y]$ for $1/2<y<\sqrt{1/4+w^2}$. Translating $D'$ into $S$ turns inactivity into square divisibility at almost every such prime. The log gcd of $D'$ is at least $(2y-o(1))L>L$, impossible. This proves the assertion and the uniform input gives (10).

In particular the longest nonconstant arithmetic progression in $D$ has length $o(L^2)$. Otherwise take a progression of length at least $\eta L^2$ along a subsequence and a fixed $0<w<1$ with $w^2/2<\eta$. The [interval test, §3](sharp-slicing-gaussian-tail.md) with $p\sim wL$ fits in this progression by affine embedding. It counts integer quadruples since the original interval sums do not wrap. Choose a fixed $b'>-a\log w$. With $u=\log p$ the log test value is
$$
 -c_*+\beta(b')(2u+K-P(u))+O(u^{-3/2})
 =\beta(b')\big(2\log w+2b'/a+o(1)\big)>0,
$$
contradicting (10). This is a restriction on simultaneous shifts of an event. No polylogarithmic size bound for $D$ or for $A$ follows here.
