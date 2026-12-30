# Quadratic tests inside an orbit at the relative half bound

[PROOF, provisional, priority independent review] This extends [orbit cap §§7–8](orbit-cap.md) to quadratic phases for a fixed odd prime. The new input is a high moment on random affine subspaces after deleting large Fourier coefficients. No polynomial density Hales–Jewett conjecture is used.

## 1. Statement

Use the arbitrary partial Latin lifts, retained indicator $f$, outer points $P=(x,y)$, rectangle $R,S$ and signed internal average $e(P)$ of [orbit cap §§1,7](orbit-cap.md). Assume the same subcubic count and that the class-two base has derived group $Z$ an elementary abelian $p$-group for a fixed odd prime $p$. Ranks, the exponent of the base and the fibre sizes are unrestricted. Write $P+k=(xk,yk)$ for $k\in Z$.

Fix $s$. For each $P$ allow **any** polynomial map $Q_P:Z\to\mathbb F_p^s$ of total degree at most two and any function $W_P:\mathbb F_p^s\to[0,1]$. Then
$$
          \mathbb E_P\sup_{Q_P,W_P}
              \left(\mathbb E_{k\in Z} e(P+k)W_P(Q_P(k))\right)_+
                         =o(1),                                  \tag{1}
$$
uniformly in the rectangle. At full padded density tending to half this implies
$$
          \mathbb E_P\max_{\deg q\le 2}
              \left|\mathbb E_{k\in Z}e(P+k)\exp(2\pi i q(k)/p)\right|
                         =o(1)                                    \tag{2}
$$
for scalar polynomials $q$. Indeed take half of one plus a phase-aligned cosine and use the absolute orbit balance of orbit cap §1. The conclusion also applies after transferring from an arbitrary group to such a quotient via its table.

## 2. A random linear sampler with a small exceptional set of translates

Let $Z$ be any finite vector space over $\mathbb F_p$. Fix $C>0$ and $\lambda>0$. For every sufficiently large $r=r(p,C,\lambda)$ (and all larger ranks) and **each** real $|g|\le1$ on $Z$, with probability tending to one uniformly in the choice of $Z,g$ a uniform linear map $T:\mathbb F_p^r\to Z$ satisfies
$$
       \Pr_{t\in Z}
        \left\{\left|\mathbb E_{a\in\mathbb F_p^r}g(t+Ta)
                              -\mathbb E g\right|>\lambda\right\}
                                \le p^{-Cr}.                       \tag{3}
$$
Here $g$ is fixed before sampling. The assertion is not simultaneous in all functions. There is no injectivity requirement on $T$.

Use normalized expectations in the original group and counting measure in the dual, so $\sum|\widehat g|^2\le1$. Let $\epsilon=p^{-r/4}$. Set $h$ to the Fourier part with nonzero frequencies of modulus at most $\epsilon$. It is real by conjugate symmetry and
$$
        \|h\|_2\le1,\qquad \|\widehat h\|_\infty\le\epsilon,\qquad
                     \|h\|_\infty\le 3/\epsilon .                 \tag{4}
$$
Indeed the removed large coefficients have total absolute value at most $1/\epsilon$. Each large nonzero frequency vanishes on the image of $T$ with probability $p^{-r}$. Outside probability $p^{-r}\epsilon^{-2}$ none does, so the centered average in (3) is exactly the affine average of $h$ for **every** $t$.

For each fixed integer $b\ge1$ we claim
$$
          \mathbb E_{T,t}\left|\mathbb E_a h(t+Ta)\right|^{2b}
                        \le O_{p,b}(p^{-rb/2}).                   \tag{5}
$$
Expand using independent $a_1,\ldots,a_{2b}$. The probability that the columns $(1,a_i)$ have rank $2b-j$ is at most $O_{p,b}(p^{-rj})$. Choose a spanning sublist and note that each of the $j$ remaining independent draws must hit a space of at most $p^{2b}$ points.

For any such tuple, expand the product of $h$ in characters and average over independent uniform $t$ and columns of $T$. Exactly the frequency lists $\xi_i$ satisfying $\sum_i (1,a_i)\otimes\xi_i=0$ remain. They are parametrized bijectively by $j$ free dual vectors. Thus the sum consists of $2b$ factors $\widehat h$ evaluated at linear forms in these vectors, the coefficient rows spanning $\mathbb F_p^j$. A zero row gives zero. Otherwise use $j$ independent forms as the new coordinates $z_1,\ldots,z_j$. Among the remaining forms take a maximal independent list of length $k\le j$ and write $v=Lz$ for their values. All $2b-j-k$ further factors depend only on $v$. Define
$$
                     A(v)=\sum_{z:Lz=v}\prod_{i=1}^j\widehat h(z_i).
