# The two projections of a missing pair of crosses

[PROOF, provisional hand proof] The same ordered record can be read on
two axes. The budget below counts that record once. The one-axis
starting point overlaps [signature slices §6](ramsey/signature-slices.md).
The separation in §4 and the trace test in [negative returns](negative-returns.md)
use both readings.

## 1. Uniform and page-weighted counts

Let $T\subseteq X\times Y\times Z$ be partial Latin with part sizes $n$.
Write $F,G,H$ for its Boolean $XY,XZ,YZ$ shadows, $d=|T|/n^2$,
$d_x=\deg(x)/n$, $N$ for the number of unordered four-entry sets on at
most seven vertices. At a fixed pivot $z$ an ordered record consists of
$$
                i=(x,y,z),\qquad j=(s,t,z).
$$
A minus record has $F(x,t)=F(s,y)=0$, a plus record has both equal
to one. Sum over all $z$ and divide by $n^3$ to obtain $\nu_Z,\pi_Z$,
denoted simply by $\nu,\pi$ below.
The plus count includes repeats. Thus $\pi\le 12N/n^3+d/n$.
For the three axes simultaneously,
$$
  \nu_Z=\mathbb E_z d_z^2-2\mathbb E_{x,y,z}F(x,y)G(x,z)H(y,z)+\pi_Z. \tag{1}
$$
This follows by expanding the two complements. Each single cross
counts a shadow triangle with its two uniquely determined arms.
In particular, at $d\to1/2$, $N=o(n^3)$ we have $\nu_Z=o(1)$
by [half cap §7](half-cap.md). One may instead use
$d\to1/2$ and $\nu_Z=o(1)$ directly in the bounds that use only this
small budget.

Let $V(x,s),W(x,s)$ be the fractions of all $n$ pivots giving a minus,
respectively plus, record with these two rows. Put
$$
 c(x,s)=\mathbb E_z G(x,z)G(s,z),\qquad
 T_0(x,s)=\frac1n\sum_{y,z}T(x,y,z)F(s,y)G(s,z).
$$
In each ordered row pair, including equal rows,
$$
          V=c-T_0-T_0^\top+W.                                    \tag{2}
$$
There is a second identity with the **same** two $T_0$ terms using the
$Y$ pivot, with $F$ replacing $G$ in $c$. An isolated two-edge path
in the superposition of the two row matchings is exactly a minus
record at its central letter.

Use the [raw page](letter-pages.md) Gram on $X$,
$$
 A=n\mathbb E_D\lambda_D\lambda_D^\top,\quad
 M=n^{-1}\sum A,\quad P=A/(nM),\quad
 r_X=\operatorname{tr}A^2,\quad L_X=r_X/M^2,\quad k_X=K/M .
$$
Here $K=\operatorname{tr}A$ is the ordinary cube count divided by $n^4$,
and $M=m_X\ge d^8>0$. Thus $nP$ has trace $k_X$ and squared Frobenius
norm $L_X$. Denote its probability marginal by $\lambda=P_1=P_2$,
put $I_X=I_P(x;s)$ in bits and $J_X=D_{\rm KL}(P\|U^2)$ where $U$ is
uniform on one axis. Then
$$
 J_X=I_X+2D_{\rm KL}(\lambda\|U)\le I_X+2\log_2(1/M),\qquad
 2^{J_X}\le L_X .
$$
The last inequality is Jensen. The raw one-shift cost on this axis is
$S_0(X)=M\mathbb E_P T_0$.

## 2. Bounded information at small actual count

For $v=\mathbb E_P V$, $w'=\mathbb E_P W$,
$$
 \begin{split}
 v&\ge(\mathbb E_\lambda d_x)^2-2 S_0(X)/M,\qquad
 v^2\le L_X\nu,\qquad w'^2\le L_X\pi,\\
 v\log_2(1/\nu)&\le J_X+h_2(v),\qquad
 w'\log_2(1/\pi)\le J_X+h_2(w').                                \tag{3}
 \end{split}
$$
Zero-mass terms are zero. For the first bound use Jensen for $c$
on the conditional iid law with key weight proportional to
$(\sum\lambda_D)^2$ and then integrate over $z$. The next two are
Cauchy. For the last two append an independent uniform pivot to the
row law, then retain only the event bit. No uniformity conditional on
a successful record is required.

Suppose $d\to1/2$ and $N=o(n^3)$. For bounded $I_X$, both $v,w'$ tend
to zero. Under $U^2$, $c\to1/4$ in probability by the two-edge and
four-edge counts in the cut-half shadow. This transfers under bounded
$J_X$ by the same event inequality. Consequently
$$
       T_0(x,s)+T_0(s,x)=1/4+o_{L^1(P)}(1),\qquad S_0(X)/M\to1/8.   \tag{4}
