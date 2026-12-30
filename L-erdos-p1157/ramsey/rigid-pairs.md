# Opposite pairs on both incident shadows are impossible at saturation

[PROOF, provisional research handoff, unrefereed] Assume the half-density regime with $o(n^3)$ boxes, $K_5(X,Z;Y)=o(1)$ and $R=1-o(1)$ as in [alternating](alternating.md). Use signs $f,g,h$ on $XY,XZ,YZ$. We claim that there is no matching of $\Omega(n)$ pairs $x_i^+,x_i^-\in X$ with
$$
          g^{x_i^+}\simeq -g^{x_i^-},\qquad f^{x_i^+}\simeq -f^{x_i^-}.
 \tag{1}
$$
The same holds in $Z$ using the two incident shadows there. Here $\simeq$ for sign vectors denotes vanishing normalized Hamming distance, in probability for sampled comparisons. We do not exclude opposite vectors in the opposite part. There is no separation condition, no quotient and no external density theorem in this argument.

Use [metric completion §2](../metric-completion.md) only for the signed isometry and the actual triangle rule, as detailed below. We use a bipartite variant of [signed paths](signed-paths.md). The last transport uses a weaker comparison than the preceding ones.

## 1. Signed coordinates

Let $\Phi_b:X\to Z$ be the permutations extending the actual red columns $b\in Y$ from [twin quotient §2](../twin-quotient.md). Write
$$
              D_b(x)= f(x,b)\,g_{\Phi_b x},
$$
where a subscript on $g$ denotes a column. For $x,p$ each sampled diffusely with $b$ (each atom of either pair has mass $O(n^{-2})$),
$$
              d(D_b(x),D_b(p))=d(g^x,g^p)+o(1)
 \tag{2}
$$
in probability, allowing arbitrary dependence. Indeed skew gives $D_b(x)(r)=-f(r,b)g(x,\Phi_b r)$ up to negligible average error. The same holds for $p$, and $\Phi_b$ is a permutation. There is an identical inverse statement with $h(b,t)g^{\Phi_b^{-1}t}$ compared to $g_t$. To see this use the same skew formula with $x=\Phi_b^{-1}t$ and change the coordinate. The notation diffuse for $l$ coordinates means atom bounds $O(n^{-l})$. We may ignore events of probability $o(1)$ throughout.

For a uniform red angle $x,b,t$ and $p,d,t$, one of the opposite pairs $p,b$ and $x,d$ is red, the other blue, and
$$
                D_b(p)\simeq -D_d(x).
 \tag{3}
$$
Indeed at the hole of the triangle, the assigned symbol has its $g$ column close to the red cross symbol, by (2) and (4) of [twin quotient](../twin-quotient.md) using saturation. This needs only the basic permutation selection. The red crosses have their actual symbols. At a uniform red angle $x,b,t$ and $x,d,u$ the opposite pairs $b,u$ and $d,t$ have opposite marks, and
$$
                g^{\Phi_b^{-1}u}\simeq g^{\Phi_d^{-1}t}.
 \tag{4}
$$
For the last assertion compare the blue assignment at the hole with its outer symbol and apply the inverse of (2) **at two blue positions in the same column**, so the signs match. For example if $d,t$ is red at row $z$, then $z,b$ and $b,u$ are both holes and $g_{\Phi_b z}\simeq g_u$. The relevant pairs are diffuse because a pair of different parts specifies all but at most $n$ choices of triangle. This proof of (4) requires no prohibition on near negatives. The two angle estimates cost $o(n^3)$ exceptions each.

## 2. A comparison of middle columns

Assume (1) with an index set $I$ of size $\Omega(n)$. For a middle column $b$ define its array of signs
$$
          B_b(i,r)=D_b(x_i^+)(x_r^+)\qquad(i,r\in I).
$$
We compare the arrays in normalized Hamming distance. The following comparison has some indispensable sampling conditions. Suppose that $x,b,t$ and $x,b',t'$ are actual red edges, their individual edge laws are diffuse on pairs, $(b,t')$ is diffuse and $g_t\simeq g_{t'}$. Then
$$
                              B_b\simeq B_{b'} .
 \tag{5}
$$
If the middle columns coincide there is nothing to show.

Choose a fresh independent $i\in I$ and take $p$ from its two rows with $g(p,t)=1$. This choice exists uniquely apart from negligible mass by (1). We have $g(p,t')=1$ also, since the choice between two rows costs at most a factor two and $g_t\simeq g_{t'}$. Put $d=b(p,t)$ and $d'=b(p,t')$ for the actual columns. The angle tests at $t,t'$ give (3) for $x,p$ at each. Their sampling is diffuse since $p$ has conditional atom bound $O(1/n)$ given the original data.

