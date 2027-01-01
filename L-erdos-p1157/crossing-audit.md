# Local checks on the Round 7 return and rank arguments

[PROOF, provisional hand checks] Read [audit synthesis §§1–2](audits/codex/round7-synthesis.md) with [the completion convention](literature/round7/04-original-arms.md). The arguments here use the combinatorial definitions in those files. In particular we count unordered sets of four actual triples with union of size at most seven.

## 1. Recovering a short return

Index the $M$ entries by $p$. Set $q=Xp=b_Z b_Y^{-1}p$, $u=Yq=b_X b_Y^{-1}p$, so $T=YX$ moves $p$ to the next arm at its label by the chosen three-cycle (up to choice of direction). A good intermediate $q$ is the actual cell at the row of $p$ and column of $u$. In particular $p,q,u$ are distinct. A good transposition of $X$ at row $x$ with entries $(x,y,s),(x,v,t)$ requires $A$ entries $(x,v,s),(x,y,t)$. This forces actual completions $(x',v,s),(x'',y,t)$.

If $x'\ne x''$, the four-set has part sizes $(3,2,2)$, and the doubled row specifies both original entries of the transposition. A transposition of $Y$ would give sizes $(2,3,2)$. If $x'=x''$, the same four-set can arise again only via the other row or one of its two columns. At $(x',y)$ and $(x',v)$ the returned symbols that a second transposition would need are $s$ and $t$ respectively. Even one of these puts a two-cycle in the permutation $M_s^{-1}A_s$ or $M_t^{-1}A_t$ on the two rows. A column transposition requires at least one of them. This proves injectivity, and the argument with $X,Y$ interchanged starts from the other orientation. Only exclusion of label transpositions is needed for injectivity.

For the charge, a fixed step consumes a bad intermediate. If $p=q$, the $Y$ step out of $q$ changes column and its inverse changes column as well. If the inverse occurs as a $Y$ step it is necessarily bad, and unless its accompanying $X$ step is nonfixed, $T$ would swap the two points. For $q=u$ use $T^{-1}=X^{-1}Y^{-1}$ and reverse the steps. Thus every nongood transposition can be charged to one of the bad intermediates with no fixed step, at most twice each. Since a bad intermediate supports at most one fixed step, $2f_1+f_2-g\le 2r$ orbitwise. The permutation identity $3\chi+L=2f_1+f_2$ proves (B) of the audit. The check does not require bad intermediate assignments to respect any vertex name.

## 2. Scope of the cycle conclusion

For any putative good simple row cycle of length $\ell$, consecutive cells specify the row, the first cell's old symbol, and the second cell's column in $A$. Each prescribed triple pins two different arms. All old symbols differ in a fixed row. Thus its $\ell$ supporting proposals are distinct, and the fixed-round upper bound in the audit applies before any conditioning on the packing. For a column cycle take the old symbol from the opposite end of the step. The estimate for deleting $o(n^2)$ short cycles is sound. A further deletion of one proposal per **long** cycle costs only $O(n^2/L)$ when the cutoff is $L$. Every good cycle after deletion would already be a good cycle before it, irrespective of how board errors are completed. Thus one may eliminate all good cycles of both types. [Layered packing](crossing-layers.md) gives a joint version with additional directional constraints.

## 3. Coordinate rank

Let $B=\sum_s\epsilon_s A_s$ with independent fair signs and symmetric zero-one partial permutations, and use $d_i,m_i,a_{ij}$ of the audit. The probability measure at coordinate $i$ obtained by averaging the diagonal spectral measure of $B^2$ has first and second moments $d_i,m_i$. Indeed $B^2 e_i$ has constant Walsh coefficient $d_i e_i$ and coefficients $(A_sA_t+A_tA_s)e_i$ for distinct unordered pairs. Before doubling, the sum of the ordered squared norms of $A_sA_t e_i$ for $s\ne t$ is $\sum_j a_{ij}d_j-d_i$. Hence $m_i\le d_i^2+2\sum_j a_{ij}d_j-2d_i$ as in (R), also with coincident operators.

For $d_i>t^2$ apply Cauchy to the positive part of $\lambda-t^2$ under this measure. Its mean is at least $d_i-t^2$ and its second moment is at most the untruncated second moment of $\lambda-t^2$. Thus
$$
 \mathbb E\operatorname{rank}1_{\{|B|>t\}}
 \ \ge\ \sum_{i:d_i>t^2}
       \frac{(d_i-t^2)^2}{m_i-2t^2d_i+t^4}.                     \tag{1}
$$
This strengthens (R) at positive threshold, and the same degree-only substitution works. At zero the two formulas coincide. More generally the polynomial used to approximate the indicator from below can be optimized separately at each coordinate since only the diagonal measures are being integrated. For example at $t=0$ and degree budget $2a$ in $\lambda$, maximize $1-\int(1-\sum_{j=1}^a b_j\lambda^j)^2$ at each $i$. This is a finite least-squares problem even with singular moment matrices. None of these estimates creates an occupied move at an isolated input.
