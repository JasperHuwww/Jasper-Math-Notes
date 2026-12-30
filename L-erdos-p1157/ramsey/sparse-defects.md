# Two middle triples with diffuse private coordinates

[CANDIDATE PROOF modulo LIT, for independent audit] This extends the binary projective method to weighted nonproduct subhosts. No hypothesis that the four cells can be sampled by one group action. The projection uses [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2) as in [box slices §1](box-slices.md). The new proof is split between this note, [projection](defect-projection.md) and [return](defect-return.md). No priority or formal verification claim.

## 1. A weighted assertion

Let $V=\prod_i V_i$ be a product of finite binary vector spaces of order $N$ in total, varying along a sequence. A mask $J$ is a random subset of sites. Require, for independent copies,
$$
             \Pr(J\cap K\ne\varnothing)=o(1).
$$
In particular $\epsilon=\max_i\Pr(i\in J)=o(1)$. The empty mask is allowed with any probability. Given $J$, sample three letters $a,b,d$ in $V_J$ by an arbitrary joint law with each **whole** marginal uniform. Call $\alpha=(J,a,b,d)$ the private data and write $j$ for $a+b+d$ extended by zero to $V$. Off $J$ take independent uniform inputs $r,c$, and set $s=r+c$ there. On $J$ use $(r,c,s)=(a,b,d)$. Thus $s=r+c+j$. Denote this reference law including the private data by $\nu$. Each individual word is uniform even conditional on the mask.

Take $0\le f(\alpha,r,c,s),F(r,c)\le1$ with
$$
 \mathbb E_\nu f\ge\delta>0,\qquad
 \mathbb E_\nu[f\,1_{\{(r,c)=(x,y)\}}]\le L N^{-2}F(x,y)
                \qquad(x,y\in V),                                \tag{1}
$$
where $L$ is fixed. Sample a uniform symbol $s$ and two conditionally independent reference triples $B'=(u,y,s;\alpha)$ and $C'=(x,v,s;\alpha')$ given this symbol. The proposed conclusion is
$$
        \liminf \mathbb E f(B')f(C')F(x,y)F(u,v)>0.               \tag{2}
$$
The lower bound is uniform at fixed $\delta,L$ once the mask intersection probability is sufficiently small, by taking a contradicting sequence otherwise. All three axes can be permuted with the corresponding change in (1). The outer functions are on ordinary ordered pairs. They need no private coordinates. In particular (1) is required only on the weighted part of the law. This feature is needed even for the one-diagonal application.

## 2. Transfer to actual simple linear systems

Let $E\subset V^3$ contain at least $\eta N^2$ triples and have no two distinct triples agreeing in two places. Suppose its triples $e$ satisfy
$$
                    \nu(e)\ge 1/(C N^2)                         \tag{3}
$$
for a fixed $C\ge1$, integrating out the private data. Use $f(e)=1_E(e)/(CN^2\nu(e))$ on the support, and let $F$ indicate the occupied row-column pairs of $E$. Then (1) holds with $\delta=\eta/C$, $L=1/C$. For any two marked middle triples of the same symbol their joint **weighted** mass is exactly $1/(C^2 N^3)$, since the common-symbol sampling multiplies the independent mass by $N$. Thus (2) gives $\Omega_{\eta,C}(N^3)$ ordered matched rectangles in any prescribed orientation. The same holds for any ambient host containing this $E$. Identical middle triples cost at most $N^2$. The remaining rectangles on disjoint vertex parts give four different triples on at most seven points and each set has bounded multiplicity.

For a simple linear triple system on one copy of $V$ take marked triples ordered on three disjoint parts, losing only a constant factor by a random partition, provided (3) holds on the retained orientations. One can first choose one qualifying orientation per unordered triple and retain it with probability $1/27$. Equivalently for Steiner quasigroup products one can use the pullback in [projective audit §4](projective-audit.md). These implications concern at most seven vertices. There is no general exactly-seven assertion.

## 3. Exact sampling for the proof

In (2) the two masks are independent, since the symbol is uniform given each. Drop intersections throughout bounded integrals at cost $o(1)$. For disjoint masks $J,K$ the two private data $\alpha=(J,a,b,d),\alpha'=(K,a',b',d')$ are conditionally independent with their original laws. Indeed they use disjoint uniform parts of $s$ and independent conditional draws. Write $k$ for the second padded defect. The following table uses fresh uniform $w$ on the indicated product at each of its first two lines.
$$
\begin{array}{c|ccccc}
     & x& y& u& v& s\\\hline
 J & w & b & a & w+d & d\\
 K & a' & w+d' & w & b' & d'\\
 -(J\cup K)&x & y & u & x+y+u & u+y
