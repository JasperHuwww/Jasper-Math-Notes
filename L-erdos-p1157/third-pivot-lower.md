# A quantitative converse on the exponent-three vertical quotient

[PROOF, provisional hand proof.] The central Fourier triangle gives a direct lower estimate inverse to [finite crossed loss](ramsey/finite-crossed-loss.md) at modulus nine. It implies the endpoint equivalence of [three centres §4](ramsey/three-centres.md) there without an approximate subgroup argument. The analogue at other moduli uses an explicit truncation.

## 1. A triangle inequality for third roots

Let $H$ have exponent dividing three. For $g:H\to[0,1]$ use normalized measure. Put $x=\mathbb E g$,
$$
     F(g)=\sum_\xi|\widehat g(\xi)|^3,\qquad
     T(g)=\mathbb E_{s,t}g(s)g(t)g(-s-t).
$$
Then
$$
     3F(g)-2x\mathbb E g^2\ \le\ T(g)\ \le\ F(g)\ \le\ x\mathbb E g^2.
                                                                    \tag{1}
$$
In fact $T(g)=\sum_\xi\operatorname{Re}(\widehat g(\xi)^3)$ by orthogonality. When $x>0$ the ratio $z=\widehat g(\xi)/x$ belongs to the convex hull of the three cube roots of unity. Writing $r=|z|$, we have
$$
                     \operatorname{Re} z^3\ge 3r^3-2r^2.            \tag{2}
$$
For $r\le1/2$ use $-r^3$. For $1/2\le r\le1$, write $z=a+b\omega+c\omega^2$, $a+b+c=1$, $a,b,c\ge0$. Then
$$
       \operatorname{Re} z^3-\tfrac32r^2+\tfrac12=\tfrac{27}2abc,
       \qquad
       \tfrac32r^2-\tfrac12-3r^3+2r^2
                      =\tfrac12(1-r)(2r-1)(3r+1).
$$
This proves (2). Multiply by $x^3$ and sum, using Parseval. The case $x=0$ is immediate. The coefficient three in the resulting comparison
$$
           x\mathbb E g^2-T(g)\le3(x\mathbb E g^2-F(g))
$$
cannot be decreased, since the indicator of two points in the order-three group gives equality with a positive right side.

## 2. At modulus nine

Use the primitive horizontal graphs at modulus nine, the moments $J_2,J_3$ and their maxima $L_k,K_k$ of [quadratic rounding §1](third-pivot-rounding.md). For any independent indicator $U$ on this finite graph, take the normalized group table on $(\mathbb Z/9)^k\oplus Z$ with the exterior pairing. On a table cell mark
$$
                    U(r,z_C)U(r,z_A)U(r,z_B)
$$
using the normalized coordinates of [paired centres §2](ramsey/paired-centres.md). At each pivot the crossed probability is at most $3^{-k}$ by independence on the primitive graph. On each low vertex $(r,w+3Z)$, the three arguments after subtracting $w$ have the uniform law $(s,t,-s-t)$ on $H=3Z$, by $z_C+4z_A+4z_B=0$ and $9Z=0$. Hence the mark has density at least
$$
                             3J_3(U)-2J_2(U).                       \tag{3}
$$
Taking $J_3$ maximizers, with $K=\lim K_k$, $L=\lim L_k$, yields
$$
       \boxed{\quad L-K\ \le\ L-\Gamma_3(9)\ \le\ 3(L-K).\quad}     \tag{4}
$$
The first inequality uses the crossed upper bound of finite crossed loss. The second follows from the actual marks (3). Neither inequality in (4) needs any box inverse. For the actual four-position threshold $\Delta_3(9)$ we have $\Delta_3(9)\ge3K-2L$ unconditionally by inclusion. Assuming [paired four](ramsey/paired-four.md) gives $\Delta_3(9)\le L$ and the strict upper bound from [finite crossed loss §4](ramsey/finite-crossed-loss.md) whenever $K<L$, using the relative cap at $L$.

## 3. Other moduli

Use any fixed odd $m$ divisible by three. For each low vertex take $E\subseteq H=3Z$ given by $U$, and define $g$ on $H/9Z$ by averaging $1_E$ over $9Z$. Take three independent uniform global translations by elements of $9Z$ of the three $U$ copies in §2. Translation preserves the horizontal graph. Averaging over them, the conditional mean product on the low vertex becomes $T(g)$. Indeed modulo $9Z$ the offset $9w$ drops out and multiplication by four acts identically on $H/9Z$. This argument averages also the endpoint tests themselves, since their arguments may vary in the finer coordinates. Independent translations are **global per copy**, so each translated indicator is still independent. Some fixed choices attain at least the average.

Write $J_{\le3}(U)=\mathbb E_{\rm low}F(g)$ and $J_{\rm ref}(U)=\mathbb E_{\rm low} x\mathbb E g^2$. The first is the part of $J_3$ on vertical characters of order dividing three. The second is bounded by $J_2$ and may be strictly smaller. For any sequence of primitive independent indicators in increasing dimensions we obtain
$$
     \Gamma_3(m)\ge\limsup\big(3J_{\le3}(U)-2J_{\rm ref}(U)\big).
                                                                    \tag{5}
