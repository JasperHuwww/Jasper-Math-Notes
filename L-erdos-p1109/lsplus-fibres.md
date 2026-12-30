# LS₊ on squarefree-sum graphs via simultaneous restrictions

Local proof draft, 2026-12-27. No external review, Lean check or submission. All logs are natural.
This uses the edge relaxation and round convention of [Theorem LS](lsplus-rounds.md), and the signed local matrices of [Theorem Θ](thetaLB-writeup.md). No hypothesis on zeta or L-functions is needed.

## Results

* **I.** For fixed $1\le s<2$ and $0\le r\le(\log N)^s$,
  $$\operatorname{LS}_+^r(G_N)\ \ge\ N^{(2-s)/3-o(1)}.$$
  For a stronger result see [Theorem II](lsplus-transfer.md). Here the exponent is at least $1/3-o(1)$ through $\lfloor\log N\rfloor$ rounds. The earlier theorem has a better exponent at very small depths.
* **R.** In the [independent hash model](thmRtheta-model.md#0-model-and-statement), with probability tending to one, simultaneously for $0\le r\le\log N$,
  $$\operatorname{LS}_+^r(G_{\rm RM})\ \ge\ N^{1/2-o(1)}.$$
  For the full cutoff $Y=\sqrt{2N}$ the random-model independence number is at most $O((\log N\log\log N)^2)$ with high probability by [R(i)](thmR-randommodel.md). The LS₊ bound does not use this fact.

Both conclusions are lower bounds on maximization relaxations. Neither implies a bound of this size on the independence number. The same lower bounds hold on dropping the PSD constraint in LS₊.

## 1. A finite lifting lemma

Let $P$ be a finite set of odd primes, with labels $h_p(i)\ne0$ in $\mathbb Z/p^2$ on vertices $i\in V$. Join distinct vertices when some labels are opposite. For squarefree products of primes in $P$, including 1, use
$$
i\equiv_q j\ \Longleftrightarrow\ h_p(i)=h_p(j)\quad(p\mid q).
$$
A $q$-fibre is an equivalence class. Use all such products $q\le H$ in the state space $\mathcal Q$, where $H\ge 1$. For a vertex set $U$ in one $q$-fibre form
$$
M_p(i,j)=[h_p(i)=h_p(j)]-[h_p(i)=-h_p(j)],\qquad
Y_t=\mathop{\bigodot}_{p\mid t} M_p\quad ((t,q)=1).
$$
Here $t$ ranges over **all** squarefree products from $P$ coprime to $q$, even when $qt>H$. The product is entrywise and $Y_1=J$. Each $M_p$ is a Gram matrix of signed basis vectors, one coordinate per antipodal pair. Tensoring these vectors gives $Y_t\succeq0$.

For $t>1$, zero the diagonal at $i$ if all its off-diagonal entries in $Y_t$ vanish on $U$. This deletes an isolated identity block and preserves PSD. Keep $J$ intact, even on a singleton. The sum $X$ of the resulting matrices satisfies
$$
X\succeq J,\qquad
X_{ij}=[ij\notin E]\sum_{q\mid k,\ i\equiv_k j}1\qquad(i\ne j). \tag{1}
$$
In (1) $k$ is squarefree supported on $P$ with **no** upper cutoff. Indeed the off-diagonal product is $\prod_{p\nmid q}(1+M_p(i,j))$ over $p\in P$. No prime dividing $q$ can see an opposite pair. Define $A_q(i)$ as 1 plus the number of active $t>1$ for $i$ on the entire $q$-fibre in $V$. Activity requires a different vertex witnessing all signed equalities for that $t$ simultaneously. Restriction to any subset only decreases this count.

Allow a fixed retained set $V_0\subseteq V$. Suppose for every $q\in\mathcal Q$ and $i\in V_0$ that
$$
A_q(i)\le B_q,\quad B_q\ge 2,\qquad
\sum_{\substack{j\in V_0\setminus\{i\}\\i\equiv_q j}}
  \ \sum_{\substack{q\mid k,\ k>H\\ i\equiv_k j}}1\ \le T_q. \tag{2}
$$
One can calculate $A_q$ on $V_0$ instead. Counts in the second bound may include edges.
Define
$$
D_0(q)=B_q,\qquad D_m(q)=1+T_q+\sum_{\substack{k\in\mathcal Q\\q\mid k}}D_{m-1}(k).
\tag{3}
$$

**Claim.** For every $m\ge0$, $q\in\mathcal Q$, and $U\subset V_0$ contained in a $q$-fibre (equality with the whole fibre allowed), the constant vector $1/D_m(q)$ belongs to $K_m(G[U])=N_+^m(\mathrm{FRAC}(G[U]))$. In particular the value on $G$ is at least $|V_0|/D_m(1)$.

**Proof.** Recall that $\mathrm{FRAC}$ consists of $0\le x_i\le1$, $x_i+x_j\le1$ on edges. Each lift requires a PSD matrix with row zero and diagonal both $(1,x)$, whose columns $i$ and column differences $0-i$ lie in the cone over the preceding relaxation. We use convexity, downward closure, zero padding, and adjoining a fixed 1 at a vertex when the support avoids its closed neighbourhood. For completeness, these operations follow by induction. At level zero check the edge constraints. At the next level zeroing and padding use zero rows and columns, and adjoining a fixed 1 duplicates row and column zero after padding its neighbours with zeros. For old columns use the corresponding operation at the preceding level on their normalized vectors. The new zero or duplicated column and its complement are zero or the full vector, feasible at the preceding level by nesting and induction. Nesting follows by adding the two cone columns for any index. Convexity follows from the lift, so coordinate zeroing implies downward closure. The empty graph on no vertices is treated directly. This also proves feasibility of singletons at every level.

The base follows from $B_q\ge2$. For the step put $D=D_m(q)$ and pad the diagonal of $X$ on $U$ to $D$, obtaining $Z$. This is allowed by $D\ge D_0(q)$ and (2). Take $x=\mathbf1/D$ and lower-right block $Z/D^2$. The Schur complement is $(Z-J)/D^2\succeq0$. The diagonal is $x$, and $0\le Z_{ij}\le D$ by entrywise nonnegativity and the two-by-two minors.

For column $i$, the normalized vector has coordinate 1 at $i$, zero on neighbours, and $X_{ij}/D$ elsewhere. Write $U'=U\setminus N[i]$. For every $q\mid k$ in $\mathcal Q$, take the inductive point of level $m-1$ on $U'\cap\{j:i\equiv_k j\}$, pad by zeros on $U'$, and assign coefficient $D_{m-1}(k)/D$. Each missing term $k>H$ of (1) for $j\in U'$ gets a singleton $e_j$ with coefficient $1/D$. The total is at most $(D-1)/D$. Fill the remainder with zero. This realizes the desired vector on $U'$ exactly, including overlaps. Adjoin the fixed 1.

The normalized complementary column has entries $(D-Z_{ij})/(D(D-1))\in[0,1/(D-1)]$. The $k=q$ term and the extra 1 in (3) ensure $D-1\ge D_{m-1}(q)$. Downward closure finishes the induction. Zero padding gives the objective on $G$. $\square$

## 2. Iterating without a factor for the worst entry

Let $F$ act on vectors indexed by $\mathcal Q$ by $(Fb)(q)=\sum_{q\mid k} b(k)$. Then
$$
D_r=F^r B+\sum_{h=0}^{r-1} F^h(1+T),\qquad
(F^h b)(q)=\sum_{q\mid k} h^{\omega(k/q)} b(k) \tag{4}
$$
with $0^0=1$. Each prime of $k/q$ chooses its first appearance in a chain of $h$ steps, and every intermediate product divides $k\le H$. There is no ordering factor within a step. Thus for fixed $s\ge1$, $r\le(\log N)^s$, $H\le N^{O(1)}$, if
$$
B_q+1+T_q\ \le\ N^{\gamma+o(1)}q^{-s}\quad\text{uniformly},
$$
then $D_r(1)\le N^{\gamma+o(1)}$. Indeed for fixed $\eta>0$ the sum of $\max(1,r)^{\omega(k)}k^{-s}$ over $\mathcal Q$ is at most
$$
H^\eta \prod_p (1+\max(1,r)p^{-s-\eta}).
$$
Choose $1/(s+\eta)<b<1/s$. The logarithm of the product is $O_b(\max(1,r)^b\sum_{n\ge2}n^{-b(s+\eta)})=o(\log N)$ by $\log(1+x)\ll_b x^b$. Let $\eta$ decrease after taking the limsup. The factor $r+1$ from the sum in (4) is subpower. The same argument works for $r\le(\log N)^{s+o(1)}$.

## 3. Integer proof of I

Take $W=\{1\le i\le N:i\equiv1\bmod4,\ i\text{ squarefree}\}$, $P$ all odd primes up to $\sqrt{2N}$ and $h_p(i)=i\bmod p^2$. The induced graph is the labelled graph because $i+j\equiv 2\bmod4$. The set $W$ has size $\gg N$ by removing at most $\sum_{p\in P}(N/(4p^2)+1)$ integers from a class of size $N/4+O(1)$. Now $i\equiv_q j$ means $q^2\mid i-j$. Put $H=N^{1/3}$.

**Large equalities.** Every $k>H$ in (2) forces $k^2\mid i-j\ne0$, giving
$$
T_q\le\sum_{e>H/q} 2N/(qe)^2\ \ll N/(qH).
\tag{5}
$$
This counts a pair repeatedly if it has several such divisors, as required. There is no $+1$ per modulus because the nonzero difference runs over multiples on either side of zero.

**Uniform pruning.** For $L\ge1$ let $A_q^{>L}(i)$ count the active $t>L$ in $A_q(i)$ on $W$. Every witness $j\ne i$ yields a factorization $t=ab$ with $(a,b)=1$, $(ab,q)=1$, and
$$
(qa)^2\mid i-j,\qquad b^2\mid i+j.
$$
This uses the two separate signed congruences, which are exclusive for each prime. Merely requiring $p^2\mid(i-j)(i+j)$ would allow spurious witnesses when $p\mid i,j$. The pair of integers $(i-j,i+j)$ determines $(i,j)$, so there are at most $4N^2/(q^2a^2b^2)$ ordered pairs for each factorization. It follows that
$$
\sum_{i\in W}A_q^{>L}(i)
 \le {4N^2\over q^2}\sum_{ab>L}(ab)^{-2}
 \ll {N^2\log(2L)\over q^2 L}. \tag{6}
$$
For the last inequality sum first over $b>L/a$ for $a\le L$, then use convergence for $a>L$.

Set $\gamma=(1+s)/3$, $L_q=N^\gamma(\log N)^2/q^s$ for $q\le H$. There are at most $L_q$ low terms including 1. Remove every vertex for which some $A_q^{>L_q}(i)>L_q$. By (6) the size of the **union** of exceptional sets is
$$
\ll \sum_{q\le H}{N^2\log N\over q^2 L_q^2}
\ll {N^{2-2\gamma}H^{2s-1}\over(\log N)^3}
=O\left({N\over(\log N)^3}\right). \tag{7}
$$
Thus the same $V_0$ works at every node of the recursion. Restricting to a smaller set never creates a new witness. Take $B_q=2L_q$. Since $s\ge1$ and $q\le H$, $N/(qH)\le N^\gamma/q^s$. Also $L_q\ge N^{1/3}$. Applying (4) and padding to $G_N$ proves I. $\square$

## 4. Independent hashes, proof of R

Fix any deterministic cutoff $Y\le\sqrt{2N}$ and use all odd primes $p\le Y$. Each $h_p(i)$ is independently uniform modulo $p^2$. Let $V$ consist of vertices with no zero labels. Its size is binomial with success probability $\prod_p(1-1/p^2)$ over this finite set, bounded below by an absolute positive constant. Thus $|V|\gg N$ with probability tending to one, by the variance bound. Conditional on $V$, all surviving labels are independent and uniform on the respective $p^2-1$ nonzero classes. The proof is uniform in the realized set $V$.

Take $H=\sqrt N$. For distinct vertices put
$$
R_{ij}=\prod_{p:h_p(j)=\pm h_p(i)}p.
$$
Conditional further on all labels of $i$, the other vertices remain independent. For coprime squarefree $q,t$ supported on $P$,
$$
\Pr\big(\{i\equiv_q j\}\cap\{t\mid R_{ij}\}\,\big|\,h(i),V\big)
 =\prod_{p\mid q}{1\over p^2-1}\prod_{p\mid t}{2\over p^2-1}
 \ll {2^{\omega(t)}\over q^2 t^2}. \tag{8}
$$
In particular, conditional on $V$, with probability $1-O(N^2\log(2N)/N^4)$ all $R_{ij}\le N^4$, by summing (8) for $q=1$, $t>N^4$ and using the divisor tail in (6). The bound is uniform before conditioning on an individual vertex as well.

Fix $i,q$ and write $L=H/q\ge1$. For each $j\ne i$ count the following two lists, setting **both counts to zero for that pair** if $R_{ij}>N^4$.
1. Products $t>L$ coprime to $q$ such that $i\equiv_q j$ and $t\mid R_{ij}$.
2. Products $e>L$ coprime to $q$ such that $i\equiv_{qe} j$.

Write $Z_j$ for the sum of the two truncated counts. The first list overcounts all active high terms and the second counts all missing equality terms, when no truncation occurs. Each list has distinct divisors of $R_{ij}$ and $0\le Z_j\le M=2\max_{n\le N^4}\tau(n)=N^{o(1)}$. For every fixed $\delta>0$, $\tau(n)\ll_\delta n^\delta$ follows from $a+1\le2^a\le p^{a\delta}$ for large primes and bounded $\sup_{a\ge0}(a+1)p^{-a\delta}$ for the finitely many others.

The $Z_j$ are independent conditional on $V,h(i)$, since truncation is pairwise. In particular we have **not conditioned on all pairs passing the cutoff**. By (8) and $2^{\omega(t)}\le\tau(t)$,
$$
\mu=\sum_{j\ne i}\mathbb E[Z_j\mid V,h(i)]
 \ll {N\log(2L)\over q^2L}=L\,O(\log(2L)).
$$
The chord bound $e^{z/M}\le1+(e-1)z/M$ for $0\le z\le M$ gives
$$
\Pr\left(\sum Z_j>(e-1)\mu+6M\log N\mid V,h(i)\right)\le N^{-6}.
$$
Integrate out $h(i)$ and take the union over at most $N\lfloor\sqrt N\rfloor$ choices of $i,q$. Intersect with the event of no truncation. For an absolute constant $C$ large enough we may take
$$B_q=T_q=C M(\log N)\sqrt N/q.$$
Indeed $A_q(i)$ includes at most $L$ low terms and the two lists bound the respective remainders. There is no deletion of surviving vertices. The lifting lemma and (4) with $s=1,\gamma=1/2$ prove R. $\square$

## 5. Arithmetic input sufficient for the half exponent

For integers (5) holds for every $H\le\sqrt N$. Taking $H=\sqrt N$ makes the omitted part empty. It is sufficient to have $|V_0|=N^{1-o(1)}$ and
$$
\max_{i\in V_0,\ q\le\sqrt N} q A_q(i)\le N^{1/2+o(1)}. \tag{8a}
$$
Here and below $q$ ranges over the squarefree states. The maximum is a sufficient condition specific to this proof. A weaker sufficient condition at $r=\lfloor\log N\rfloor$ is
$$
\sum_q r^{\omega(q)}\max_{i\in V_0} A_q(i)\le N^{1/2+o(1)}, \tag{8b}
$$
by (4), since $A_q(i)\ge1$. The mean over $i$ inside the maximum is easy from (6), but the maximum cannot simply be replaced by a mean. For $r$ very small the older proof in [Theorem LS](lsplus-rounds.md) still gives the half exponent.

**Audit notes.** (1) keeps $J$ at singleton fibres. The diagonal is padded only upwards. The two branches use different parts of (3). The empty intersection contributes the zero vector. Equality at $k=H$ stays in the recursion. Signed products $t$ in the PSD expansion are never cut off at $H$. The same vertex set is retained for all $q$, and the independence argument in §4 is applied only after conditioning on one vertex, before a union bound. The proof concerns LS₊ and does not construct consistent moments for a sum-of-squares relaxation.

