# Finite blocks from a persistent angular obstruction

[JOINT PROOF, provisional hand proof for independent audit] This extends the two-colour argument of [angular blocks §4](angular-blocks.md) to an arbitrary number of components, using the additional fact that the component names agree on the matchings of a positive fraction of the labels. The test only has to keep missing **one** component, which may change at each word.

## 1. Statement

Use the single-host setting of [angular blocks §§1–3](angular-blocks.md) at $N=o(n^3)$. In particular $E\subset X\times Y\times Z$ is a partial Latin square in the half regime, and the matching at symbol $t$ is $N_t:X\to Y$ with inverse $T_t$. The sign comparison has the form
$$
     f(x,k)=s_{wk}c_w(x)h(k,P_i x)
             \qquad (k\in S_w,\ x\in A_i)
$$
apart from a vanishing fraction in the full denominator. The pivot $i$ has uniform marginal, $P_i$ is the actual matching at that pivot, and the auxiliary data are chosen independently of the fresh probe $k$. Assume **any positive lower comparison density**.

**Conclusion.** On a subsequence there are fixed $q\ge2$ and partitions $X=\bigsqcup_{a=1}^q X_a$, $Y=\bigsqcup_{b=1}^q Y_b$, with all parts of size $(1/q+o(1))n$, and permutations $\pi_t$ for which
$$
        (x,i,t)\in E,\quad x\in X_a
                    \quad\Longrightarrow\quad i\in Y_{\pi_t(a)}
                                                                    \tag{1}
$$
apart from $o(n^2)$ edges. In particular with $Z_{ab}=\{t:\pi_t(a)=b\}$, each $X_a,Y_b,Z_{ab}$ gives an induced half-regime host, as in angular blocks (6). There is no assertion at this stage that all the selected comparisons stay in a single such host.

Here are the only inputs needed beyond the three shadow cuts and the partial Latin property.

* There is a dense strip $S\subset Y$ with density tending to $s>0$. There are fixed $r\ge2$ and paired partitions into $X_j^*,Z_j^*$ of positive limiting proportions. For every fixed odd length $l$ take a word of independent uniform angular letters, starting with $T_t$ on $Y$ and alternating with $N_u$. Write $R_\omega$ for the image of $S$ under the resulting partial injection into $X$. Then
$$
             \mathbb E_\omega\min_j |R_\omega\cap X_j^*|/n=o(1).
                                                                    \tag{2}
$$
* There is a subset $I\subseteq Y$ of limiting density $\delta>0$ such that on all but $o(n^2)$ edges with $i\in I$, $x$ and $t$ have the same starred index.

To get these inputs, take one typical strip and a typical probe of positive limiting degree $d$ from angular blocks (5). For the selected matching union use the step weights $P(i,k)$ there and keep $I=\{i:P(i,k)\ge d/2\}$. This set has positive lower density by the mean weight. Its off-block mass is negligible by the positive threshold. Alternatively in the argument for (2) one can use the actual weights $D(i,k)$ without any step replacement. In that case the component size lower bound is $d$ instead of $2d$ and the same two inputs hold. Thus no bound for the rectangle density is essential here. The argument below specifically uses that the $t$ in the second input is the angular symbol in the first.

## 2. A nonconstant covariance with negligible loss in one step

For each fixed $l\ge1$ end on $V=X$ for odd $l$ and $V=Y$ for even $l$. Define
$$
    w_\omega(p)=2^l1_{R_\omega}(p),\qquad
    C_l(p,p')=\mathbb E_\omega w_\omega(p)w_\omega(p'),\qquad
    B_l=C_l-s_n^2,\quad s_n=|S|/n .
$$
Kernels act by probability averages and their Hilbert-Schmidt norms are the probability $L^2$ norms on pairs. For each fixed length we have
$$
    \mathbb E_\omega w_\omega=s_n+o_{L^2(p)}(1),\qquad
    \mathbb E_{p'} B_l(p,p')=o_{L^2(p)}(1),\qquad
    \|(C_l-1)_+\|_2=o(1).                                         \tag{3}
