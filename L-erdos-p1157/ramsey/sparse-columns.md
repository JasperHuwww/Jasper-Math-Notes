# Sparse approximation of both adjacent signs at one spectral scale

[PROOF, provisional hand proof] We use the reduction and compressed projection of [band quotient §§7–8](../band-quotient.md) and the mask estimate of [crossed spectrum §7](crossed-spectrum.md). The conclusion concerns the reduced examples in that reduction. All vector norms and means are on probability spaces, with ordinary matrix traces.

## 1. Statement

Consider the tripartite half regime with $N=o(n^3)$ as in [half cap §7](../half-cap.md). Let $f_k=f(\cdot,k)$ on $X$ and $h_k=h(k,\cdot)$ on $Z$. Use a random $w$ projecting to a uniform label $i$ and fixed signed matchings
$$
     (B_w v)(x)=1_{A_i}(x)c_w(x)v(P_i x),\qquad |c_w(x)|=1.
$$
Assume that for a set of $(w,k)$ of probability at least $\alpha>0$, with $k$ sampled independently and uniformly,
$$
            f_k(x)=s_{wk}c_w(x)h_k(P_i x)
                       \qquad(x\in A_i,\quad s_{wk}\in\{\pm1\})     \tag{1}
$$
up to a vanishing fraction of errors in the full denominator. This includes both cases of crossed spectrum §7, in particular the pair and triangle cases of band quotient. Suppose $f/n$ and $h/n$ are concentrated on one common singular rank scale $s=s_n$ in the sense of (10) of band quotient. Thus for every fixed $\delta>0$ the squared singular mass outside $[s/C,Cs]$ is at most $\delta$ for some fixed $C$ and all large $n$. In the reduced examples $s\to\infty$ by cut and $s=o(n)$ by crossed spectrum.

**Claim.** Given any fixed $\eta>0$, each of $f,h,f^\top,h^\top$ has an approximation of normalized mean squared error at most $\eta$ with the following property. There is a dictionary of at most $C_\eta s$ vectors, each with entries in $\{-1,0,1\}$. Every approximating column is a linear combination of at most $C_\eta$ of those vectors with coefficient absolute sum at most $C_\eta$. Constants may depend on $\alpha$ and the scale tightness. For $f_k,h_k$ on a common linear-sized set of labels the dictionaries can consist of actual columns on that set. On the full arrays the argument gives restrictions of reindexed columns with signs. It does not assert that a bounded number of columns suffice for the entire matrix.

One consequence is that at fixed normalized Hamming accuracy $\eta$, the rows, and separately the columns, of both signs can be covered up to $\eta n$ exceptions by $O_\eta(s^{C_\eta})$ balls. First take the squared error small compared with $\eta^2$, round each coefficient to a fine fixed mesh using the norm bounds, then take the sign of the sum with a fixed tie rule. Each mismatch costs at least one unit of squared error at that entry. Apply Markov and count the possible rounded combinations. One can choose actual centres by doubling the radii. In particular at $s=n^{o(1)}$ this gives $n^{o(1)}$ covering numbers at each fixed tolerance. It gives no such sublinear bound for every $s=o(n)$.

## 2. A residual test on every dense subset

For the proof in one direction take $v_k=h_k$ and $u_k=f_k$. We can interchange them using adjoints. Write $d_k$ for the selected probability of $w$ at $k$, and $e_k$ for the squared error in (1) with the two indicators included. Keep a common set $K$ with $|K|\ge\alpha n/2$, $d_k\ge\alpha/4$, $e_k=o(1)$ uniformly, for large $n$. This is possible by averaging and Markov. Fix $\beta,\rho>0$. Let $D\subset K$ with $|D|\ge\beta n$. For each $k\in D$ take **any** subspace $W_k$ of the input space and let
$$
                r_k=v_k-\Pi_{W_k}v_k,\qquad \|r_k\|\ge\rho .
$$
Set $r_k=0$ outside $D$. There is a constant $\gamma>0$ independent of the subspaces and of $D$ such that
$$
     \#\{(k,l)\in D^2:|\langle r_k,r_l\rangle|\ge\gamma\}
                                \ \gg n^2/s .                       \tag{2}
$$

Indeed the mask calculation in [crossed spectrum (10)](crossed-spectrum.md), keeping the actual test value, gives on $D$
$$
   (\mathbb E_w|\langle u_k,B_w r_k\rangle|^2)^{1/2}
        \ \ge\ \tfrac12 d_k\|r_k\|^2-\sqrt{e_k}-\lambda_H/2 .
