# From a weighted column profile to the whole triple system

[PROOF, provisional hand proof] This consequence of [weighted shadow](weighted-shadow.md) concerns all blocks, including those outside the sampled columns. It combines a single-system sail exclusion with the one-sided cut bound and local triangle bound of [half cap](half-cap.md). We give an explicit constant below $1/5$. The hypothesis on the sampled profile is additional.

## 1. Statement

Consider linear triple systems $\mathcal H$ of order $n\to\infty$ with no four distinct blocks on at most seven points. Write $S$ for the symmetric zero-diagonal matrix of pairs in blocks. Let $\pi$ be any distribution on the points, possibly varying with the system. Set
$$
   r(x)=\sum_i\pi_i S_{ix},\quad d_i=\mathbb E_x S_{ix},\quad
   (d,a,b)=\mathbb E_x(r,r^2,r^3),\quad P=\sum_i\pi_i^2d_i,
   \quad \Gamma=\tfrac92d-6a-b+4P .
$$
Here and below ordinary vertex averages are uniform. Assume $d\to d_0>0$ and $\Gamma\to0$. Then $d_0\le1/2$. Put $q=1-2d_0$. We prove
$$
 \begin{split}
        \limsup\min_i d_i&\le q,\\
        \limsup\frac{6|\mathcal H|}{n^2}
                   &\le \frac{479107}{2400000}(1-q)^2
                                         +\frac32 q-q^2 .          \tag{1}
 \end{split}
$$
In particular at $d_0=1/2$ the whole system has minimum normalized shadow degree tending to zero and limiting upper linear density less than $1/5$. Thus a positive minimum degree on a candidate dense core forbids this endpoint of the weighted moment test, even for arbitrarily concentrated samplings. For large $q$ the unconditional upper bound $1/3+o(1)$ in half cap is stronger.

## 2. Projecting the sail exclusion

Let
$$
 K(x,y)=\mathbb E_{i\sim\pi}(S_{ix}-r(x))(S_{iy}-r(y)).
$$
The mean square of $K$ on two independent uniform points equals the mean square under $\pi\times\pi$ of the doubly centred matrix $c_{ij}=\mathbb E_x S_{ix}S_{jx}$. This follows by expanding the two squares. Double centring is the product of the two commuting orthogonal projections subtracting the separate means. It kills $(d_i+d_j)/3$, so [weighted shadow (4)](weighted-shadow.md) yields
$$
  \mathbb E K^2
       \le\mathbb E_{ij}(c_{ij}-(d_i+d_j)/3)^2
       \le (2\kappa+P)/3\le\Gamma/3 .                             \tag{2}
$$
Here $\kappa=d-3a/2+P/2$. The middle inequality uses absolute differences at most one.

For any actual block $\{x,y,z\}$, no point $i$ sees all three in $S$. An interior point misses itself, and an exterior point would complete three distinct spokes forming a forbidden four-set with the block. Thus
$$
             r(z)(r(x)+r(y)-1)\le |K(z,x)|+|K(z,y)| .             \tag{3}
$$
Indeed $S_{iz}(S_{ix}+S_{iy})\le S_{iz}$. This argument uses the one ground set.

By [triangle coupling (5)](triangle-coupling.md) the uniform law of $r$ tends to $q\delta_0+(1-q)\,ds$ on $[0,1]$, since $\delta\le\Gamma$. This also proves $q\ge0$. Take a threshold $\eta\downarrow0$ sufficiently slowly that
$$
 V=\{x:r(x)\ge\eta\},\quad |V|/n\to 1-q,\quad
 r\mid V\ \Longrightarrow\ \mathrm{Uniform}[0,1],\quad
                        \sqrt\Gamma/\eta\to0.
$$
One may use successively the fixed continuity thresholds $1/j$ and let $j$ grow by diagonal selection. Keep the system induced on $V$, so each kept pair must be completed **inside** $V$. Put $M=|V|$. By (3), its shadow $S'$ satisfies
$$
       \frac1{M^2}\sum_{x,y\in V}S'_{xy}(r(x)+r(y)-1)_+=o(1).        \tag{4}
$$
Indeed, in ordered blocks each ordered pair on the right of (3) occurs at most once in each indicated position, by linearity. Use Cauchy and (2) before dividing by $\eta$.

