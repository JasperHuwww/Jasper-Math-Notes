# Two signed steps, adjacent swaps and a four-edge collision

[PROOF, working draft for audit] This extends the two-path comparison of the parallel Ramsey thread in [signed paths](ramsey/signed-paths.md). Here the movement graph is bipartite, and stability of a sign after several further moves is **not** assumed. In particular signs can have a common reversal invisible in one of the metrics. We keep the unknown factors and use the two expressions for the reversal of a three-letter list to cancel them.

## 1. Abstract hypotheses

Let $Y,T$ have size $n$ and $I$ have size comparable to $n$. For $i\in I$ let $\psi_i:Y\to T$ be a permutation, with signs
$$
     f_i(y)=a_i(\psi_i y).
$$
A letter traverses its edge from either side, with the same sign both ways. Words in this note are in **traversal order**. Write $s_v(i_1\cdots i_h)$ for the product of the signs on that path from $v\in Y\sqcup T$. Suppose the number of $i$ with $\psi_i y=t$ is bounded by an absolute constant for every $y,t$.

We may ignore a set of $o(n^r)$ exceptions in a test of $r$ free variables. Write $\simeq$ for distance tending to zero in probability, with respect to the stated metric. A sample in $r$ coordinates is called diffuse if its atom probabilities are $O(n^{-r})$. All the tests may be used on events of such samples without renormalization. Assume the following conditions.

1. The two-letter signs are skew on **both** sides, so
$$
           s_v(ij)=-s_v(ji)
 \tag{1}
$$
apart from $o(n^3)$ choices on each side.
2. On $T$ use a pseudometric $d$ such that $u\simeq v$ implies $a_m(u)=a_m(v)$ with probability $1-o(1)$ for an independent uniform index $m$. Put
$$
          p_i(t)=\psi_i^{-1}t,\qquad L_{ij}t=\psi_j p_i(t).
$$
For independent uniform $t,i,j$ we have $L_{ij}t\simeq L_{ji}t$.
3. For **any** joint law $t,t'$ with each marginal diffuse and $t\simeq t'$, and a fresh independent pair of uniform indices $i,j$, we have
$$
                  L_{ij}t\simeq L_{ij}t'.
 \tag{2}
$$

4. For independent uniform $y,i,j,l$, the two points $r=p_j(\psi_i y)$ and $s=p_i(\psi_j y)$ satisfy
$$
                        \psi_l r\simeq\psi_l s .
 \tag{4}
$$
This is separate from (2). In an attempted application of (2) to $L_{ij}t,L_{ji}t$ with $t=\psi_i y$, the outer move $L_{il}$ has a repeated index.

**Claim.** These conditions are incompatible. The result requires no lower bound for the distance between different points and no approximation by a finite group.

## 2. What is lost in a swap

For a uniform start and independent indices, an adjacent swap of the first two letters of a word has sign ratio $-1$ times the correction factor in the following table. Here $h$ counts letters **after** the swapped pair. The unspecified cases are not needed.

| start | $h=0$ | $h=1$ | $h=2$ | $h=3$ |
|---|---|---|---|---|
| $t\in T$ | $1$ | $1$ | $\tau_{ij}(t)$ | $\tau_{ij}(t)$ |
| $y\in Y$ | $1$ | $\sigma_{ij}(y)$ | $\sigma_{ij}(y)$ | |

The signs $\sigma,\tau$ are symmetric in $i,j$ and may be set to one for $i=j$. The table is used only for swaps of different **formal** indices, with $o(1)$ error. If the very same letter is in two positions being exchanged there is no sign change.

The first column is (1). For $t$ and one remaining letter the two endpoints $L_{ij}t,L_{ji}t$ are close, so the final sign agrees. It follows already that
$$
                     R_t(k,l,m)=s_t(klm)
$$
is alternating up to negligible exceptions. The other adjacent swap is (1) at $p_k(t)$, whose law is uniform given $k$.

For $t$ and two or three remaining letters, put $u=L_{ij}t,v=L_{ji}t$. For fresh $k,l,m$ we have
$$
 R_u(k,l,m)R_v(k,l,m)
     =s_u(kl)s_v(kl)\,a_m(L_{kl}u)a_m(L_{kl}v)
     =s_u(kl)s_v(kl)
 \tag{3}
$$
off negligible mass, by (2). The left hand side is symmetric in $k,l,m$ up to the same convention. Hence $s_u(kl)s_v(kl)$ agrees with $s_u(lm)s_v(lm)$ with probability tending to one. Repeat with a fourth index to see that two independent pairs give the same sign almost always. Conditional on $t,i,j$, take the majority sign as $\tau_{ij}(t)$, resolving ties by $+1$. The mean minority mass is bounded by the independent disagreement probability. Equation (3) gives the same correction for either length.

For $y$ take $r,s$ as in hypothesis 4. With (4), for fresh $k,l$ we have
$$
           s_r(kl)s_s(kl)=f_k(r)f_k(s)
$$
up to negligible errors. The left side is symmetric in $k,l$ by (1), so two independent $k$ give almost always the same sign on the right. This defines $\sigma_{ij}(y)$ by the same majority rule and proves the two needed entries. Thus the abstract claim uses conditions 1–4.

## 3. Two reversals of three positions

