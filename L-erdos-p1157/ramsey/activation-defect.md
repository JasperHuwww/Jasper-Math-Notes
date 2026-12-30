# Pair structure and a second matching in the activation deficit

[PROOF, provisional hand proof] The following estimates are finite. They need a partial Latin square and the number of ordered positive angle failures. No centre sign or cut estimate is needed. The starting first activation inequality and the angle error count are from [activation cap §1](activation-cap.md) and [fresh flip (3)](../fresh-flip.md). We retain the deficit that arises on dropping one activation, in two different ways.

## 1. Statement

Use $E\subset X\times Y\times Z$ with all parts of size $n$. Write $G(i,z)$ for the $XZ$ shadow and $P_b i=z$ for an actual cell $(i,b,z)$. Let $B$ be the number of ordered $(i,j,b)$ with distinct rows, both cells at $b$ present, and
$G(i,P_b j)=G(j,P_b i)=1$. Thus $B\le12 N$ for the genuine four-edge count. Each such pair with the two completing cells uses at most two rows, two symbols and three labels, and its initial ordered cells can be specified in at most twelve ways.

Use random data $u$ with a conditional row law $\mu_i=\Pr(i\mid u)$, $\mu_i\le\lambda$ and $\mathbb E_u\mu_i\le C/n$ for every $i$. Let $S=S_u\subset Z$ be arbitrary, and put
$$
 H_i(z)=1_S(z)G(i,z),\qquad A_i(b)=1_{\{P_b i\text{ exists in }S\}},
 \quad \theta(z)=\sum_i\mu_i H_i(z),\quad a_b=\sum_i\mu_i A_i(b).
$$
Here $H$ is a restricted incidence table, not the $YZ$ shadow. The averages on labels and symbols are uniform on the full sets. Set
$$
 a=\mathbb E_{u,b}a_b=\mathbb E_{u,z}\theta(z),\qquad
 D=2\mathbb E_{u,z}\theta(z)(1-\theta(z))-a^2,\qquad
 \xi=\lambda(1+CB/n^2).
$$
For each data value let $K_H(i,j)=\langle H_i-\theta,H_j-\theta\rangle$ and $K_A(i,j)=\langle A_i-a_\cdot,A_j-a_\cdot\rangle$ be the two centered Gram kernels. Norms on their two axes use $\mu\otimes\mu$. Then
$$
 \boxed{\quad
 D+2\xi\ \ge\
 \max\left\{\mathbb E_u(4\|K_H\|_{\rm HS}^2+\|K_A\|_{\rm HS}^2),\
                    \frac{a^2(1-a)^2}{n\lambda}\right\}.
 \quad}                                                               \tag{1}
$$
In the second term we will use a fresh label on the two subprobabilities left by the first experiment. Replacing either of these by a uniform distribution on its support could change the estimate.

## 2. A signed pair deficit

Given $u$ draw $i,j$ independently from $\mu$. Define
$$
    e_{ij}=\mathbb E_z(H_i(z)-H_j(z))^2-\mathbb E_b A_i(b)A_j(b).
$$
At a fresh $b$ let $L$ be the probability that $i$ is active, $j$ is inactive and $G(j,P_b i)=0$, averaged over $u,b,i,j$. Here inactive includes a present cell with image outside $S$. Let $P^{++},P^{--}$ be the probabilities that both rows are active and the two crosses are both positive or both negative respectively, including repeated rows. Then
$$
      D=\operatorname{Var}_{u,b}(a_b)+2L+P^{--}-P^{++},
                   \qquad P^{++}\le\xi.                             \tag{2}
$$
Indeed at fixed $u,i,j$ the first term of $e_{ij}$ is the sum of the two one-sided miss probabilities by injection of a row matching. Subtracting the joint activation probability gives the two single-active misses and the double-negative indicator minus the double-positive indicator in expectation over $b$. This holds on the diagonal as well. Averaging $e_{ij}$ gives $D-\operatorname{Var}(a_b)$. Repetitions cost at most $\lambda$, while the unconditional atom of a pair of rows is at most $C\lambda/n$.

