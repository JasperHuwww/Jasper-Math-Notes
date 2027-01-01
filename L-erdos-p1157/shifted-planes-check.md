# Cross-check on the last shifted-plane inequality

Local hand check, 2027-01-01. This concerns [shifted planes §§2–5](ramsey/shifted-planes.md) from the separate Ramsey line. The four-space inequality and the earlier structural results are inputs. I read the first checker source and recomputed the last scalar comparison separately. I did not repeat the finite profile enumeration or recheck the full transfer.

For $J,T,R$ the three mutually exclusive classes, the four shifted coordinates at $R$ equal $-1/8$ each. Within a four-space the squared distances for $JT,JR,TR$ are $1,21/16,1/16$, since all the $J$ planes there have one owner. This gives
$$
       m(15-m)+mr/4+r(15-r)/16
$$
on unordered pairs. The C++ expression for the shifted gap is 960 times the claimed difference. The marked intersection term uses ordered pairs. In the normalization with one plane owned by zero, $g=m\cdot\texttt{a.Q}$. Every indicator plane owns its intersection line in colour zero, and this line is marked on the other side exactly when the other plane has four lines of owner zero. The first implementation adds twice the previous multiplicity at a marked line for $h$.

For a function on three-spaces extend to ordered spanning triples by zero on dependent triples. A nonzero frequency triple has at most three of the seven nonzero linear combinations zero. The invariant squared Fourier mass with third frequency zero thus gives the conditional variance bound $3/7$. Multiplying the resulting $4/7$ variance loss by $2\cdot105$ gives 120 for the sum of shifted variances. On the common line the mean product of the two marks minus the mixed term is at least $-\mathbb E P_L^2/4$. The same Fourier calculation on the four original indicators gives $\mathbb E P_L^2\le p-4v/7$ since different owners cannot share an indicator pair. Thus the scalar lower bound on $a$ from (7) is
$$
  L(p,v,\rho)=\frac8{637}\left[
    120(v+p\rho/4+\rho(1-\rho)/16)
     -\frac{17430}{1280}(p-4v/7)-\frac{37}4(1-p)\right].
$$

One dependency in the last comparison can be dropped. Under $p_c\le.30$ use $v\ge.70p$. For $p\ge1/2$ drop the nonnegative $\rho$ terms entirely. Then $L(p,.70p,0)$ is increasing with value $>.418$ at $1/2$. This excludes that interval when $a\le.311$ without the separate input $v\le a$. For $.327\le p\le.5$ use $v\ge p-.30^2-(p-.30)^2$ and $\rho\ge.689-p$ as in shifted planes. The derivative in $\rho$ has the sign of $4p+1-2\rho>0$. After substitution the quadratic is concave, with the two exact endpoint values
$$
                 793482349/2548000000,\qquad 4552007/9100000.
$$
This agrees with the draft. The final conversion $(17055/512)/(6\cdot3^7)=1895/746496$ also agrees. The conclusion depends on the earlier collision, plane repair, seed and spanning inputs and, for the host, the actual random extension comparison. It is conditional on subcubic monochromatic seven-point nonsails there and gives no bound for general BES.
