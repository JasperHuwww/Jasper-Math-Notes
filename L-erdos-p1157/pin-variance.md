# Isolating one correlation by the three readings of a punctured cube

[PROOF, provisional hand proof] The argument below isolates a single source of the square-root error in [transported overlap §2](transported-overlap.md). One signed first moment can have a large positive contribution. We keep it in the expansion of the nonnegative test and use the orientation in which that contribution is largest.

## 1. Statement and conventions

Use the raw tests of that note. On a partial Latin table with parts $X,Y,Z$ of size $n$ put
$$
   v=\Delta+S_0+S_1,\qquad u=S_2+S_*,\qquad \Delta=(1/2-d)_+ .
$$
Here $d$ is the number of entries divided by $n^2$. The tests $S_j$ use two draws from a raw page followed by $j$ simultaneous matching moves, and $S_*$ uses a punctured cube followed by one change of endpoint through a pair of pages. They count the mass on triples with all three pairs occupied, including actual entries. Take maxima over orientations. Use signs $f=2F-1,g=2G-1,h=2H-1$ on $XY,XZ,YZ$. We use uniform averages unless a matrix, raw measure or weight is displayed.

For any part $X$, $D=(a,b,c)$ is a uniform key on that part, $\lambda_D(s)=H_s(D)/n$ the rectangle count divided by $n$, $b_D=\sum_s\lambda_D(s)$, and
$$
 A(x,s)=n\mathbb E_D\lambda_D(x)\lambda_D(s)=J^X_{xs}/n^4,\qquad
 a_x=n\mathbb E_D\lambda_D(x).
$$
Use $B,C$ on $Y,Z$. All these matrices are symmetric substochastic. Write $c_0=1/16$, and
$$
 t_X=\mathbb E_D(b_D-c_0)^2,\quad t=\max_X t_X,\qquad
 \eta(A,B)=n^{-2}\sum_{x,s,y,t'}A(x,s)B(y,t')
         1_{\{f(x,y)f(s,y)f(x,t')f(s,t')=-1\}}.
$$
We will prove
$$
         \boxed{\quad t+\max_{X,Y}\eta(A,B)\ll v+u+\chi,\quad}       \tag{1}
$$
where $\chi$ is the maximum negative part of the mean product of the two signs incident to the moved vertex in the shifted punctured experiment, before imposing any success event. In fact $t\ll v+S_*+\chi$. The constants are absolute. All estimates are in the original raw measures. The unconditional bound here is $\chi\ll\sqrt v$.

## 2. Global degree tests and paths

We may assume $v$ sufficiently small. Put $w=\max_X\mathbb E_x|d_x-1/2|$ with $d_x$ the vertex degree divided by $n$. We use $w\ll v$ from [transported degree (1)](transported-degree.md) and its identity (2). For any $\rho_D\le\lambda_D$ nonnegative, the signed degrees satisfy
$$
       \mathbb E_{D,y}\left|\sum_x\rho_D(x) f(x,y)\right|^2
       \ll v,                                                       \tag{2}
$$
also on the other side. The positive test is monotone and the correction costs at most $w$. In particular, as in [transported overlap §4](transported-overlap.md), $a_x\ge c>0$ except on $O(v)n$ vertices. This last assertion needs only the qualitative cut estimate there and $w\ll v$. For any fixed $|u_x|\le1$ it follows that
$$
                 \mathbb E_y|\mathbb E_x u_x f(x,y)|^2\ll v .       \tag{3}
$$
Use $\rho_D(x)=\lambda_D(x)c(u_x)_+/a_x$ off the exception and zero on it, then use Jensen, repeat on the negative part and bound the discarded average by $O(v)$. The estimate is uniform over the chosen weight.

