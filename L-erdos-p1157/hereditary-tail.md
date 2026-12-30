# An obstruction on every large subset of a row cluster

[PROOF, local draft] This refines [negative-energy.md](negative-energy.md). It retains the actual incidence matrix, drops the unknown fine partition from the spectral test, and gives a simultaneous constraint for every large subcluster. In particular a negative mode supported away from the incidence pattern does not suffice.

## 1. Data

Use a partial Latin square $\mathcal E$ of equal part sizes $n$, incidence matrix $F$ of occupied row-column pairs, matching matrices $M_s$, operator $AZ=n^{-1}\sum_s M_s Z^t M_s$, and $B(Y,Z)=n\langle Y,A Z\rangle$ as in the earlier note. Let $F_{\le d}$ be the projection of $F$ onto the first $d$ right singular vectors and $R_d=F-F_{\le d}$. Choose any ordered orthonormal singular bases once, using nested truncations in ties. For each fixed $d$ form the **symmetric row matrix**
$$
K_d(a,b)=\frac1n\sum_{(a,j,s),(b,c,s)\in\mathcal E} R_d(a,c)R_d(b,j).
$$
All entries are bounded by one, since a row of $R_d$ has Euclidean norm at most $\sqrt n$ and the matching of $j$ with $c$ is injective for given $a,b$. Also
$$
B(1_Y R_d,1_Y R_d)=n\sum_{a,b\in Y}K_d(a,b)
$$
where $1_Y$ means a row mask. We have $\|R_d\|_{\rm op}\le n/\sqrt{d+1}$ and $\|1_Y R_d\|_{\rm cut}\le n^2/\sqrt{d+1}$.

## 2. Hereditary negativity

**Theorem.** Suppose $\sum F\ge\kappa n^2$, $0<\kappa\le1$, and $B(F,F)=o(n^3)$ along a sequence. Put $u=\kappa^2/2$ and $\gamma=u^2/8$. Given **any** integer $d_0$ and **any** $0<\eta\le1$, there are constants $D$ and $\alpha>0$ depending only on $\kappa,d_0,\eta$ so that eventually one can find $d_0\le d\le D$ and a set $X$ of at least $\alpha n$ rows with
$$
\forall Y\subseteq X,\ |Y|\ge\eta |X|:\qquad
\frac1{|Y|^2}\sum_{a,b\in Y} K_d(a,b)\le -\gamma . \tag{1}
$$
In a dense (7,4)-free sequence this conclusion holds for **all six choices of ordered parts**, with their own $X,d$. The bound on the negative average is independent of the requested cutoff and relative subcluster size.

**Proof.** Set $\varepsilon=u^2/1000$. Start with an integer $h\ge\max(d_0,16/\kappa^4)$. Regard rows as vectors in Euclidean norm divided by $\sqrt n$ (write $|\cdot|_*$ for this norm and $(\cdot,\cdot)_*$ for its inner product). The rows $v_a$ of $F_{\le h}$ lie in the unit ball of a space of dimension at most $h$. A partition into at most $m(h)=\lceil(1+2/\varepsilon)^h\rceil$ sets of diameter at most $2\varepsilon$ exists by a maximal packing. Write $\alpha_h=\kappa^2/(8m(h))$. Choose the next integer $d>h$ so large that
$$
\frac{1}{\alpha_h\sqrt{d+1}}\le\varepsilon,\qquad
\frac{2}{\sqrt{d+1}}\le (u^2/32)(\eta\alpha_h)^2 .
$$
Use this rule repeatedly, making $d$ the next $h$. By orthogonality and $\|F\|_2^2\le n^2$ (Frobenius norm), within $\lfloor 8/(\kappa^2\varepsilon^2)\rfloor+1$ iterations some consecutive pair satisfies
$$
\|F_{\le d}-F_{\le h}\|_2^2\le (\kappa^2\varepsilon^2/8)n^2.
$$
This bounds $D$ and bounds $\alpha_h$ below by a positive constant. We only need $n$ sufficiently large compared with these fixed thresholds.

