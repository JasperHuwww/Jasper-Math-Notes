# Activation on the complement after a fresh flip

[PROOF, provisional hand proof] This combines the two-column estimate of [one flat side §3](../one-flat-side.md) with a quantitative version of the argument of [fresh flip §2](../fresh-flip.md). Use the half regime and $N=O(n^2)$. In the notation of one flat side, assume (1) there on $f$, and $m/n\to0$ in triangle probability. Then the upper bound $u_0$ there can be replaced by the positive root
$$
          u_1^4+25u_1^2+6u_1-15=0,\qquad
                   0.659009<u_1<0.659010.                        \tag{1}
$$
This means that $Q_\tau>u_1+\epsilon$ has vanishing triangle probability for each fixed $\epsilon>0$. It also holds with the two input parts exchanged. With a vanishing bit and the same spectral hypothesis, [one flat side §§4–6](../one-flat-side.md) therefore yields
$$
 \limsup e_Y\le(2u_1-1)^2<0.10114,\qquad
           1-u_1-o(1)\le Q_\tau\le u_1+o(1)
$$
on growing multiplicities with negligible unconditional exceptions. The statement about $e_Y$ uses the unrestricted label set. With a prescribed dense restriction to both labels, one instead obtains the bound on the mean square over that restriction. The comparison bound above needs no assumption on a centre statistic beyond the sublinear multiplicity input.

## 1. Two activation tests

Let $\omega$ be arbitrary random data and let $\pi=\pi_\omega$ be a distribution on symbols $c$ with unconditional atoms $O(1/n)$ and maximum conditional atom $\delta_n=o(1)$ uniformly. Use the actual matching $P_y:A_y\to B_y$ with inverse $T_y$, and write
$$
          \theta_p=\mathbb E_{c\mid\omega} G(p,c),\qquad v_p=2\theta_p-1 .
$$
Integrals use denominator $n$ on the whole part even on restricted sets. For any $\omega$-dependent row sets $U$, with all expectations outside integrals taken over the data, we have
$$
 \begin{split}
       \mathbb E\big(\int_U\theta\big)^2
                  &\le 2\mathbb E\int_U\theta(1-\theta)+o(1),\\
       \mathbb E\big(\int_U(1-\theta)\big)^2
                  &\le 4\mathbb E\int_U\theta(1-\theta)+o(1).      \tag{2}
 \end{split}
$$
The first line is [activation cap §1](activation-cap.md). For completeness draw two independent symbols conditionally on the data. A fresh uniform label $y$ activates a symbol if $T_y c$ exists in $U$. The conditional joint activation probability averaged over $y$ is at least $(\int_U\theta)^2$ by Jensen and linearity. Equal symbols cost at most $\delta_n$ and distinct symbols with both opposite crosses occupied cost $O(N\delta_n/n^2)$ in expectation. Indeed the pair atoms are $O(\delta_n/n)$ before the fresh draw of $y$. Otherwise at least one cross is missing. In each direction, dropping the other activation, the cost is at most $\int_U\theta(1-\theta)$ by matching injectivity. This argument also applies with rows sampled and a symbol set tested.

For the second line take a fresh independent $y$. Write $b_y=\sum_c\pi(c)H(y,c)$. Give the enlarged data $(\omega,y)$ weight $b_y$, and sample a **row** $x=T_y c$ with law given by the pushforward of $\pi(c)H(y,c)/b_y$. A zero weight contributes zero throughout. Let
$$
  J_y=P_y(U\cap A_y),\qquad
  \phi_y(z)=\Pr(G(x,z)=1\mid\omega,y)
$$
under this law. With expectations now also over $y$, we have
$$
        \mathbb E b_y\big(\int_{J_y}\phi_y\big)^2
                    \le 2\mathbb E b_y\int_{J_y}\phi_y(1-\phi_y)+o(1).       \tag{3}
$$
To use the first line of (2) here, discard $b_y<\sqrt{\delta_n}$ at a cost at most $\sqrt{\delta_n}$ in total weight. Before trimming the total weight is $1/2+o(1)$ by the degree bound and the symbol marginal. Each weighted row atom before normalization of the data is at most $1/n$ since for fixed $x,c$ there is at most one $y$. On retained data the conditional row atoms are at most $\sqrt{\delta_n}$ by injectivity at $y$. Renormalizing the data and then undoing the normalization proves (3). The label used to test these rows is fresh, independent of $y$.

On $p\in A_y$ replace $b_y\phi_y(P_y p)$ by
$$
           \sum_c \pi(c) H(y,c)(1-G(p,c)).
$$
The total absolute error in mean over the data and over $p,y$ is $o(1)$ by the angle flip $G(T_y c,P_y p)=1-G(p,c)$, since the unconditional symbol atoms are $O(1/n)$. This use of the angle is weighted, with no division by a small $b_y$. Also
$$
      \mathbb E_y F(p,y)H(y,c)=1/4+o_{L^1(p,c)}(1)
$$
by the cut and degree estimates. Under the uniform row and marginal symbol law, this replacement still has vanishing mean absolute error. It follows that
$$
 \begin{split}
     B_p&=\mathbb E_y b_y F(p,y)=1/4+o_{L^1(\omega,p)}(1),\\
     A_p&=\mathbb E_y b_y F(p,y)\phi_y(P_y p)
                           =(1-\theta_p)/4+o_{L^1(\omega,p)}(1).
 \end{split}
