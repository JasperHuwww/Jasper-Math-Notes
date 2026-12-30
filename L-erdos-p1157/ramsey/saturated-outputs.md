# Equality in the two matching comparisons

[JOINT PROOF, provisional hand proof] Assume the half regime, $N=O(n^2)$ and $K_-^Y+|Q_*|=o(1)$. Use [mixed output charge (4)–(5)](mixed-output-charge.md) and its notation. Suppose a family $\mathcal H$ of ordered label pairs has positive lower density and $d_{bs}\to1/3$ in absolute mean on $\mathcal H$. We may take $d_{bs}\ge0$ there by trimming. Such a family exists along any subsequence with $e_Y\to1/9$, by skew and (4). We do not assume there is a host attaining this value.

Take **all** triangles of pairs in $\mathcal H$, with the uniform occurrence law. Given $b$ this is the uniform edge law of a simple bipartite graph on $s$ and $\omega=(a,b,c)$. Indeed $(a,b,s)$ recovers $t,r,c$. The list has order $n^3$ by the pair tilt. A representation drawn at a root means a uniform neighbouring label $s$. For §§1–2 one may further restrict to any positive-density sublist, always recomputing this law. Section 3 uses complete lists at the selected pairs.

## 1. Three concentration equalities

Use $V_\omega$ for the positive set, $I_s(p)=F(p,s),J_s(p)=H(s,P_b p)$ on $A_b$, and $\chi_s=I_s J_s$. At each incidence keep
$$
 L_s=\{p\in V_\omega:\chi_s(p)=1,\ P_s p\notin B_b,\ T_s P_b p\notin A_b\},
 \qquad U_s=P_s L_s,\qquad R_s=T_s P_b L_s.
$$
Suppress $\omega$ in the notation. Write $\mathbb E_s$ for conditioning on the root. Then
$$
 \begin{split}
 \mathbb E_s\chi_s&=\tfrac23 1_{V_\omega}+o_{L^2}(1) &&\text{on } A_b,\\
 \mathbb E_s1_{U_s}&=\tfrac13 1_{Z\setminus B_b}+o_{L^2}(1),\\
 \mathbb E_s1_{R_s}&=\tfrac13 1_{X\setminus A_b}+o_{L^2}(1).
 \end{split}                                                       \tag{1}
$$
The norms include the root law and the indicated coordinate with full denominator $n$.

Indeed $L_s$ loses only $o(n)$ elements in occurrence mean from the set of all $11$ by the forced signs and the two flips. We have $|V_\omega|/n\to1/4$, $|L_s|/n\to1/6$ in absolute mean, and the $00$ mass in $V_\omega$ vanishes. The error for two positive opposite crosses tends to zero by [positive outputs §§2,4](positive-outputs.md). For this error estimate alone drop roots of bounded or slowly growing own multiplicity, at a cost tending to zero. All the quantities being averaged are bounded. In particular no regularization of the incidence law is needed.

Write $\int$ for the sum on $V_\omega$ divided by $n$ and $\eta=\mathbb E_s1_{L_s}$ there. The common input density in each orientation is at least $2(1/6)^2-o(1)=1/18-o(1)$ in mean by Cauchy. The average of the two is at most
$$
              \mathbb E_\omega\int\eta(1-\eta)+o(1)
                          \le 1/6-4(1/6)^2+o(1)=1/18+o(1)
$$
by the two charges of positive outputs (12). Each inequality is therefore tight. Subtract the squares of the respective means on each region to get (1), using the typical region sizes and boundedness on exceptional roots.

In particular, at a typical root the centered incidence matrices in (1) have vanishing cut norm in mean over the roots, using row measure uniform on the fibre and column mass $1/n$. Otherwise select at each root a witnessing subset of rows and a signed column test, reversing the sign as necessary. A nonvanishing integrated cut gives a positive-density sublist contradicting (1) on its own law. This also applies to the indicator of $L_s$ in place of $\chi_s$.

## 2. Equality in the charge and the distribution of misses

At a root take independent representations $s,s'$. In the first orientation use the missing-cross set and its size
$$
    M_p=\{s': I_{s'}(p)=0\},\qquad d(p)=\Pr_{s'}(s'\in M_p)
                         \quad(p\in V_\omega).
$$
Use $M'_p,d'(p)$ with $J$ in the other orientation. The following conclusions hold in integrated mean, with denominator $n$ for inputs or outputs.