At least $\kappa^2 n/4$ rows satisfy $|v_a|_*^2\ge u$. Indeed the sum of the leading squared singular values is at least $\kappa^2 n^2$ by testing with constants, and no row has squared normalized norm above one. At most $\kappa^2 n/8$ rows have band $w_a=(F_{\le d}-F_{\le h})(a,\cdot)$ with $|w_a|_*>\varepsilon$. Keep the high-energy, small-band rows of a largest cluster. This is $X$, of size at least $\alpha_h n$.

Let $p$ be the average of the **original** rows of $F$ over $X$. It has entries in $[0,1]$. The average of the tails $R_d$ over $X$ has normalized norm at most $1/\sqrt{\alpha_h(d+1)}\le\varepsilon$ by the operator bound. Thus $|p-v_a|_*\le4\varepsilon$ for every $a\in X$, and
$$
(F(a,\cdot),p)_*\ge |v_a|_*^2-4\varepsilon\ge u/2,\qquad
|F(a,\cdot)-p-R_d(a,\cdot)|_*\le5\varepsilon.
$$
The first equality used in the estimate is $(F(a,\cdot),v_a)_*=|v_a|_*^2$ by orthogonal projection.

Now take any eligible $Y$ and put $r=|Y|$, $P=1_Y\otimes p$, $Z=1_Y R_d$. The square identity of the earlier note gives $B(P,P)\ge (u^2/4)r^2 n$ by the preceding rowwise estimate. The mixed error $2|B(P,Z)|\le 2n^3/\sqrt{d+1}\le(u^2/32)r^2 n$ by the cut estimate there, valid also for real unbounded $Z$. On support $Y$ the bilinear norm of $B$ is at most $r$ in Frobenius norm, by symmetry and at most $r$ partners per cell. Replacing $1_Y F$ by $P+Z$ thus costs at most $15\varepsilon r^2 n$ since the three matrices $1_Y F,P,Z$ have norm at most $\sqrt{rn}$ each. Finally
$0\le B(1_YF,1_YF)\le B(F,F)\le(u^2/32)r^2 n$
eventually, uniformly over these subsets by $r\ge\eta\alpha_h n$. Subtracting the main term gives (1).

## 3. A basis-free spectral consequence on the original cell space

Fix the sequence as in §2. There is a subsequence, a constant $\xi>0$, thresholds $d_n\to\infty$ and row sets $X_n$ with
$$
-\langle 1_{X_n}R_{d_n}, A(1_{X_n}R_{d_n})\rangle\ge \xi n^2 .
\tag{2}
$$
**Important quantifier.** One cannot derive (2) just by letting $d_0$ increase in (1), since $\alpha$ may vanish. Instead argue by contradiction. If (2) fails, the limsup over $n$ of the supremum of the normalized negative part over all $X$ and $d\ge D_0$ tends to zero as $D_0\to\infty$. In the proof above choose $\eta=1$, and at **each** step additionally choose the next $d$ large enough to make this limsup at most $(\gamma/4)\alpha_h^2$ for all cutoffs at least $d$. This is allowed because $\alpha_h$ has already been fixed. Only finitely many steps occur. For all sufficiently large $n$ these upper bounds with $\gamma/2$ in place of $\gamma/4$ hold simultaneously, contradicting (1) on the selected cluster. Thus (2) follows.

For $\lambda>0$ write $E_\lambda$ for the negative spectral space of $A$ at eigenvalues $\le-\lambda$. On the subsequence in (2), take $\lambda=\xi/2$. The orthogonal projection of $1_{X_n}R_{d_n}$ to $E_\lambda$ has norm at least $\sqrt{\xi/2}\,n$ by contraction. In particular there are real unit Frobenius matrices $V_n\in E_\lambda$ such that
$$
\frac1n\sum_a \left|\sum_c R_{d_n}(a,c)V_n(a,c)\right|\ge\sqrt{\xi/2}. \tag{3}
$$
This uses the **same row index** in both matrices. A sufficient condition for supersaturation is therefore that for every fixed $\lambda>0$ the supremum of the left side over unit $V\in E_\lambda$ and $d\ge d_0$ tends to zero as $d_0\to\infty$ after limsup in $n$. An empty spectral space contributes zero.

