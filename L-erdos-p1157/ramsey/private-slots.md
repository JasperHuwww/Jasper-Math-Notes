# Conditional colour laws on selected slots

[Proof, provisional, priority independent review]

## 1. Sufficient hypothesis

Use the binary projective bases, point fibres, selected Latin tables and external sum rule (1) of [slot palettes](slot-palettes.md). Allow any finite abelian slot group $G$. No homomorphisms are required in the private data. A colour can use the full selected profile of its block. For each pair of input positions $x,y$ on a line with third position $h$, let $P_x,P_y$ denote their private data. Impose just the following restriction, with a different function allowed at every pair and colour $c$:
$$
 \Pr(c\mid P_x,P_y,\; Y_x(h)-Y_y(h)=t)=q_{x,y,c}(t)
 \quad\text{for all private inputs and }t\in G.                 \tag{1}
$$
This is a statement about the fraction of the $|G|^3$ selected slot inputs with the prescribed difference. Pair-dependent translations of both raw letters by the same element preserve the hypothesis. One may also first normalize $Y_p(w)$ by adding arbitrary functions of $p,w,P_p$ to each slot, absorbing the three translations at an external index in the offset. Use the same normalization on all lines and then check (1).

**Claim.** With at most 15 colours there are $\Omega(M^3b^3)$ monochromatic four-block sets on at most seven actual points. The constant is absolute. This includes arbitrary colour functions of the four raw letters
$$
          Y_x(y),\quad Y_y(x),\quad Y_x(h),\quad Y_y(h)
$$
when no private data are used in giving the answer from each pair. The two directed letters may undergo arbitrary permutations depending on the input private data, and the last two may be shifted together by any function of those data. More generally the colour table at fixed private data and fixed difference may undergo any permutation of the whole conditional input space. In every case answers from the three pairs must agree on each block. With no private data this covers all selected colours.

## 2. Supports depending on the input private data

The conditioned colour frequency given any input private pair is the ordinary frequency, by summing (1) over $t$. Thus for a block conditioned to have an active colour the private data on each pair of vertices are independent uniform. This argument uses the colour hypothesis for **each** generating pair.

Take $\delta,\gamma,\theta$ as in [four lift spectrum §1](four-lift-spectrum.md), and define activity as before. Use the difference support $T_{x,y}=\{t:q_{x,y,c}(t)\ge\theta\}$ for an active colour. Form each directed support $S_{x,y}(P_x,P_y)$ for the raw value $Y_x(y)$ using the conditional probability of colour at that value **and** those two private data, again with threshold $\theta$. All three measures are at least $\gamma-\theta$ for every private pair. Each nonheavy event in its own colour costs at most $\theta$ given the private pair.

Record on a line, for each input pair in role notation, activity and the following two flags for each active colour, with separate flags for the two directions:
$$
\begin{array}{ll}
 (a)&\Pr_{P_x,P_y}\{|S_{x,y}(P_x,P_y)|_G>0.51\}\ge\eta,
                       \qquad\eta=1/60,\\
 (b)& |T_{x,y}|_G>1/3-\delta .
\end{array}
$$
For each pair one of its flags must be set. If all (a) flags fail, a union bound over the at most 30 directions with colour gives a private pair for which no directed support is large. Apply the rectangle argument of [slot palettes §2](slot-palettes.md) at this fixed pair. The two directed raw letters and the difference are independent uniform, and the same bounds on lost inputs hold conditionally. Hence some (b) flag is set.

## 3. Sails sharing the same private centre

Choose a homogeneous nine-space as in [four lift spectrum §1](four-lift-spectrum.md), with all ordered tests small, under a putative subcubic sequence. If flag (a) holds, choose $h$ in the target role throughout. On every one of the $d=255$ spokes choose the source $p_i$ in the indicated role. For fixed centre private data $v$ write
$$
          e_i(v)=\Pr_{P_{p_i}}\{|S_{p_i,h}(P_{p_i},v)|_G>0.51\}.
$$
Each has mean at least $\eta$. By Jensen and $e_i^2\le e_i$, the average over different ordered spokes of $\mathbb E_v e_i(v)e_j(v)$ is at least
$$
                          \frac{\eta(d\eta-1)}{d-1}>0.           \tag{2}
$$
Indeed, for $s=\mathbb E_v\sum_i e_i(v)\ge d\eta$ the sum over distinct ordered pairs is at least $s^2-s$.

Fix a pair achieving this and use the transversal $B=\{p_i,p_j,p_i+p_j\}$. Sample a block on $B$ of the common colour and a separate centre. The first two hit private data are independent uniform even after the colour condition. Hence with probability at least (2) both desired supports are large. The third is always of measure at least $\gamma-\theta$. Given the selected profile on $B$ and the private centre, the three raw letters at $h$ sum to the offset with uniform law subject to this sum. Thus the chance of hitting all three supports on the large event is at least $0.02(\gamma-\theta)$.

For the conditional success on each spoke at a heavy raw letter the other three raw letters are required to be uniform. They are $Y_h(p),Y_h(p+h),Y_p(p+h)$ at the hit $p$. The first two come from the separate centre and all six centre addresses are distinct. The third uses a group external to $B$ at the distinct address $p+h$, with only this one entry used. Consequently all nine letters are independent uniform given the profiles and the three values at $h$. The sail probability is at least the constant in (2) times $0.02\gamma(\gamma-\theta)\theta^3$, contradicting the small tests. Unlike the three-letter case one must not freeze the whole external part of the transversal before this step.

## 4. Crosses keeping both raw letters

For flag (b) the supports are independent of the private data. Use the two-block angle law in [slot palettes §4](slot-palettes.md). For leaves $x,y$ on the first block, $u=x+h,v=y+h$ on the second and pivot $z$, put
$$
  a=Y_x(h),\quad b'=Y_u(h),\quad c'=Y_y(h),\quad d'=Y_v(h),
             \qquad s=Y_z(h).
$$
Given the two selected profiles, $a,b',s$ are independent uniform, and
$$
             c'=\beta_1-s-a,\qquad d'=\beta_2-s-b'
$$
for the two offsets $\beta_1,\beta_2$. Conditional on $t=a-b'$, the two letters $a,c'$ are independent uniform, by the bijection from $(a,s)$. The raw pairs $(a,b')$ and $(c',d')$ are therefore independent uniform given their individual differences $t$ and $\beta_1-\beta_2-t$. Reversing either pair just reverses its difference. The four directed raw letters are likewise independent uniform conditionally and independent of these pairs, by the external address check in slot palettes §4. In particular **do not condition on the actual pivot slot at $h$** for the independence of the two raw pairs.

This proves (5) there for the new support and every orientation. The bound is used under the angle law before conditioning on a third colour. The common profile marginals and the conditional projection identity in [four lift spectrum §2](four-lift-spectrum.md) use only the constancy of colour frequency under input private conditioning and disjoint selected slot addresses. Both hold here. Sections 1 and 3–6 of that note therefore apply without change. This proves §1.

Condition (1) remains a substantive assumption in the presence of arbitrary private data. The argument does not give a 15-colour result for arbitrary observations of a transversal table.