$$
This uses $\langle v_k,r_k\rangle=\|r_k\|^2$ and $\|r_k\|\le1$. Hence the mean square over $w,k$ has a fixed positive lower bound. Choose $C$ large enough that replacing $u$ by its singular truncation $u'$ on $[s/C,Cs]$ retains a lower bound $p>0$, by the triangle inequality and contraction. This choice precedes $\gamma$. The columns $u'_k$ have probability norm at most one by projection, and their covariance has operator norm at most $C/s$ by the lower rank cutoff and total singular energy one.

Let $\Pi$ project onto the span of $u'_k$ and $L=\mathbb E_w B_w^{\otimes2}$. The estimate [band quotient (12)](../band-quotient.md) still gives
$$
      \|(\Pi\otimes I)L\|_{\rm HS}^2\le Cs.
$$
Indeed expand over two independent draws $w,w'$. The second trace $\operatorname{tr}(B_w B_{w'}^*)$ vanishes for different labels, since their supports are disjoint. Equal labels have probability $1/n$, and the traces with and without $\Pi$ are bounded in modulus by $Cs$ and $n$, respectively. Pairing with the cross covariance of the tensor squares gives
$$
    p^2\le Cs\,\mathbb E_{k,l}
                \langle u'_k,u'_l\rangle^2\langle r_k,r_l\rangle^2. \tag{3}
$$
In particular $\mathbb E_{k,l}\langle u'_k,u'_l\rangle^2\le C/s$, so choosing $\gamma$ small first forces $\gg n^2/s$ pairs with high residual correlation, counted with the first squared correlation as weight.

Each weight is at most one, proving (2). We do not impose an additional lower threshold on the $u'$ correlations, since the residuals need not have the same covariance bound. Some $l\in D$ has
$$
              \#\{k\in D:|\langle r_k,r_l\rangle|\ge\gamma\}
                            \ \ge\ c n/s.                          \tag{4}
$$
No maximum degree bound for this residual graph is needed.

## 3. Building the dictionary in a bounded number of rounds

Start with $W_k=0$ on $K$. At the start of each round let $D$ consist of the probes having residual norm at least $\rho$. Keep the residuals fixed throughout that round. While $|D|\ge\beta n$, take a centre $l$ by (4) and remove a group of $\lceil c n/s\rceil$ of its qualifying probes from $D$, decreasing $c$ once if necessary. Record $r_l$ for all members of this group. The centre may be included since $\|r_l\|^2\ge\rho^2$ and $\gamma$ may be decreased to be at most $\rho^2$. The remaining probes still satisfy the same hypothesis, which is why (4) was needed on every sufficiently large subset. There are $O(s)$ centres in this round and each label is in at most one group.

At the end of the round adjoin the recorded vector to the respective subspaces. For each updated $k$, the new unit direction is
$$
                 z=\frac{(I-\Pi_{W_k})r_l}{\|(I-\Pi_{W_k})r_l\|}.
$$
The denominator lies in $[\gamma,1]$ since $r_k$ is perpendicular to $W_k$ and (4) holds at this pair. The squared projection gain is at least $\gamma^2$. At most $\beta n$ currently bad probes miss the update per round. After $R>2/\gamma^2$ rounds some round began with fewer than $2\beta n$ bad probes, or their number is at most $2\beta n$ at the end. Indeed if the final number is $b$, these probes were bad throughout, hence $R(b-\beta n)\gamma^2\le b$. The norms never increase. The normalized squared error on $K$ with full denominator is at most $\rho^2+2\beta$.

The dictionary consists of the original $v_l$ of all recorded centres. Each recorded $r_l$ uses $v_l$ and the earlier directions of $W_l$. Keep orthonormal directions for every $W_k$ by the displayed recursion. At round $j$ each new direction expands into one original centre column and at most $2(j-1)$ earlier directions, with coefficients bounded by $1/\gamma$ before recursive expansion. This follows by writing out both projections. Thus the number of columns and coefficient absolute sum per direction are bounded solely in terms of $R,\gamma$. The final projected vector uses at most $R$ such directions with coefficients of modulus at most one. This proves the claim on $K$ to any fixed requested accuracy. The use of parallel rounds bounds the depth of these expansions independently of $s$.