Order $V$ by increasing $r$ and use equal intervals on $[0,1]$ in this order. The interval coordinate $s$ differs from its vertex value $r$ by $o(1)$ uniformly, since the empirical distribution functions approach the continuous uniform distribution uniformly, as is also seen by using any fine fixed mesh. Consequently $S'$ in these coordinates has $o(1)$ integral on $s+t>1$. First exclude $s+t>1+\epsilon$ using (4), then bound the remaining strip by its area.

## 3. Analytic model on the positive part

Use [half cap §§1–3](half-cap.md) on the induced system. There are symmetric functions $W$ on the ordered unit square such that
$$
        0\le W\le1/2,\qquad W(s,t)=0\ \text{if }s+t>1,
                    \qquad \|S'-W\|_{\rm cut}=o(1).              \tag{5}
$$
We use normalized cut norm throughout. Indeed take the models of half cap (6) and set them to zero above the support triangle. This costs $o(1)$ by approximating that region by a finite union of rectangles up to arbitrarily small area and using the preceding conclusion about $S'$. All functions below may depend on $n$.

Put $D(s)=\int W(s,t)\,dt$ and $\mathcal T(s)=\int W(s,t)W(t,u)W(u,s)\,dt\,du$. We need the local form
$$
                       \int(\mathcal T-D^2/4)_+=o(1).             \tag{6}
$$
In the actual shadow the neighbours of a vertex form pairs by its incident blocks. Between two such pairs there is at most one shadow edge, since two completions would give a forbidden four-set. Thus at degree $2k$ there are at most $k+\binom k2$ unordered edges inside the neighbourhood. In normalized ordered units the triangle value there is at most the squared degree divided by four plus $O(1/M)$. To transfer this with an arbitrary root indicator, telescope the triangle or two-edge path one edge at a time. Fixing every other variable leaves a product of two $[0,1]$ tests on the removed edge, costing at most the cut error by layer cake. Take the root indicator of $\mathcal T>D^2/4$. This proves (6).

We first obtain the minimum degree bound in (1). In $V$ take the top $\alpha$ fraction in the order, for fixed $0<\alpha<1$. Their average degree in $S'$, in units of $n$, is at most $\alpha/2+o(1)$ by (5). For a point in this fraction, each discarded incident block uses at least one neighbour outside $V$. The total lost degree there is therefore at most twice its number of shadow neighbours outside $V$. By the one-sided rectangle bound on the **original** system this costs at most $q+o(1)$ in mean normalized degree. Let $\alpha$ decrease to zero.

To prove the other bound it suffices to show
$$
                     \int W\le479107/2400000+o(1).               \tag{7}
$$
In fact, each block meeting both $V$ and its complement contributes four ordered cross pairs. Their total number is at most $q(1-q)n^2+o(n^2)$ by the original rectangle bound. Such blocks contribute at most $3q(1-q)/2+o(1)$ to the normalized whole density. Blocks entirely on the complement contribute at most $q^2/2+o(1)$. The rest are counted by (7) in units of $M^2$. This gives (1).

## 4. Three bounds on the degree above the median

Write $A=[0,1/2]$, $B=(1/2,1]$ and, for $0\le t\le1/2$, put
$$
     f(t)=D(1-t),\quad F=\int_0^{1/2}f(t)\,dt,\quad
     e(t)=\int_{[0,t]^2}(1/2-W),\quad e=e(1/2).
$$
There are no $B$ to $B$ edges in $W$. Therefore $\int W=1/8-e+2F$. Directly $f(t)\le t/2$. Furthermore
$$
                            f(t)^2\le e(t)+\xi(t),               \tag{8}
$$
where $\xi\ge0$ has integral $o(1)$. Indeed all neighbours of $1-t$ are in $[0,t]$, so
$$
      \mathcal T(1-t)\ge f(t)^2/2-e(t)/4 .
$$
Bound the product of the two incident entries by $1/4$ in the subtracted term. Now use (6), with $\xi(t)=4(\mathcal T(1-t)-f(t)^2/4)_+$. For a first estimate (8) gives $f(t)\le\min(t/2,\sqrt e)+\sqrt{\xi(t)}$, hence $\int W\le5/24+o(1)$ by maximizing $1/8-e+2\int_0^{1/2}\min(t/2,\sqrt e)\,dt$.

