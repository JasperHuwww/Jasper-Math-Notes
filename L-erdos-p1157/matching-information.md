# Information lost through a genuine matching

[PROOF, provisional hand proof] This uses the finite ordered-bit
inequality of [projected negatives §§1–2](projected-negatives.md).
All logarithms in this note are in bits. Each transfer keeps the
actual pivot of both entries. A scalar input law biased by the number
of available pivots occurs in §2. Section 3 instead gives a tail bound
on the original, unbiased law.

## 1. A likelihood ratio on the physical record

Use a row mixture $A$, $S,e,w_X,a_x$ and its matching image $B$
as in that note. Let $M=\sum A/n$, $m=\sum B/n$, and
$$
      \delta=\min(1,e+\sqrt{S+w_X}).
$$
On records $(x,y,z),(s,t,z)$ form a subprobability $\Pi$ of
mass $m$ with weights $A(x,s)/n^2$. Its $y,t$ marginal is $B(y,t)/n$.
Its $x,s$ marginal is $c(x,s)A(x,s)/n$, where
$c(x,s)=\mathbb E_z G(x,z)G(s,z)$. On its support put
$$
                 L=A(x,s)/B(y,t).
$$
This is the conditional likelihood of the actual $z$ given $(y,t)$,
relative to uniform on all $n$ pivots. Indeed $y,t,z$ determine
the two entries whenever possible. In particular
$\Pi(L\le u)\le u m$ for $u>0$.

For $0<\delta<1$ and $0<h\le1$ we have
$$
                  \Pi(L\le h/\delta)\le S+4 h^{1/4}.             \tag{1}
$$
Discard $F(x,t)=1$ at cost $S$, and $a_x<h^{1/4}$ at cost at most
$h^{1/4}$ by the row sum bound. Use the original weights on the
other tested records with $Q=(h/\delta)B$. Inequality (1) of
projected negatives costs at most
$\sqrt h+2h$ before dividing by $h^{1/4}$, since
$e+S+w_X\le\delta$ and $\sqrt{S+w_X}\le\delta$.
If $\delta=1$, the likelihood bound alone implies (1).
If $\delta=0$, apply the finite test to $Q=c'B$ for every finite
$c'$: all records with $a_x>0$ have zero mass and $m=0$.

## 2. A finite entropy increment