\end{array}                                                       \tag{4}
$$
On the last line $x,y,u$ are independent uniform. Each middle has its reference law given its own mask, and **each outer pair is uniform on the full square given any disjoint masks**. This last assertion integrates out the letters. For example $x,y$ on $K$ are $a',w+d'$ and the second is uniform independently of the first. At a middle, conditional on its own private data, the two extra frozen inputs at the other mask are independent uniform after averaging that mask's letters. These are precisely the marginals used in the projection.

Set
$$
           p=x+y,\quad p'=u+v,\quad z=p+j=p'+k,\quad s=x+u+z .
$$
Given disjoint masks and both private data, $z$ is uniform on all of $V$. The first two lines give $z_J=w+a+d$ and $z_K=w+b'+d'$. At fixed $z$ and both private data, $x,u$ off the masks are independent uniform, and the exceptional positions are prescribed. No assertion of conditional independence of the full rows at their uniform marginals is being made.

**Proof route.** If the expectation in (2) tends to zero, project only the two middle fields by [defect projection](defect-projection.md). Use [defect return](defect-return.md) to contradict this, with (1) applied once after the row and phase changes of measure. Only the return needs (1).

## 4. Bounded total projection degrees

Here is a sufficient condition for (3) involving no choice of reference law. At site $i$ let $q_i=|V_i|$ and let $D_i$ consist of the **distinct** triples in the projection of $E$ at site $i$ failing $s_i=r_i+c_i$. For each of the three axes take the maximum degree of a letter in $D_i$, counting triples. Write $\Delta_i$ for the largest of the three maxima, zero for an empty projection of defects, and put $p_i=\Delta_i/q_i$. Suppose
$$
                 \sum_i p_i\le B,\qquad \max_i p_i\to0.           \tag{5}
$$
This criterion is for general linear subsets, with no product requirement. In particular selection on one coordinate may depend on all the others.

Choose sites of the mask independently with probabilities $p_i$. Intersections cost at most $\sum p_i^2=o(1)$. On a selected site give every triple of $D_i$ mass $1/(\Delta_i q_i)$ in a private probability law. Each letter in every marginal has used at most $1/q_i$. Fill the three deficits to the uniform marginals by their product divided by the square of their common remaining mass, omitting this step if the deficits are zero. Take independent private laws across selected sites. A defect triple now has unconditional probability at least $1/q_i^2$ at that site, and an additive one has probability at least $(1-p_i)/q_i^2$. Multiplication gives (3) with $C=e^{2B}$ for large indices since $p_i\le 1/2$. Only the projected supports of **retained** triples are needed.

Examples include products of Latin tables on $V_i$ with entry replacements on at most $\Delta_i$ cells per row, per column and per **actual symbol**. A fixed positive fraction of any such product has the stated cubic bound, uniformly subject to (5). For a nonproduct host one can start with two Latin tables at a single site related by a trade. Use either table as a function of the inputs on the other sites, which remain additive. This is still Latin if the choice depends only on the two other-site input words, since given any two whole words those inputs can be recovered. The same construction allows several switched sites controlled by an unchanged set of sites. The union of the local defect supports is what matters.