* For $p\in L_s$ and $s'\in M_p$ one has $P_s p\in U_{s'}$, up to vanishing exceptions. Similarly $s'\in M'_p$ forces $T_s P_b p\in R_{s'}$.
* For $u\in U_s\cap U_{s'}$ exactly one of $s'\in M_{T_s u}$ and $s\in M_{T_{s'}u}$ holds, up to vanishing exceptions. For $j\in R_s\cap R_{s'}$ use $M'$ and the outputs $T_b P_s j,T_b P_{s'}j$.
* Consequently
$$
           (|U_s\cap U_{s'}|+|R_s\cap R_{s'}|)/n
                    = |L_s\mathbin{\triangle}L_{s'}|/n+o_{L^1}(1). \tag{2}
$$

To see this, at a common input charge one for each missing opposite cross. Zero charges there cost $o(1)$ by the actual four-edge bound. Two charges there, and every charge away from common inputs, give nonnegative slack. The sum of both slacks tends to zero by §1. To obtain (2) add the charges in both orientations. On each $p\in L_s$, the other representation contributes once precisely when it does not retain $p$, apart from $00$ and flip failures, negligible on $V_\omega$. Include both orders.

There is also a distributional bound. For every fixed convex continuous function $\phi$ on $[0,1]$,
$$
       \mathbb E_\omega \frac4n\sum_{p\in V_\omega}\phi(d(p))
                   \ \le\ 3\int_0^{1/3}\phi(x)\,dx+o(1),             \tag{3}
$$
and likewise for $d'$. In particular both have asymptotic mean $1/6$ and variance at most $1/108+o(1)$ in this measure. Their sum tends to $1/3$ in absolute mean by (1).

Indeed at a fixed input $u$, on the labels active at $u$ orient $s\to s'$ when $s'\in M_{T_s u}$. Complete the defective pairs arbitrarily to a tournament. Its outgoing degree at $s$, divided by the **full** fibre size $m$, differs from $d(T_s u)$ by $o(1)$ in the integrated active-incidence measure, by the first two conclusions. For $k$ active labels, the degrees are majorized by $0,\ldots,k-1$. Any $l$ vertices send at most $l(k-l)+\binom l2$ arcs and equality holds at $l=k$. Thus the sum of $\phi$ of normalized degrees divided by $m$ is at most $m^{-1}\sum_{j<k}\phi(j/m)$. Now $k/m\to1/3$ in mean on the half-sized input region, and $m\to\infty$ in root probability. The resulting bound is $\frac12\int_0^{1/3}\phi(x)\,dx+o(1)$ in full units. The same left side is $\mathbb E_\omega\int\eta\phi(d)+o(1)$, with $\eta\to 2/3$ on $V_\omega$. This gives (3), including equality for affine tests.

## 3. A conditional transition on labels

Now keep all occurrences at the selected pairs. For each $b$ with positive mass use the two marginal probability measures of the incidence graph in the introduction. Let
$$
     P\psi(s)=\mathbb E[\psi(\omega)\mid b,s],\qquad
     P^*v(\omega)=\mathbb E[v(s)\mid\omega],\qquad
     \mathcal T=P P^*.
$$
This is a positive semidefinite Markov contraction on labels with the incidence marginal, which need not be uniform. Apply the operators in the first variable, using uniform probability on $p\in A_b$ for the second variable. This change from full units costs a bounded factor at typical $b$ since $|A_b|/n\to1/2$ in $b$-probability. Define
$$
       C(s,p)=\chi_s(p)-1/3,\qquad
       L(s,p)=(I_s(p)+J_s(p)-1)/3.
$$
Here $L$ is a real matrix, distinct from the output sets $L_s$ of §1. We claim in the integrated squared norms
$$
        P^*C=W/3+o_{L^2}(1),\qquad PW=3L+o_{L^2}(1),
             \qquad \mathcal T C=L+o_{L^2}(1).                    \tag{4}
$$
The first follows from (1). For the second, on all but $o(n^4)$ tests the baseline is exact. Indeed it is contained in $V_\omega$ up to negligible errors and both sets have size $n/4+o(n)$ in absolute occurrence mean. Thus
$$
 W_\omega(p)=I_s(p)+J_s(p)-1+(J_s(p)-I_s(p))g(p,t)
$$
outside that error. At fixed $b,s$, $t$ runs injectively over the list. The sum over $p\in A_b$ of the absolute row sums of $g(p,t)$ on this list is $o(n^2)$ uniformly by the cut estimate. Sum **before** dividing by the incidence count. This proves the second equality, since bounded absolute mean errors suffice. The third follows by contraction.

Write norms and inner products below over the two probability coordinates at $b$. With errors tending to zero in $L^1(b)$,
$$
 \|C\|^2=2/9+o(1),\qquad
 \langle C,\mathcal T C\rangle=1/9+o(1),\qquad
 \|\mathcal T C\|^2=2/27+o(1).                                    \tag{5}
$$
Indeed the $11,00$ probabilities each approach $1/3$ in absolute pair mean in these units. The middle quantity is $\|P^*C\|^2$.

The operator norm of the matrix $L$ from the $p$ probability space to the $s$ probability space tends to zero in $b$-probability. In fact write $L=(f(p,s)+h(s,P_b p))/6$. At $b$ with at least $\delta n^2$ selected incidences the label weights are at most $1/(\delta n)$. The two cuts on $f,h$, with $p\mapsto P_b p$ injective, give vanishing cut norm for each fixed $\delta>0$ on typical $A_b$. The remaining $b$ with too few incidences have total mass $O(\delta)$. Bounded kernels of vanishing cut norm have vanishing operator norm, for instance by truncating unit vectors at height $K$, using an $O(1/K)$ error in each $L^1$ tail, then taking $K\to\infty$.

## 4. Many large eigenvalues but sublinear total trace

For any fixed $0<t<2/3$, let $\Pi_t$ be the label projection onto eigenvalues of $\mathcal T$ exceeding $t$. Then in $b$-probability
$$
 \begin{split}
 \|\Pi_t L\|^2&\ge (2/3-t)/9-o(1),\\
 \operatorname{rank}\Pi_t&\longrightarrow\infty,\qquad
           \mathbb E_b\operatorname{tr}\mathcal T=o(n).
 \end{split}                                                       \tag{6}
$$
The trace assertion is an integrated estimate. In particular $\operatorname{rank}\Pi_t=o(n)$ in probability. For the first bound, on each eigenvalue $\lambda\in[0,1]$ use
$\lambda^2 1_{\lambda>t}\ge\lambda^2-t\lambda$. Apply (5), then (4). A bounded rank would capture vanishing squared mass by the operator bound on $L$.

For the trace, put $k_s=\deg(s)$, $m_\omega=\deg(\omega)$ and $M_b=\sum_s k_s$. The diagonal entry at $s$ equals
$$
                 \frac1{k_s}\sum_{\omega\sim s}1/m_\omega.
$$
Pairs in the selected graph with $0<k_s<n/12$ number $o(n^2)$ by the incidence count $k_s/n=(1+d_{bs})/8+o_{L^1}(1)$ there. Each costs at most one, and the $b$ marginal is $O(1/n)$. For the rest the trace at $b$ is at most $(12M_b/n)\mathbb E[1/m_\omega\mid b]$. Use $M_b\le n^2$ and divergence of own multiplicity. This gives (6).

In fact **the same sublinear-dimensional subspace captures at least two thirds of each adjacent sign's energy** in the iterated limit. Write $F_0=f(p,s), H_0=h(s,P_b p)$ as matrices on the same spaces. Then
$$
        \lim_{t\downarrow0}\limsup_n
        \Pr_b\left(\min_{D\in\{F_0,H_0\}}\|\Pi_t D\|^2
                                    <2/3-\epsilon\right)=0          \tag{7}
$$
for every $\epsilon>0$. Indeed $\langle D,L\rangle=2/9+o(1)$ and $\|L\|^2=2/27+o(1)$ in probability. By (4), $\|(1-\Pi_t)L\|\le t\|C\|+o(1)$. Now use Cauchy on $\langle\Pi_t D,L\rangle$. These are restrictions to the selected labels and the matching at $b$. They do not give a single global subspace.

The sign $W$ also has small operator norm as a matrix from $p$ to the roots at typical $b$. For any unit vector $\phi$ on the $p$ space,
$$
         \|(P^*C)\phi\|^2=\langle C\phi,(\mathcal T C)\phi\rangle
                    \le \|C\|\,(\|L\|_{\rm op}+\|\mathcal T C-L\|).
$$
Use (4). Finally $C$ itself is cut-small in $b$-probability. If a mean cut persisted, choose the witnessing subset of labels at each $b$ and a column test of modulus at most one with the appropriate sign. Retain all incidences of those labels. The resulting family of pairs still has positive density and bias tending to $1/3$ in mean. Its version of the last display makes the new mean of $C\phi$ vanish, since averaging $P^*C\phi$ gives the same mean. This contradicts the selected cut after accounting for the retained mass. One cannot infer this directly from small norm of $\mathcal T C$ in the original law.

The results are necessary conditions for saturation. The small cut and the growing rank in (6) are compatible by themselves. No contradiction to equality in (4) of mixed output charge is claimed.

[DATA] [Exact checks](check_saturated_outputs.py) used 14,872 unordered comparisons of the two orientations on 286 partial tables including 842,740 ordered probe tests, 85,688 partitions of common-input charge with all failures restored, 497 irregular incidence kernels and all 33,867 labelled tournaments of orders one to six. These test finite identities and inequalities only.
