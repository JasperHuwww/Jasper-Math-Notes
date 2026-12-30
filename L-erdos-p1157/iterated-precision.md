# Reusing the same fine chart for successive ball tests

[PROOF, provisional hand proof using the local group criterion] We improve the loss in [ball stabilizers (7)](ball-stabilizers.md) from a squared logarithm to $4^{\log^* b}$. All logarithms in $\log^*$ are base two, and $\log^* x$ is zero for $x\le1$ and otherwise the number of logarithms required to reach a value at most one. Parameters are fixed before the Latin order tends to infinity.

## 1. Composition of the comparisons

Use the hypotheses and notation of ball stabilizers §3, including $M_q,A_\epsilon$ and the quantitative alternative for $N$. Put $C=1000\cdot6000^2$. Take any fixed finite sequence of positive integers $m_1,\ldots,m_J$ and define
$$
      q_0=4\epsilon,\qquad
      q_j=(4\cdot 2^{m_j}+1)(q_{j-1}+C m_j^2\epsilon),\qquad
      M=\sum_j m_j .
$$
If $q_J\le 1/8$, then uniformly over three-part boxes $P$,
$$
          2^M |A_\epsilon\cap P|
                       \le |M_{q_J}\cap P|+o(n^2).               \tag{1}
$$
This holds at quadratic count, and also under $N<n^2\exp(c\sqrt{\log n})$ for a sufficiently small absolute $c>0$.

To see this, take the normalized set $R_0$ of rows from a positive-density mark of $A_\epsilon$ and use the same $B,R_0$ throughout. All original covers through $2p_{\max}+1$ are valid, where $p_j=6000m_j$ and $p_{\max}=\max_j p_j$. Indeed the cover radii through $2p_j+1$ are at most $48(2p_j+1)\epsilon$ and $1000p_j^2\epsilon\le q_j/9$. Require the two auxiliary covers in ball stabilizers §3 at each $p_j$, with fixed common probe lists and target. They exist for the box application and the energy application.

At step $j$ use
$$
    w_j=q_{j-1}+C m_j^2\epsilon,\quad a_j=2w_j,\quad L_j=2^{m_j}.
$$
The local kernel of ball stabilizers §1 with $a_j$ would include the required errors $6\epsilon$ and $2\cdot48(2p_j+1)\epsilon$, and its diameter bound $2L_j a_j$ is less than $q_j\le1/8$. Thus it is excluded on every positive-density subset $T\subset R_0$ by the **original** fine chart, exactly as in §3 there. The assumed upper bound on $N$ only concerns the original real cells. In particular the proof never needs the set $M_{q_{j-1}}$ to contain a positive proportion of real cells in each box reached during the iteration.

With the current lower test radius $q_{j-1}$, the empirical cost of $p_j$ moves is at most
$$
       p_j(4\cdot48(2p_j+1)+292)\epsilon\le C m_j^2\epsilon .
$$
The first case of the finite alternative gives $L_j$ shifts mutually separated by more than $2w_j$, of norms at most $2L_j a_j$. All successful target labels from two shifts would have distance at most $2q_j<1$. Summing the disjoint hits gives (6) of ball stabilizers at radii $q_{j-1},q_j$. In its notation,
$$
     \mathbb E_l(2^{m_j} F_{q_{j-1}}(l)-F_{q_j}(l))_+=o(1).
$$
The empirical samples, shifts and set $T$ are allowed to change from step to step. The entire statement after averaging only involves the original probes and the two radii. Multiply each estimate by $2^{m_{j+1}+\cdots+m_J}$ and add. These factors are fixed as $n$ tends to infinity. This gives
$$
               \mathbb E_l(2^M F_{4\epsilon}(l)-F_{q_J}(l))_+=o(1).
                                                                    \tag{2}