Normalize $\Pi$ by $m>0$. Denote its input and output pair laws
by $P_c$ and $P'$. Then, with an absolute constant,
$$
 \begin{split}
 \log n-H(z\mid y,t)&\ge \log(1/\delta)-O(1/m),\\
 H(P')-H(P_c)&\ge \log(1/\delta)-O(1/m),\\
 I(P_c)-I(P')&\ge \log(1/\delta)-O(1/m).                          \tag{2}
 \end{split}
$$
The first line is $\mathbb E\log L$. Integrate the lower tail
of $\log L$ below $\log(1/\delta)$ using (1) with $h=2^{-u}$
up to $u=\log(1/\delta)$ and the likelihood bound thereafter.
Use $S\log(1/\delta)\le1$ (for $\delta<1$, $S\le\delta^2$).
For example the loss in the first line is bounded by
$(1+17/\ln 2)/m$.

For the second line the two descriptions $(x,s,z)$ and $(y,t,z)$
are bijective, and $z$ is conditionally uniform on $n c(x,s)$
choices in the first. Thus the additional term is
$\mathbb E_{P_c}\log c(x,s)\ge\log(m/M)$ by convexity of $u\log u$
on the original probability $P=A/(nM)$. For the last line each
input marginal is at most $1/(nm)$ pointwise, so at most
$2\log(1/m)$ can be lost when subtracting marginal entropies.
In general $P_c$ is different from $P$. The difference cannot be
ignored by a bare continuity assertion with growing $n$.

## 3. Iteration before normalizing

Fix $l\ge1$. Start with $A_0=A$ and take $l$ successive matching
images $A_j$ on any prescribed path of parts changing part at every
step. At each step the third part is the pivot. Keep the original
denominators and independent fresh pivots, so every law still has
the mixture hypotheses of projected negatives. Use $S_j,e_j,w_j$
on its current part, where $e_j$ tests the ordinary square $A_j^2$.
Put
$$
  \epsilon_j=S_j+w_j,\quad
  \delta_j=\min(1,e_j+\sqrt{\epsilon_j}),\quad
  P_*=\prod_{j<l}\delta_j .
$$
Choose either of the two remaining parts as the **terminal**
pivot for minus records at $A_l$, with count $\nu n^3$.
For $M\ge M_0>0$, any $0<t\le1$, we obtain
$$
 \Pr_{P}\left[n A_0(x,s)\le\frac{t}{\nu P_*}\right]
     \ll_{l,M_0}\sum_{j=0}^l\sqrt{\epsilon_j}
                                 +t^{1/(4l+1)} .                 \tag{3}
$$
The assertion is used when $\sum\sqrt{\epsilon_j}$ is sufficiently
small. In that case $\nu P_*>0$ as seen below.

Here are the tail transfers. Write $\mu_j=A_j/n$, a pair
subprobability. Under $\mu_j$ the mass with common pivot fraction
below $1/8$ is $O(\sqrt{\epsilon_j})$. The same estimate holds for
the mass with minus fraction below $1/8$. Indeed the proof of (5)
of [negative capacity](negative-capacity.md) before division by the
pair mass gives
$$
 \sum\mu_j|c-1/4|\le w_j+\sqrt{\epsilon_j},\qquad
 \sum\mu_j |V-1/4|\le w_j+\sqrt{\epsilon_j}+2S_j .
$$
The common fraction here uses the actual next pivot, or the terminal
one when $j=l$. In particular the masses stay bounded below for fixed
$l$ and small errors, giving positivity by §1 and by the last minus
test.

Write $F_j(u)=\mu_j(n A_j\le u)$. Discard the small common fractions
and use (1) on the other inputs, which have at least $1/8$ of their
mass present on records. Outside the lower likelihood tail, an input
with $nA_j\le u$ gives $n A_{j+1}\le u\delta_j/h$. Hence
$$
  F_j(u)\le O(\sqrt{\epsilon_j})+8S_j+
                  32 h^{1/4}+8 F_{j+1}(u\delta_j/h).
$$
At the last axis, outside the small minus fractions there are at
most $8\nu n^2$ ordered pairs, so
$F_l(u)\le O(\sqrt{\epsilon_l})+8\nu u$.
Start with $u=t/(\nu P_*)$, and use $h=t^{4/(4l+1)}$ each time.
Divide by $M$ only at the end. This proves (3). In particular all
claims of fixed-depth uniformity allow constants depending on $l$.

## 4. Consequences on the original input

With $\sum_{j\le l}\sqrt{\epsilon_j}=o(1)$ and fixed $l$,
$$
 \boxed{\quad r\,\nu\prod_{j<l}\delta_j\gg_{l,M_0}1,\qquad
 I_P(x;s)\ge
 \left(1-O_{l,M_0}\left(\sum_{j\le l}\sqrt{\epsilon_j}\right)\right)
       \log\frac1{\nu\prod_{j<l}\delta_j}-O_{l,M_0}(1).\quad}       \tag{4}
$$
For the first assertion take fixed small $t$ in (3) and use
$\mathbb E_P n A_0=r/M$. For the second integrate (3) at $t=2^{-u}$
up to the displayed logarithm and then use $\Pr_P(n A_0\le 2^{-v})
\le 2^{-v}/M$. Finally
$\mathbb E_P\log(n A_0)=\log M+D_{\rm KL}(P\|U^2)$
and both marginal divergences are bounded by $\log(1/M)$.
Consequently the information on a rare collection of exceptionally
heavy pairs cannot by itself pay for all the steps.

For the raw page on a half-density table with $N=o(n^3)$, $K=o(n)$,
put $r=\operatorname{tr}A^2$ on the chosen initial axis,
$U=U^{\rm path}_l$ the number of distinct originally missing triples
with three owners obtained by changing one coordinate of an entry
along the support of $A_j$ for $j\le l$ or of $A_j^2$ for $j<l$.
These are the [single-axis tests on the prescribed path](matching-depth.md)
of word cost at most $13+4l$. Every $\mu_j$ has numerator
matrix of squared Frobenius norm at most $r$ and trace at most $K$
by averaging partial injections. Consecutive comparisons realizing
its square use two independent histories. For $j<l$ this costs at
most $2(8+2j)+1\le 13+4l$ including the base. The last single
comparison costs $9+2l\le13+4l$. Repetitions cost at most $K/n$,
since the matrices remain substochastic and positive semidefinite.
For distinct endpoints use Cauchy with the squared target mass
at most $r/n^3$ as in projected negatives §5. Thus for
$$
                 v=w+K/n+\sqrt{rU/n^3}
$$
we have $\epsilon_j\le v$ for $j\le l$, and $e_j\le v$ for $j<l$.
If $v=o(1)$, (4) gives
$$
                \boxed{\qquad \nu r\,v^{l/2}\gg_l 1 .\qquad}      \tag{5}
$$
All three terminal pivots are available if the choice of path is
free. At $l=1$ the first comparison starts at a prescribed part
and the image may be taken on either of the other two, so this
also covers the starting part as terminal pivot.

This conclusion retains the actual minus count. Its constants depend
on $l$. See [matching depth](matching-depth.md) for a separate
growing-depth normalization. Small unrestricted four-set count alone
does not supply the required bounds on missing targets.