$$
The cost of nonprimitive steps is at most $\sum_{p\mid m}p^{-k}$. In particular if some sequence with $J_3\to L_m$ has $J_3-J_{\le3}\to0$, then $\Gamma_3(m)=L_m$. Conversely the construction cannot replace $J_{\le3}$ by $J_3$ in (5) without a further argument. For a singleton in $H=\mathbb Z/9$ the conditional $T(g)$ is $1/243$ while $F(1_E)=1/81$. In (5) with this example $J_{\rm ref}$ at the fibre is $1/243$. The point is the distinction between the two fibre laws, independently of any horizontal extremality.

## 4. Paying explicitly for the higher ternary digits

At any power $m=3^l$, $l\ge1$, write $a=\lim a_k$ for the ordinary primitive independence parameter, $L=\lim L_k$ and $K=\lim K_k$ as above. Then
$$
          \boxed{\quad L-\Gamma_3(m)\le
                  50(L-K)+\frac{a-L}{12} .\quad}                  \tag{6}
$$
This bound can be combined with (5) or other lower constructions by taking the larger lower bound. If $K=L$ it gives $\Gamma_3(m)\ge (13L-a)/12$ even when $9Z\ne0$. At the level of a single fibre, the coefficient $1/12$ of the second loss cannot be decreased in this rounding procedure.

We prove the pointwise estimate, writing $E\subset H$, $g$ as in §3, $x=|E|/|H|$, $v_\xi=|\widehat {1_E}(\xi)|$ and
$$
 D=x^2-F(1_E)=\sum_\xi v_\xi^2(x-v_\xi),
 \qquad B=\sum_{3\xi\ne0} v_\xi^2=x-\mathbb E g^2 .
$$
Let $w$ be the largest $v_\xi/x$ with $3\xi\ne0$, zero if the list is empty. The empty set is trivial. By (1),
$$
               x^2-T(g)\le 3D+(3w-2)xB .                           \tag{7}
$$
Indeed $F(g)$ retains the cubes on $3\xi=0$ and the discarded cubes sum to at most $wxB$. 
We only need $w>2/3$, so take a maximizing $\xi$. For any character $\zeta$ set $e_\zeta=x^2-v_\zeta^2$. Two independent inputs from $E$ give
$$
       e_{j\zeta}\le j^2e_\zeta\qquad(j\in\mathbb Z)
$$
by applying $|1-z^j|\le |j||1-z|$ to the quotient of their two character values and squaring.

**A moderate coefficient.** If there is a character with $7/20\le v_\zeta/x\le19/20$, it is nontrivial. Both signs contribute to $D$, so
$$
                D\ge 2x^3\min_{7/20\le t\le19/20}t^2(1-t)
                    =\tfrac{361}{4000}x^3 .
$$
We have $B\le x(1-x)$, and
$$
 (1-x)(x-1/12)\le \tfrac{121}{48}x^2
$$
by completing the square with remainder $(13x-2)^2/48$. Thus $xB\le x(1-x)/12+28D$, more than sufficient in (7).

**No moderate coefficient.** The chosen $w$ exceeds $19/20$. Whenever $v_\zeta/x>19/20$ we get $v_{3\zeta}/x>7/20$ by $e_{3\zeta}\le9e_\zeta$, hence $v_{3\zeta}/x>19/20$ again. Since the group is ternary and $\xi$ has order at least nine, this gives a character $\zeta$ of **exact order nine** above the same threshold. Put $e=e_\zeta$. Using both signs in $D$ gives
$$
              xe\le \frac{390}{361}D ,
$$
since $(1+t)/(2t^2)\le390/361$ for $19/20\le t\le1$. The three characters $0,\pm3\zeta$ are distinct and retained. The nine multiples with $-4\le j\le4$ are distinct. Parseval on the two lists yields
$$
            B\le x-3x^2+18e,\qquad 9x^2-x\le60e .
$$
Consequently
$$
 \begin{split}
 xB&\le 18xe+x^2(1-3x),\\
 x^2(1-3x)-x(1-x)/12
         &=x(9x-1)(1-4x)/12 .
 \end{split}
$$
The second line is positive only for $1/9<x<1/4$. There it is at most $5e(1-4x)\le25xe$. Thus $xB\le43xe+x(1-x)/12$. Since $3+43\cdot390/361<50$, (7) gives in both cases
$$
             x^2-T(g)\le50D+\tfrac1{12}x(1-x).
$$
A singleton in the order-nine fibre attains equality with $D=0$, since $x^2-T(g)=2/243=x(1-x)/12$. Apply the pointwise estimate to $J_3$ maximizers in §3. Writing $J_2$ for their own second moment, the resulting density is at least
$$
     J_2-50(J_2-J_3)-(\mathbb E x-J_2)/12
                      \ge L_k-50(L_k-K_k)-(a_k-L_k)/12 .
$$
Taking limits proves (6).

## 5. Checks

[Arithmetic checker](code/check_codex_third_lower.py) tested (2) exactly on 68,920 rational mixtures and checked the projected reading identity on 3,060 slots at four moduli. The identity before projection failed in 2,286 cases. The translation computation passed 1,536 residue and mask tests from the order-nine fibre.

The same checker includes 1,201 rational comparisons for §4. In the higher-order case it is important to descend to exact order nine **before** using the retained multiples. For a character of order twenty-seven its triple is still outside the retained spectrum.
