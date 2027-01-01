# Deterministic supersaturation by projecting all neighbours of a block together

[PROOF, provisional, high priority independent review] For every partial Steiner system, at fixed parameters. This is a direct adaptation of [Gishboliner–Solymosi, Theorem 1.1 and Lemma 2.1](https://arxiv.org/pdf/2606.25931#page=2) and the one-edge deletion argument of [many.tex, Proposition on projections](many.tex). Their theorem concerns linear systems. At $t>2$ it pays to put the neighbours through all $(t-1)$-sets of a block into a **single** projection. The projection can have repeated edges. This does not require the entropy analysis or typicality assumptions.

**Scope update.** For $3\le k\le t+1$, [shadow simplex](shadow-simplex.md) already gives arbitrary fixed palettes at any fixed positive density by the published removal argument. The entries below in that range are only explicit estimates. For the uniform version including additional boundary palettes see [old points](old-points.md).

## 1. Finite inequality

Let $r>t\ge2$ and let $H$ be a partial $S(t,r,n)$ on $n\ge r$ points. Put
$$
 \ell=r-t,\qquad s=\ell+1,\qquad B=\binom r{t-1},\qquad
 d=\frac{|H|\binom rt}{\binom nt}.
$$
For $k\ge3$ let $N_k(H)$ count unordered sets of $k$ distinct blocks spanning at most $k\ell+t+1$ points. Write $u_k=(k-2)/(\ell(k-2)+1)$ and $h=\min(k,1+(r-1)B)$. Then
$$
 \boxed{\quad hN_k(H)\ge
     |H|\left[B\left(\frac{(n-t+1)d}{s}-1\right)
                    -\max\{(n-r)u_k,k-2\}\right].\quad}              \tag{1}
$$
In particular at fixed $k$ a fixed excess in $d$ above $s u_k/B$ gives $\Omega_{r,t,k,\epsilon}(n^{t+1})$ distinct witnesses. For a fixed number $p$ of colours, the strict condition
$$
                  p<\frac{B}{s}\left(\ell+\frac1{k-2}\right)         \tag{2}
$$
suffices for monochromatic supersaturation in **every** partial system of sufficiently high coverage. Use the most frequent colour. The blocks need not have a common $(t-2)$-set. No statement about that extra restriction follows here.

## 2. Proof including repeated projections

We use the following version of the component lemma. For a finite list of $s$-sets on $v$ points, counted with multiplicity, if the length exceeds $\max\{u_k v,k-2\}$ there are $k-1$ distinct entries spanning at most $\ell(k-1)+1$ points. Indeed a connected component of at least $k-1$ entries suffices, by starting with any entry and adding intersecting ones. All other components have size at most $k-2$. Order the nonempty components by nonincreasing ratio of entries to used vertices. Take the first component whose inclusion brings the cumulative number to at least $k-1$, and let $a\le k-2,p$ be counts of entries and vertices in preceding components. If $p\le \ell a$, take all preceding entries and $k-1-a$ entries of this component in connected order. They span at most $p+\ell(k-1-a)+1\le\ell(k-1)+1$ vertices. Otherwise $p\ge\ell a+1$, so $a/p\le (k-2)/(\ell(k-2)+1)$ by monotonicity and the remaining component densities are at most $a/p$, contrary to the list length hypothesis. This is the density ordering proof of the cited lemma, valid also with repeated entries.

For a fixed root $E\in H$ include one projected entry $F\setminus E$ for each $F\in H$ with $|E\cap F|=t-1$. Keep the identity of $F$. Each entry has size $s$, and the underlying ground set has size $n-r$. Even if two different blocks have identical projections, a list of $k-1$ entries still lifts to distinct blocks. The component lemma produces a witness after adjoining $E$, since
$$
                    r+\ell(k-1)+1=k\ell+t+1 .
$$
While the length exceeds the threshold, record one such witness and delete just one of its entries from this list. All records at this root are distinct.

Any possible root of a recorded set meets every other block in exactly $t-1$ points. Fix one possible root $E$. For each $(t-1)$-subset $P\subset E$ some block $D$ in the set omits a point of $P$. Indeed a common $P$ would give span $(t-1)+sk>t+1+\ell k$ since the parts outside $P$ are pairwise disjoint. Every possible root containing $P$ must meet $D$ in a point outside $P$. Those points are distinct across the roots by the packing property. Thus there are at most $r$ such roots including $E$. Every other root shares exactly one such $P$ with $E$. This proves the factor $h$ in (1).

If $d_P$ counts blocks through a $(t-1)$-set $P$, the total length over the root lists is exactly
$$
  \sum_P d_P(d_P-1)\ \ge\ B|H|
           \left(\frac{B|H|}{\binom n{t-1}}-1\right)
      =B|H|\left(\frac{(n-t+1)d}{s}-1\right).
$$
The equality before the lower estimate uses the uniqueness of $P$ on each ordered neighbouring pair. Subtract the threshold once per root and use the multiplicity just proved. This proves (1).

## 3. Uniform number of blocks and thinning

For fixed $r,t$ suppose $d\ge d_0>s/(B\ell)$, and fix $1<\lambda<d_0 B\ell/s$. Then for some $\delta>0$ depending only on these constants and all large $n$,
$$
          N_k(H)\ge\delta n^{t+1}\lambda^k
              \qquad (3\le k\le\delta n^t).                          \tag{3}
$$
For $k\le n/\ell$ retain blocks independently with probability $1/\lambda$. With probability tending to one the retained density is above $s/(B\ell)$ by a fixed margin. In (1) both terms of the maximum are at most $n/\ell$, and $h$ is bounded independently of $k$. The retained system therefore has at least a constant times $n^{t+1}$ witnesses. Its expected count is $\lambda^{-k}N_k(H)$. For $k>n/\ell$ the span bound is automatic and $\binom{|H|}{k}\ge(|H|/k)^k\ge(2\lambda)^k$ after decreasing $\delta$. This proves (3). In particular $p<B\ell/s$ suffices for (3) in the largest class of a near-complete $p$-colouring. At equality $p=B\ell/s$ one still has (2) for every fixed $k$, with the coverage tolerance allowed to depend on $k$.

Some consequences of this sufficient bound, using strict inequality for the indicated columns:

| Host | $k=4$ | $k=5$ | All fixed $k$ | Exponential range (3) |
|---|---:|---:|---:|---:|
| $S(3,4,n)$ | 4 | 3 | 3 | 2 |
| $S(4,5,n)$ | 7 | 6 | 5 | 4 |
| $S(3,5,n)$ | 8 | 7 | 6 | 6 |
| $S(5,6,n)$ | 11 | 9 | 7 | 7 |

The table lists only guarantees from this projection. For $t=2$ the stronger four-block bounds in the local work remain relevant. At fixed $\ell$, (2) grows as a positive constant times $t^{\ell+1}$ as $t$ increases, since $B=\binom{t+\ell}{\ell+1}$. These are separate fixed-parameter statements and give no uniform lower bound on $n$ for varying $t$ or $r$.
