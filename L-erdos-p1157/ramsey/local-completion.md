# Sign completion on arbitrary dense graphs of small reversal pairs

[JOINT PROOF, provisional hand proof] We localize the sign action in [anticommuting paths §§2–3](../anticommuting-paths.md). Here the sign matrix is used in full, without spectral truncation. The graph of pairs can be arbitrary, including a subgraph of a cut. The price is $N=O(n^2)$ rather than $N=o(n^3)$. We construct maps that are inverses on the sign vectors up to vanishing Hamming error. No actual permutation or Latin completion is asserted.

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$ in the half regime. Use the shadows $F,G,H$ and signs $f,g,h$ on $XY,XZ,YZ$. At $b\in Y$ use $P_b:A_b\to B_b$ with inverse $T_b$. Use the full denominator for each free variable, also when imposing conditions. Assume $D\subset Y^2$ symmetric with
$$
                  \mathbb E_{b,s}1_D(b,s)K_3(b,s)=o(1)            \tag{1}
$$
for the unsigned statistic of [pair centres §1](pair-centres.md). We restrict to a graph of minimum degree $\delta n$ on its nonisolated vertices $B$ for some fixed $\delta>0$. This loses at most $2\delta n^2$ ordered pairs by successively peeling vertices, so it is available under any positive-density counterhypothesis. Use $B$ only as the set of labels for which the maps are needed.

## 1. Removing one activation from two simultaneous tests

