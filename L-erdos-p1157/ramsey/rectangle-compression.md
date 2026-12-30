# Row compression near the two-colour rectangle endpoint

[Corollary and direct calculation, provisional, conditional on peer §12.695]

## 1. Sampling and distortion

Use [rectangle stability §§1–4](../rectangle-stability.md). We study the cost of describing the **row** as a sign function of the column, with the column itself available to the decoder. The column-compression problem in [diffuse columns §5](../diffuse-columns.md) has the roles of source and probe interchanged. The present bound does not replace that one.

Fix any law $\pi$ on columns and use both charts as in rectangle stability. Set
$$
      \delta=\tfrac12-\tfrac34(C_\pi+D_\pi)+2P_\pi .
$$
Here $P_\pi$ includes repeated columns and averages over the two large pivots. Let $X$ be a uniform row, $M$ any possibly randomized message about it, and $g(M,i)$ a sign prediction. The column query $i\sim\pi$ is independent of $(X,M)$. Write $D=\Pr\{g(M,i)\ne f_i(X)\}$ and $I=I(X;M)$ in bits. The same results hold with rows replaced by symbols. The two sides can use different messages.

For every integer $w\ge3$ put $e_w=5w^2\delta$. With $h$ the binary entropy in bits, define
$$
 R(d)=\begin{cases}
       \displaystyle\int_a^{1-a}(h(t)-h(a))\,dt,
                     &0\le d<1/4,\quad a=(1-\sqrt{1-4d})/2,\\
       0,             & d\ge1/4 .
      \end{cases}
$$
Then
$$
           I\ \ge\ w R(D+e_w),\qquad
           D\ \ge\ \frac14-
             \left(\frac{3\ln2}{8}\frac Iw\right)^{2/3}-e_w .    \tag{1}
$$
In particular $\delta\to0$, $I=o(1/\sqrt\delta)$ imply $D\ge1/4-o(1)$. One bit suffices for $D\le1/4+o(1)$ in this regime. At zero error, choosing $w$ a sufficiently small fixed multiple of $1/\sqrt\delta$ gives an entropy bound of order $1/\sqrt\delta$ on the law of the whole row. This is an effective-support version of a height obstruction.

## 2. Coupling and conditional information

Sample $S=(i_1,\ldots,i_w)$ independently from $\pi$, independently of $(X,M)$. Conditional on $S$, write $U$ for the actual row word and $Y$ for the predicted word. Use Hamming distance divided by $w$. The Lipschitz bound in rectangle stability (2) gives a coupling with a word $V$ of law $\lambda_w$, the mixture of independent Bernoulli letters with uniform parameter, such that
$$
                        \mathbb E d(U,V)\le e_w .               \tag{2}
$$
Indeed conditional on $S$ the optimal transport cost is the supremum of expectation differences on Lipschitz functions by the finite transport linear program. Its dual potentials can be made $g,-g$ by the metric triangle inequality. The conditional bound is $5w^2\eta_S$ and $\mathbb E_S\eta_S=\delta$ by the repeated-index calculation of rectangle stability §4. In particular $\delta\ge0$. Generate $V$ from $S,U$ alone using this coupling. Then sample the uniform mixing parameter $T$ from its posterior given $V$ alone, with density proportional to $t^{|V|}(1-t)^{w-|V|}$. In the resulting law, $V$ given $T,S$ has iid Bernoulli letters of parameter $T$, and $T$ is independent of $S$.

The conditional information inequalities are
$$
   I=I(X;M\mid S)\ge I(V;Y\mid S)
         =I(T;Y\mid S)+I(V;Y\mid T,S)\ge I(V;Y\mid T,S).
$$
The equality uses the posterior construction. Conditioning on an arbitrary latent variable would not justify dropping that term. Independent decoder randomness may be included in the message without increasing its information. The mean distortion between $V$ and $Y$ is at most $D+e_w$.

For fixed parameter $t$ and sample $S$ let $d_{t,S}$ be the mean normalized distortion. The entropy of $V$ given this parameter and sample is $w h(t)$. The entropy conditional also on $Y$ is at most $w h(d_{t,S})$, by coding the error bits and using concavity, and at most $w h(t)$. Thus the information at $(t,S)$ is bounded below by
$$
              w\{h(t)-h(\min(t,1-t,d_{t,S}))\}.
