# Varying the energy exponent while fixing successive prime digits

Local proof draft, 2026-12-27. The improvement over [the integrated bound](sharp-slicing-constant.md) is to remember both digits whenever a diffuse prime is used, even as the optimization parameter decreases. The preceding method only remembered one. The local input is unchanged.

> The later [common vertex estimate, (6)](common-vertex-rate.md) is stronger and does not require the two-branch construction here.

## 1. Statement

Let $A\subseteq [1,N]$ be nonempty and suppose $A$ occupies at most $p^2/2$ residues modulo every odd prime square. This follows from squarefree sums, including doubles. Write
$$
 M=|A|,\quad L=\log(2N),\quad\ell=\log L,\quad V=\log\log\ell,\quad
 c_*=\log(3\sqrt3/4),\quad K=\tfrac12\log(\pi e)-\log4.
$$
Define
$$
 m=\frac8{11},\qquad a=\frac{c_*}{2},\qquad
 \gamma=\frac{2}{2-m}=\frac{11}{7},\qquad
 \beta_L=\frac{c_*}{2\ell-V/2+K}.
$$
Along every sequence with $\log M/L\to m$, the normalized additive energy $\rho=E(A)/M^3$ satisfies
$$
 \log\rho\le -\beta_L\log M
    -\big(ma(1+\log\gamma)+o(1)\big)L/\ell^2. \tag{1}
$$
Consequently, without a lower size hypothesis,
$$
 \boxed{\quad
 \frac{\log M}{\log N}\le m-\frac{4c_*}{121\ell}
    -\frac{c_*V}{121\ell^2}-\frac{C_{\rm ad}+o(1)}{\ell^2},\qquad
 C_{\rm ad}=\frac{2c_*}{121}
       \left(2(1+\log\gamma)-K-\frac{c_*}{11}\right)
       =0.01381252140\ldots .
 \quad} \tag{2}
$$
In particular the reverse hypothesis in [§7 of the integrated note](sharp-slicing-constant.md) is excluded. Its deduction from that hypothesis remains valid. No fixed improvement in the leading exponent follows here.

## 2. Two choices at a prime

For a nonempty subset $S\subseteq A$ use
$$
 F_S(\beta)=\max_{\mu\text{ probability on }S}
       \log\mathcal E_{\mathbb Z}(\mu^{(3-\beta)/4}),
 \quad \beta(b)=\beta_L+b/\ell^2,\quad
 G_S(b)=\frac{\ell^2}{L}F_S(\beta(b)).
$$
Throughout the proof $b$ stays in a fixed bounded interval independent of $N$. The range may depend on an auxiliary fixed $\epsilon>0$. By [the entropy derivative argument](sharp-slicing-constant.md), or by changing the norm of the optimizing function, for $b'\le b$,
$$
 G_S(b)\le G_S(b')+\frac{\log |S|}{L}(b-b'). \tag{3}
