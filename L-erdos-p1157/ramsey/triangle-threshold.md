# A single helper and a quadratic threshold for intercalate triangles

[PROOF modulo partite removal, provisional hand proof] This combines the two variable paths of [triangle moves](triangle-moves.md), the common column argument in [triangle overlap §2](../triangle-overlap.md) and the four faces from [three moves §4](../three-moves.md). We restrict the path distribution **before** charging the failed swaps. A single helper leads to an output in the transposed chart of the original projection. Transposition does not change the matched-label axis.

## 1. Quantitative statement

Take any partial Latin table of order $m$. Let $G$ be a symmetric loopless graph on the labels whose edges have intercalate fraction $f\ge1-\theta$, normalized by all $m$ rows. Write $\tau$ for its ordered triangle density with denominator $m^3$. For fixed $0\le\theta<1/2$, define
$$
             L(\theta)=\frac{\theta+\sqrt{14\theta}}{(1-2\theta)^2}.
$$
If $\tau\ge L(\theta)+\eta$ for a fixed $\eta>0$, then for every fixed $q$ and all sufficiently large $m$, every $q$-colouring of the occupied cells gives $\Omega_{\theta,\eta,q}(m^3)$ monochromatic nontrivial matched rectangles in this orientation. No separate hole bound is needed. With an odd signing this implies $\tau\le L(\theta)+o(1)$.

For example, at a fixed lower bound $\tau_0>0$ on $\tau$, it suffices to have $\theta\le\tau_0^2/24$. Indeed $0<\tau_0\le1$, $L$ is increasing and
$$
 \frac{L(\tau_0^2/24)}{\tau_0}
 \le\frac{1/24+\sqrt{14/24}}{(1-2/24)^2}<1 .
$$

## 2. Reciprocal estimate on a two-step path

All expectations over labels and rows use full denominators. For a helper $b$ take $D=N_G(b)$, and let $H$ here denote the graph induced on $D$, extended by zero to the full label set. Put
$$
  d_i=\mathbb E_j H(i,j),\quad t_b=\mathbb E_i d_i,\qquad
  a(i,k)=\mathbb E_j H(i,j)H(k,j).
$$
For $i,k\in D$ let $A=D\cap N_G(i)\cap N_G(k)$, so $a=|A|/m=a(i,k)$. Each label in $D$ is present on at least $(1-\theta)m$ rows. Use the actual partial involutions $P_i$ as in triangle moves, $U=P_kP_i$ on rows, and
$$
      T_D(x,u)=\mathbb E_v B_D(x,v)B_D(u,v),\qquad
      \mu_{ik}=\mathbb E_x 1_{Ux\ \mathrm{defined}} T_D(x,Ux)
$$
where $B_D$ indicates occupied entries with labels in $D$. At least $(1-2\theta)m$ rows are in the domain of $U$. On each, $T_D(x,Ux)>0$ because the traversed column itself counts. Cauchy gives
$$
      \frac{(1-2\theta)^2}{\mu_{ik}}
         \le\mathbb E_x\frac{1_{Ux\ \mathrm{defined}}}{T_D(x,Ux)}
$$
with undefined terms set to zero. On averaging over $i,k\in D$ with denominator $m^2$, the right side is at most one. Indeed for each $x,u$ there are exactly $m T_D(x,u)$ paths of this type. Thus the set of pairs in $D^2$ with $\mu_{ik}<r$ has full density at most $r/(1-2\theta)^2$.

Let $\mathcal R_b$ retain just $i,k\in D$ with $\mu_{ik}\ge r$. For any $\lambda>0$,
$$
  \mathbb E_{i,k}1_{d_i\ge\lambda}\frac{a(i,k)}{d_i}
    =\mathbb E_{i,j}1_{d_i\ge\lambda} H(i,j)\frac{d_j}{d_i}
    \ \ge\ t_b-2\lambda .                                        \tag{1}
$$
Restrict $j$ also to degree at least $\lambda$ and average the two reciprocal ratios on every remaining edge. The removed ordered edge density is at most $2\lambda$. Zero denominators are omitted. The left integrand is at most one and vanishes off $D^2$. Consequently
$$
   \mathbb E_{i,k}1_{\mathcal R_b}a(i,k)
        \ge\lambda\big(t_b-2\lambda-r/(1-2\theta)^2\big)_+ .       \tag{2}
