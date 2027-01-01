# Colour transfer on almost all blocks of a uniform exact design

[PROOF, provisional, high priority independent review] Uses [design entropy](design-entropy.md), including the design enumeration there. The hypotheses on the patterns are those of [design prefix (1)](design-prefix.md). The argument uses disjoint families of extensions, sampled linear tests, and two copies with one common block. It does not need a sparse transference theorem.

## 1. Statement

Fix $r>t\ge2$, $\ell=r-t$, $L=n^t$, $D=\binom{n-t}{\ell}$, $M=\binom nt/\binom rt$ and $w_B=1/D$ for each candidate $r$-set $B$. Write
$$
      v(F)=|\bigcup F|,\quad d(F)=v(F)-\ell |F|,\quad d(\varnothing)=0
$$
for a simple finite $r$-graph with isolated vertices omitted. We call $F$ admissible here if
$$
             d(H)\ge t+1\qquad (H\subseteq F,\ |H|\ge2).             \tag{1}
$$
Always $d(\{e\})=t$. For nonnegative block arrays write $T_F((v_e)_{e\in F})$ for the sum over injective maps of the pattern vertices into $[n]$, with the product of the assigned block weights. Thus $T_F(w,\ldots,w)=(n)_{v(F)}D^{-|F|}$ with a falling factorial. Edges have prescribed slots. An unlabelled count for one colour is obtained by dividing by the automorphism order.

For any fixed finite list of patterns satisfying (1) and fixed finite palette, with high probability a uniform labelled $S(t,r,n)$ at admissible orders has a subfamily $u'$ obtained by deleting $o(L)$ blocks with the following property.

* For **every** colouring of $u'$ there is a single symmetric probability vector $f$ on the candidate blocks such that for every listed pattern and every colour word the actual count on $u'$ differs from the count with weights $w_B f_i(B)$ in slot of colour $i$ by $o(n^{d(F)})$. The same holds in reverse, from any such probability vector to some colouring of $u'$. Include one-edge counts.
* In particular the uncoloured injective count on $u'$ is $(1+o(1))T_F(w,\ldots,w)$. The infimum of any fixed nonnegative combination of the colour counts normalized by their respective $T_F(w,\ldots,w)$ converges to the corresponding infimum for symmetric probability fields on $r$ independent labels in arbitrary finite probability spaces. On the **whole** design the same infimum is a lower bound up to $o(1)$.

For the infimum, extend $f$ arbitrarily on repetitions. Replacing uniform sampling without replacement by independent point labels costs $O_F(1/n)$ on the bounded products. Conversely any finite field can be used by independently labelling the actual points and drawing the block colours independently conditionally on the labels. On each injective assignment its expected product is the field prediction. This also proves the upper bound for the infimum directly. Deletion is common to all the colourings. It is not asserted that the deleted blocks have negligible total incidence with copies of $F$.

## 2. A coarse bound on all fixed completions

For any finite list of simple patterns $H$ (without (1)) and any fixed $\eta>0$, with high probability deleting $o(L)$ blocks suffices for the following. For any pins $P\subseteq H$ with their images fixed consistently, the number of injective completions using remaining actual blocks in all unpinned positions is at most
$$
          C_H n^{d(H)-\min_{P\subseteq J\subseteq H}d(J)+\eta}.         \tag{2}
$$
Pinned images need not be actual. Fixing block sets instead of vertex images costs a bounded factor. In addition every pattern in the list having a nonempty subpattern $J$ with $d(J)<t$ is absent on the remaining blocks. The latter assertion only concerns fully actual occurrences. Taking the union of deletions for finitely many requirements is allowed by monotonicity.

Here are the details. For each $P\subsetneq H$ put $h=|H|-|P|$, $a=d(H)-d(P)$ and fix $0<\xi<\eta/(1+\max |H|)$. At any fixed images of $P$ there are at most $n^{\ell h+a}$ possible unpinned assignments in the complete candidate space. While possible, choose such a pin and a batch of
$$
                      q=\lceil n^{\max(0,a)+\xi}\rceil
