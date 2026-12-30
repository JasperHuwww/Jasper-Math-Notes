# A single-step overlap obstruction for arbitrary partial Latin squares

[PROOF mod DHJ, local draft, unrefereed] This strengthens [the return test](partial-actions.md). It needs only a single step with positive success probability. The input movement can be arbitrary and the auxiliary family can depend on the starting point. We also give a shorter independent proof that avoids smoothing on the sparse pair space. The external input is the density Hales–Jewett theorem for alphabet size four, in [D. H. J. Polymath, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2).

## 1. The conclusion in terms of actual transitions

Let $S,X,Y$ have size $n$. A partial Latin square has an occupied indicator $G(s,x)$ and output $P_s x\in Y$ for occupied $(s,x)\in S\times X$. Each $P_s$ is partially injective and for fixed $x$ all defined values are distinct. Count ordered boxes
$$
 (s,x),\ (s,x'),\ (t,x),\ (t,x')\quad\text{occupied},\qquad
 P_s x'=P_t x,\qquad s\ne t .
\tag{1}
$$
This forces $x\ne x'$ and uses four distinct triples on at most seven vertices. Use normalized Hamming distance $d$ on permutations.

For a fixed anchor $a\in X$, the transition from $a$ to $b\in X$ is the partial injection $P_s a\mapsto P_s b$ on common labels. Its overlap with a permutation $V$ of $Y$ is
$$
 C_{ab}(V)=\mathbb E_s G(s,a)G(s,b)1_{\{P_s b=V P_s a\}},
\tag{2}
$$
with undefined terms zero. The normalization is by all $n$ labels. Here and below a fixed anchor may vary with the order.