Here is a general observation at $N=O(n^2)$. Draw a triple $(b,c,c')$ by an arbitrary subprobability law on $Y\times Z\times Z$ and an independent uniform $p\in X$. Assume the $(b,c)$ and $(b,c')$ atoms are at most $C/n^2$ for a fixed $C$. For arbitrary indicator masks write
$$
                  W(p,c,c')=U(p,c)U'(p,c').
$$
Then
$$
           \mathbb E F(p,b)W=o(1)\quad\Longrightarrow\quad
                    \mathbb E W=o(1).                            \tag{2}
$$
One may use a bounded number of masks of this form in a union, and a finite-valued mark on the triple by restricting the law separately. In particular a discrepancy of two signed bits with arbitrary prescribed scalar sign is permitted. The two test variables may belong to any sets of order $n$.

**Proof.** Write $q(c,c')$ for the marginal. On $q\le L/n^2$ for fixed $L$ draw independent uniform inputs $c,c'$ and define the conditional subprobability at output $b$ as $n^2\Pr(b,c,c')/\max(1,L)$, zero on the complementary region. Each one-input conditional mean of a given output atom is at most $C/n$. Thus [moving glue §§3–4](moving-glue.md) gives (2) on this region. By a diagonal choice this works up to $L_n/n^2$ for some $L_n\to\infty$ arbitrarily slowly. If the remaining mass of $W$ stays positive, normalize the remaining law on triples. Its marginal on $b$ is still $O(1/n)$ and the conditional atom of $b$ at $(c,c')$ is at most $C/L_n$. Apply [fresh flip (5)](../fresh-flip.md) to the row set $\{p:W=1\}$ at this pair. Since $1+N/n^2=O(1)$, this contradicts the assumed positive mass. This last step is where growing pair densities cease to cause a loss.

A marginal is called uniformly integrable here when it charges every sequence of sets of vanishing uniform mass by $o(1)$. On a finite varying space this is equivalent to vanishing tail mass above a density bound as the bound tends to infinity, in limsup. Thus it suffices to assume both marginals in (2) are uniformly integrable, by truncating them at each fixed bound before letting that bound grow.

We may freeze an additional index $d$ and let the masks and scalar depend on it. If the joint marginals $(d,b,c)$ and $(d,b,c')$ are uniformly integrable against uniform measure, first truncate, then select a fibre $d$ if the result fails. Multiplying the fixed-fibre law by $n$ and dividing by the fixed density cap gives admissible subprobability laws. No independence of $b$ and $d$ is needed.

## 2. Simultaneous coverage of any fixed tuple of holes

For fixed $m$ and a free tuple $(b,a_1,\ldots,a_m)$ with $b\in B$, the quantity
$$
        n^{-1}\sum_{s\in D_b}\prod_{j=1}^m
                   F(a_j,s)H(b,P_s a_j)                          \tag{3}
$$
stays away from zero in probability, using zero for an undefined factor. That is, the limsup fraction below $\eta$ tends to zero as $\eta\downarrow0$. This part needs only subcubic $N$ and the degree condition on $D$.

Indeed start on any positive-mass restriction on the whole tuple. The mean before imposing any $H$ terms is positive, since the normalized size of $D_b$ intersected with all the indicated neighbourhoods equals $2^{-m}|D_b|/n+o_{L^1}(1)$. To see this replace the last neighbourhood by half against the previous intersection, taking absolute means over the last row by cut, and iterate. For each new $H$ term freeze the other rows. Use $(a_j,s)\mapsto P_s a_j$ as the second Latin table and $b$ as test. The original tuple mark is now a mask on $(a_j,b)$, the other requirements are on $(s,b)$, and the remaining entry is required by definition. Thus either sign can be imposed by moving glue. This gives positive mass after imposing all the terms and proves the claim by using small sublevel sets as the original restriction.

For a hole $F(a,b)=0$ each such $s$ gives a triangle
$$
            (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad (b,s)\in D, \tag{4}
$$
with all three outer pairs missing, except on $o(n^3)$ choices by the ordinary flips. Indeed $t=P_s a,\ r=T_b t$, and the flip at $t$ gives $F(r,s)=1$, followed by the other two flips. Each exceptional angle fixes its triangle if the third edge is present. For finitely many holes the other rows add at most $n^{m-1}$ choices per exception. Thus (3) also holds for the simultaneous valid choices on tuples of holes. By interchanging $X,Z$ the dual holds for holes $b,c$.

## 3. Agreement at individual holes

On the entire list (4), for independent $p$ on $A_b$ outside negligible mass,
$$
                       g(p,c)=g(a,P_b p).                         \tag{5}
$$
For clarity this follows already from [adaptive triangles §7](../adaptive-triangles.md) for the version with $F(p,s)=1$. At bounded own multiplicities the one-test argument of [cross patterns §5](cross-patterns.md) excludes positive mass. Trim a vanishing fraction so that multiplicity tends uniformly to infinity. At fixed $(a,b,c)$ the inner labels $s$ are distinct. Their marginal atoms are $O(1/n)$ on normalizing a positive list since $(b,c,s)$ is a key. Apply fresh flip (5) with this conditional law to the discrepancy set on $A_b$. This proves (5) without $F(p,s)$. Equivalently one can use the stronger lower-tail result for $m_D/n$ in [triangle overlays §1](../triangle-overlays.md) and the cut. In the following only (5) is needed.

At uniform holes $(a,b)$ in the indicated label set draw two independent triangles from (4) there, obtaining $c,c'$. Ignore empty holes which have negligible mass by §2. The single triangle law is uniformly integrable against full triangle counting by (3) at $m=1$. Both $(b,c)$ and $(b,c')$ marginals are therefore uniformly integrable since $(b,c,s)$ is a key. By (5), $g(p,c)=g(p,c')$ up to vanishing mean error on $F(p,b)=1$. Now (2), splitting by the two discrepant patterns, implies
$$
              \mathbb E d_Z(c,c')=o(1),\qquad
       d_Z(c,c')=\Pr_p\{g(p,c)\ne g(p,c')\}.                      \tag{6}
$$
The dual gives the analogous statement in normalized row distance $d_X$ when resampling $a$ at a hole $b,c$. No compactness of the neighbourhoods of $D$ has been used.

Choose $\Phi_b(a)=P_b a$ on real entries and a representative column from (4) at each nonempty hole. There is a choice giving
$$
                  Z_{\Phi_b a}\simeq Z_c
              \quad\text{on (4)},\qquad Z_c=g(\cdot,c),           \tag{7}
$$
with the image law of $(b,\Phi_b a)$ uniformly integrable for uniform $b,a$. Here and below $\simeq$ for sign vectors means vanishing mean normalized Hamming distance in the specified full law. A direct selection is to take the most frequent value of $c$ among the list at the hole, breaking ties arbitrarily. By the lower tail for $m_D/n$ cited above and (3), this frequency divided by $n$ stays away from zero in probability on holes. Indeed on a positive subfamily where the maximum count was $o(n)$, (3) would give a positive list mass with such a multiplicity. On the region with maximum at least $\eta n$, this choice has density at most $1/\eta$ relative to drawing a random triangle at the hole. This gives (7) by (6) and uniform integrability of the image law by the key bound. The same selection on the dual side gives $\Psi_b(c)$, extending $T_b$ and satisfying $X_{\Psi_b c}\simeq X_a$ on (4), with $X_a=g(a,\cdot)$. Fill empty holes by any value on the corresponding missing side, which has equal size. The selected representative triple on nonempty holes is itself sampled with uniformly integrable mass against the law of (4) by counting its occurrences. Thus
$$
                 X_{\Psi_b\Phi_b a}\simeq X_a,\qquad
                 Z_{\Phi_b\Psi_b c}\simeq Z_c .                    \tag{8}
$$
The compositions here need not be identity on the underlying point sets.

## 4. Skew at two holes without a triangle in the label graph

We claim on uniform $b\in B$, $x,p\in X$,
$$
            f(x,b)g(p,\Phi_b x)\simeq -f(p,b)g(x,\Phi_b p).       \tag{9}
$$
This is the angular flip at two actual rows and (5),(7) at one hole. For two holes $x,p$ use (3) and pick a **common** $s$ giving valid triangles. Write
$$
     t=P_s x,\quad u=P_s p,\quad r=T_b t,\quad r'=T_b u,\quad
                       c=P_s r,\quad c'=P_s r'.
$$
The three actual flips give
$$
     g(x,c')=-g(r',t),\qquad g(p,c)=-g(r,u),\qquad
                       g(r',t)=-g(r,u).
$$
All but $o(n^4)$ choices satisfy these identities. The first bad angle fixes $(x,r',s)$ and leaves only $b$ free since $u=P_b r'$ recovers $p$. Use the same argument for the second. The last fixes $(b,r,r')$ and leaves only $s$ free. In (7) the other test row is free before imposing the second triangle, so the two replacements cost $o(n^4)$ as well. This proves (9) by the lower-tail property at two holes. It is important that only the two labels $b,s$ are needed. The dual skew at $\Psi_b$ follows by transposition.

## 5. Full anticommutation on the selected graph

For sign vectors on $Z$ and $X$ respectively use the linear maps
$$
     (V_b u)(p)=-f(p,b)u(\Phi_b p),\qquad
     (W_b v)(t)=-h(b,t)v(\Psi_b t).
$$
Skew says
$$
          V_b X_x\simeq f(x,b)Z_{\Phi_b x},\qquad
          W_b Z_t\simeq h(b,t)X_{\Psi_b t}.                       \tag{10}
$$
These are signed coordinate substitutions. We use $W_b$ as a reverse substitution, not an adjoint. The two compositions in (8) and equality of the corresponding incidence signs give $W_bV_b X_x\simeq X_x$ and $V_bW_b Z_t\simeq Z_t$. Indeed bounded errors vanishing in mean may be evaluated at the indicated images by uniform integrability. This applies to any fixed length of substitutions when the independent full law on the starting point and the labels is used before restrictions. More explicitly, on the full product with all the labels, replacing the free point by its image under one indicated substitution sends uniform measure to a uniformly integrable law. This property composes since inverse images of vanishing sets are vanishing sets. The same label may be used more than once. In transferring vector errors one checks the free evaluation coordinate in addition to the starting point, with the two coordinate maps acting separately at fixed labels.

Then in the full law on $b,d,x$ restricted to $bd\in D$ we have
$$
                  W_b V_d X_x\simeq -W_d V_b X_x.                 \tag{11}
$$
First suppose $x\in A_b\cap A_d$. Put $t=P_d x,\ u=P_b x$. If $H(b,t)=0$ and $H(d,u)=1$, put $a=T_d u$. The resulting triangle $(a,d,u),(x,b,u),(x,d,t)$ lies in (4) up to negligible error. Hence $W_b Z_t\simeq-X_a$ and $W_d Z_u\simeq X_a$. By (10) this proves (11) in this case. Interchange labels for the other orientation. The exceptional flip costs $o(n^3)$, and each incident cell has at most $n$ lifts in this calculation.

Now evaluate (11) at an independent $z\in Z$. The two sides are signed values of $g(x,c),g(x,c')$ at
$$
                    c=\Phi_d\Psi_b z,\qquad c'=\Phi_b\Psi_d z ,
$$
with scalar signs depending only on $b,d,z$. Their marginals on $(b,d,c)$ and $(b,d,c')$ are uniformly integrable by the preceding composition argument. To remove the factor $F(x,b)$, freeze $d$, keeping $F(x,d)$ as a mask and the graph as part of the law. Apply (2) to each discrepancy pattern. Next freeze $b$ and remove $F(x,d)$ in exactly the same way. This proves (11) without either restriction. Interchanging $X,Z$ proves
$$
                  V_b W_d Z_z\simeq -V_d W_b Z_z .
$$
Unlike the global projection proof in [anticommuting paths §4](../anticommuting-paths.md), one cannot swap an arbitrary pair of letters here. The selected graph may be bipartite.

## 6. Consequence for the diagonal with varying masks

Use [compact pairs §2](compact-pairs.md) through its fixed $t,u$ table. Write $a=T_i t=T_l u$, $p=T_j u$, $w=P_i p$, $v=P_l p$. Put $S_k=T_k u$, $X'_k=T_k t$ and $J_i=\{k:t,u\in B_k,\ ik,lk\in D\}$. In the cited notation we improve its (5) to
$$
       j\in B_{vw}\cap J_i,\qquad |B_{vw}\cap J_i|=o(n),
 \qquad B_{vw}=\{k:t,u\in B_k,\ g(S_k,v)\ne g(X'_k,w)\}.          \tag{12}
$$
There is **no** remaining $F(p,k)$ activation. Indeed on a symbol angle $(a,i,t),(X'_k,k,t)$ with $ik\in D$, exactly one cross is real and the other is a hole. By (7) applied to the associated triangle, we have
$$
       f(a,k)Z_{\Phi_k a}\simeq -f(X'_k,i)Z_{\Phi_i X'_k}.
$$
Apply (9) at $i$ with $p$ active to obtain $g(X'_k,w)=f(a,k)g(p,\Phi_k a)$, apart from negligible errors. At $l,u$ the same comparison gives $g(S_k,v)=f(a,k)g(p,\Phi_k a)$. For the first comparison the indices $i,t,k,p$ leave only $j$ free since $p,j$ give $u$, and $a,u$ give $l$. For the second, $l,u,k,p$ leave only $t$ free since $p,u$ give $j$ and $a,t$ give $i$. Thus the total error is $o(n^5)$. The diagonal exception at $k=j$ itself is forced by the flip of the two edges at $i$, as in compact pairs. Choose fibres and trim as there.

This immediately excludes bounded repetitions of $(v,w)$ with **no** neighbourhood covering assumption. Otherwise at fixed $t,u$ write the positive-density retained positions as $(i,w)\mapsto v$. Given $i$ the output occurs at most once and given $w$ at most the fixed repetition bound. Use [moving glue §4](moving-glue.md) on $g(S_k,v)$, with the mask $k\in J_i$ and the bit $g(X'_k,w)$, splitting the latter by sign. The map $k\mapsto S_k$ is injective on the common domain, so use $S_k$ as the independent test point and set the masks to zero elsewhere. The total tested mass is positive by $|J_i|\ge dn$. This contradicts (12).

A remaining obstruction in this table alone is unbounded sublinear repetition of $(v,w)$. The set of admissible $k$ depends on $i$. Membership of $j$ in that set still permits a single exceptional test at each position. The preceding conclusions do not permit treating (11) as an anticommutation law on the whole label square.

## 7. Checks and continuation

[DATA] [check_local_completion.py](check_local_completion.py), seed 1157303, verifies the triangle keys, the active branch and both scalar formulas on 192 partial Latin squares. The 7,588 two-hole tests keep every error, with the parity of the five errors agreeing with the final discrepancy. The test also covers 351,544 individual legs of the comparison in §6. These are finite bookkeeping checks, with no bound on the asymptotic errors. [Prism scales](prism-scales.md) gives further restrictions on the residual range in §6. [One branch](one-branch.md) concerns the **global** small-reversal hypothesis at subcubic count.

