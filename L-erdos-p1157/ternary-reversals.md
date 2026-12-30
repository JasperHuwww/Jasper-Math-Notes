# A finite sign test for simultaneous loss of odd words

[PROOF, provisional hand proof] Use [stationary reversals §§1–2](stationary-reversals.md). This extends the sign question of [odd extension](odd-extension.md) to arbitrary densities, with unspecified positions allowed. It characterizes simultaneous loss at all fixed odd lengths. It does not derive this loss from one fixed length.

## 1. Test and quantitative bounds

For $S_p(v)\in\{-1,0,1\}$, $p\in X$, $v=(a,b)\in X\times Y$, define
$$
 A(S)=\mathbb E_{p,v} f_p(v)1_{\{S_p(v)\ne1\}},\qquad
 C(S)=\mathbb E_{p,v}\sum_w\Gamma(v,w)1_{\{S_p(v)+S_p(w)\ne0\}} .
$$
Here $f_p(a,b)=F(p,b)G(a,P_b p)$, so an activation is the existence of a move to row $p$. All ordinary expectations are uniform. The two error counts are in units $n^3,n^4$ respectively. Put $\Delta=\min_S(A(S)+C(S))$. Then
$$
 K_j\longrightarrow0\quad\text{for every fixed odd }j\ge3
           \qquad\Longleftrightarrow\qquad \Delta\longrightarrow0.       \tag{1}
$$
In one direction, for every odd $l\ge1$,
$$
                   K_{l+2}\le2 A(S)+l C(S).                          \tag{2}
$$
Follow the $\Gamma$ path in [odd spectrum §2](odd-spectrum.md). If both endpoints activate, a valid extension requires both endpoint signs to be $+1$, impossible after an odd number of sign changes. Count errors at the endpoints and interior edges using the row and column sums at most one.

In the other direction, for any integer $m\ge1$ and $0<\eta<1/2$ let
$$
        q_m=\max_{1\le l\le m,\ l\ {\rm odd}}
                \mathbb E_p\langle f_p,P^l f_p\rangle_\pi .
$$
There is a ternary assignment with
$$
              A(S)^4\le 4\eta A(S)^2+q_m
              \quad\text{if }A(S)^2\ge 2\eta,\qquad
              C(S)\le \frac{2}{\eta\sqrt{2m+1}} .                    \tag{3}
$$
In particular, given $0<d\le1$ and $\Delta\ge d$, take
$$
     \eta=d^2/64,\quad m=\left\lceil(4/(d\eta))^2\right\rceil,\quad
     t=d^4/(64(m+1)).
$$
Then some odd $l\le m$ has
$$
                   K_{l+2}\ge (d^4/64)t^{m-1}.                      \tag{4}
$$
Indeed $C(S)\le d/2$, so $A(S)\ge d/2$ and $q_m\ge3d^4/64$. Use stationary reversals (3) at a maximizer. This proves (1). By [odd spectrum (7)](odd-spectrum.md), (4) also gives uniformly positive simultaneous-definition probabilities at each fixed odd length $j\ge m+2$. With one subcubic box direction the distinct integer relation supports then have order $n^{j+1}$ at each such length.

## 2. Proof of (3)

Put $A_\pm=(I\pm P)/2$, $Z_p=A_-^m f_p$. Then $Z$ is bounded by one in absolute value. Let $E_m=(A_+^m+A_-^m)/2$ and $O_m=(A_+^m-A_-^m)/2$. They are nonnegative combinations of even and odd powers respectively, each of total coefficient $1/2$.

Let $T_p=f_p1_{\{Z_p\le2\eta\}}$ and $a=\mathbb E_p\int T_p\,d\pi$. Since $0\le T_p\le f_p$, we have
$$
 2\eta a\ge\mathbb E_p\langle T_p,Z_p\rangle_\pi
 \ge\mathbb E_p\big(\langle T_p,E_m T_p\rangle_\pi
                      -\langle f_p,O_m f_p\rangle_\pi\big)
 \ge(a^2-q_m)/2.
$$
For each even power use stationarity and Cauchy as in stationary reversals (5). By Cauchy again,
$$
             (\mathbb E_{p,v}T_p(v))^2\le
                a\,\mathbb E_{p,v}\frac{f_p(v)}{D(v)}\le a,
$$
with zero at isolates, since $\mathbb E_p f_p=D$. This is where the grid activation formula permits a uniform conclusion even at small degrees.

The spectral theorem gives
$$
 \mathbb E_{p,v}\sum_w\Gamma(v,w)(Z_p(v)+Z_p(w))^2
  = 2\mathbb E_p\langle Z_p,(I+P)Z_p\rangle_\pi
  \le \frac4{2m+1}
$$
by $x^{2m}(1-x)\le1/(2m+1)$ on $[0,1]$. Round to $\operatorname{sgn}(Z)1_{\{|Z|>s\}}$ for a uniform $s\in[\eta,2\eta]$. On an edge the probability of a violation is at most $|Z_p(v)+Z_p(w)|/\eta$, by comparing $Z_p(v)$ with $-Z_p(w)$ on the real line. Cauchy gives the asserted $C$ bound for some threshold. For every threshold $A^2\le a$. If $A^2\ge2\eta$, use monotonicity of $x^2-4\eta x$ above $2\eta$ to finish.

## 3. Least support

Under the left side of (1), after extraction there is an extension of asymptotically least support. More precisely, one can arrange that for any other extensions on any further subsequence, the new signs agree with the chosen signs on their original nonzero positions except on $o(n^3)$ triples.

To see this, arrange convergence for every fixed $k$ of the minimum uniform nonzero fraction subject to $A+C\le1/k$. These feasible sets are eventually nonempty. The limit fractions increase to a number $s_*$. Choose minimizers with $k$ increasing slowly to get nonzero mass tending to $s_*$. Any other extensions of error $o(1)$ have limiting inferior mass at least $s_*$ on every further subsequence. Intersect the two assignments by keeping a nonzero sign only where they agree. This operation commutes with negation and preserves common positive activations, so the two errors are at most the sums of the input errors. The intersection therefore loses $o(1)$ of the chosen support. No claim is made about arbitrary completions to binary signs on the zero set.

[DATA] [Finite checks](code/check_codex_stationary_reversals.py) test (2), the lower and upper moments in §2 and the integrated rounding errors. They include 19,749 ordered edge tests with 3,429 positive rounding costs. They do not address the asymptotic extraction.
