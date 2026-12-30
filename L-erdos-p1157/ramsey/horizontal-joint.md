# A common variance budget and a shifted cubic bound

[JOINT PROOF, provisional hand proof with rational checks.] Use the graph, sign rule and notation of [horizontal match §§1–7](horizontal-match.md), in particular the two-factor argument of §3 there, based on the BES session's [horizontal grading](../horizontal-grading.md). There is no box norm input for the graph result. For the transfer to four actual marks the separate chart and inverse inputs remain necessary.

## 1. Statement

For the limiting independence fraction $x=\lambda_p^\infty$ at fixed odd prime $p$ we obtain
$$
                x<\frac1{2p-1}-\frac9{100p^3}.                      \tag{1}
$$
Separate upper bounds, also strict, are
$$
\begin{array}{c|ccccc}
 p&3&5&7&11&13\\ \hline
 x_0&.19660&.11025&.07634&.047345&.039805.
\end{array}
$$
See [horizontal scales](horizontal-scales.md) for a different estimate as $p$ tends to infinity. These are sufficient upper bounds. The question whether any $x>0$ occurs is open in this investigation.

## 2. Spectral inputs

Fix $p$, first passing to limits for maximum independent indicators $f$ in increasing dimension. We suppress errors tending to zero at this fixed prime. Take a subsequence for the finitely many bounded moments in use. The full walk is $A$, $T=-pA$, $g=f-\mathbb E f$, $D=Tg$. Write $F,G$ for the projections of $f$ on eigenvalues $+1,-1$ of $T$, respectively, and assume $x>0$. Put
$$
 U=\mathbb E F^2/x,\quad V=\mathbb E G^2/x,\quad
 h=1/(p-1),\quad C=ph,\quad k=1+2h,\quad
 L(x)=((p^2+1)x-1)h,\quad d=U-L(x).
$$
Use $W=C-pAf$, $b=C-px$, $Y=h(pD-g)$, $Z_*=F-Y$, $H=Z_*-G$. Thus
$$
 0\le W\le C,\quad W=C\ \text{on }f=1,\quad
 Y=CW-hf-C^2+L(x)+h,\quad Y=L(x)\ \text{on }f=1.                  \tag{2}
$$
The line bound $Af\le h$ and $Af=p^{-\dim V_{\rm row}}$ on the set justify these conventions. We use $x<h/2$ from horizontal match §6. All limiting expectation formulas involving $f=1$ use the original indicator.

On the mean-zero residual spectrum $s\ne1$, the multiplier of $Z_*$ is $l_s=h(1-ps)$, with $l_{-1}=k$ and $0\le l_s\le2h$ elsewhere. For squared spectral masses $w_s$ of $g$, $\sum_{s\ne1}l_s w_s=xd$. Indeed $\mathbb E gD=px^2$ in the limit. In particular
$$
 d\ge kV,\qquad
 \mathbb E Z_*^2/x\le 2hd+kV=:r,\qquad
 \mathbb E H^2/x\le 2h(d-V)=:j.
$$
Also $\mathbb E HG/x=2hV$, $\mathbb E HF=0$, $\mathbb E fH/x=d-V$ and $\mathbb E WH/x\ge-(d+V)/p$ by the same multipliers.

By the two-factor sign rule $F^2,G^2$ have only positive walk signs of ranks zero, two and four and $FG$ only negative signs of ranks two and four up to vanishing $L^2$ error. It follows that
$$
 \mathbb E HF^2=2h\mathbb E gF^2,\qquad
 \mathbb E HG^2=2h\mathbb E gG^2,\qquad
 \mathbb E HFG=\mathbb E FG^2=0.                                   \tag{3}
$$
Indeed $H$ has multiplier $2h$ on the two nonconstant positive layers and zero on the two negative layers. In particular $\mathbb E F(Z_*-\gamma G)^2$ is independent of every fixed real $\gamma$. Taking $\gamma=0,1$ gives
$$
 2h\,\mathbb E gF^2=\mathbb E HYF+\mathbb E F Z_*^2.                \tag{4}
