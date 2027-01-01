# Random order and sharp uncoloured counts down to the block scale

[PROOF, provisional, high priority independent review] Uses the total design enumeration cited in [design entropy §3](design-entropy.md). No local extension probabilities are assumed. This argument includes some patterns outside [trimmed designs (1)](trimmed-designs.md). Its new conclusion there is **uncoloured**. It does not assert that every colouring behaves as in an independent-label model at the block scale.

## 1. Statement

Fix $r>t\ge2$ and let $n$ run through admissible orders. Put $\ell=r-t$, $q=\binom rt$, $M=\binom nt/q$, $U=\binom nr$, $D=U/M$, $w_B=1/D$. For a finite simple $r$-graph $F$ without isolated vertices use the injective labelled count $T_F$ and $d(F)=v(F)-\ell |F|$ of [trimmed designs §1](trimmed-designs.md). In this note suppose that
$$
             d(H)\ge t\qquad(\varnothing\ne H\subseteq F).           \tag{1}
$$
This allows equality also on multi-edge patterns. We separately require that distinct edges intersect in at most $t-1$ vertices. For families failing this packing requirement there are no actual copies.

For any fixed finite list of such patterns, with high probability a uniform labelled $S(t,r,n)$ has a common subfamily $A$ missing $o(M)$ blocks in which
$$
              T_F(A)=(1+o(1)) W_F,\qquad
              W_F=(n)_{v(F)}D^{-|F|}=\Theta(n^{d(F)}).              \tag{2}
$$
Here $A$ denotes its indicator, and $W_\varnothing=1$. The upper estimates can be obtained on a suitable trimming. The lower estimates then persist after **any** further $o(M)$ deletions, uniformly for each prescribed vanishing deletion fraction. In particular every lower estimate applies on the original design. No matching upper tail on the original design is claimed.

Any finite list may also include patterns with a nonempty subpattern $H$ of $d(H)<t$, requiring their complete absence on the trimming. Indeed the unordered disjoint-copy count in [trimmed designs §2](trimmed-designs.md) applies. Explicitly, a maximal family of copies of $H$ using disjoint sets of blocks has $b=o(M)$ members with high probability. Otherwise the unordered list of $b=\Omega(M)$ copies costs at most $b((v(H)-t)\log n+O(1))$ in log count. The remaining $M-b|H|$ blocks cost at most $(M-b|H|)\ell\log n+O(M)$. This contradicts typicality by the saving of order $M\log n$ relative to enumeration. Delete the blocks in that maximal family.

## 2. A comparison for bounded tests of the next block

Use any family $\mathcal A$ of full designs with log cardinality at least the log total minus $o(M)$, and sample a uniform member followed by a uniform permutation $B_1,\ldots,B_M$ of its blocks. Before step $j+1$ write $\mathcal V_j$ for all candidate blocks none of whose $t$-sets has been covered by the first $j$ blocks. Let $Q_j$ be the uniform law on $\mathcal V_j$. It is defined on all actual histories. Optionally reveal an auxiliary finite random variable $Z$ of entropy $o(M)$ at the outset, even if it depends on the entire ordered design. Let $P_j$ be the true next-block law conditional on the prefix and $Z$. Then
$$
     \sum_{j=0}^{M-1}\mathbb E\,D_{\rm KL}(P_j\Vert Q_j)=o(M),
        \qquad
     \sum_j\mathbb E\,\|P_j-Q_j\|_{\rm TV}=o(M).                     \tag{3}
$$
By the chain rule the first sum is $\sum_j\mathbb E\log|\mathcal V_j|$ minus the entropy of the ordered design conditional on $Z$. The latter is at least
$$
      \log|\mathcal A|+\log(M!)-H(Z)
                  = M\log U-qM+o(M)
