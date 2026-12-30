# A rate for the positive part after dyadic transport

[PROOF, provisional hand proof] We apply [dyadic angles](dyadic-angles.md) in the two-pivot setting. There are two potentials, one charging positive changes alone and a second charging changes of either sign. A small population of large positive predictions can be tested against a partner of either sign using the second potential.

## 1. Statement

Use $a,b,c,n,v,h,K$ and the two oriented conditional signs $u_R(y),v_R(z)$ of dyadic angles §1. In particular $b,c\ge n/5$ and the table is nonempty. Put
$$
 D=\max(0,-\mathbb E f,-\mathbb E g),\qquad
 M=\mathbb E (u_R(y))_++\mathbb E(v_R(z))_+ .
$$
For $h\ge1$ there are absolute constants $C,c_0>0$ such that
$$
   \boxed{\quad M\le C\left(\frac{D\log(2/D)}{h}+
                                        \exp(-c_0 h)\right).\quad}     \tag{1}
$$
Use zero for the first numerator at $D=0$. Thus the linear height bound at general deficit has a coefficient tending to zero with the deficit, while the error at zero deficit is exponential in the remaining height. There is no lower density hypothesis.

Write $d=\max(D,\exp(-c_1 h))$ and $L=\log(2/d)$ with $c_1$ a sufficiently small absolute constant. We will use $M=O(d)$ at every partition through a run of $\lfloor\kappa h\rfloor$ refinements with small fixed $\kappa>0$. This follows from dyadic angles (11) at $\eta=1$ whenever the remaining height is at least $h/2$. Consequently
$$
                 \mathbb E |u_R(y)|+\mathbb E|v_R(z)|=O(d)             \tag{2}
$$
on the entire run. We work for $h\to\infty$ since bounded $h$ is absorbed by $C$.

## 2. Two convex functions

Put
$$
 \psi_+(s)=(d+s_+)\log(1+s_+/d)-s_+,\qquad
 \psi_0(s)=\psi_+(s)+\psi_+(-s).
$$
For either function write $D_\psi(x,r)=\psi(x)-\psi(r)-\psi'(r)(x-r)$.
Use $D_+$ and $D_0$ accordingly. Suppose $x+y\le2q$ with $q\ge0$. For old values $r,s\in[-1,1]$ and new values $x,y\in[-1,1]$, let $P=D_+(x,r)+D_+(y,s)$, $A=D_0(x,r)+D_0(y,s)$. Then
$$
 \begin{array}{ll}
 P+q\ge rs/(8d) &\quad 0<r,s\le d,\\
 P+q\ge(r+s)/8  &\quad r,s>d,\\
 A+q\ge r/96    &\quad r>d,\ |s|\le r/4 .
 \end{array}                                                       \tag{3}
$$
Indeed $D_\psi(x,r)\ge\theta(t-x)$ for $t\le r$ and $0\le\theta\le\psi'(r)-\psi'(t)$, by the tangent at $t$ if $x<t$ and nonnegativity otherwise. In the first two lines take the two $t$ values $r/2,s/2$ and $\theta=\min(r/(d+r),s/(d+s))/2$. In the third line use $r/2,s-r/8$ and $\theta=1/12$. The derivative change on the second interval is at least $1/11$ by $\psi_0''(z)=1/(d+|z|)$, including at the origin. These bounds have no small denominator involving the lesser of the two positive inputs.

Let now $r,s$ be independent copies of a variable $U$ on $[-1,1]$. The new values and $q$ may be arbitrary subject to the condition above. Write
$$
 l=\mathbb E|U|,\quad a_0=\mathbb E U1_{0<U\le d},\quad
 a_1=\mathbb E U1_{U>d},\quad p=\Pr(U>d),
 \quad P'=\mathbb E(P+q),\quad A'=\mathbb E(A+q).
$$
By (3)
$$
      P'\ge\max\{a_0^2/(8d),\,p a_1/4\}.
