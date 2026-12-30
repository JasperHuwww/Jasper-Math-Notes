# An integer pattern with all three pivot colours

[PROOF, provisional hand proof.] The construction uses [tagged pivots §§7–8](tagged-pivots.md). The auxiliary words only enter the central linear forms. Putting them in the projected positions as well would change the alternating pairings.

## 1. Target graph

Fix an odd $m$ divisible by three. For every $\epsilon>0$ there is a finite simple graph $J$, each edge assigned one pivot $d\in\{C,A,B\}$, with independence fraction at most $\Gamma_3(m)+\epsilon$. It has the following data.

* Each vertex carries a vertex of the integer box in tagged pivots §7. Every edge projects to an edge of the indicated colour. At every vertex the differences of the incident rows $r$ from its row are independent modulo each prime dividing $m$.
* Each vertex carries a distinct balanced word of common length $N$ in the three letters. At a $d$-edge the two words have the same set of positions of $d$. For each word take the three indicator vectors $a,b,c$ of **letters $C,A,B$ respectively**. The auxiliary projected input coefficients are
$$
                       I=a-c,\qquad J'=a-b .
$$
Use the three axis coefficients $I,-J',J'-I$ in the order $A,B,C$. At a $d$-edge make two more cells by exchanging the two non-$d$ axes across the ends, completing the $d$-axis by zero sum. These two completions have identical $d$-coefficient. On each axis the new coefficient for any such edge differs from all vertex coefficients and from all other new coefficients on that axis, modulo every prime dividing $m$.

For example, at a $C$-edge between words $x,y$ one obtains the new $C$-coefficient $c_x-b_y=c_y-b_x$. This is zero on $C$ positions and at every disagreement. At positions of agreement on either other letter it is $1$ or $-1$. The other cases are cyclic. The vertex coefficients identify the word, since the three digit values are distinct modulo every odd prime. Given one endpoint and this new coefficient at a specified pivot one can recover the other word.

## 2. A random list with many neighbours at each tag

Take $0<\eta<\epsilon/10$ sufficiently small. Use the base vertex set $X=J_{k,B}$ and the three kernels of tagged pivots (11) at excess $\eta$. Write $\gamma=\Gamma_3(m)$, and use $c_0>0$ for the bound in (11). It suffices to handle $\gamma+5\eta<1$, decreasing $\eta$ as necessary. The degrees used below before deletion have bounded mean depending only on $\eta,m,c_0$. Choose $k$ sufficiently large in terms of these constants as specified in §4 and then $B$ sufficiently large. Freeze $X$ before sending $N$ to infinity through multiples of three.

Let $H$ denote entropy in natural logarithms. Put
$$
  h_1=H(1/3,2/3),\quad h_2=H(2/3,1/6,1/6),
  \qquad h_1<\alpha<h_2<\log 3 .
$$
Take $M=\lfloor\exp(\alpha N)\rfloor$ independent samples $(x_i,w_i)$, uniform in $X$ and the balanced words, independently. Let $S_d(i)$ be the set of positions of letter $d$ in $w_i$. There are $L=\binom N{N/3}$ equiprobable tags per pivot. In this section a tag is a word subset, distinct from the integer tags inside $X$.

With probability tending to one the following hold.

1. For all $d,S,x$ the multiplicities $M_{d,S,x}$ are $(1+o(1))M/(L|X|)$ uniformly. This follows by the binomial tail bound since the mean grows exponentially.
2. Uniformly for every choice of subsets $A_{d,S}\subseteq X$, the sample fraction with $x_i\in\bigcap_d A_{d,S_d(i)}$ differs from its expectation under one uniform independent sample by at most $\eta/4$. The number of choices is at most $2^{3L|X|}$, so the union bound with the bounded independent sample tail applies.

Define symmetric substochastic kernels $K_d$ on indices by
$$
 K_d(i,j)=1_{S_d(i)=S_d(j)}\frac{P_d(x_i,x_j)}{2M/(L|X|)} .
$$
Each has zero diagonal. For large $N$ the mass sent to any subset of base labels is at most its $P_d$ mass. Write $K=(K_C+K_A+K_B)/3$. If an index subset $U$ has fraction at least $\gamma+3\eta$, let $A_{d,S}$ be the base labels of conditional sample fraction at least $t=\eta/6$ in $U$ within their respective classes $(d,S,x)$. At most $3tM$ indices of $U$ fail the three tests. By property 2, for a uniform balanced word, the mean uniform density in $X$ of the intersection of its three sets is at least $\gamma+2\eta$. Thus for at least fraction $\eta$ of words that intersection has density at least $\gamma+\eta$. Apply (11) on each such intersection, enlarge back separately to the three sets, and average. This gives
$$
          \frac1{3L}\sum_{d,S}\langle 1_{A_{d,S}},P_d 1_{A_{d,S}}\rangle
                                    \ge\eta c_0 .