$$
For the first two, the mean mass of $w_\omega$ over $p$ tends to $s_n$ in absolute mean over words, by the domain cut of each fresh matching. For the image probability at fixed $p$ the last fresh matching counts the shadow degree of $p$ into the previous image divided by $n$. Use the other shadow cut uniformly and then average. Boundedness at the fixed length gives the stated norms. For the third estimate, the full image mask of a uniform word satisfies the word cut of angular blocks §3, using the inverse word. Thus the mean product of two such masks on $p,p'$ for the **same** word equals $4^{-l}+o_{L^1(p,p')}(1)$ by its (11). The smaller product for the image of $S$ is bounded by the full product. This proves (3). In particular $B_l$ differs by $o(1)$ in $L^2$ from a bounded kernel of entry bound one, even though the elementary bound $4^l$ grows with $l$.

Write $M_t$ for the pullback from $Y$ to $X$ at $N_t$, with zero padding, and $G_t,H_t$ for the two active masks. For even $l$,
$$
      C_{l+1}=4\mathbb E_t M_t C_l M_t^*,\qquad
      B_{l+1}=4\mathbb E_t M_t B_l M_t^*+o_{L^2}(1).              \tag{4}
$$
The second relation uses $4\mathbb E_t G_t(x)G_t(x')=1+o_{L^2}(1)$. For odd $l$ interchange the sides. In each direction
$$
 \begin{split}
 \mathbb E_{t,x,x'}G_t(x)G_t(x')
    |B_{l+1}(x,x')-B_l(N_t x,N_t x')|^2
       &=\tfrac14(\|B_l\|_2^2-\|B_{l+1}\|_2^2)+o(1) ,
 \end{split}                                                       \tag{5}
$$
displayed for even $l$. Expand the square. For each individual square use the two-point mask estimate on its own side after reindexing. The mixed term is exactly the pairing in (4) up to vanishing error.

Pass to limits of the norms at every fixed length. They are nonincreasing by (5), and bounded by (3). There is a fixed $c>0$ such that at every fixed odd length
$$
        \max_j \langle 1_{X_j^*},B_l1_{X_j^*}\rangle
                            \ge c-o_l(1).                          \tag{6}
$$
In fact these quantities are the second moments of $\langle w_\omega-s_n,1_{X_j^*}\rangle$ up to vanishing error by (3). At least one of the $r$ seed masses in (2) is negligible in probability, and after the factor $2^l$ at fixed $l$ the minimum still vanishes. The target means $s_n|X_j^*|/n$ have a uniform positive lower bound. Sum the second moments and divide by $r$. There is no interchange of an unbounded word length and a sparse error in this argument.

Choose $l$ even tending to infinity sufficiently slowly with $n$, preserving (3)–(6) at $l,l+1$ and making the loss in (5) vanish. Choose one fixed index attaining (6) on a further subsequence. Denote its indicators by $A(x),B(t)$ on the starred parts of $X,Z$. Replace $B_{l+1},B_l$ by their entrywise clippings to $[-1,1]$ followed by orthogonal centering on both axes. Denote the resulting symmetric kernels by $K_X,K_Y$. By (3) the replacements cost $o(1)$ in $L^2$, hence also in the matched norm of (5) by partial injectivity. They are bounded by four, centred, and have negative eigenvalues of magnitude $o(1)$ since before clipping the centred $C_l$ was positive semidefinite. We have
$$
 \begin{split}
 \langle A,K_X A\rangle&\ge c-o(1),\\
 \mathbb E_{t,x,x'}G_t(x)G_t(x')
        |K_X(x,x')-K_Y(N_t x,N_t x')|^2&=o(1).                    \tag{7}
 \end{split}
$$

## 3. Orthogonal transport in fixed dimension

For every fixed integer $b\ge1$, the comparison in (7) holds also for the operator powers $K_X^b,K_Y^b$ in kernel units. Induct by writing the next power as a single contraction over an intermediate point $p$. At fixed $x,x'$ the integrand in this new variable is bounded and independent of $t$. Insert $2G_t(p)$ with vanishing absolute-mean cost by cut in $p,t$. On active triples of positions, replace both factors by their transported versions using (7), the induction hypothesis and boundedness. Make the change $i=N_t p$, giving $2H_t(i)$ in the contraction on the other side. Now **also reindex the two endpoints** by $N_t$, and remove this last mask by the other cut for fixed reindexed endpoints. Vanishing mean absolute error implies the asserted squared error by boundedness for fixed $b$.

Pass to limits of the positive eigenvalues in decreasing order, padded with zeros, on each side. At any fixed positive cutoff there are only boundedly many larger eigenvalues by the Hilbert-Schmidt bound. Choose a common threshold $0<\lambda<c/2$ missing all these limiting eigenvalues. The projections onto eigenvalues above $\lambda$ also satisfy the two-point comparison. Indeed the threshold function on the spectra agrees with a continuous function zero in a neighbourhood of zero, using the fixed gap around the chosen threshold. Divide by the argument and approximate uniformly by a polynomial before multiplying back. The approximation error on the spectra is then bounded by the tolerance times the absolute eigenvalue, so the kernel error in $L^2$ is bounded by that tolerance times the Hilbert-Schmidt norm. Apply the power comparison first, then let the tolerance decrease.

Choose orthonormal eigenfunctions in probability norm for the two finite projections. Let $\xi(x),\nu(i)$ be the resulting coordinate vectors, so the projected kernels are their inner products. Their dimensions are bounded and may be fixed after extraction. Each coordinate has entry bound $4/\lambda$ by its eigenvector equation. The vectors have mean zero and second moment matrix the identity. Also
$$
                         \|\mathbb E_x A(x)\xi(x)\|\gg1            \tag{8}
$$
by (7), since the remaining eigenvalues contribute at most $\lambda$ and the operator norm is at most four.

For a typical $t$, draw $x$ uniformly from the active rows and write $u=\xi(x),v=\nu(N_t x)$. The two second moment matrices tend to the respective identities by the two active cuts on the bounded coordinate products. Write $L_t=\mathbb E uv^\top$ in this law. The mean square difference of the two inner products on two independent draws is the sum of the squared Hilbert-Schmidt norms of the two second moment matrices minus $2\|L_t\|_{\rm HS}^2$. It tends to zero by the projection comparison. The operator norm of $L_t$ is at most $1+o(1)$ by Cauchy. Thus the two dimensions must agree, say at $p\ge1$, and all $p$ singular values tend to one. Choose the orthogonal polar factor $U_t$ (arbitrary orthogonal extension on the null space). Expanding the norm gives
$$
          \mathbb E_{x,t} G_t(x)
             \|\xi(x)-U_t\nu(N_t x)\|^2=o(1).                    \tag{9}
$$
We can choose any orthogonal matrix on the exceptional letters.


## 4. A proper affine subspace with positive mass

Take uniform actual edges $(x,i,t)$ and pass to a limit of the joint laws of
$$
          (\xi(x),A(x)),\qquad(\nu(i),1_I(i)),\qquad(U_t,B(t)).
$$
All spaces are compact with the indicated entry bounds. The single-part marginal laws are the same in the limit as for uniform points of that part, by the half degrees. The three displayed random objects are pairwise independent in the limit by the cuts. Indeed a pair of positions is distributed according to its shadow, by the partial Latin property, and continuous product tests suffice. We do not assume joint independence.

Write the limiting variables as $(u,a),(v,e),(U,b)$, the laws of $u,v$ as $\mu,\rho$ and that of $U$ as $\sigma$. By (9), the agreement of the chosen starred components and (8),
$$
     u=Uv\ \text{almost surely},\qquad
     e(a-b)=0,\qquad
     \alpha=\mathbb E a u\ne0,\qquad \Pr(e=1)=\delta>0.             \tag{10}
$$
For any bounded measurable test $g(v,e)$, pairwise independence gives
$$
 \alpha\,\mathbb E e g(v,e)
   =\mathbb E a u e g(v,e)
   =\mathbb E b Uv e g(v,e)
   =\mathbb E [L v e g(v,e)],\qquad L=\mathbb E bU .
$$
Thus the proper affine subspace $\mathcal H=\{v:Lv=\alpha\}$ has $\rho$ mass at least $\delta$. It has mass strictly less than one since $\mathbb E v=0$ and $\alpha\ne0$.

Two more consequences of pairwise independence will be used:
$$
        U_*\rho=\mu\quad\text{for }\sigma\text{-almost every }U,
        \qquad
        (U\mapsto Uy)_*\sigma=\mu\quad(y\in\operatorname{supp}\rho).
                                                                    \tag{11}
$$
The first follows by conditioning on $U$, using the two independent pairs, and the second similarly by conditioning on $v$. For the second, extend from almost every $y$ to the support by continuity against a countable dense family of continuous tests. No choice of a particular value of a continuous random variable is being conditioned on without this extension.

## 5. From affine subspaces to cells of the host

Let $j$ be the least dimension of an affine subspace of positive $\rho$ mass. By (10), $j<p$. Choose such a subspace $H$ and put $\gamma=\rho(H)>0$. Distinct $j$-dimensional affine subspaces intersect in a null set by minimality. By (11) the corresponding minimum dimension for $\mu$ is the same. On both sides there are finitely many $j$-dimensional affine subspaces of mass exactly $\gamma$, and almost every $U$ bijects the two lists. Pick $y\in H\cap\operatorname{supp}\rho$. For almost every $U$, the point $Uy$ belongs to the union of the list on the $\mu$ side. By the second assertion of (11) this union has full $\mu$ mass. Hence both lists are full, with $q=1/\gamma$ members each. We have $q\ge2$ by full covariance and centering. This argument also covers $j=0$.

The original affine constraint $\mathcal H$ contains a nonempty proper subcollection of the $\rho$ list and intersects all other members in null sets. Indeed a lower-dimensional intersection is null, and $\mathcal H$ has mass strictly between zero and one. Consequently the labels in $I$ lie almost entirely in a proper union of the resulting $Y$ classes. We do not assert confinement to a single class.

Assign the original vectors to nearest subspaces of the respective lists with fixed tie rules. These assignments are continuous at points lying in just one member, a full-measure set under each limiting law. Assign each $U_t$ its closest permissible permutation, minimizing the sum of distances from the images of the source subspaces to their prescribed targets. For example represent an affine subspace by its direction projection and its closest point to the origin and use Euclidean distance on these pairs. Orthogonal images are continuous and the correct permutation is uniquely minimizing at almost every limiting matrix by (11). Thus convergence of the edge laws gives (1), reversing the permutation to use the $X$ to $Y$ convention. The masses converge to $1/q$. This also justifies the assertion about $I$ in the preceding paragraph. No claim that the original real vectors equal their limiting subspaces exactly is used.

To check the block assertion, cut of $F$ puts $(1/(2q^2)+o(1))n^2$ edges on $X_a\times Y_b$. Almost all of these are at $t\in Z_{ab}$. Conversely at those $t$ all but a negligible aggregate error of the active $X_a$ positions go to $Y_b$. By cut of $G$ this gives $|Z_{ab}|/n=1/q+o(1)$. The same implication from $Y_b$ uses bijectivity. The three restricted shadows therefore differ from the shadows of the induced table by $o(n^2)$ entries. Padding to equal order costs $o(n^2)$ possible entries. The subcubic count persists since $q$ is fixed, and the new density tends to one half.

[OPEN] A positive-density comparison may run from one label class to another. At arbitrary $q$ the sets $Z_{ab}$ for different pairs need not form a common partition, and the new endpoint sign may use several induced blocks. A finite quotient alone does not give a contradiction. This is a structural condition on prospective failure of the comparison lower tail, not a proof of the strict half-density gap.

[DATA] [check_angular_factor.py](check_angular_factor.py), seed 1157261, compared 45,184 word images through length four against 320 exact pair recursions with actual masks, including 296 nonzero matched losses. It also checked 32 affine tests and 4,292 orthogonal transports on finite permutation models. These do not simulate the asymptotic host or prove the limiting compactness steps.

[UPDATE] [Component packing](component-packing.md) bypasses descent through the induced hosts for the constant-centre case by working on restrictions to single components in the original host. [Symmetric centres](../symmetric-centres.md) does the same for symmetric selections with arbitrary shared centres. The factor conclusion still applies to a putative positive one-way selection.

