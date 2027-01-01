# A relative one-sided cap on a Latin lift

[PROOF, provisional hand proof] The mark is chosen on the actual
entries. The test needed of the host is just one uncoloured
trilinear comparison, with a weight on the base cells. We use
one orientation throughout. The usual rectangle cap is
[half cap (1)](half-cap.md).

## 1. Statement

Use full Latin bases of order $m$ and full Latin fillings of order
$h$, $n=mh$. Write $P$ for the pivot part, $U,V$ for the endpoint
parts, $r,j,s$ for their names, and $s=Q_r(j)$ on a base entry.
The actual matching at $p\in P_r$ is $v=H_p u$, a bijection from
$U_j$ to $V_s$ on the indicated fibres. Draw $p,u,u'$ independently
uniform on their entire physical parts and put $v=H_pu,v'=H_pu'$.
Write $j,l$ for the names of $u,u'$ and $s,t$ for those of $v,v'$.
The four slots are the two arms $(u,v),(u',v')$ and the two
crosses $(u,v'),(u',v)$. Each pair marginal is uniform.

Assume $m\to\infty$ and the following two properties.

* For every $\delta>0$ a set of at least $\delta m^2$ base entries
  contains all four positions of a uniform base description with
  probability at least $c(\delta)>0$. For abelian bases use
  [abelian steps §1](abelian-steps.md) with its tetrahedron
  removal input.
* For every choice of sets $C\subset P,A\subset U,B\subset V$,
  with relative sizes $\gamma_r,\alpha_j,\beta_s$ in each fibre,
  uniformly
  $$
  \mathbb E_{r,j}\left|
     \Pr_{p\in P_r,u\in U_j}(p\in C,u\in A,H_pu\in B)
                    -\gamma_r\alpha_j\beta_{Q_r(j)}\right|=o(1).
                                                                  \tag{1}
  $$
  The three sets are global. This is the comparison with arbitrary
  base weights in [lift profiles §5](lift-profiles.md).

For a marked subtable let $M(u,v)$ be its occupancy indicator and
$q$ the probability of four marked slots. If $q=o(1)$ then
$$
 \boxed{\quad\sup_{A,B}\mathbb E_{j,s}
       \left(\mathbb E_{u\in U_j,v\in V_s}
            1_A(u)1_B(v)(M(u,v)-1/2)\right)_+=o(1).\quad}       \tag{2}
$$
In particular at mark density at least $1/2-o(1)$, the signed
shadow $f=2M-1$ satisfies
$$
 \sup_{|a|,|b|\le1}\mathbb E_{j,s}
       |\mathbb E_{u\in U_j,v\in V_s} f(u,v)a(u)b(v)|=o(1).      \tag{3}
$$
Indeed use the four rectangles from two sets and their
complements. The sum of their signed means tends to zero after
averaging over names, by (2) on the full sets and the density
hypothesis. This bounds all the negative parts as well. Integrate
thresholds for bounded tests. No choice of a different $a$ for
each $s$, or a different $b$ for each $j$, is allowed here.

## 2. Two endpoint partitions

Suppose (2) fails by at least $\delta>0$ along a subsequence.
Start with the two sets giving this excess, partitioning each
endpoint into at most two classes. Throughout, conditioning on
the endpoint classes also conditions on **both** base names.
For current class labels $A(u),B(v)$ in $[K]$ put
$L(u,v)=\mathbb E(M\mid j,s,A,B)$. Then
$\mathbb E(L-1/2)_+\ge\delta$ at every refinement. In particular
the event $L\ge 1/2+\delta/2$ has probability at least $\delta$.

