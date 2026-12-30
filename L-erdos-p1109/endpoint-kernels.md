# Conditional laws given one or two entire integer endpoints

Local proof draft, 2026-12-27. The independent collaboration thread suggested using conditional exchangeability to identify an invariant kernel and gave the maximum-atom estimate below. We use an exact finite reversible kernel and a compact-set minorization argument to avoid iterating approximate continuous kernels.

## 1. Statement

Use the hypotheses and notation of [the full-shift result](full-shift-tv.md). In particular we are in the hypothetical two-digit near-equality regime, $d$ is fixed, the prime tuple is typical, $\mathcal G=\prod_i\mathbb Z/p_i^2$ and $\pi$ is the residue projection. Put
$$
 G(j)=S_*^{-1}g_d(Z(j)),\qquad D(j)=G(j)^\alpha,\qquad
 \mathcal Q(j_1,j_2,j_3,j_4)=
 \frac{1_{j_1+j_2=j_3+j_4}\prod_i D(j_i)}
      {\mathcal E_{\mathcal G}(D)}.
$$
This is a probability on the actual finite residue equation. For each nonempty proper subset $I$ of the four slots the following mean conditional total variation tends to zero:
$$
 \boxed{
 \mathbb E_\Pi\left\|
 \mathcal L_\Pi\big((\pi X_i)_{i\notin I}\mid(X_i)_{i\in I}\big)
  -\mathcal Q\big((j_i)_{i\notin I}\mid j_i=\pi X_i,\ i\in I\big)
                   \right\|_1=o(1). }\tag{1}
$$
In the second kernel the indices in $I$ alone are fixed. The first kernel conditions on their full values in $\mathbb Z$. The case of three fixed slots is immediate since the fourth is determined. For a single active prime, (1) holds at each good prime. For tuples use [the joint residue estimate](prime-conditional-tv.md).

## 2. Maximum atom and untrimmed collisions

Let $\sigma=\pi_*\mu$, $M_0=\max \sigma$, $\tau=3\alpha/2>1$. The optimizing four-indicator bound summed with the first residue fixed at a largest atom and three-input Young give
$$
 M_0\le M_0^\alpha(\sum_j\sigma(j)^\tau)^2.
$$
The three-input bound is the convolution estimate $\ell^{3/2}*\ell^{3/2}*\ell^{3/2}\to\ell^\infty$. Since $\|\sigma-G\|_1=o(1)$ and $G\le C/S_*$, the $\sigma$ mass above $2C/S_*$ is $o(1)$. Therefore
$$
 M_0^{(1-\alpha)/2}\le(2C/S_*)^{\tau-1}+o(1)M_0^{\tau-1}.
$$
Dividing by $M_0^{\tau-1}$ gives $M_0^{\beta/2}$ on the left. This is bounded below since $M_0\ge1/|\mathcal G|$ and $\beta\log|\mathcal G|=O_d(1)$. As $\tau-1$ is bounded away from zero, $M_0=O_d(1/S_*)$. The function $z^{2\alpha}$ is uniformly Lipschitz on the bounded range of $S_*\sigma,S_* G$. Consequently
$$
 S_*\left(\sum_j\sigma(j)^{2\alpha}\right)^2
 \longrightarrow C_d=\int\varphi_d^2
$$
by the same calculation as [the diagonal estimate, (3)](full-shift-tv.md). Thus that argument yields (4) there with the actual untrimmed probability $\pi_*\nu_h$, and the averaged scaled collision converges to $C_d$.

## 3. Conditioning on two slots

For an opposite-side pair, say $(X_1,X_3)$, the remaining pair given the two integers has the start law $\nu_{X_1-X_3}$, with the other endpoint determined by adding this same shift. The analogous finite kernel under $\mathcal Q$ is proportional to $D(j)D(j+\pi h)$. By [the full-shift result](full-shift-tv.md) the start is close in mean $\ell^1$ to the grid Gaussian of covariance $I_d/3$ at $-H(h)/2$.

For a same-side pair, say $(X_1,X_2)$, put $s=X_1+X_2$, $B_s=\sum_x f(x)f(s-x)$. This time the conditioning has weights $B_s^2/\mathcal C$ and the remaining pair is given by the start law $f(x)f(s-x)/B_s$ and its reflection across $s/2$. Sample two such starts independently given $s$. They recover the actual four-slot law by taking the two sums equal to $s$. Equal start residues force equal end residues. Hence the same diagonal estimate of §2 applies. The normalized sum vector has coordinates
$$
 H^+(s)_i=[a_{p_i}s-2c_{p_i}]_{q_i}/s_i.
