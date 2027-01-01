# Iterated restriction at the thin threshold

[PROOF, provisional hand proof] Keep the notation of [thin caps](thin-caps.md). The bound here is stronger than its single restriction. Along **any** sequence with $\xi\to0$, set
$$
       L=\xi^2 n/a,\qquad t=\log(1/\xi),\qquad b=\log t.
$$
All logs are natural. We obtain
$$
 \boxed{\qquad
       \liminf \frac{(\log L)\log\log b}{b\log b}\ \ge\ 1 .
       \qquad}                                                     \tag{1}
$$
In particular $L/(\log(1/\xi))^A\to\infty$ for every fixed $A>0$. At $d\ge 2/3-O(1/a)$ and $Q_Y^\circ+Q_Z^\circ=O(an)$ this requires
$$
                \frac{n}{a^3(\log a)^A}\longrightarrow\infty
                                  \qquad(a\to\infty).               \tag{2}
$$
The argument repeatedly localizes a walk using a Gram matrix of **different residual label vectors at each stage**. The first step uses the two-label variance at scale $\xi$. Subsequent steps use the entropy revealed by the two actual crossing tests on the current induced graph.

## 1. A finite restriction lemma

Let $A$ be a symmetric nonnegative matrix with row sums at most one on a finite set $D$ of size $s$. Suppose $(A^4)_{vv}\le\Lambda$ throughout, and set $T=\Lambda s$. For vectors $f_v$ of norm at most one in a real Hilbert space, assume
$$
 \sup_{\|x\|\le1}\mathbb E_v|\langle f_v,x\rangle|^2\le 1/r,\qquad
              \mathbb E_v\|(Af)_v\|^2\ge e^{-2d_0},                \tag{3}
