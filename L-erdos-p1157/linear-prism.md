# Linear stability of the retained triangle count

[PROOF, provisional hand proof] We sharpen the constant from [prism constant](prism-constant.md) and [weighted glue §4](ramsey/weighted-glue.md). The latter replaces both uses of rectangle gluing by a six-cycle. The improvement here starts **before** the signs are factored. Opposite colours at each internal intersection give exact cancellation in the first moment of the deviations. The scalar estimate need only control the spread of the three colour fractions at each cell.

In the half regime of [switching moment](switching-moment.md), $N=o(n^3)$, write $m$ for the number of loose triangles at a specified outer triple. Then
$$
          \boxed{\quad \limsup_n n^{-4}\sum_\omega m(\omega)^2
                              \le 1/128-2^{-120}.\quad}           \tag{1}
$$
This is an asymptotic gap for the prism moment. There is no effective order threshold or improvement of the occupancy upper bound here.

**Update.** [Cycle charges](cycle-charges.md) sharpens (1) to a gap $2^{-92}$ using this same linear stability estimate.

## 1. Linear losses on triangles

Suppose along a subsequence $P\ge1/128-\zeta$, $\zeta=2^{-120}$. Throughout include additive $o(1)$ errors in normalized inequalities. Use [switching moment §§1–3](switching-moment.md), in particular the retained triangles $\mathcal T$, their multiplicities $m_0$, the colour fractions $c_U(e)$ and the retained incidences $\alpha_U(e)$. Put $T=|\mathcal T|/n^3$. For $a\le b\le c$ the sorted three fractions of an edge, let
$$
 \Delta(e)=c-a,\quad
 D=3/4-(a+b)(1-c)-c(1-b)-g(a)-g(b)-g(c),\qquad
 g(x)=(1-x)(x-1/2)|x-1/2|.
$$
Then $\mathbb E_e D\le96\zeta$ for a uniform actual edge and
$$
                            D\ge(c-a)/64.                        \tag{2}
$$

Here is a check alongside [prism constant §1](prism-constant.md).

* If $b\ge1/2$, put $x=b-1/2$, $y=c-b$. The previous lower bound is $3x^2/2+5y/12+(b-a)(1-c)$. If $c\le3/4$ this suffices. Otherwise either $x$ or $y$ is at least $1/8$, giving at least $1/64$.
* If $b<1/2$, put $x=1/2-b$ and $y=c-1/2$. Replacing $a$ by $b$ leaves an extra gain of at least $(b-a)(1-c)$ for the original deficit. For $y\le0$ the remaining bound is $x/2+x^2+2x^3+(1/2-3x)y$, which is at least $x^2$ by its endpoints. This pays for $(c-b)/64$ if $x\ge1/64$. For smaller $x$ write the affine bound at $y=-x$ plus $(1/2-3x)(c-b)$.
* For $y\ge0$ in the second case use $g(c)\le y/16$. The resulting affine lower bound including $(b-a)(1-c)$ dominates $(c-a)/64$ at zero, using $x/2+(b-a)/2$ there. At $1/2$ it is at least $(1/2-x)^2+2x^3-1/32\ge1/64$, as checked by splitting $x$ at $1/4,3/8$ in prism constant §1. The target is affine as well.

For one retained triangle write $e_U$ for the edge with outer vertex in part $U$. In each part the two **internal** colour fractions sum to one, since their edges have opposite colour at that vertex. Consequently
$$
  \sum_U(c_U(e_U)-1/2)
     =\sum_U\left(c_U(e_U)-\tfrac12\sum_{V\ne U}c_V(e_U)\right)
     \le\sum_U\Delta(e_U).                                       \tag{3}
$$
By switching moment (4) we may bound $m_0/n$ in mean positive excess by the average of the three $c_U(e_U)/4$. Thus
$$
 \begin{split}
 E_+&=n^{-3}\sum_{\tau\in\mathcal T}(m_0/n-1/8)_+\\
 &\le(12n^3)^{-1}\sum_{e,U}\alpha_U(e)\Delta(e)
   \le \mathbb E_e\Delta/32\le192\zeta.                           \tag{4}
 \end{split}
$$
For the second inequality use $\alpha_U/n\le1/4$ in positive-excess mean by switching moment (3), and $|E|/n^2\to1/2$. Since $P=n^{-3}\sum_\mathcal T m_0/n+o(1)$, $T\le1/16$, this gives
$$
 T\ge1/16-1544\zeta,\qquad
 n^{-3}\sum_\mathcal T |m_0/n-1/8|\le385\zeta .
$$
Each of the three sets of triangles with opposite colours at one internal vertex has mass at most $1/16$, and contains the retained family up to negligible mass. So the disagreement of the three internal products, including disagreement with the prescribed negative sign on $\mathcal T$ and positive off it, has mass at most $e_0=4632\zeta$. This is where the linear improvement over the square-root error matters.

## 2. Factoring signs with smaller extension counts

Suppose $A(x,i)B(x,z)C(i,z)=1$ on shadow triangles except on mass $e_0$ in the $n^3$ denominator. We can factor $A$ as a row sign times a label sign with error mass at most $128e_0$ in the $n^2$ denominator.