If $x,d$ is red with symbol $u$, then $D_b(p)\simeq -g_u$. Use (4) on $x,b',t'$ and $x,d,u$. This test is diffuse since $x,b'$ are diffuse and $d$ has conditional atom bound $O(1/n)$ given the original data by linearity. Write $z=\Phi_d^{-1}t'$, $z'=\Phi_{b'}^{-1}u$. Then
$$
       g^{z'}\simeq g^z\simeq h(d,t')g^p,\qquad
                  h(b',u)=-h(d,t').
$$
Here the second comparison is the inverse signed isometry at $t,t'$ in column $d$, using $\Phi_d p=t$. Apply (2) in column $b'$ to $z',p$, giving
$$
       D_{b'}(p)\simeq h(d,t')D_{b'}(z')=-g_u .
$$
The input pairs $d,t$ and $d,t'$ are diffuse by the conditional bound on $d$. Also $b',u$ is diffuse since $u$ varies injectively with $d$ at fixed $x$. Finally $p,b'$ is diffuse by the choice of $p$.

If instead $p,b$ is red with symbol $u$, use precisely this comparison with $(p,b,u)$ as the red cross, now comparing $D_d(x)$ to $D_{d'}(x)$ via (4) on $p,d',t'$ and $p,b,u$. This test is diffuse since $(t',b)$ is diffuse and $p$ has conditional atom bound $O(1/n)$, and $p,t'$ determine $d'$ injectively in $t'$. The needed pairs $b,t$ and $b,t'$ are diffuse by hypothesis, $d',u$ by the new angle and $x,d'$ by conditional injectivity in $p$. Equation (3) at both inputs now gives $D_b(p)\simeq D_{b'}(p)$ as well.

Replace $p$ by $x_i^+$ using (1) and (2) at both columns, with the same possible sign on both sides. Restriction of the resulting column comparison to the positive representatives costs at most $n/|I|$. Averaging over $i$ proves (5).

## 3. Two kinds of swaps

For $t\in Z$ put $s_i(t)=g(x_i^+,t)$. Map $t$ to its actual red column at the active row $x_i^{s_i(t)}$, retaining this position only if the two rows have exactly one positive at $t$ and exactly one red at the resulting middle column. This gives partial injections $H_i:Z\to Y$ missing $o(n^2)$ positions over all directions by (1). At a fixed input or a fixed output all the defined arrows are distinct across indices, by disjointness and linearity. Use the same letter $H_i$ in signed expressions for the action
$$
                (t,e)\longmapsto (H_i t,e\,s_i(t)).
$$
The inverse has sign $s_i(H_i^{-1}b)=f(x_i^+,b)$ at $b$. We use unsigned notation in subscripts and explicit coordinates. In applying tests one can fill each partial injection to a bijection separately, discarding samples touching a filled position. The path count below only uses actual arrows.

Use three comparisons of signed points.

* A strong comparison on $Z$ requires equal exterior signs and ordinary closeness of the two full $g$ columns.
* A strong comparison on $Y$ requires equal exterior signs and closeness of $B_b,B_{b'}$.
* A weak comparison on $Z$ requires closeness of $e\,g_t$ and $e'g_{t'}$ **on the positive representatives**. Each such value is at distance one from its negative.

Each comparison permits signs to differ on negligible mass. For independent uniform $i,j,t$,
$$
             H_j^{-1} H_i t \simeq -H_i^{-1} H_j t
                     \quad\text{strongly on } Z .
 \tag{6}
$$
Take active rows $x,p$ at $t$, and $b=H_i t,d=H_j t$. The actual cross image $\Phi_b p$ is near $H_j^{-1}b$ in ordinary column distance. Indeed if $p$ is not active at $b$, its partner is, and the two minus signs in (1) and (2) cancel. All row pairs with the indicated column are diffuse by independence and the partial Latin property. The same holds at $d$. By (3) the two unsigned outputs are near. Their signs are $s_i(t)s_j(H_j^{-1}b)$ and $s_j(t)s_i(H_i^{-1}d)$, which are opposite by the flip $f(p,b)=-f(x,d)$. This proves (6).

For independent uniform $i,j,y$,
$$
              H_j H_i^{-1}y\simeq -H_i H_j^{-1}y
                      \quad\text{strongly on } Y .
 \tag{7}
$$
Write $t=H_j^{-1}y$, $u=H_i^{-1}y$, $b=H_i t$, $b'=H_j u$, and $v=H_j^{-1}b$. Equation (6) at $t$ gives $g_v\simeq g_u$. It also gives
$$
                    s_i(t)s_j(v)=-s_j(t)s_i(u).
$$
The actual red angle at $y$, with row representatives of signs $s_j(t),s_i(u)$ and symbols $t,u$, gives
$$
                    s_j(t)s_j(u)=-s_i(u)s_i(t).
$$
Here the inactive partner evaluations use (1) on diffuse index-symbol pairs. The two identities give $s_j(v)=s_j(u)$ and opposite exterior signs in (7). Thus the two edges in columns $b,b'$ with symbols $v,u$ are at the same actual row $x_j^{s_j(u)}$. Apply (5). To check its law, $j,v$ and $j,u$ are diffuse since at fixed $i,j$ every change of point above is a partial bijection. The pair $b,u$ is diffuse since given $u,i$ we recover $y$, and varying $j$ gives distinct $t$ and hence distinct $b$. All tests here cost $o(1)$ in the independent law.

There are two transfer rules for a **fresh** independent uniform letter $l$.

* On a strong $Z$ comparison with diffuse one-point marginals, applying $H_l$ gives a strong $Y$ comparison. Indeed the active signs agree by testing the near vectors at $x_l^+$ and the two edges use the same actual row. In (5) the extra pair $H_l t,t'$ is diffuse since varying $l$ gives distinct defined images for each $t$.
* On a strong $Y$ comparison with diffuse one-point marginals, applying $H_l^{-1}$ gives a weak $Z$ comparison. This follows by sampling row $l$ in the two arrays and using
$$
               D_y(x_l^+)\simeq s_l(H_l^{-1}y)\,g_{H_l^{-1}y}.
$$
The last comparison uses (2) and (1) if the negative representative is the active one.

The two transfers also apply to any joint law dominated by a constant times the described law. Only the second transfer can lead to a weak comparison. We will not transfer a weak comparison further.


## 4. A contradiction from two steps

For uniform $a,b,l$ and a uniform starting vertex $r$ in either part, a comparison after moving $l$ through two letters is
$$
      L_l L_b L_a r\simeq L_b L_a L_l r,
 \tag{8}
$$
where $L_i$ always means $H_i$ or $H_i^{-1}$ according to the current part. If $r\in Z$ this is strong on $Y$, and if $r\in Y$ it is weak on $Z$. Indeed swap $l,b$ at $L_a r$ by (6) or (7), then $l,a$ at $r$ under the fresh letter $b$ using the transfers above. Both signs cancel. If $l=a$, the same argument gives the **negative** of the right side, since only the first swap is needed. The first swap is valid since $a,b,L_a r$ are diffuse. The negative case also gives a strong comparison on $Y$ for $r\in Z$.

Sample uniformly over all exact unsigned path collisions
$$
              H_b^{-1}H_a t= H_d^{-1}H_c t
             \qquad(t\in Z,\ a,b,c,d\in I)
 \tag{9}
$$
using only defined arrows. There are $\Omega(n^4)$ choices by counting the $(1-o(1))n|I|^2$ two-step paths and squaring their counts at each ordered pair of endpoints. Each of $t$ and any three of the four letters together has diffuse law since these specify the remaining letter uniquely. This also gives $O(n^4)$ choices in total. Put $p=H_a t\in Y$ as an unsigned point. By injectivity, $p$ together with either pair of word letters is diffuse, and $(t,p)$ is diffuse by the index bound. Let $\epsilon$ be the formal sign of equality in (9).

Applying $L_a$ to the exact equality of signed points and using (8) on the two words gives
$$
                 L_b L_a p\simeq -\epsilon L_d L_c p
                \quad\text{strongly on }Y .
 \tag{10}
$$
The word on the left has $l=a$, while the one on the right uses the diffuse law of $t,a,c,d$. The external sign of $L_a t$ is common to both and cancels. In contrast, moving the comparison at $t$ by any fresh independent uniform index $i$ preserves $\epsilon$ at $H_i t$, strongly on $Y$. The path laws used in the swaps are dominated by constant multiples of their independent laws, as required in (8).

At either new starting point $r=p$ or $H_i t$, apply a fresh uniform inverse step from $Y$ to $Z$. This transports the respective comparison to the new starting point with the **same** sign of comparison, weakly on $Z$. Indeed first use the second transfer on the compared outputs, then (8) on both words. The outputs prior to this step have diffuse one-point marginals since $r$ with either two word letters is diffuse. This last assertion for $H_i t$ follows by conditioning on the fresh index. In the case $r=p$ we use the fresh inverse step independently of all the original data. After this step no further transfer is needed.

Now compare the starts $H_j^{-1} H_i t$ and $H_k^{-1}p$, with fresh letters. Write $B(t,y)=1$ if some defined $H_i t=y$. Then the number of triples making the starts identical is
$$
                  \sum_{y\in Y,z\in Z} B(t,y)B(z,y)B(z,p).
 \tag{11}
$$
Each term specifies $i,j,k$ uniquely. Let the subgraph of edges $(t,p)$ with (11) below $\eta n^2$ have $m$ edges. Counting all its labelled four-cycles with repetition gives at least $m^4/n^4$ by two applications of Cauchy–Schwarz, and at most $m\eta n^2$ by rooting one edge. Thus $m\le\eta^{1/3}n^2$. By diffuseness of $t,p$ take a fixed small $\eta$ so at least half the collision samples have at least $\eta n^2$ such triples.

Count the triples with weight $1/n^2$ conditionally on the full sample, without renormalizing. Total mean mass is bounded below. For fixed $i,j$ the letter $k$ is unique if present, and for fixed $k$ there are at most $|I|$ choices since $i,k$ determine $j$. Thus the errors from the two fresh steps $i,j$ at $t$ and the one fresh step $k$ at $p$ still cost $o(1)$ in this measure. But at the common unsigned starting point the two weak comparisons require opposite signs of equality between the same two signed vectors. This contradicts distance one from a vector to its negative.

This excludes (1). Interchanging $X,Z$ after the signed isometry and the actual triangle rules gives the dual case. No further reversal hypothesis with a different output is used.

**Remaining issue.** A nearly opposite pair of $g$ rows alone need not have complementary $f$ rows. The proof uses complementarity to make the two actual partial matchings into a single near permutation. It does not handle positive density of columns on which both members of the pair are red or both are blue.

## 5. Opposite pairs on both sides and repeated simultaneous moves

The obstruction proved above and [metric completion §1](../metric-completion.md) have a useful joint consequence. Under the same hypotheses as at the start of this note, after passing to a subsequence one has linear matchings of pairs of nearly opposite $g$ vectors on **both** sides. In each matching both members of each pair are red simultaneously at $\Omega(n)$ middle columns, and blue simultaneously at $\Omega(n)$ middle columns. The constants need not be absolute.

More generally, on either side take a subprobability law on pairs $v,w$ with each endpoint of atom size $O(1/n)$, and with $g$ vectors nearly opposite in probability. Let $A_+(v,w)$ and $A_-(v,w)$ be the fractions of middle columns with both incident marks positive and both negative, using $f$ on $X$ and $h$ on $Z$. Then
$$
 \lim_{\lambda\downarrow0}\limsup_n
      \Pr\big(\min(A_+,A_-)\le\lambda\big)=0.              \tag{12}
$$
Indeed $A_+-A_-=o(1)$ in probability by the half-degree estimates for the endpoints. Otherwise along a diagonal subsequence positive mass would have $A_++A_-=o(1)$ and nearly opposite $g$ vectors, both at uniform vanishing tolerances. The pair graph on these outcomes has a linear matching, since endpoints of a maximal matching cover this mass, and each vertex covers at most $O(1/n)$. This contradicts (1) and its exclusion above.

Begin with the uniform law on a linear matching on one side supplied on a subsequence by metric completion. Apply a fresh uniform middle column to both coordinates via $\Phi_b$ or its inverse, keeping only outcomes where the two incident marks are both a prescribed sign. If the original mass is bounded below, (12) gives another mass bounded below, by first fixing a small positive $\lambda$. Both new one-point marginals still have atom bounds $O(1/n)$ by bijectivity and the use of unnormalized mass. The vectors remain nearly opposite by (2) or its inverse, since the two signs agree. Thus (12) applies again. In particular already after one step we obtain a linear matching on the other side by the same covering argument, restricting to pairs with both overlaps bounded below and with opposition error at most a slowly vanishing tolerance.

For every fixed $m$ and any word of $m$ prescribed marks, this gives $\Omega_m(n^{m+1})$ choices of an initial matched pair and ordered middle columns, following two paths whose marks at each step are both the prescribed one. At every stage the two current vectors are nearly opposite, with a uniform vanishing tolerance for this fixed word. The all-positive case uses only actual red triples. One may require all chosen columns distinct and forbid any repetitions of a vertex in the same part across the two paths in that case. Indeed at each step the endpoints stay distinct by bijectivity, and each forbidden older endpoint on either track forbids at most one new column on red steps by linearity. This costs $O_m(n^m)$ choices. The two paths are ordered, and an initial first vertex with the column word already determines the rest. Words with negative steps are statements about the **permutation extensions only**. This count does not assert that a specified column can be used a second time, or that a red path closes.
