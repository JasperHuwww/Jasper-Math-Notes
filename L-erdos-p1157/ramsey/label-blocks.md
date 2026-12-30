# Common holes and boxes inside the original label set

[JOINT CONSEQUENCE, provisional hand proof] We use [label profiles](label-profiles.md), including the coloured paths obstruction, together with the conditional sampling method of [Gram window](gram-window.md). The last step iterates the transport in p1157 [fresh flip §2](../fresh-flip.md) and tensors it over finitely many matching lengths. The resulting blocks are in the **specified label set**, even though the two graphs in [residual profiles §7](residual-profiles.md) were on the other parts.

## 1. Statements

Use the half regime of [Gram window §1](gram-window.md), $N=o(n^3)$, and $K(S)\to0$ for a moving $S\subset Y$ of density bounded below. Fix $0<\epsilon<1$ and let
$$
          d=\min\{j:B_g(j)\ge1-\epsilon\}.
$$
Then $d\to\infty$ by the cut of $g$ and $d=O_\epsilon(1+N/n^2)=o(n)$ by [label profiles (1)](label-profiles.md). All constants below may depend on the sequence, $\epsilon$ and the fixed parameters. The conclusions hold individually for $F$ and $H^\top$. We give the orientation for $F$.

**Common holes.** Fix $\beta>0$ and any sequence of strictly positive reals $\alpha_1,\alpha_2,\ldots$. There are a fixed integer $J$ and a fixed $c>0$ such that at all large orders **every** $T\subset S$ of size at least $\beta n$ contains a set $B$ of $\lfloor cd\rfloor$ labels for which there are $j\le J$ and $U\subset X$ with
$$
      |U|\ge n/j,\qquad
              \sum_{p\in U}F(p,s)\le \alpha_j n
                        \quad\text{for every }s\in B.             \tag{1}
$$
In particular one can prescribe an arbitrarily small positive error as a function of the density guaranteed for the common set. This statement does not assert zero error or vanishing error at one fixed $c,J$.

**Boxes.** Fix also an integer $h\ge2$ and a nonempty finite set $\mathcal L$ of positive odd integers. For a symbol $v$ let $M_v:X\to Y$ be its actual partial matching and use $M_v^{-1}$ in the reverse direction. From a tuple of different labels $s_1,\ldots,s_h$ follow the same uniform independent symbols $v_1,\ldots,v_L$, alternating inverse and forward maps starting with the inverse. Denote the final rows by $x_1,\ldots,x_h$. At a further independent uniform symbol $u$ put $y_i=M_u x_i$. Count a success if all steps exist and
$$
                    F(x_i,y_j)=1\qquad (1\le i,j\le h).           \tag{2}
$$
Let $D_L(s_1,\ldots,s_h)$ be the success probability, including undefined steps as failures. There are fixed $c,\theta>0$ such that every $T$ as above contains a block of $\lfloor cd\rfloor$ labels in which at least a $\theta$ fraction of ordered distinct $h$-tuples have
$$
                  \min_{L\in\mathcal L} D_L(s_1,\ldots,s_h)
                                     \ge\theta .                 \tag{3}
$$
One may require (1) on the same block for any previously prescribed tolerances, with possibly new constants. For each successful word and any two of the rows, their two columns at $u$ give four actual cells on at most seven vertices. The diagonal symbols all equal $u$. The steps before the box are genuine incidences too. No independence of the various cells of the box is assumed.

Consequently, by repeatedly taking a block in what remains, all but at most $\beta n$ labels of $S$ can be covered by disjoint blocks with the indicated properties. For $\beta$ below the lower density of $S$ this gives $\Omega(n d^{h-1})$ distinct tuples satisfying (3). Each block can use a different $U$. The two orientations may need different partitions. Neither the witnesses from different words nor the boxes from different tuples are claimed to be disjoint.

## 2. A replacement for the first hypothesis of Gram window

Consider a sequence of dense sets $T\subseteq S$ and a scale $1\le r=o(d)$. Suppose that for **every** law of a parameter $\omega$, a set $U_\omega\subset X$, and a random label $s\in T$ conditional on $\omega$ with marginal atoms $O(1/n)$ and conditional atoms $o(1/r)$ uniformly, the following holds, also on every subsequence:
$$
 \mathbb E_{\omega,s}\ n^{-1}\sum_{p\in U_\omega} F(p,s)=o(1)
                 \ \Longrightarrow\ 
             \mathbb E_\omega |U_\omega|/n=o(1).                  \tag{4}
