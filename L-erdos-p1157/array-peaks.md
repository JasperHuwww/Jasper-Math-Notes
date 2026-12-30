# Exact array rates for a fixed sequence of signs

[PROOF, provisional hand proof] The operator bounds in [ambient moments](ambient-moments.md) and [array covariance](array-covariance.md) are one-sided because the full operators can see unrelated coordinates. Here we retain only the products of a fixed sign sequence. We can calculate the exponential rates exactly, and in particular characterize (H) using these smaller tests.

## 1. The local parameter

Consider partial Latin tables $T_n$ with $n\to\infty$ in one orientation, and real signs $f=f_n$ on the whole $X\times Y$ grid with $\|f\|_{\rm cut}=o(1)$. Fix any probability law $\pi_n$ on label pairs $(s,t)$. We allow concentration on the diagonal. Set
$$
 C_{s,t}(x,y)=f(x,y)f(M_t^{-1}y,M_s x)
$$
on the domain $I_s\times J_t={\rm dom}(M_s)\times{\rm im}(M_t)$. Define $\gamma_\pi$ as the supremum of $r\in[0,1]$ for which along a subsequence and for some $\epsilon>0$ the pairs of $\pi_n$-mass at least $\epsilon$ in total admit rectangles $U\times V\subset I_s\times J_t$ with
$$
             |U|,|V|\ge\epsilon n,\qquad
             |\mathbb E_{U\times V} C_{s,t}|\ge r.                \tag{1}
$$
Put the supremum equal to zero if empty. The subsets may depend on the pair. One-sided parameters $\gamma_\pi^\pm$ use the same definition with $\pm\mathbb E C$ instead of its absolute value. Thus $\gamma_\pi=\max(\gamma_\pi^+,\gamma_\pi^-)$. All parameters include the sequence $f$. Write $\Delta$ for the uniform diagonal law $(s,s)$.

At fixed $k$ use distinct row and distinct column tuples with uniform probability weights. Define
$$
 u_D(\mathbf x,\mathbf y)=\prod_{ij\in D}f(x_i,y_j),\qquad
     D\subseteq [k]^2,\qquad W^\pi_k=\mathbb E_{\pi_n} U_{st}
$$
where $U_{st}$ pulls back by $(M_t^{-1}\mathbf y,M_s\mathbf x)$ with zero off the domain. Test $W^\pi_k$ by the matrix
$$
    R^\pi_k(D,E)=\langle u_D,W^\pi_k u_{E^\top}\rangle.
$$
Write $\|B\|_{S_p}^p=\sum_j\sigma_j(B)^p$ without dimension normalization. For $1\le p<\infty$,
$$
 \boxed{\displaystyle
 \lim_{k\to\infty}\big(1+\limsup_n\|R^\pi_k\|_{S_p}^p\big)^{1/k^2}
                              = 1+\gamma_\pi^p.}                 \tag{2}
$$
The added one handles laws with negligible total domain. For a law that gives a fixed positive mass to pairs of degree fractions bounded away from zero on some subsequence it can be omitted. For the upper bound we allow multiplying the integrand by an arbitrary real weight $w(s,t)$ of absolute value at most one.

## 2. Diagonal reduction and upper estimate

At fixed shape, passing from distinct tuples to independent tuples costs $O_k(1/n)$ in each entry, uniformly even under a prescribed movement. If $D\ne E$, an edge in the symmetric difference is tested with exactly one copy of $f$ or of its moved version. Freeze all variables except those of that edge. The remaining factors separate, with definition restrictions on individual variables. The cut norm of either single copy is $o(1)$ uniformly, since the partial changes of variables are injections. Hence the matrix differs by $o(1)$ in every fixed finite-dimensional norm from the diagonal with entries
$$
 m_D=\mathbb E_{\pi_n} w(s,t)\mathbb E_{\mathbf x,\mathbf y}
              1_{\rm defined}\prod_{ij\in D} C_{s,t}(x_i,y_j).
$$
All $2k$ vertices are required to lie in the domain, including isolated vertices. The same calculation shows that the two families of tests have Gram matrices $I+o(1)$ in operator norm for fixed $k$.

For each fixed $D$ we have, uniformly in $w$,
$$
                         \limsup_n |m_D|\le\gamma_\pi^{|D|}.       \tag{3}
$$
Use $0^0=1$. Here is a proof to keep the size quantifiers explicit. Extend $C$ by zero. Independently for each label pair approximate $C$ in cut norm to accuracy $\beta$ by its average on a product partition of at most $M(\beta)$ parts per axis refining the domain. This follows by splitting by a witnessing rectangle until the squared $L^2$ norm has increased by at least $\beta^2$ per step, with total at most one. Replacing the product by this model costs at most $4|D|\beta$ by the same freezing argument. Ignore atoms smaller than $\alpha n$ at cost $2k M(\beta)\alpha$. For every fixed $\alpha,\lambda>0$, outside $o(1)$ mass of pairs, all remaining model entries on the domain have absolute value at most $\gamma_\pi+\lambda$ by (1). Indeed any positive exceptional mass on a subsequence gives (1) with a smaller common size threshold. Take upper limits, let $\alpha,\lambda$ tend to zero and finally let $\beta$ tend to zero. This proves (3). Summation gives $(1+\gamma_\pi^p)^{k^2}$ as an upper bound on the inner upper limit in (2).