$$
completions with disjoint **sets of unpinned blocks**, and delete these $qh$ actual blocks. The batches need not be vertex disjoint. We claim the total deletion is $o(L)$ with high probability. If $b$ batches delete $m=bqh\ge\epsilon L$ blocks, encode the design by the ordered list of pin choices and the unordered set of $q$ assignments in each batch, followed by the remaining $M-m$ blocks. For each batch the cost in natural logarithms is at most
$$
 O_H(\log n)+\log\binom{\lfloor n^{\ell h+a}\rfloor}{q}
   \le O_H(\log n)+q\big((\ell h-\xi)\log n+1\big)
$$
whenever possible. The remaining set costs at most $(M-m)\ell\log n+O(L)$ since $\binom{U}{s}\le(eU/s)^s$ for $U=\binom nr$ and $s\le M$. The total log count, even summing over batch counts, is at most $M\ell\log n-(\xi/h)m\log n+O(L)+o(m\log n)$. The total design log count is $M\ell\log n+O(L)$ by [design entropy §3](design-entropy.md). This proves the claim at every positive tolerance. When $d(J)<t$, for absence use unpinned copies of $J$ instead and take individual disjoint copies until none remain. An unordered list of $b=\Omega(L)$ such copies costs at most $b((\ell|J|+d(J)-t)\log n+O(1))$, giving the same saving. Apply this to nonempty $J$.

Before the deletions include every subpattern on the list. We prove (2) by induction on $h$, with error exponent $h\xi$. For $h=0$ there is nothing to show. Choose $J$ minimizing $d(J)$ among **strict** extensions $P\subsetneq J\subseteq H$. For the problem from $P$ to $J$ use a maximal disjoint family of completions at that pin after the deletions. Every extension to $J$ uses one of the $O_H(n^{(d(J)-d(P))_++\xi})$ blocks in the family. Pin one such block in any possible new role. From this larger pin to $J$ the minimum in (2) is $d(J)$, so by induction only the error exponent remains. From $J$ to $H$ the minimum is again $d(J)$, and this too has fewer than $h$ unpinned positions. Multiplying gives total main exponent
$$
          (d(J)-d(P))_++d(H)-d(J)=d(H)-\min(d(P),d(J))
$$
and error exponent at most $h\xi$. This proves (2). Applying the direct batch threshold to the entire extension without first minimizing over strict extensions would not justify this recursion.

For later use the same upper bound holds when any subset of the unpinned slots uses $w$ in place of the retained actual blocks. First complete the pins and all actual slots as a pattern $R$. The remaining positions add at most $n^{v(H)-v(R)}D^{-|H|+|R|}=O(n^{d(H)-d(R)})$. The minimum over intermediate patterns through $R$ can only be larger than the one in (2). In the unpinned case if the actual slots contain a nonempty subpattern of $d<t$ the count vanishes, and otherwise the minimum through $R$ is zero. Thus every such mixed unpinned count is $O(n^{d(H)+\eta})$. These arguments apply also if all weights are reduced.

## 3. Uniform clipped linear comparisons

In the rest of the proof work with a finite family of admissible patterns closed under taking nonempty subpatterns. Section 5 will enlarge it once before use. Apply §2 to all needed patterns with $\eta=1/10$, and write $u_0$ for the remaining indicator. Take $k_0\ge2$ an upper bound on the number of edges of these admissible patterns. For an admissible $F$ with at least two edges and pinned block $B$ at slot $i$ let
$$
      D_i(B)=n^{t-d(F)}\sum_{\varphi:\ \varphi(i)=B}
                       \prod_{j\ne i} b_j(\varphi(j)),
$$
where $\varphi$ ranges over injective assignments, and each $0\le b_j\le u_0+w$. By (2), $D_i=O(n^\eta)$ uniformly, and with at least two pins the sum before normalization is $O(n^{d(F)-t-1+\eta})$, including more pins and omitting all pinned weights. Use linearity to expand $u_0+w$.

Take $m=\lceil L n^{-1/(4k_0)}\rceil$. In each remaining position independently sample $m$ times from $b_j/(2L)$ padded with a null symbol, replacing $b_j$ by $2L/m$ times the empirical counts. The resulting $\widehat D_i$ has mean $D_i$. Expand its variance as in [matching colours §2](matching-colours.md). Terms with disjoint sample indices are independent. If the set $I$ of shared positions is nonempty, use the bound with additional pins for the second copy and the one-pin bound after summing the first copy. This gives
$$
        \operatorname{Var}(\widehat D_i(B))
          \le C n^{-1+2\eta}\sum_{I\ne\varnothing}(2L/m)^{|I|}
          =o(1)                                                         \tag{3}
