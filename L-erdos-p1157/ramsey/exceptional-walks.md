# Two steps through the exceptional graph

[PROOF, provisional, conditional on the cited results] This is a consequence of [sparse angles (4)](../sparse-angles.md) and, for the stronger assertion, [critical transport (1)](../critical-transport.md). The hypotheses concern a near-extremal sequence of general linear systems. A positive first-order exceptional mass is **not** known to be possible.

## 1. Smoothing with a second transition

Use [exceptional angles §1](../exceptional-angles.md), with $\delta=\partial$, $t$ as there, and $X$ one of the three bulk parts. Let $J=J_X$ be the symmetric exceptional-completion graph and put
$$
          P=J/\delta,\qquad d=\mathbb E P .
$$
Each row has mean at most a fixed constant $C$. All finite kernels act in uniform probability normalization, so $PH(x,v)=\mathbb E_u P(x,u)H(u,v)$, with $u$ uniform in $X$. Allow any finite output space $V$ with probability measure $\nu$. Take $H:X\times V\to\mathbb R$ with $|H|\le B$, $B\ge1$ and
$$
       h=t-\log^* B\to\infty,\qquad \log(1/\delta)=o(h),
                    \qquad \sup_u\mathbb E_v|H(u,v)|\le C.         \tag{1}
$$
In the first assertion below require also $\sup_v\mathbb E_u|H(u,v)|\le C$ up to $\nu$-null sets. The kernels can be chosen after observing the system.

* Without equality, $PH$ is uniformly integrable. In particular any set of $(x,v)$ of vanishing uniform product measure carries $o(1)$ absolute mass.
* If the number of noncrossing triples divided by $n^2$ is $\delta/6+o(\delta)$, then
$$
             \mathbb E_{x,v}\left|PH(x,v)-d\,\mathbb E_u H(u,v)\right|
                                                     =o(1).       \tag{2}
$$
The second assertion does not need the column bound on $H$. For both assertions $H$ can vary along the sequence. In contrast $P$ itself can put all its mass on a set of measure $O(\delta)$.

**Proof.** Write $M=PH$. Sample $s=\lceil B^2/\delta^4\rceil$ independent uniform $u_j$ and take
$$
             \widetilde M(x,v)=\frac1s\sum_j P(x,u_j)H(u_j,v).
$$
Pointwise the standard deviation is at most $B/(\delta\sqrt{s})\le\delta$, so choose one sample with integrated absolute error at most $\delta$. Its dependence on $x$ is through the $s$ bits $J(x,u_j)$. Use the corresponding row partition $\mathcal R$ with at most $K=2^s$ classes. This is allowed in both cited inputs, since $\log^* K\le\max(\log^* B,\log^*(1/\delta))+O(1)$. The number of output points is immaterial.

For (2) put $Z(v)=d\,\mathbb E_u H(u,v)$ and let $D(x,v)$ be the sign of $\widetilde M-Z$. Then
$$
 \|M-Z\|_1\le 2\delta+
       \mathbb E_{x,u}(P(x,u)-d)\,\mathbb E_v D(x,v)H(u,v).
$$
The last test is bounded by $C$ and constant in $x$ on each class for every $u$. Critical transport (1), divided by $\delta$, gives $o(1)$ for the last term.

For the other assertion, dominate by the case of nonnegative $H$ by using $|H|$. Take $R\to\infty$ arbitrarily slowly and put $D=1_{\widetilde M>R}$. Then $\mathbb E D=O(1/R)$ since $\mathbb E M\le C^2$. The pulled-back test
$$
                    W(x,u)=\mathbb E_v D(x,v)H(u,v)
$$
lies in $[0,C]$, has mean at most $C\mathbb E D$ by the column bound, and has at most $K$ distinct rows. Hence sparse angles (4) gives $\mathbb E MD=\mathbb E PW=o(1)$. On $\{M>2R,\widetilde M\le R\}$ use $M\le2|M-\widetilde M|$. This proves the tail estimate and therefore uniform integrability. It handles any prescribed set of vanishing mass by taking $R$ sufficiently slowly.

## 2. Arbitrary permutations between two exceptional steps

Take two possibly different bulk parts and their kernels $P_1,P_2$. Let $Q$ be any nonnegative kernel between the two spaces with row and column means at most one. This includes any permutation with the correct normalization between equal spaces. Then
$$
      P_1 Q P_2 \ \text{is uniformly integrable},\qquad
      \big\|P_1 Q P_2-d_1d_2\mathbb E Q\big\|_1=o(1)
                          \quad\text{at equality}.                \tag{3}
$$
Indeed $H=QP_2$ has the required two marginal bounds, and $|H|\le1/\delta$. To obtain the constant in (3) use critical transport (1) on the second part with tests determined by the column means of $Q$. More explicitly,
$$
  \mathbb E_{v}\left|\mathbb E_{u} H(u,v)-d_2\mathbb E Q\right|
   \le 2\,\mathbb E_{R,v}\left|\mathbb E_{w\in R}(P_2(w,v)-d_2)\right|+o(1)
