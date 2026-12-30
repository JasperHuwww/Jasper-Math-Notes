# Arbitrary ternary predictors with at most five entries per colour

[Local proof modulo the two-hit limit and the binary-line estimate. Provisional, priority independent review.]

## 1. Statement

In a full Latin lift of the binary projective Steiner triple system with $M=2^k-1$ base points and fibres of size $b$, colour all blocks above base lines with three colours. Keep [ternary surjective §1](ternary-surjective.md)'s shared ternary readings, arbitrary partitions into states and $3\times3$ predictors for each pair of distinct fibres and states. Suppose **no colour has more than five entries in any table**. Then for all sufficiently large $k$,
$$
                        s+e+\overline\Delta\ge \eta>0                    \tag{1}
$$
for an absolute $\eta$. Here $s$ is the monochromatic sail probability on a uniform transversal block and uniform external centre, $e$ is the mean prediction error on the actual ordered pair of inputs, and $\overline\Delta$ is the mean within-state TV error from uniform readings on two distinct incident lines. Thus vanishing errors force $\Omega(M^3b^3)$ distinct monochromatic sails. A vanishing mass of exceptional tables may be changed first.

All $17,178$ allowed tables can occur together. In particular include the $135$ masks with three entries in one row or column that escaped [ternary joint §8](ternary-joint.md). No restriction on the names of the missing or the most frequent colours is imposed. The following proof replaces the stripe comparison and the elimination of exceptional sets in that note by a different finite certificate.

## 2. Analytic inputs and two linear lower bounds

Suppose (1) fails along a sequence. Use §§1–4 of [ternary pair kernels](ternary-pair-kernels.md) for arbitrary tables and [ternary missing §§5,6.1](ternary-missing.md). For individual tables write $M_d,N_d,B_d$ for the number of cells, occupied columns and occupied rows of colour $d$. For a pair of vertices $h,i$ in the limit space $(X,\mu)$ write $m_d,n_d$ for the means of $M_d,N_d$ and $r_d$ for the mean number of repeated columns. The table law is transposed on reversing the pair. For each colour the true-colour limiting subprobability $\nu_d$ is symmetric in three vertices and has every pair projection $(m_d/9)\mu^2$. Under the independent centre $h$ and this law on $i,j,k$,
$$
         r_d(h,i)>0\quad\Longrightarrow\quad n_d(h,j)+n_d(h,k)\le3        \tag{2}
$$
in all permutations, almost everywhere. In any positive set of vertices we can find a positive subset where almost every internal pair has at most one colour with $r_d=0$ in each direction.

For an individual table let $p_d=\min(M_d/2,N_d)$, and define
$$
 \begin{split}
 P_d(h)&=\int \mathbb E_{T\mid h,j}p_d(T)\,d\mu(j),\\
 W_d(h)&=\int m_d(h,j)(n_d(h,j)-3/2)\,d\mu(j),\qquad
 D_d(h)=\int m_d(h,j)\,d\mu(j).
 \end{split}
$$
Two comparisons in [ternary joint §3](ternary-joint.md) say, for $r_d(h,i)>0$,
$$
        P_d(h)\le\max(3/4,3-n_d(h,i))+\epsilon/2,\qquad
        W_d(h)\le3\epsilon/2,\qquad
        \epsilon=\|m_d(h,\cdot)-m_d(i,\cdot)\|_1 .                    \tag{3}
$$
They use (2), the two pair projections, and $m_d=n_d$ where $r_d=0$. They apply verbatim to the extra tables. For a useful restriction away from nearby rows, if $r_d(h,i)>0$ then
$$
             D_d(i)\le 5(5/2-P_d(h)).                                  \tag{4}
$$
Indeed $A(h,j)=\mathbb E_{T\mid h,j}p_d$ is at most $n_d(h,j)$ and at most $5/2$. Multiply $A(h,j)+A(h,k)\le3$ by tests of $h,i$ supported on $r_d(h,i)>0$. The pair laws give $\int m_d(i,j)(5/2-A(h,j))\,d\mu(j)\ge D_d(i)$. Use $m_d\le5$. No conditional independence of the three hits is needed.

For $w_d=N_d-M_d/2$, let $w^\circ$ denote its vector with the mean of the three coordinates subtracted. Define the following functions of a single table:
$$
 \begin{split}
 L &=3\sum_d N_d-27/2-\|w^\circ\|^2/2,\\
 Z_\beta(d)&=\beta(N_d-3/2)
          -\tfrac12\big(N_d-3/2-(M_d-\beta)/2\big)^2.
 \end{split}                                                          \tag{5}
$$
The row means of $L$ and $Z_\beta(d)$ are at most $\sum_d W_d$ and $W_d$ respectively. For $L$ use [ternary joint §4](ternary-joint.md), which only needs $\sum m_d=9$. For $Z_\beta$ apply Jensen to the negative square, then use
$$
  m(n-3/2)-\big[\beta(n-3/2)-\tfrac12(n-3/2-(m-\beta)/2)^2\big]
                   =\tfrac12(n-3/2+(m-\beta)/2)^2.
$$
This avoids treating a product of means as the mean of products.

## 3. Five types of vertices

