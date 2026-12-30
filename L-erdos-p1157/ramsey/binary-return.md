# A strict one-sixth bound for arbitrary shared centres

[JOINT PROOF, provisional hand proof] Use one partial Latin host in the half regime with $N=o(n^3)$. This improves the probability bound of [directed support §5](directed-support.md) using an angular step between two different half-size tables. The degree and packing arguments below use [angular blocks §§1–4,6.1](angular-blocks.md), [comparison classes §§1–6](../comparison-classes.md), the completion of [symmetric centres §3](../symmetric-centres.md) and [comparison saturation (1)](../comparison-saturation.md). No symmetry of the selector is assumed.

## 1. Statement

Use $P_i:A_i\to B_i$ for the matching at label $i$, and $f=2F-1,h=2H-1$ for the signs of the row-label and label-symbol shadows. With arbitrary row signs $c_i(x)$ and scalar signs $s_{ik}$ suppose
$$
      f(x,k)=c_i(x)s_{ik}h(k,P_i x)
             \qquad (D(i,k)=1,\ x\in A_i)                         \tag{1}
$$
apart from $o(n^3)$ errors. Then for some absolute $\eta>0$,
$$
                       \limsup_n \mathbb E D\le 1/6-\eta .          \tag{2}
$$
This concerns the proportion of comparisons and makes no assertion of a gap for the occupancy density. Conditional choices at each pivot are allowed by choosing one realization maximizing selected mass minus a slowly diverging multiple of the normalized error, allowing an empty selection. Equivalently one can take the lower-tail limit of the best mean projective agreement frequency with any shared centre, letting the allowed normalized Hamming error tend to zero.

We work with deterministic selectors. We first prove a separate statement about two halves. Its direction is important.

## 2. A path through one label half supplies a strip in the other

Assume a binary partition of the three vertex sets into asymptotic halves, numbered so that
$$
       (x,i,z)\in E,\qquad x\in X_a,\quad i\in Y_b
                     \quad\Longrightarrow\quad z\in Z_{a+b}
                                                                    \tag{3}
$$
except for $o(n^2)$ edges, with addition modulo two. Put $A=Y_0,B=Y_1$. Each $X_a,Y_b,Z_{a+b}$ is a half host after padding to a common order $m=n/2+o(n)$, with the original signs on all but $o(m^2)$ entries of each rectangle. Indeed each pair on a given rectangle determines the third class, and the original cuts hold. All four block comparison errors remain negligible by injectivity at each pivot. All densities in this section are relative to the half size $m$.

Suppose that on a positive fraction of $i\in A$ there are at least $\gamma m$ labels $j\in B$ with $D(j,i)=1$ and at least $\gamma m$ labels $k\in B$ with $D(i,k)=1$, for a fixed $\gamma>0$. The two lists need not intersect. We claim
$$
          \mathbb E_{k\in B}\left(\mathbb E_{i\in A}D(i,k)-1/4\right)_+
                   =o(1).                                        \tag{4}
$$
Thus the hypothesis concerns a two-step path $B\to A\to B$, and the conclusion uses **every** $A$ pivot in the denominator of its incoming probe degrees.

### 2.1. Moving a row cover to a different block

For $a=0,1$ consider $f|_{X_a\times B}$, using the original comparisons $A\to B$. The probe host is $(X_a,B,Z_{a+1})$, the matching host is $(X_a,A,Z_a)$, and the other sign $h|_{B\times Z_a}$ belongs to $(X_{a+1},B,Z_a)$. These three roles meet the two mask and point conditions of comparison classes (2), and the inputs for the sparse frames of [transport obstruction §§2–4](transport-obstruction.md). In particular there are class scales $M_a\to\infty$ as in comparison classes §5, in their convention $m/a_m$. Up to any prescribed small fixed fraction, the full rows on $B$ admit a cover by $O(M_a)$ classes of vanishing diameter. Relabel the row halves and the symbol halves together so that $M_1\le M_0$, passing to a subsequence.

We need a vanishing-diameter cover on $X_0$ of a positive fraction of the **$A$ columns** with both degrees large, using only $O(M_1)$ classes. Let $I$ be the set in the hypothesis after trimming negligible individual comparison and flip errors in the needed roles. For the columns of $f|_{X_0\times A}$ use the incoming comparisons $B\to A$, restricted to probes $I$, with matching host $(X_0,B,Z_1)$ and other sign $h|_{A\times Z_1}$. In comparison classes §3 use the masks
$$
              G(y,t),\qquad y\in X_0,\quad t\in Z_1 .