$$
The inverse Fourier transform of $A$ on $Z^k$ is $\prod_{i=1}^j h((L^{\mathsf T}x)_i)$, by the character pairing. Consequently $\|A\|_{\ell^2}\le\|h\|_\infty^j$. The second list contributes $\prod_{i=1}^k\widehat h(v_i)$ with $\ell^2$ norm at most one. Bound the other factors pointwise and use Cauchy in $v$. The absolute value of the original **signed sum** is at most
$$
          (3/\epsilon)^j\epsilon^{2b-j-k}
                      \le 3^j\epsilon^{2b-3j}.                    \tag{6}
$$
This takes absolute values only after summing the first basis on each fibre. The estimate includes $k=0$ with one empty tuple. Since $p^{-rj}\epsilon^{2b-3j}=p^{-rb/2-rj/4}$, summing proves (5). By Markov the probability of violating (3) is at most
$$
       p^{-r/2}+O_{p,b}\left(\lambda^{-2b}p^{-r(b/2-C)}\right).
$$
Take $b>2C$. This proves (3). A second moment without the large-frequency exclusion would not give arbitrary $C$.

## 3. Freezing the same polynomial values on the sample

Suppose (1) fails. At a positive density of points $P$ choose a witness with
$$
           g_P(k)=e(P+k) W_P(Q_P(k)),\qquad \mathbb E g_P\ge\eta>0.
$$
One may take $W_P$ to be an indicator since the maximization is linear with independently choosable weights. Fix the finite action samplers in [orbit cap §§2–3](orbit-cap.md) at excess $\eta/2$. Let $N$ be the number of ordered starting word pairs there. All these choices precede $r$.

Choose $C>3(p-1)sN+2$, use (3) at $\lambda=\eta/4$, and take a sufficiently large fixed $r$. By averaging take **one** $T$ for which (3) holds for a positive density of witness points. Retain one positive-density class $E_0$ with exactly the same function
$$
           A(a)=W_P(Q_P(Ta)),\qquad a\in\mathbb F_p^r .
$$
There are at most $2^{p^r}$ possibilities, a fixed number. At each retained point allow the translations
$$
             D_P=\{u: Q_P(u+Ta)=Q_P(Ta)\quad\forall a\}.
$$
Apply [central words §7](central-words.md) with $H_P=G/G'$, discrete target, tolerance less than one and the vector of all $Q_P(u+Ta)$ as the local test in the variable $u$. Its degree is at most two even after translation, and its range has bounded size for these fixed parameters. Thus the enlarged set $\bigcup_{P\in E_0}(P+D_P)$ contains **all** the required word positions with a uniform positive probability. The original points themselves need no neighbourhood inside $E_0$.

## 4. Paying only linearly many scalar constraints

For a good word draw write its positions as $P_j+b_j$ with $P_j\in E_0$ and $b_j\in D_{P_j}$. Seek a common shift $t$ in
$$
                        \mathcal S=\bigcap_j(D_{P_j}-b_j).
$$
Zero belongs to this set. For one $Q=Q_{P_j}$ the conditions on $u=b_j+t$ are equivalent to
$$
           Q(u)=Q(0),\qquad
           \partial Q(u,T e_i)=0\quad(1\le i\le r),
$$
where $\partial Q(u,v)=Q(u+v)-Q(u)-Q(v)+Q(0)$ is bilinear. Thus the indicator of $\mathcal S$ is a polynomial of degree at most $(p-1)sN(2+r)$, multiplying factors $1-F^{p-1}$ for the scalar equations $F=0$. Since it is one at zero, it follows that
$$
                      \Pr(\mathcal S)\ge p^{-(p-1)sN(2+r)}.         \tag{7}
$$
Indeed reduce by $x_i^p=x_i$, which cannot raise total degree. Fix a monomial of maximal total degree with nonzero coefficient. For every assignment to the variables outside its support its coefficient persists. The reduced polynomial on the support is nonzero as a function by univariate interpolation and induction. The support size is at most the degree, proving (7).

With uniform $t\in\mathcal S$, at each slot $b_j+t$ has density at most $p^{(p-1)sN(2+r)}$ relative to uniform. Consequently, by (3), the average over $t$ of the sample mean of $g_{P_j}$ at $b_j+t$ is at least $\eta/2$ for large fixed $r$. Here the bad fraction is bounded by $p^{(p-1)sN(2+r)-Cr}$, the good lower bound is $3\eta/4$ and the bad values are bounded by one. But this average is exactly
$$
                    \mathbb E_{t\in\mathcal S,a}
                         e(P_j+b_j+t+Ta)\, A(a).                  \tag{8}