$$
The same inequality with lower radius $\epsilon$ follows by monotonicity. Use the original box argument of [chart expansion §3](chart-expansion.md) once, with amplification $2^M$, to obtain (1). Namely extract $R_0$ from the fine actual cells on rows having positive linear excess, retain the symbol list meeting enough of these rows, and apply (2) to that pair of probe sets with the original target labels. The row-quotient energy estimate in chart expansion §5 similarly uses (2) just once.

## 2. A schedule for a prescribed amplification

Let $M\ge1$ be an arbitrary integer. Use the sequence
$$
         h_1=32,\qquad h_{j+1}=2^{\lfloor h_j/4\rfloor}.
$$
Take the shortest prefix of total at least $M$, reducing only its last term to give total exactly $M$. Write this list as $m_1,\ldots,m_J$. Then
$$
             J\le1+\log^* M,\qquad
             q_J\le 4096\, C\,4^J 2^M\epsilon .                   \tag{3}
$$
For the first inequality start $E_1=4$ and $E_{j+1}=2^{E_j}$. Inductively $h_j\ge8 E_j$, since $2^{2E_j}\ge8 E_{j+1}$. These tower heights suffice for the stated bound.

For the second, the first step has
$$
       \frac{q_1}{4\cdot2^{m_1}\epsilon}
           \le (1+1/8)(4+1024C)< 1200 C.
$$
For $j\ge2$,
$$
  \frac{C m_j^2\epsilon}{q_{j-1}}
            \le \frac{2^{m_{j-1}/2}}{4\cdot2^{m_{j-1}}}
            =2^{-2-m_{j-1}/2}.
$$
Each factor $q_j/(4\cdot2^{m_j}q_{j-1})$ is therefore at most
$(1+2^{-2-m_j})(1+2^{-2-m_{j-1}/2})$. The previous terms $m_i$ for $i<J$ are distinct integers at least $32$. The last one is at least one. Summing the two error sequences costs less than $1/4$, even with a repeated final term. The product is at most $\exp(1/4)<2$. This proves (3) with room.

## 3. Tolerance, density and collision budgets

It suffices in (1) to take $\epsilon\le 1/b(M)$ where
$$
        b(M)=2^{15} C\, 4^{1+\log^* M}2^M.                       \tag{4}
$$
This tolerance applies to the quantitative four-edge conclusion at relative density $\delta$ for $M$ least with $2^M>1/\delta$, since then the amplified relative density exceeds one. In particular a sufficient tolerance is of order
$$
                       \delta\, 4^{-\log^*(1/\delta)}
$$
up to absolute factors. At $N=O(n^2)$ and precision $1/b$, the relative density in the order limit on any rectangle of fixed positive area is
$$
                         O\big(4^{\log^* b}/b\big).               \tag{5}
$$
Indeed, for large $b$ take $M$ maximal with $b(M)\le b$. Apply (1) and use $b<b(M+1)$ and $M+1\le b$. This inversion takes $n$ to infinity first.

For the free-group test take $M$ least with $2^M>2/\delta$. On a rectangle $U\times V$ of fixed positive area and relative density at least $\delta$, there are at least $\delta|U||V|/(2 b(M))$ cell-disjoint witnesses of a same-part generator collision of area at most $b(M)$, for large $n$ at quadratic count. This follows by the same iterative deletion as [chart expansion §4](chart-expansion.md). In particular $b(M)=O(4^{\log^*(1/\delta)}/\delta)$. The exact recurrence in §1 can be used instead when the constants matter.

[Scope] The loss in (5) tends to infinity very slowly. This argument does not prove a bound by a constant times $1/b$. Fixed density at any one precision has to be compared with the threshold **at that precision**. The density supplied by Gowers–Long 1.9 can be far below what the criterion requires.

## 4. Checks and subsequent improvement

[DATA] [Checks](code/check_codex_linear_tolerance.py) include 806 schedules up to $M=100000$, using integer tower comparisons. The stepwise argument is superseded for the asymptotic tolerance by [linear tolerance](linear-tolerance.md), which instead permits a fresh start at the current scale using all the initial probes.
