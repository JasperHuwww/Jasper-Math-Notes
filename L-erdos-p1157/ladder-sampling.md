# Arbitrary marks after sampling and a sparse obstruction

[PROOF, provisional hand proof] The deterministic input is [clean ladders](clean-ladders.md). One consequence below is an actual witness criterion for a dense table tested on a small sample. Another is a limitation of proof abundance alone, on systems of order $n^{5/3}$ without any witnesses. The latter does not require the metric inverse results.

## 1. Uniform recovery of a dense relation on an arbitrary fixed host

Let $\mathcal H\subseteq X\times Y\times Z$ be any host, $|X|,|Y|,|Z|\le n$, $M=|\mathcal H|$. In particular $M=n^3$ is allowed. Independently sample each entry with probability $p$, obtaining $D$, and put $s=pM$. Fix $k\ge3$, $L=4k-1$, and $b=C_k n^{3/2+1/k}$ rounded up, using the bound in clean ladders §1. Suppose $s/b\to\infty$.

With probability tending to one, **simultaneously for all partial Latin marks** $E\subseteq D$, even adaptively chosen, the following holds. Define $V(E)$ to be the set of host entries completed by a clean ladder of length $4k$ whose other $L$ entries belong to $E$. Membership of the completed entry in $E$ is not required. Then
$$
                 \frac{|V(E)|}{M} \ge \frac{|E|}s-o(1).             \tag{1}
$$
In fact a single $B\subseteq E$, $|B|\le b$, suffices in place of $E$ on the left. The error is absolute. For fixed error $\epsilon>0$ it suffices to have $s/b$ larger than a suitable constant.

Indeed take the greedy subtable $B$ of clean ladders §1 in $E$, so $E\setminus B\subseteq V(B)$. For any fixed candidate $B$ condition only on $B\subseteq D$. Outside $B$, membership in $D$ remains independent with the original law. Hence
$$
  |(V(B)\setminus B)\cap D| \le p |V(B)|+ t s
$$
except with conditional probability at most $\exp(-t^2s/3)$ for $0<t\le1$ by the elementary binomial upper tail. Summing the probabilities of inclusion of all candidate seeds costs at most
$$
      \sum_{j\le b}\binom Mj p^j
           \le (b+1)(e s/b)^b \qquad (s\ge b).
$$
Choose $t$ with $t^2s/3$ larger than the log of this last bound by a diverging amount. One can take $t=o(1)$ under the stated growth, and (1) follows with error $t+b/s$. No factor $\log n$ is needed on $b$.

With word cost $\le L$ instead of clean completions, arbitrary marks need not be partial Latin. Use the arbitrary-list bound of clean ladders §1 and take the deterministic word closure of a seed in the same union bound. Moreover (1) with clean completions holds for any $r$ with $\sqrt{1+r}\,b=o(s)$ even when each entry of the mark needs a completion avoiding a private list of at most $r$ other vertices, **provided the lists on all host entries are fixed before sampling**. Use these lists in the definition of $V$ and in the greedy test.

## 2. A test of scarce actual hits from few observed entries

Suppose now that the host itself is a dense partial Latin table, $M\ge\delta n^2$. Take $s\gg n^{3/2+1/k}$ with diverging ratio. A high-probability implication for **every** fixed positive-proportion mark of the sample is as follows. Suppose the marked entries admit labels $X_x,Y_y,Z_z$ in any group with a bi-invariant distance, one-separated within each part, with
$$
                      d(X_xY_y Z_z,1)\le 10^{-15}/L .
$$
Here the labels are on the ambient vertices, or on all vertices used by the mark. Then the original host has $\omega(n^2)$ actual four-entry configurations on at most seven vertices. Indeed by (1) the same assignment satisfies the equations to tolerance $10^{-15}$ on a positive proportion of the original host. Each target vertex occurs in the other slots of a clean ladder. Apply [bounded kernel](bounded-kernel.md) with $X_xY_y$ compared to $Z_z^{-1}$. This last inference has the same external dependencies as that note. Equivalently, on sequences with only $O(n^2)$ witnesses the largest such fraction of the sample tends to zero in probability, even with no bound on the complexity or the choice of metric group.