$$
On tight boxes it equals $Z(\pi X_1)+Z(\pi X_2)$, so it is tight and the centred first term $Z(\pi X_1)-H^+(s)/2$ has limit $N(0,I_d/3)$ by the Gaussian slot law. In fact it is half the same-side difference up to vanishing probability of wrap. The proof of [the full-shift result, §3](full-shift-tv.md) now gives mean $\ell^1$ convergence of the projected start to the grid Gaussian centred at $H^+(s)/2$ with covariance $I_d/3$.

In both cases these grid Gaussians may be replaced by the corresponding exact conditional kernels of $\mathcal Q$. For bounded normalized sum or shift, on each fixed compact box there is no wrap for large $N$. The product of two $D$ factors, completing squares and normalizing, gives the indicated centre and precision $2\alpha\to3/2$ in the Gaussian exponential. Outside the box bound one factor by $O_d(S_*^{-\alpha})$ and use the Gaussian tail of the other. The normalizing sum is bounded below by a fixed positive multiple of $S_*^{1-2\alpha}$ for bounded parameters by restricting to a unit box. This proves uniform $\ell^1$ approximation there by Riemann summation, and tightness handles all other parameters. This proves (1) for $|I|=2$.

## 4. Conditioning on one slot

Fix $X_3=x$ and let $z=\pi x$. Write $P_x$ for the conditional law of $\pi X_1$ and define the kernel on $\mathcal G$
$$
 K_z(u,v)=\frac{D(v)D(u+v-z)}{\sum_w D(w)D(u+w-z)} .
$$
Conditioned on $(X_1,X_3)$ this is the model law of $\pi X_2$. By §3 and the exchangeability of $X_1,X_2$ given $X_3$,
$$
 \mathbb E_x\|P_x-P_x K_z\|_1=o(1).
$$
The stationary law $Q_z$ is the model marginal of $j_1$ given $j_3=z$. In fact $Q_z(u)$ is proportional to $D(u)\sum_w D(w)D(u+w-z)$, and detailed balance follows from the symmetry of $D(u)D(v)D(u+v-z)$.

Let $B_R=\{u:\|Z(u)\|_\infty\le R\}$, for fixed $R\ge1$. If $z,u,v\in B_R$ then $K_z(u,v)\gg_{R,d}1/S_*$. The numerator is bounded below by a positive constant times $S_*^{-2\alpha}$ since the normalized third argument is at most $3R$ in each coordinate. The denominator is at most $O_d(S_*^{1-2\alpha})$ by summation. Thus, for $z,u\in B_R$, the row dominates $\epsilon_R$ times uniform probability on $B_R$, with $\epsilon_R>0$ independent of $N$. Here $|B_R|\asymp_{R,d}S_*$.

For $z\in B_R$ use the positive and negative parts of $P_x-Q_z$, both of mass $d_x=\mathrm{TV}(P_x,Q_z)$. After applying $K_z$ the common part has mass at least
$$
 \epsilon_R\big(d_x-P_x(B_R^c)-Q_z(B_R^c)\big)_+ .
$$
By stationarity and the triangle inequality this yields
$$
 d_x\le P_x(B_R^c)+Q_z(B_R^c)
              +\mathrm{TV}(P_x,P_xK_z)/\epsilon_R .
$$
The first averaged tail is small by the vertex law. For the second, the law of $z$ is $\ell^1$ close to the third marginal of $\mathcal Q$ by [the joint residue bound](prime-conditional-tv.md), so its average is bounded by the first marginal's model tail plus $o(1)$. That marginal is tight by the same comparison. The bad $z$ themselves have small probability. First take the upper limit in $N$ at fixed $R$, then $R\to\infty$, obtaining $\mathbb E_x d_x=o(1)$.

Finally combine the conditional first marginal with the two-slot kernel already proved and use the equation for the last residue. This proves (1) for one fixed slot, by the symmetries of the equation. For example under the continuous scaling the opposite-side conditional endpoint has mean $Z(z)/3$ and covariance $4 I_d/9$ by Gaussian conditioning. The exact model kernels in (1) also specify the discrete digits.

The statement concerns an averaged conditioning on actual endpoints. It does not bound the error uniformly at a tiny exceptional family of integer endpoints or force a prescribed forbidden value.
## 5. Conditional entropy and the information per tuple