$$
by Keevash's enumeration as cited in design entropy. For the first term fix the full design before averaging over the permutation. Except for $O(U/n)$ candidates, the $q$ different $t$-sets in a candidate are covered by $q$ distinct actual blocks. An exception meets some actual block in at least $t+1$ points, giving the stated bound by $O(M n^{r-t-1})$. For an ordinary candidate the chance of availability is $(M-j)_q/(M)_q\le(1-j/M)^q$. Jensen gives
$$
  \sum_j\mathbb E\log|\mathcal V_j|
       \le M\log U+\sum_{j=0}^{M-1}\log((1-j/M)^q+C/n)
       \le M\log U-qM+o(M).
$$
For the last inequality bound the average by the integral of the increasing function $\log(x^q+C/n)$ on $[0,1]$ plus $O(\log n/M)$, and use domination by $q|\log x|+O(1)$. This proves the first part of (3) and Pinsker with Cauchy gives the second. In particular any predictable tests in $[0,J]$ for fixed $J$ have total expectation discrepancy $o_J(M)$, also if used only on a fixed prefix.

We will use for $Z$ the vector of positions retained in a prescribed subfamily of the design, chosen before the random ordering and missing at most $\epsilon_n M$ blocks, $\epsilon_n\to0$. Its entropy is at most $\log\sum_{b\le\epsilon_n M}\binom Mb=o(M)$. No vertex or block identities have to be supplied in this signal. The past plus $Z$ gives the retained past. We will not condition the reference sampling on a successful completion of the design.

## 3. Upper bounds by capping the number of copies through a block

Induct over a finite list closed under nonempty subpatterns, always retaining the previous upper estimates under further deletion. The assertion for one edge is immediate. Suppose $h=|F|\ge2$. A prescribed subfamily $A$ missing $o(M)$ blocks already satisfies $T_{F-i}(A)\le(1+o(1))W_{F-i}$ for each slot $i$. Use a deterministic choice where necessary. Put $s=W_F/M$, bounded below by a positive constant under (1).

Fix $J>0$. We first bound the size of **every** list of distinct labelled copies of $F$ in $A$ using each block at most $Js$ times over all slots. With high probability this size is at most $(1+o_J(1))W_F$ where the error tends to zero with $n$ at fixed $J$. To prove it, suppose along a subsequence a positive fraction of designs violates the bound by some fixed factor $1+\epsilon$. Restrict $\mathcal A$ to these designs satisfying the previous hypotheses. Its log cost is $o(M)$. Choose one violating list for each design before the random ordering. Use $Z$ as in §2 for $A$.

Fix $0<a<1/q$, put $m=\lfloor aM\rfloor$, and let $A_j$ be the retained part of the first $j$ blocks. For each candidate $B$ define the predictable function
$$
      X_j(B)=\sum_{i\in F}\#\{\varphi:\ \varphi(i)=B,\
                    \varphi(F\setminus\{i\})\subseteq A_j\},
$$
where the assignments are injective. The number of listed copies entirely in the prefix is bounded by the sum of $\min(X_j(B_{j+1}),Js)$ for $0\le j<m$, charging the last block of each copy. Its expectation is the list size averaged over designs times $(m)_h/(M)_h$. By (3), the expected capped sum is at most
$$
            \sum_{j<m}\mathbb E\,\mathbb E_{Q_j}X_j+o_J(W_F).         \tag{4}
$$
Indeed use tests divided by $s$. At each step $|\mathcal V_j|\ge U-jqD\ge U(1-qa)$. Given an embedding of $F-i$, the number of unrestricted extensions of the new vertices is the falling factorial
$$
             c_i=(n-v(F-i))_{v(F)-v(F-i)} .
$$
Thus the average of $X_j$ over **all** candidates is $\sum_i c_i T_{F-i}(A_j)/U$. Moreover
$$
     \mathbb E[T_{F-i}(A_j)\mid\text{full design}]
          =\frac{(j)_{h-1}}{(M)_{h-1}}T_{F-i}(A),\qquad
     c_i W_{F-i}/U = W_F/M=s .
