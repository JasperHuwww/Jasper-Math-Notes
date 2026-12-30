# Reversal obstructions at the bottom of the normalized spectrum

[PROOF, provisional hand proof] This uses the compact contribution from [signed six §3](signed-six-spectrum.md) and the walk convention of [odd spectrum §2](odd-spectrum.md). It controls the negative spectrum arbitrarily close to $-1$ after normalizing by actual degree. The criterion on the spectrum is additional.

## 1. Statement

Let $E$ be partial Latin on three parts $X,Y,Z$ of order $n$, with at least $\delta n^2$ cells. In the notation of signed six take
$$
 \Gamma((a,b),(r,s))=n^{-1}1_{\{P_b r=P_s a\}},\qquad
 D=\Gamma1,\qquad P=D^{-1}\Gamma .
$$
Here $P_b$ is the matching $X\to Z$ at label $b\in Y$. The two cells must be defined. Use $P=0$ on isolated vertices and the stationary **subprobability** $\pi(v)=D(v)/n^2$ on the grid $X\times Y$. All eigenvalues of $P$ below are in $L^2(\pi)$, or equivalently those of $D^{-1/2}\Gamma D^{-1/2}$ off the isolated vertices. Let $G$ denote the actual $XZ$ projection and $\sigma_i(G)=s_i(G/n)$ its normalized singular values. Let $K_j$ denote the simultaneous-definition probability for a word of $j$ independent symbols and its reverse from a common uniform row. The count includes coincident endpoints.

Suppose $K_j\to0$ for every fixed odd $j\ge3$. Pass to any subsequence along which every fixed $\sigma_i(G)^2$ converges. For $0<\epsilon<1$ put
$$
        r(\epsilon)=\#\{\lambda(P)\le-1+\epsilon\}.
$$
Then for some $c>0$ depending on the limiting profile and density, for **every** fixed $\epsilon>0$ in this interval and fixed $k$,
$$
      r(\epsilon)\to\infty,\qquad
      \liminf_n\sum_{k<i\le r(\epsilon)}\sigma_i(G)^2\ \ge\ c .     \tag{1}
$$
In particular the lower bound is independent of the width of the spectral interval. The same holds for the transposed formulation if its corresponding odd counts vanish.

Thus under a subcubic box direction, all sufficiently large fixed odd $j$ give $\Omega_j(n^{j+1})$ distinct integer relation supports as in [odd spectrum §1](odd-spectrum.md) if
$$
  \lim_{\epsilon\downarrow0}\lim_{k\to\infty}\limsup_n
           \sum_{k<i\le r(\epsilon)}\sigma_i(G)^2=0 .              \tag{2}
$$
This includes any uniform gap above $-1$ after allowing boundedly many exceptions. It also allows unbounded numbers of eigenvalues arbitrarily close to $-1$. There is no claim of a bound at a prescribed small $j$ from (2) alone.

## 2. Integrating low degrees

Write $F$ for the $XY$ projection. Use the lifts
$$
      B_p(U)(a,b)=F(p,b)U(a,P_b p),\qquad f_p=B_p(G).
$$
They satisfy $\mathbb E_p f_p(v)=D(v)$ and $0\le f_p\le1$. For a fixed odd $l\ge1$ put
$$
          Q_l(U)=\mathbb E_p\langle B_p(U),P^l B_p(U)\rangle_\pi .
$$
For each $0<t<1$,
$$
                0\le Q_l(G)\le(l+1)t+t^{1-l}K_{l+2}.             \tag{3}
$$
Indeed the unweighted grid path expression for $K_{l+2}$ is (in uniform inner product) $\mathbb E_p\langle f_p,\Gamma^l f_p\rangle$. Under the stationary law any visit to $D<t$ costs at most $(l+1)t$. Else the ratio of path masses is the product of inverse degrees on the $l-1$ inner positions. Consequently $Q_l(G)=o(1)$ for every fixed odd $l$.

Let $H_k$ be the first $k$ terms of a singular expansion of $G$, $R_k=G-H_k$ and $V_k$ the entrywise clipping of $H_k$ to $[0,1]$. By [signed six §3](signed-six-spectrum.md), on the chosen subsequence
$$
 \lim_{k\to\infty}\limsup_n \|V_k-H_k\|_2=0,\qquad
 \liminf_{k\to\infty}\liminf_n Q_1(H_k)\ge b>0.                   \tag{4}
$$
Here the matrix norm is uniform probability $L^2$, and $Q_1$ is exactly the original unnormalized one-move quadratic form since $\pi P$ cancels the inverse degree. For every odd $l=2a+1$, fixed or varying, nonnegative clipping gives
$$
        Q_l(V_k)\ge Q_1(V_k)^2 .                                 \tag{5}