For a Steiner example, on $V_i\setminus\{0\}$ start with the binary projective table. Choose subspaces pairwise meeting only in zero, each of order at most $t_i$. Replace the induced projective system on each punctured subspace by any Steiner triple system on that same set. Pairs in a replacement are internal, and no other block uses them. The idempotent quasigroup including all diagonal pairs has $\Delta_i\le t_i$ on embedding in $V_i$, since every exceptional pair and output at a given letter is confined to its own subspace, or is just the diagonal. Thus products have the claimed bound if $\sum t_i/q_i\le B$, $\max t_i/q_i\to0$, taking $t_i\ge1$. The order $N'$ of the actual product satisfies $N'/N=\prod(1-1/q_i)\ge e^{-2B}$. Each coordinatewise product is again a Steiner quasigroup since commutativity, idempotence and $x*(x*y)=y$ hold coordinatewise. Apply §2 to the marked ordered triples. At any fixed number of colours a densest colour supplies the density. A replacement can involve a growing internal order, and (5) allows a positive total amount of change even if no individual site has a positive proportion of defects.

## 5. Relation to the all-length binary projective candidate

For [one diagonal §1](one-diagonal.md) take $a=2^d-1$, length $a$ and full alphabet order $q=a+1$. The proportion of the full square occupied by the layer with exactly one diagonal and all inputs nonzero is
$$
          \frac{a\cdot a^a(a-1)^{a-1}}{q^{2a}}\ \longrightarrow\ e^{-3}.
$$
Every local defect is diagonal, so (5) holds with $B=1$. At any fixed positive density on this layer, §2 gives a positive normalized number of matched rectangles. Among **all** matched rectangles on the punctured product the fraction using a type $T$ coordinate is at most $a/a^2$, by a union bound. Hence there is a tested rectangle with no $T$ and $\alpha_1(a,a)\to0$. This recovers the requisite finite tests for [projective audit §4](projective-audit.md), and therefore the earlier arbitrary-length conclusion subject to the separate finite transfer there. There is no assertion that (5) itself holds for arbitrary lengths, nor a finite-test transfer yet for arbitrary replacements.

## 6. A second result for different marks

Under the mask and marginal hypotheses of §1, even without the comparison (1), a vanishing four-field mean forces the following for every $\eta>0$. There is a bounded-complexity set of pairs $A$ such that
$$
       \mathbb E_\nu f\,1_{(r,c)\notin A}
          +\mathbb E_{\rm pair} F\,1_{(x,y)\in A}<\eta.           \tag{6}
$$
Here complexity is the number of bits from arbitrary row sets, arbitrary column sets and binary quadratic tests of the sum $x+y$ used in a Boolean combination. Equivalently one may replace the quadratic tests by alternating bilinear forms on the pair, paying additional row and column bits by polarization. All bounds are qualitative. In finite form, for each $\eta>0$ there is $m$ such that intersection probability and four-field mean both below $1/m$ imply (6) at complexity at most $m$.

Indeed if this failed take a contradicting sequence with $m$ increasing. Use [defect return (11)](defect-return.md) to separate the two limiting measures on $R,C,Q$. Approximate the separating Borel set in their sum measure by a finite union of cylinder boxes with null boundary, using continuity thresholds for the row and column coordinates and clopen quadratic bits. Transfer back by convergence of the two finite weighted measures. This contradicts the choice of sequence. The marginals need not be dominated on individual pairs in this argument.

For example, at fixed positive densities on both sides, a vanishing four-field mean entails a nonvanishing discrepancy of the **normalized** pair laws against one test $A_0(x)B_0(y)(-1)^{P(x,y)}$ with $P$ alternating, even allowing zero, and $A_0,B_0$ bounded. Expand the bounded-complexity separator into atoms of the row and column partitions and Walsh characters of the quadratic bits. This is only a necessary condition on two different marks. Ordinary rectangular cut discrepancy controls just $P=0$.