In particular $\mathbb E |e_{ij}|\le D+2\xi$. Double centering this kernel on $\mu$ gives exactly $-2K_H-K_A$, as the two one-row terms disappear. Centering is an orthogonal compression on each axis, and $|e_{ij}|\le1$. The two positive semidefinite kernels have nonnegative Hilbert–Schmidt inner product. Thus
$$
    \mathbb E_u(4\|K_H\|_{\rm HS}^2+\|K_A\|_{\rm HS}^2)
      \le\mathbb E_u\|2K_H+K_A\|_{\rm HS}^2\le\mathbb E e_{ij}^2\le D+2\xi .
$$
There is also a direct estimate on any bounded centered test $w_i=w(u,i)$, $|w_i|\le1$, $\sum\mu_i w_i=0$. Testing $-e_{ij}$ by $w_iw_j$ gives
$$
  \mathbb E_u\left(2\Big\|\sum_i\mu_i w_i H_i\Big\|_2^2+
                         \Big\|\sum_i\mu_i w_i A_i\Big\|_2^2\right)
                    \le D+2\xi.                                     \tag{3}
$$
If the activation bound is saturated with $\xi=o(1)$, this gives rigidity under every posterior thinning of mass bounded below. For instance, for $0\le f_i\le1$ with $r_u=\sum_i\mu_i f_i\ge r>0$, take $w_i=f_i-r_u$ and divide by $r_u$ to bound the combined mean squared change by $(D+2\xi)/r^2$. The conclusion uses the original probe set even after thinning.

## 3. Testing the complementary rectangle

At fixed $u,b$ put subprobabilities
$$
  \nu_j=\mu_j(1-A_j(b)),\qquad
  \rho_z=\sum_{i:P_b i=z}\mu_i A_i(b).
$$
Their masses are $1-a_b$ and $a_b$ and all their atoms are at most $\lambda$. Set
$$
    l=\sum_{j,z}\nu_j\rho_z(1-G(j,z)),\qquad p=a_b(1-a_b)-l.
$$
Then $\mathbb E l=L$, and $p$ counts the actual occupied pairs of this rectangle with the product weights. Split them by an independent matching label $s$, writing
$$
    t_s=\sum_{j,z:(j,s,z)\in E}\nu_j\rho_z,\qquad
       p^2\le n\sum_s t_s^2 .
$$
The sum on the right before the factor $n$ counts pairs $(j,s,z),(k,s,w)$. The contribution where the cross $(j,w)$ is absent is at most
$$
  \sum_{j,w:G(j,w)=0}\nu_j\rho_w
              \sum_{s:\,P_s j,\ T_s w\ {\rm defined}}\rho_{P_s j}\nu_{T_s w}
       \le \lambda\min(a_b,1-a_b)l
$$
by the two injections in $s$, where $T_s$ is the inverse matching. Allowing either missing cross costs at most $\lambda l$.

For the remaining pairs, coincident cells cost at most $\lambda^2 p$. On each of the $B$ distinct ordered double positives,
$$
      \mathbb E_{u,b}\nu_j\rho_z\nu_k\rho_w
          \le\lambda^2\mathbb E_{u,b}\mu_j\rho_z\le C\lambda^2/n^2.
$$
In fact $\mathbb E_b\rho_z\le1/n$ at fixed $u$ by injection of $b$ for each original row. This is the reason for averaging over the first matching before charging the second angle errors. Thus
$$
           (\mathbb E p)^2\le\mathbb E p^2
                         \le n\lambda(L+\xi).                      \tag{4}
