# Separating sparse vectors by a bounded tensor power

[JOINT CONSEQUENCE, provisional hand proof] This combines the local [band quotient](band-quotient.md) with the parallel [crossed spectrum §§6–7](ramsey/crossed-spectrum.md) and [sparse columns §§2–4](ramsey/sparse-columns.md). The new step is a lower bound on the dimension needed to approximate the tensor powers of many separated vectors. It resolves the remaining one-scale question for the two exceptional families at **quadratic** four-edge count. It does not show a strict half gap or a solution of BES(7,4).

**Update, 2026-12-28.** [Symmetric centres §6](symmetric-centres.md) now drops (1) for the two families below. It uses the finite packing lemma of §2 here.

## 1. Statements

Use the half regime of [half cap §7](half-cap.md). Thus $E\subset X\times Y\times Z$ is a partial Latin square of order $n$ with $(1/2+o(1))n^2$ edges and $N=o(n^3)$ four-edge sets spanning at most seven vertices. Write $F,G,H$ for its $XY,XZ,YZ$ shadows, $f,g,h$ for their signs, and $P_i:A_i\to B_i$ for the matching at $i\in Y$. Define
$$
   u_{ik}(x)=f(x,k)h(k,P_i x)\quad(x\in A_i),\qquad
   R=1+N/n^2.
$$
Assume
$$
                          (1+\tau_*)R=o(n),                       \tag{1}
$$
where $\tau_*$ is the unrestricted one-letter trace (9) of crossed spectrum for $Y$. By its §§1,4,6, $\tau_*=o(n)$ in this regime. Thus (1) is automatic if $N=O(n^2)$.

The following two types of sequences are impossible.

1. Symmetric label graphs $I$ of density bounded below on which $u_{ik}$ is constant up to sign errors of negligible total mass. Precisely, for signs $s_{ik}$,
   $n^{-3}\sum_{i,k} I(i,k)\sum_{x\in A_i}|u_{ik}(x)-s_{ik}|^2=o(1)$.
2. Permutation-closed lists $\mathcal T$ of ordered triples of labels of density bounded below with
   $n^{-4}\sum_{(i,j,k)\in\mathcal T}\sum_{x\in A_i}|u_{ij}(x)+u_{ik}(x)|^2=o(1)$.

In particular at quadratic count, the following assertions hold in the iterated lower-tail sense.

* The smaller of the two agreement fractions $w_{ij},w_{ji}$ of [link matchings §1](link-matchings.md) stays away from zero in probability on all label pairs. Equivalently $\Pr(\min(w_{ij},w_{ji})\le\epsilon)$ tends to zero as $n\to\infty$ in limsup and then $\epsilon\downarrow0$. This uses the identity $w_{ij}+w_{ji}=1/2+o(1)$ in mean and typical matching sizes.
* If $D$ is a graph of label pairs with vanishing mean unsigned probability on its edges, $\mathbb E_{i,j}D(i,j)K_3(i,j)=o(1)$, then $t(K_3,D)=o(1)$, where the $K_3$ on the left of the latter notation is the ordinary triangle graph. Use [triangle overlays §1](triangle-overlays.md) to obtain the second forbidden list. Equivalently the sum of the three unsigned probabilities on a uniform triple stays away from zero in probability. No lower bound on all three terms separately follows.

All three choices of the label part work. Under (1) outside quadratic count the same triangle conclusion holds with the two-pivot first-load hypothesis of triangle overlays, without asserting that unsigned vanishing implies that hypothesis there.

## 2. A finite tensor lemma

Let $v_1,\dots,v_m$ be unit vectors in a real Hilbert space, with mutual distances at least $\delta\in(0,1]$. Let $d_j$ be a finite dictionary of vectors of norm at most one with
$$
                      \sum_j |d_j\rangle\langle d_j|\preceq L I,
                            \qquad L\ge1 .                         \tag{2}
$$
Each $v_i$ is within $\eta/2$ of a linear combination of at most $b$ dictionary members with coefficient absolute sum at most $C$, where $\eta=\delta/8$, $C\ge1$. For any subspaces $V_a$ in the $a$-fold Hilbert tensor powers, $1\le a\le b$, put
$$
 \gamma=\eta^2/(2C),\qquad B=(1+4/\delta)^b,\qquad
 e_a=\sum_{i=1}^m \operatorname{dist}(v_i^{\otimes a},V_a)^2.
$$
Then
$$
             \gamma^{2b}m
                    \le 2\sum_{a=1}^b ( B L^a\dim V_a+e_a ).       \tag{3}
$$
In particular, at fixed parameters it is impossible to have all $\dim V_a=o(m)$ and all $e_a=o(m)$.

**Proof.** For $v_i$ fix one approximant. Start with the zero space $W$. Whenever $r=(I-\Pi_W)v_i$ has norm greater than $\eta$, we have
$$
          \sum_{j\ {\rm used}} |c_j|\,|\langle r,d_j\rangle|
              \ge \|r\|^2-\|r\|\eta/2\ge\eta^2/2.