$$
By property 1, each heavy class has at least $tM/(2L|X|)$ selected samples. Substitution in the kernel formula yields
$$
                  \langle 1_U,K1_U\rangle\ge t^2\eta c_0/8=:c_1 .   \tag{1}
$$
This avoids assuming that an arbitrary set of indices is independent of the words.

## 3. Sparse edges and collisions

Use a constant $C_0$ with $C_0c_1/2>\log 2+1$. On the good list event sample independently a Poisson number of edges of mean $C_0K_d(i,j)/3$ for each $i<j,d$, and otherwise output no edges. The probability that any subset of fraction at least $\gamma+3\eta$ is independent on a good list is at most $2^M\exp(-C_0c_1M/2)$. The expected number of indices involved in duplicate words is $O(M^2/\binom N{N/3,N/3,N/3})=o(M)$. Delete those indices. Parallel copies of an edge may be collapsed. Distinct words cannot share two different tags, since any two letters determine the third.

Here is the quantitative reason that unwanted coincidences of the matched axes can be removed. For a random ordered pair of independent words conditioned to have the same $d$ subset, the two remaining letters are independently balanced on its complement in the two words. Their agreement counts on each remaining letter concentrate at $N/6+o(N)$ by the hypergeometric variance bound, for example within $N^{2/3}$. Thus the matched coefficient has typical digit frequencies $(2/3,1/6,1/6)+o(1)$ in order $0,1,-1$. Conditional on its counts it is uniform among the corresponding strings by permutation symmetry. In particular any typical string has probability at most $\exp(-(h_2-o(1))N)$. A typical string cannot equal a balanced vertex string.

For clarity on the change of measure, an edge probability before conditioning on the list is bounded pointwise by $C_X L/M$ times its tag equality indicator, with $C_X$ fixed after §2. For two disjoint pairs, use the product of those bounds, ignoring the good list event. Each required tag equality has probability $1/L$ and the two pairs are independent before sampling the edges. Thus the expected number of atypical edges is $o(M)$ and the expected number of disjoint edge pairs of a common pivot with equal typical matched strings is
$$
                   O_X(M^2)\exp(-(h_2-o(1))N)=o(M).
$$
Two incident edges of the same pivot cannot collide after deletion of duplicate words by the recovery in §1. Delete endpoints of all atypical edges and disjoint collisions, with a total of $o(M)$ additional deletions in probability. No independence conditioned on the good list is needed in this estimate.

## 4. Incident directions

Conditional on a good list, the Poisson star at each index has mean at most $C_0$. Choose $D$ so that a Poisson variable of mean $C_0$ exceeds $D$ with probability below $\eta/100$. Conditional on its size the neighbours are independent draws from the normalized star intensity. To avoid a small denominator, count **ordered distinct edge occurrences** by the Poisson factorial moments. For a prime $p\mid m$ and $1\le j\le D$ the expected number at an index of ordered lists of $j$ incident occurrences with the last projected row difference in the span of the preceding ones modulo $p$ is at most
$$
                             C_0^j p^{j-1-k}.
$$
Indeed use the substochastic bound in §2 and the last assertion of tagged pivots §8 on the final draw. This estimate includes repetitions as distinct occurrences. Take $k$ so large that the sum over $p,j$ is below $\eta/100$. The choices here precede $B,N$. Markov and §3 now permit a realization with fewer than $\eta M$ total discarded vertices, removing high degree and defective stars as well. On the induced simple graph the independence fraction is at most $(\gamma+3\eta)/(1-\eta)\le\gamma+5\eta$ for small $\eta$. This proves §1.

## 5. Geometry of the projected positions

Use the three integer axis vectors $i,-j,j-i$ from tagged pivots §7, in order $A,B,C$. At a $d$-edge the changes of the two non-$d$ axes are equal. Their common value is $1/2$ times the row difference at $C$ and minus the row difference at $A$ or $B$, as follows by substituting $i=2u+v,\ j=u-v$ with the corresponding fixed tag. At $B$ explicitly, $\Delta v=-\Delta u$, $\Delta r=-\Delta u$ and $\Delta i=\Delta(j-i)=\Delta u$. **At $A$**, $\Delta v=0$ gives $\Delta(-j)=\Delta(j-i)=-\Delta u$. Form the two new cells by taking one non-$d$ axis from each endpoint and completing to zero sum. Their $d$ axes agree, literally over the integers. Their projected edge step is primitive by §1.

At any one vertex and any fixed ordinary axis, its occurrences are that vertex and one matched position for each incident edge of a different pivot. In those positions the second axis, choosing either of the remaining two consistently, changes from the vertex by plus or minus the common edge increment. Hence those second-axis vectors are affinely independent modulo every prime of $m$. For a newly matched axis there are just two positions with a primitive second-axis difference. These assertions are about the classes of equal **auxiliary** forms. Different classes may have the same projected position. This is harmless for interpolation within one class.