Here a positive proportion refers to a positive constant times $s$, equivalently a positive proportion of $D$ with high probability. The labels can be chosen **after** the sample. This is a sufficient criterion requiring a separated assignment, not a way to construct one. The configurations are in the original host. No assumption on their survival in the sample enters.

## 3. Free systems proving densely many words

There exist partial Latin tables $T$ of size $\Theta(n^{5/3})$ with **no** four distinct entries on at most seven vertices, and with the following simultaneous property. Every $E\subseteq T$ has at least
$$
              \left(c_0 |E|/|T|-o(1)\right)n^3                    \tag{2}
$$
distinct triples with a clean **27-slot** word proof from $E$, for an absolute $c_0>0$. They can all be required to have all three pairs absent in $T$. In particular every fixed positive fraction of the table forces $\Omega(n^2)$ distinct same-part letter pairs at word distance at most 54 on **each** part, by Cauchy over the opposite two letters. The pairs include a matching of size $\Omega(n)$ per part.

Take the complete product on $n$ letters per part and $p=c n^{-4/3}$. Now $s=c n^{5/3}$ and $k=7$ works in (1). Expected conflicting pairs of distinct entries sharing two vertices number $O(n^4 p^2)=O(c^2 n^{4/3})$. Expected four-sets using at most seven vertices number $O(n^7p^4)=O(c^4 n^{5/3})$, by the bounded number of abstract patterns. Fix $c$ small. With positive probability (1) holds, $s/2\le |D|\le2s$, and both types of conflicts together number at most $s/4$, by Markov. Delete an entry from each conflict, leaving $|T|\ge s/4$. Equation (1) gives (2) with $c_0=1/4$. The triples touching any occupied pair of $T$ number at most $3n|T|=o(n^3)$. For the pair consequence, each pair of letters occurs at most $n^2$ times when summing over the other two positions. A dense graph contains a linear matching by greedy selection.

There is also a version with many entry-disjoint proofs. Fix $0<\alpha<1/42$, put $a=\lfloor n^\alpha\rfloor$, and sample each host entry with probability $p$ as above, assigning a sampled entry to a uniform one of $a$ bins independently. The law of each bin has parameter $p/a$ and $s/a\gg n^{3/2+1/7}$ with a polynomial margin. The exponential bound in §1 applies simultaneously to all bins by a union bound, with $o(1)$ error. Use the same deletion. For every $E\subseteq T$ with $|E|\ge\delta |T|$, apply (1) separately in the bins and sum. There are at least $(\delta/4-o(1))a n^3$ incidences of a completed word with a bin. Consequently $\gg_\delta n^3$ words, still with all three pairs absent, have $\gg_\delta n^\alpha$ proofs each using disjoint sets of actual entries. Each proof is internally injective. The same argument for any fixed $k>6$ allows all $\alpha<1/6-1/k$ with $4k-1$ slots.

## 4. Boundary of the sampling method

At $s=n^{3/2}$ in the complete product the conclusion (1) with any fixed word length need not hold. Indeed for any fixed length $L$, with high probability one can discard $o(s)$ entries to get a partial Latin mark. The expected number of pairs sharing two positions is $O(n^4p^2)=O(n)$. Every word proof implies an integral representation. After combining repeated entries, every vertex outside the target occurring in its nonzero support has degree at least two, and each target vertex occurs. For $1\le j\le L$ support entries, there are at most $(3j+3)/2$ vertices including the target. There are $O_L(n^{(3j+3)/2})$ possible incidence patterns with names, each using $j$ distinct sampled entries. With $p=n^{-3/2}$ the expected number of provable targets is $O_L(n^{3/2})=o(n^3)$. Deleting more entries cannot increase this number. In particular $3/2$ is the limiting sampling exponent for bounded lengths allowed to depend on a fixed power margin.

Statements (2) and §4 concern sparse tables. They do not address whether a positive-density free sequence exists, nor the frequency of short proofs at three-owner targets in these sparse examples.