$$
Select an index used in the approximant with $|\langle r,d_j\rangle|\ge\gamma$ and adjoin $d_j$ to the span. It cannot already belong to the span. This stops at a word $w=(j_1,\dots,j_a)$ of length between $1$ and $b$, at distance at most $\eta$ from the final span. No lower bound on a singular value of the subdictionary is being used.

For each word, including words not selected by any vector, take the tensor
$$
      D_w=\bigotimes_{\ell=1}^{a}
                (I-\Pi_{\operatorname{span}(d_{j_1},\dots,d_{j_{\ell-1}})})
                   d_{j_\ell}.
$$
It has norm at most one, and $|\langle v_i^{\otimes a},D_w\rangle|\ge\gamma^a$ for every vector choosing this word. For each fixed prefix the sum of the outer products of the possible next factors is bounded by $LI$ by (2), since the projection is common at that prefix. Tensoring with the prefix outer product and inducting gives
$$
                     \sum_{|w|=a}|D_w\rangle\langle D_w|
                               \preceq L^a I .                     \tag{4}
$$
The final span of each word has dimension at most $b$. The projections of the vectors choosing this word are in its unit ball and have mutual distances at least $\delta-2\eta\ge\delta/2$. Volume packing bounds the word multiplicity by $B$. For a chosen word,
$$
     \gamma^{2b}\le 2\|\Pi_{V_a}D_w\|^2+
                         2\operatorname{dist}(v_i^{\otimes a},V_a)^2 .
$$
Sum, take the trace of (4) on $V_a$, and use the multiplicity bound. This proves (3). The use of all words in (4) is essential. The choice of word can depend arbitrarily on the vector.

## 3. Obtaining the frame bound in (2)