For a sharper estimate we need two different upper bounds on $e(t)$. The first uses the actual blocks before cut approximation,
$$
                     e(t)\le(t-1/4)^2+1/16-F+o(1)                \tag{9}
$$
uniformly in $t$. To see this, $F$ counts ordered incidences from $B$ to $A$ up to $o(1)$ by (5). The actual system has $o(M^2)$ blocks containing two or more points of $B$. Each block with just one point of $B$ supplies two incidences and also two ordered pairs in $A$. Unless a low point is in $(t,1/2]$, both pairs lie in $[0,t]^2$. The loss is at most twice the ordered mass from $(t,1/2]$ to $B$. By (5) this is at most
$$
                    2\int_t^{1/2}(1/2-s)/2\,ds+o(1)
                          =(1/2-t)^2/2+o(1).
$$
Rounding the interval endpoints in the discrete system costs $O(1/M)$ uniformly. Thus $\int_{[0,t]^2}W\ge F-(1/2-t)^2/2-o(1)$, proving (9).

The second bound uses roots in $A$ near its right endpoint. At $s=1/2-u$ write $b(s),h(s)$ for the degrees into $A,B$ respectively. We have $h(s)\le u/2$. Considering only the neighbours in $A$ in (6) gives
$$
            2b^2-e\le (b+h)^2+\omega(s),
          \qquad \omega(s)=4(\mathcal T(s)-D(s)^2/4)_+ .
$$
For any fixed $c>0$, completing the square and bounding the square root by its tangent gives
$$
 b(s)\le h+\sqrt{e+2h^2+\omega(s)}
           \le u/2+c/2+(e+u^2/2+\omega(s))/(2c).
$$
For $v(t)=\min(r_0,1/2-t)$, with $0<r_0<1/2$, the rows $s\in(1/2-v(t),1/2]$ are disjoint from $[0,t]$. Charge just these rows in $e-e(t)$, keeping all columns of $A$ in the charge. Integration gives uniformly
$$
  e(t)\le e\left(1+\frac{v(t)}{2c}\right)
       -\left[(1/4-c/2)v(t)-v(t)^2/4-v(t)^3/(12c)\right]+o(1).    \tag{10}
$$
Both estimates are upper bounds. In particular (9) pays for a low pair required by a high neighbour, whereas (10) reserves missing low pairs near the median.

## 5. A rational certificate

Use the constants
$$
       a_0=0.24,\quad b_0=0.32,\quad p=0.12,\quad c=0.16,
                \quad r_0=0.12,\quad L=27/160 .
$$
On $[0,a_0]$ bound $f$ by $t/2$. On $[a_0,b_0]$ use $2pf\le p^2+f^2$ with (8) and (9). On $[b_0,1/2]$ use $2Lf\le L^2+f^2$ with (8) and (10). Write $s_0=1/2-b_0$ and $g_j=\int_{b_0}^{1/2}v(t)^jdt=s_0r_0^j-jr_0^{j+1}/(j+1)$. The resulting inequality is
$$
 HF\le K+\frac{s_0 L^2+e(s_0+g_1/(2c))-R}{2L}+o(1),
$$
where
$$
 \begin{split}
 H&=1+(b_0-a_0)/(2p)=4/3,\\
 K&=a_0^2/4+
   \frac{(b_0-a_0)(p^2+1/16)+((b_0-1/4)^3-(a_0-1/4)^3)/3}{2p}
      =1823/45000,\\
 R&=(1/4-c/2)g_1-g_2/4-g_3/(12c)=2007/1000000.
 \end{split}
$$
Since $LH=s_0+g_1/(2c)$, substitution cancels $e$ completely,
$$
         \int W=1/8-e+2F
             \le 1/8+(2K+s_0L-R/L)/H+o(1)
             =479107/2400000+o(1)<1/5
$$
for sufficiently large systems. This proves (7) and (1). No optimality of the constants is claimed.

[DATA] [Local checker](code/check_codex_ambient_profile.py) verified the rational certificate and the finite sail projection, degree-loss and low-pair charges on 2272 labelled linear systems through order seven satisfying the local checks. The subset tests form actual induced triple systems before taking their shadows. They do not certify the limiting argument.
