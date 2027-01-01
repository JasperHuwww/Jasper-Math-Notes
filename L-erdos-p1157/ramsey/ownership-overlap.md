# Summing the translated comparisons at a common difference

[Local proof modulo the structural transfer in [pair ownership](pair-ownership.md). Provisional.] With no restriction on the matrices, the coefficient $C_\infty$ of pair ownership satisfies
$$
     C_\infty\ \ge\ \frac34+\delta,\qquad
       \delta=\frac{3}{128(1-\sqrt{15}/8)}
               =\frac{3(8+\sqrt{15})}{784}.                        \tag{1}
$$
This strengthens $25/32$ to approximately $.79543$. In the uniform Latin law, divide $3+C_\infty$ by 108 for the limiting minimum of monochromatic seven-point nonsails in $N^2$ units. The new comparison keeps both the overlap penalty and the second moment in pair ownership (4).

## 1. The mass of a common difference

Partition the full binary space $V$ into the four sets $A_i$ by the intrafibre colours, assigning zero to any one set. Treat a repeated draw or any pair involving zero as a failure. This convention changes the original distinct-nonzero-pair law by $O(1/|V|)$ and cannot create any new common good triangle. Let $\alpha_i$ be the four masses, $P=\sum_i\alpha_i^2$, and write
$$
 t_i(u)=\Pr_x[x,x+u\in A_i],\qquad
 d_i(u)=\Pr_x[x,x+u\in A_i,\ \text{pair fails}].
$$
Set $t=\sum t_i$, $d=\sum d_i$, $D=\mathbb E d$. Thus $0\le d_i\le t_i\le\alpha_i$, $t\le1$ and $\mathbb E t=P$. For a fixed difference define
$$
 F=\sum_{i<j}\big[t_i t_j-(t_i-d_i)(t_j-d_j)\big].
$$
Apply the translated triangle argument to each of the six pairs of colours with the same difference law. The failed pairs have been subtracted only once in each product. The Mantel estimate gives
$$
       \mathbb E F\ \ge\ \tfrac12\sum_{i<j}\mathbb E t_i t_j
         \ \ge\ (P^2-\sum_i\alpha_i^4)/4
                           +\gamma\,\mathbb E(t-P)^2,\quad
          \gamma=5/48 .                                            \tag{2}
$$

To prove the second inequality, for each nonzero Fourier frequency let $a_i$ be the normalized real coefficient of $1_{A_i}$. Its sum over $i$ is zero and the coefficient of $t_i$ is $a_i^2$. We have
$$
                \sum a_i^4\le\tfrac7{12}(\sum a_i^2)^2.
$$
Write the four numbers as $x+y+z,x-y-z,-x+y-z,-x-y+z$. With $h=x^2+y^2+z^2$ the fourth-power sum is $4(h^2+4(x^2y^2+y^2z^2+z^2x^2))\le28h^2/3$, whereas the squared second-power sum is $16h^2$. Thus the contribution from this frequency on the right of the first comparison is at least $(1-7/12)(\sum a_i^2)^2/4$. Parseval proves (2).

## 2. Pricing the failures

Write $v=P-1/4=\sum(\alpha_i-1/4)^2$. We can assume $v\le 1/64$, since otherwise the baseline $3P$ alone suffices. On this interval
$$
             P^2-\sum_i\alpha_i^4\ge3/64 .                          \tag{3}
$$
Indeed expand at $1/4$ and bound the sums of cubes and fourth powers of the deviations above by $v^{3/2}$ and $v^2$. This gives the extra term $(1/8-\sqrt v)v$.

For a fixed $u$ we will show $F-\gamma(t-P)^2\le L d$. The value of $L$ will depend only on $v$. The difference of the two sides is affine in each $d_i$ separately, so it suffices to check corners $d_i=0,t_i$. Let $I$ be the set of failing classes at a corner, $k=|I|$ and $b=\sum_{i\notin I}\alpha_i$. The case $d=0$ is automatic. Otherwise
$$
  F=d(t-d)+\sum_{i<j\in I}d_i d_j
      \le dt-\beta_k d^2,\qquad
      \beta_k=\frac{k+1}{2k},\quad d\ge t-b .
$$
For $k=1$ the arithmetic-geometric mean inequality yields
$$
    (F-\gamma(t-P)^2)/d\le t-2\sqrt\gamma\,|t-P|
      \le L_1=1-2\sqrt\gamma(1-P).
