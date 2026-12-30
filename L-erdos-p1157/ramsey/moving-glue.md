# Moving test sets and directed comparisons via removal

[PROOF, provisional hand proof] The first implication needs only one orientation of the four-cell bound, at arbitrary density. The application in §2 excludes the directed comparisons of [binary return](binary-return.md) at every positive density. It also permits different hosts, arbitrary shared row signs, arbitrary signs on the other side and restrictions on the test labels depending on either input. There is no spectral hypothesis.

Use [Tao, A variant of the hypergraph removal lemma, Corollary 1.14, p. 6](https://arxiv.org/pdf/math/0503572#page=6) on finite partite products. The idea is to allow the two branches of [grid crosses §3](grid-crosses.md) to start at two different positions with a common **output** on the diagonal. Independence of the two test sets is not required.

## 1. Two input coordinates

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$ and $F$ its $XY$ projection. At $z\in Z$ put $T_zs=x$ when $(x,s,z)\in E$. Count the bad angles by
$$
      C_Z=\sum_z\sum_{s\ne t} F(T_zs,t)F(T_zt,s),
$$
with both evaluations required to exist. Suppose $C_Z=o(n^3)$. Let $L:P\times R\to Y$ be an arbitrary second partial Latin table of order $n$. Let $A(p,x),B(r,x)$ be arbitrary indicators. Define the two masses
$$
          M_j=n^{-3}\sum_{p,r:L(p,r)=s}\sum_x
                  A(p,x)B(r,x)1_{\{F(x,s)=j\}},\qquad j=0,1.     \tag{1}
$$
In this notation the label $s$ is summed by the partial table. Then
$$
                    M_0=o(1)\quad\Longrightarrow\quad M_1=o(1). \tag{2}
$$
All restrictions on the positions $(p,r)$ may be made before applying this implication.

**Proof.** Fix $z$. Use four independent parts with variables $p,r,q,w$, where $(p,r)$ and $(q,w)$ belong to two copies of the input product. Put $s=L(p,r)$ and $t=L(q,w)$. The four faces are as follows.

| Face | Required evaluation |
|---|---|
| $p,r,q$ | $s,T_zs$ defined and $A(q,T_zs)=1$ |
| $p,r,w$ | $s,T_zs$ defined and $B(w,T_zs)=1$ |
| $q,w,p$ | $t,T_zt$ defined and $A(p,T_zt)=1$ |
| $q,w,r$ | $t,T_zt$ defined and $B(r,T_zt)=1$ |

Let $d_z(s)$ count the positions $(p,r)$ of label $s$ for which $T_zs$ exists and $A(p,T_zs)B(r,T_zs)=1$. Exactly $\sum_s d_z(s)^2$ of the tetrahedra have $s=t$. Also $\sum_{z,s}d_z(s)=n^3 M_1$. Thus if $M_1$ stays bounded below on a subsequence, for $\Omega(n)$ choices of $z$ there are $\Omega(n^3)$ diagonal tetrahedra at $z$. Each of their faces determines the missing variable uniquely, by Latin uniqueness in $L$. Removal of $o(n^3)$ faces of each type cannot destroy them. Partite hypergraph removal gives $\Omega(n^4)$ tetrahedra at each such $z$, with a uniform lower constant. Their total number is $\Omega(n^5)$.

Here is an upper bound including the diagonal:
$$
                 n^4+n^2 C_Z+2 n^5 M_0.                          \tag{3}
$$
There are at most $n$ positions of each label, giving the first two bounds for equal labels and for distinct labels having both crosses present. Otherwise, for example $F(T_zt,s)=0$. This is a record of $M_0$ at $(p,r,x)$ with $x=T_zt$. Having specified it, choose $(q,w)$ in at most $n^2$ ways. Its label $t$ together with $x$ determines $z$. The other error has the same cost. This contradicts the lower bound and proves (2). In particular the masks may move with the inputs throughout the entire proof. No claim is made for masks depending on the output alone.

## 2. Arbitrary shared row signs on a directed selection

Return to the half regime of [half cap §7](../half-cap.md), with $N=o(n^3)$. Then $C_Z=o(n^3)$, and all three shadow indicators have cut error $o(1)$ from $1/2$. Let $P_i:A_i\to B_i$ be the matching at label $i$, and put $f(x,k)=2F(x,k)-1$. Suppose
$$
          f(x,k)=c_i(x)s_{ik}v(P_i x,k),\qquad
                  x\in A_i,\quad D(i,k)=1                        \tag{4}
$$
apart from $o(n^3)$ exceptions. All the multipliers are arbitrary signs, including $v(z,k)$. The selector $D$ need not be symmetric. Then
$$
                            \mathbb E_{i,k}D(i,k)=o(1).            \tag{5}
$$
The conclusion still holds for a different matching host with typical domain sizes bounded below by a fixed positive fraction. Only the tested host needs the cut of $F$ and $C_Z=o(n^3)$.

Indeed take $L(i,z)=x=P_i^{-1}z$ in the matching host. Use §1 with the first two parts of the tested host exchanged, so the output is a row $x$ and the test point is $k$. The total positive test mass before splitting signs is
$$
 n^{-3}\sum_i\sum_{x\in A_i,k} D(i,k)F(x,k)
    =\frac12\mathbb E_{i,k} D(i,k)\frac{|A_i|}{n}+o(1)
$$
by the cut at each $i$. With one host the right side is $\mathbb E D/4+o(1)$. Split positions by the sign $\chi=c_i(P_i^{-1}z)$. On a fixed piece take
$$
      A(i,k)=D(i,k)1_{\{s_{ik}=\alpha\}},\qquad
      B(z,k)=1_{\{v(z,k)=\beta\}},
                  \qquad \chi\alpha\beta=+1.
$$
The negative test mass in each of these four cases is $o(1)$ by (4). Their positive masses exhaust the positive test mass up to the same exceptional bound. Equation (2) proves (5).

For $v(z,k)=h(k,z)$ this supersedes the earlier strict $1/6$ upper bound. It excludes a positive proportion of projective sign columns in a vanishing-radius ball about any centre at each matching, averaged over matchings. For instance, for
$$
      U_i(x,k)=f(x,k)h(k,P_i x)\quad(x\in A_i)
$$
and any fixed number of centres per pivot, the mean mass captured to error at most $\delta n$ tends to zero as first $n\to\infty$ and then $\delta\downarrow0$. Choose the most successful centre per pivot and argue by a diagonal subsequence. There is no fixed separation radius here uniform in the desired mass. This last distinction matters for comparisons to [weighted glue §2](weighted-glue.md).

## 3. Negative signs on moving sets

In the half regime (2) is an equivalence. Suppose $M_1=o(1)$. Draw an independent uniform fresh symbol $v$. Restrict the positions to $s\in\operatorname{dom}T_v$ and put $\widetilde L_v(p,r)=T_v s$. This is still partial Latin. On the other part of the tested host use test point $y$ with $T_v y=x$ defined. Give the point weights $A(p,T_vy)B(r,T_vy)$, zero otherwise. The new output is a row and the test point is a label, so this is the transposed version of §1. The new indicator $F(T_v s,y)$ is $1-F(T_vy,s)$ outside $o(n^3)$ ordered choices of $(v,s,y)$ by the half-regime angular flip. Each error has at most $n$ choices of the original position. Thus the new negative mass is $o(1)$ in mean over $v$.

The total new mass has mean $(M_0+M_1)/4+o(1)$. In fact, for old label $s$ and test point $x$ the retained fraction over $v$ is
$$
               \mathbb E_v H(s,v)G(x,v)=1/4+o_{L^1(s,x)}(1),
$$
by the two cuts, where $G,H$ are the other two shadows. The full label marginal before the tests is bounded by $1/n$, and $x$ is uniform before testing. Hence this $L^1$ estimate suffices regardless of the two masks. If $M_0$ stayed positive, some sequence of $v$ would have a positive new positive mass and vanishing new negative mass, contrary to (2).

It follows that for each fixed $\eta>0$ the two masses on **any** such masked family of mass at least $\eta$ are both bounded below by a positive constant depending on $\eta$. This is the subsequence form of the equivalence. In particular no Boolean function of boundedly many finite-valued messages, each observing $p,x$ or $r,x$ or $p,r$, can predict the shadow on a positive-mass acceptance set specified by those same messages with vanishing error. Split by the entire fixed transcript.

## 4. General finite products

The conclusion of §1 also holds in the following setting, and §3 applies in the half regime. Take $k$ independent free coordinates $\mathbf p$ on arbitrary finite probability spaces. At a position $\mathbf p$ choose $s$ according to a subprobability distribution $b_{\mathbf p}$ on $Y$. Let $\mathcal J$ be any fixed nonempty collection of subsets of $[k]$. Assume
$$
       \mathbb E[b_{\mathbf p}(s)\mid \mathbf p_J]\le C/n
              \quad\text{for all }s,\ J\in\mathcal J                \tag{6}
$$
on nonnull conditioning values, with fixed $C$. Replace the mask by
$$
                     \prod_{J\in\mathcal J} A_J(\mathbf p_J,x)
$$
and the normalization in (1) by the free product law, the subprobability choice of $s$ and an independent uniform test point $x$. One may thin the distribution arbitrarily as a function of the full position and label. In particular a scalar depending on both may be prescribed before testing. No atom bound conditional on a union of several masks is needed.

**Proof.** Use an additional independent coordinate for a coin to realize the subprobability choice, allowing a null outcome. For finite real laws this coin can be taken finite, by partitioning the unit interval at the finitely many cumulative probabilities. Use two copies of all variables including this coin. At fixed $z$ use, for each $J$, a face consisting of the entire first copy together with the second coordinates indexed by $J$. Its constraint requires a defined first label $s$, a defined $T_zs$, and $A_J(\mathbf q_J,T_zs)=1$. Use the symmetric faces interchanging the copies as well.

Use the product probability measure and put weight $n$ on the equal-label diagonal with all masks satisfied. Its density relative to any one face marginal is at most $C$ by (6) on the other tuple, before any masks are imposed. Its total mass at $z$ is
$$
                  n\sum_s d_z(s)^2 \ \ge\ \big(\sum_s d_z(s)\big)^2
$$
where $d_z(s)$ is now the probability of label $s$ with self-activation. The average of $\sum_s d_z(s)$ over $z$ is $M_1$. Thus if $M_1$ stays positive a positive fraction of $z$ have diagonal mass bounded below, with the same bound on all face densities. Removal gives a positive product measure of full configurations. To use the uniform version of Corollary 1.14, pad each smaller face with its own private singleton coordinates to a common cardinality. For rational probability laws replace each atom by equiprobable clones and lift the diagonal measure by uniform cloning conditional on the atoms. The face density bound is unchanged. For real laws use rational approximations at fixed $n$, arbitrarily accurate compared to $1/n$ in total variation on each factor, so the conditional atom bound holds with $C+1$ and the full event probabilities converge. Null atoms can be omitted. This proves the claimed removal implication.

The product measure of full configurations averaged over $z$ is at most
$$
               C^2/n+C^2 C_Z/n^3+2M_0 .
$$
The first two terms use the unconditioned label atom bounds for independent tuples. For the last term first expose a full realization of one tuple and its label. Each crossing error of the other tuple now uses a uniform $z$, which visits any given test point at most once at that label. Equivalently fix the other tuple as well and discard all restrictions except the relevant mask and error. The same charge applies to the opposite cross. This proves (2). The proof in §3 uses only injectivity and the marginal atom bound, so it applies under (6) unchanged with a factor $C$ on the flip and cut errors.

For $k$ individual masks and $J$ ranging over the singletons, (6) is the same one-coordinate hypothesis as [weighted glue §6](weighted-glue.md). The bound in that note for a common strip is quantitative and independent of retained mass. The present conclusion permits moving test sets and joint masks on overlapping groups of inputs.

## 5. Checks and follow-ups

[Finite checks](check_moving_glue.py), seed 1157295, passed on 700 boards with 176,396 full tetrahedra, 37,616 diagonal tetrahedra, 150,464 diagonal face occurrences, 48,976 crossing errors and 74,084 fresh tests. The accounting also included 20,680 comparison positions plus 4,200 overlapping face tests with 1,672 coin diagonals. Defects were retained. No limiting or removal argument is certified by these computations.

See [cylinder Ramsey](cylinder-ramsey.md) for a one-sided version using the whole link shadow and [cross patterns](cross-patterns.md) for the two-sided consequences at half density.