$$
This is impossible. Indeed $K(T)\le K(S)=o(1)$. The proof of [label profiles (1)](label-profiles.md) uses the row defect condition **only** via (4). Here are the two uses so that the scale dependence is explicit.

* Choose a dyadic separated $k$ with $r\ll k<d$, $k\lambda_{k+1}^2=o(1)$ and tail at least $\epsilon$, with $k/r\to\infty$. This follows by the dyadic budget in [residual profiles §1](residual-profiles.md). The two active tests on the list with both labels in $T$ give $m/r\to\infty$ in occurrence measure by [residual masks (3)](../residual-masks.md). Trim whole tips below a slowly growing multiple of $r$ at negligible cost. Given a retained tip draw a uniform representation. Its internal label lies in $T$, is conditionally diffuse as required and has atoms $O(1/n)$ marginally since $(b,c,s)$ is a key. Take $U_\omega$ to be the test rows at the outer label $b$ where the two signs disagree. The first active test gives the left side of (4), proving full active agreement.
* For two draws at a common eligible hole, take the set of symbol pairs where the residual Gram entry is at least a fixed $\eta>0$. It has size $O_\eta(n^2/k)=o(n^2/r)$. Discard pairs of probability below $L/n^2$ with $r\ll L\ll k$ and $L/r,k/L\to\infty$. This loses $O_\eta(L/k)=o(1)$. If positive mass remains, normalize on it. Given the symbol pair, the outer label $b\in T$ has conditional atoms $O(1/L)$ by the triple bound of [Gram window §4](gram-window.md), and marginal atoms $O(1/n)$. Use (4) for this label and the set of rows where the two original sign columns disagree. The first step gives the left side of (4) by resampling. Thus the original columns agree in mean square on the specified pairs, exactly [residual profiles (5)](residual-profiles.md).

The column estimates, signed graph extension, palette and path contradiction of [label profiles §§2–5](label-profiles.md) use no further defect assumption. This proves the impossibility of (4). By transposing the host, the same statement applies to $H^\top$. This reduction needs **no** uniform bounds on the labels outside $T$.

## 3. Extraction at the scale d

We prove a version of (1) allowing a predetermined family of exceptional labels $E_n\subset Y$ of size $o(n)$ that must be avoided. This follows by replacing $T$ by $T\setminus E_n$ and $\beta$ by $\beta/2$. Suppose the original assertion fails. Pass to increasing orders and choose $T$ with no such block of size $r=\lfloor d/m\rfloor$ for any $j\le m$, taking $m\to\infty$ as slowly along this subsequence as needed to have $d\ge m^2$. This uses the negation with $c=1/m$ and $J=m$.

Then (4) holds at this $r$, even without a marginal atom hypothesis. Otherwise on a further subsequence some fixed $j$ has positive probability of $|U_\omega|\ge n/j$. The left side of (4) and Markov give a choice of $\omega$ with this size and at least half the conditional label mass satisfying the error bound $\alpha_j n$. The atom bound gives more than $r$ such labels for all sufficiently large orders, a contradiction. This proves (1).

In particular a family of fixed tests for common omitted rows can be used to disprove vanishing of the unsigned count on a dense square. One must control shrinking error tolerances as the size of the common set decreases. Excluding rectangles with no entries at all would not suffice for this argument.


## 4. Transport of a set of omissions

For $s\in Y,p\in X$ follow both coordinates through the same symbols, in opposite directions, for $L$ steps. At a single symbol $v$ let the operator on functions on $X\times Y$ move $(p,s)$ to $(M_v^{-1}s,M_v p)$, using zero for an undefined move. Denote the average over $v$ by $A$. It is a nonnegative symmetric substochastic matrix since each move is an involution on its domain. In particular it contracts normalized absolute mean. The two cuts of $G,H$ and typical degrees give
$$
      A1(p,s)=\mathbb E_v G(p,v)H(s,v)
                       =1/4+o_{L^1(p,s)}(1).
