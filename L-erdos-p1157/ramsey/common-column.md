# An anchored common-neighbor bound at .370

[PROOF, provisional, priority independent review] In [adjacent holes](adjacent-holes.md) replace the conditional threshold $.372$ by $.370$. We give a shorter scalar step using a column selected after comparing the second moments on the two sides. There is no assumption of asymptotic regularity above the degree threshold.

## 1. A column with controlled average neighbor degree

Use [adjacent holes §§1–3](adjacent-holes.md) with
$$
      d=.37,\qquad \lambda=1-2d=.26,\qquad
      L=\lambda(1-d)-d^2=.0269.
$$
Assume for contradiction that the graphs and the edge-indexed nearly empty rectangles there exist. The cap (2) uses only $3d>1$ and $\lambda>0$, so still holds. Transpose the graph and its attached rectangles if necessary so the column degree second moment is at least the row degree second moment. With $r(y)=\mu(N(y))$ and $\rho(x)=\nu(N(x))$ we have
$$
       \int\left(\int_{N(y)} \rho(x)\,d\mu(x)-r(y)^2\right)d\nu(y)
           =\int \rho^2\,d\mu-\int r^2\,d\nu\le0 .
$$
The discarded columns in adjacent holes §3 have total measure $o(1)$ and the integrand is bounded. Select a good column $y$ with the integrand at most $o(1)$. Write $D=N(y)$ and $r=r(y)\ge d-o(1)$. The fraction
$$
                k(t)=\frac{\mu(N(t)\cap D)}{r}
$$
then satisfies $\int k\le r+o(1)$. This choice of orientation does not change the prescribed unordered pair of axes in the application.

## 2. Two profiles on this column

Take the good edges $e=(x,y)$ at the chosen column. Average $1_{S_e}$ and $1_{T_e}$ over $x$ on the good portion of $D$ with normalized measure to get $p$ and $q$. As in adjacent holes §§2–3, set
$$
      A=\int p^2,\quad B=\int q^2,\quad
      W=F^*p,\quad g=(\lambda(1-q)-W)_+ .
$$
Pass to a further subsequence taking limits of $r,A,B$ and the law of $(q,k,g)$, which is supported on a fixed compact box. In the following inequalities integrals are in the limit. The earlier estimates give
$$
\begin{gathered}
   d\le r\le 1-d,\quad A\ge\frac{d^2}{1-r},\quad
   \int q=d,\quad \int k\le r,\quad q+k\le1,\quad
   0\le g\le\lambda,\quad \int g\le L,\\
   I=\int qk\ \ge\ \lambda-L/r,\qquad
   B\le d-\lambda+L/r,\qquad
   \lambda(A-B)\le\int qg .                                       \tag{1}
\end{gathered}
$$
For clarity, $q+k\le1$ follows from the anchor test at $x$ in (1) of adjacent holes, by averaging $1_{T_e}(t)F(x,t)$ as in its (3). Before using this bound, $\int_{X\setminus D}Fq$ has lower bound $d^2-rI$ from column degrees and upper bound $\lambda(1-r-d)$ from the cap and the anchor at $y$. This proves the claimed lower bound for $I$. Now $I\le d-B$. The final inequality of (1) compares the two evaluations of $\int p Fq$ as in adjacent holes (6).

## 3. A one-sided square

Put $c=.475$. For $q+k\le1$ in the unit square,
$$
          (q-c)_+^2\le c^2k+(1-c)^2 q-qk.
$$
For fixed $q$ check the two endpoints $k=0,1-q$. The latter gives $(q-c)^2$ exactly. The former dominates the positive-part square since $q-c\le q(1-c)$ for $q\ge c$. Thus
$$
      0\le\int (q-c)_+^2\le
      \Delta(r)=c^2r+(1-c)^2d-\lambda+L/r .
$$
This convex function is strictly negative at $d$ and $r_0=.408$, so $r>r_0$. With $w=5/2$, Young's inequality yields
$$
      \int qg\le cL+\frac{\lambda L}{2w}+\frac w2\Delta(r).
$$
Here $g^2\le\lambda g$. By (1) the function
$$
   H(r)=\lambda\left(\frac{d^2}{1-r}-d+\lambda-\frac{L}{r}\right)
                 -cL-\frac{\lambda L}{2w}-\frac w2\Delta(r)
$$
must be nonpositive. However $H(r_0)>.00024$, and
$$
 H'(r)=\frac{\lambda d^2}{(1-r)^2}
       +\frac{(\lambda+w/2)L}{r^2}-\frac w2 c^2
       \ge 8\min(\lambda d^2,(\lambda+w/2)L)-\frac w2c^2>0
$$
by convexity of the inverse square. This contradiction proves the assertion. [Exact calculations](check_common_column.py) use rational arithmetic.

## 4. Consequences and limits

All applications of [adjacent holes §§5–6](adjacent-holes.md) follow with the new constant, including the version with a fixed pair of axes and the simultaneous preparation transfer. The density-only result remains [cyclic rows](cyclic-rows.md). A gap remains even for the weighted bipartite problem between the three equal diagonal blocks at $1/3$ and the present obstruction at $.370$.
