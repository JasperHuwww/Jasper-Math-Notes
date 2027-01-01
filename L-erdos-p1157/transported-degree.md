# Local half-density from a single matching transport

[PROOF, provisional hand proof] This is a finite inequality on arbitrary partial Latin tables. It needs no prior cut or minimum-degree hypothesis. Its application to the count of distinct three-owner targets uses ordinary cubes. The proof of the degree estimate itself counts only weighted one-shift tests.

## 1. Statement

All parts have size $n$. Write $d_x=\deg_T(x)/n$, $\delta_x=d_x-1/2$, $d=|T|/n^2$, and
$$
   \Delta=(1/2-d)_+,\qquad
   \Delta_{\rm loc}=\max_X\mathbb E_x(-\delta_x)_+,\qquad
   w=\max_X\mathbb E_x|\delta_x|.
$$
The maxima include the three choices of part. Expectations over individual vertices are uniform. The pair shadows on $XY,XZ,YZ$ are $F,G,H$ respectively.

For an output on $X$ use a uniform three-letter key $D\in X^3$ and the raw subprobability
$$
    \lambda_D(x)=H_x(D)/n,\qquad b_D=\sum_x\lambda_D(x)\le 1 .
$$
Here $H_x(a,b,c)$ counts rectangles $(x,p,w'),(a,p,v),(b,l,v),(c,l,w')$. Use all assignments, including repetitions. Thus $a_x=n\mathbb E_D\lambda_D(x)\le1$. For any nonnegative vector $\lambda$ on $X$ put
$$
    S_X(\lambda)=\sum_{x,s}\lambda(x)\lambda(s)
              \frac1n\sum_{y,z}T(x,y,z) F(s,y)G(s,z).
$$
Use the same definition after permuting the parts. A transport from $Y$ to $X$ takes $\lambda$ on $Y$ and a fresh uniform $z$, and sets
$$
             \mu_z(x)=\sum_y T(x,y,z)\lambda(y).
$$
Define $S_0$ to be the maximum of $\mathbb E_D S_X(\lambda_D)$ over the three choices. Define $S_1$ to be the maximum of $\mathbb E_{D,z} S_X(\mu_z)$ over all ordered choices, starting with the $Y$ pages. Neither test divides by the surviving mass.

Then, with an absolute constant,
$$
          \boxed{\quad w\ll \Delta+S_0+S_1 .\quad}                \tag{1}
$$
In particular $\Delta_{\rm loc}$ satisfies this bound. The shift at a repeated endpoint is included. Only the transport into a part attaining $w$ is needed in $S_1$.

## 2. A signed identity with an arbitrary subset

For a vector $\lambda$ on $X$ let $b=\sum_x\lambda(x)$ and
$$
  L\lambda=\left(\sum_x\lambda(x)(F(x,\cdot)-1/2),
                  \sum_x\lambda(x)(G(x,\cdot)-1/2)\right)
$$
in the direct sum of the two uniform real $L^2$ spaces. Let $0\le \rho\le\lambda$ pointwise. Then
$$
 \langle L\lambda,L\rho\rangle+b\sum_s\rho(s)\delta_s
   = \sum_{x,s}\lambda(x)\rho(s)\frac1n\sum_{y,z} T(x,y,z)
                    \big(F(s,y)+G(s,z)-1\big)
   \le S_X(\lambda).                                             \tag{2}
$$
Indeed the uncentered codegrees on the two parts enter with a subtraction of $d_x$. Centering gives exactly the displayed term using the degree of the **second** endpoint. The signed test is bounded above by the positive test. In particular with $\rho=\lambda$ this is a squared norm and a signed correction. With $\rho=\lambda 1_{\{\delta>0\}}$ and both arguments equal to $\rho$, the correction is nonnegative, so $\|L\rho\|^2\le S_X(\lambda)$. This latter estimate will control the mixed term in (2).

## 3. Only a qualitative estimate is needed on the initial marginal

Along any sequence with $\Delta+S_0=o(1)$ we have
$$
              \mathbb E_x|a_x-1/16|=o(1)                         \tag{3}
$$
on every part. Here is a proof to specify the rate requirements. For fixed small $\gamma>0$ discard $x$ with $a_x<\gamma$. Their total incident density is at most $\gamma^{1/4}$, since their shadow on $YZ$ has at most $\gamma n^4$ ordered rectangles by counting the first corner. The fourth-power lower bound for rectangles follows by Cauchy twice.

Use $\lambda_D'(x)=\lambda_D(x)/a_x$ on the retained vertices and zero elsewhere. Write $b_D'$ for its mass. Give the normalized law $\lambda'_D/b_D'$ key weight $b_D'/n^3$ on positive masses. Add a private singleton of weight $1/n$ on each discarded vertex. This yields a probability mixture with uniform single marginal. Its mean success is at most
$$
                \gamma^{1/4}+\tau+S_0/(\gamma^2\tau)
