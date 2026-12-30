# Transport of joint sign laws through an actual matching

[PROOF, provisional hand draft for audit] In the half regime with $N=o(n^3)$ assume only $K_3^Y=o(1)$. Write $F,G,H$ for the projections on $XY,XZ,YZ$, $g=2G-1$, and $P_b:A_b\to B_b$ for the actual matching from rows to symbols at $b\in Y$. The two comparison tests needed here are [reverse words (6)](reverse-words.md).

## 1. Statement

Fix $k\ge1$. Sample $p_1,\ldots,p_k$ in $X$ by any joint law with each one-coordinate marginal bounded by $C/n$ for a fixed $C$. Draw $b$ uniformly **independently**, keeping only $b$ with $p_i\in A_b$ for all $i$, without renormalizing. Put $z_i=P_b p_i$. Then the laws of
$$
             (g(p_i,c))_{i\le k},\qquad (g(a,z_i))_{i\le k}       \tag{1}
$$
for uniform $c\in Z$ and $a\in X$, respectively, have the following relation.

* As subprobabilities restricted respectively to $c\notin B_b$ and $a\notin A_b$, the laws differ by $o(1)$ in total variation in mean over the retained sampling.
* On $c\in B_b$ and $a\in A_b$, they agree up to reversing **all** signs at once, with the same error convention.

In particular for even $k$,
$$
     \mathbb E_c\prod_{i=1}^k g(p_i,c)
        = \mathbb E_a\prod_{i=1}^k g(a,z_i)+o_{L^1}(1).            \tag{2}
$$
At $k=2$ this transports full ordinary Hamming distance between possibly highly correlated rows to the same distance between their matched symbol columns. There is also the dual version by interchanging $X,Z$. The law of $b$ may have conditional atoms $O(1/n)$ given the tuple, by domination. The estimates need no upper bound on the pair atoms among the $p_i$.

## 2. A restricted triangle count

Fix any set $S\subseteq Y$ independent of $b$. For a triangle
$$
          (a,s,t),\quad (r,b,t),\quad(r,s,c)
$$
with missing outer pairs use only representations with $s\in S$. At fixed $a,b$ let $d_{ab}(S)$ be their count. At fixed $b,c$ let $d'_{bc}(S)$ have the analogous meaning. Uniformly in the choice of $S$,
$$
 \begin{split}
 \mathbb E_{a,b}\big|d_{ab}(S)-1_{\{a\notin A_b\}}|S|/4\big| &=o(n),\\
 \mathbb E_{b,c}\big|d'_{bc}(S)-1_{\{c\notin B_b\}}|S|/4\big| &=o(n).
 \end{split}                                                       \tag{3}
$$
Indeed, apart from $o(n^3)$ triples in the unrestricted count, at a hole $a,b$ the internal labels are exactly $s$ with $F(a,s)H(b,P_s a)=1$. This follows by the three angle tests. At each $a$ the possible $P_s a$ for $s\in S$ are distinct. The cut estimate on $H$ replaces their count at $b$ by half the size of this fixed set up to $o(n)$ in mean over $b$, uniformly. The set has size $|S|/2+o(n)$ in mean over $a$ by the cut estimate on $F$. This proves the first line. The second follows by interchanging $X,Z$. Uniformity in $S$ in (3) means a uniform bound on the mean error for each fixed $S$, with $S$ not selected as a function of $b$.

## 3. Proof of the transport

For the row tuple take $S=\{s:p_i\in A_s\text{ for every }i\}$. By the one-coordinate marginal bounds, at the retained $b$, the expected number of triangles with $s\in S$ on which
$$
                         g(p_i,c)\ne g(a,z_i)
$$
for at least one $i$ is $o(n^2)$, averaging over tuple and $b$. Indeed for each $i$ drop all other restrictions except $p_i\in A_s\cap A_b$. The uniform count over triangles and one extra row in this event is $o(n^4)$ by the first comparison test of [reverse words (6)](reverse-words.md), and $(p_i,b)$ has atoms at most $C/n^2$.

For any pattern in $\{\pm1\}^k$, count its occurrences on the two ends of these same triangles. Their counts differ by $o(n^2)$ in mean by the preceding estimate. Apply (3) to replace each count by $n|S|/4$ times its corresponding restricted probability, at the same error cost. This is valid even for pattern sets depending on $b$ since (3) uses absolute errors before restricting the other coordinate. If $|S|\ge\delta n$ divide by the common factor. For smaller $S$ the original probability of retaining $b$ is at most $\delta$. Sum over the fixed number of patterns and then send $\delta$ to zero. This proves the first assertion.

On the real part pair $a$ with $c=P_b a$. The original angle at $b$ gives $g(p_i,c)=-g(a,z_i)$ except on $o(1)$ mass by the separate marginal bounds and a union bound. This proves the second assertion and (2). The arguments are uniform for every fixed $C,k$. They also show that (2) holds with any fixed additional bounded weight on the retained tuple and $b$ after taking the absolute discrepancy.

## 4. A uniform version after vertex deletion

For each fixed $k$, one may delete $o(n)$ rows so the mean discrepancy over the fresh $b$ is $o(1)$ **uniformly** over tuples of the remaining rows. Indeed, call a tuple bad when the sum of the two expected total variation errors exceeds a fixed $\epsilon>0$. Take a maximal family of bad tuples with disjoint vertex sets. If it has linear size on a subsequence, the uniform law on this family contradicts §1, since each individual coordinate has atoms $O(1/n)$. Thus deleting its union costs $o(n)$ rows and meets every bad tuple, including tuples with repeated coordinates. Diagonal selection gives the assertion for a vanishing tolerance, and even for every fixed $k$ on the same retained sets. The dual deletion works on symbols. This does not give a pointwise guarantee at a prescribed $b$.

## 5. Limitation

Taking many fixed coordinates jointly in (1) does not identify a single extension for the whole matching. In (3) the restriction to common internal labels can cost a small factor as the number of coordinates grows. In particular there is no assertion of active agreement, which would contradict [active gap](active-gap.md) when $N=O(n^2)$.