The proof also gives
$$
               \limsup_n\mathbb E_{\pi_n} b(C_{s,t})\le\gamma_\pi^4
                                                                    \tag{4}
$$
by $k=2$ and all four positions. Conversely (1) with $r>0$ gives a lower bound $\epsilon(\epsilon^2 r)^4$ on that subsequence by testing one rectangle and Cauchy. Thus the vanishing of the mean fourth box power is equivalent to $\gamma_\pi=0$.

## 3. Lower estimate and probabilities

Suppose $0<r<\gamma_\pi$. Pass to a subsequence with (1), and choose one sign $\sigma=\pm1$ with $\sigma\mathbb E C\ge r$ on rectangles for a fixed positive mass of pairs. For $0\le z\le1$ let
$$
 Z_k(s,t)=\mathbb E_{\mathbf x,\mathbf y}1_{\rm defined}
                   \prod_{i,j=1}^k(1+\sigma z C_{s,t}(x_i,y_j))
$$
on independent draws. This nonnegative product can be restricted to the indicated rectangle. Jensen first on one set of indices, then the other, gives
$$
 \sum_D (\sigma z)^{|D|}m_D=\mathbb E_{\pi_n} Z_k(s,t)
                    \ge c^{2k}(1+zr)^{k^2}                       \tag{5}