$$
For all but $o(m^2)$ pairs $(t,i)$ with $i\in I$, at fixed $t$ those usable columns agreeing within the fixed small tolerance of any common template on the mask are covered by boundedly many sets of vanishing full diameter on $X_0$. To see explicitly that the degree truncation there is harmless, the proof uses only a fixed incoming lower degree in the definition of its good set, here $\gamma$ after normalization or $\gamma/2$ after padding. The first step tests the mask against the weights of the incoming matchings at a prescribed output, bounded by $1/m$ per row, using just the cut of $G$ on $X_0\times Z_1$. Its image net and gap then use the two cuts and the point bound for the $B$ matchings. The mask uses the symbol side of the matching host, which differs from the symbol side of the column host.

Take $t\in Z_1$ and use the actual matching $N_t$ from rows to labels with inverse $T_t$. It sends $X_1$ to $A$ and $X_0$ to $B$ up to the block errors. Thus the angular flip transfers from rows of $X_1\times B$ to columns of $X_0\times A$:
$$
                f(x,i)=-f(T_t i,N_t x)
                         \quad(x\in X_0,\ i\in I,\ t\in Z_1)        \tag{5}
$$
on the two active positions up to $o(m^3)$ errors. In particular the template supplied by a row centre $q$ is $-q(N_t x)$ on this mask.

The sum over $t\in Z_1$ of the eligible $i\in I$ before losses is $(1/2+o(1))m|I|$ by the cut of $H$. Delete the exceptional pairs of the column test, those with nonvanishing individual flip error at a slow tolerance, and $t$ with more than $o(m)$ block errors. Also omit rows of $X_1$ outside the chosen cover, at cost at most $\beta m^2$ by injection at $t$, with $\beta$ small. Some $t$ retains a positive fraction of $I$. At that $t$ each of the $O(M_1)$ row templates therefore accounts for boundedly many sets of vanishing full column diameter. This proves the required cover. No statement on arbitrary restrictions of $f$ column distances was used.

### 2.2. Extending and averaging the forward comparisons

Split each of these sets by a maximal list with pairwise incoming neighbour overlap below $\gamma'^2 m/2$ in $B$, taking $\gamma'>0$ smaller than the surviving lower degree fraction. The list has size at most $2/\gamma'^2$ by Cauchy. Assign each member to a reference with overlap at least that threshold. On the common incoming matchings the row multipliers cancel. The $f$ columns agree on $X_0$ up to vanishing distance, so the two $h$ rows on $Z_1$ agree up to a common sign to vanishing distance. Indeed use the cut of the range mask of these $B$ matchings on the full fixed discrepancy set of the two $h$ rows in either orientation, separately on the two scalar classes. One class has positive size. This is the full-block case of symmetric centres §3.