## 4. Transporting the approximation across an angle

Here is a general extension argument at half density. Write $A(x,k)=f_k(x)$. Suppose for every fixed $\delta>0$ that there is a dictionary as in §1 approximating the columns on $K$ with
$$
              n^{-2}\sum_{x\in X}\sum_{k\in K}
                      |A(x,k)-D(x,k)|^2\le\delta .
$$
Assume $|K|\ge\kappa n$ with fixed $\kappa>0$. At pivot $t$ let $N_t:X\to Y$ be the partial matching with inverse $T_t$. On active rows $y$ and labels $l$ the flip is
$$
                  A(y,l)=-A(T_t l,N_t y)                           \tag{5}
$$
apart from $o(n^3)$ errors. Call $t$ usable at $(y,l)$ when $N_t y\in K$ and $H(l,t)=1$. All but $o(n^2)$ pairs $(y,l)$ have at least $\kappa n/8$ usable pivots. Indeed by cut of $F$, most $y$ have $(|K|/2)+o(n)$ distinct pivots for the first condition. For fixed $y$ remove $H$ at factor one half with mean absolute error $o(n)$ over $l$ by its cut bound, uniformly in the chosen set of pivots.

Draw $m$ independent uniform pivots. On a given row $y$ use the first usable pivot at each $l$, approximating by $-D(T_t l,N_t y)$ there, and zero on leftovers. The expected fraction left is at most $(1-\kappa/8)^m+o(1)$. For a fixed pivot the map $(y,l)\mapsto(T_t l,N_t y)$ is injective on the usable domain. Thus the expected normalized squared error on covered pairs is at most $2m\delta+o(1)$ by (5) and the squared triangle inequality. First choose $m$ and then $\delta$. Some choice of the pivots suffices.

For a fixed $y$ the set of allowable pivot indices before testing $H$ is a subset of $[m]$. Given this subset, the masks selecting the first available index depend only on $l$. Include in the new dictionary all old vectors reindexed by $l\mapsto T_t l$ and restricted by all these masks, negating and zero-padding. The size multiplier is at most $m2^m$. At each row the sparsity and coefficient absolute sum increase by factors at most $m$. This gives the full row conclusion. Apply the same argument to the transpose with all rows available to get the full column conclusion. Run §§2–4 also on adjoints and use the angle on the other projection to obtain the assertion for both signs.

The proof uses activation of one row at a time. For a product of several rows, simultaneous membership of their images in $K$ may fail, even though each row has many usable pivots. We do not use (5) to extend all degrees of [crossed spectrum (11)](crossed-spectrum.md) globally.

## 5. Splitting auxiliary labels while retaining the groups

[LITERATURE and application] The sign estimate relayed from [FiniteMatrixSignsKit, PR 998](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/998/files) suggests balancing all fixed common neighbourhoods at once. The patch itself was inaccessible in this session. We rely on no Lean declaration. For $M$ given nonzero real test rows $a$ the bound $\sqrt{2\log(2M)}\|a\|_2$ for the absolute signed sum follows directly from independent uniform signs. Use $\cosh x\le\exp(x^2/2)$ and the two-sided exponential bound, which is strict at a positive threshold for a nonzero row. A union bound suffices. Here the row norm is the ordinary Euclidean norm. Applied to common neighbourhood indicators $1_{S_{ij}}$ alone this can lose the entire signal for sets of size $o(\log n)$.