For example this holds if every unit vector of $E_\lambda$ admits a Frobenius approximation within any fixed $\delta>0$ by rank $\le k(\lambda,\delta)$ uniformly in $n$. Indeed the sum of absolute values can be expressed by multiplying rows by signs. For the approximant use $\|R_d\|_{\rm op}/n\le1/\sqrt{d+1}$ and nuclear norm at most $(1+\delta)\sqrt k$, and for the error use Cauchy–Schwarz. This test also passes whenever $F$ has a uniform low-rank approximation in normalized Frobenius norm, regardless of the negative eigenspaces. It eliminates the example in §4 of the earlier note where $F$ has rank three.

## 4. Remaining issue

A counterexample has to sustain (1), and it also has to exhibit the high-rank alignment (3) on a subsequence. Neither statement identifies a group or rules out such alignment in general. The large-cluster constants in (1) can depend on $\eta$. Neither the existence of an isolated negative eigenvector nor the sign of a single global average resolves this issue.

## 5. Stronger subsequence version: a negative rectangle on every macroscopic scale

[PROOF] The finite-threshold result (1) can be complemented by a subsequence conclusion with a **fixed positive fraction** of rows and a diverging cutoff, simultaneously for rectangles. Pass to a subsequence where all normalized squared singular values of $F$ converge coordinatewise, with limits $b_j$ summing to at most one. Choose a slowly growing $d_n\to\infty$ so that
$$
\sum_{j\le d_n}|\sigma_j(F)^2/n^2-b_j|=o(1).
$$
This diagonal choice can be made for all six orientations at once. For fixed small $\epsilon=u^2/10000$ choose a fixed $h$ with $\sum_{j>h} b_j<\kappa^2\epsilon^2/16$. The band from $h$ to $d_n$ then satisfies the bound in §2 with $\epsilon$ in place of $\varepsilon$. Running its clustering argument gives $X$ of size at least a fixed fraction and $p$ with the same rowwise conclusions. Here the norm of the average tail over $X$ tends to zero without any relation between $h$ and the covering number, since $d_n\to\infty$.

On $X$ put $H(a,s)=p(j)$ if $(a,j,s)\in\mathcal E$ and zero otherwise. Each row has mean at least $u/2$. Apply the same subsequence selection to the singular values of this rectangular matrix, normalized by $n$, padding with zero rows if desired. Choose a fixed number of leading vectors so that the intervening band to a slowly diverging cutoff has Frobenius norm at most $\zeta\sqrt{|X| n}/2$, where $\zeta=u/100$. This is possible since $|X|/n$ stays bounded below. Discard rows whose normalized band norm exceeds $\zeta$, losing at most a quarter of $X$. Cluster the remaining projected rows into finitely many sets of diameter at most $2\zeta$ as before and take a largest cluster $X'$. It still has size at least $\alpha' n$ for a fixed $\alpha'>0$.

For any $Y,Z\subset X'$ of sizes at least $\delta n$ for fixed $\delta>0$, denote by $H_Y,H_Z$ the mean rows of $H$ on these sets. Their distance in normalized norm is at most $4\zeta+o_\delta(1)$: the two high-frequency means vanish by the operator bound at the growing cutoff. Both mean rows have norms at least $u/2$. Thus
$$
(H_Y,H_Z)_*\ge u^2/4-(4\zeta+o_\delta(1))^2/2 \ \ge u^2/5
$$
eventually. This controls the mixed main term $B(1_Y\otimes p,1_Z\otimes p)=n|Y||Z|(H_Y,H_Z)_*$. Each mixed tail term is $o(n^3)$ uniformly by the same cut bound as before. In the replacement error use the rectangular bilinear norm bound $\sqrt{|Y||Z|}$ for $B$ between the row supports, by the two maximum row and column sums. The error is at most $15\epsilon n|Y||Z|$. The original mixed count is nonnegative and at most $B(F,F)$. Consequently, for every fixed $\delta>0$ eventually
$$
\sup_{\substack{Y,Z\subset X'\\ |Y|,|Z|\ge\delta n}}
\frac{1}{|Y||Z|}\sum_{a\in Y,b\in Z} K_{d_n}(a,b)\le -u^2/8.
$$
The same $X'_n,d_n$ work for every fixed $\delta$, with a threshold in $n$ depending on $\delta$. Empty families are ignored. This is stronger than (2), and also gives another proof of it. The conclusion persists under further subsequences, so the second clustering step can be iterated over all six orientations. It is an upper bound on rectangle averages, not an entrywise statement.