$$
If $a_1>0$ and $p\ge a_1/(8l)$, then $P'\ge a_1^2/(32l)$. If $p<a_1/(8l)$, use
$\mathbb E r 1_{r>d}1_{|s|>r/4}\le 4pl<a_1/2$ to get $A'\ge a_1/192$. Also $a_1\le p$ always. Thus we can use both
$$
       a_1\le 2\sqrt{P'},\qquad
       a_1\le\sqrt{32lP'}+192 A'.                                 \tag{4}
$$
This includes the zero law and $a_1=0$.

## 3. One step

Let $S_+$ and $S_0$ be the sums over the two incident signs of the expectations of the corresponding functions at the current one-sided means. Their increments under a common row refinement are denoted by $\Delta S_+,\Delta S_0$. With $\zeta=d^2/h^4$, there is a refinement at each step satisfying
$$
             M\le C_2\left(
                    \sqrt{d(\Delta S_++\zeta)}+\Delta S_0+\zeta\right).   \tag{5}
$$
The following details justify the errors and the height allowance.

Take $\tau=d^5/(h+1)^{10}$, omit classes of size below $\tau a/m$ where $m$ is the present class count, and use bins of width at most $\tau$ on the old column means. Take a common further row refinement with normalized cut errors at most $\xi=\tau^6 a/(m^2 n)$ on $f,g$ as in dyadic angles §3. It has at most $m 2^{1+2/\xi^2}$ classes. Each step costs a bounded number of iterated logarithms of $mn/(a\tau)$, and initially this quantity has iterated logarithm at most $\log^*\max(K,n/a)+o(h)$. Thus for a sufficiently small fixed $\kappa$ all steps through $\lfloor\kappa h\rfloor$ have at least $h/2$ height remaining. Also $m/(\tau^C v)\to0$ for every fixed $C$. The estimate (2) is therefore available, including at the last partition.

On each $R,z$ take $r,s$ in §2 to be the two independent old values on $C_z$ from dyadic angles §3. Here $r$ in (3) denotes a value and the class size will be written $|R|$. Take $x,y$ to be the two **actual** average cross signs on their ordered bin product. Take $q$ to be its both-positive fraction. Then $x+y\le2q$ by the two-bit inequality. For an empty $C_z$ set all costs to zero. Write $[\cdot]=\mathbb E_R b^{-1}\sum_z(\cdot)$ and $\lambda=|C_z|/|R|$. We have
$$
         [\lambda^2 P']\le 2\Delta S_++O(\zeta),\qquad
         [\lambda^2 A']\le 2\Delta S_0+O(\zeta).                    \tag{6}
$$
To see this, $[\lambda^2\mathbb E q]=O(\tau+m/(\tau v))$ by the cutoff and the ordered count. The integrated absolute error in replacing $x,y$ by the corresponding averages of the refined means is $O(\tau+\xi c m^2/(\tau^3 a))=O(\tau)$ by the rectangular estimate in dyadic angles (7). The remainders are $O(L)$-Lipschitz in the first variable and $O(1/d)$-Lipschitz in the second, by the derivative bounds on the two functions. Replace the old value in each bin by a representative. Apply Jensen in the first argument of the remainder and change the old value back. As in dyadic angles (8), the marginal domination by uniform measure and nonnegativity pay the full remainder by its ordinary increment. This works for each order. The total errors are $O(\zeta)$ since $\tau(L+1/d)=O(\zeta)$. We may sum the same estimates with the other pivot, using its share of each increment.

Now $[\lambda(a_0+a_1)]=\mathbb E_{R,y} (1+u_R(y))(u_R(y))_+/2$ and $[\lambda l]=O(d)$ by (2). For $a_0$ use Cauchy and (3), noting $[1]\le5$. For $a_1$ on $\lambda<1/4$ use the first bound of (4) and $[1_{\lambda<1/4}]=O(d)$ from (2) for the adjacent sign. For $\lambda\ge1/4$ use the second bound of (4), $[1_{\lambda\ge1/4} l]=O(d)$ and $\lambda\le4\lambda^2$. Thus
$$
    [\lambda(a_0+a_1)]\le C_3\left(\sqrt{d[\lambda^2P']}+
                                               [\lambda^2 A']\right).
$$
Summing over the two orientations and using (6) gives (5).

## 4. Counting steps until the mass doubles

The positive mass $M_j$ at step $j$ is nondecreasing. Put $J=\lfloor\kappa h\rfloor$. We may assume $M_0\ge d/h$, or the result follows. The error terms in (5) then cost $o(M_0)$ uniformly. Throughout the run,
$$
                     S_+\le C_4 L M_j,\qquad S_0\le C_4 L d.        \tag{7}
$$
Group indices $0\le j<J$ by $m'\le M_j<2m'$, $m'=2^i M_0$, $i\ge0$. On a nonempty interval omit its last step so its endpoint still satisfies the same upper bound. If $k$ steps remain, summing (5) and using (7), Cauchy and telescoping gives
$$
          k m'\le C_5\left(\sqrt{k d L m'}+ Ld\right).
$$
Hence $k\le C_6 Ld/m'$. The omitted step also fits by $m'=O(d)$ and $L\ge\log 2$. Sum the geometric series to get $J\le C_7 Ld/M_0$, so $M_0\le C_8 Ld/h$. This proves (1).

In particular, at positive deficit the same argument works uniformly as the deficit varies with the order. The use of $S_+$ separately is important in (7). Charging everything to $S_0$ in that estimate would give a square root of the desired gain in the height.

## 5. Cuts at the endpoint

Put $d_F=\mathbb E F$. For any $[0,1]$ mask $W$ on $XY$ with at most $K$ distinct rows,
$$
 - (1/2-d_F)_+ - M/2\ \le\
                 \mathbb E W(F-1/2)\ \le\ M/2,                      \tag{8}
$$
where $M$ uses the partition by rows of $W$. Apply the positive-mean estimate to $W$ and $1-W$. Thus (1) also bounds the excess of the absolute cut discrepancy over the global half-density deficit. At the scale (1) of dyadic angles the normalized cut discrepancy is $(1/2-d_F)_++o(\epsilon)$, since the full rectangle is allowed.

For any maximizing tripartition of a linear triple system in [exponential stability (1)](exponential-stability.md), all original crossing shadows satisfy
$$
          \max_{i\ne j}\|F_{ij}-1/2\|_\square
                   \le C\big((1/3-d)_++e^{-ct}\big) n^2             \tag{9}
$$
in the **sum** convention of that note. Take two row classes for each rectangle. When the right side before multiplication by $C n^2$ is small, the parts are comparable, both incident deficits are of that order by the stability bound, and the two-pivot height is at least $t-O(1)$. Now use dyadic angles (11) at $\eta=1$ or (1) above, reducing $c>0$ if needed. The remaining range is trivial by boundedness. This proves the endpoint of exponential stability (5). For first-order restrictions in the equality case after exceptional vertices are removed see [critical transport §6](critical-transport.md).

[DATA] [Local finite checks](code/check_codex_dyadic_angles.py) tested (3) on 24,565 small pairs, 29,189 large pairs and 14,739 mixed pairs. The logarithm evaluations in this check are numerical. The step-count argument is separate.
