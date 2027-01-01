# Crossed samples with two different endpoint caps

[PROOF, provisional hand proof] This extends [pivot loads](pivot-loads.md)
to arbitrary couplings on each label. All spaces are finite, with fixed
probability laws $\mu,\nu,\rho$ on $X,Y,Z$. Expectations use independent
coordinates unless stated otherwise.

## 1. Statement

Let $w_z(x,y)\ge0$ satisfy
$$
 F(x,y)=\mathbb E_z w_z(x,y)\le1,\qquad
 \mathbb E_y w_z(x,y)\le L,\qquad \mathbb E_x w_z(x,y)\le J,
 \qquad L,J\ge1 .
$$
Let
$$
 q=\mathbb E_{z,x,y,s,t} w_z(x,y)w_z(s,t) F(x,t)F(s,y).
$$
A larger $[0,1]$ test in either of the last two positions is allowed.
Write $\log^* u=0$ at $u\le1$. When $D=\mathbb E F-1/2>0$,
$$
 \log^*(1/q)
 \le \log^*J+
        O\big(1+\log(1/D)\log(2L/D)\big).                           \tag{1}
$$
In particular $q>0$ in this case, already by repetition. The bounds
also give a uniform estimate on every rectangular restriction. More
precisely for any row partition of size $\le K$, let
$H=\mathbb E_{R,y}(\mathbb E_{x\mid R}F(x,y)-1/2)_+$ with class
weights $\mu(R)$. When $H>0$ one has
$$
 \log^*(1/q)\le\log^*\max(K,J)+
         O\big(1+\log(2/H)\log(2L/H)\big).                          \tag{2}
$$
Both estimates hold with the axes exchanged, swapping $J,L$.
The large cap enters only through an iterated logarithm if placed
on the correct side. No product hypothesis conditional on the
label, uniqueness of the label given the pair, or uniform atom
bound on the ground sets enters this statement.

## 2. Weighted phase

Condition the original laws on a current rectangle of side masses
$\alpha,\beta$, leaving $w$ itself unchanged. Then the new bounds
are $L_*=L/\beta,\ J_*=J/\alpha$ and $q_*\le q/(\alpha\beta)^2$.
All notation in this section refers to these conditional laws, with
current mean $d=1/2+D_*>1/2$.

For a current row partition into $m$ classes let $r=\mu(R)$ and
$\lambda=\mathbb E_{x\mid R,y}w_z(x,y)$ at $R,z$. Then
$$
  -1\le \mathcal L=\mathbb E_{R,z}\lambda\log\lambda\le\log L_* .
$$
For a refinement and new loads $\lambda'$ the gain is at least
$(\log 2-1/2)$ times the mass of arms with $\lambda'>2\lambda$,
where an arm has measure $w_z(x,y)\,d\mu\,d\nu\,d\rho$. This follows
by exactly the tangent subtraction in pivot loads (4).