$$
by isolating $0<b_D'<\tau$. The private cost is the discarded incident density. Applying (2) to the normalized laws with equal arguments bounds the mean squared signed degrees by the last display plus $\Delta$. By Jensen it also bounds the global mean squares of the two opposite degree errors. Rotate, then take the limits in order $n$ along the sequence, $\tau\downarrow0$, $\gamma\downarrow0$. This gives $w=o(1)$.

Restrict both draws of each law to any subset of its output part, with no renormalization. By (2) the two squared norms in mean cost at most the original success plus $w$. Jensen and uniform marginals now imply cut convergence of all shadows to half. In the $YZ$ shadow the normalized three-step path count between $y$ and $z$ is $1/8+o_{L^1}(1)$. Replace the middle edge on the two endpoint neighbourhoods by half using the cut, then use degree convergence. The value $a_x$ sums these path counts over the entries of $x$ and divides by $n$. Since each $YZ$ pair occurs at most once, this gives (3). No rate in (3) will multiply a constant error in (1).

## 4. The mass after transport

Suppose (1) fails along a sequence, so $\Delta+S_0+S_1=o(w)$ with $w>0$. Take a maximizing part $X$ and transport into it from $Y$. Here $\lambda_D$ denotes the raw law on $Y$, $b=b_D$, $\mu=\mu_z$, $p=\sum_x\mu(x)$. By (2) before transport,
$$
       \mathbb E_{D,z}(p-b/2)^2\le S_0+w .                       \tag{4}
$$
Indeed $p=\sum_y\lambda_D(y)H(y,z)$, and the degree correction costs at most $w$ since $b\le1$ and the marginal is bounded by $1/n$.

For either $\psi(x)=\delta_x$ or $\psi(x)=(\delta_x)_+$, averaging over the independent letter gives exactly
$$
       \mathbb E_{D,z}\sum_x\mu(x)\psi(x)
          =\mathbb E_{x,y} F(x,y)a_y\psi(x)
          =\tfrac1{16}\mathbb E_x d_x\psi(x)+o(w).                \tag{5}
$$
The last error is at most $w\mathbb E_y|a_y-1/16|$ by (3). In particular the signed main term uses
$\mathbb E d_x\delta_x=\mathbb E\delta_x^2+(d-1/2)/2\ge-\Delta/2$.
For the positive part it is at least $(w-\Delta)/64$ including the $1/16$, since $X$ attains $w$.

Fix $0<\epsilon<1/64$ and average (2) on the transported law with weight $c=1/\max(p,\epsilon)$. The effect in (5) of inserting $cp$ in the integrand is at most $O(\epsilon^{1/3} w)$ for late terms, with an absolute constant. In fact put $\tau=\epsilon^{1/3}$. On $b<\tau$ the average of $\sum_x\mu(x)|\delta_x|$ is at most $\tau w$ because for each starting vertex $y$ the average over the fresh letter is at most $w$ by Latin uniqueness. On $b\ge\tau,\ p<\epsilon$ use (4) and $|p-b/2|\ge\tau/4$. The probability is at most $16(S_0+w)/\tau^2$ and the integrand is at most $\epsilon/2$. This proves the claimed loss. In particular the estimate on small starting masses uses the fresh letter before any conditioning on survival.

## 5. Charging only positive deviations

With $\rho=\mu 1_{\{\delta>0\}}$, (2) with the two equal arguments in turn gives
$$
 \mathbb E c\|L\mu\|^2 \le S_1/\epsilon+O(\epsilon^{1/3}w)+o(w),
 \qquad
 \mathbb E c\|L\rho\|^2\le S_1/\epsilon .
$$
The first bound uses (5) and the clipping estimate with the signed choice. For every fixed $\epsilon$ the mixed inner product in (2) therefore has weighted mean $o(w)$ by Cauchy. Using that equation with $\lambda=\mu$ and this $\rho$ gives
$$
       (w-\Delta)/64-O(\epsilon^{1/3}w)-o(w)
           \ \le\ \mathbb E cp\sum_x\mu(x)(\delta_x)_+
           \ \le\ S_1/\epsilon+o(w).
$$
First take the sequence limit after division by $w$, then let $\epsilon$ decrease to zero. This contradiction proves (1).

The mechanism also works on a single source with any random subprobability with marginal $a_y/n$ satisfying $\mathbb E|a_y-a|=o(1)$ for some fixed $a>0$, whenever (4) holds with an absolute factor and the target realizes the maximum error. No independence of the two endpoints after a survival conditioning is used. The order of the proof avoids assigning a price proportional to the reciprocal of an arbitrarily small domain.
