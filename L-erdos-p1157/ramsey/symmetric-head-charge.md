# Using both outer projections on negative probes

[JOINT PROOF, provisional hand proof] We sharpen the low-multiplicity part of [joint head charge](joint-head-charge.md). The new test averages the two singly projected outer comparisons. It uses the disagreement of the projected entries on negative probes and the balance of their separate squared norms under each incident bit. No vanishing score assumption is imposed.

## 1. Quantitative result

Use $|E|/n^2\to1/2$, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either one sign. Continue with the notation of joint head charge §§1–3. For an integer $r\ge1$, an integer threshold $T\ge1$ and some $A=A_n\to\infty$ suppose
$$
 \liminf_n(B_f(r)+B_h(r))/2\ge w_0,\qquad
                   \limsup_n B_g(A r T)\le b_0<1 .
$$
For $0<u<w_0/2$, $0\le z\le1$ the following strict scalar test suffices:
$$
 \boxed{\quad
  \sqrt{u(1-b_0)}>
  \sqrt{b_0}\left[
    \sqrt{(1-z)^2+z^2(1-w_0)/u}
    +\sqrt{2(1-u)+\frac{z^2(1+\sqrt{b_0})^2}{4u}}\right].
           \quad}                                                \tag{1}
$$
Under (1), the unscored cost satisfies
$$
       \liminf_n M_0^{-1}\sum_\omega(m_{\rm orig}(\omega)-T)_+
                                  \ge w_0-u .                     \tag{2}
$$
Moreover the same survivor and posterior conclusions of [joint head charge §§5–6](joint-head-charge.md) hold with this $u$ in place of $u_0$. Here $M_0$ is the original triangle count. In particular at $w_0=1/2$ we have these examples:

| $b_0$ | $z$ | $u$ | lower bound for (2) | lower limit of surviving fraction at $m>T$ after quarter deletion |
| --- | --- | --- | --- | --- |
| $.040$ | $1/5$ | $.195$ | $.305$ | $.055$ |
| $.050$ | $1/4$ | $.235$ | $.265$ | $.015$ |
| $.054$ | $1/4$ | $.24995$ | $.25005$ | $.00005$ |

All survivor fractions use the original denominator and the remaining multiplicity. For the last row the strictness in (1) is small. The arithmetic script checks it using $\sqrt{.054}<.2324$.

## 2. A symmetric comparison at the working rank

