# Quantitative entropy cost via a preconditioned score

This is a local proof draft strengthening [sharp Freiman information](sharp-freiman-information.md). The independent collaboration thread suggested starting the information telescope with a small noise and keeping the predictor's actual second moment. We use a matrix function of the Fisher information to control all scalar moment constants at once and integrate over the noise scales. All entropies use natural logs.

## 1. Statement

Use the hypotheses and notation of [the sharp information proof, §§1–2](sharp-freiman-information.md). In particular $W$ is whitened, $\beta\to0$, $\beta\log d=O(1)$ and the four-linear inequality there holds. Assume
$$
 R=\log(1/\beta)\longrightarrow\infty,\qquad \log d\ge R .
$$
Then the cost of the $d$ additive coordinates is
$$
 \boxed{\quad 3H(\mu)-H_\Pi(X_1,X_2,X_3)
 \ge \left(c_*-O\left(\frac{(\log R)^2}{R}\right)\right)d .\quad} \tag{1}
$$
The implied constant can depend on the bound for $\beta\log d$. Neither symmetry of the joint law nor independence of the evaluated coordinates is required.

## 2. A quantitative recoverability estimate

Consider a centred vector $b=b(X)$ satisfying the moment bounds (4) of the sharp information proof uniformly. Suppose the sum of its mean squared additive defect and its mean squared estimation error from some observation $U$ is $O(\beta d)$, and $I(X;U)\ll d\log R$. Then
$$
 e=\mathbb E|b|^2/d\ll \frac{\log R}{R}. \tag{2}
$$
Here and below the additive defect is $\sum_i e_i b(X_i)$ with signs $(1,1,-1,-1)$.

Use $J(\epsilon)=I(X;b(X)+\epsilon G)$ and $C(\epsilon)$ for the total correlation after independent Gaussian noises of scale $\epsilon$ at any three slots. The proof of (5)–(6) in [§3 there](sharp-freiman-information.md), including the interpolation at the fourth slot, gives
$$
 \begin{split}
 J(\epsilon)&\ll d(\log R+\beta/\epsilon^2),\\
 C(\epsilon/\sqrt3)&\le 3[J(\epsilon/\sqrt3)-J(\epsilon)]+\beta J(\epsilon)
       +O\left(d(\sqrt\beta/\epsilon+\beta/\epsilon^2)\right).
 \end{split}
$$
Put $\epsilon_0=1/\sqrt R$ and use $\epsilon=\epsilon_0\,3^{-j/2}$ successively down to $\beta^{1/4}$, stopping before the next step would go below this cutoff. There are $\asymp R$ terms. On this interval $J\ll d\log R$ and all the error terms per step, including $\beta J$, are $o(d/R)$. Since $C$ is nonincreasing with the noise, summing gives $C(\epsilon_0)\ll d\log R/R$ for every choice of three slots.

Taking the inner product of the approximate equation with $b(X_1)$, some pair of distinct slots has absolute expected inner product at least $(e/3-O(\sqrt\beta))d$. Write $A,B$ for this pair with independent noises at scale $\epsilon_0$. Their cross expectation stays unchanged. Their fourth moments are $O(d^2)$ and $\mathbb E|A|^2=(e+1/R)d$. The expected absolute cross product removed on $|A|>\sqrt d\log d$ is $O(d/\log d)$ by Cauchy and the fourth moments. Apply the log variational test at fixed $A$ with $\theta\langle A,B\rangle$ on the retained region and zero otherwise. The moment generating bound for $B$ gives
$$
 I(A;B)/d\ge |\theta|(e/3-O(\sqrt\beta+1/\log d))
                -O(\theta^2(e+1/R))
$$
for $|\theta|\le1$ of suitable sign. Since $I(A;B)\le C(\epsilon_0)$, choosing $|\theta|$ sufficiently small and fixed proves (2). The $e$ in the quadratic cost is essential here.

## 3. Uniform control of the relative Fisher information