$$
Using $\sum_{j<m}h(j)_{h-1}=(m)_h$, (4) is at most
$$
              \frac{1+o(1)}{1-qa}\frac{(m)_h}{(M)_h}W_F+o_J(W_F).
$$
Take $a$ fixed small enough that $1/(1-qa)<1+\epsilon$. This contradicts the expected number from the violating list. The argument conditions on an entire class of bad designs only, with the original uniform ordering retained.

Choose a maximal list with the cap $\lfloor Js\rfloor$ and delete each block attaining that cap. At most $h(1+o(1))W_F/\lfloor Js\rfloor=O_h(M/J)$ blocks are deleted for sufficiently large $J$. By maximality all copies surviving the deletion belong to the list. Taking $J\to\infty$ sufficiently slowly gives the uncoloured upper estimate on a subfamily still missing $o(M)$ blocks. Repeat for finitely many stages. This proof includes $d(F)=t$ and does not assume a bounded original degree.

## 4. A reference second moment for the lower bound

Now augment the family for the **upper bound only**. For each target $F$ and $i$ form all quotients $H$ of two copies of $F$ identified on the entire edge $i$, with arbitrary bijection there, and possibly further identifications between the two sides. There are no within-side coincidences. Merge equal edges. If $b$ additional vertices and $p$ additional edges are identified, then
$$
                     d(H)=2d(F)-t-b+\ell p\le2d(F)-t .
$$
Indeed the $p$ further equal edges on the first side together with $i$ use at least $\ell p$ vertices outside $i$ by (1), and these must be identified. Delete edge $i$ from the simple quotient and discard isolated vertices, obtaining $H^-$ and $z=v(H)-v(H^-)$ isolated positions. For each $H^-$ use §3 and its subpattern closure when applicable, or ensure absence by §1 or the packing requirement. This calls for finitely many upper bounds independent of any lower bounds. Denote the common resulting subfamily by $A$, allowing further $o(M)$ deletions.

Uniformly for the retained past, we have
$$
                          \frac1U\sum_B X_j(B)^2=O_F(s^2).            \tag{5}
$$
Use the square of a sum bound with factor $h$ to treat each slot separately. In the square for one slot, each possible coincidence pattern has total count over $B$ at most $n^z T_{H^-}(A)$ up to a bounded factor. The identified block need not belong to $A$. With $U=\Theta(n^r)$ the contribution after averaging is zero or
$$
                O(n^{z+d(H^-)-r})=O(n^{d(H)-t})
                     =O(n^{2d(F)-2t})=O(s^2).
$$
The exponent inequality in the middle is understood as an upper estimate. There is no need for a saving on coincident copies when proving this bounded moment. This distinction matters at $d(F)=t$.

## 5. Lower bounds by the same last-block test

Fix a deterministic choice of a retained subfamily $A$ satisfying the upper requirements of §4 and missing $o(M)$ blocks. If a positive fraction of designs permit a violation by a fixed factor even after a further prescribed $o(M)$ deletion budget, select such a witness subfamily for each violating design, still denoted by $A$. Restrict to that family as in §3. Induct on the target size for the lower bounds, so every $F-i$ has at least $(1-o(1))W_{F-i}$ copies in $A$, with finitely many earlier high-probability requirements imposed. Equivalently require at each stage the lower bound for all subfamilies contained in the common upper trimming and missing at most a fixed vanishing fraction of the full host. Single edges give the base case.

Use the same $m,j,X_j,Z$ as in §3. All copies in $A_m$ are counted by the last-block sums on retained steps. Replacing the sum by the capped one on **all** steps gives a lower bound for $T_F(A_m)$ after subtracting at most $Js\cdot o(M)=o_J(W_F)$ for discarded positions. Apply (3) to the capped function divided by $s$. Its reference expectation differs from the uncapped one by at most $O(s/J)/(1-qa)$ per step by (5).