Use a common separated adjacent rank $k$ with energy $w=(B_f(k)+B_h(k))/2$ and a selected list of survivors with $m\le T$. Work at a separated rank $l$ of $g$ with $l\ge kT$ or $l=n$. Let $B=B_g(l)$. Use matching probability at $b$ with $z'=P_b p$ and the occurrence denominator $M_0$. Write
$$
 \xi=g(p,c),\quad \eta=g(a,z'),\quad
 U=G_l(p,c),\quad D=G_l(a,z'),\quad
 W=\xi\eta,\qquad Y=(U\eta+D\xi)/2 .
$$
Here $G_l$ is the leading projection at entry scale. In this note $z$ in the scalar test is unrelated to the matched symbol $z'$. Write $V=(f_s+h_s)/2$ on the matching and $P$ for the half sum of their heads at rank $k$. We use limiting equalities on the selection, with all errors vanishing in absolute mean, or one-sided mean excess for inequalities. The basic relations are
$$
 \begin{split}
 \langle U^2\rangle=\langle D^2\rangle&=B,\qquad
 \langle UD\rangle=\langle Y\rangle=\langle W\rangle=q,\qquad
 \langle Y^2\rangle\le B,\\
 \langle WY\rangle&=B,\quad \langle V W Y\rangle=0,\quad
              \langle P Y\rangle=\langle P W\rangle=:s_1 .
 \end{split}                                                       \tag{3}
$$
The first line uses [pivot transfer §1](pivot-transfer.md) as in [tip incidence (16)](tip-incidence.md). More explicitly, on the selected columns $s$ at $a,b$ the residual with repeated column $c$ has probability operator norm at most $\sqrt T\lambda_{l+1}(g)$. At $b,c$ the dual residual with repeated row $a$ has the same bound. The other vector in each singly or doubly projected comparison has normalized norm at most one. Signed occurrence weights enter on the columns, giving the comparisons in absolute mean. The $P$ tests in the second line have rank at most $2k$ and bounded normalized squared norm even after multiplication by the fixed row sign at $a,b$ or the fixed column sign at $b,c$. The same rank test gives the last identity. We do **not** need to pair $P$ with $UD$.

For the other two comparisons note $WY=(U\xi+D\eta)/2$. Each term pairs with the constant to give $B$, and with $f_s$ or $h_s$ to give zero by [one mask §2](one-mask.md). For $D\eta$ at fixed $b,a$ both incident tests are pulled to the symbol part by $P_b$ as necessary. This uses separate incident-bit tests, not the product of the bits. Also $\langle V^2\rangle=\alpha$, $\langle P^2\rangle=\langle PV\rangle=\theta$, and both $P,V$ have zero mean by joint head charge §2.

## 3. The negative part and the scalar test

Put $D_-=\{W=-1\}$, and write $\int_-$ for a restriction of the matching probability integral without renormalization. From (3),
$$
       \int_-Y=(q-B)/2,\qquad
       \int_-Y^2\le\langle(U-D)^2\rangle/4=(B-q)/2 .               \tag{4}
$$
The square bound uses $\xi=-\eta$ on this set. Moreover $V$ is either $-1$ or $0$ on $D_-$ up to negligible exceptions: $11$ forces $W=1$ by the two baseline tests. Cauchy controls these exceptions against $Y$. By (3), with $\ell=\langle VY\rangle$,
$$
  \ell=2\int_-VY
       \le -\int_-Y+\int_-|Y|
       \le\frac{B-q+\sqrt{(1-q)(B-q)}}2
       \le\frac{1+\sqrt B}{2}\sqrt{B-q}.                          \tag{5}
$$
This captures the loss near $q=B$ where the two heads nearly coincide.

For any $z\in[0,1]$ use the centered test $P-zV$ against $Y$. Its squared norm is $(1-z)^2\theta+z^2(\alpha-\theta)$, with $\alpha-\theta\le1-w$ from (1) of joint head charge. Hence
$$
 s_1\le \sqrt{\big((1-z)^2\theta+z^2(1-w)\big)(B-q^2)}
                          +z\frac{1+\sqrt B}{2}\sqrt{B-q}.         \tag{6}
$$
In the other direction the baseline calculation of [joint head charge §3](joint-head-charge.md) gives
$$
          s_1\ge \theta(1-q)-\sqrt{2q(1-q)\theta(1-\theta)} .
$$
For $\theta>0$ divide by $\sqrt\theta$. Combine the two errors carrying $q(1-q)$ and $B-q$ by Cauchy, using their sum $B-q^2$. Finally $(B-q^2)/(1-q)^2\le B/(1-B)$ because the cleared slack is $(B-q)^2$. We obtain the reverse of (1) at $u=\theta$, $b_0=B$, $w_0=w$. The left side of (1) increases with $u$ and the right decreases. The test only gets stronger as $B$ decreases and $w$ increases. Thus the strict test excludes any limiting tuple with $\theta\ge u$, $B\le b_0$, $w\ge w_0$. The calculation does not divide by zero in this use, since $u>0$ and $q\le B\le b_0<1$.

Choose $k$ between $r$ and $\lceil A^{1/3}r\rceil$ and $l$ between $kT$ and $\lceil A r T\rceil$ by dyadic separation. The latter upper rank is eventually less than $n$ by the assumption on $b_0$. If a positive mass of survivors had $m\le T$ and $\theta\ge u$, a limiting tuple as just excluded would follow by boundedness of the statistics and the integrated errors. The two orientations of a pair have $\theta$ values summing to $w$, so at most one is allowed. As in joint head charge §5, the other orientation has $\alpha\ge w_0-u-o(1)$ on that event in pair mean up to negligible exceptions. Count the original tilt first and then truncate each tip to $T$ survivors to get (2). For $d$ with $0<d<\min(1/2,w_0-u)$ the mass version on orders with $\alpha\ge d$ uses $\min\{1-d,w_0-u\}$ as in joint head charge §6.

For all three rows of §1, if also $T\ge c n/v_*^{1/3}$ at a fixed $c>0$, any strictly smaller positive fraction than in the last column has both $m>T$ and $Q>\eta$ after quarter deletion, with some fixed $\eta>0$. Apply [joint head charge §6](joint-head-charge.md) with $d=.25001$. Here $d<w_0-u<1-d$ in all three cases. Both branches of the posterior estimate satisfy $\Gamma(d)>1/3$ since $8d>(1+d)^3$ and $8>2/d$.


[DATA] [Checks](check_symmetric_head_charge.py), seed 566, verify all three strict scalar tests with rational upper bounds for the square roots of $b_0$ and two squarings. There are also 861 exact ratio checks and, over 114 boards, 5,704 numerical outer comparisons, 5,704 negative-part tests (3,944 negative probes, including 900 violations of the forced sign on $11$), and 22,816 centered tests. The finite comparisons include actual empirical means, residual terms and sign defects. They do not prove asymptotic error estimates or feasibility of the hypothesized spectral profiles.