$$
The same signs give horizontal match (5) by adding the rank-two and rank-four terms, namely $\mathbb E DF(F+G)+p^{-1}\mathbb E gF(F-G)=0$.

## 3. Use the same variance on and off the set

Write $P=C+1/p$, $a=(C-1/p)/(2P)$ and let
$$
 \alpha=\begin{cases}a& f=1,\\1/2& f=0,\end{cases}
 \quad B_f=W+f/p,\qquad J_f=F+\alpha G .
$$
The last identity of §2 reads exactly
$$
             (b+x/p)xU=\mathbb E B_f(J_f^2-\alpha^2 G^2).
$$
On $f=1$ the mean of $J_f$ is $U+aV$. Off the set its $W$-weighted mean is $-t$, where
$$
                 t=\frac{x[hU+(C+1)V/2]}{b-Cx}.
$$
Indeed $\mathbb E WF=xU,\ \mathbb E WG=-xV$. Write $J_f^\circ$ for $J_f$ minus these two means. As $P a^2\le C/4$ we get
$$
 \mathcal S:=\mathbb E B_f(J_f^\circ)^2/x
 \le (b+x/p)U-P(U+aV)^2
    -\frac{x}{b-Cx}[hU+(C+1)V/2]^2+CV/4.                         \tag{5}
$$
Assume $x\ge x_0$ and use the following constants, evaluated at that trial point,
$$
\begin{aligned}
 L_0&=L(x_0),& E&=C-(p-1/p)x_0,&
 J&=P+\frac{x_0h^2}{C(1-px_0)},&
 B&=E/J,\\
 d_0&=B-L_0,&x_1&=\min(h/2,(1+(p-1)B)/(p^2+1)),\\
 \eta&=\left(C-1/p+\frac{x_0(C^2-1)}{C(1-px_0)}\right)L_0-C/4 .
\end{aligned}
$$
Use trials with $L_0>x_1\ge x_0$, $\eta>0$. Expanding (5), using $U\ge L_0$ in the mixed term, gives $\mathcal S\le EU-JU^2-\eta V$. Hence $U\le B,\ x\le x_1,\ d\le d_0$ and
$$
       \mathcal S\le \sigma:=E(d_0-d)-\eta V,\qquad
       t\le t_*:=\frac{x_1[hB+(C+1)d_0/(2k)]}{C(1-px_1)} .
$$

Since $\mathbb E HF=0$, (2) gives $\mathbb E HYF=\mathbb E R_f H F$ with $R_f=CW-hf$. We have $0\le R_f\le C B_f$ and $R_f\le C^2$. Substitute $F=J_f-\alpha G$. For the centered part Cauchy costs at most $x\sqrt{C^3j\sigma}$ using **both** pieces of (5). For $-\alpha R_f H G$ use $0\le\alpha R_f\le C^2/2$, subtract the midpoint $C^2/4$, and use the known $\mathbb E HG$. The terms of the two means use $\mathbb E fH$ and the lower bound on $\mathbb E WH$ in §2. This gives
$$
 \begin{split}
 \mathbb E HYF/x\le{}
   &(C^2-h)(B+a d_0/k)(d-V)
        +Ct_*[C(d-V)+(d+V)/p]\\
   &+\sqrt{C^3j\sigma}+\frac{C^2}4(\sqrt{jV}-2hV).                 \tag{6}
 \end{split}
$$

## 4. Shift the interpolation before estimating the tails

Set $m_+=B+h,\ m_-=C^2-L_0-h,\ M=\max(m_+,m_-)$. Then $-m_-\le Y\le m_+$. For all real $z$ and $\tau\ge0$, $z^3-\tau z^2\le(z-\tau/3)_+^3$. For $z\le\tau$ the left side is nonpositive, and otherwise expand the right side. Hence
$$
        F Z_*^2\le m_+ Z_*^2+
                \big(Z_*-(m_+-Y)/3\big)_+^3 .                     \tag{7}
$$
Approximate the shifted variable inside the positive part first by $-(m_+-Y)/3$ at envelope zero, then for $i\ge0$ by
$$
     T^i(I+T)Y/2-Y-(m_+-Y)/3 .
