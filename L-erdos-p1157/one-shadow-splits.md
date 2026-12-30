# Positive square increments for a single box orientation

[PROOF, provisional hand proof] This is an alternative to [sampled angles §§1–3,6](sampled-angles.md), which already obtained the linear height for [half cap §1](half-cap.md). We use the first-hit device from [paired refinement §3](paired-refinement.md). Here a single count suffices, at arbitrary density. The payoff uses the columnwise positive part, so a concentration of the excess on a small set of columns does not require another regularity step.

## 1. Statement

Use $F$ on $X\times Y$ with labels in $Z$, and $Q_Z$ including repetitions as in paired refinement. Given an initial partition of $X$ into at most $m_0\ge1$ parts and $0<\delta\le1/2$, set
$$
 h=\lceil 16/\delta\rceil,\quad T=\lceil20/\delta\rceil,\quad
 m_{i+1}=m_i(h+2)^{\lceil64m_i/\delta^2\rceil}.
$$
At a row part $R$ write $r=|R|$, $p_y=\mathbb E_{x\in R}F(x,y)$ and $z_y=(p_y-1/2)_+$. Use part weights $r/n$. Then
$$
 \boxed{\quad H=\mathbb E_R\mathbb E_y z_y\ge\delta
         \quad\Longrightarrow\quad
      \frac{Q_Z}{n^3}>\frac{\delta^4}{4096 m_{T-1}} .\quad}        \tag{1}
$$
This includes any rectangle of excess at least $\delta n^2$, by starting with its row side and the complement. It also permits different column tests on all the parts. With bounded initial size it gives $O(1/\log^*(n^3/Q_Z))$ for $H$ along sequences with $0<Q_Z=o(n^3)$. Indeed the iterated logarithm of the reciprocal of the bound is $O(1/\delta)$, for example by bounding $m_{i+1}/\delta^2$ by $2^{(m_i/\delta^2)^{10}}$. The empty table has $H=0$.

## 2. An increment on a part

Use the notation $A_s,C_s,P_s$ of paired refinement for a matching restricted to $R$. Write $v_y=\lfloor h z_y\rfloor/h$. For $k$ independent uniform labels, for each draw partition $R$ by absence from $A_s$ and by the value of $v_{P_s x}$ on $A_s$. There are at most $(h+2)^k$ subparts after all draws. At each column $y$ use the first hit on its padded set of $r$ labels as in paired refinement. Each genuine $s$ with $y\in C_s$ has probability $\rho/r$ where $\rho=1-(1-r/n)^k$. Define $t(x,y)=0$ on no hit, dummy hit or $x\notin A_s$. Otherwise set
$$
                       t(x,y)=\min(v_y,v_{P_s x}).
$$
This is measurable on the new row partition at each column and lies in $[0,z_y]$.

With $p'_y(x)$ the new mean, use the tangent to $(p-1/2)_+^2$ at $p=1/2+z_y-t$ to obtain
$$
 \begin{split}
 (p'_y-1/2)_+^2-z_y^2-2z_y(p'_y-p_y)
               &\ge 2t(p_y-p'_y)-t^2.                           \tag{2}
 \end{split}
$$
When $z_y=0$ the right side is zero. Average on $R$ at $y$. The linear term on the left vanishes and $p'_y$ on the right can be replaced by $F(x,y)$. For $y=P_s x'$ and $d=P_s x$, both orders have the same $t=\min(v_y,v_d)$ in their respective first-hit sums. Averaging the two right sides gives at least
$$
 t(z_y+z_d-t)-t F(x,y)F(x',d)
             \ \ge\ v_yv_d-\tfrac12 F(x,y)F(x',d).               \tag{3}
$$
Indeed $t=0$ unless both old means exceed $1/2$, and the two crosses sum to at most one plus their product. The smaller rounded value times the larger is exactly $t(v_y+v_d-t)$.

Write $V_R=\mathbb E_y z_y^2$ and let $V'_R$ average the new squared positive parts on $R\times Y$. Consequently
$$
 \begin{split}
 \mathbb E_{\rm draws}V'_R-V_R
 &\ge\frac{\rho}{nr^2}\left[
        \sum_s\left(\sum_{y\in C_s}v_y\right)^2-\tfrac12Q_Z(R)\right]\\
 &\ge \rho\left[(\mathbb E_y p_y v_y)^2-\frac{Q_Z(R)}{2nr^2}\right].
                                                                    \tag{4}
 \end{split}
$$
The second step uses $\sum_s\sum_{y\in C_s} v_y=r\sum_y p_y v_y$. There is no charge for a variable number of hits at different columns, since it is the **padded** probability that was used before symmetrizing.

## 3. Iteration and rectangular sizes

Suppose $q_Z=Q_Z/n^3$ is at most the right side of (1). At a stage with at most $m=m_i$ parts take $\theta=\delta^2/(64m)$, $k=\lceil1/\theta\rceil$ and split only parts with $r/n\ge\theta$. There $\rho\ge1/2$. Write $V=\mathbb E_R V_R$ for the current partition. The current $H$ is still at least $\delta$ by convexity. On all parts the average of $\mathbb E_y p_y v_y$ is at least $H/2+V-1/h$. The excluded small parts cost at most $\delta^2/64$. Thus the remaining sum in the original normalization is at least $V+3\delta/8$. By (4), Cauchy and disjointness of the charged pairs there is a refinement with
$$
 V'-V\ge \tfrac12(V+3\delta/8)^2-\frac{q_Z}{2\theta}
         \ge \tfrac14(V+\delta/4)^2 .                            \tag{5}
$$
Here $q_Z/(2\theta)\le\delta^2/128$. Therefore $1/(V+\delta/4)$ drops by at least $1/(4+V+\delta/4)\ge1/5$ at every step. This is impossible in $T$ steps since the initial value is at most $4/\delta$.

The calculation also works for part sizes $a=|X|,b=|Y|,c=|Z|$ with $a\le c$. Use $H,V$ normalized on $X\times Y$, $q_Z=Q_Z/(a^2 b)$ and $k=\lceil c/(a\theta)\rceil$. In (4) the first denominator becomes $br^2$, and the gain $(\mathbb E_y p_y v_y)^2$ acquires factor $b/c$ by Cauchy over $c$ labels. Thus if $b\le c$ use
$$
 T=\lceil20c/(b\delta)\rceil,\quad
 m_{i+1}=m_i(h+2)^{\lceil64cm_i/(a\delta^2)\rceil},\qquad
 q_Z>\frac{b}{c}\frac{\delta^4}{4096m_{T-1}} .
$$
Indeed the right side of (5) now has factor $b/c$, so the drop is at least $b/(5c)$. In particular making only the row set thin changes the number of splits per stage, not the number of stages. If $b>c$, one may pad the label part with empty matchings to size $b$. See [thin tables](thin-tables.md) for a sharp complementary bound and constructions when the number of rows is small.