Start on $Y$ with four fresh letters $i,j,k,l$. Reverse the first three by the swaps of positions $12,23,12$, and by $23,12,23$. Both give the same final word. The three minus signs agree. Comparing the corrections gives
$$
                 \sigma_{ij}(y)\sigma_{jk}(y)=\sigma_{ik}(y).
 \tag{5}
$$
In fact swaps of positions 2 and 3 start on $T$ with one remaining letter, so have no correction. All tests are diffuse, since a fixed prefix acts by a permutation and the letter positions are independent.

Next start on $T$ with five fresh letters, the first three $i,j,k$. The same two expressions for the reversal give
$$
 \tau_{ij}(t)\tau_{jk}(t)\tau_{ik}(t)=
 \sigma_{ik}(p_j(t))\sigma_{jk}(p_i(t))\sigma_{ij}(p_k(t)).
 \tag{6}
$$
Here a swap of positions 2 and 3 starts on $Y$ with two further letters, so the corrections use the first letter **at that stage**. Both identities hold off $o(n^3)$ or $o(n^4)$ choices of the displayed arguments respectively. This follows by averaging over the unused final letters.

## 4. An exact collision

Sample $t,a,b,c,d$ uniformly over
$$
                    L_{ab}t=L_{cd}t.
 \tag{7}
$$
There are $\Omega(n^4)$ choices by Cauchy–Schwarz over endpoints at each $t$, and $O(n^4)$ by the bounded number of possibilities for the last letter. The starting point and any three of the four letters have a diffuse joint law, since one can invert a prescribed step and recover the other index up to bounded multiplicity. In particular coincidences of distinct formal indices cost $o(1)$. Write
$$
                  Q(z)=s_z(ab)s_z(cd),\qquad \varepsilon=Q(t).
$$
For fresh independent letters $i,j$, compare $abij$ to $ijab$ by
$$
     abij,\quad aibj,\quad iabj,\quad iajb,\quad ijab.
$$
The four successive corrections are
$$
       \sigma_{bi}(p_a),\quad\tau_{ai}(t),\quad1,\quad\sigma_{aj}(p_i)
$$
where $p_l=p_l(t)$. The same computation applies to $cd$. The two initial words $abij,cdij$ have sign product $\varepsilon$ by the exact equality of the endpoints before $ij$. Cancelling the common prefix signs on $ijab,ijcd$ and using (5) gives
$$
 Q(L_{ij}t)=\varepsilon\,
 \sigma_{bi}(p_a)\sigma_{di}(p_c)
 \tau_{ai}(t)\tau_{ci}(t)\sigma_{ac}(p_i).
 \tag{8}
$$

Now take $i=a$ and a fresh letter $k$ instead of $j$. For $ab ak$ the second swap is literally an exchange of the same two copies of $a$, so it has sign $+1$ instead of $-1$. The other three swaps keep their displayed corrections. The first uses $p_a,a,b,k$, a diffuse tuple since $t,a,b,k$ is diffuse. The third is a bare swap at a point obtained from $t$ by a permutation, and the last uses $p_a,a,k,b$, again diffuse. The other word uses $t,c,d,a,k$, which is diffuse. We get
$$
 Q(L_{ak}t)=-\varepsilon\,
 \sigma_{ba}(p_a)\sigma_{da}(p_c)
 \tau_{ca}(t)\sigma_{ac}(p_a).
 \tag{9}
$$
These computations do not require any value of a correction on a repeated pair of letters.

For a common endpoint $L_{ij}t=L_{ak}t$ we can compare (8) and (9). The corrections in their product reduce by (5) to
$$
 \sigma_{ic}(p_a)\sigma_{ia}(p_c)\sigma_{ac}(p_i)
 \tau_{ai}(t)\tau_{ci}(t)\tau_{ca}(t).
$$
They multiply to **one** by (6) at $a,i,c$. Thus the two values of $Q$ have opposite signs at the same point.

## 5. Sampling the common endpoint

Here the collision count in [signed paths §4](ramsey/signed-paths.md) applies in bipartite form. Let $B(t,y)$ indicate that at least one $p_i(t)=y$. A fixed $t,p_a$ admits at least
$$
                 \sum_{y,z} B(t,y)B(z,y)B(z,p_a)
$$
triples $i,j,k$ with $L_{ij}t=L_{ak}t$. For the subgraph of edges with fewer than $\eta n^2$ such paths, if there are $m$ edges then $m^4/n^4\le m\eta n^2$ by counting four-cycles with repetition in the subgraph. Hence $m\le\eta^{1/3}n^2$. The pair $t,p_a$ is diffuse by the index bound. Taking $\eta$ small ensures the required triples have total mean count $\Omega(n^2)$.

Count the triples with weight $n^{-2}$ each, without conditioning. The marginal of $i,j$ is bounded by $O(n^{-2})$ conditionally on the entire sample of (7), by recovery of $k$ up to bounded multiplicity. Likewise that of $k$ is $O(n^{-1})$ by fixing $i$ and recovering $j$. The errors of (8) and (9) still cost $o(1)$. For (5) at $p_a$ on the letters $b,i,a$ and at $p_c$ on $d,i,a$, the required marginals follow by recovery from $t,a,b,c,d$ with just three letters used at a time. For (6) the law of $t,a,i,c$ is diffuse. The contradiction of §4 therefore occurs on positive mass. This proves the claim.