$$
Use the envelopes
$$
 B_0=\tfrac h2[1+p^3h-(p+1)(p^2+1)x_0]-h/3,\quad
 B_i=\tfrac12 M(p+1)p^i+(2m_--m_+)/3\quad(i\ge1).
$$
For the first, the unshifted expression is
$$
  \tfrac h2[f+(p^2+p)Af+p^3A^2 f-(p+1)(p^2+1)x].
$$
Use $A^2 f\le h(1-Af)+o(1)$ as in horizontal match (21). On $f=1$ the shift subtracts at least $h/3$, off the set the missing $f$ term saves $h/2$. For the others use contraction of $A$ in supremum norm. The small finite-dimension errors in these bounds can be accommodated by increasing the initial constants by $o(1)$ before passing to the limit.

Assume $0<B_0<B_1$. The error multipliers are unchanged by the shift. On a segment with endpoint error multipliers $e_1,e_2$, linear interpolation bounds the integrated squared positive tail multiplied by three by the segment length times $e_1^2+e_1e_2+e_2^2$ per unit of spectral mass. This is [horizontal cube (4)](horizontal-cube.md), using the identity $y_+^3=3\int_0^\infty(y-t)_+^2\,dt$. At $s=-1$ only the first segment contributes. For the other residual modes, writing $a_t=(1+t)/2$, define
$$
 \mathcal C(s,t)=h(1-ps)
 \left[
   B_0(1+a_t+a_t^2)+a_t^2(1+t+t^2)
    \left(B_1-B_0+\frac{M(p^2-1)p t^2}{2(1-pt^2)}\right)
 \right].
$$
The target minus approximant has multiplier $l_s$ initially and $l_s a_s s^i$ after knot $i$ on the residual spectrum, giving cost $\mathcal C(s,s)$ per unit of $l_s w_s$ by a geometric sum. The mode $1/p$ costs zero. Outside $\pm1,\pm1/p$ one has $|s|\le1/p^2$. Thus
$$
 \mathbb E FZ_*^2/x\le m_+r+K(d-kV)+k^2B_0 V,\qquad
 K=\max\{\mathcal C(-1/p,-1/p),\mathcal C(-1/p^2,1/p^2)\}.          \tag{8}
$$

## 5. Certificates

By (4) and Cauchy on the mark, the sum of (6) and (8) must be at least
$$
       2h U(U-x)\ge2h[L_0(L_0-x_1)+(2L_0-x_1)d].
$$
For positive rational $y,z$, bound the two root terms in (6) together by
$$
           \tfrac12[j(y+z)+C^3\sigma/y+C^4 V/(16z)] .
$$
The resulting comparison is affine on $d\ge kV,\ V\ge0,\ \sigma\ge0$. Check it at $(0,0)$, $(d_0,0)$ and $(k,1)Ed_0/(kE+\eta)$. [Rational checker](check_horizontal_joint.py) verifies the hypotheses and strict failure at all three vertices for the five individual trials in §1 and (1) at every odd integer from 3 to 99. The floating optimizer only proposes the positive weights. All comparisons use fractions. The largest ratio to the constant left side after moving the linear term for the 49 uniform trials is below $.981$.

For $p\ge101$ the earlier coarse estimate [horizontal match (16)](horizontal-match.md) already suffices with the new trial point. As in [horizontal margin §3](../horizontal-margin.md), at $y_0=1/(2p-1)$ one has $B(y_0)-L(y_0)<p^{-2}$, and on $[x_0,y_0]$ the derivative magnitude of $B$ is at most $p+5h^2$, that of $L$ at most $1.02p$. Therefore $d_0\le1.184p^{-2}$. The same bounds $.495\le L_0\le B\le.51$, $M\le.52$ and $k+K_p\le.55p$ hold, using the earlier $K_p$ of horizontal match (11). The left side of (16) times $p$ exceeds $.47$ and the right side is at most
$$
         .52\left(\sqrt{2(1.184)(.51)/(p-1)}+.55(1.184)\right)<.40 .
$$
This finishes (1). For example (1) at three alone gives $59/300$, slightly weaker than the separate ternary certificate.