$$
where $r\ge1$ and $d_0\ge1$. Write $\log_+ T=\max(0,\log T)$. For any even $l\ge4$ there is a nonempty $D'\subset D$ with induced mean row sum $\delta'>0$ satisfying
$$
 \frac{|D'|}{s}\le\frac{\exp(C l d_0)}{r},\qquad
        \log(2/\delta')\le C\big(d_0+\log_+ T/l\big).               \tag{4}
$$
The constant $C$ is absolute.

Indeed put $g_z(v)=\langle f_v,f_z\rangle$. Jensen with the spectral weights of $f$ padded by zeros to mass one gives
$$
              \mathbb E_z(A^l g_z)(z)\ge e^{-l d_0}.
$$
Choose $z$ realizing at least this mean, and keep $D_0=\{v:\max_{0\le i\le l}|(A^i g_z)(v)|\ge e^{-l d_0}/2\}$. This contains $z$. Its size is at most $4(l+1)e^{2l d_0}s/r$ by contraction and (3). For $R=A_{D_0}$ the first-exit computation of [thin caps §3](thin-caps.md) gives
$$
 \tfrac12 e^{-l d_0}\le (R^l(g_z|_{D_0}))(z)
 \le \sqrt{\Lambda}\,\|R\|_{\rm op}^{l-2}\sqrt s .
$$
Here we only used that a first exit has remaining signed value bounded in absolute value by the defining cutoff, and that restricted fourth returns do not increase. The level set calculation of [thin caps §4](thin-caps.md) gives a subset $D'\subset D_0$ with $\delta'\ge\|R\|_{\rm op}^2/2$. This proves (4).

## 2. First and subsequent inputs

Trim the original vertices exactly as in [thin caps §3](thin-caps.md). Work throughout with the induced matrices divided by the **original** $a$. On every remaining subset $D$ we have
$$
    \Lambda=C_1\xi/a,\qquad T(D)=\Lambda |D|,\qquad
                 1/a+q(D)+u(D)\le (C_1+1)\xi.                     \tag{5}
$$
This follows by monotonicity of the fourth return and by counting only original defects. We never reclassify a label as missing when a vertex is deleted.

For the first application we may use the original $2n$ vertices with zero rows and columns at deleted vertices. Use $f_v=M_v-1/3$ and the label Hilbert space with uniform measure. Its norm is at most one. For each fixed $z$ we have
$$
            \mathbb E_v|\langle f_v,f_z\rangle|^2\ll\xi
$$
by [thin caps (2)](thin-caps.md). This special case of the first estimate in (3) suffices in the proof, with $r=1/(C_2\xi)$. The second holds with $d_0$ an absolute constant since the one-step inner product has magnitude at least $1/25$. Any deleted vertices included in the output may be dropped since they are isolated. We conclude that for every even $l\ge4$ there is a surviving set $D_1$ with
$$
 \log T(D_1)\le\log L+O(l),\qquad
 \log(2/\delta_1)\ll 1+\log_+ L/l .                               \tag{6}
$$
For the second bound use the sharper $\sqrt{|D_0|}$ instead of $\sqrt s$ in §1, so that $\log_+ T$ can be replaced by $\log_+(T/r)+O(l d_0)$. Here $T/r=O(L)$. We use $\delta_j$ for induced mean row sums. A [two-budget version](thin-one-pivot.md) retains the cheaper orientation in the first step.

For subsequent applications on $D$, write $d_D=\log(2/\delta_D)$ and suppose $d_D\le b/2$. Put $t'=\log(1/((C_1+1)\xi))=t-O(1)$ and $k=\lfloor t'/(\log t')^2\rfloor$. Project in the label Hilbert space onto the top $k$ directions of the positive operator
$$
                x\longmapsto\mathbb E_{v\in D} M_v\langle M_v,x\rangle.
$$
If the space is smaller use the whole space. The trace is at most one. Call the projection $\Pi$ and take $f_v=(I-\Pi)M_v$. We have $\|f_v\|\le1$ and the first estimate in (3) with $r=k+1$. The second holds with $d_0=C_3 d_D$ by [thin neighbours (7)](thin-neighbours.md) and (5). Indeed the residual energy is at least $2^{-30}\delta_D^6$, which also rules out the whole-space projection. Thus for an absolute constant $C_4$ and each even $l\ge4$ we can pass to $D'\subset D$ with
$$
 \begin{split}
 \log T(D')&\le\log T(D)-b+O(\log b)+C_4 l d_D,\\
 d_{D'}&\le C_4(d_D+\log_+ T(D)/l).
 \end{split}                                                       \tag{7}
$$
The loss $O(\log b)$ comes from $\log(k+1)=b-2\log b+o(1)$. The uniformity of (5) permits choosing a new projection after every restriction.

## 3. Scheduling the lengths

Fix $0<\epsilon<1$ and suppose along a sequence
$$
               \log L\le(1-\epsilon)b p,\qquad
                   p=\frac{\log b}{\log\log b}.
$$
Choose $l$ in (6) even between $b$ and $b+2$. Then $\log T(D_1)\le(1-3\epsilon/4)bp$ for large $b$ and $d_{D_1}=O(p)$. Plan $J=\lfloor(1-\epsilon/4)p\rfloor$ further steps. Whenever $d_D\le b^{1-\epsilon/8}$ take the largest even integer $l\le\epsilon b/(16C_4 d_D)$. This is at least four for large $b$ and at least half the upper bound. While $\log T(D)\le bp$, (7) gives
$$
           \log T(D')\le\log T(D)-(1-\epsilon/8)b,\qquad
                   d_{D'}\le C_\epsilon p\,d_D.                    \tag{8}
$$
In particular all choices are valid by induction, since
$$
        \log\big(O(p)(C_\epsilon p)^J\big)
           \le (1-\epsilon/4+o(1))\log b<(1-\epsilon/8)\log b .
$$
Here $p\log p=(1+o(1))\log b$. At the end (8) gives $\log T(D_{J+1})\le -(\epsilon/4)bp$ for large $b$. But on every nonempty surviving set with positive induced mass,
$$
            T(D)\ge\operatorname{tr}A_D^4
                    \ge\|A_D\|_{\rm op}^4\ge\delta_D^4 .
$$
The final log is thus at least $-4b^{1-\epsilon/8}$, a contradiction. This proves (1).

## 4. Consequences and limits

For $n/a\to\infty$ and each fixed $A>0$ a useful consequence is
$$
       \frac{\xi}{\sqrt{a/n}\,(\log(n/a))^A}\longrightarrow\infty .    \tag{9}
$$
Indeed when $\xi\ge(a/n)^{1/4}$ the assertion is immediate. Otherwise $t\ge\log(n/a)/4$ and (1) suffices. For (2) we have $t=\log a+O(1)$ and $L=O(n/a^3)$. Consequently, even at $n/a^3\le(\log a)^B$ for a fixed $B>0$, $n/a\to\infty$, density $d\ge 2/3-O(1/a)$ forces
$$
                 Q=\omega\big(a^2 n\sqrt{a/n}\,(\log(n/a))^A\big)
$$
for every fixed $A>0$. To see that $1/a$ is negligible after choosing the exponent in (9) sufficiently large, split at $n=a^2$. Below that boundary $\sqrt{a/n}\ge a^{-1/2}$, and above it $\log(n/a)\ge\log a$. The same lower order holds for the number of unordered four-entry sets on **at most** seven vertices by bounded multiplicity.

The argument leaves a large gap to [the exponential realization](thin-tables.md). It uses the two-label equations near $2/3$ and gives no positive-density general BES result.
