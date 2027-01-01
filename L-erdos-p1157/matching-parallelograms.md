# Private characters force common parallelograms on arbitrary matchings

[PROOF, provisional hand proof] Only $Y$ needs group coordinates. The matchings can be arbitrary partial permutations. The bound complements the [affine transport argument](adaptive-characters.md) in a regime where the pair energy stays small. In particular it uses neither the incidence cuts on all three parts for every step nor a structural inverse theorem.

## 1. Data

Use $P_z:X_z\to Y_z$ as in [compact diagonal](compact-diagonal.md). Write $f=2F-1$, with $F,G,H$ the $XY,XZ,YZ$ shadows. Denote by $\alpha,\alpha_H$ the normalized cut norms of $f,H-1/2$ against products of complex tests bounded by one. Put
$$
     b=\alpha_H+\mathbb E_{z,x,u}G(x,z)G(u,z)
                    |f(x,P_z u)+f(u,P_z x)| .
$$
Use any abelian group of order $n$ on $Y$. Put $U_{zo}=X_z\cap X_o$ and $L_{zo}(u)=(P_z u,P_o u)$. Define
$$
  T_{zo}=n^{-2}\#\{u_1,u_2,u_3,u_4\in U_{zo}:
     L_{zo}(u_1)+L_{zo}(u_2)=L_{zo}(u_3)+L_{zo}(u_4)\}.
$$
Thus $T_{zo}\le n$ by injectivity. This statistic is a count on the domain shared by two actual matchings. The Fourier tests below have independent freedom to choose a character for each row.

Take any $|v(y)|\le1$, characters $\chi_x$, and phases $a_x$ such that
$$
    D_x(y)=a_x v(y)\overline{\chi_x(y)},\qquad
    c_x=\mathbb E_y f(x,y)D_x(y)\ge0 .
$$
In particular the maximizing characters for this $v$ are allowed. For every set $J$ of actual incidences $(z,x)$ with $x\in X_z$ put
$$
  m_J=\mathbb E_{z,x}1_J(z,x)c_x,\qquad
  \mu_J=\max_\chi n^{-1}|\{x:\chi_x=\chi,\ \exists z\ (z,x)\in J\}|.
$$

## 2. A localized comparison

Let $y=P_z x$. On $J$ set
$$
              W_{z,y}(u)=G(u,z)D_x(P_z u)
$$
and set it zero elsewhere, with $x=P_z^{-1}y$. Then
$$
   \left|\mathbb E_{y,u} f(u,y)\mathbb E_z W_{z,y}(u)+m_J/2\right|
                                  \le b .                         \tag{1}
$$
Indeed use the flip and change $P_z u$ to an active column. At fixed $x$, the replacement of $H(\cdot,z)$ by $1/2$ tests the cut against $f(x,\cdot)D_x$ and $1_J(\cdot,x)$. This allows arbitrary thinning of the first endpoint **after** the character choices.

For $\chi,\psi\in\widehat Y$ define
$$
 B_{zo}(\chi,\psi)=\mathbb E_{u}1_{U_{zo}}(u)\,
 v(P_z u)\overline{v(P_o u)}
 \overline{\chi(P_z u)}\,\psi(P_o u).
$$
By orthogonality the sum of squared moduli along each row or each column of $B_{zo}$ is at most one. Also
$$
                   \sum_{\chi,\psi}|B_{zo}(\chi,\psi)|^4\le T_{zo}. \tag{2}
$$
Expanding the fourth power gives the two simultaneous equations of §1, with weights bounded by one and the factor $n^2/n^4$.

For fixed $z,o$ let $p_{zo}(\chi,\psi)$ be the fraction of $y$ with both records $(z,P_z^{-1}y),(o,P_o^{-1}y)$ in $J$ and these respective characters. The sum is at most one and every entry is at most $\mu_J$. Cauchy in (1), expansion at fixed $y$ and then Hölder give
$$
 \boxed{\quad
 (m_J/2-b)_+^2\le
 \mathbb E_{z,o}\sum_{\chi,\psi}p_{zo}(\chi,\psi)|B_{zo}(\chi,\psi)|
 \le\mathbb E_{z,o}\min\big(1,(\mu_J T_{zo})^{1/4}\big).
 \quad}                                                          \tag{3}