There is a second family in §3. Every group there has size $\gg n/s$, possibly much smaller than $\log n$. But each label is in at most $R$ groups per direction. We can retain **all** these groups with bounded error and still balance polynomially many other tests. This is a special case of the column-sparse rounding and concentration principle of [N. Bansal, On a Generalization of Iterated and Randomized Rounding, Theorem 5.1 and Corollary 5.2](https://arxiv.org/pdf/1811.01597#page=13), with fractional vector $1/2$. We include an elementary version at the full-denominator scale for the present application. No novelty is claimed for the rounding statement.

**Finite version.** Take $N$ labels, $M\ge1$ prescribed test rows in $[-1,1]^N$, and any matrix $A$ whose columns have absolute sum at most $L\ge1$. There is a common vector $\chi$ of signs with
$$
     \|A\chi\|_\infty\le 9L,\qquad
       |\langle a,\chi\rangle_{\rm sum}|
          \le 2\sqrt{N\log(4M)}+7
                       \quad\text{for all prescribed rows }a.      \tag{6}
$$
In this section inner products are ordinary sums.

Start at $x=0$, with step $\delta=1/N$. Freeze positions with $|x_i|\ge1-\delta$. While $m\ge4$ positions are alive, keep the constraints of being perpendicular to the current $x$ and to every row of $A$ having absolute sum over the alive positions more than $4L$. There are at most $m/4$ such rows by summing down columns. Inside the alive coordinate space the resulting subspace has dimension $d\ge m-1-m/4\ge m/2$. Use a fresh independent sign on each member of an orthonormal basis of this subspace and take their signed sum divided by $\sqrt d$ as direction. Its norm is one. Move by $\delta$ in that direction. The coordinates stay in $[-1,1]$ and squared norm increases by exactly $\delta^2$, so at most $N/\delta^2$ steps occur. Fill unused steps by zero increments.

For any test row its increment in the sum has conditional exponential moment at argument $t$ at most
$$
           \exp(t^2\delta^2 m/(2d))\le\exp(t^2\delta^2).
$$
Use the signed basis expression and the projection norm bound on its $m$ active coordinates. Iteration and exponential Markov in the two directions give tail at most $2\exp(-z^2/(4N))$ at $z>0$. Put $z=2\sqrt{N\log(4M)}$ and use a union bound. Rounding frozen entries to the nearer sign costs at most one per test in total. The final fewer than four active positions cost at most six. For each row of $A$, its sum was zero until its alive absolute mass fell to at most $4L$. Subsequent changes on those remaining coordinates cost at most $8L$, and rounding the already frozen coordinates costs at most $\delta NL=L$. If the walk ends before release, the final alive mass is at most $3L$ since each entry is bounded by $L$. This proves (6).

Apply (6) to all group indicators for the two directions of §3. One may include the two coefficient matrices on the label axis as further rows of $A$ using the coefficient absolute-sum bounds, increasing $L$ by a fixed amount. In the other family include the constant one, all indicators of common neighbourhoods, all fixed matching profiles with zero padding, and any polynomial number of fixed bounded functions of the individual label. The split preserves every group's size up to additive $O(1)$ relative to its half, and preserves each of the other sums to $O(\sqrt{n\log n})$. For fixed dictionary atoms the sum of their coefficients also splits with $O(1)$ error. In particular with bounded atoms the predicted sum of columns at any coordinate splits to $O(s)$ total error, by summing over the dictionary.

One can also take a growing number $q$ of parts, a power of two. Recursively bisect with the same tests restricted to the current part. The $A$ errors along a branch sum with geometric weights to $O(L)$. If $q\le n/(\log n)^2$, each test differs from its original sum divided by $q$ by $O(\sqrt{(n/q)\log n})=o(n/q)$. Indeed at depth $j$ the sizes are at most $2n/2^j$ by induction using the constant test. The next error is at most half the preceding error plus $O(\sqrt{(n/2^j)\log n})$, giving the stated estimate by summing the geometric series, which also closes the induction. Thus for small enough fixed $c>0$ the largest power of two at most
$$
                   \min\{c n/s,\ n/(\log n)^2\}
$$
tends to infinity and **each part hits every group**. The aggregate coefficient error per dictionary stays $O(s)$. Taking $q=o(n/s)$ makes that error $o(n/q)$ too.

These colours are auxiliary. The construction retains the actual signs in (1) and (5), and the tests and groups are chosen before the split. It gives no relative accuracy on arbitrary individual tiny common neighbourhoods, no control of every adaptively selected mask, and no operator norm estimate by itself. For instance the indicator of the positive colour chosen after the split has signed sum about $n/2$. Neither this colouring nor sparse approximation resolves the one-scale case.

## 6. Finite checks

[DATA] [check_sparse_columns.py](check_sparse_columns.py), seed 1157248, used exact rational arithmetic for 112 compressed projection tests with signed matchings and 311 residual updates, including 152 updates from a different centre. It checked the expansions in original dictionary entries, orthogonality and the lower bound on gain. The pivot test used 5,072 covered and 3,888 uncovered entries, with actual flip errors retained. For (6) floating point diagnostics on three trajectories gave 4,617 steps, 2,957 with active list constraints. They checked the dimension, conservation on the active lists, squared norm increments and final bounds on those samples only. The probability bound in (6) follows from the proof. Neither the walks nor these finite partial tables establish an asymptotic claim.