Use the one-scale reduction [band quotient §§1–7](band-quotient.md). In either putative example of §1 we can pass to a subsequence and a block of size $n'$ comparable to $n$ retaining positive selected density, with the two signs concentrated on a common singular rank scale $s$. This uses whole-matching comparisons only for the second family. The original first-load property is unnecessary after making this reduction. The subcubic count and (1) persist. Indeed $R'\le O(R)$, and each unnormalized crossed trace counts configurations with nonnegative weights. Retaining edges can only decrease that count, and changing the denominator multiplies the normalized trace by at most $(n/n')^8$ for one letter. Isolated padding contributes no new terms. Relabel the block parameters by $n,R,\tau_*$.

For $f$, the part of (10) of band quotient we will use directly is
$$
            \lim_{\lambda\downarrow0}\limsup_n
               \sum_{j\le\lambda s}\sigma_j(f/n)^2=0 .              \tag{5}
$$
The other tail and the common scale with $h$ enter in sparse columns. Let $S\subseteq Y$ be any set of size at least $\kappa n$ with $\kappa>0$ fixed. Use the probability Hilbert space on $S$, and set $v_x=(f(x,k))_{k\in S}$, unit vectors. Fix any desired error $\epsilon>0$. By [sparse columns §§2–4](ramsey/sparse-columns.md) we have a dictionary of at most $C_0s$ vectors of norm at most one, so that all but at most $n/10$ rows $v_x$ are within $\epsilon/2$ of a linear combination with at most $b$ terms and coefficient absolute sum at most $C$. Here $C_0,b,C$ are fixed with the order of choice $\kappa,\epsilon$ first. To see the normalization, apply the full row assertion with mean squared error at most $\kappa\epsilon^2/40$, restrict the dictionary to $S$ and use Markov. Its entries are in $\{-1,0,1\}$. In the pair case use the transport with $w=i$, in the triple case $w=(i,j)$, $c_w(x)=-u_{ij}(x)$ on $A_i$, just as in [crossed spectrum §7](ramsey/crossed-spectrum.md).

The original frame bound need not be constant. Let $P$ project onto the eigenvectors with eigenvalues greater than $L$ of the sum in (2) for this dictionary. Its rank is at most $C_0s/L$ by trace. For any such projection,
$$
    \mathbb E_x\|P v_x\|^2
       \le \frac{1}{\kappa}\sum_{j\le C_0 s/L}\sigma_j(f/n)^2.
                                                                    \tag{6}
$$
Indeed the covariance of the restricted vectors is $f_S^\top f_S/(n|S|)$ in ordinary orthonormal coordinates. Restriction cannot increase any unscaled singular value. Choose $L$ large **after** $C_0$ is fixed, using (5), so that the right side is below $\epsilon^2/40$ for all large $n$. Then all but another $n/10$ rows have $\|Pv_x\|\le\epsilon/2$. Replace each $d_j$ by $(I-P)d_j$. The new dictionary has (2), and approximates at least $4n/5$ of the original unit vectors within $\epsilon$ with the same sparsity and coefficients. The new residual is $Pv_x$ plus the projected old error, so there is no amplification by $C$. This procedure works for any $S$ of the prescribed density, even when it depends on the system.

## 4. Packing rows even on the selected strip

At each $S$ of size at least $\kappa n$, all but $o(n)$ rows have at least $|S|/3$ occupied positions in $S$, by the cut of $F$. Among **any** remaining set of at least $n/2$ typical rows there is a subset of size $\gg_\kappa n/R$ with mutual distances at least $\delta=\kappa/20$ in the probability norm on $S$.

To prove this choose a maximal separated set and assign each row to a centre at distance at most $\delta$. For a group of size $m$ let $J\subseteq S$ be the occupied positions of its centre, and $d=|J|/n\ge\kappa/3$. Every group member misses at most $\delta^2 n/4$ of these positions by the sign convention. Regard a row as a partial matching from $Z$ to $Y$, restricted to outputs in $J$. Two independent uniform members of the group have at least $(d-\delta^2/4)^2 n$ common inputs in expectation by Cauchy. At most $\delta^2 n/2$ of the common inputs can have a missing opposite output, by the injectivity of each matching. Hence the group supplies at least $\kappa^2 m^2 n/20$ ordered both-positive angles, including repeats. Summed over the disjoint groups the count is at most $12N+n^2$ by [fresh flip (3)](fresh-flip.md). Cauchy on the group sizes proves the claim. In particular removing any $o(n)$ rows *before* packing is harmless.

## 5. Contradiction with compression of the products

Choose a rank $r\to\infty$ with $1+\tau_*\ll r$, $(1+\tau_*)/r\to0$ and $r=o(n/R)$, possible by (1). By [crossed spectrum §7 (11)](ramsey/crossed-spectrum.md) there is one $S$ with $|S|\ge\kappa n$ for fixed $\kappa>0$ on which for every fixed $a\ge1$ the array
$$
      (x,k_1,\dots,k_a)\ \longmapsto\
                        \prod_{l=1}^a f(x,k_l),\qquad k_l\in S,
$$
has rank-$r$ approximation with vanishing normalized squared error across the split $x\mid(k_1,\dots,k_a)$. The use of a common set follows by a slow diagonal or by taking the finitely many degrees below once the parameters in §3 have been fixed. This is the only product estimate used here.

Equivalently, there are subspaces $V_a$ of the tensor powers of the probability space on $S$, each of dimension at most $r$, with
$$
        \mathbb E_x\operatorname{dist}(v_x^{\otimes a},V_a)^2=o(1).
                                                                    \tag{7}
$$
In fact the rows of a rank-$r$ approximant span such a space. Thus an estimate originally expressed by projecting the **columns** gives exactly the estimate needed for the **rows**, without transporting a product through multiple angle moves.

Use §3 at $\epsilon=\delta/16$ for the separation in §4. For the resulting fixed $b$, discard $o(n)$ additional rows to make (7) small on each individual remaining row, simultaneously for $1\le a\le b$. Also discard the atypical degrees of §4. The dictionary-approximated rows left number at least $n/2$. Pack them as in §4 to obtain $m\gg_\kappa n/R$ separated rows. On this set each $e_a=o(m)$, and each $\dim V_a\le r=o(m)$. This contradicts (3). Taking errors small before the packing step is necessary if $R$ grows. An error $o(n)$ in the sum alone would not suffice then.

This proves both claims in §1. The conclusion on the three unsigned probabilities follows by a slow sublevel choice, since a triple whose sum is small has all three terms small. The notation distinguishes this from the still open question of an individual pair.

## 6. Scope and dependencies

The argument uses the one-scale reduction for symmetric comparisons. For a general dense bipartite graph of bad pairs there may be no symmetric comparison triples. Nor do we get a forbidden list from just a fixed positive mean square of the agreement bias. The capacity bound (3) addresses the simultaneous dictionary and tensor hypotheses without assuming signs are independent. If the present uniform product bound only gives $o(n)$ rank and $R$ diverges, some common scale constraints remain but the comparison in §5 need not follow. No such restriction on $R$ is needed in the abstract finite inequality.

The earlier polynomial lower cutoff in band quotient §9 is not an ingredient. The sparse approximation is used at one fixed error. Its description count may exceed $n$. The finite Bessel bound on projected words replaces a count of the possible sparse descriptions. The only spectral input after dictionary construction is that a subspace of rank sufficiently small compared with $s$ carries arbitrarily little row energy, as in (5).

## 7. Finite checks

[DATA] [check_codex_tensor_packing.py](code/check_codex_tensor_packing.py), seed 12221, completed with exit code zero. Rational calculations checked 2,415 prefix extensions including 772 vanishing next factors, 131 selected words, 30 tests of (4) and 15 subspace comparisons. The common-input inequalities of §4 were checked on 23,732 strip samples with 115,884 ordered row pairs including repeats. These checks cover finite inequalities only. The reductions, choice of scales and limiting contradictions are hand arguments.