$$
uniformly, including at candidates absent from the design. This bound uses a shared weight only once. The sample size has $m\log n=o(L)$.

For fixed $J\ge1$ put all possible $\min(\widehat D_i,J)/J$ on a deterministic list, together with the constant one. The list has log size $o(L)$. One may also include all integer cutoffs up to $\log n$. The choice of actual sample distributions need not be specified in advance. By (3), averaging over the samples recovers $\min(D_i,J)$ up to uniform $o(1)$ error by the Lipschitz property. In particular with high probability for the original design $u$,
$$
          \sum_B (u_B-w_B)\min(D_i(B),J)=o_J(L) .                      \tag{4}
$$
This uses only bounded linear tests. For any fixed cutoff the statement persists when $u$ in the comparison is replaced by any subfamily with $o(L)$ deletions. The functions $D_i$ themselves may use any mixtures bounded as above.

## 4. A sharp upper bound after trimming

First impose only uncoloured upper bounds. Induct on the number of edges of the admissible patterns. Single-block upper bounds hold by the total mass. Suppose $a\le u_0$ is the indicator after the earlier stages and the desired upper bounds hold for each proper subpattern. In $D_i$ use $a$ on all remaining slots. Then
$$
             \sum w_B D_i(B)\le
           n^{t-d(F)}(1+o(1))T_F(w,\ldots,w)=O(L).                   \tag{5}
$$
Indeed, given the images of $F\setminus\{i\}$, summing over the remaining new labels in slot $i$ costs exactly $(n-v(F\setminus\{i\}))_{v(F)-v(F\setminus\{i\})}/D$, regardless of the previous images. Apply the inductive upper bound. By (4) and $a\le u$,
$$
             \sum a_B\min(D_i(B),J)
                   \le n^{t-d(F)}(1+o(1))T_F(w,\ldots,w)+o_J(L).
$$
Remove blocks of $a$ with $D_i>J$ in this test, for one chosen slot of each new pattern. This costs $O(L/J)+o_J(L)$ blocks. In the remaining family the count in this slot is bounded by the clipped sum with the original other slots, by nonnegativity. This proves the uncoloured upper bound at this stage. Subsequent trimming preserves it. At each of the finitely many stages take $J$ tending to infinity sufficiently slowly to leave $o(L)$ deletions and errors $o(L)$ on the normalized scale. Formally one can use (4) at all fixed cutoffs and diagonalize, as its error is uniform over the other arrays and the comparison on the left uses $a\le u$.

Denote the final indicator by $u'$. We have simultaneously
$$
                    T_F(u',\ldots,u')\le (1+o(1))T_F(w,\ldots,w) .       \tag{6}
$$
This argument needs no claim about how much of the original count was deleted. An analogous upper bound with some positions replaced by $w$ follows by summing those positions last and using (6) on the other positions.

## 5. A second moment at the reference pin

For every original pattern $F$ with at least two edges and slot $i$, form $F^*$ from two copies identified exactly on the vertices of slot $i$, keeping that edge just once. It satisfies (1). Indeed on either side any nonempty collection of edges excluding $i$ uses at least $\ell$ times its size plus one vertices outside the common block, by adjoining $i$ in (1). If the common block is present this proves the required bound. If it is absent and both sides contribute, count the first side in full, with $d\ge t$, and use the outside bound on the other. The one-side case follows from (1). Include these $F^*$ and their subpatterns in §§3–4. No further doubling is required.

For $D_i$ of an original pattern now use arbitrary $0\le b_j\le u'+w$. We claim
$$
                            \sum w_B D_i(B)^2=O(L).                    \tag{7}
$$
To square, two assignments use the same pinned block, with a possible permutation on the common vertices. Include all the finitely many versions of $F^*$ with such permutations in the previous enlargement. They all satisfy (1). With no other vertex coincidences the count before normalization is $O(n^{2d(F)-t})$ by (6) for the mixed weights on $F^*$, including $w$ on the common edge. This gives $O(L)$ after multiplying by $n^{2(t-d(F))}$.