A vertex with all $W_d\le0$ has type N. Almost every other vertex has exactly one colour $c$ with $W_c>0$. Indeed a positive set with two uniformly positive tests would, by separability of the rows and (3), have a positive subset with both repetitions zero almost everywhere inside, contradicting §2. For the other two colours write $a,b$ and put $E=P_a+P_b-2$.

If $E>0$, one of the partners has $P_a\le3/4$. Otherwise take a positive set with $W_c$, $E$ and both $P_a-3/4,P_b-3/4$ bounded below by a common $\gamma>0$. Take a positive subset with all three row distances below $\epsilon<\gamma/4$, then a positive subset with at most one zero in either orientation. By (3), $r_c=0$ in both orientations on almost every internal pair. Thus every supporting table there has $c$ a partial permutation. The other colours occur and have
$$
                      N_a+B_a+N_b+B_b\ge8 ,
$$
by the elementary partial-mask comparison or the finite check below. Both partner repetitions are positive in both directions. By (3) and the strict margins above $3/4$, the four partner column means on a pair sum to at most $12-2(2+\gamma)+2\epsilon<8$, impossible.

For $E>0$ name a qualifying partner $a$ measurably. Otherwise order the partners by their fixed names. Use the following types.

| | $P_c\le9/5$ | $P_c>9/5$ |
| --- | --- | --- |
| $E\le0$ | L | H |
| $E>0$ | A | B |

Call H and B high. If both endpoints are high with the same distinguished colour $c$, then $r_c=0$ in both directions. Indeed $D_c(i)\ge2P_c(i)>18/5$ whereas $5(5/2-P_c(h))<7/2$, contradicting (4) if a repetition occurs. Thus every supporting table on such a pair has $M_c=N_c=B_c$, which includes zero.

## 4. A finite pair certificate

Give each ordered pair with table $T$ the score from the type of its first endpoint, using that endpoint's choice of $c,a,b$. Put $e_T=p_a+p_b-2$. In particular the sign of $e_T$ need not be the sign of the row mean $E$.

| Type | $f_h(T)$ |
| --- | --- |
| N | $3L$ |
| L | $37e_T+28(p_c-9/5)$ |
| A | $23(p_a-3/4)+21(p_c-9/5)+7 Z_3(b)$ |
| H | $24e_T+4(Z_{5/2}(a)+Z_{5/2}(b))$ |
| B | $32(p_a-3/4)+9 Z_3(b)$ |

By §§2–3 each row mean is nonpositive. For the opposing lower bound put $K=5$ when neither endpoint is high and $K=-15/2$ when exactly one is high. With two high endpoints use $K=247/4$ if their distinguished colours agree and $K=-14$ otherwise. We claim pointwise
$$
                f_h(T)+f_i(T^\top)\ge K(h,i)+23/40.                     \tag{6}
$$
The finite inputs are the three by three tables with maximum count five, the endpoint types with their colour assignments, and just the partial permutation condition of §3 on high pairs with a common distinguished colour.

[Exact checker](check_ternary_five.py) enumerates all $3^9$ arrays, retains 17,178 and groups these by the 417 distinct records $(M_d,N_d,B_d)_{d=1}^3$. For each of the 19 possible endpoint assignments independently at both ends, it skips only the prohibited common high cases. It computes the scores by rational arithmetic and compares after multiplying by 40. There are 141,735 comparisons, or 5,852,958 with table multiplicity. The minima of 40 times the difference from $K$ are

| | N | L | A | H | B |
| --- | ---: | ---: | ---: | ---: | ---: |
| N | 120 | 144 | 88 | 60 | 50 |
| L | 144 | 48 | 27 | 54 | 159 |
| A | 88 | 27 | 26 | 53 | 23 |
| H | 60 | 54 | 53 | 60 | 45 |
| B | 50 | 159 | 23 | 45 | 40 |

The search for coefficients used floating-point linear programming. The proof uses only the displayed integers and the exact exhaustive check.

Write $v_d$ for the mass of high vertices of distinguished colour $d$ and $v=\sum v_d$. For two independent vertices,
$$
       \mathbb E K=5(1-v)^2-15v(1-v)-14v^2+(303/4)\sum_d v_d^2
             \ge 5(1-v-3v/2)^2\ge0.
$$
Here $-14+303/12=45/4$. Integrating (6) now contradicts the two nonpositive row means by transposition symmetry. This proves (1).

The $23/40$ margin applies to the pair certificate. The sail constant in (1) remains qualitative. The finite checker does not verify the two-hit limit, binary-line estimate or transfer from vanishing errors.

## 5. A limitation at six entries

Allow the $036$ table with three identical rows $(1,2,2)$ and its transpose, with a uniform permutation of colour names and equal probabilities for the orientations. Use this same distribution on every ordered pair. For each name the six possibilities have counts $0,3,6,0,3,6$, column numbers $0,1,2,0,3,3$ and repeated-column numbers $0,1,2,0,0,3$. Thus $m=3$, $n=3/2$, $r=1$. Taking $\nu_d=\mu^3/3$ gives the required projections. Every inequality (2) holds at equality and all $W_d$ vanish. In particular (2) and the absence of zero-repetition pairs alone cannot exclude this additional mixture. This is a feasible relaxed law. No realization by actual Latin lifts and no counterexample to the sail assertion follows.

