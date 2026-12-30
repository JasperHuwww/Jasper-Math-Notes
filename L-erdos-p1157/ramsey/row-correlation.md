# A within-class test for saturation from one odd reversal

[PROOF, provisional research handoff] Use the half-density regime with $o(n^3)$ boxes and $K_5(X,Z;Y)=o(1)$. Write $f,g$ for the signs on $XY,XZ$. The sign extension $V_p(x,y)$ and its mean correlation $R$ are as in [triangle correlation](../triangle-correlation.md). Assume the rows of $g$ outside $o(n)$ exceptions are partitioned into classes $A$ of projective Hamming diameter $o(1)$. No between-class separation is needed until the final application. We may include the remaining rows as singleton classes, which changes all bounded probability expressions below by $o(1)$. Use
$$
      D=\sum_A\frac{|A|}{n}\mathbb E_{p,p'\in A}
                          \langle f^p,f^{p'}\rangle^2,
$$
where $p,p'$ are conditionally independent and uniform, and $f^p$ denotes a sign row. Then
$$
                  1-R\ \le\ 4D+2\sqrt D+o(1).
 \tag{1}
$$

## The coupling

Take $p$ uniform and $p'$ uniform in its class, independently of the cell. Both row marginals are uniform. Choose $\sigma=\sigma(p,p')\in\{\pm1\}$ so $g^p\simeq \sigma g^{p'}$. For this fixed pair put
$$
 d(x,y)=1_{\{V_p(x,y)\ne \sigma V_{p'}(x,y)\}},\qquad
 q=\mathbb E_{(x,y,t)\in E} d(x,y).
$$
All expectations over the cells of $E$ are uniform. We have
$$
          \mathbb E_x F(x,y)d(x,y)=q/2+o_{L^1}(1)
 \tag{2}
$$
where the error is in mean over the coupled pair and the column $y$. Indeed $d$ is approximately invariant on diagonal steps since both factors are, and $f d$ approximately reverses. Each error is sampled with a uniform row marginal. The row sums of the diagonal walk $A_0$ equal $1/4+o_{L^2}(1)$, so $d$ and $fd$ are approximate eigenfunctions with eigenvalues $1/4$ and $-1/4$ respectively, with mean-square errors averaged over the pair. By [reverse words §2](../reverse-words.md) with sides swapped, $A_0$ on mean-zero column functions has operator norm $o(1)$. By self-adjointness, projecting each of these eigenfunctions on mean-zero column functions gives norm $o(1)$ in mean. Apply this to $F d=(d+fd)/2$ and use the density to get (2).

If $F(p,y)=F(p',y)=1$, then at a red $(x,y,t)$ both extended signs agree with the corresponding $g(p,t),g(p',t)$ by [triangle correlation (1)](../triangle-correlation.md). These agree up to $\sigma$ except with probability $o(1)$ since $t$ has atoms $O(1/n)$ independently of the pair. All errors are bounded on the original sampling law, without conditioning. Thus, writing $c=\langle f^p,f^{p'}\rangle$, (2) gives
$$
             \mathbb E_{p,p'}q(1+c)=o(1)
 \tag{3}
$$
by the near-half degrees. In particular $\mathbb E q\le D+o(1)$ since $1-c^2\le2(1+c)$. This is a weighted estimate and does not require the pair law to have bounded density in the product of two uniform rows.

## Testing the unconstrained half

For a uniform red edge $(x,y,t)$ independent of the pair put $B_p=1_{\{V_p(x,y)\ne g(p,t)\}}$. If $F(p',y)=1$ then $B_p\le d(x,y)$ outside mean error $o(1)$, by the same prescribed values. Use (2) again, this time tested against $F(p',y)$. It gives $\mathbb E d(x,y)F(p',y)=\mathbb E q/2+o(1)$ on the red law since $p'$ has near-half degree in mean. Hence
$$
         \mathbb E B_p\,F_A(y)\le D/2+o(1),
         \qquad F_A(y)=\mathbb E_{p'\in A}F(p',y),\quad A=[p].
$$
The second moment of $2F_A(y)-1$ under the size-biased class and uniform column is $\mathbb E c\le\sqrt D$. It changes by $o(1)$ under the red column marginal, by near-half degrees. With $u=\mathbb E B_p=(1-R)/2$, Cauchy–Schwarz now gives
$$
              u\le D+\sqrt{u\sqrt D}+o(1)
                 \le D+(u+\sqrt D)/2+o(1).
$$
This gives (1).

## Consequences

If $D=o(1)$ then $R=1-o(1)$. More generally the same follows if $F_A(y)$ is bounded away from zero in probability, in the sense $\lim_{\eta\downarrow0}\limsup_n\Pr(F_A(y)<\eta)=0$, and $c$ is bounded away from $-1$ in the same sense by (3). These are two separate requirements in that variant.

For classes covering all but $o(n)$ rows let $M$ be their number, ignoring the exceptional singleton classes. With $\gamma_F$ the normalized operator norm of $f$,
$$
                    D\le M\gamma_F^2+o(1).
$$
Indeed for a fixed $p$ the sum of squared inner products over all $p'$ is at most $n\gamma_F^2$. Apply separately in each class and then use its weight $|A|/n$.

If the row classes of $g$ in addition have fixed positive separation in projective Hamming distance, [large classes](large-classes.md) contradicts saturation. Consequently under this partition assumption and $D=o(1)$ (in particular $M\gamma_F^2=o(1)$) one has $\liminf K_j(X,Z;Y)>0$ for every fixed odd $j\ge5$, by [odd extension §§1–2](../odd-extension.md). This uses the external density Hales–Jewett input in the mixed class argument. There is no rate assumption on $g$ here.