**Theorem.** Suppose some anchor admits permutations $V_b$ of $Y$ with
$$
 \mathbb E_b C_{ab}(V_b)\ge\kappa>0,\qquad
 \mathbb E_{b,b'} d(V_b V_{b'},V_{b'}V_b)=o(1).
\tag{3}
$$
Then there are $\Omega_\kappa(n^3)$ ordered boxes (1). The mean commutation error may instead be at most a sufficiently small fixed $\epsilon(\kappa)>0$. Equivalently, if (1) has $o(n^3)$ solutions, the overlap in (3) tends to zero **uniformly** over anchors and lists with vanishing defect.

The hypothesis needs neither agreement on most of the domain of a transition nor any extension common to the different anchors. Just one anchor suffices. Theorem (3) is also equivalent, up to changing density constants, to the following result on permutation extensions.

**Extension form.** Suppose $X=Y$ after a bijective identification. Each partial $P_s$ has a separate permutation extension $T_s$ of $X$ and
$$
 \mathbb E G\ge\kappa>0,\qquad
 \mathbb E_{s,t} d(T_s T_t,T_t T_s)=o(1).
\tag{4}
$$
Then there are $\Omega_\kappa(n^3)$ boxes (1), with the same option of a sufficiently small fixed defect depending on density. The extensions can repeat the same output arbitrarily often in the missing positions of a column. They need not form a Latin square.

To deduce (3) from the extension form, retain just the agreements in (2), and **transpose the input roles**. Give a retained $(s,b)$ the new coordinates $(b,P_s a)$ and keep its output $P_s b$. The map $s\mapsto P_s a$ is injective on the labels used. Hence this is a partial Latin square of density at least $\kappa$ with extensions $V_b$, and every ordered box pulls back to (1) by transposing the rectangle. Conversely under (4) apply (3) to the **transposed** table with fixed anchor label $o$ and permutations $V_s=T_s T_o^{-1}$. These relative permutations need not nearly commute for every $o$, but their mean commutation defect averaged over $o$ tends to zero by (4) and four adjacent swaps. Since the mean number of common incidences over $o$ is at least $\kappa^2 n^2$ by Jensen, choose a typical $o$ retaining at least $\kappa^2 n^2/2$ common incidences. This proves the equivalence. The proof of (4) below is independent of (3).

## 2. A dense array from separate extensions

We prove (4). Put $\alpha=\kappa/2$. Discard every $a$ with fewer than $\alpha n$ occupied labels, retaining density at least $\alpha$. Use $G$ from now on for the retained indicator, $G_s(x)=G(s,x)$, and $I(a)$ for the retained labels at $a$. Each active $a$ has $|I(a)|\ge\alpha n$.

Let $M$ be the walk on $X$ that idles with probability $1/2$ and otherwise applies a uniform $T_s$ or its inverse with equal probabilities. It acts by expectation on functions and has spectrum in $[0,1]$. For any $0\le f\le1$ and $g=M^k f$ with normalized vector norms,
$$
 \mathbb E_i\|g\circ T_i-g\|_2^2
 =4\langle g,(I-M)g\rangle\le 4/(2k+1).
\tag{5}
$$
Expand to get the equality and use $t^{2k}(1-t)\le 1/(2k+1)$ for $0\le t\le1$. For a product of $r$ independent uniform generators the expected norm error is at most $2r/\sqrt{2k+1}$ by telescoping isometries.

Take $m$ large enough for density Hales–Jewett on four letters at density $\alpha^2/4$. Then choose a fixed $k$ so large that
$$
 \alpha^{-(m+1)}\,2(m+1)/\sqrt{2k+1}\le\alpha^2/2.
$$
Draw independent uniform $a,c\in X$, discarding inactive $a$ with **no renormalization**. Given $a$, choose $i_0,\dots,i_m$ independently uniformly from $I(a)$. Take an independent lazy word $W$ of $k$ steps. Let $T[u]$ denote the product applying the directions $i_j$ with $j\in u\subseteq[m]$ in increasing order ($0\notin[m]$). Use the array
$$
 c_u=T[u]c,\qquad b_v=T_W T[v]T_{i_0}a,\qquad u,v\subseteq[m].
$$
If the label $s_u\in I(a)$ with $T_{s_u} a=c_u$ exists, it is unique. Mark $(u,v)$ if this label exists and $G(s_u,b_v)=1$.

Each array position has marked mass at least $\alpha^2/2$. To see this, integrate first in $c$ and $W$. The conditional mass for fixed active $a$ and directions is exactly
$$
 \mathbb E_s G_s(a)\,(M^k G_s)(T[v] T_{i_0} a).
$$
Indeed $c_u$ is uniform even given all the directions, and its values yielding the active labels are distinct. Replace the argument of $M^k G_s$ by $a$. To bound the integrated absolute error, dominate the direction laws by $\alpha^{-(m+1)}$ times independent uniform ones and drop the restriction to active $a$. Apply (5) with Cauchy–Schwarz. The cost is at most $\alpha^2/2$. The remaining integral is $\mathbb E_s\langle G_s,M^k G_s\rangle\ge\alpha^2$ by positivity, preservation of constants and Jensen. Inactive $a$ contributed zero.

Consequently with mass at least $\alpha^2/4$ at least a fraction $\alpha^2/4$ of the $4^m$ cells are marked. Identify an array position with its string of membership-bit pairs. Density Hales–Jewett gives a marked line
$$
 (u,v),\quad (u\cup d,v),\quad (u,v\cup d),\quad
 (u\cup d,v\cup d),\qquad
 d\ne\varnothing,\quad d\cap(u\cup v)=\varnothing.
\tag{6}
$$
The sets $u,v$ need not be disjoint.

## 3. Recovering a true box with three free choices

We record three unconditional error estimates. Write $\Delta$ for the mean distance in (4). The accumulated error in each is $O_{\kappa,m,k}(\Delta)$. In any product of signed letters at independent uniform indices, interchanging two distinct random coordinates costs $\Delta$ in mean normalized Hamming distance, by bi-invariance. Taking inverses of either or both generators preserves the commutation distance. Repeated occurrences of the very same coordinate commute with themselves. The surrounding products can depend arbitrarily on the swapped pair.

First, wherever $s_u$ is defined,
$$
 T_{s_u} b_v = T_W T[v]T_{i_0} T[u] c
\tag{7}
$$
apart from the indicated error mass. Commute $T_{s_u}$ past $T_W T[v]T_{i_0}$ at the input $a$ and use $T_{s_u}a=T[u]c$. To bound failure, integrate over $c$ first. Each possible $s_u$ has mass at most $1/n$ given $a$ and all the directions, so replace it by an independent uniform index in the commutation error. Dominate the tilted directions as in §2 and use uniform $a$ to test Hamming distance.

Second, in (7) for the two off-diagonal positions in (6), the right sides have the same multiset of indexed letters. Use adjacent swaps to make them agree at $c$, dropping the tilts as before. This gives
$$
 T_{s_u} b_{v\cup d}=T_{s_{u\cup d}} b_v .
\tag{8}
$$
Third, for a fixed $r\in d$ move the direction $i_r$ to the rightmost position in the product for $b_{v\cup d}$, testing distance with the uniform $a$ after dropping the tilts. Thus
$$
 b_{v\cup d}=\Pi T_{i_r}a
\tag{9}
$$
apart from another such error, where $\Pi$ uses $W,i_0$ and the remaining directions. These estimates were not conditioned on the marks.

For a fixed prospective line, the mass on samples satisfying (9) of any prescribed
$$
 (s_u,b_v,b_{v\cup d})=(s,x,x')
$$
is at most $\alpha^{-2}n^{-3}$. Indeed, given active $a$, the word $W$ and all directions other than $i_0,i_r$, the first label costs at most $1/n$ over $c$, since $r\notin u$. The first position costs at most $1/(\alpha n)$ over $i_0$, since $r\notin v$ and the images at $a$ of labels in $I(a)$ are distinct. With these choices fixed, (9) costs at most $1/(\alpha n)$ over $i_r$. We used the equality as a necessary condition on the original samples. No conditional independence after selecting a good line is needed.

Thus $x=x'$ costs at most $1/(\alpha^2 n)$ per prospective line. Otherwise (8) and the four marks give (1), with $t=s_{u\cup d}$ forced by $s,x,x'$ using the Latin property at $x$. The union of the error costs over at most $5^m$ lines is at most $\alpha^2/8$ for large orders and sufficiently small fixed $\Delta$. The number of ordered boxes is therefore at least
$$
 \frac{\alpha^4}{8\cdot 5^m} n^3 .
$$
This proves (4) and hence (3).

## 4. Random movements at a single anchor

One can allow a probability law of permutations $V_i$ of $Y$ and any subprobability assignment $w(i,b)\ge0$, with
$$
 \sum_b w(i,b)\le1,\qquad
 \mathbb E_i w(i,b)\le C/n .
\tag{10}
$$
Here $C\ge1$ is fixed. If the mean commutation error of two independent $V_i$ is $o(1)$ and
$$
 \mathbb E_i\sum_b w(i,b) C_{ab}(V_i)\ge\eta>0
\tag{11}
$$
then there are $\Omega_{\eta,C}(n^3)$ boxes. There is no assumption of permutations on the input side.

For each $b$ independently select $V_b$ from the law of $V_i$ weighted by $n w(i,b)/C$, filling the remaining probability by the identity. This is possible by (10). The expected overlap in (3) is at least $\eta/C$. The expected commutation error is at most the original defect divided by $C^2$, by expanding for $b\ne b'$ and summing the weights using (10). Identical $b$ contribute zero. Hence for large orders some realization gives overlap at least $\eta/(2C)$ and vanishing mean error, by boundedness and Markov. This proves the assertion. The same proof tolerates small fixed errors depending only on $\eta,C$.

**A square-sum test.** If the output law alone has $\sup_{c,y}\Pr(V_i c=y)\le C/n$, one can set $w(i,b)=C_{ab}(V_i)$. Indeed for fixed $s$ and $i$ there is at most one $b$ in (2), and testing any fixed $b$ costs at most $C/n$ after averaging in $i$. Thus $o(n^3)$ boxes imply
$$
 \sup_a\mathbb E_i\sum_b C_{ab}(V_i)^2=o(1)
\tag{12}
$$
for every such almost commuting output law. This also forces $\sup_a\mathbb E_i\max_b C_{ab}(V_i)=o(1)$. The law itself can be chosen separately at each anchor, with the same bounds.

In particular for **any** identification of $Y$ with an abelian group of order $n$, put
$$
 m_a(b,z)=\#\{s:G(s,a)G(s,b)=1,\ P_s b-P_s a=z\}.
$$
Testing uniform translations gives $\sum_{b,z}m_a(b,z)^2=o(n^3)$ uniformly in $a$ and in the identification. A positive fraction of the $n^2$ common incidences at one anchor cannot be captured by assigning a single group displacement to each $b$. This consequence also follows directly from (3).

## 5. Stronger return bounds

Use the paired permutations $(U_i,V_i)$ and the lazy walk $M$ on $X\times Y$ of [partial actions §§1–2](partial-actions.md). In this section $M$ denotes the paired walk. The hypothesis on $V_i$ is just mean commutation error $o(1)$. Suppose (1) has $o(n^3)$ solutions.

First assume $\sup_{a,b}\Pr(U_i a=b)\le C/n$. For any fixed nonempty word with independent indices and any sign pattern, the chance that $G(s,a)=1$ and the endpoint from $(a,P_s a)$ belongs to the graph of $P_s$ tends to zero, **even uniformly in $a$**, averaging over $s$ and the word. Indeed the word output law has vanishing commutation error by swapping two independent words letter by letter. The input image at $a$ has point probabilities at most $C/n$ by conditioning on all but one factor, also for inverse steps. Take the assignment in (10) to be the indicator of the resulting $b$. A positive lower bound would give (11). Consequently for every fixed $k$,
$$
 \mathcal R_k=2^{-k}\mathbb E G+o(1).
\tag{13}
$$
Only the all-idle pattern remains. In fact (13) holds with an additive $o(1)$ uniform over all $k\ge0$, by monotonicity of the lazy returns and truncating at a large fixed $k$.

More generally suppose only (3) of the partial-actions note, allowing weights $h(i,x)$ of mass at least $\alpha$ on active inputs. Set $h=0$ at inactive ones. Then for each fixed $K$,
$$
 \sum_{k=0}^K\mathcal R_k\le 4\mathbb E G/\alpha+o(1).
\tag{14}
$$
To prove it, kill a path at a forward step $i$ from $x$ with probability $h(i,x)$, independently given the path. For each fixed length $k$, the returning mass from paths with any kill is $o(1)$. Indeed take a union bound over the finitely many step patterns and designated forward steps. At fixed anchor $a$, weight a word by $h(i,x)$ at the designated step, assigning it to the final input $b$. This is (10) since, conditional on the prefix and suffix, $x$ is fixed and the suffix permutes the image of the designated step. The output word law again almost commutes. Apply §4 to each pattern. At time $k$ every surviving return has an active input, so it has conditional probability at least $\alpha/4$ of being killed at the next step. These first-kill events are disjoint across $k$, with total mass at most the mass $\mathbb E G$ of occupied starts. This proves (14), which gives the qualitative decay in [partial actions (4)](partial-actions.md) by monotonicity.

## 6. Scope

This gives a direct criterion on the transition permutations of an actual partial square, and excludes **positive** overlap with a commuting model in any dense example with few boxes. In particular it is unnecessary to find a model that covers almost every occupied position. The argument does not show that one can always obtain a model of positive overlap. A family of unrelated partial transitions can have very small agreement with a random permutation and large commutation defects. The missing step is to exploit the special dependence of the transitions forced by few boxes.
