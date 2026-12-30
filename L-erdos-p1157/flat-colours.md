# A diagonal estimate on a single closed colour suffices

[PROOF, local draft] Motivated by the [failure of QH](qh-counterexample.md). Let $L$ be a Latin square of order $n$ and $N$ the box form of [one-part counting](one-part-counting.md). For a mask $M$ on cells with values zero and one suppose that any box whose two matched antidiagonal cells belong to $M$ has **equal mask values on the two diagonal cells**. Equivalently a fourth corner is forced whenever the other three belong to $M$, with both antidiagonal cells among the three. An example is a level set of an abelian-group-valued function $q$ with
$$
q(a,c)+q(b,d)=q(a,d)+q(b,c)
\quad\text{whenever }L(a,d)=L(b,c).
$$
Intersections preserve the property.

**Hypothesis.** For real unit-bounded functions all supported in $M$, assume
$$
n^{-3}|N(f,g,h,k)|\le\omega(\|f\|_{\rm cut}/n^2)+o(1)
\tag{C-M}
$$
uniformly, with $\omega(t)\to0$ increasing at zero. By symmetry one may instead use the fourth slot. No bound is imposed outside this mask.

**Conclusion.** Every subset $F\le M$ of density at least $\kappa$ in the whole square (identified with its indicator) has $\gg_{\kappa,\omega} n^3$ nontrivial boxes. In particular a bounded cover by such masks suffices for arbitrary dense subsets, with a bound depending also on the cover size. The estimate (C-M) has all inputs supported, so it admits a substantial weakening of the global hypothesis (C).

## Proof

Use the row-only energy argument of [one-part counting](one-part-counting.md) simultaneously on $F,M$, increasing the sum of energies (bounded by two). Put $b=\kappa/2$ and $\nu=b^4/100$. Given a small decreasing function $\epsilon(m)$, obtain a starting partition with $m$ bounded parts, refined to one with residual cut norms at most $\epsilon(m)n^2$ for both functions. Choose the permissible change in each normalized squared energy to be at most $(\nu\kappa/32)^2$. As before there is a starting row part $X$ of size $r\ge\kappa n/(4m)$, with $\sum F_X\ge b r n$, on which the sum of the two absolute changes of averages is at most $\nu rn$. Indeed the total normalized absolute change is at most $\nu\kappa/16$, and parts violating the last bound carry at most $\kappa/16$ of the cell mass. Write $p(c),q(c)$ for the starting averages of $F,M$ there and $p',q'$ for the end averages. Set $w(c)=p(c)/q(c)$ when $q(c)>0$ and zero otherwise. Then $0\le p\le w\le1$ and $wq=p$.

On $X$ the residual decomposes as
$$
F-Mw=(F-p')-(M-q')w+(p'-p)-(q'-q)w=E+J .
$$
Here after row restriction $\|E\|_{\rm cut}\le2\epsilon(m)n^2$, $|E|\le2$, $\|J\|_1\le\nu rn$. **Care is needed:** $E$ itself need not be supported on $M$. Therefore it would be invalid to apply (C-M) to $E$ directly. Instead use the supported function
$$
R=F-M w',\qquad w'=p'/q'\quad(0/0=0).
$$
It is real unit-bounded. Since $w'$ is constant on each **fine row part at each column**, the cut bound on $(M-q')w'$ would lose the number of fine parts. We avoid that loss by the following stronger weak step, with no change in the energy bound.

At every refinement test the actual supported residual $F-Mw'$ against rectangles in addition to the ordinary two tests. For this use a third energy on the space of occupied mask cells:
$$
\mathcal E_M=n^{-2}\sum_{a,c} M(a,c)\,w'(a,c)^2 .
$$
The weighted conditional expectation of $F$ there is exactly $w'$. A rectangle witnessing cut discrepancy greater than $\epsilon(m)n^2$ for $F-Mw'$ raises $\mathcal E_M$ by at least $\epsilon(m)^2$ by splitting the row side, because the squared norm of the witness restricted to the mask is at most $n^2$. Total energy is now at most three. Use this augmented construction throughout, obtaining the same good-part conditions and $\|1_X R\|_{\rm cut}\le\epsilon(m)n^2$.

Replace the two diagonal $F_X$ slots first by $1_X M w'$ using (C-M), at total cost at most $2(\omega(\epsilon(m))+o(1))n^3$. Then change $w'$ to $w$. On every fine row part at a fixed column the absolute change summed with weight $M$ is the part size times
$|p'-q'w|\le |p'-p|+|q'-q|$.
Thus the latter changes cost at most $2\nu r^2n$ since each diagonal cell has at most $r$ partners. The other two slots remain $F_X$.

By the mask property the product of the two diagonal $M$ factors now reduces to **one** of them. Replace that remaining $M(a,c)$ by $q(c)$ on $X$. The difference $M-q'$ costs at most $\epsilon(m)n^3$ because for each fixed symbol the other factors are a product of two $[0,1]$ functions of $a,c$ (the other diagonal weight $w(d)$ depends only on $a$ and the symbol). The difference $q'-q$ costs at most $\nu r^2 n$. Thus the lower main term has diagonal slots $p(c)$ and $w(d)\ge p(d)$. It is at least
$$
\sum_s\left(\sum_{a\in X} F(a,e_a(s))p(e_a(s))\right)^2\ge b^4 r^2 n .
$$
Choose $2\omega(\epsilon(m))+\epsilon(m)\le (b^4/8)(\kappa/(4m))^2$ and then take $n$ large relative to the bounded starting complexity. All errors together are less than half the main term. This proves the claim.

## Limits

The proof requires the control estimate on each chosen colour. For a growing number of colours the density retained by a single level may tend to zero. A general inverse theorem producing a bounded family with (C-M), or another recurrence argument if repeated refinements keep introducing phases, remains missing. The all-ones mask recovers the original counting theorem.