Take $\tau=1/64$. Use the same row cut refinement there with
$$
 \xi=\frac{D_*\tau^2}{128 L_*J_*m^2},\qquad
 m'\le m2^{1+\xi^{-2}},\qquad p'=\mathbb E(F\mid R',y).
$$
Suppose $q_* m/\tau^2\le D_*/64$, and the arm mass with
$\lambda'>2\lambda$ is below $1/16$. Delete $r<\tau/m$ and
$\lambda<\tau$, at costs at most $\tau$ each, the first since
$F\le1$. On a remaining $R,z$ set
$$
 k(x,y)=w_z(x,y)1_{\lambda'(x,z)\le2\lambda},\qquad
 U(x)=\mathbb E_y k(x,y),\quad C(y)=\mathbb E_{x\mid R} k(x,y),
 \quad t=\mathbb E_{x\mid R}U(x).
$$
Set all contributions to zero on discarded lists. With
$$
        A=\mathbb E_{R,z} t^2/\lambda,\qquad
        B=\mathbb E_{R,z}\mathbb E_{x\mid R,y} U(x) C(y) F(x,y)/\lambda,
$$
we have
$$
       A\ge 5/16,\qquad 2B\le A+q_*m/\tau^2.                       \tag{3}
$$
Indeed $t^2/\lambda\ge2t-\lambda$. Two independent arms from the
same list have the indicated product of marginals on the cross.
Use $a+b\le1+ab$ on the two cross values. For the last term the
conditioning of both rows costs $r^{-2}$ and the outer weight is
$r/\lambda$, so the bound follows by disjointness of the row classes.

For the cut change $F\to p'$ in $B$ we have $U\le L_*$ and
$C\le J_*/r$. Layer cake and $r\ge\tau/m$ give error at most
$\xi L_*J_*m^2/\tau^2=D_*/128$. On each child $R'$ the mean of
$U$ is at most $2\lambda$, and for each $R,y$ the mean of $C(y)$
over $z$ is at most $\mathbb E_{x\mid R}F(x,y)\le1$. Hence
$$
            B\ge d A-2\mathbb E(d-p')_+-D_*/128.
$$
This proves $\mathbb E(p'-d)_+>D_*/16$ just as in pivot loads (7).

## 3. Accounting

Within $O(1+\log L_*)$ steps a restart or failure of the $q_*$ test
is forced. The new row and column masses relative to the old ones
satisfy (10) of pivot loads, with sizes replaced by masses. There
are $O(\log(1/D))$ restarts and $\beta\ge(2D)^{64}$ throughout when
starting on the full sets. Carry a bound $s\ge100$ on
$m,L_*,J_*,1/D_*,1/\alpha,1/\beta$, updated to $2^{s^{100}}$.
When the $q_*$ test fails, $1/q$ is bounded by a fixed polynomial
in $s$. This proves (1), absorbing $\log^* L$ and $\log^*(1/D)$
into the second term. For (2) start instead with one row group of
mass at least $H/(4K)$ and a column subset of mass at least $H/2$
with mean at least $1/2+H/2$. Apply (1) with the conditional bounds
at the start of §2. Only $J_*$ pays the initial row mass.

## 4. A change of reference measure

For a subprobability $\pi$ on actual triples with
$\pi_{XY}\le \mu\otimes\nu$ and a label law $\rho$ take
$w=d\pi/d(\mu\otimes\nu\otimes\rho)$. The two relevant bounds are on
$d\pi_{XZ}/d(\mu\otimes\rho)$ and $d\pi_{YZ}/d(\nu\otimes\rho)$.
With $\pi_z=\pi(Z=z)$ write $p_z$ for the conditional probability of
both crossed answers under independent arms given $z$, with randomized
acceptance $F$ at each cross. Then
$$
                    q=\sum_{z:\pi_z>0}\frac{\pi_z^2}{\rho(z)}p_z.
$$
It is legal to choose $\rho$ after seeing the table. For example take
it proportional to
$$
            \pi_z + \max_x \frac{\pi(x,z)}{\mu(x)L_0}
                  + \max_y \frac{\pi(y,z)}{\nu(y)J_0}
$$
where $L_0,J_0\ge1$ are at least the sums of the corresponding maxima
before dividing by these constants. Omit null atoms. The normalizer
is at most three, so $q\le 3\sum\pi_z p_z$, $L\le3L_0$, $J\le3J_0$.
This permits the two sums to be charged independently. The larger
test given by *actual occupancy* is allowed in $p_z$.

For an ordinary partial Latin table with uniform vertices take
$\pi=1_T/(ab)$ in atom notation and uniform $\rho$. Then $L\le c/b$,
$J\le c/a$ before enlarging to one, and $q=cQ/(a^2b^2)$.
On general couplings the bound concerns the two sampled arms and
their tested crosses. Counting distinct four-entry sets requires
control of repetitions, multiplicities and actual completions.

[DATA] [Local tests](code/check_codex_pivot_loads.py) include
130 fractional laws and 170 Latin laws. They check the two list
sums and both cut and load charges across 1,260 retained lists,
with 135 high-load children and 162 positive restart tests. Arithmetic
is rational except for the entropy logarithms. These are finite
checks of the inequalities, not experiments at tower scales.