$$
In the norm proof use a function of unit $\ell^{4/(3-\beta(b))}$ norm. Its $\ell^{4/(3-\beta(b'))}$ norm to the fourth power is at most $|S|^{(b-b')/\ell^2}$.

Put $w(t)=-a\log t$. For primes $p$ with $p/L$ in a fixed compact subinterval of $(0,\infty)$ the [single-prime result, (1)](sharp-slicing-constant.md) gives uniformly
$$
 \beta_{\rm loc}(p)=\beta_L+\frac{w(p/L)+o(1)}{\ell^2}. \tag{4}
$$
Here and below use the half-support version with the small fixed first-residue cap $\delta_0$. Write $h=\log p/L$. There exist $d\in\{1,2\}$ and a nonempty fibre $S'\subseteq S$ modulo $p^d$ such that
$$
 G_S(b)\le G_{S'}(b)+
   \begin{cases}
     0 & d=1,\\
     2h\big((b-w(p/L))_++o(1)\big) & d=2 .
   \end{cases} \tag{5}
$$
All errors are uniform in $S$. To prove it, take an optimizer $\mu$. If its positive support is in a single residue modulo $p$, take that fibre and $d=1$. Otherwise the [prime quotient dichotomy](optimizer-small-primes.md) gives the cap $\delta_0$ for large $N$. Let $\sigma$ be its projection modulo $p^2$ and $\alpha=(3-\beta(b))/4$. For each compatible residue tuple, Fourier Hölder bounds the mixed energy of the restricted functions by the geometric mean of their four individual energies. Each individual energy for a fibre $S_j$ is at most $e^{F_{S_j}(\beta(b))}\sigma(j)^{4\alpha}$ by normalization. Thus
$$
 e^{F_S(\beta(b))}
 \le \max_{j:S_j\ne\varnothing}e^{F_{S_j}(\beta(b))}
       \mathcal E_{\mathbb Z/p^2}(\sigma^\alpha).
$$
Choose a maximizing fibre for $S'$. If $\beta(b)\le\beta_{\rm loc}(p)$ the last factor is at most one by monotonicity and continuity of the local maximum. Otherwise interpolate at $\beta_{\rm loc}(p)$ and exponent zero on the positive support. There are at most $p^6$ compatible tuples, giving
$$
 \log\mathcal E_{\mathbb Z/p^2}(\sigma^\alpha)
 \le 6\log p\ \frac{\beta(b)-\beta_{\rm loc}(p)}
                           {3-\beta_{\rm loc}(p)} .
$$
This proves (5). In particular there is no need to identify the optimizing fibre at different parameters.

## 3. Length of the remaining progression

Fix $0<\epsilon<1/10$ and process the primes in $(\epsilon L,2L]$ in increasing order. Initially $S=A$, $R=1$, $t=\epsilon$. At each step apply (5) with a parameter specified below, replace $S$ by $S'$, and update
$$
 t'=t+h,\qquad R'=R-dh.
$$
The current $S$ is in one residue modulo the product of the processed $p^d$. This product is $\exp((1-R)L)$. Stop as soon as $R\le0$, at which time $S$ is a singleton. The prime number theorem ensures enough primes since even choosing $d=1$ throughout reduces $R$ by $2-\epsilon+o(1)$. At each step, uniformly, $t=p/L+o(1)$ by the same theorem applied to the cumulative sum of $\log p$. All step sizes are $O(\ell/L)$, their sum is bounded, and the final negative overshoot, if any, is $O(\ell/L)$.

We shall use the uniform entropy capacity
$$
 \frac{\log|S|}{L}\le m R_++O(\ell/L). \tag{6}
$$
For $R>0$ the interval of indices after reindexing has length at most $H=\lceil N e^{-(1-R)L}\rceil$. If its [three-prime band](upper-eight-eleven.md) is above $2L$, all band primes are coprime to the step. The half-occupancy condition is preserved, giving $\log|S|\le m\log H+O(\ell)$. Otherwise $H\ll L^{12}$ and the trivial bound suffices. For $R\le0$ the assertion is immediate. The estimate applies to every branch of the choices in (5).

## 4. A parameter and a potential for both step sizes

For $z=t+R/\gamma$ define
$$
 B(t,R)=\gamma w(t)-(\gamma-1)w(z),\qquad
 U(t,R)=m\gamma\int_t^z w(x)\,dx .
$$
Use $b=B(t,R)$ at each step. These functions and their first two derivatives are bounded in terms of $\epsilon$ on the relevant region, including the small final overshoot. For $R\ge0$, $b\ge w(t)$. Along either step $b'=B(t+h,R-dh)\le b$. Indeed the derivative along $(1,-d)$ is
$$
 -a\gamma/t+a(\gamma-1)(1-d/\gamma)/z .
$$
For $d=2$ both terms are negative, and for $d=1$ the first dominates for $z\ge t$. The small overshoot causes no issue since $z/t\ge 1-O_\epsilon(\ell/L)$ along the final step.

The identity that makes both choices in (5) have the same total cost is
$$
 -U_t+dU_R+2(d-1)(b-w(t))=d m b,\qquad d=1,2. \tag{7}
$$
In fact $U_t=m\gamma(w(z)-w(t))$ and $U_R=mw(z)$. For $d=1$ this gives $m b$ directly. Passing to $d=2$ adds $mw(z)+2(b-w(t))=mb$ since $(2-m)\gamma=2$.

Put $\mathcal D(S,t,R)=G_S(b)-mRb+U(t,R)$. Apply (5), using $w(p/L)=w(t)+o(1)$ and $b\ge w(t)$, then apply (3) and (6) on $S'$. We get
$$
 \begin{aligned}
 \mathcal D(S,t,R)-\mathcal D(S',t',R')
 &\le h\left(2(d-1)(b-w(t))-d m b\right)
       +U(t,R)-U(t',R')\\
 &\hspace{8mm}+o(h)+O_\epsilon((\ell/L)(b-b')) .
 \end{aligned}
$$
Replacing $R'_+$ by $R'$ here costs only the indicated error, since the overshoot is $O(\ell/L)$. Taylor expansion and (7) cancel all first-order terms, leaving $O_\epsilon(h^2)$ in addition to the errors. Their sum is $o(1)$ for fixed $\epsilon$. The terminal value is $O_\epsilon(\ell/L)$ by the singleton condition and $U(t,0)=0$. Thus
$$
 G_A(B(\epsilon,1))
 \le m B(\epsilon,1)-m\gamma\int_\epsilon^{\epsilon+1/\gamma}w(x)\,dx+o(1).
 \tag{8}
$$

## 5. Returning to the original set

For any fixed $\epsilon$ the uniform test gives
$$
 G_A(b)\ge
 \frac{\ell^2}{L}\left(\log\rho+\beta_L\log M\right)+b\frac{\log M}{L}.
$$
Use $b=B(\epsilon,1)$, fixed in $N$, and $\log M/L\to m$. First take the upper limit in (8) and then let $\epsilon$ decrease to zero. Since $m\gamma\int_0^{1/\gamma}(-a\log x)\,dx=ma(1+\log\gamma)$, this proves (1).

To prove (2), any counterexample sequence has $\log M/L\to m$ by the original three-prime bound. The [energy alternative, (2)](three-prime-energy.md) for ordinary energy gives $\log\rho\ge11\log M-8\log N-O(\ell)$ in this range. Therefore
$$
 (11+\beta_L)\frac{\log M}{\log N}
 \le 8-\frac{ma(1+\log\gamma)}{\ell^2}+o(\ell^{-2}).
$$
The same expansion as in [the integrated proof, §6](sharp-slicing-constant.md) gives (2). The extra coefficient relative to the integrated estimate is $4c_*\log(11/7)/121=0.00390909714\ldots$.