$$
For $k\ge2$ use $(t-P)^2/d\ge2r(t-P)-r^2d$. Taking $r=3/2$ for $k=2$ and $r=1$ otherwise, both $\beta_k-\gamma r^2$ and $1-2\gamma r-\beta_k+\gamma r^2$ are positive. Substituting $d\ge t-b$ and then $t\le1$ gives
$$
     (F-\gamma(t-P)^2)/d
       \le 1-2\gamma r(1-P)-(\beta_k-\gamma r^2)(1-b).
$$
For $k=2$, $b\le1/2+\sqrt v$ by the two-against-two deviation test. For $k=3$, $b\le1/4+\sqrt v$. For $k=4$ it is zero. The resulting bounds are
$$
  L_2=\tfrac{65}{128}+\tfrac{33}{64}\sqrt v+\tfrac5{16}v,\qquad
  L_3=\tfrac{27}{64}+\tfrac9{16}\sqrt v+\tfrac5{24}v,\qquad
  L_4=\tfrac{31}{96}+\tfrac5{24}v.
$$
These calculations use the common $t$ even at corners with several failures. In particular the $d_i d_j$ penalty matters in the coefficient $\beta_k$.

## 3. Conclusion

Take $L=\max_k L_k$. Equations (2)–(3) give $D\ge3/(256L)$. We claim $(\delta-3v)L\le3/128$. It suffices to consider $\delta-3v\ge0$. The cases $k=3,4$ follow from $L_3,L_4<1/2$ for $\sqrt v\le1/8$. The product for $k=1$ decreases from $3/128$ since $2\sqrt\gamma\,\delta<3L_1(0)$. For $k=2$ use $\delta<91/2000$ and $w=\sqrt v$. Dropping the negative cubic and quartic terms gives an upper bound
$$
 \frac{91}{2000}\frac{65}{128}
    +\frac{91}{2000}\frac{33}{64}w
    -\left(3\frac{65}{128}-\frac{91}{2000}\frac5{16}\right)w^2
             <3/128
$$
by completing the square. Consequently $3P+2D\ge3/4+\delta$. Passing back to nonzero distinct pairs proves (1).

The [checker](check_ownership_overlap.py) verifies the scalar margins and the translated bounds on finite assignments. The sharpness of the fourth-power comparison alone does not establish sharpness for the ownership problem.


## 4. A six-bit upper construction

Identify the quotient with the integers from 0 to 63 using binary digits. Use the entries in increasing order in the following strings.
$$
\begin{aligned}
 a&=0210332201301233013022130210312110032233300133122001132210022131,\\
 v&=0671231256304427601326417416453415043005105741563721237302361563 .
\end{aligned}
$$
Put $f=v\bmod 4$ with the usual binary encoding. The point matrix is identity at $v<4$ and the transposition interchanging letters one and two at $v\ge4$. Each sum of three matrices is one of these two maps, including at a degenerate projected line. Pull back by a surjective linear projection and use common physical charts, as in [pair ownership §1](pair-ownership.md).

The [direct check](check_ownership_witness.py) evaluates all four omissions on all 4,096 ordered pairs of independent quotient images, including repetitions. The four classes have size 16 each. The four failure counts are $0,64,64,72$. As the ambient dimension tends to infinity, this yields
$$
     C_\infty\le 3/4+400/4096=217/256,\qquad
     \limsup \min B/N^2 \le 985/27648 .
$$
The second bound holds for every prescribed filling by averaging over the common numberings. It improves $329/9216$. The lower bound from (1) is for independent uniform Latin tables on these bases only, and is approximately $.035142892$ in the same normalization. The construction does not optimize the sail count simultaneously.

[Search](search_ownership.cpp). The size, mode, start (inclusive), end (exclusive) and sweep count determine independent restarts. On the local build the six-bit example was found at size 64, mode 2, restart 26, with 120 sweeps. Modes 0, 1 and 2 allow identity alone, a three-cycle with identity, and a transposition with identity, respectively. The three mode minima at 32 points over restarts 0 through 95 were 876, 876, 872 in units of $1/1024$. At 64 they were 3504, 3484, 3472 in units of $1/4096$, and at 128 they were 14016, 13920, 13888 in units of $1/16384$. These are upper examples only. Each row has its own seed and the best lists. Restart an interrupted range at the first missing row. Library shuffles may vary across platforms.
