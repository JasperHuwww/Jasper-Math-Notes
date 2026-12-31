# Adjacent ranks at the reciprocal

[JOINT PROOF, provisional hand proof.] Use the assumptions, notation and fixed-prime estimates of [horizontal six §§1–3](horizontal-six.md), including [horizontal grading (1)](../horizontal-grading.md). Consider primes tending to infinity along which $p\lambda_p^\infty\ge1/2$. This is an assumption on a hypothetical sequence. At each prime take the dimension limit along a diagonal subsequence for all fixed-rank masses and tests below. In particular $m_i$ for $i\ge1$ refers to a fixed rank $2i$ in this limit.

## 1. Propagation of the mixed moment

Set $h_i=Sg_i$, $c_i=r^{i-1}$, so $D=-\sum_i c_i h_i$ in finite dimension. Then
$$
     b_i=c_i[h_{i+1}K h_i]= -1/4 +O(\sqrt r)\quad(i\ge2).           \tag{1}
$$
The constant after the dimension limit is independent of $i$. There is no convergence rate uniform in rank in the finite-dimensional product rule.

Here is the proof. Put $B_{ij}=[h_i K h_j]$, symmetric in $i,j$. The rank inequality gives $B_{ij}=0$ unless $|i-j|\le1$. For each fixed $i\ge3$ let
$$
   e_i=\sum_j B_{ij}=-[gP g_i],\qquad
   f_i=\sum_j c_j B_{ij}=-[h_i KD].
$$
The first identity is the grading formula $S(Kh_i)=-P g_i$ in limiting $L^2$. The second is exact already before the dimension limit, with no truncation error. Both row sums are finite. Since $g,D$ are bounded, Bessel on the orthogonal sequences $g_i$ and $h_i$ gives
$$
    \sum_{i\ge3}(|e_i|+|f_i|)
          \le\sqrt M\big(\|gP\|_*+\|KD\|_*\big)=O(\sqrt r).
$$
Apply this first on arbitrary finite lists and pass to limits, treating zero vectors separately. Subtraction gives
$$
              (1-r)(b_{i-1}-b_i)=f_i-c_i e_i .
$$
The initial $b_2=-1/4+O(r)$ is horizontal six §3. Summing proves (1).

In particular for all sufficiently large primes on the sequence each $m_i$ with $i\ge2$ is positive. If one vanished then both incident moments would vanish, by the bounded fixed-rank multiplication estimate in horizontal grading §3. This also follows from the estimate below. An argument imposing finite spectral support on the limiting maximum would therefore exclude this regime. There is no reason given here for such a support restriction. Nor may one insert the terminal finite dimension as the last index of the limiting recursion.

## 2. A bound for the mass strictly above each rank

For $i\ge2$ set $H_i=\sum_{j=2}^i c_j h_j$. Define the tail mass
$$
                   M_i^+=\sum_{j>i} m_j .
$$
We will show
$$
  (1/4-O(\sqrt r))r^{i-1}
       \le (1/2+O(r))m_{i+1}
                   +O(r)\sqrt{m_{i+1}M_i^+},
   \qquad M_i^+\ge(1/2-O(\sqrt r))r^{i-1}.                          \tag{2}
$$
The constants here, too, are uniform in $i$ after the dimension limit. In particular this only forces a geometric lower bound on the tails.

First use the actual finite tail $M_{i,\mathrm{fin}}^+$, denoted by $M_i'$ below. Work with the polynomials $K_n$ from horizontal six §2. For $n\ge i-2$, approximate $H_i$ by
$$
 L_{i,n}=-T\sum_{d=1}^{i-1}
              \prod_{\substack{0\le j\le n+1\\j\ne d}}
                      \frac{T^2-r^{2j}}{r^{2d}-r^{2j}}\,g .