For a reference $i$ and member $i'$ write $S_i=\{k\in B:D(i,k)=1\}$. For every $k$ in this outgoing list use the reference scalar and a single reorientation of the reference row centre at $i'$. This works on $X_0$ in vanishing mean error over $x,k$, uniformly in the chosen pair. On $x\in A_{i'}\cap A_i\cap A_k$ the two row flips compare $h(k,P_i x)$ and $h(k,P_{i'}x)$ via $h(i,P_k x),h(i',P_k x)$ in $Z_1$. The last two agree up to the indicated sign by the preceding step and injection at $k$. The missing part of the domain follows by summing $f(x,k)$ and the predicted sign over $S_i$ at fixed $x$, exactly as in symmetric centres (5). The $F$ cut on $X_0\times B$ and the $H$ cut on $B\times Z_0$ give negligible absolute sums averaged over $x$. On the active and inactive positions the discrepancy has opposite fixed signs. All steps use original cuts on one fixed set at a time. This is why the incoming and outgoing lists need not have a common edge.

There are $O(M_1)$ groups. Discard groups of size below a sufficiently small fixed multiple of $m/M_1$, keeping a positive total mass. Smooth the $A$ matching labels within the groups in $(X_0,A,Z_0)$. The weighted trace is $o(M_1)$ by [weighted grid §§1–2](weighted-grid.md) since the $f$ columns in the groups have vanishing diameter on this entire row side. Use the averaged unsigned matchings and their signed versions with the extended row centres. By [symmetric centres §§4–5](../symmetric-centres.md), through the product estimate there, a common space of dimension $o(M_1)$ approximates the $f$ products on $X_0$ for one strip $S=S_i\subseteq B$ of size at least $\gamma' m$, in each fixed degree. To recall the averaging, for a tuple of probes select the union of groups whose reference list contains it. The product of reference scalars is common within each group. Pair with the normalized residual of the product off the common space. The left mask summed over the union of groups is the original domain mask summed there, so the $F$ cut removes it at factor $1/2$ against that residual times the product. The crossed bound makes the right side negligible. Averaging over tuples, then reference groups with weights proportional to size, gives the strip by slow diagonal selection. This part does not use a reverse selected pair.

The sparse frames on $S$ use the original $A\to B$ comparisons on the three blocks of §2.1. The finite tensor step therefore gives an $o(M_1)$-ball cover on $S$ to any fixed positive radius after arbitrarily small fixed losses of rows in $X_0$. Since $M_1\le M_0$ this is the strip input of angular blocks §1 for $(X_0,B,Z_1)$. Apply angular blocks §§2–3 with this one deterministic strip, the matching host $(X_0,A,Z_0)$ and the **original** $A\to B$ comparison. Its two-host rectangle cap is [comparison parity (3)](../comparison-parity.md). Each typical positive incoming degree in local units has at least two components, each of size at least twice that degree. This gives (4).

## 3. The binary partition at high incoming degrees

Use the full order $n$ and suppose $\mathbb E D$ tends to a limit at least $1/6$. Write $d_k=n^{-1}\sum_i D(i,k)$. Take the slowly refined profile $P$ of angular blocks §2, common to all probes and clipped at $1/2$. This matrix is distinct from the maps $P_i$. The following properties are understood along subsequences with arbitrary further extraction. In using an individual typical probe we use the conclusion of angular blocks (5) **in probability over the outgoing strips**. No assertion conditional on the strip being that probe's own strip is needed.

### 3.1. Existence of a two-component test

If a positive fraction of probes have degree above $1/6$ by a fixed amount, choose a typical such sequence. The maximal paired partition of $J_k^P(x,z)=\sum_i E(x,i,z)P(i,k)$ has at least two components, each of limiting size at least $2\lim d_k$, hence exactly two. Otherwise $\mathbb E(d_k-1/6)_+=o(1)$ and the mean hypothesis gives $d_k\to1/6$ in probability. Any three-component partition along such a typical sequence has all sizes tending to $1/3$. By angular blocks §6.1 and comparison saturation (1), a positive fraction of probes cannot admit such partitions with vanishing errors. This argument only uses the degree bounds and the half rectangle obstruction for arbitrary centres. More explicitly, minimize the sum of off-block mass and the six absolute size errors from $1/3$ for each probe over three-part partitions. If these minima tend to zero in probability, trim to a positive fraction with uniform convergence, which §6.1 excludes. Otherwise on a positive fraction they are bounded below by a fixed positive number. A typical sequence there must have two components. This proves existence also at the endpoint.

Given any such two-component test, angular blocks §4 with §3 gives the following. The two row parts are refined up to negligible errors by $q\ge2$ equal row classes. The label axis has $q$ equal classes too. Almost every symbol permutes these classes along its matching up to negligible errors in aggregate. All but $o(n^2)$ selected pairs can be retained by assigning each pivot just one target class. Indeed if the total loss did not vanish, one could choose a dense violating strip sequence meeting the fixed odd word tests by diagonal selection. This contradicts the last assertion of §4 there.

For $q\ge3$ sum the rectangle cap over sets of pivots with the same assigned class. The upper bound is $1/(2q)$, with strict loss at $q=3$ by comparison saturation (1) on at least one rectangle of positive limiting area. Thus $q=2$. In particular the row components themselves are asymptotic halves, and the two permutations at the symbols give the partition (3).

### 3.2. Uniqueness up to interchange

For any two partitions obtained this way on the same sequences form the joint refinements on $X$ and $Y$, named by ordered pairs of bits. For each symbol the bitwise permutations biject the four names. Take limits of all cell sizes and frequencies of the four possible permutation pairs. For any permutation pair of positive limiting frequency, matched sizes are equal in the limit by the $G,H$ cuts on these classes and the aggregate edge error. Each positive row cell and each positive label cell are matched on a positive fraction of symbols, since the $F$ cut puts a positive mass of edges on their rectangle. Thus all positive cells have the same size, with a common number on both axes. Both binary splits are balanced, so the number is two or four. In the latter case each outgoing strip is confined, up to negligible total loss, to a quarter class by using both assignments. This bounds the mean by $1/8$, impossible. In the former case the row and label partitions agree separately up to exchange and $o(n)$ points. This reasoning also applies when the second probe was chosen after the first binary partition was fixed. The two strip tests lose only $o(n^2)$ pairs in total.

### 3.3. The direction of a large degree

At a probe with this two-component test, all but negligible incoming weight must lie on **one** label half. Indeed use the common $X_0,X_1$ and call the matched symbol side for $X_0$ in this test $V$, of density $1/2+o(1)$. If $P(\cdot,k)$ has positive mass on $Y_b$, then $Z_b$ lies in $V$ up to $o(n)$ points: for $z\in Z_b$ its incoming edges from $Y_b$ start in $X_0$ by (3), and their weighted mass per symbol equals half the normalized weight of this half up to $o(1)$ in $L^1(z)$ by the $H$ cut. The off-block mass tends to zero. This cannot hold for both $b$. We may take the actual degrees on the fixed halves equal to the corresponding profile degrees up to $o(1)$ on typical probes, by testing the cut approximation on each half and taking both signs. The conclusion about one half is for such typical probes.

The incoming contribution from the probe's **own** half is at most $1/8+o(1)$ for typical probes, irrespective of total degree. Restrict (1) to the diagonal pair of label halves and one row half in (3). This is an ordinary one-host comparison, so the quarter bound of angular blocks §3 applies in half-size units, giving the assertion by rescaling. If the restriction has negligible mass there is nothing to prove by Markov.

It follows that there is a positive fraction of probes in one half, say $B$, with degrees at least $1/6-o(1)$ coming from $A$. Here is the precise selection argument. In the case of degrees above $1/6+\epsilon$ on a positive fraction, every typical sequence there has a two-component test on a further subsequence. In the case $d_k\to1/6$ in probability, use the positive fraction with the three-part error bounded below in §3.1. On the chosen positive fraction, failure in probability of concentration toward the opposite half would yield a typical contrary sequence after the fixed partition was chosen. Apply §3.2 and the preceding two paragraphs to that sequence. Thus one may trim and keep a positive fraction in a common half. Also
$$
   \mathbb E_{k\in B}
       1_{\{d_k>1/6+\epsilon\}}\frac1n\sum_{i\in B}D(i,k)=o(1)
                          \quad\text{for each fixed }\epsilon>0.   \tag{6}
$$
This follows by the same argument on every such set of high probes.

## 4. Counting the remaining pairs

Keep only pairs respecting the target assignment of the first binary partition. This preserves incoming degrees up to vanishing mean errors and all positive-mass estimates above. Let $A_*$ be the pivots in $A$ assigned to $B$ and let $a$ be the limiting fraction of $A$ they occupy. For almost all $k\in B$ in mean positive excess,
$$
        \frac1n\sum_{i\in A}D(i,k)\le a/4+o(1)
$$
by the rectangle cap on $A_*$ times the excess set. Hence $a\ge 2/3$ by §3.3. Combining with (6), and then taking $\epsilon\downarrow0$, gives
$$
           \mathbb E_{k\in B}d_k\le a/4+o(1).                     \tag{7}
$$
In fact the selected probes from §3.3 have $A$ contribution at least $1/6-o(1)$ on a fixed positive fraction. Therefore $a=2/3$ would saturate a positive-area rectangle at density $1/2$, contrary to comparison saturation (1). Thus $a>2/3$.

There cannot be a positive fraction of $A$ pivots with both incoming and outgoing degrees from and to $B$ bounded below by a positive constant. Otherwise (4) makes the $A$ contribution to the incoming degree at almost every $B$ probe at most $1/8$ in full units, contradicting §3.3. Consequently, in normalized $L^1$ on $A$ the smaller of those two cross degrees tends to zero. Reassign each pivot of $A_*$ whose incoming degree from $B$ exceeds its outgoing degree to its own half, deleting its outgoing edges. The total loss is $o(n^2)$. The new $A_*$ now receives negligible mass from $B$. The upper and strict lower bounds on $a$ still hold with its new value, by applying the same arguments to the retained pairs.

Incoming mass on $A$ can now only come from the remaining $A\setminus A_*$ pivots, or from $B$ to the targets $A\setminus A_*$. These two rectangles have total area $(1-a)/2$ in full units, so their mass is at most $(1-a)/4+o(1)$ by the rectangle cap. The contribution from targets in $B$ is at most $a/8+o(1)$ by (7). Thus
$$
                  \limsup\mathbb E D\le (2-a)/8 < 1/6 ,
$$
a contradiction. If no absolute gap existed, diagonal selection of increasing orders with all normalized host and comparison errors tending to zero would yield a sequence with limiting mean at least $1/6$. This proves (2). The proof does not give a numerical value of $\eta$.

[OPEN] A directed comparison of small positive density is not excluded. In particular disjoint source and target classes need not give the positive mass of two-step paths used in §2.


## 5. Finite accounting

[DATA] [Checks](check_binary_return.py), seed 1157285. On arbitrary thinnings of independently isotoped cyclic blocks there were 46,124 masked flips with their actual errors and 7,432 template-transfer inequalities. Of 18,525 balanced joint size and permutation support choices, 59 passed the cut-limit compatibility requirements. All had two or four equal positive classes. There were 208 path deletions and 861 rational cap checks, including $a=2/3$. These test finite steps only. The strict loss at $a=2/3$ uses the asymptotic rectangle result, not the numerical checks.