$$
Put $x=a(1-a)$. Since $\mathbb E p=x-\operatorname{Var}(a_b)-L$, (2) gives $x^2\le(\mathbb E p)^2+2x(D+\xi)$. Use $2x\le1/2\le n\lambda/2$ and $2L\le D+\xi$ in (4) to get the second term of (1). Both terms in (1) use a common budget. They are not added.

## 4. Consequences and scale

For the light message interpretation of [nested hinges §1](nested-hinges.md) take $S_u$ to be the event that the message is in the top half at each fresh probe $z$, with ties split by adding independent marks before the probe. Write $v(z)=\mathbb E_u|\nu(u,z)-\xi_z|$ for the median deviation of the posterior sign, $\bar\nu_z$ for its message mean, and $m=\mathbb E_z v(z)$. Here $\nu(u,z)$ denotes the conditional sign mean and $\xi_z$ the median, distinct from the subprobability and the scalar error above. Exactly
$$
        a=(1+m+\mathbb E_z\bar\nu_z)/4,\qquad
        D\le 2a-5a^2 .
$$
Indeed activation has support of probability at most one half, so $\mathbb E\theta^2\ge2a^2$. The tangent at $a=2/5$ therefore gives
$$
   m+\mathbb E_z\bar\nu_z
        \le .60-\frac{2a^2(1-a)^2}{n\lambda}+4\xi.                  \tag{5}
$$
No cut error has been used. With a further restriction to any set of fresh probes one can insert (1) before dropping the column variance. In particular with $S_u$ restricted to a set $T$ of density $d$ the upper bound on $D$ is
$$
      \tfrac14\big(d-\mathbb E 1_T(v+\bar\nu)^2\big)
           -(d+\mathbb E1_T(v+\bar\nu))^2/16 .
$$
This is the finite version of the slack used in nested hinges.

Let $R=1+N/n^2$, $v_*=n/R$, with $C$ bounded. On any sequence with $a$ bounded away from zero and one and $n\lambda=o(\sqrt{v_*})$, the second term in (1) dominates $\xi$ in order. Thus $D=\Omega(1/(n\lambda))$. The posterior atom condition $\lambda R=o(1)$ alone only implies $\xi=o(1)$. It need not make $\xi$ negligible relative to $1/(n\lambda)$. Similarly the sign mean in (5) is usually only $o(1)$ under the cut hypothesis. This does not yield a uniform replacement below $.60$ for all light messages, or a stronger unconditional deletion table by itself.

For comparison, in [activation cap §1](activation-cap.md) take the input to be the outer symbol and the probe set $A^+$, so $d=\mathbb E |A^+|/n$, $a=\mathbb E\int_{A^+}\theta$. When $d>0$, Jensen gives $D\le 2a-(1+2/d)a^2$. In particular the $7/9$ endpoint with $d\to1/4,a\to2/9$ and $\lambda R=o(1)$ forces both centered Gram norms to vanish in squared mean. The conclusion persists on every positive-fraction conditional thinning by (3), for the same $A^+$. It only concerns the restricted incidence and activation arrays. It gives no claim about the full complementary probe set.

[DATA] [Finite checks](check_activation_defect.py), seed 1157517, tested 198 arbitrary partial boards, 8,448 centered entries, 1,188 first matching choices and 7,547 ordered second-matching hits. The witness count was enumerated directly on 88 boards of order at most five. These tests use $C=n\lambda$ for a single deterministic data value. A second test used 80 mixtures with uniform prior and 640 posterior laws, including split median ties, the averaged angle charge with $C=1$ in (4) and the finite bound (5). The proofs for general data remain hand deductions.


## 5. Two sets close to equality

For two data-dependent probe sets $S,T$ denote by $a(V),D(V)$ the quantities of §1 at any such set $V$. Put $d(V)=D(V)+\xi\ge0$. There is an exact relation
$$
      d(S)+d(T)=d(S\cap T)+d(S\cup T)
                    +2a(S\setminus T)a(T\setminus S).