The collaboration thread supplied the following entropy argument. Write $J_i=\pi X_i$, $h=X_1-X_3$. For the marginal law of $J_3$, the conditional law of $J_1$ given $X_3$, and that of $J_2$ given $(X_1,X_3)$, respectively, use a normalized grid Gaussian $Q_W$ of variance parameter $\sigma^2$ and centre $m_W$ in the scaled coordinates as follows:
$$
 \begin{array}{c|c|c|c}
 \text{residue}&W&m_W&\sigma^2\\ \hline
 J_3&\text{constant}&0&1/2\\
 J_1&X_3&Z(\pi X_3)/3&4/9\\
 J_2&(X_1,X_3)&-H(h)/2&1/3 .
 \end{array}
$$
In the last line the conditional law depends only on the integer $h$. For each of these laws $P_W$ we have
$$
 \mathbb E_W D_{\rm KL}(P_W\Vert Q_W)=o(1),\qquad
 H(J_i\mid W)=\log S_*+\tfrac d2\log(2\pi_{\rm circ} e\,\sigma^2)+o(1).
 \tag{2}
$$
In the entropy formula $e$ denotes Euler's number.

First, the mean $\ell^1$ error is $o(1)$. For the middle case, the stationary marginal of §4 is close to the stated normalized Gaussian kernel. For bounded $Z(z)$ and $Z(u)$, sum $D(v)D(u+v-z)$ over $v$ by Riemann sums and complete squares. Up to constants independent of $u$ the resulting weight is asymptotic to
$$
 \exp\big(-\alpha(|Z(u)|^2+|Z(u)-Z(z)|^2/2)\big)
$$
uniformly on compact boxes. This has centre $Z(z)/3$ and limiting variance $4/9$. The tails are uniformly small for bounded $Z(z)$ by the factor $D(u)$, the denominator bounds of §4 and a unit-box lower bound for normalization. Tightness permits ignoring the remaining $z$. The other cases follow directly from the vertex and shift estimates.

Next, $\mathbb E_W S_*\sum_j P_W(j)^2=O_d(1)$ in all three cases. This follows from §2 for the marginal and shift laws. In the middle case use exchangeability of $X_1,X_2$ given $X_3$, then Jensen on conditioning further on $X_1$ to reduce to the last case. The $Q_W$ have $S_*\max Q_W=O_d(1)$ and uniformly Gaussian tails around $m_W$. Indeed the centres are in the middle half of the box and each side length tends to infinity. In particular all their normalizing grid sums converge uniformly to the corresponding Gaussian integrals. The actual scaled coordinates have bounded fourth moments by [the cyclic tail induction](common-vertex-rate.md), which here uses only convergence to $g$ and the four-linear inequality. The shift lift is bounded in absolute value coordinatewise by the sum of the two absolute endpoint lifts. Thus the same fourth moment bound applies to deviations from $m_W$ under $P_W$ in mean over $W$.

To compare entropies, replace $z\log z$ by $z\max(-A,\min(A,\log z))$ with value zero at zero. This function is Lipschitz for each $A>1$. Applied to $S_*P_W$ and $S_*Q_W$ with the sum divided by $S_*$, the mean difference is $o_A(1)$ for fixed $A$ as $N\to\infty$. The lower truncation only increases the input for $P_W$. The upper truncation costs at most $A e^{-A}\mathbb E_W S_*\sum P_W^2$ by $\log z\le A e^{-A}z$ for $z\ge e^A$. For $Q_W$ the lower-tail truncation error tends to zero uniformly as $A\to\infty$ by Gaussian tails. Hence
$$
 \limsup_N\mathbb E_W\sum_j P_W(j)\log(S_*P_W(j))
 \le -\tfrac d2\log(2\pi_{\rm circ} e\,\sigma^2).
$$
The mean cross term with $\log(S_*Q_W)$ in place of $\log(S_*P_W)$ converges to the right side, by the grid normalization and convergence of the second moments about $m_W$ from the fourth moment and mean $\ell^1$ bounds. Nonnegative divergence proves (2). Reducing to first digits gives vanishing conditional divergence from uniform as well, by data processing and the uniform relative Riemann estimate on each first-digit subgrid.

In particular the mutual informations in nats satisfy
$$
 I(J_1;X_3)=\tfrac d2\log(9/8)+o(1),\qquad
 I(J_2;X_1,X_3)=I(J_2;h)=\tfrac d2\log(3/2)+o(1).
$$
Their sum is $d c_*+o(1)$. This is an additive information cost in fixed dimension. The estimates here do not justify adding it over a growing number of tuples conditioned on all previous data.