$$
Terms at undefined images are zero. Jensen at fixed data and row for the concave function $t(1-t)$ gives
$$
   \mathbb E b_y\int_{J_y}\phi_y(1-\phi_y)
            \le\mathbb E\int_U (A_p-A_p^2/B_p)
            =\tfrac14\mathbb E\int_U \theta(1-\theta)+o(1).
$$
The extension at $B_p=0$ is zero and continuous on $0\le A_p\le B_p\le1$. In the opposite direction Cauchy at **fixed original data** gives
$$
   \mathbb E b_y\big(\int_{J_y}\phi_y\big)^2
       \ge\mathbb E_\omega
               \frac{(\int_U A_p)^2}{\mathbb E_y b_y}
        =\tfrac18\mathbb E_\omega\big(\int_U (1-\theta)\big)^2+o(1).
$$
Here $\mathbb E_y b_y=1/2+o_{L^1(\omega)}(1)$ by the degree estimate, and $\int_U A_p\le\mathbb E_y b_y$ deals with small denominators. Combining with (3) proves the second line in (2).

## 2. Using both tails of the same distribution

For constants $r,s\ge0$, linearize each square in (2) by $u^2\ge 2ru-r^2$ or its version with $s$. Optimize the two sets separately by taking the positive part of each integrand. This gives
$$
 \begin{split}
  \mathbb E\int (1+v)(v-1+2r)_+ &\le 2r^2+o(1),\\
  \mathbb E\int (1-v)(-v-1+s)_+ &\le s^2+o(1).                   \tag{4}
 \end{split}
$$
Suppose $Q\ge q>u_1$ on positive triangle mass, with $q<1$. Use the exact sampling of [one flat side §3](../one-flat-side.md). Namely keep $m\le M'=o(n)$ losing negligible mass, choose a uniform hole $(a,b)$ from those with at least $\delta n$ retained triangles, and sample a uniform retained triangle there. For small fixed $\delta>0$ these holes number $\Omega(n^2)$. The law of $c$ meets §1 with $\delta_n\le M'/(\delta n)$, since $b,c$ have joint atoms $O(n^{-2})$. Put $q'=\mathbb E(Q\mid a,b)\ge q$. Write $A^\pm$ for the rows of $A_b$ with $g(a,P_b p)=\pm1$ and $D=X\setminus A_b$. The transferred square in (4)–(5) of that note gives, up to errors tending to zero in mean over holes,
$$
 \begin{split}
  |A^\pm|/n&=1/4,\quad |D|/n=1/2,\quad
      \int_{A^+}v=q'/4,\quad \int_D v=0,\quad
          \int_D v^2\ge (q')^2/2 .
 \end{split}                                                       \tag{5}
$$
Indeed square the conditional mean of $g_c$ by drawing $c,c'$ independently. The joint atoms on $b,c,c'$ are $O(M'/n^3)=o(n^{-2})$. Testing $f_b$ against $g_cg_{c'}$ after truncating at $L\sqrt n$ costs $o(1)$ at each fixed $L$ by Bessel over $b$ for each of the $n^2$ indices $(c,c')$ and Cauchy–Schwarz. The tail then vanishes by the flatness hypothesis and the marginal bound on $b$. Thus $\int_D v^2=\int_{A_b}v^2+o_{L^1}(1)$, with the latter bounded below by the two averages on $A^\pm$.

Set $r=(3+q)/8$, $t=1-2r\ge0$. On $T=A^+\cup D$ first use the **unclipped** first integrand $(1+v)(v-t)$. By (5) its integral is at least
$$
         \frac34(q')^2+\frac{1-t}{4}q'-\frac34 t-o_{L^1}(1).
$$
This is increasing in $q'\ge q$. Substituting $q$ and subtracting $2r^2$ gives $(25q^2+6q-15)/32$.

On the negative part of $D$ write $v=-x$, $0<x\le1$. Restoring the positive part in the first test gains $(1-x)(t+x)$ there. Adding half the second integrand of (4), the improvement is at least
$$
        (1-x)(t+x)+\frac{1+x}{2}(s-1+x)_+\ge sx.
$$
Indeed drop $t$, use $(1+x)/2\ge x$ and $(s-1+x)_+\ge s-1+x$. No negative contribution was used outside $T$. Since $|v|\ge v^2$, (5) gives $\mathbb E\int_D v_-\ge q^2/4-o(1)$. Applying both inequalities in (4) now gives
$$
         \frac{25q^2+6q-15}{32}+\frac{s q^2}{4}
                               -\frac{s^2}{2}\le o(1).
$$
Take $s=q^2/4$ to obtain the contradiction to (1). The positive root is unique by strict monotonicity on the nonnegative axis. This improvement alone does not exclude comparisons in the remaining interval.


[DATA] [check_flipped_activation.py](check_flipped_activation.py) uses 114 boards with 570 random integer-weight data sets, 3,175 conditional activation tests and 13,384 weighted flip comparisons. It kept the actual pair and angle errors and checked both Jensen steps using rational arithmetic. The last identity, the positive root bracket and 10,201 grid comparisons were also checked exactly. The strip relaxation of the input hypothesis is in [cut extensions §7](cut-extensions.md).