$$
For instance at fixed $s$ apply the cut bound on $G$ to the subset of symbols at $s$ and take absolute mean over $p$, then use the degree at $s$. Telescoping gives the following for each fixed $L$:
$$
     A^L1=4^{-L}+o_{L^1}(1),\qquad A^L g_X=(-1/4)^L g_X+o_{L^1}(1),
                       \qquad g_X=2F-1 .                          \tag{5}
$$
Indeed $Ag_X+g_X A1=o_{L^1}(1)$ by the ordinary angular flip. This treats exceptional angles along a word without assuming any rate. The identity of the two axes in the top-level formula for $A$ is restored after every individual move, with the original label travelling to a row after odd length.

Remove $o(n)$ labels so that both errors averaged absolutely over $p$ are uniformly $o(1)$ for every remaining $s$ and $L\in\mathcal L$. For a word $\mathbf v$ of odd length let $x_s$ be the final row obtained from $s$ and let $J_{\mathbf v}$ be the set of final labels obtained from all $p\in U$ whose paths exist. The maps of each coordinate alone are partial injections. Take $J_{\mathbf v}$ independently of $s$. Write
$$
 C_s(\mathbf v)=1_{\{x_s\ {\rm defined}\}}\,|J_{\mathbf v}|/n,
 \qquad
 b_s(\mathbf v)=1_{\{x_s\ {\rm defined}\}}\,
            n^{-1}\sum_{y\in J_{\mathbf v}} F(x_s,y).
$$
Equations (5) imply, uniformly in $U$ on the retained labels,
$$
 \mathbb E_\mathbf v C_s =4^{-L}|U|/n+o(1),\qquad
 \mathbb E_\mathbf v(C_s-b_s)
              =4^{-L} n^{-1}\sum_{p\in U}F(p,s)+o(1).             \tag{6}
$$
For the second apply $A^L$ to $1-F$, use odd parity and sum over $U$. In particular the error in (6) does not depend on how the block and its row set will be chosen.

## 5. The same tuple for all lengths

Let $q=|\mathcal L|$. Prescribe
$$
   \gamma_{Lj}=4^{-L}/(2j),\qquad
   \Gamma_j=\prod_{L\in\mathcal L}\gamma_{Lj},\qquad
   \alpha_j\le\min\{1/(2j),\ \Gamma_j^h/(8qh^2)\}.               \tag{7}
$$
Take the smaller of these tolerances and any previously requested ones. Apply §§1–3 avoiding the exceptional labels of §4. In a block with index $j\le J$ we have $\mathbb E b_s\ge\gamma_{Lj}-o(1)$ for each $s$, and $\mathbb E(C_s-b_s)\le\alpha_j+o(1)$.

For each length independently choose a word and an extra uniform symbol $u$. Let $B_{s,L}$ be the event that the row $x_s$ exists and its actual output $M_u x_s$ exists in $J_{\mathbf v}$. Conditional on the word its probability is $b_s(\mathbf v)$ by Latin uniqueness. Sample $h$ labels independently uniformly in the block with replacement, using **the same** word and extra symbol at a given length. The probability of all the events on all sampled labels and lengths is
$$
      \mathbb E_{\rm words,inputs}
       \left(\mathbb E_{s\in B}\prod_{L\in\mathcal L}1_{B_{s,L}}\right)^h
       \ \ge\ \left(\mathbb E_{s\in B}
                          \prod_{L\in\mathcal L}\mathbb E b_s\right)^h
       \ \ge\ \Gamma_j^h-o(1).                                   \tag{8}