$$
Indeed put $h=B_p(V_k)$ and $u=h\,Ph$ pointwise. Then $0\le u\le h,Ph$ and
$$
   \langle Ph,P^{2a}h\rangle_\pi\ge\|P^a u\|_\pi^2
             \ge \left(\int u\,d\pi\right)^2 .
$$
Use stationarity and $\pi(1)\le1$, then average over $p$. As lifting is a contraction in averaged squared norm even for the full uniform grid, the cost of clipping back in $Q_l$ is at most $2\|V_k-H_k\|_2$. Thus the iterated lower limit for the head is at least $b^2$ independently of $l$.

## 3. Separating the singular head after normalization

For each fixed $l$,
$$
       \lim_{k\to\infty}\limsup_n
       |\mathbb E_p\langle B_p(H_k),P^l B_p(R_k)\rangle_\pi|=0.     \tag{6}
$$
Small grid degrees obstruct treating $D^{-1}$ as a bounded multiplier. To avoid them, fix an integer $m$ and put
$$
         L_m=\left(\sum_{i=0}^{m-1}(1-D)^i\right)\Gamma
                     =(1-(1-D)^m)P
$$
with pointwise multipliers. On the right $(1-D)^m$ is the pointwise power of $1-D$. Entrywise $0\le L_m^l\le P^l$, and $L_m$ contracts $L^2(\pi)$ by domination. For bounded inputs of absolute value at most one the change from $P^l$ to $L_m^l$ in a pairing costs at most
$$
       l\int (1-D)^m\,d\pi \ \le\ l/(m+1).
$$
This follows by telescoping the product on stationary paths. Use $V_k,G-V_k$ to apply this estimate, at iterated vanishing cost by (4) and the two contractions.

For fixed $m,l$ the action of $D L_m^l$ on matrix inputs has bounded operator norm for the normalized matrix operator norm, uniformly in $n$. Indeed $\Gamma$ averages transposition and left and right partial permutations. The Schur multiplier $D(a,b)=\mathbb E_z G(a,z)1_{\{z\in B_b\}}$ averages separated products bounded by one, so multiplication by $1-D$ has norm at most two. The finite polynomial therefore costs at most $(2^m-1)^l$. For each $p$ the normalized nuclear norm of $B_p(H_k)$ is at most $\sqrt k$ and the normalized matrix operator norm of $B_p(R_k)$ at most $\sigma_{k+1}(G)$. The mixed pairing with $L_m^l$ thus costs at most
$$
              (2^m-1)^l\sqrt k\,\sigma_{k+1}(G).
$$
The iterated upper limit is zero by monotone summability of the limiting squared singular values. First keep $m,l$ fixed, then increase $m$. This proves (6).

## 4. A necessary near-bipartite sector

Let $Q_-$ project onto the spectral interval $[-1,-1+\epsilon]$ of $P$. The preceding lower bound for the head, (3) and (6) imply
$$
 \liminf_{k\to\infty}\liminf_n
          \mathbb E_p\|Q_- B_p(R_k)\|_\pi^2
       \ \ge\ b^2-(1-\epsilon)^l
$$
for every fixed odd $l$. Indeed the rest of the negative spectrum costs at most $(1-\epsilon)^l$ in the tail pairing, and the positive spectrum can be dropped. Let $l$ increase after these limits.

For each $k,n$ the left-hand energy before taking limits is at most $\sum_{i\le r(\epsilon)}\sigma_{k+i}(G)^2$. This is the lift estimate [signed six (7)](signed-six-spectrum.md) followed by multiplication by $\sqrt D$ on the grid, a contraction. Hence $r(\epsilon)$ must diverge, since a bounded count would give a bound of $r(\epsilon)/(k+1)$ on a subsequence. For each fixed large $k$, terms at indices past $r(\epsilon)$ cost at most $k/(r(\epsilon)+1)$. Monotonicity then gives (1), for example with $c=b^2/2$.

For (2), a failing sequence for arbitrarily large fixed odd lengths would give a further subsequence where all fixed odd probabilities vanish by [odd spectrum (7)](odd-spectrum.md), since the equal-output contribution is negligible by grid transfer. Extract the fixed singular profile and apply (1). All steps through (1) use only vanishing of the simultaneous-definition probabilities, without any box assumption.

[DATA] [Finite checks](code/check_codex_stationary_reversals.py) cover (3), (5), the geometric approximation in §3 and the degree-weighted Ky Fan comparison on 90 small boards, including 597 isolated positions. The spectral checks are numerical. The path estimates use exact arithmetic.

[Further direction](ternary-reversals.md). Simultaneous vanishing at every fixed odd length has an equivalent description using signs with zero allowed.
