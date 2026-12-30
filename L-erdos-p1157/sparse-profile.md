# Polynomial sparse supersaturation from weighted container records

[PROOF, provisional hand proof for independent audit] For a uniform Latin table the lower bound here works down to $C n^{-1/5}$, including the endpoint with a sufficiently large constant. It gives the sixth power up to a constant in every individual orientation. We give a direct proof of the required multihypergraph container step. In particular its constants are applied anew on each smaller ground set. One cannot infer polynomial parameter dependence for a container theorem from a fixed-accuracy formulation, as was attempted in [the old §12.17](attack-log.md).

## 1. Statement

There are absolute constants $K,c>0$ such that, for a uniform Latin table of order $n$ and $K n^{-1/5}\le\delta\le1$, except with probability at most $\exp(-c\delta n^2)$, every subset with at least $\delta n^2$ cells has at least
$$
                         c\delta^6 n^3                             \tag{1}
$$
four-sets on exactly seven vertices **in each prescribed orientation**. The orientation means two matched cells at a common label and both crossed cells, with all vertices distinct in their respective parts. Union over the at most $n^2$ sizes gives the estimate simultaneously at all such densities, with failure probability at most $\exp(-c' n^{9/5})$. Thus an independent mark in a typical Latin square has size $O(n^{9/5})$ even if only one orientation is forbidden. We claim no matching lower bound at this scale.

The argument also applies to the uniform Steiner triple system, using just its number of possible designs. For this application the assumption is
$$
       \delta\ge K(n^{-1/5}+\zeta_n),\qquad
       \zeta_n=\left(\log(n-2)-2-\frac{\log \#\mathrm{STS}(n)}{n(n-1)/6}\right)_+ .
                                                                    \tag{2}
$$
Here density is relative to the number of blocks and (1) counts the seven-vertex pattern with intersection graph $K_4$ minus one edge. The qualitative input $\zeta_n=o(1)$ follows from [Keevash, Theorem 2.2](https://arxiv.org/pdf/1504.02909#page=2). No estimate of $\zeta_n$ on the $n^{-1/5}$ scale is assumed.

We use the following common notation. The candidate triple space has size $T=n^3$ or $\binom n3$, the block count is $N=n^2$ or $n(n-1)/6$, and $b=T/N$. In particular $b\sim n$. The proof will work for any uniform family of these designs with
$$
                      \log\#\text{family}\ge N(\log b-2-\zeta).
$$
For all Latin squares take $\zeta=0$ by [short certificates §8](short-certificates.md). For another family require $\delta\ge K(n^{-1/5}+\zeta)$ as in (2). All constants below are independent of $n$.

## 2. A containment estimate

If $B$ consists of $s$ prescribed distinct triples, the random design $L$ obeys
$$
             \Pr(B\subseteq L)\le
             \exp(O(n^{3/2})+\zeta N)(e^2/b)^s.                  \tag{3}
$$
An inconsistent prescription has probability zero. For the other cases take the uniform conditional law on the completions in the family. For every covered graph pair $e$ write $p_e$ for the probabilities of its $b$ possible third points. There are $3N$ pairs, and the complete list of third points determines the design.

Assign the pairs independent uniform times in $[0,1]$ and expose their third points in decreasing order. Conditional on the times, only the first exposed pair of each actual block incurs entropy. The event that the current pair has not been determined by an earlier block is measurable from the past. On this event compare its conditional distribution with $p_e$ renormalized on the still possible choices, as in [sampled patterns (3)](sampled-patterns.md). Given the whole design and the time $t$ of $e$, the event has probability $t^2$. Given the event, any other candidate third point survives with probability $t^6$ when we check only that its two other pairs are uncovered. Indeed those pairs lie in two distinct actual blocks different from the block of $e$, giving six new times. It suffices to normalize on this superset of possible choices. By concavity of log, writing $a_e$ for the actual third point,
$$
 H(L\mid B\subseteq L)
 \le \frac13\sum_e H(p_e)+
    \sum_e \mathbb E\int_0^1 t^2
       \log\big(p_e(a_e)+(1-p_e(a_e))t^6\big)\,dt .
$$
Substitute $u=t^3$. For each of the $3s$ fixed pairs the contribution is zero. For any other pair it is at most $(\log b-2+O(b^{-1/2}))/3$ by the scalar bound of [short certificates §8](short-certificates.md) with $b$ symbols. Subtract the log family size to get (3). The error in (3) will be used **once**, even if many different stages of records are specified.

## 3. A finite shrinking lemma

Suppose an $r$-uniform multihypergraph on $M$ vertices has at least $dM$ edges counted with multiplicity, and the maximum multiplicity-weighted degrees of sets of size $j$ satisfy
$$
       \Delta_j\le A\tau^{j-1}d\qquad(1\le j\le r).
$$
Here $A\ge1$ is fixed, $d>0$, $0<\tau\le1$. For any independent set $I$ there is a record $S\subseteq I$ of size at most $C_{r,A}\tau M$ which determines a subset containing $I$ of size at most $(1-c_{r,A})M$, for some $c_{r,A}>0$. Fix all choices by deterministic orders. In fact the decoder need only answer membership queries at the positive vertices of one adaptive search using the record.

For $r=1$ discard the support, of size at least $M/A$. For $r\ge2$ construct an initially empty $(r-1)$-graph $G$ on the same vertices. In the original graph remove all edges through already queried vertices and all edges containing any $j$-set of current $G$-degree at least $\tau^j d$, $1\le j<r$. While fewer than $\eta M$ vertices have been queried and $|G|<\eta\tau dM$, at most
$$
           \eta M A d+
        \sum_{j=1}^{r-1}\frac{\binom{r-1}{j}|G|}{\tau^j d}
                         A\tau^{j-1}d
                  \le 2^{r-1} A\eta dM
$$
edges have been removed. Choose $\eta=2^{-r-2}/A$. Query a vertex of maximum remaining degree, at least $d/2$. If in $I$, put its whole remaining link into $G$, retaining multiplicities. Otherwise make no addition. Each new link raises a $j$-degree by at most $A\tau^j d$, so throughout $\Delta_j(G)\le(A+1)\tau^j d$. All positive answers together are at most $2|G|/d\le2(A+1)\tau M$ by the degree bound at $j=1$ for $G$.

If the edge threshold was reached in $G$, apply induction with $d'=\eta\tau d$ and $A'=(A+1)/\eta$. The same $I$ is independent in $G$. Otherwise there were at least $\eta M$ queries. For $\tau<\eta/(4(A+1))$ at least $\eta M/2$ of these were negative, so discard them. For larger $\tau$ simply record all of $I$, using that $|I|\le(1-1/A)M$ since every edge meets its complement. Record unions over recursive calls suffice, since any queried vertex is in $I$ exactly when it is in the union. This also applies to the branch that records all of $I$. Enlarging $C_{r,A}$ and decreasing $c_{r,A}$ over these finitely many alternatives proves the lemma.

## 4. Iteration with varying density

On the $T$ candidates take the 4-graph of distinct injective seven-vertex pattern copies. For a set $U$ of density $a=|U|/T$, with $a\ge K_0 n^{-1/5}$, its induced graph has at least $c_0 a^6 n^7$ edges. In the Latin case this follows by [independent profiles (2)](independent-profiles.md) with kernel $1_U$. In the Steiner case extend the indicator to all orders with zero on repeated points. Its mean is $6|U|/n^3=(1-O(1/n))a$, and the same inequality applies. In either case noninjective assignments cost at most $O(a n^6)$, since fixing one pattern edge gives $O(a n^3)$ choices and any coincidence not already excluded saves a further factor $n$. Divide by at most $7!$ to get the hypergraph count. Taking $K_0$ sufficiently large covers this loss even at the endpoint.

Extract a subgraph on $U$ with
$$
  |E|\ge d|U|,\quad \Delta_1\le A d,\quad
          d=c_2 a^5 n^4,\qquad \tau=d^{-1/3}.
$$
Indeed greedily add edges while forbidding vertices at degree $\lceil A_0d\rceil$. Until the edge target is reached at most $4|U|/A_0$ vertices are forbidden. For fixed $A_0\ge 16$ the remaining vertices still give more than the target number of edges by the preceding estimate, taking $c_2$ small and increasing $K_0$ if necessary. Choose $A$ sufficiently large. The other codegrees are bounded by $O(n^2),O(n),1$ for $j=2,3,4$ because any two edges span at least five vertices and any three span at least six. Since $d\gg n^3$, they are bounded by $A\tau^{j-1}d$ respectively. All choices of the subgraph are deterministic given $U$.

Start with all candidates and apply §3 repeatedly until the density drops below $\lambda\delta$, where $\lambda>0$ is a small fixed constant chosen in §6. Take $\delta\ge K n^{-1/5}$ with $K$ large enough. Each step shrinks the current set by a fixed factor. At density $a$ the additional record size is at most $C_3 a^{-2/3} n^{5/3}$. Thus the union record $S$ of a given independent $I$ has size at most
$$
                   s_* = C_4 \delta^{-2/3}n^{5/3},                \tag{4}
$$
and determines a container $C(S)$ of size at most $\lambda\delta T$ containing $I$. The constant in (4) can depend on $\lambda$. The union decodes because all membership queries are to the same $I$. At each step we may record just the new positive vertices, all from the current set.

## 5. From a small positive count to many weighted records

Fix $m=\lceil\delta N\rceil$ and a mark $A$ of size $m$ in the actual design. Put
$$
                    p=B_0\delta^{-5/3} n^{-1/3},                  \tag{5}
$$
with $B_0$ sufficiently large after $\lambda$ and $K$ sufficiently large after $B_0$, so $p\le1$ and $s_*\le\eta_0 pm$ for a small absolute $\eta_0>0$. Suppose $A$ has fewer than $c\delta^6 n^3$ copies. Sample its members independently with probability $p$. The expected number of sampled copies is at most $c p^4\delta^6 n^3\le 6c B_0^3 pm$ in the Latin case and at most $12c B_0^3 pm$ in either case for $n\ge2$. For sufficiently small $c$, with probability at least $3/4$ at most $pm/12$ sampled blocks need be removed to leave an independent $I$, by removing one per copy.

With probability $1-o(1)$, **every** $S$ of size at most $s_*$ in the sample whose container has $|A\cap C(S)|<m/2$ leaves more than $pm/12$ sampled vertices outside that container. Indeed for each fixed record require its vertices to be sampled, and test the independent sample on $A\setminus(C(S)\cup S)$ of size at least $m/3$. The failure probability is at most $p^{|S|}\exp(-c_3 pm)$ by the binomial lower tail. The sum of the weights over all prospective records in $A$ is at most
$$
            \sum_{j\le s_*}\binom mj p^j
                  \le \exp\big(O(\eta_0\log(2/\eta_0))pm\big)
$$
by the binomial theorem with a factor $\eta_0^j$ inserted. Choose $\eta_0$ small. The independent set left after the removals therefore has a record for which $|A\cap C(S)|\ge m/2$ with probability at least $1/2$. In particular a design with such a mark satisfies the deterministic inequality
$$
     \sum_{S\subseteq L:\, |S|\le s_*}
                  p^{|S|}1_{\{|L\cap C(S)|\ge m/2\}}\ge 1/2,       \tag{6}
$$
where only valid records are included. The inequality follows from the union bound on the probability that a given record was sampled. No union bound over the marks in $L$ occurs. The same proof, changing constants, allows replacing $m/2$ by $(1-\epsilon)m$ for any fixed $\epsilon>0$.

## 6. The weighted count at the endpoint

For each fixed valid $S$ in (6) take $l=\lfloor m/3\rfloor$. On the event in (6) choose $l$ more prescribed blocks of $C(S)$ outside $S$, possible since $s_*\le m/12$. Applying (3) once gives
$$
 \Pr(S\subseteq L,\ |L\cap C(S)|\ge m/2)
  \le \exp(O(n^{3/2})+\zeta N)(e^2/b)^{|S|}
          \left(\frac{e^3\lambda\delta T}{b l}\right)^l .          \tag{7}
$$
Fix $\lambda$ small enough to make the last power at most $\exp(-3m)$. Here $T=bN$.

It is important to count records by their successive available spaces. We claim
$$
               \sum_S (e^2p/b)^{|S|}
                    \le \exp(C_5\delta^{-2/3}n^{5/3}),             \tag{8}
$$
where $C_5$ may depend on the previously fixed $\lambda,B_0$. To see this, group steps by $2^i\lambda\delta\le a<2^{i+1}\lambda\delta$, $i\ge0$. There are at most a fixed number of steps in each band, by the shrinking factor. Given the previous newly recorded vertices, the current set is known by replaying the previous positive answers. For any valid sequence this replay agrees with the full record, since every past query in $I$ was recorded when first encountered. For $r=2^i\lambda\delta$ the weighted number of possibilities for the new records in one step is at most
$$
       \sum_{j\le D_r}\binom{\lfloor 2rT\rfloor}{j}(e^2p/b)^j,\qquad
                   D_r=C_6 r^{-2/3}n^{5/3}.
$$
The logarithm is $O(D_r(1+\log_+(rNp/D_r)))=O(D_r(1+i))$. Indeed insert $z^j$ with $z=\min(1,D_r/(2e^2 rNp))$ and use $(1+e^2pz/b)^{2rT}\le e^{D_r}$. By (5) the ratio inside the positive logarithm is at most a constant times $(r/\delta)^{5/3}$. Taking this upper bound conditionally at every stage and summing the log costs gives (8) by $\sum_{i\ge0}(1+i)2^{-2i/3}<\infty$. One may pad each band by empty steps to its fixed bound. This proof allows a record set to occur more than once in the counting upper bound. Only new positives are charged at each step, so the weights still multiply correctly.

Now (6)–(8) bound the probability of a violating mark by
$$
         2\exp\big(-3m+O(n^{3/2})+\zeta N+C_5\delta^{-2/3} n^{5/3}\big).
$$
The ratio of the last term to $m$ is $O(C_5 (n\delta^5)^{-1/3})$. By increasing $K$ this is at most one, and the two other costs are also absorbed. This finishes (1) and (2). For marks larger than $m$ use monotonicity, and for Latin tables sum the three exceptional probabilities.

## 7. A deterministic consequence and a counting extension

The conclusion of §5 does not use (3) or completion of the partial table to a design. For every fixed $\lambda,\epsilon>0$ the small-count hypothesis with sufficiently small $c$ forces a record of at most $O_{\epsilon,\lambda}(\delta^{-2/3}n^{5/3})$ of the actual blocks, giving a candidate set of at most $\lambda\delta T$ containing all but $\epsilon m$ of the mark. The construction only reads this record. In particular the ambient sparse lower bound is used before the random-design assumption enters.

More quantitatively let $\mathcal A$ be a family of candidate sets of size $m=\lceil\delta N\rceil$ with the scarce-count property, whether or not they are linear. For each fixed $R>0$ we can choose $K,c$ so that
$$
               |\mathcal A|\le e^{-Rm}\binom{T}{m},\qquad
                       \delta\ge K n^{-1/5}.
$$
Indeed use a uniform $m$-subset of the candidate space in (6). Containment in (7) now costs at most $(m/T)^{|S|+l}$ by sampling without replacement. This only reduces the record weight, while the last power can be made $\le \exp(-(R+3)m)$ by decreasing $\lambda$. In fact it is at most $(4e\lambda\delta)^l$. Thus when $\delta\to0$, keeping any fixed $1-\epsilon$ in §5 and using $l=\lfloor(1-2\epsilon)m\rfloor$ with $s_*\le\epsilon m$, the bound improves to
$$
                 |\mathcal A|\le
           \exp\big(-(1-2\epsilon)m\log(1/\delta)+O_{\epsilon}(m)\big)
                                     \binom{T}{m}.
$$
Here $0<\epsilon<1/4$ is fixed, and the count threshold and the lower density constant can depend on it. The resulting count does not exclude even one exceptional deterministic table.