$$
In particular $\mathbb E_a A(a)>0$. Draw $a$ with probability proportional to $A(a)$, independently of $t$. Dividing (8) by $\mathbb E A\le1$ preserves the positive lower bound. The common shift $t+Ta$ therefore works for every term in the starting box mixture of [orbit cap (2)](orbit-cap.md).

Finish as in orbit cap §7. This shift law is held fixed across the box and independent of the action step given the full draw. It is dominated by the reciprocal of (7) times uniform, by conditioning on $a$. The loss is independent of the orders along the sequence. Hence the final averaged score still tends to zero, contradicting the action lower bound at excess $\eta/2$.

The proof uses the polynomial degree in two different places. The word theorem permits any fixed degree. The linear cost in (7) uses the **quadratic** hypothesis. At degree three the number of scalar conditions from the free sample can grow quadratically in $r$, which (3) alone does not handle.


## 5. A one-sided uniformity conclusion

[PROOF mod LIT] By the finite-field inverse theorem, (2) implies
$$
      \mathbb E_P\|k\mapsto e(P+k)\|_{U^3(Z)}=o(1)
$$
at density tending to half. See [Tao–Ziegler, Conjecture 1.7 and Theorem 1.9](https://arxiv.org/pdf/0810.5527#page=3) with $d=3$, $p\ge3$. At this degree the phase has a constant multiple representation by an ordinary quadratic over $\mathbb F_p$: its second differences are a symmetric bicharacter, and subtracting the phase of half its diagonal leaves constant first differences. Thus (2) indeed controls the inverse conclusion.

Even without saturation there exist functions $-1/2\le d_P\le0$ on $Z$ such that
$$
          \mathbb E_P\|e(P+\cdot)-d_P\|_{U^3(Z)}=o(1).             \tag{9}
$$
Fix a tolerance. For every $P$ separately start with the trivial partition and refine by one quadratic each time the difference between $e(P+\cdot)$ and its conditional mean has $U^3$ norm above tolerance. That difference is bounded by one. The inverse theorem supplies a phase of correlation bounded away from zero depending only on the tolerance and $p$. Adding the underlying quadratic to the partition gains at least the squared correlation in the mean square of the conditional mean by orthogonal projection. Thus a bounded number $s$ of steps suffices, independently of $P$. The final conditional mean $m_P$ has $\mathbb E_{P,k}(m_P(k))_+=o(1)$ by (1), taking $W_P$ to select its positive atoms. Set $d_P=\min(m_P,0)$. The $U^3$ norm of the discarded part tends to zero in mean by bounding seven cube factors by one and averaging the remaining factor. Send the tolerance slowly to zero to get (9). The functions can be chosen consistently up to translation by choosing a representative in each orbit and translating its resulting approximation. The positive mass and the norm errors are invariant under these translations.

For example with no initial rectangle write $a(P)=\mathbb E_{i,j}f(P,i,j)$. On a uniformly sampled central orbit take a uniform affine three-dimensional cube $k_\varepsilon=k_0+\sum_{j=1}^3\varepsilon_j t_j$ with independent uniform parameters in $Z$. Then
$$
      \mathbb E_{P,k_0,t_1,t_2,t_3}
                \prod_{\varepsilon\in\{0,1\}^3} a(P+k_\varepsilon)
                                  \le 2^{-8}+o(1).
$$
Replace one factor at a time by $1/2+d_P$ using (9) and the Gowers cube Cauchy–Schwarz inequality, which follows by three successive applications of Cauchy–Schwarz, splitting opposite faces in each direction. All replacement factors lie in $[0,1/2]$. At saturation use $d_P=0$ to obtain equality up to $o(1)$, also for every prescribed occupied/unoccupied pattern on the cube using independent internal samples at the eight corners. These cubes are simultaneous central translations in the orbit. No identification with a matched square is asserted.

## 6. Finite checks

[DATA] [Checker](check_orbit_moments.py), seed 11571025. Exact integers verified 11,386 affine tuple identities (including all repetitions in the indicated parameter grids), 3,616 signed pushforward evaluations and 8,100 shifted quadratic systems. All 448 surviving shifts preserved the full sample pattern. The signed pushforward tests include empty second lists. These are checks of the local identities, not of the asymptotic conclusion.
