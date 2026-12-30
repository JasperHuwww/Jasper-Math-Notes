# One row part suffices: removing all host regularity from Theorem Q

[PROOF, local draft] 2026-12-27. This strengthens the proposed Theorem Q′ in [structure-randomness.md](structure-randomness.md), §6.3. See [theorem-Q.md](theorem-Q.md) for the original argument. The key is to constrain only the two row variables. The columns and the common symbol are left unrestricted.

## Statement

Let $L$ be a Latin square of order $n$. Write $e_a(s)$ for the column of $s$ in row $a$, and put $c=e_b(s),d=e_a(s)$ in the sum
$$
N(f,g,h,k)=\sum_{a,b,s} f(a,c)g(b,c)h(a,d)k(b,d).
$$
Use unnormalized sums for the cut norm (maximum absolute rectangle sum). Suppose for real functions bounded in absolute value by one we have
$$
|N(f,g,h,k)|/n^3\le \omega(\|f\|_{\rm cut}/n^2)+\eta
\tag{C}
$$
where $\omega$ is increasing and tends to zero at zero. Swapping $a,b$ interchanges $f,k$ and $g,h$. The same statement thus applies to slot four. In fact only $g=h=1_{S\cap(X\times C_{\rm col})}$ and $0\le k\le1$ will be used.

For each $\kappa>0$ and each such $\omega$ there exist $c_*,\eta_*>0$ such that if $\eta\le\eta_*$, every $S$ of density at least $\kappa$ satisfies $N(1_S,1_S,1_S,1_S)\ge c_* n^3$. For large $n$ at most $n^2$ of the ordered tuples are trivial. Hypothesis (H) suffices for (C) by Lemmas 2 and 3(a) of Theorem Q with $\omega(t)=\Gamma_0(4t)^{1/8}$ and additive error $\eta_H^{1/8}$ for real unit-bounded functions.

## Proof

Let $F=1_S$, $b=\kappa/2$ and $\delta=\kappa b^4/64$. Choose a decreasing positive $\epsilon(m)$ so small that
$$
2\omega(\epsilon(m))\le (b^4/8)(\kappa/(4m))^2.
$$
Build nested row partitions starting with the trivial partition. For each row partition $\mathcal P$ use the function $P$ which averages $F$ over the row part **at each individual column**. Equivalently project onto the subspace measurable with respect to the row partition and the whole column coordinate.

Starting with $m$ parts, if the cut norm of the residual exceeds $\epsilon(m)n^2$, split each row part by the row side of a witnessing rectangle. The new subspace contains that rectangle's indicator. By orthogonal projection the normalized squared norm of the average increases by at least $\epsilon(m)^2$. Repeat at this fixed tolerance to obtain a refinement with at most $m\,2^{\lceil\epsilon(m)^{-2}\rceil}$ parts and small residual. Use the resulting partition as the next starting partition. Since the normalized energy is at most one, within $\lfloor\delta^{-2}\rfloor+1$ stages there is a start/end pair with averages $P,P'$ such that
$$
\|P'-P\|_2^2\le\delta^2 n^2,\qquad
\|F-P'\|_{\rm cut}\le \epsilon(m)n^2.
$$
Here $m\le M(\kappa,\omega)$ is the number of starting parts at that stage, bounded by the displayed recursion. Both averages take values in $[0,1]$.

Write $1_X$ for a row mask and $F_X=1_X F$. Restrict the count to $a,b$ in the same starting part $X$. Replacing the two diagonal inputs $F_X$ by $1_X P'$ costs in total at most $2m(\omega(\epsilon(m))+\eta)n^3$ by telescoping. For the estimate below it is preferable to use this bound **per part**, namely $2(\omega(\epsilon(m))+\eta)n^3$. Row masking never increases the cut norm.

For a fixed $X$, replacing both $1_X P'$ by $1_X P$ now costs at most
$$
2|X|\sum_{a\in X,c}|P'-P|(a,c).
$$
Indeed for a prescribed diagonal cell $(a,c)$ there are exactly $|X|$ choices of $b\in X$, and $s=L(b,c)$ then determines $d$. This is precisely where a second mask on columns would introduce a nonconstant multiplicity.

Select a part $X$ with
$$
|X|\ge\kappa n/(4m),\qquad
\sum F_X\ge b |X|n,\qquad
\sum_{a\in X,c}|P'-P|(a,c)\le (b^4/8)|X|n .
$$
Indeed small parts carry at most $\kappa n^2/4$ cells, low-density parts carry at most $\kappa n^2/2$ marked cells, and parts violating the last inequality carry at most $8\delta n^2/b^4=\kappa n^2/8$ cells by Cauchy–Schwarz. A part remains.

On $X$ write $P(a,c)=p_X(c)$. The restricted count with both replacements is exactly
$$
\sum_s\left(\sum_{a\in X} F(a,e_a(s))\,p_X(e_a(s))\right)^2
\ \ge\ \frac1n\left(|X|\sum_c p_X(c)^2\right)^2
\ \ge\ b^4 |X|^2 n.
$$
The equality holds because $p_X(c)$ can be moved to the antidiagonal cell in its own column. It uses no equidistribution of symbols whatsoever.

Take $2\eta_*\le (b^4/8)(\kappa/(4M))^2$. The cut errors and the averaging error are each at most $b^4|X|^2 n/4$. The original count on $X$ is at least $b^4|X|^2n/2$, proving the statement with $c_*=(b^4/2)(\kappa/(4M))^2$.

## Scope

This proves (H) $\Rightarrow$ supersaturation in **any** sequence of Latin squares with a common modulus and vanishing additive error. Neither (Q) nor the upper-regularity assumption (U) is needed. There is still a genuine inverse problem: (C) fails, for example, on abelian tables with suitable phases. The result does not imply BES(7,4) in arbitrary hosts by itself.