Let $U=W(X)+\sqrt\tau G$ in one slot as in [the heat argument, §§4–5](sharp-freiman-information.md). Denote its score by $\rho(U)$, its Fisher matrix by $J=\mathbb E\,\rho(U)\rho(U)^\top$ and write $j_0=1/(1+\tau)$. The score identities give
$$
 j_0 I\preceq J\preceq\tau^{-1}I,\qquad
 B_0=\mathbb E[\rho(U)G^\top]=-\sqrt\tau J.
$$
The first lower bound follows from $\mathbb E[\rho(U)U^\top]=-I$ by linear prediction. The upper bound and the identity follow from $\mathbb E[G\mid U]=-\sqrt\tau\rho(U)$.

For each $s\in[1/(2R),1]$, (7)–(8) of the sharp information proof give some $\tau\in[s,2s]$ with
$$
 \mathbb E_\Pi\left|\sum_i e_i\rho(U_i)\right|^2
       \ll \beta d\log(1+1/s)/s
$$
using the matching joint noises. All constants here and below are uniform in this range. Put $a(X)=\mathbb E[\rho(U)\mid X]$. The Hermite calculation there has absolute gaps for the high orders and for the centred linear coefficients. It gives
$$
 \mathbb E|\rho(U)-a(X)+\sqrt\tau JG|^2
 +\mathbb E_\Pi|\textstyle\sum_i e_i a(X_i)|^2
 \ll\beta d\log(1+1/s)/s . \tag{3}
$$
Use the deterministic matrix and the two vectors
$$
 M=\sqrt\tau(I+\sqrt\tau J)^{-1},\qquad
 b(X)=M(a(X)+JW(X)),\qquad g(U)=M(\rho(U)+JU).
$$
We have $\|M\|_{\rm op}\le\sqrt\tau$, $\|MJ\|_{\rm op}\le1$. Hence $b$ satisfies the required moment bounds by conditional Jensen on the score and the uniform bounds for $W$, using Cauchy on the product of exponentials. Its additive and estimation errors from (3) have sum $O(\beta d\log(1+1/s))$. To apply §2 literally, one may replace the error bound $O(\beta d)$ there by $O(\beta d\log R)$ throughout. The only changes are factors $\log R$ in the squared errors and $\sqrt{\log R}$ in the root errors, still negligible on the whole telescope and in the predictor. Also $I(X;U)\le(d/2)\log(1+1/\tau)\ll d\log R$. Therefore
$$
 \mathbb E|g(U)|^2\ll d\log R/R.
$$
By the exact score covariance identities, this left side equals
$$
 \operatorname{tr} M^2((1+\tau)J^2-J)
 =\sum_{\lambda\in\operatorname{spec}J}
 (\lambda-j_0)\frac{\tau(1+\tau)\lambda}{(1+\sqrt\tau\lambda)^2}.
$$
Eigenvalues are counted with multiplicity. For $j_0\le\lambda\le1/\tau$ and $\tau\le2$,
$$
 (1+\sqrt\tau\lambda)^2\le2+2\tau\lambda^2\le 8\lambda .
$$
Thus the relative Fisher information $\mathcal I(\tau)=\operatorname{tr}J-d/(1+\tau)$ satisfies
$$
 \mathcal I(\tau)\ll d\log R/(R\tau).
$$
For each $u\in[1/R,1]$ use $s=u/2$ and add independent noise of variance $u-\tau$. The conditional score identity in [§6 there](sharp-freiman-information.md) implies $\mathcal I(u)\le\mathcal I(\tau)$. Consequently
$$
 \mathcal I(u)\ll d\log R/(Ru)\quad(1/R\le u\le1),\qquad
 \mathcal I(u)\le4\mathcal I(1)/(1+u)^2\quad(u\ge1).
$$
This avoids selecting any measurable family of good intermediate scales.

## 4. Integration and the independent channels

At variance $1/R$ the entropy shortfall from the matching Gaussian is one half the integral of $\mathcal I$ from $1/R$ to infinity. The preceding bounds give $O(d(\log R)^2/R)$. Now use the independent noises of variance $1/R$ on the first three slots as in §6 of the sharp information proof. In each scalar direction the triple covariance differs from the leading block of the matching covariance by $O(\beta+1/R)$ entrywise. That block has least eigenvalue $1/3$, so the log determinant differs by $O(\beta+1/R)$. Data processing for total correlation gives (1).