$$
for a suitable partition of the second input by the values of $\mathbb E_u Q(u,w)$ rounded to mesh $\delta$. The error is $O(\delta)$ by bounded mass. Alternatively integrate over the level sets of the column means, applying the uniform two-class estimate. A one-class estimate alone suffices when these means are constant.

In particular if $P_1=P_2=P$, $d$ is bounded below, and $Q$ is a permutation, the probability measure obtained by normalizing the weighted two-step paths has endpoints $o(1)$ from independent uniform points in total variation at equality. For $Q$ the identity this says that for independent uniform $x,v$,
$$
       \mathbb E_{x,v}\left|
          \frac{|N_J(x)\cap N_J(v)|}{\delta^2 |X|}-d^2
                         \right|=o(1).                            \tag{4}
$$
The same formula holds for all intervening permutations with one neighbourhood permuted. It uses the uniform endpoint law before weighting, not a conditioning on an exceptional edge. The approximation is in absolute mean, not uniform over individual pairs. The permutation may depend on the whole graph. No choice depending jointly on the two random endpoints is justified.

For comparison, at equality one may also trim $o(|X|)$ rows and columns to make the probability-normalized operator norm of $P-d$ tend to zero. Use the cut conclusion of critical transport (1) on two classes, apply [cut extensions §3](cut-extensions.md) at a slowly vanishing deletion fraction and take the union on the two axes. This latter operation cannot give the full two-step conclusion by itself at a prescribed rate. The proof of (2) did not trim any vertices.

## 3. Signs on actual paths and a remaining obstacle

[PROOF, same inputs] Use the bulk crossing triples $E$ on $X,Y,Z$ and the occupied signs $f=2F_{XY}-1$, $g=2F_{XZ}-1$. At a crossing triple $(u,y,z)$ and a neighbour $x$ of $u$ in $J_X$ we have
$$
          f(x,y)=-g(x,z)
                 \quad\text{except for }o(\delta n^3)
                         \text{ such ordered choices}.             \tag{5}
$$
This part requires no equality. Indeed two positive signs cost $O(N)$ by the first mark charge of exceptional angles §2. Explicitly, together with the exceptional edge through $x,u$ and the given triple, the two distinct completions at $(x,y),(x,z)$ give four blocks on at most seven points. The signs each have mean $o(1)$ in the full normalization by $\delta n^3$. For example, after summing $z$ the sum of the first sign is exactly
$$
  \sum_{u,x,y} J_X(u,x) F_{XY}(u,y) f(x,y).
$$
For each fixed $u$ the positive excess of the corresponding sign sum on any rectangle is $o(\delta n^2)$ by [dyadic angles (2)](../dyadic-angles.md) at two classes. This holds uniformly since the bulk deficits are $O(\delta)$ and the height condition holds. The complementary column set gives the lower bound after summing $u$, since the unrestricted sum is $o(\delta n^3)$ by the $O(\delta n)$ column load of $J_X$ and the $o(n^2)$ total absolute row degree deviation from half. Interchange $Y,Z$ for the other sign. Thus the two-negative count is also $o(\delta n^3)$.

Consequently on paths $x,u,v$ with both steps in $J_X$, for all but $o(\delta^2 n^4)$ choices of the path and an actual middle cell $(u,y,z)$ we have
$$
                   f(x,y) f(v,y)=g(x,z) g(v,z).                   \tag{6}
$$
Each error in (5) has $O(\delta n)$ choices of the other endpoint. At equality with $d$ bounded below, (4) makes the path endpoints diffuse. But even then (6) does not give a two-input sign prediction with a diffuse label conditional on each input. For fixed $x,v,y$ the candidate labels $z$ go through $N_J(x)\cap N_J(v)$, typically of size only $O(\delta^2 n)$, by (4) for all but a vanishing fraction of endpoint pairs. The map from the middle point to $z$ is injective where defined. In particular conditioning on a specific middle matching invalidates the independent-endpoint replacement. A proof using [moving glue §4](moving-glue.md) would still need its conditional atom bounds or a different arrangement of tests.

## 4. Local checks

[DATA] [Finite checker](check_exceptional_walks.py) checks 462 fixed-sample pullbacks with signed kernels, including the partition sum bound with all denominators cleared, and counts the sign defects and path errors on 199,512 ordered paths with middle cells. The test graphs in the script are arbitrary and do not satisfy the limiting hypotheses by construction.

[AUDIT, limited] In [critical transport](../critical-transport.md) I checked the $J_X$ term of (6) by first fixing $u$ for the cut change and then restoring the bounded test for the column load. The mapping $(u,z)\leftrightarrow (u,v)$ leaves the stated $|Y|/|Z|$ ratio. In (8) the further model for the reverse sign can have complexity depending on the test from the earlier model, as only a fixed number of height increases are needed for any fixed increment tolerance. In (11) the $C_Y$ term changes $x$ to $z$ at fixed $y$ and the $C_Z$ term changes both $Y$-coordinates to $Z$-coordinates, then $x$ to $v$ at fixed $w$. The two resulting ratios $|Z|/|X|$ and $|Z|^2/(|Y||X|)$ agree with the note. These are local checks conditional on the cited degree, height and cut inputs, not an audit of every dependency.