$$
The first conclusion holds also if $J_X=o(\log_2(1/b))$ for
$b=\nu+\pi+\mathbb E_{U^2}|c-1/4|\to0$, by testing at each fixed tolerance.
This argument needs no assumption of small shift costs on any part.
In particular at small actual count, the bounded-information branch
of [common answers §8](word-mass-witness.md) is excluded if $S_0(X)=o(1)$.

## 3. Most pairs, and the factor four

Assume $\Delta+S_0=o(1)$ in the notation of letter pages, with $S_0$
the maximum over the three axes. Here $N$ need not be small. By
[letter pages §§1–3](letter-pages.md) and [common answers §7](word-mass-witness.md),
$d\to1/2$, the mean absolute line error $w=o(1)$,
$M\to1/256$ and $\lambda$ tends to uniform in total variation.
Since $\lambda\le U/M$, $J_X=I_X+o(1)$.

On both input parts simultaneously,
$$
               c=1/4+o_{L^1(P)}(1),\qquad V=1/4+o_{L^1(P)}(1).
                                                                    \tag{5}
$$
Indeed expand $G=(1+g)/2$. The linear terms cost $O(w/M)$.
For fixed $s,D$ choose signs on $\lambda_D(x)$ to bound the weighted
sum of $|\mathbb E_z g(x,z)g(s,z)|$ by the largest signed degree norm
of the page. As in [common answers (14)](word-mass-witness.md), that
norm has mean at most $4\sqrt{S_0(X)+w}$. Sum with weights
$\lambda_D(s)$ of total at most one, then divide by $M$. Now use
(2) and $0\le W\le T_0$. Thus the *same* typical pairs have almost
all their edges in two-edge paths, with $(1/4+o(1))n$ centres on
each side. Indeed the paths are disjoint and the total number of
edges is $(1+o(1))n$ on typical pairs. Repeats have negligible mass.

Here is a version allowing restrictions. Let $\mathcal D_X$ consist
of any subset of the minus records losing $o(1)$ under $P$ times a
uniform pivot. There is a set of row pairs $E_X$ of $P$-mass $p_X=1-o(1)$
such that each has at least $(1/4-o(1))n$ records in $\mathcal D_X$.
Apply Markov to (5) and the loss. Therefore
$$
 \frac{|\mathcal D_X|}{n^3}\ge
 (1/4-o(1))\max\left\{ \frac{p_X^2}{L_X},
                 2^{-(J_X+h_2(p_X))/p_X}\right\}.                 \tag{6}
$$
This is Cauchy and the binary event inequality on $E_X$.
In particular $4\nu L_X\ge1-o(1)$ and, if $\nu\to0$,
$I_X\ge(1-o(1))\log_2(1/(4\nu))-o(1)$. The entropy term in (6)
keeps the probability loss in the exponent.

## 4. Disjoint payment from the two readings

Use also $B$ on $Y$, and the analogous parameters. Let
$$
 \alpha_Z=n^{-2}\sum_{z,i,j}\min\{A(x_i,x_j),B(y_i,y_j)\}.
$$
If $\alpha_Z=o(1)$ in §3, assign each minus record to the larger
of these two masses, breaking ties in a fixed way. The sum of the
two discarded masses in the two probability experiments is at most
$\alpha_Z/\min(m_X,m_Y)$. Thus **add** the two right sides of (6)
with separate $p_X,p_Y$ to lower bound $\nu_Z$. In particular
$$
             4\nu_Z\ge(1-o(1))(L_X^{-1}+L_Y^{-1}).                \tag{7}
$$
This remains valid for unequal scales. Only one measurement of
the physical budget on the left has been made.

For instance, take $K=o(n)$ and $\eta(A,B)=o(1)$, the raw
four-corner error of [transported fourth §1](transported-fourth.md).
Then (7) holds, or there are $\Omega(n^3/K)$ actual unordered
four-sets along any subsequence with a fixed relative violation of
(7). Indeed (2) there forces $\alpha_Z=o(1)$ whenever $N=o(n^3/K)$.
For this use of (2) one can replace $K$ multiplying the distinct
hit count by $\min(r_X,r_Y)$, since the path bound there uses
$\operatorname{tr}A^{2l}\le\operatorname{tr}A^2$ for every $l\ge1$.
Thus the alternative count is even $\Omega(n^3/\min(r_X,r_Y))$.
The condition on $\eta$ is supplied, for example, by
$\Delta+S_0+S_1+S_2+S_*=o(1)$ via
[transported overlap §2](transported-overlap.md).
It does not follow here from the small number of actual hits.

In the quadratic-count regime $N=O(n^2)$, one can use
[ordinary scarcity §1](ordinary-scarcity.md) with its own inputs
for $K=o(n)$. Equations (1) and (7) then constrain the same
shadow triangle density on all three rotations where $\eta$ is small.
The bounds do not supply a rate of cut convergence at the scale $1/L_X$.