$$
This avoids a loss from the distribution of codegrees in an irregular graph.

## 3. Count at fixed helper and pair

For fixed $b,i,k$ as above use row $x$, two letters $a_1,a_2\in A$ and $h\in D$. Count actual paths as in [triangle moves (1)](triangle-moves.md):
$$
               u=U x,\qquad y=P_{a_2}P_{a_1}x,\qquad
               P_h u=P_s y \text{ for some }s\in D.              \tag{3}
$$
Their density in the four variables is $\mathbb E_{x,y} T_A(x,y)T_D(y,Ux)$ with zero on undefined paths. We recall the proof of [triangle overlap (2)](../triangle-overlap.md). For a column $v$ take the set $J_v$ of $x$ with $Ux$ defined and both $B_D(x,v)$ and $B_D(Ux,v)$ equal to one. In the summand at $v$ one may restrict both rows to $J_v$. Then
$$
 \mathbb E_{x,y}1_{J_v}(x)1_{J_v}(y)T_A(x,y)
   =\mathbb E_w\big(\mathbb E_x1_{J_v}(x)B_A(x,w)\big)^2
   \ge a^2(|J_v|/m-\theta)_+^2 .
$$
Each label of $A$ has at most $\theta m$ missing inputs. Averaging over $v$ and applying Jensen gives at least $a^2(\mu_{ik}-\theta)_+^2$.

Write $V=P_{a_1}P_{a_2}$. The equality $UV y=P_h P_s y$ in (3) is actual. The four interchanges between $U,V$ to obtain $VU y$ with this same endpoint cost at most $4\theta a^2$ on the same denominator. For fixed $a_1,a_2,h$, each prefix is injective on its domain in $x$ and all cross pairs are high. Now use $y$ in place of $x$ by the actual injection $V^{-1}$. Translate the three paths from $y$ by the **single** helper $b$. Interchange it with each successive letter at the corresponding original vertex. There are ten tests. For the long words fix $a_1,a_2,h$ and use injectivity in $y$. For the step at $h$ the input is $P_s y=P_h UV y$ and the same count applies. At the step at $s$ fix $a_1,a_2,s$ instead. For each $y$ this determines $h$ at $(UV y,P_s y)$. There are at most $|A|^2m$ choices of the fixed letters in each test, since $A$ depends only on the already fixed $b,i,k$. Thus the loss is at most $10\theta a^2$, even with these three labels held fixed.

For $r>\theta+\sqrt{14\theta}$, each retained pair contributes at least $a^2((r-\theta)^2-14\theta)$ successful density. By (2), Cauchy, and $\mathbb E_b t_b=\tau$, the full density of successful records among $m^7$ choices is at least
$$
   \Delta=\big((r-\theta)^2-14\theta\big)\lambda^2
             \big(\tau-2\lambda-r/(1-2\theta)^2\big)_+^2 .        \tag{4}
$$
For the gap in §1 choose $r=(1-2\theta)^2(L(\theta)+\eta/2)$ and $\lambda=\eta/8$. The lower bound is positive and depends only on $\theta,\eta$.

## 4. Output in the transposed chart

The translated start $t=P_b y$ is a column. The three equalities hold as
$$
                       UV t=VU t=P_hP_s t                         \tag{5}
$$
on the column part. The seven variables $y,h,a_1,i,a_2,k,t$ recover every successful record, since $b$ is recovered from the actual cell $(y,t)$, $x=V y$ and $s$ is recovered at $(y,P_h UV y)$. Freeze $y,h,a_1,i$. At least $\Delta m^3$ triples $a_2,k,t$ remain, and $s=s(a_2,k)$ is determined from the original **row** equation independently of $t$. The variable maps $V_{a_2}=P_{a_1}P_{a_2}$ and $U_k=P_kP_i$ determine their respective letters from the two column endpoints of any actual traversal.

Apply [triangle moves §5](triangle-moves.md) on the transposed chart $[t,l]=(P_h l,t)$ of the **original** table, taking $p=V_{a_2}t$ and $d=U_k t$. The two diagonal faces test the same original symbol $s(a_2,k)$. There are at least $(\Delta/q)m^3$ face-disjoint roots of a common colour. [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) then gives the claimed conclusion by the same multiplicity argument. Only the input to removal has the explicit polynomial estimate (4).