$$
Indeed the integral of the pointwise variance is modular in the set and the squared mean gives the product. Thus if $d(S),d(T)\to0$ the two sets are asymptotically nested in activation mass. This works even if the laws on messages are highly nonuniform, provided the same law serves both sets.

Suppose $T\subset S$ and put $U=S\setminus T$. Draw $i,j$ conditionally independently and use the same fresh $b$. On the event $A_i^T(b)A_j^U(b)=1$ the prescribed bits are
$$
                G(j,P_b i)=1,\qquad G(i,P_b j)=0 .                 \tag{6}
$$
The unconditional probability of being on this event and violating either prescription is at most $d(T)/2+\xi$. The first failure is included in $L$ for $T$ in (2). Given the first bit the other failure costs a double positive. The mass of the event differs from $a(T)a(U)$ by at most
$\sqrt{d(T)}(\sqrt{d(S)}+\sqrt{d(T)})$ by (2) and Cauchy on the two label means. Conditions (3) for $S,T$ also imply stability for $U$ by subtraction, without requiring that $U$ be saturated. In fact $D(U)=D(S)-D(T)+2a(U)a(T)$. Losing the last term would give the wrong saturation test.

Here is a necessary condition in the application to [nested hinges (3)](nested-hinges.md). Use the light posterior regime $\xi=o(1)$ and $\mathbb E_z|\bar\nu_z|=o(1)$. Fix its prices with $m\ne n_0$, and suppose the bound (3) there is attained up to $o(1)$ along a sequence with $Y$ bounded below. Write $S_0=\{v>\alpha\}$ and $T_0=\{v>\alpha+\beta\}$, and intersect each with the top half of messages to obtain $S,T$ for (6). Then necessarily
$$
 \begin{split}
   p_0&\to1-U_0,\qquad a(S)\to r/2,\qquad a(T)\to s/2,\\
   v&=1-s/2+o_{L^2(T_0)}(1),\\
   v&=1-(r+s)/2+o_{L^2(S_0\setminus T_0)}(1)\quad\text{if }r>s .
 \end{split}                                                        \tag{7}
$$
The last two $L^2$ laws use normalized restrictions.

Indeed the two positive weights force the residuals of the two applications of nested hinges (2) to vanish. For $V_0=S_0,T_0$, use $d_0=\Pr(V_0)$, $h_0=\mathbb E 1_{V_0} v$, $q_0=\mathbb E 1_{V_0} v^2$. The residual is
$d_0-q_0-(d_0+h_0)^2/4+((d_0+h_0)/2-r_0)^2$ for $r_0=r,s$ respectively. The first three terms together are at least $4D(V)-o(1)$ by §4, and $D(V)\ge-\xi$. Thus $D(V)\to0$, $d_0+h_0\to2r_0$ and $d_0-q_0\to r_0^2$. In particular $T_0$ has positive lower mass. The step $BY\le U_0 X$ must be tight in the limit since $m\ne n_0$. Here $X=B$, hence $Y\to U_0$ forces $p_0\to1-U_0$. The residual square on $S_0\setminus T_0$ forces $v$ to approach $m$ there, and strict convexity of the sum of squares on $T_0$ forces $v$ to approach its minimizing constant there. On $T_0$ divide the limits of $d_0-q_0$ by those of $d_0+h_0$ to obtain $1-v\to s/2$ at that constant. Subtract the corresponding identities for the two sets and divide to get $1-m=(r+s)/2$ when $r>s$. This proves (7). It describes a possible limiting equality of the combined **row cost**, with no assertion that the final deletion threshold can be attained.


[DATA] The same checker includes 198 two-set tests of modularity, the signed difference with the activation product, and the prescribed direction and its mass in (6). An initial check of the signed difference used $d(U)$ on the left with $D(S)-D(T)$ on the right. It now subtracts the matching $\xi$ on the left. The limiting argument in (7) is separate.