Indeed a negative four-cycle of $A$ has $(1/16+o(1))n$ common $z$ in mean as in switching moment §3. Given one erroneous shadow triangle $(x,i,z)$, the other row $x'$ lies in the common neighbourhood of $i,z$, and $i'$ in that of $x,z$. Both lists have size $n/4+o(n)$ outside $o(n^3)$ triples by the shadow cuts. The edge $F(x',i')=1$ leaves $n^2/32+o(n^2)$ choices by the cut of $F$. Thus the negative cycle mass is at most $16\cdot4 e_0/32=2e_0$.

For a pair of rows let $D_{xy}$ be the majority product of their $A$ signs on common labels. Disagreements cost at most $8e_0$ since both orders of a minority-majority pair count and the typical common size is $n/4$. For a bad triangle of these $D$ signs there are typically $n/8$ common labels. Each previous disagreement $(x,y,i)$ admits at most $n/2+o(n)$ third rows at a typical $i$, so the bad triangle mass is at most $3\cdot8\cdot8 e_0/2=96e_0$. A reference row therefore gives signs $u_x$ so that $D_{xy}=u_xu_y$ except on pair mass $96e_0$. Those bad pairs contribute at most $24e_0$ to disagreement at a common label. A final majority on each column of $u_x A(x,i)$ costs at most $4(8+24)e_0=128e_0$, by comparing two rows in both orders at a typical column of size $n/2$. All atypical tuples above cost $o(1)$ in the full denominators since every remaining coordinate has at most $n$ choices.

## 3. Completion budgets

Use §2 twice as in switching moment §3. In multiples of $\zeta$ write
$$
        B=128\cdot4632,\quad C=2B,\quad L=3C+2B+4632.
$$
The binary rule on actual cells costs at most $C\zeta$, and the internal vertex product rule costs at most $(2B+4632)\zeta$. Every vertex half has size within $n/100$ of $n/2$. Indeed for this coarse size estimate only, apply the old squared-deviation argument of prism constant §§1–2 at $d=\sqrt\zeta$. Its factorization costs are upper bounds for the very same two factorizations by §2, so the error is at most $2^{35}\sqrt\zeta$ in probability units.

The first deletion from $\mathcal T$ costs $L\zeta$, counting three actual cells and the internal product. Decreasing the multiplicities increases the sum of absolute deviations on surviving occurrences by at most $L\zeta$ in full units, since each root has at most $n$ occurrences. Remove roots with new multiplicity below $n/10$ and negligible exceptional pairs in the candidate count. The mass remaining is at least $1/16-T_2\zeta$, with
$$
           T_2=1544+L+40(385+L).
$$
All three candidate counts are smaller than $3n/20$ after trimming, by the half sizes and the cuts. Hence the roots give a partial Latin table as in switching moment §4. In counting its cells the positive excess from (4) costs at most $10\cdot192\zeta$ before multiplying by eight. Therefore
$$
       \epsilon=2^{32}\zeta
$$
bounds both the uncovered cell errors and the mixed entry errors of prism constant §2. Indeed the coefficients required are at most $8(T_2+10\cdot192)+C$ and $2(L+T_2)$ respectively. Use the same mixed-transfer and mixed-skew bounds $16\epsilon,32\epsilon$ there.

## 4. Two profile tests

The six-cycle estimate of [weighted glue §§1–3](ramsey/weighted-glue.md) gives $q\le 2^{18}A$ in the notation of [prism constant §3](prism-constant.md) on any opposite strip of size at least $0.49n$, for arbitrary pair weights in $[0,1]$. Indeed $(0.49/2)^6>36\cdot2^{-18}$. The use of a reference maximizing its number of close partners requires positive density only at a fixed radius. The cycle activation lower bound is relative to the original cycle mass, so the radius is independent of that density.

Here are the changes to the remaining ledger, keeping the maps and charges of prism constant §§3–4.

1. For a single list of same-class failures, simultaneous activations cost at most $(2\cdot16+2\cdot32+4)\epsilon=100\epsilon$. The real-missing expansion is a quarter of the full-denominator mismatch and the missing-missing expansion an eighth, using the opposite comparison sign for the latter. Hence $A\le800\epsilon$. There are at most eight lists and at most $2\epsilon$ uncovered errors. The same-class skew budget can be taken as
$$
                    \beta=2^{31}\epsilon .
$$
2. In the second lift four transfers cost $64\epsilon$ and the new mixed-angle calculation at most $64\beta$. The $H(I,r)$ cut costs a factor two, and we allow $4\epsilon$ mass of undefined auxiliary positions before doubling. Thus the mass of four-sign choices in this weighted calculation is at most $2(68\epsilon+64\beta)\le 2^8\beta$. By [block transpose §4](block-transpose.md) it is one eighth of the full-denominator mismatch, giving $A\le2^{11}\beta$. The four lists for the two orientations and the two row signs, together with the original skews, uncovered positions, entry errors and the opposite-half lift, give eligible centre error at most
$$
             4\cdot 2^{18+11}\beta+4\beta+7\epsilon+64\beta
                        \le 2^{32}\beta=2^{-25}.
$$

Apply [strict prism §2](strict-prism.md) to conclude $P^2\le96\cdot2^{-25}+o(1)$. But $(1/128-\zeta)^2>2^{-15}$. This proves (1).

## 5. Arithmetic checks

[DATA] [Exact ledger](code/check_codex_linear_prism.py) verifies the budget comparisons, the scalar inequality on 1,923,825 sorted triples, and the internal cancellation on 1,000,000 role assignments. The finite computations are checks on the proof, and do not certify its asymptotic inputs.