The three-step path density $L(y,z)=\mathbb E_{p,w'}H(y,w')H(p,w')H(p,z)$ satisfies
$$
          \|L-1/8\|_2^2\ll v,\qquad \mathbb E L=1/8+O(v).
$$
For the first bound replace $H(y,w')$ by half using (3) at fixed $z$. In the remainder the degree errors on $w'$ cost $O(v)$ pointwise and the final degree error on $z$ has squared mean $O(v)$. For the mean integrate out $y,z$ first. Also
$$
                 \mathbb E b_D=c_0+O(v),\qquad
                 \mathbb E_x(a_x-c_0)^2\ll v .                    \tag{4}
$$
The first is the rectangle density on $YZ$. Indeed the codegree $\mathbb E_z H(y,z)H(p,z)$ is $1/4+O_{L^2}(\sqrt v)$ by (3), and its mean differs from $1/4$ by $O(v)$ by the degree bound. Average its square. The second follows from $a_x=n^{-1}\sum_{(x,y,z)\in T}L(y,z)$ by Cauchy, uniqueness of the owner of $y,z$, and $w\ll v$.

Let $P_D=M_c M_b^{-1}M_a$ with $M_a:Y\to Z$ the partial matching through $a$, and let $\ell_D=|\operatorname{dom}P_D|/n$. Then
$$
             \mathbb E\ell_D=1/8+O(v),\qquad
             \mathbb E(\ell_D-1/8)^2\ll v .                        \tag{5}
$$
The mean is $\mathbb E L$, since each path on the shadow determines its three matching letters. For the square, after any number of steps the surviving uniform submeasure is bounded by $1/n$ pointwise. Test it against the next fresh uniform letter by (3). Each next mass differs from half the preceding mass by $O_{L^2}(\sqrt v)$. The three differences suffice.

## 3. Projections onto two coordinates

Write $\langle\phi\rangle=n^{-5}\sum_{s,y,z}G_7(s,y,z)\phi(s,y,z)$ for the punctured measure, including repetitions. The diagram can be read with any output part. In the $X$ reading
$$
           \langle\phi\rangle=
        \mathbb E_{D,y}\sum_s\lambda_D(s)1_{\{P_D y\ {\rm defined}\}}
                                  \phi(s,y,P_D y).
$$
Consequently
$$
         \langle1\rangle=1/128+O(v+\sqrt{v t_X})                  \tag{6}
$$
by (4),(5) and Cauchy on the product of the two deviations. Denote by $R_{YZ}[\phi]$ the density of the projection of this weighted measure onto $Y,Z$ relative to uniform, thus $R_{YZ}[\phi]=n^{-3}\sum_s G_7(s,y,z)\phi(s,y,z)$. We have
$$
 \begin{split}
 \|R_{YZ}[1]-1/128\|_2^2&\ll v+t_X,\\
 \|R_{YZ}[f]\|_2^2+\|R_{YZ}[g]\|_2^2&\ll v .                     \tag{7}
 \end{split}
$$
At each pair $y,z$ these projections are sums over $D$ taking $y$ to $z$, with factor $1/n^2$. There are at most $n^2$ such keys by determining the last letter. With $b_D$ replaced by $c_0$ the first sum is $c_0L(y,z)$. The error has squared mean at most $t_X$ by Cauchy and at most $n$ inputs per key. For the signed sums use the same Cauchy with (2) over $D,y$ or $D,z$ by injectivity. This proves (7) for all readings.

Closing the $XZ$ pair gives $\langle G\rangle=\mathbb E (b^Y)^2$, by reading with output $Y$. Thus
$$
                   \langle g\rangle=2t_Y+O(v+\sqrt{vt}).           \tag{8}
$$
Here $(b^Y)$ denotes the mass of a uniform $Y$ key. The equality uses (4),(6) and $2c_0^2=1/128$. For a lower bound one can use the $Y$ reading of (6), replacing $t$ by $t_Y$. In particular each such signed mean is at least $-O(v)$.

For the next step let $\rho(y)=\sum_{y'}B(y,y')$. Then
$$
     \|\rho-c_0^2\|_2^2\ll v+t_Y,\quad
     \|B f_s\|_{L^2(s,y)}^2+\|B h_z\|_{L^2(y,z)}^2\ll v,           \tag{9}
$$
where $f_s(y)=f(s,y)$ and $h_z(y)=h(y,z)$. Indeed $\rho(y)-c_0a_y=n\mathbb E_E\lambda_E(y)(b_E-c_0)$ has squared mean at most $t_Y$ by Cauchy and $a_y,b_E\le1$. For the other two use (2) in the same argument. In addition $\mathbb E_{s,y}Bf_s(y)$ and $\mathbb E_{y,z}Bh_z(y)$ are $O(v)$ by $w\ll v$ and $\rho\le1$.

## 4. Paying the errors with the largest variance

Shift $y$ to $y'$ with weight $B(y,y')$ in the punctured measure. Write $[\ ]$ for this subprobability integral, and $f'=f(s,y')$, $h'=h(y',z)$. Two quadratic terms are $O(v)$ in absolute value. Indeed
$$
 \begin{split}
 [f'g]&=\mathbb E_{s,y} (B f_s)(y)R_{XY}[g](s,y),\\
 [gh']&=\mathbb E_{y,z} (B h_z)(y)R_{YZ}[g](y,z).
 \end{split}                                                       \tag{10}
$$
Use (7),(9). The term $[f'h']$ uses the same $y'$ in both factors. Put $\chi=\max(-[f'h'])_+$ over the choices of the moved vertex. Opening the $X$ key gives
$$
     [f'h']=\mathbb E_{D,y'}\left(\sum_s\lambda_D(s)f(s,y')\right)
           \left(\sum_{y\in\operatorname{dom}P_D} B(y',y)h(y',P_D y)\right).
                                                                    \tag{11}
$$
This gives $\chi\ll\sqrt{v\,\omega}$ by (2), where $\omega\le1$ is the maximum mean square of the second factor over all orderings. The marginal bound on $B$ alone does not give $\omega\ll v$.

The linear terms obey
$$
      [f'],[h']=O(v+\sqrt{v t}),\qquad
      [g]=2c_0^2 t_Y+O(v+\sqrt{v t}).                              \tag{12}
$$
For $[f']$ replace $R_{XY}[1]$ in (10) with its constant approximation from (7), paying $O(\sqrt{v(v+t)})$ by (9), and use the final mean estimate in §3. Use $R_{YZ}[1]$ for $[h']$. For $[g]=\langle \rho(y) g(s,z)\rangle$ replace $\rho(y)$ by $c_0^2$ using $R_{YZ}[g]$ and (7),(9), and apply (8).

Expanding the three factors gives the exact identity
$$
     2[1_{\{f'gh'=1\}}]+[g]+[f'h']
              =8[F(s,y')G(s,z)H(y',z)]-[f']-[h']-[f'g]-[gh'] .
$$
Choose $Y$ with $t_Y=t$. Drop the nonnegative parity error and absorb the $O(\sqrt{v t})$ term against $c_0^2 t+O(v)$. This gives $t\ll v+S_*+\chi$. Going back to each orientation, we obtain
$$
                [1_{\{f'gh'=1\}}]\ll v+S_*+\chi.                  \tag{13}
$$
Apply the argument of [transported overlap §2](transported-overlap.md) with (13) in place of its original parity estimate. For precision, at fixed $D,E$ let $m$ be the mass of $\lambda_E$ in the domain of $P_D$. The minimum raw disagreement of $f$ with a sign product on $\lambda_D\times\lambda_E$, multiplied by $m$, is bounded by the conditional error on the left of (13), by using $-g(s,z)h(y',z)$ at every defined path. The four-corner loss is at most four times the minimum disagreement times $b_D b_E$. On $m\ge b_E/16$ this suffices. On $m<b_E/16$ use $b_D^2 b_E^2\le256(m-b_E/8)^2$, of mean $O(v+S_2)$ by (3) there. This proves (1).

## 5. On the sign of the remaining term

With $W$ the weight of the positive parity event in (13), set
$$
         W_-=[1_{\{g=-1,\ f'h'=-1\}}].
$$
Then $[f'h']+[g]=2W-4W_-$. This identity explains why looking only at successes with the unchanged pair occupied need not estimate (11) from below. In (11) one may also use the shifted parity error to replace the second factor. Write $a_D(y)=1_{\{P_D y\ {\rm defined}\}}$ and $u_D(y')$ for the second parenthesis in (11). The following estimate requires no smallness of $S_7$:
$$
 \mathbb E_{D,y'} b_D^2 u_D(y')^2
 \le 2\mathbb E_{D,y'}\left(\sum_{y} B(y',y)a_D(y)
                  \sum_s\lambda_D(s) f(s,y')g(s,P_D y)\right)^2+8W.
$$
Only defined paths are evaluated. This follows by adding the two sign expressions inside the sums, using that the sum of two signs has magnitude two exactly when they agree, and bounding its square by twice its absolute value after averaging. The right side still contains the possible dependence of the sign vectors on the same key. No $O(v)$ bound on the correlation in (11) is inferred here.