$$
Whenever the events hold, a missing cross from row $x_{s_i}$ to the output of $x_{s_k}$ costs probability at most $\mathbb E(C_{s_i}-b_{s_i})$ at that length. At fixed word the extra input visits each output at most once at row $x_{s_k}$. The charge is valid without conditioning on the success of the other tests. Summing these charges and discarding repeated labels costs at most $qh^2\alpha_j+o(1)$ since the block size tends to infinity. Thus the mean over distinct tuples of $\prod_L D_L$ is at least $\Gamma_j^h/2$ for all large orders. Each factor is at most one. Taking $\theta=\min_{1\le j\le J}\Gamma_j^h/4$ proves (3). For two different labels $s,s'$, $D_1$ is exactly
$$
     \mathbb E_v 1_{\{s,s'\in{\rm im}\,M_v\}}
                  \frac{e(M_v^{-1}s,M_v^{-1}s')}{n},
$$
where $e$ is the actual row defect of Gram window. The order of averaging and taking a high level set matters here.

The signs of the two centre bits have not been separated. In particular a positive count of transported boxes is not a cubic lower bound for $N$ since the tuples may occupy a vanishing part of the full product.


## 6. Heredity, large tables and an adjacent spectral constraint

**Hereditary density.** Every subset of a block in §5 of size at least a fixed $C$ also satisfies the conclusion of (3) on at least a fixed $\theta$ fraction of its distinct tuples. Indeed sample in that subset, with all the single-label bounds unchanged. The cost of collisions is at most $\binom h2/C$. Choose $C$ so this is at most $\min_{j\le J}\Gamma_j^h/8$. The same constants work in (3) for all sufficiently large orders, including for subsets chosen after seeing all the counts. In particular for $h=2$ the good-pair graph in every block has bounded independence number.

**Large tables.** Fix any $0<\zeta<1$. We can further ensure that for every nonempty subset $B'$ of a block, with probability bounded below over independent words with an extra input for each length, a *single* $D\subset B'$ of size at least a fixed positive fraction of $|B'|$ works for all the lengths in the following sense. All rows and outputs are defined on $D$. At each length the table of (2) on $D$ misses at most $\zeta |D|^2$ entries. Each row or column even misses at most $\zeta |D|$ entries after a common trimming.

To see this use (7) with the additional bound
$$
                     q\alpha_j\le\zeta\Gamma_j^3/256.
$$
Write $D_0\subset B'$ for the labels satisfying all the events $B_{s,L}$. In expectation $|D_0|/|B'|\ge\Gamma_j-o(1)$ by the single-label estimates. Thus with probability at least $\Gamma_j/3$ it is at least $\Gamma_j/2$. The expected number of missing entries on $D_0$, **summed** over the lengths, is at most $(q\alpha_j+o(1))|B'|^2$ by the same cross charge as in §5. By Markov, with probability at least $\Gamma_j/6$ both the size bound and a total loss of at most $\zeta\Gamma_j^2|B'|^2/32$ hold. The loss is at most $\zeta |D_0|^2/8$. Remove every index whose combined row and column losses over the lengths exceed $\zeta |D_0|/2$. At most half are removed. This gives $|D|\ge\Gamma_j|B'|/4$ and the claimed individual bounds. This argument gives no guarantee of a complete box of order comparable to $d$.

**Adjacent signs.** Let $f=2F-1$ and $h_0=2H-1$. Put $B_J(r)=\sum_{i\le\lceil r\rceil}\sigma_i(J/n)^2$. For every fixed $\beta>0$ the two adjacent matrices satisfy
$$
   \liminf_n\ \inf_{T\subset S,\ |T|\ge\beta n}
         \min\{B_{f1_T}(n/d), B_{h_0^\top1_T}(n/d)\}>0,          \tag{9}
$$
where $1_T$ retains the indicated columns and all denominators stay unchanged. Ignore empty ranges. In fact the large response can first be obtained on a space spanned by disjoint indicator vectors. Use (1) with $\alpha_j\le1/(4j)$ and $\beta/2$. Pack at least $\beta n/2$ labels of $T$ in blocks. On every block the mean sign column has inner product with $1_U$ at most $-1/(2j)$, hence squared norm at least $1/(4J^2)$. Orthogonally projecting onto block constants on the label axis captures at least $\beta/(8J^2)$ of normalized squared Frobenius energy. There are at most $2n/(cd)$ blocks for large $n$. The singular-value bound for such a projection and monotonicity of the average of the leading squared singular values prove (9). Use the transposed argument for the other matrix.

Combining this with p1157 [square synchronization (1)](../square-synchronization.md) gives the same positive lower limit at $\min(d,n/d)$. Indeed at $d$ the vanishing of the smaller adjacent head along any subsequence would imply $B_g(d)\to0$ there. This is inconsistent with the definition of $d$. In particular the $n/d$ bound is useful when the spectral scale $d$ is above $\sqrt n$. The projection onto block constants was proved at rank $O(n/d)$, and is not asserted at rank $O(d)$ when the latter is smaller.

## 7. Synchronized blocks from a positive active discrepancy

[JOINT CONSEQUENCE, provisional] Suppose in addition that the unmasked active discrepancy $\mathcal D(T)$ of p1157 [finite options §1](../finite-options.md) has positive lower limit on **every** dense $T\subseteq S$. This now holds under $N=o(n^3)$ by [three-input paths (1)](three-input-paths.md). Within this section one can require the **same blocks in both orientations**, each with a common triangle tip, and the two omission errors can tend to zero uniformly. In the statements involving $R$ below take $R=1+N/n^2$ even if the second sufficient criterion is used.

For each fixed $\beta>0$ the lower bound on $\mathcal D(T)$ is uniform over $|T|\ge\beta n$ by subsequence selection. The following three conditions hold simultaneously on at least $\delta n^3$ occurrences of
$$
      (a,s,t),(x,b,t),(x,s,c),\qquad b,s\in T,\quad
      F(a,b)=G(a,c)=H(b,c)=0
$$
for some fixed $\delta,\kappa,\eta,C>0$ uniform in $T$:
$$
\begin{gathered}
   \kappa d\le m_T(a,b,c)\le C R,\\
   U=U_{abc}=\{p\in A_b:g(p,c)\ne g(a,P_b p)\},\qquad |U|\ge \eta n,\\
   \sum_{p\in U}\big(F(p,s)+H(s,P_b p)\big)=o(n).                 \tag{10}
\end{gathered}
$$
In fact the first upper bound and the second line follow from [three-input paths §4](three-input-paths.md) and the proof of [finite options (8)](../finite-options.md) with ordinary fresh flip. The lower bound follows from [residual masks (3)](../residual-masks.md). Otherwise some positive mass would have $m_T/d\to0$ uniformly along a subsequence, so for sufficiently slow $A\to\infty$ the rank $\lceil A m_T\rceil$ would be below $d$ there, with at least $\epsilon$ energy still missing. Uniformly small cost on the last line after discarding $o(n^3)$ occurrences follows from the two active tests since $K(T)\le K(S)=o(1)$. The same arguments with a contrary sequence of sets give uniform constants. Both labels of the triangles are required to lie in $T$, and the multiplicity counts all such triangles at the given tip before trimming.

The first two lines are properties of the tip. Delete tips which lost more than half of their representations to the last test. This costs $o(n^3)$ further occurrences by counting the losses. The same applies if we discard the exceptional inner labels in §4 for **both** orientations, since each inner label occurs at most $n^2$ times. At any remaining tip take $\lfloor\kappa d/2\rfloor$ of the good inner labels. They are distinct by the key $a,b,s$. On the block the simultaneous sets in (1) are $U$ on rows and $P_b U$ on symbols, tied by an actual partial matching, of the same size, with vanishing errors. Repeating inside the remaining set gives a packing with at most $\beta n$ labels left over. There is no need to sum asymptotic error estimates over the packing algorithm, since the existence assertion with the specified tolerances holds for every remaining set of size at least $\beta n$ at the same order.

We can apply (8) taking the product over the finite list of **both** orientations and all lengths, with independent choices of words and extra inputs across this list. Each single-label bound uses the appropriate set of omissions, and both are uniform. Thus (3) and the two hereditary conclusions of §6 hold simultaneously with a common tuple or common retained subset, respectively. In the latter conclusion use the same summation of losses over the enlarged list. The $h$ indices in each tuple are also representations of the very same tip.

For an additional consequence define the matrix $W$ with rows $(p,z)\in X\times Z$ and columns $s\in Y$ by
$$
                       W((p,z),s)=f(p,s)h_0(s,z).
$$
For each block its mean column has inner product with $1_U\otimes 1_{P_b U}$ at least $\eta^2-o(1)$. Indeed for every $s$ the tensor inner product is the product of the two single inner products, each $-|U|/n+o(1)$. The common projection onto label block constants therefore captures a positive fraction of the energy of each of $f1_T,h_0^\top1_T,W1_T$, by packing with residual threshold $\beta/2$ inside $T$ as in §6. In particular
$$
          \liminf_n\ \inf_{T\subset S,\ |T|\ge\beta n}
             \sum_{i\le \lceil n/d\rceil}
                    \sigma_i(W1_T/n^{3/2})^2>0 .                 \tag{11}
$$
There is no assertion of an upper rank bound for the whole tensor. The same test applies to any fixed positive tensor powers of both sign columns with the corresponding probability normalization. Neither individual adjacent head bounds nor two unrelated partitions would give this common block test by themselves.

## 8. Many tips at a fixed tuple

Under §7's hypotheses, let $h\ge2$ and $\mathcal L$ be fixed. In every $T$ of size at least $\beta n$ there are
$$
                 \Omega(n d^{h-1})
$$
distinct ordered $h$-tuples of distinct labels for each of which **both** of the following hold.

* All the success probabilities in (3) in both orientations are bounded below by the same positive constant.
* The tuple occurs together among the good representations in (10) at
$$
                 \Omega\big(n^2(d/R)^{h-1}\big)                   \tag{12}
$$
different tips, with at least one tip even when the displayed scale tends to zero. In particular at $d=\Omega(R)$ each such tuple works at a positive density of the two free coordinates $a,b$.

The proof needs the full list of good tips from (10), not only the packed blocks. Include length one in $\mathcal L$. By §7 on each of the retained tips a fixed positive fraction of the $h$-tuples of good inner labels pass (3) simultaneously at some uniform threshold $\theta>0$. Indeed the proof applies to the whole set of good inner labels at that tip, since (6) is uniform there and its size is at least $\kappa d/2$. This gives $\Omega(n^3 d^{h-1})$ pairs of a tip and such a tuple, by summing the number of good occurrences multiplied by the lower bound on the other $h-1$ choices.

On $T$ put an edge on distinct $s,s'$ with the two-label $D_1(s,s')\ge\theta$ in the row orientation. By the formula after (8) and partial injectivity,
$$
        \sum_{s\ne s'}D_1(s,s')\le n^{-1}\sum_{x\ne x'}e(x,x')
                        \le 12N/n\le12 n R .
$$
Each passing tuple spans a clique in this graph. Choose a sufficiently large fixed $C_1$ and discard labels of degree above $C_1 R$. There are at most $12 n/(\theta C_1)$ such labels, each in at most $n^2$ occurrences as an inner label. Discard tips that lost more than half of their good occurrences, at cost at most twice the number of lost occurrences. Thus positive total occurrence mass survives, and each remaining tip has at least $\kappa d/4$ good labels left. Apply §5 **again** on these remaining labels with the same threshold, using the single-label estimates. One can choose the initial threshold using the lower bound on $|U|/n$ alone before $C_1$ is chosen. We still have $\Omega(n^3d^{h-1})$ passing pairs of a tip and a tuple.

There are now at most $n(C_1 R)^{h-1}$ possible ordered tuples by the degree bound at their first label. Discard tuples with fewer than $\xi n^2(d/R)^{h-1}$ tips for sufficiently small fixed $\xi>0$. At most $\xi C_1^{h-1} n^3 d^{h-1}$ pairs are lost. Each tuple has at most $n^2$ tips since $a,b$ and its first label determine $c$. Division proves the assertion. For $h=2$ this localizes a positive part of the second moment to a graph of maximum degree $O(R)$ on the original labels. It does not impose a lower bound for $K_3(s,s')$ on this graph.

## 9. Exact finite tests

[DATA] [Integer tests](check_label_blocks.py), seed 1157324. On 60 thinnings of relabelled cyclic tables of orders 2 through 6 the script checked the two telescoping inequalities with the actual one-step errors retained (360 cases), 5,520 words at lengths one and three, 402 individual transport tests, 1,952 cross charges and 976 simultaneous distinct tuples. The 52,416 successful two-row records all produced four cells on at most seven vertices. Repetitions across records were allowed. The first test run used an incorrect common denominator in the script's Jensen assertion. After clearing the power of the joint word space correctly, all tests passed. These small tables need not be half-regime examples and do not test the asymptotic extraction of the blocks.

Another 192 partial Latin boards from [completion tests](check_local_completion.py), seed 1157303, yielded 2,804 tips with nonempty active discrepancy, 942 of them with multiple representations. For 5,606 representations the test checked the dual set on the actual matching and the tensor pairing identity of §7 including the exact individual losses. No assumption of small reversal count on these boards is made.