For further coincidences let $b$ be the number of additional identified vertices and $s$ the number of equal edge pairs across the two sides besides $i$. There are no within-side coincidences, so the resulting simple quotient $H$ has
$$
                       d(H)=2d(F)-t-b+\ell s .
$$
If $s>0$ the equal edges on the first side together with $i$ use at least $\ell s+1$ vertices outside $i$ by (1), all identified. Thus $b-\ell s\ge1$, also true when $s=0$ and $b>0$. Bound repeated factors by a constant times $u'+w$ at that edge. Include these finitely many quotients and their subpatterns in **§2 only**. The mixed unpinned estimate there gives $O(n^{2d(F)-t-1+\eta})$ for each. This proves (7). It is important that the pin has weight $w$ once, even though its labels are used twice.

## 6. Colour transfer

For completeness the following linear comparison works in either direction. On the deterministic list of §3 with fixed cutoffs, given a probability vector on the support of $u'$ there is a vector field on $w$ such that each colour has discrepancy $o(L)$ against every listed test. Conversely start with the vector field on $w$ and obtain probability vectors on the support of $u'$. To see this, on the starting support approximate the given vector by a field on the entire candidate set. Initialize at the uniform vector. For a test with discrepancy above $\epsilon L$, change the offending coordinate by $\pm\epsilon$ times the test and project pointwise to the probability simplex. The starting measure has mass at most $L$, so integrated squared error decreases by at least $\epsilon^2 L$. It was at most $2L$. For fixed $\epsilon$ all possible resulting fields therefore have log count $o(L)$. Include the products of their coordinates with each test in the bounded linear comparison between $u,w$, and then use the $o(L)$ deletions to pass to $u'$. The same terminal field restricted to the other support has the desired discrepancies. Take a slow diagonal over fixed tolerances. The input lists are deterministic, including in the reverse direction.

For each resulting pair of coloured arrays write $a_i\le u'$ and $b_i\le w$ for the weights of the specified colour at slot $i$. Average the clipped comparison over §3's samples using (3). For any mixtures on other slots this gives
$$
 \sum a_i(B)D_i(B)\ \ge\ \sum b_i(B)\min(D_i(B),J)-o_J(L)
            \ \ge\ \sum b_i(B)D_i(B)-O(L/J)-o_J(L)
$$
by (7). Telescope from actual to fractional and let $J$ increase after the order limit. For each colour word the actual count is at least the fractional one up to $o(n^{d(F)})$. Summing over the finitely many words gives the total counts in (6). Thus all the inequalities are equalities up to those errors. In particular the uncoloured count has the claimed asymptotic. The orientation of the one-sided estimate is the same in both constructions of the linear comparison.

In the reverse direction the actual weights produced so far are colour probabilities. Colour the remaining blocks independently with these probabilities. The expected count agrees exactly because all edges in a description are distinct. A change at one block costs $O(n^{d(F)-t+\eta})$ by §3. The sum of squared differences over the blocks is $O(n^{2d(F)-t+2\eta})=o(n^{2d(F)})$, so revealing the colours successively gives concentration at the required scale. A union bound over the fixed list suffices for existence separately for each input field. This proves §1.

## 7. Consequences and limits

The four-cycle of [pair circuit](pair-circuit.md) satisfies (1). Two edges meet in at most $t-1$ and any three consist of a path on the four pair groups with three private sets and the core, giving $d=t+2$. The full $d$ is $t+1$. Thus (1)–(2) of that note hold on the whole design, and on the trimmed family the minimum over $k$ colours is asymptotic to the precise right side of its (2), by uniform independent colouring. This gives a second proof of its lower bound without the trace estimates. The path templates of [typical paths](typical-paths.md) also satisfy (1), by [design prefix §1](design-prefix.md).

The trimming lemma does not give a two-sided conclusion on the full host, nor does (6) apply to patterns having a subfamily of two or more blocks with $d\le t$. In particular a three-block configuration with $d=t$ may have extensions to a four-block target with $d=t+1$. The upper bound for one specified type after trimming does not dispose of those extensions. The argument needs a uniform labelled exact model or corresponding enumeration and linear test hypotheses.