$$
for $w=1$ and one $c>0$ independent of $k$. Take $z=r^{p-1}$, using $z=1$ for $p=1$. The dual norm of the coefficients in (5) is $(1+r^p)^{k^2/p'}$ with $1/p'=1-1/p$. Hölder gives the lower rate $1+r^p$. Let $r$ increase to $\gamma_\pi$. At zero the added one suffices, or the empty test contributes at least $c^{2k}$ in the nonvanishing-domain case. This proves (2).

At $z=1$ the integrand divided by $2^{k^2}$ is the indicator that all $k^2$ tests are defined and the input signs all agree with ($\sigma=+$), or all reverse ($\sigma=-$), their transposed output signs. Denote the probability by $P_k^\sigma$. With the same order of limits,
$$
     \lim_{k\to\infty}
       \big(2^{-k^2}+\limsup_n P_k^\sigma\big)^{1/k^2}
                         =\frac{1+\gamma_\pi^\sigma}{2}.          \tag{6}
$$
For the upper bound use the approximation in §2 **directly** on $(1+\sigma C)/2$ on the domain, with zero elsewhere. Its model entries on the surviving bins are at most $(1+\gamma_\pi^\sigma+\lambda)/2$. The lower bound is (5) with the chosen sign. The artificial baseline in (6) may matter, for instance if the signs are preserved identically and the all-reversed event is impossible. No assertion about a rate with $k$ growing jointly with $n$ is made.

## 4. Subtracting a comparison law

Let $\nu_n$ be any sequence of pair laws uniformly absolutely continuous with respect to the independent uniform law. Use the same law at every shape. Write $D_k=W^\Delta_k-W^\nu_k$. Define $H_k$ as the supremum of the Schatten $p$th powers of the following matrices.

* Take the compression $R^\Delta_k-R^\nu_k$.
* Or use the same $2^{k^2}$ tests on the first $k$ rows and columns, and test $D_{k+2}$ instead. Multiply the input and output tests each by an arbitrary product of four real unit-bounded unary tests on its own two extra rows and two extra columns. Hold these factors fixed across the pattern indices, with no dependence on $s,t$.

Then
$$
 \boxed{\displaystyle
 \lim_{k\to\infty}(1+\limsup_n H_k)^{1/k^2}
                   =1+\max(\gamma_\Delta,\gamma_\nu)^p.}          \tag{7}
$$
In the second choice we need only use the two specific forms of [array covariance (15)](array-covariance.md) in proving the lower bound. If $\gamma_\Delta\ne\gamma_\nu$, or both vanish, the first choice already suffices by (2) and the triangle inequality for the Schatten norm. For unequal rates take a subsequence realizing the larger upper limit at each fixed $k$, and use the smaller upper limit as an upper bound for the cost. The positive lower rate exceeds one in this case.

Here are details covering equality of positive rates. In every padded test integrate out the extra variables in the independent-index convention. This gives a weight $w(s,t)$ of absolute value at most one. Thus the upper bound follows uniformly from (3) and the triangle inequality. Restricting to distinct tuples changes individual entries by $O_k(1/n)$ uniformly.

Put $0<r<\gamma_\Delta=\gamma_\nu$ and $b=1+r^p$. Use (5) for $\pi=\nu$ with $z=r^{p-1}$, choosing the sign there. Fix $1<b_1<b$. Take $m$ large enough that on the selected subsequence the mean of $Z_m$ exceeds $b_1^{m^2}$ by a fixed positive amount. Apply [array covariance §§5–6](array-covariance.md), with $S=f$, replacing the signed coefficient $-z$ by $\sigma z$. We spell out the dependence on the comparison.

1. For a fixed positive $\nu$-mass of pairs, $Z_m>b_1^{m^2}$, so $d_s=|I_s|/n$ and $d_t=|J_t|/n$ have a fixed positive lower bound there. The nonnegative kernel gives $Z_k\ge Z_m^{k^2/m^2}$ for every $k\ge m$ by two power-mean inequalities.
2. Expand at that fixed $m$. The empty term is at most one. A nonempty column of some contributing term, integrated at fixed rows, gives a slice $\lambda_t(s,\mathbf x)$ of [trilinear compactness §2](trilinear-compactness.md) with $1\le l\le m$ incident rows. All other factors have absolute value at most one. Thus $\mathbb E_{\mathbf x}\lambda_t(s,\mathbf x)^2$ is bounded below for some such $l$. Fix $l$ on a positive submass. Discard those $t$ with fewer than $\epsilon n$ corresponding $s$. This discards at most $\epsilon n^2$ pairs and hence little $\nu$-mass for small fixed $\epsilon$. For these remaining pairs $A(t)=\mathbb E_\omega\lambda_t(\omega)^2$ has a positive lower bound, now averaging the parameter label uniformly independently of $s,t$. Consequently $\mathbb E_\nu d_s^2 A(t) Z_k\ge c_2 b_1^{k^2}$ with $c_2>0$ independent of $k$.
3. For each $\omega$ compare the two padded tests with weights $d_s^2\lambda_t^2$ and $d_s d_t\lambda_s\lambda_t$. The latter has negligible integral against $Z_k$ after averaging $\omega,\nu$, by [array covariance (5)](array-covariance.md) and absolute continuity at fixed $k$. Their common-label terms cancel exactly with replacement. For each test the absolute value of the signed expansion paired with $D_{k+2}$ is at most $b^{k^2/p'}H_k^{1/p}+o(1)$, by the diagonal Schatten bound and the coefficient norm from (5). This applies **before** averaging $\omega$. Thus
$$
             c_2 b_1^{k^2}\le 2 b^{k^2/p'}\limsup_n H_k^{1/p}.
$$
Taking roots gives a lower rate $b_1^p/b^{p-1}$. Sending $b_1\uparrow b$, then increasing $r$, proves (7). Only nonnegativity of the kernel was needed, including for $p=1$.

## 5. Equivalent criteria for (H)

For any fixed $p\ge1$ each of the following conditions on an arbitrary sequence of partial tables is equivalent to (H) in the chosen orientation. Test every sequence of cut-small balanced signs, with the same requirement on subsequences.

* The rate in (2) for common labels equals one.
* The two rates in (6) for common labels both equal $1/2$.
* The rate in (7) equals one.
* Even omitting both extra rows and columns in (7), the resulting **upper** rate is at most one.

Indeed (4) and its converse give the first two equivalences by [one-step signs, Theorem B](one-step-signs.md). Under (H), [trilinear compactness §§1–2](trilinear-compactness.md) also gives $\gamma_\nu=0$. Conversely if (H) fails, (3) of that note supplies signs with $\gamma_\Delta>0$ and $\gamma_\nu=0$ on a subsequence. Thus even the unpadded comparison has rate greater than one there. This explains the different roles of the extra positions in (7) and in a host test quantified over all signs.

In particular the uncompressed comparison moment of [array covariance §5](array-covariance.md) having lower rate $\le1$ implies (H), for any fixed $p\ge1$. The Gram bounds of §2 give this immediately by singular value comparison on the witness subsequence. For this last implication the comparison may vary with the shape, assuming uniform absolute continuity relative to product as $n\to\infty$ separately at each fixed shape. For the witnesses above, each fixed comparison has $\mathbb E_\nu b(C_{s,t})=o(1)$, so only the empty diagonal entry can remain in its compression by (3)–(4). The large common-label rate is unaffected. Conversely (H) need not force such a bound on the uncompressed operators, as seen already from the group calculation and bounded direct factors.

For example, multiply $C_2$ by the groups in [the skew example §5](qh-counterexample.md) with least nontrivial degree tending to infinity. The product has bounded counts at every fixed degree, so satisfies (H) by [trilinear compactness §7](trilinear-compactness.md). The single $C_2$ sign character gives the full rate two for the uncompressed operator with independent subtraction, by [array covariance §7](array-covariance.md). This is compatible with every compressed rate in this section.

[DATA] [Finite checks](code/check_codex_array_peaks.py) include 85,967 tuples, 103,680 unmatched entries, 864 signed event identities and 216 box sums. They cover both tuple conventions. The tests concern finite expansions and inequalities only.