$$
This is exact on the walk spectrum with $|T|\ge r^{n+1}$ and on the kernel. Write $a=n+2-i\ge0$. The needed estimates are
$$
 \begin{split}
 \|L_{i,n}\|_\infty
     &\le C_0 r^{-[(n+1)(n+2)-a(a-1)]},\\
 \|L_{i,n}-H_i\|_*
     &\le C_0 r^{n+2+a(a+1)}\sqrt{M_i'} .                         \tag{3}
 \end{split}
$$
Here $C_0$ is an absolute constant. For the first estimate apply the initial $T$ directly to $g$, getting bounded $D$, and use $r^{-2}(1+r^{2j+2})$ for each numerator operator norm. A denominator product has magnitude at least
$$
  r^{d(d-1)+2d(n+1-d)}
           \left(\prod_{\ell\ge1}(1-r^{2\ell})\right)^2 .
$$
The largest reciprocal power occurs at $d=i-1$. Its exponent after including the numerators is $(n+1)(n+2)-a(a-1)$. The preceding terms are summable uniformly, as exponents increase by at least two up to this last index. For the second estimate, on $|T|\le r^{n+2}$ the scalar polynomial for index $d$ is bounded by the same reciprocal product constant times
$$
           |T| r^{(n+1-d)(n+2-d)} .
$$
Only rank indices $j\ge n+3$ contribute, with no kernel component. This proves (3). At $a=0$ we have more precisely
$$
    \|L_{i,i-2}-H_i\|_*\le (1+O(r^2))r^i\sqrt{m_{i+1}}
                                      +O(r^{i+1})\sqrt{M_i'}.     \tag{4}
$$
Here and during the finite estimates $m_{i+1}$ is the actual mass. This follows by keeping the last summand and $|T|=r^i$ separately. Products of the form $\prod_{\ell\ge1}(1-r^{2\ell})^{-2}$ are $1+O(r^2)$ uniformly by the geometric series.

It is important that in the **error** estimates in (3) and (4) we may replace $M_i'$ by
$$
          \sum_{j\ge n+3} r^{2(j-n-3)} m_j .                       \tag{5}
$$
This follows by retaining $|T|$ instead of its maximum in the preceding calculation. The weighted sum has no loss of mass at infinity when taking the dimension limit at fixed $i,n$, by the bound on total mass. Its limit is at most $M_i^+$. In (4) we use $n=i-2$.

Telescope $K_n L_{i,n}$ starting at $n=i-2$. At the starting index compare with $K_n J_n'$ of horizontal six (5), which has uniformly bounded norm by that telescoping argument. In fact $L_{i,i-2}=J_{i-2}'$ by polynomial interpolation: after removing $T$ the polynomial in $T^2$ has degree at most $i-1$, with the same values at $1,r^2,\ldots,r^{2(i-1)}$. Thus this costs $O(1)$.

Changing $K_n$ to $K_{n+1}$ first costs at most $O(r^{a(a-1)}\sqrt M)$ by (3) and horizontal six (5). For changing $L_{i,n}$ to $L_{i,n+1}$ the exponent is
$$
               n+2+a(a+1)-(2n+3)=1-i+a^2 .
$$
Use $\|K_{n+1}\|_\infty\le(1/2+O(r))r^{-2n-3}$ as in horizontal six §2, uniformly by the convergent product there. The term $a=0$ has the improved coefficient from (4). The remaining terms are summable. We obtain after the dimension limit
$$
 \|K H_i\|_*\le O(1)+ r^{1-i}
       \left((1/2+O(r))\sqrt{m_{i+1}}+O(r)\sqrt{M_i^+}\right).
$$
Indeed, the bounds with $M_i'$ before replacement provide a summable majorant for the series at each fixed $i,p$, so (5) applies termwise. Finally $[h_{i+1}K H_i]=b_i$ by the rank restriction. Apply Cauchy and (1), observing that $O(1)\sqrt{m_{i+1}}=O(\sqrt r)$ for $i\ge2$. This proves both inequalities in (2).

The proof shows why truncating the rank expansion at a fixed depth does not justify replacing the sign involution by a measure-preserving map. Even in the successive limits the boundary product need not decay on the basis of the squared masses alone. The result leaves the reciprocal case open.
