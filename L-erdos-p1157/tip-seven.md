# Seven entries by crossing two tip lists

[PROOF conditional on graph triangle removal, provisional hand proof] This uses [tip replacements](tip-replacements.md) and the tip Gram estimate from the parallel [prism pages §2](ramsey/prism-pages.md). The two tip lists here have **different keys**. They share the replacement letter. No density margin beyond positive density is needed. The conclusion about target pairs is correspondingly different.

## 1. Statement

Let $T$ be a partial Latin table on three $n$-sets, $|T|\ge\delta n^2$, $\delta>0$ fixed. Let $\mathcal N$ be its ordinary ordered cube count with repetitions and $K=\mathcal N/n^4$. Binary cost is the fewest entries whose incidence vectors sum to a target incidence vector over $\mathbb F_2$. We use the usual integral and word costs of [missing triples](missing-triples.md).

* There are $\Omega_\delta(n^5)$ injective ordered realizations of the following seven-entry pattern. Take a center $(x,b,c)$, a loose triangle with tips $(i,b,v)$ and a second one with tips $(i,u,c)$. This gives binary target $(x,u,v)$. The ordering specifies the roles in both triangles.
* Put $M_{i,(b,c)}=m(i,b,c)$ as in tip replacements and $r_X=\|MM^t\|_F^2/n^6$. Then $1\ll_\delta r_X\le K$. If $r_X=o(n)$ there are $\Omega_\delta(n^3/r_X)$ distinct targets **missing in the original table**, each with $\Omega_\delta(n^2)$ injective certificates. They include $\Omega_\delta(n)$ vertex-disjoint targets.
* For every fixed $\epsilon>0$, **without any condition on $r_X$**, there are $\Omega_{\delta,\epsilon}(n^3/r_X)$ distinct targets including $\Omega_{\delta,\epsilon}(n)$ vertex-disjoint ones, each with $\Omega_{\delta,\epsilon}(n^2)$ injective certificates, at **minimum binary cost exactly seven** in one subtable obtained by deleting at most $\epsilon n^2$ entries. Each selected target has **infinite integral and word costs** there. With this choice of pruning all three target pairs are absent in the subtable.

We may choose the first axis before applying the statement. In particular $K=o(n)$ suffices, and one may use the smallest available $r_X$. A target here is not promised to have any pair owners in the original table. This does not resolve the three-owner problem in [short triangles](short-triangles.md) or [prism pages](ramsey/prism-pages.md).

## 2. Supply and collisions

By [tip replacements (2)](tip-replacements.md) there are $\gg n^3$ choices of $(i,b,c)$ with both tip lists of size $\gg n$ and a true center $(x,b,c)$ with $x\ne i$. Thus the total supply is $\gg n^5$. Modulo two the two triangles contribute their tips and adding the center leaves just $x,u,v$.

Here are the collision details. For each fixed pair of tips, each of the three internal meeting points occurs at most once as that meeting point, by (1) there and its rotations. For example, at fixed $i,c$ any of $j,t,r$ determines the others. All three are therefore diffuse with counting bound one. Only the free third tip could be concentrated. The coincidences $u=b$ or $v=c$ have total at most $2n\sum m=O(n^4)$. Apart from these, the free tips cannot collide with each other, as they belong to different parts. For a collision between a meeting point and the center or the other triangle, fix the other list choice first. Only boundedly many choices remain. This costs $O(n^4)$ more and proves the injective assertion.

A specified target vertex in a specified role is used in at most $n^4$ assignments. For $x$ use the $n$ possible centers, the $n$ choices of $i$ and the two list bounds. For $u$, at most $n^2$ representations of the second triangle have this tip, by summing the fixed-pair bound over $i$. They fix $c,i$. Choose $b$ and the first list element in at most $n^2$ ways. The $v$ argument is the same.

## 3. Second moment by rearranging the Gram matrix

Include all coincidences between the lists and the center for the upper estimate. Put $D_{x,(b,c)}=T(x,b,c)$. Its rows have disjoint support and squared norm at most $n$. The count at $(x,u,v)$ is
$$
      W_{x,(u,v)}=\sum_{b,c}D_{x,(b,c)}
                         \sum_i M_{i,(b,v)}M_{i,(u,c)} .
$$
The second matrix is a rearrangement of $M^t M$ preserving Frobenius norm. Consequently
$$
      \sum_{x,u,v}W_{x,(u,v)}^2
       \le n\|M^t M\|_F^2=n\|MM^t\|_F^2=n^7 r_X .                 \tag{1}
$$
This gives $r_X\gg_\delta1$ by Cauchy. For completeness, the parallel upper bound $r_X\le K$ can be applied with the distinctness conditions dropped since all entries are nonnegative. With
$$
 C_{(j,t),(j',t')}=
 \sum_{a,a'}\left(\sum_b T(a,b,t)T(a',b,t')\right)
             \left(\sum_c T(a,j,c)T(a',j',c)\right)
$$
we have $MM^t\le DCD^t$ entrywise. Reindex $C$ by $(j,j')$ versus $(t,t')$. It is a product $L^t V$ of the two incidence matrices in [prism overlap §1](prism-overlap.md), with the first axis as labels. Thus
$$
 \|C\|_F^2\le\|LL^t\|_F\|VV^t\|_F=\mathcal N
$$
by the two rectangle expansions there, proving $\|MM^t\|_F^2\le n^2\mathcal N$.

The $n^2$ possible occupied targets have total mass at most $n^{9/2}\sqrt{r_X}=o(n^5)$. Discard these. Targets with fewer than a sufficiently small constant times $n^2$ injective certificates also cost only a small fraction of the mass. Cauchy with (1) gives the support bound, and the per-vertex estimate of §2 gives the disjoint subfamily by greedy deletion.

## 4. Simultaneous exactness

Use distinct part-respecting names on the twelve points of the pattern. Each of the two triangles contains an odd cycle of pairwise meetings on private internal points. Hence in an integral expression for the target their three coefficients would have to alternate and all vanish. The center alone cannot produce the target. In a binary expression the free tips $u,v$ force a coefficient in each triangle. Their meeting points then force all six coefficients to be one, and $x$ forces the center. This proves binary minimum seven on the pattern.

Use the random name restriction of [letter exact §3](letter-exact.md). Each vertex independently gets each possible name in its part with small fixed probability $p>0$, otherwise blank. Retain all-blank entries and those mapping exactly to one of the seven pattern entries. Take $p$ small enough that with probability tending to one at most $\epsilon n$ vertices across the three parts are nonblank. Each costs at most $n$ deleted entries. Each injective realization receives its prescribed names with probability $p^{12}$. Include even the targets occupied in the original table when working without the moment condition. If $r_X=o(n)$ one may keep just the originally missing targets by §3. The expected number is $\gg_{\delta,\epsilon}n^5$ and the total possible is at most $n^5$, so the mass can be retained together with the deletion budget. As in §3 discard low-supply targets and apply (1) and the root loads to the retained named realizations.

Mapping each named vertex to its name and each blank to the zero vector projects any binary or integral expression to the pattern. No pattern entry contains two of $x,u,v$, proving the pair assertion as well. Equivalently, on the abstract pattern give the free tip $v$ weight two. Of the three meeting points in its triangle give the one opposite $v$ weight one and the other two weight minus one. Give every remaining point weight zero. Each entry has sum zero and the target has sum two. Abelianization rules out the word expression. The exact cost and absence assertions here are in the pruned table only.