$$
For a mean distortion budget $d<1/4$ this is minimized on average by allocating distortion $b(t)=\min(t,1-t,a)$. Indeed $\int b(t)\,dt=a-a^2=d$, and $b(t)$ maximizes $h(u)-h'(a)u$ on $[0,\min(t,1-t)]$. Integrate and use $h'(a)\ge0$. The endpoint $d=0$ follows directly. This proves the first inequality of (1). For $0<d<1/4$, $-R'(d)=h'(a)\ge 4(1/2-a)/\ln2=4\sqrt{1/4-d}/\ln2$. Integration proves the second. In the stated regime one may choose $w$ tending to infinity with $I=o(w)$ and $w^2\delta=o(1)$.

For the matching one-bit assertion, send the majority sign in the actual $\pi$-weighted row. Conditional on $X$ the sample fraction of positives has expected absolute deviation from the true fraction at most $1/(2\sqrt w)$. The smaller of the two empirical fractions is Lipschitz in the word with constant one for our metric. Under $\lambda_w$ its mean is at most $\int_0^1\min(t,1-t)\,dt=1/4$ by concavity. Apply (2) to give distortion at most $1/4+e_w+1/(2\sqrt w)$. This uses the row sign only and requires no knowledge of the sampled columns.

## 3. Sharpness for the reference law and lists

For the isolated source $\lambda_w$, the minimum mutual information required at distortion $d\in[0,1/4]$ lies between $wR(d)$ and $wR(d)+\log_2(w+1)$. For the upper bound generate $T$ uniformly. If $a<t<1-a$, choose independent predicted bits of parameter $(t-a)/(1-2a)$ and independently flip them at rate $a$ to obtain $V$. For $t\le a$ or $t\ge1-a$ predict all zero or all one respectively, generating $V$ independently conditional on $t$ with its required Bernoulli parameter. This gives exactly the target law, distortion $d$ and conditional information $wR(d)$. It defines a channel given $V$ by conditional sampling. The remaining information in $T$ about $V$ is at most $\log_2(w+1)$ since its likelihood depends only on the count of ones. Use $I(V;Y)\le I(V;Y,T)$. This does not claim attainability for a fixed arbitrary rectangle.

For a fixed list $\mathcal L$ of $L$ full column sign functions, let $d_{\mathcal L}(X)$ be the minimum weighted row distance to the list. For $r,s,u,v>0$,
$$
  \Pr\{d_{\mathcal L}(X)\le r\}
   \le 2(r+s+u+v)+e^{-2ws^2}+e_w/u+L e^{-2wv^2}.                \tag{3}
$$
Indeed on the left event the best true word has empirical distance at most $r+s$ except for the first Hoeffding loss. Move $U$ to $V$ by (2) and Markov. Conditional on the sample and $t$, each list word has expected distance from $V$ at least $\min(t,1-t)$. Outside a parameter interval of total length at most $2(r+s+u+v)$ the lower-tail estimate and union bound give the last term. Thus for $\log(2L)=o(1/\sqrt\delta)$ and $\delta\to0$ the lower tail is at most $2r+o(1)$. The two constant sign functions attain this asymptotic tail at every fixed $0\le r\le1/2$, by (2) and the sample concentration just used. Large lists with that growth cannot improve the limiting distance distribution over those two words.

All estimates above are for ex ante row descriptions. If messages or their information are taken conditional on a list selected from the row itself, the sampling and information identities require a new check. The argument does not force any rectangle near the endpoint and does not prove a strict constant gap.

## 4. Scalar check

For $0\le d\le1/4$ integration by parts gives
$$
             R(d)=\frac{1/2-a-d\log((1-a)/a)}{\ln 2}
$$
where the logarithm in the numerator is natural and the product at zero is interpreted continuously. Indeed $R(d)=\int_a^{1/2}(1-2s)h'(s)\,ds$ and $(s(1-s))'=1-2s$. The [reference-law checker](check_rectangle_compression.py) integrates the test channel in §3 exactly in rational arithmetic for 143 parameters and widths through 13, with 26,169 joint types. Both source marginal and mean distortion are verified exactly. Information comparisons and 10,001 scalar envelope checks use floating point.