For the uncapped reference expectation retain the availability indicator and use denominator $U$ for a lower bound. Conditional on the full design, fix an injective assignment with the $h-1$ earlier blocks in $A$. Its new candidate intersects each such block in at most $t-1$ points. Thus none of the at most $q$ actual covering blocks of its $t$-sets is among those $h-1$ blocks. Conditional on the earlier blocks lying in the first $j$ positions, its chance of availability is at least
$$
               1-q\,\frac{j-(h-1)}{M-(h-1)}\ \ge\ 1-qa-o(1)
$$
for $h-1\le j<m$. This calculation averages over the original uniform permutation **without** fixing the auxiliary signal. The signal has already been used in (3) to make the tests predictable. For smaller $j$ the earlier count is zero. Using the extension numbers and summation of §3 now gives
$$
 \frac{(m)_h}{(M)_h}\,\mathbb E T_F(A)
 \ \ge\ (1-qa-o(1))\frac{(m)_h}{(M)_h}W_F
                 - O_F\!\left(\frac{a}{J(1-qa)}\right)W_F-o_J(W_F).
$$
For a proposed fixed deficit choose $a>0$ small first, then $J$ large at this fixed $a$, then $n$ large. This contradicts the deficit. The induction proves (2) and the further deletion assertion. For lower bounds on any near-full subset of the original design, intersect it with the upper trimming and use the combined vanishing deletion budget.

## 6. Four-block consequences

Take all isomorphism types of four distinct blocks spanning at most $4\ell+t+1$. Discard nonpackings. On a common trimming all types with a subpattern of $d<t$ are absent. Those with $d=t$ contribute $O(n^t)$ in total, and the total remaining count divided by $n^{t+1}$ tends in probability to
$$
  C_{r,t}=(\ell !)^{4}
     \sum_F \frac1{|\operatorname{Aut}(F)|},                          \tag{6}
$$
where the sum is over packing types satisfying (1) with $d(F)=t+1$. The sum includes types with three-block subpatterns having $d=t$. Automorphisms act on the union of vertices. The formula uses $(n)_{v(F)}D^{-4}/n^{t+1}\to(\ell!)^4$.

For $t\ge3$, [pair circuit (2)](pair-circuit.md) and its proof applied on the common trimming give, for each fixed $k$, the following bounds on the minimum monochromatic count on it:
$$
 \left(\frac{\ell^4}{128(t-3)!}\,k^{-3}-o(1)\right)n^{t+1}
 \ \le\ M_k(A)\ \le\
             \left(C_{r,t} k^{-3}+o(1)\right)n^{t+1}.                 \tag{7}
$$
For the lower bound use a blank colour for deleted blocks in the original host and apply the subset bound separately to each retained colour. For the upper bound use independent uniform colours on the retained blocks. Thus the dependence on the palette is of order $k^{-3}$, with constants independent of $k$ in the order of limits $n$ first. The same lower bound applies to the whole design. At $t=2$ [palette powers](palette-powers.md) instead gives an extra negative power at large $k$ even on the full typical host, using its own hypotheses and proof.

The proof above recovers uncoloured sharpness after trimming. It does not permit revealing a full arbitrary colouring as $Z$, as that can cost order $M$ entropy. In particular the uncoloured result at $d=t$ must be kept separate from the colour transfer in trimmed designs.

## 7. A shorter proof of the colour transfer above the block scale

The uncoloured upper estimate of §3 alone gives an alternative to [trimmed designs §§2–5](trimmed-designs.md). This version needs no uniform bound at arbitrary prescribed pins. It uses the elementary absence argument in §1. We also need the bounded linear test conclusion in design entropy, or the direct consequence of (3) given below.

Fix a finite list with $d(J)\ge t+1$ on every subpattern of size at least two. For each $F$ of size at least two form all simple unions $H$ of two copies sharing at least one edge, allowing any further coincidences across the two copies. For each such union and every subfamily, use §3 for packings obeying (1), the common deletion in §1 if any nonempty subpattern violates (1), and automatic absence for nonpackings. Include the single patterns as well. Write $a$ for the remaining indicator and $\lambda=a+w$. We have simultaneously
$$
                          T_H(\lambda)=O(n^{d(H)}).                   \tag{8}