Fix a sufficiently small constant $\zeta>0$ depending only on
$\delta,c$. We may take coarse classes as above and finer classes
with average $L'$ such that
$$
 \mathbb E|L'-L|\le\zeta,\qquad
 \sup_{D,E}\mathbb E_{j,s}
       |\mathbb E_{u\in U_j,v\in V_s}1_D(u)1_E(v)(M-L')|
                       \le\zeta/K^4.                            \tag{4}
$$
The sizes are bounded in terms of $\zeta$ only. Indeed split both
sides by witnessing sets until the second test passes with the
current starting $K$ fixed. The sign of the conditional mean
is a function of $j,s$, so the test with this extra sign belongs
to the refined space. The squared projection norm increases by
at least $(\zeta/K^4)^2$ at each split. Restart from the result
if the first inequality fails, which costs energy at least
$\zeta^2$. The total energy is at most one.

Let $T$ indicate that both cross values of $L$ are at least
$1/2+\delta/2$, and write $M_1,M_2$ for the arm indicators.
For the first cross,
$$
     |\mathbb E M_1 M_2 T (M-L)(u,v')|\le 2\zeta.               \tag{5}
$$
For $L'-L$ use the uniform marginal. For $M-L'$ fix $p$ and
the four class labels. With $u,v'$ free and independent, the
two arms and all four class conditions are separate zero-one
tests on $u$ and $v'$, using $v=H_pu,u'=H_p^{-1}v'$. The remaining
test $T$ is a function of the two free names and the fixed data.
Apply (4), then sum over the at most $K^4$ label tuples. This
also works for the other cross. The two crosses have product
at least their sum minus one. Consequently
$$
               q\ \ge\ \delta\,\mathbb E M_1M_2 T-4\zeta.        \tag{6}
$$

## 3. Grouping the common pivot

We show that the arm mass in (6) is bounded below independently
of $K$. Write $\alpha_{ja},\beta_{sb}$ for the conditional
frequencies of coarse classes. For $p\in P_r$ put
$$
 w_{rj}^{ab}(p)=\mathbb E_{u\in U_j}
       1_{\{A(u)=a,\,B(H_pu)=b\}} M(u,H_pu).
$$
These are in $[0,1]$. Given $r,p,j,l$, the two vectors of weights
multiply, as $u,u'$ are independent. In particular the left side
of the next comparison retains the **same** physical pivot.

Choose a partition of each $P_r$ into boundedly many classes $C$
and replace $w$ by its average $\bar w$ at fixed $r,j,C$. For
any given $\xi>0$ the replacement in $\mathbb E M_1M_2 T$ costs
at most $2K^4\xi$. Here are details. For each $r$ refine on the
$p$ side alone until for each $a,b$
$$
    \sup_{D\subset P_r,E\subset [m]}
       |\mathbb E_{p\in P_r,j}1_D(p)1_E(j)
                         (w_{rj}^{ab}(p)-\bar w_{rj}^{ab}(p))|
                    \le \xi .
$$
Each split costs at least $\xi^2$ in the sum of the $K^2$
projection energies, so the bound is uniform in $r$. Telescope
the two factors at fixed four labels. With $l$ fixed the other
arm is a bounded nonnegative function of $p$ and $T$ is a zero-one
test of $j$. Integrating thresholds gives error at most $\xi$.
Exchange the roles for the second replacement.

Label the classes consistently, padding by empty classes, and
let $\gamma_{rc}$ be their relative sizes. At $s=Q_r(j)$ clip
$\bar w_{rj}^{ab}(c)$ from above by $\alpha_{ja}\beta_{sb}$.
The lost mass averaged with $\gamma_{rc}$ over $r,j,c$ and
summed over $a,b$ is $o(1)$ by (1) on the three class labels,
since before averaging the mark is bounded by the uncoloured
indicator. Here the number of labels is fixed before the limit.
The cost in two arms is at most twice that lost mass, since
each vector has sum at most one. Divide the clipped quantity by
$\alpha_{ja}\beta_{sb}$ to obtain $W_{rj}(c,a,b)\in[0,1]$, set
to zero on empty classes. Thus in the new experiment the five
class labels are independent with the respective name-conditioned
laws, with one common pivot class used by both weights $W$.
Moreover the expectation of one $W$ restricted to $L\ge1/2+\delta/2$
on its own pair is at least $\delta/2-o(1)$ by the definition
of $L$ and the lost mass estimate.

## 4. Sampling representatives

Draw one independent class per name in each part. Keep the base
entries with $L\ge1/2+\delta/2$ and $W\ge\delta/8$ at the sampled
classes. Their expected density is at least $\delta/4$ for large
orders. With probability at least $\delta/8$ it is at least
$\delta/8$. On this event apply base recurrence. Drop the
restriction on $W$ at the two crosses, and bound the two arm
weights below by $\delta/8$ on the retained descriptions. The
class sampling on the five remaining names agrees exactly with
the preceding experiment except when $j=l$, of probability $1/m$.
This gives
$$
        \mathbb E M_1M_2 T\ \ge\
           (\delta/8)^3 c(\delta/8)-2K^4\xi-o(1).
$$
Choose $\zeta<\delta(\delta/8)^3 c(\delta/8)/16$ in §2, then
$\xi<\zeta/K^4$. Equation (6) contradicts $q=o(1)$.

This argument needs neither a four-slot transfer nor any
independence claim on the marked matching after conditioning on
its labels. The trilinear requirement (1) is imposed only on the
uncoloured host.