$$
More precisely one can use $(\sum p_{zo})^{3/4}(\mu_J T_{zo})^{1/4}$ inside the minimum. The comparison uses the common output $y$ for the frequency pair and the common input $u$ for the Fourier test. Interchanging these two roles without changing the map would lose (1).

## 3. A finite moving-mask bound

Put $\rho=\mathbb E_x c_x$, $T=\mathbb E_{z,o}T_{zo}$ and $\alpha_G=\|G-1/2\|_{\rm cut}$. For $\lambda>0$ discard the rows with $c_x<\lambda$ and take $J$ all incidences on the others. Then $m_J\ge(\rho-\lambda)/2-\alpha_G$. For a fixed character the sum of the $c_x$ on its rows divided by $n$ is at most $\alpha$, by one cut test. Thus $\mu_J\le\alpha/\lambda$. Equation (3) yields
$$
     \rho\le\lambda+2\alpha_G+4b+
            4\left(\mathbb E_{z,o}\min(1,(\alpha T_{zo}/\lambda)^{1/4})\right)^{1/2}.
                                                                    \tag{4}
$$
In particular $\rho\le 2\alpha_G+4b+5(\alpha T)^{1/9}$ by taking $\lambda=(\alpha T)^{1/9}$ or a limit at zero. The same bound on $\rho$ applies to the **square** of the supremum in [adaptive characters (13)](adaptive-characters.md) by Cauchy and Fourier expansion there.

Consequently, in the half-density regime with $o(n^3)$ witnesses, arbitrary matchings give asymptotically unbiased occupancy on all the additive moving masks whenever $\alpha T_{zo}\to0$ in probability. No bound on a sparse exceptional set of pivot pairs is needed. Conversely a fixed discrepancy requires $T_{zo}\gg1/\alpha$ on a positive proportion of pairs. For a test with uniformly bounded frequency multiplicities, (3) requires $T_{zo}\gg n$ on a positive proportion if $m_J$ stays positive. The affine case can have this maximal order and is handled separately by the diagonal argument.

## 4. A bounded list of reference matchings

The comparison gives a more local structural requirement even with no hypothesis on $T$. Fix $0<\delta,\epsilon\le1$. Let $J_0$ consist of all actual incidences on rows with $c_x\ge\delta$, or any subset of these. Suppose $b\le\delta\epsilon/4$. Set
$$
            t=\delta^2\epsilon^2/32 .
$$
There is a list of at most $\lceil1/t\rceil$ pivots $o$ with the following property outside at most $\epsilon n^2$ records of $J_0$. For $(z,x)$ and $y=P_z x$, some reference pivot in the list satisfies
$$
   x'=P_o^{-1}y\ \text{ exists},\qquad
   (o,x')\in J_0,\qquad |B_{zo}(\chi_x,\chi_{x'})|\ge t .         \tag{5}
$$
For each $z,o$ the allowed frequency pairs have at most $1/t^2$ partners in either direction. They number at most $T_{zo}/t^4$ in total.

Indeed, as long as the remaining set $J$ has mass at least $\epsilon$, the first bound of (3) gives a weighted mean at least $2t$. The portion below $t$ contributes at most $t$. Thus for some $o$ at least $tn^2$ of the remaining records have a partner in $J$ satisfying (5). Remove them and repeat. The two list bounds come from the second and fourth moments. In particular the bounded reference list uses actual occupied incidences on the same good rows. This is stronger than fitting unrelated frequency tables at each separate pair of pivots. It need not give a single affine chart on the original matchings.

## 5. Scope

This provides an unconditional alternative for a **specified** abelian coordinate system on $Y$. It does not assert that every high-energy pair of matchings is close to an affine pair, or that a choice of coordinates simultaneously controls the masks needed for all six crosses. The vanishing assumptions in the application follow from [half cap](half-cap.md), but the energy hypothesis in §3 has not been deduced from scarcity.