$$
In the product expansion, first count the actual subfamily $R$ in $O(n^{d(R)})$, or omit the term if none occurs. Summing the additional vertices against $w$ in each remaining slot contributes at most $O(n^{d(H)-d(R)})$, including the case $R=\varnothing$.

If the two copies share $j\ge1$ edges and $b$ vertices then $d(H)=2d(F)-(b-\ell j)$. The subpattern condition gives $b-\ell j\ge t$, and gives at least $t+1$ when $j\ge2$. For the same normalized completion $D_i$ and samples as in trimmed designs §3, with arbitrary arrays bounded by $\lambda$ and $L=n^t$, this proves
$$
   L^{-1}\sum_B\lambda_B D_i(B)^2=O(1),\qquad
   L^{-1}\sum_B\lambda_B\operatorname{Var}(\widehat D_i(B))=o(1).
                                                                        \tag{9}
$$
Indeed in both sums the multiplier from the two normalizations and the outside average is $n^{t-2d(F)}$. The first sum shares the pinned block. Every nonzero term in the upper variance expansion also shares at least one other block, from a shared sample index. This costs a factor at most $(2L/m)^{|I|}$ for the exact nonempty set $I$ of shared indices. Here $m=\lceil L n^{-1/(4k_0)}\rceil$ and the largest pattern size is $k_0$. Thus the index factor is at most $n^{1/4}$ times a constant and the saving $1/n$ suffices. Shared indices pay one block weight. Additional equal block values cause no problem since $\lambda_B^2\le2\lambda_B$. Classify vertex coincidences before using (8), allowing permutations at the shared edges. Only boundedly many quotients occur.

Use the same deterministic list of all sampled tests clipped at $J$ and divided by $J$. By (9), Cauchy, and the bound on the mass of $\lambda$, their expectations after multiplying back by $J$ approximate $D_i$ in $L^1(\lambda/L)$ up to $O(1/J)+o(1)$. Now the simplex iteration and telescoping of trimmed designs §6 apply in **both** directions with absolute error. In the reverse direction, for independent rounding on the actual blocks, bound the sum of squared bounded differences by $O(n^{2d(F)-t})$ from the first inequality of (9), applied to the uncoloured arrays. This proves the claimed transfer. It also works simultaneously for $\exp(o(M))$ prescribed masks of modulus at most one on injective assignments, by using their absolute values for domination, clipping on both sides, and bounded-difference concentration for independent rounding. For the latter the exponent is $\Omega(M)$ at each fixed tolerance, since the total squared difference bound is independent of the masks. The same trimmings work as before.

For completeness, (3) implies the bounded linear tests used in this argument. For a fixed tolerance consider any family of $\exp(o(M))$ deterministic tests on candidate blocks of modulus at most one. If a positive fraction of designs violates one of them, select one signed test giving the positive discrepancy on an $\exp(-o(M))$ fraction of designs by pigeonholing. Order such a design uniformly. The true next test value averaged over the first $\lfloor aM\rfloor$ positions in expectation equals the full-design test mean averaged over that family. At each such history the uniform available test mean differs from the unrestricted uniform candidate mean by at most $2qa$ since at most a $qa$ fraction is unavailable. Equation (3) gives an additional $o(1)$ in the average at each fixed $a>0$. Choosing $2qa$ smaller than the discrepancy is a contradiction. This argument supplies the linear test property, without the explicit exponent of design entropy (1).

In particular, for a proof of (2) in [residual palettes](residual-palettes.md), §§1–3 and this section suffice for the probabilistic inputs. The uncoloured lower proof in §§4–5 remains needed for the separate critical-pattern and rooted distribution claims.
