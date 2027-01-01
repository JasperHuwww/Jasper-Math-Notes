# The range already given by removal

[LITERATURE and direct counting corollaries] This is a scope correction for [all-anchor projection](all-anchor-projection.md). See [Ge and Shangguan, Theorem 1.3 and §2](https://arxiv.org/pdf/1706.03306#page=7), especially their use of Lemma 1.2. Their strength is denoted by $k$ and their edge count by $e$. Here the strength is $t$ and the block count is $k$. The following is the packing specialization using a simplex rather than the whole clique on $r$ points. No priority claim.

## 1. Exact transfer

Let $r>t\ge2$ and $\ell=r-t$. Let $H$ be a partial $S(t,r,n)$ and $F$ its covered $t$-sets. Let $Q$ count the $(t+1)$-sets $W$ whose $t$-subsets are all in $F$. For $3\le k\le t+1$ at least
$$
      \binom{t+1}{k}\left(Q-|H|\binom r{t+1}\right)                   \tag{1}
$$
distinct unordered $k$-block sets in $H$ have span **exactly** $\ell k+t+1$ and common intersection **exactly** $t+1-k$.

For each such $W$, take the owners of its faces. If two agree, this owner contains $W$, so all agree. Such internal sets are counted once each in the subtracted term. Otherwise the owners are distinct, each meets $W$ in its designated face, and their sets outside $W$ are pairwise disjoint, since two faces already have $t-1$ common points. Any $k$ owners therefore have the claimed span and common intersection. The repeated points in these $k$ blocks recover exactly $W$, since each point of $W$ occurs at least $k-1$ times. Thus the choices counted in (1) do not repeat.

Every block supplies an internal simplex and the chosen simplices for different blocks have disjoint face sets. If $|H|\ge a n^t$ for fixed $a>0$, removing all simplices costs at least $a n^t$ faces. By hypergraph removal $Q\ge c_{r,t,a} n^{t+1}$. The internal contribution is $O_{r,t}(n^t)$ by packing. Consequently every positive-density class, even in a partial system, has $\Omega(n^{t+1})$ outputs in (1). In any fixed finite colouring of a positive-density host take the largest class, simultaneously for all these $k$.

For an exact $p$-coloured system there is also a direct Ramsey proof. Colour each $t$-set by its owner and take $R$ any $p$-colour Ramsey number sufficient for a monochromatic $t$-uniform simplex on $t+1$ vertices. Double counting over $R$-subsets gives at least $\binom{n}{t+1}/\binom R{t+1}$ monochromatic simplices. With missing fraction $\eta$ the same lower bound times $(1-\binom Rt\eta)_+$ follows by restricting to fully covered $R$-sets. Apply (1) summed over colours.

## 2. Scope for higher counts

For $k=4,t\ge3$ this already gives arbitrary fixed palettes on arbitrary positive-density hosts. In $S(4,5,n)$ one gets four blocks on nine vertices with exactly one common point, and five on ten with no common point. In contrast the three-colour link result in [the earlier draft](paper.tex) gives **two** common points at four blocks. The bounds of (1) depend on removal or Ramsey numbers and do not give the polynomial density dependence in [moving cores](moving-cores.md) on uniform labelled hosts. For $t=2$ only $k=3$ is covered. For the unanchored question the first block count outside (1) is $k=t+2$ at every strength.

One extra block meeting the union of a proper simplex's $t+1$ owners in at least $t$ points suffices for $k=t+2$. If only $o(n^{t+1})$ targets exist, then all but $o(n^{t+1})$ proper simplices have no such extra block. Indeed each target has at most $t+2$ choices for the extra block and the repeated points of the rest recover $W$. This restriction is on the expanded union of actual owners. A clique on $t+2$ ordinary shadow vertices with all owners external can cost one point too many.

[Finite checks](check_old_points.py) include the internal subtraction, exact spans, common points and injectivity on 489 proper simplices with 759 selected subfamilies. The removal implication uses the cited theorem.
