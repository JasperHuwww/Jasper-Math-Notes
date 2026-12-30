# Arm profiles in the original weighted baseline

[JOINT PROOF, provisional hand proof] Use [rotated arms](rotated-arms.md) and [square baselines §2](square-baselines.md) under the subcubic half hypotheses and $K_+^Y=o(1)$. Write $R\in[0,1]$ for **any** retention, $D=1-R$ and $p,e$ for their means on the original occurrences. $D_a=\mathbb E_i |d_a(i)|$ is the absolute bias at a vertex. The letters $S_j,H_j$ refer only to the nonnegative arm profiles in rotated arms. A prime interchanges $X$ and $Z$.

## 1. Two different upper charges

Use the original baseline $B_W(a,z)$ of square baselines (2), allowing also signed $|W|\le1$. In all the following profile bounds a positive excess negligible in $L^1(a,z)$ is allowed, and a scalar error is negligible in the indicated original law. Let
$$
 \begin{split}
 \delta_a&=\mathbb E_i |H_a(i)-S_a|,\qquad
 e_a=\mathbb E_\tau[D\mid a],\qquad p_a=1-e_a,\\
 A_R(a)&=\min\{p_a,D_a+e_a,(D_a+S_a+\delta_a)/2\},\\
 P_W(a,z)&=8\mathbb E_{t,b} G(a,t)H(b,t)(1-F(a,b))|W_{atb}|\,|V'_t(z,b)|,\\
 C_R(a,z)&=\min\{P_R(a,z),D'_z+P_D(a,z)\}.
 \end{split}
$$
Pad $W_{atb}$ by zero on absent occurrences, using $s=M_t a$ and $r=T_b t$ on the key $a,t,b$. Use $P_1$ for the full list and $s_Z=\mathbb E_t S'_t$. Then
$$
 \boxed{\quad 2|B_R(a,z)|\le A_R(a)+C_R(a,z),\qquad
          A_R(a)\le S_a,\qquad P_1(a,z)=\mathbb E_t H'_t(z)+o_{L^1}(1).\quad} \tag{1}
$$
Furthermore
$$
 \begin{split}
   P_R+P_D&=P_1,\qquad \mathbb E_z P_W(a,z)
             =\mathbb E_\tau[|W|S'_t\mid a]+o_{L^1(a)}(1),\\
   C_R&\le (D'_z+P_1)/2,\qquad
   D'_z\le\mathbb E_t H'_t(z)\le 3s_Z/2 .
 \end{split}                                                     \tag{2}
$$
The use of the actual $R,D$ in $P$ will be important. The analogous majorant with an arbitrary mask retained in the first product is not assumed to have common finite row nets.

### First product

Use the expansion in square baselines §§2.1–2.2, with both linear terms negligible. Write $2B_W=I_W+J_W+o_{L^1}(1)$, where
$$
 I_W=4\mathbb E_b(1-F(a,b))H(b,z)
       \left[4\mathbb E_s F(a,s)H(b,P_s a)W_{abs}u_a(T_b z,s)\right].
$$
We doubled both products. By the first part of [hidden centres (4)](hidden-centres.md), $|I_1|\le D_a$. Also $|I_W|\le\mathbb E_\tau[|W|\mid a]$ in mean excess. Indeed after dropping the signs the expression is $\mathbb E_{\tau\mid a} 2H(b,z)|W|$ up to the original row normalization. Use the cut of $H$ and the $O(1/n)$ bound for the original conditional atoms of $b$ off the exceptional rows.

For a signed mask replace $u_a$ by $V_a$ in $I_W$ with negligible integrated absolute error. At fixed $a,b$, the $s$ weights are bounded, the active $z\mapsto T_bz$ is injective, and the error after testing by its sign is at most a constant times $\|u_a-V_a\|_\square$. Now drop the mask after absolute values. In the bracket with $|V_a(i,s)|$, replace $H(b,P_s a)$ by $1/2$ at fixed $a,i$ with the cut of $H$ over $b,s$, using the injection in $s$. This error in $a,b,i$ dominates the weighted one on $i=T_bz$. Replacing $2|Y_a|/n$ by one gives
$$
       |I_W|\le 4\mathbb E_b(1-F(a,b))H(b,z) H_a(T_b z).
$$
The constant part $S_a$ contributes $S_a$ by the cuts. Dropping $1-F(a,b)$ on the positive part of the rest and changing $b$ to $i=T_bz$ costs at most
$$
       4\mathbb E_i G(i,z)(H_a(i)-S_a)_+
           = 2\mathbb E_i(H_a(i)-S_a)_++o_{L^1(a,z)}(1)
           = \delta_a+o_{L^1(a,z)}(1)
$$
by the cut at fixed $a$. Apply this to $2R-1$, use $2I_R=I_1+I_{2R-1}$, and use also $I_R=I_1-I_D$ to prove $|I_R|\le A_R$. By rotated arms (1), $D_a+\delta_a\le S_a$.

### Second product

By square baselines §2.2 the other doubled product is
$$
 J_W=8\mathbb E_{t,b} G(a,t) h(M_t a,z) H(b,t)(1-F(a,b)) W_{atb}u'_t(z,b).
$$
The flip and the linear error giving this formula are valid for every bounded signed mask with the original denominator. Replace $u'_t$ by $V'_t$ at fixed $a,t$ by the cut norm, testing against arbitrary bounded functions of $z$. This gives $|J_W|\le P_W$. Also $|J_1|\le D'_z$ by the second product of hidden centres (4). Thus $|J_R|\le C_R$.

In $P_1$ the absence of an occurrence on the indicated three incidences costs $o(1)$ in the integrated expression by the angle errors. Replace $1-F(a,b)$ by $1/2$ against $H(b,t)|V'_t(z,b)|$ at fixed $t,z$, varying $a,b$. Then use the degrees at $t$ and replace $G(a,t)$ by $1/2$ against $H'_t(z)$ at fixed $z$. This proves (1). For the mean of $P_W$, use the common absolute column law of rotated arms §3 at $t,b$ and the bounded original pair load, then the original row normalization. Since $|d'_t(z)|\le H'_t(z)$ in mean excess by rotated arms (1), skew proves $D'_z\le\mathbb E_t H'_t(z)$. The rest of (2) follows by (1) there and addition.

## 2. Transfer to actual retained scores

Let $\theta=\mathbb E_\tau R\log^+m_R(\omega)/\log v_*$ and $T_R=\mathbb E_\tau RQ_\tau$. Here $m_R$ is the actual remaining tip mass. The estimates in §1 give
$$
       T_R\le .30\mathbb E_a A_R(a)+
       \tfrac12\mathbb E_{a,z} v_a(z) C_R(a,z)+2.738\sqrt{p\theta}+o(1),     \tag{3}
$$
for maximizing profiles $0\le v_a\le1$ with row mean at most $.60$ and the hinge bounds [joint profiles (3)](joint-profiles.md) for any prescribed fixed finite set of thresholds. We may include $\mathbb E_z(v_a-.60)^2\le2(.60-\mathbb E_z v_a)$ at the same time. Using the actual row mean of $v_a$ instead of $.60$ on $A_R$ also works if maximized jointly.

Indeed $P_R,P_D$ are images of uniformly bounded functions of $(t,b)$ under the **same** kernel $|V'_t(z,b)|$, independent of $a$. Its normalized Hilbert–Schmidt norm is at most one regardless of the growing partition size. Truncation to rank $k$ therefore costs at most $8/\sqrt{k+1}$ in $L^2(z)$ for each row. This gives common finite nets at every fixed precision for these profiles, thus also for their minimum with a shift by $D'_z$ and the addition of a bounded scalar. The proof of joint profiles (2) applies with $(A_R+C_R)/2$ on the opposite sign branch. Its binning and posterior choice use the unchanged row channel, the original tip weights and a net chosen after the probability cutoff. The entropy coefficient uses [balanced columns (7)](balanced-columns.md). Rows whose original retention is arbitrarily small cannot violate the row inequality by a fixed margin. For unbounded $\theta$ the integrated assertion is read via the original row proof, with trivial bounds where the entropy charge alone suffices.

Here are two scalar forms for later use. Let $d_Z=\mathbb E_z D'_z$, $b_Z=\mathbb E_\tau D S'_t$, and put $F_s(x)=s f_4(x/s)$ for $0\le x\le s$, with $f_4(u)=u(4-u)/(4+u)$ and constant extension past $s$. Take $F_0=0$. From (1)–(2) we may replace the whole expectation $\mathbb E v_a C_R$ in (3) by
$$
 \min\left\{ F_{1.5s_Z}(s_Z-b_Z),\
           F_{1.5s_Z}(d_Z)+b_Z,\
           \tfrac12\big(F_{1.5s_Z}(d_Z)+5s_Z/7\big)\right\}.       \tag{4}
$$
Use the cap $1.5s_Z$ on $P_1$ and $D'_z$, and the hinge or layer-cake estimate of [label cycles (9)](label-cycles.md) separately on each term, then concavity. More explicitly for $0\le L\le s$ and any $t\ge0$, $\mathbb E v L\le t\mathbb E L+s\mathbb E(v-t)_+$. The supporting slopes of $f_4$ are sufficient on a finite mesh followed by refinement. Truncation to the cap costs $o(1)$ by (2), and $F_{1.5s}(s)=5s/7$. For $s_Z\to0$ all charges vanish by their unweighted masses. Both orientations of (3)–(4) hold for the same mask.


## 3. A sharper cap and localization at a single end

The second product can be capped by the **mean** $s_Z$. In fact $2J_R=J_1+J_{2R-1}$, so (1)–(2) and rotated arms (1) give
$$
     C_R\le (D'_z+P_1)/2\le
        \mathbb E_t(|d'_t(z)|+H'_t(z))/2\le s_Z .                 \tag{5}
$$
This uses skew under the absolute value. Thus (4) can be replaced by
$$
            F_{s_Z}\big(\min(s_Z-b_Z,(s_Z+d_Z)/2)\big).           \tag{6}
$$

There is a localized version which also works for arbitrary cell weights $0\le L_{ast}\le1$ at the first end, with $R\le L_{ast}$ occurrence by occurrence. Write $L=L_{ast}$ and $s_L=\mathbb E_\tau L S'_t$. Then
$$
 T_R\le .30\,\mathbb E_\tau L S_a
          +\tfrac12 F_{s_L}(\mathbb E_\tau R S'_t)
          +2.738\sqrt{p\theta}+o(1).                              \tag{7}
$$
For the first product choose the desired sign separately at each $a,z$. After replacement by $V_a$ use $R(\pm V_a)\le L(\pm V_a)_+$, drop $1-F(a,b)$ on this nonnegative majorant and replace $H(b,P_s a)$ by $1/2$ as before. The bound becomes
$$
   4\mathbb E_i G(i,z)\int L_{as,P_s a}(\pm V_a(i,s))_+\,d\nu_a(s)
          = S_a\int L_{as,P_s a}d\nu_a(s)+o_{L^1}(1).
$$
Use the cut separately for both signs and the common absolute column law with negligible signed column mean. The latter follows from the cut approximation by testing the signed column means. This proves the first charge, since the first end is uniform up to negligible total variation error. For the other one, after replacement split the interval $0\le R\le L$ about its midpoint and take the absolute value after summing in the label. Explicitly for fixed $a,t,z$, with $s=M_t a$,
$$
 4\left|\mathbb E_b H(b,t)(1-F(a,b)) R_{atb} V'_t(z,b)\right|
 \le 2 L_{ast}\left(
   \mathbb E_b H(b,t)(1-F(a,b))|V'_t(z,b)|
     +|\mathbb E_b H(b,t)(1-F(a,b))V'_t(z,b)|\right).
$$
The possible absent triangles are padded by zero only on the left. The right side is at most $L_{ast}(H'_t(z)+|d'_t(z)|)/2\le L_{ast}S'_t$ in mean excess. Use the cut of $F$ at each $t,z$, and row-mean convergence of $V'_t$. Thus use the minimum of $P_R$ and the scalar $2\mathbb E_t G(a,t)L_{ast} S'_t$ at this row. It has the required nets. Apply the perspective estimate row by row to this cap and the mean of $P_R$, then joint concavity. This proves (7). No independence of the retention from either end is needed.

## 4. A joint scalar bound without any regularity assumption

Average equally over the two input orientations, using $\langle\cdot\rangle$ for vertex means. Put
$$
 \begin{split}
 s&=\langle S_i\rangle,\quad d=\langle D_i\rangle,\quad
 h=\langle\delta_i\rangle,\quad l=\langle(S_i-1/2)_+\rangle,\\
 b&=\mathbb E_\tau D(S_r+S'_t)/2,\qquad
 \epsilon=\mathbb E Q-1/3 .
 \end{split}
$$
Here $h$ denotes profile deviation, not an omitted path count. For arbitrary $R$,
$$
 \boxed{\quad
 \max(1/3+\epsilon-e,\ s-b-h)
 \le T_R\le .15(s+d+h)+\tfrac12F_s(s-b)+2.738\sqrt{p\theta}+o(1).
 \quad}                                                          \tag{8}
$$
Both lower bounds allow $o(1)$ errors. The first charges the omissions by one and the second uses rotated arms (3). Indeed, under the arc law the positive part of $H_r(a)-S_r$ has mean at most the uniform mean of $|H_r(a)-S_r|$ up to negligible errors, by the density $1-d_r(a)$ and centring. Apply (3), (6) and concavity on the upper side. We may instead replace $.15(s+d+h)$ by $.30s$ or keep the smaller row prices, and keep both arguments of (6).

In addition,
$$
                   b\le e/2+l,\qquad d\le s/2+l+h/2 .             \tag{9}
$$
The first follows from uniform middle marginals. For the second use rotated arms (12) in the form $d\le\langle S_i^2+\int(H_i-S_i)^2\rangle+o(1)$ and apply (1) there with $|H_i-S_i|\le S_i/2$ and $S_i^2\le S_i/2+(S_i-1/2)_+$. These bounds include negligible errors.

## 5. A sufficient condition for quarter deletion

For each fixed $C>0$ put $T=\lfloor C v_*^\gamma\rfloor$, $R=\min(1,T/m)$ in the original occurrence law. Then $e=M_0^{-1}\sum_\omega(m(\omega)-T)_+$, $p=1-e$, and $\theta\le p(\gamma+o(1))$. Use the tangent to $f_4$ at $z=19/50$ and write
$$
    a=\tfrac12 f'_4(z),\quad c=.225+\tfrac12(f_4(z)-zf'_4(z)),\quad
    k=1-a-c,\quad \eta=2.738\sqrt\gamma .
$$
By (8)–(9),
$$
 \begin{aligned}
 T_R&\le c s+a(s-b)+.15l+.225h+\eta p+o(1),\\
 k(1/3+\epsilon-e)&\le c e/2+(c+.15)l+(c+a+.225)h+\eta(1-e)+o(1).
                                                                    \tag{10}
 \end{aligned}
$$
In the second line substitute $s\le T_R+b+h+o(1)$ and then $b\le e/2+l+o(1)$. Here $k>0$ and $\epsilon\ge-o(1)$. In particular the following are sufficient for $\liminf e>1/4$.
$$
  \begin{array}{c|c}
       \text{profile hypothesis}&\gamma\\ \hline
       l+h=o(1)&10^{-6}\\
       \limsup (l+h)\le .002&10^{-7}
  \end{array}                                                     \tag{11}
$$
Both numerical margins are checked below. More generally use (10) directly, retaining $\epsilon$.

A deletion of at most $M_0/4$ units loses at most that much excess at any given cap. Thus (11) gives a positive proportion in the original denominator above **every fixed multiple** of $v_*^\gamma$ in remaining own multiplicity. For fractional deletion use the remaining mass as the counting weight. Neither hypothesis of (11) is a consequence of the present general subcubic argument. In particular vanishing occupied-centre count does not imply $\epsilon=o(1)$ here.


## 6. Removing the profile deviation with the quadratic count

Under $N=O(n^2)$ in the same occupied half regime we have
$$
                              h=o(1).                              \tag{12}
$$
This uses the hand proof in [occupied diagonal §8](../occupied-diagonal.md). More generally it suffices to have the conclusion there that after arbitrarily small fixed deletions of base rows on further subsequences, every typical arm limit has no positive endpoint atom and has symmetric row mean law. Both orientations are required. The argument below concerns **joint** moments of column functions. Symmetry of the individual column value distributions alone would not justify (12).

Use the notation of [arm symmetry §8](../arm-symmetry.md) on any such limit. In (14) there $\beta=0$ and all the odd moments on the right vanish. Hence for every positive odd integer $q$,
$$
        \int v_b^{\otimes q}\,d\lambda(b)=0,\qquad
                  d\lambda(b)=d\nu(b)/(1-w_*(b)).
$$
The measure $\lambda$ is a probability equivalent to $\nu$. For almost every pair $x,x'$ this implies
$$
             \int u(x,b)|u(x',b)|\,d\lambda(b)=0 .                \tag{13}
$$
One must not substitute a repeated index directly into a tensor identity in $L^2$. To see (13), take conditional averages of $u$ on a refining sequence of finite interval partitions of the row space only. The identity for $q=2r+1$ tested by one normalized interval and $2r$ copies of a second normalized interval gives the corresponding mixed moment of these averages, including coincident intervals. Pass in $L^1(\mu^2)$ using boundedness and convergence in $L^1(\mu\lambda)$, then approximate absolute value uniformly by even polynomials.

To exchange rows and columns choose one typical coupling in arm symmetry (3)–(4) and divide it by $1-w_*(b)=1-v_d(x)$ to obtain a probability $\sigma$ with marginals $\mu,\lambda$. No mass of $\mu$ is lost since $\beta=0$. The identity $u(x,b')=u(x',b)$ persists on two independent samples from $\sigma$. For three independent samples $(x_i,b_i)$ it gives
$$
          u(x_1,b_3)|u(x_2,b_3)|=u(x_3,b_1)|u(x_3,b_2)|.
$$
Integrate in the third sample. By (13) the left integral is zero for almost every first two samples. Thus $\langle v_{b_1},|v_{b_2}|\rangle=0$ for $\lambda^2$-almost every pair, hence for $\nu^2$-almost every pair. Rotated arms (8) now gives $\int |u(x,b)|d\nu(b)=S$ on the lifted marginal $(1-m)\mu$. The set $m=1$ has measure zero by the absence of a positive column atom. Thus the same identity holds for $\mu$.

To transfer this statement include the bounded deviation $\delta_j$ at every fixed partition size in the empirical vector of rotated arms §3. After the allowed deletion each point of the limiting support is realized by a typical retained sequence. Along a convergent selection (7) of that note gives vanishing limiting deviation as the partition size increases. Equivalently include the full (unweighted) deviation in that minimization in the quadratic regime. For any prescribed deletion tolerance $\zeta$ the undeleted error from this extra coordinate is bounded by $\zeta$ in upper limit along the extracted subsequence, since every deviation is at most one. A contrary positive lower bound is excluded by choosing $\zeta$ smaller first. This also handles both axes simultaneously. For the other applications of this note one need only require the conclusions of rotated arms, including (12) of that note, when choosing the partitions.

Consequently $N=O(n^2)$ and $\epsilon=o(1)$ suffice for the first line of (11). Indeed $\epsilon=(\pi_X+\pi_Z)/3+o(1)$ by cycle bias §2, so (10) of rotated arms gives $l=o(1)$ on the two axes. This is a conditional power statement for arbitrary quarter deletion. An earlier score and inverse fourth moment guarantee at quadratic count in [two report deletion §3](two-report-deletion.md) has different hypotheses and scale.


[DATA] [Checks](check_arm_baselines.py), seed 1157682. The margins in (10) at $e=1/4$ for the two lines of (11) exceed $.00029,.00007$ respectively, by rational square comparisons. The coefficient of $e$ gives the same contradiction for smaller $e$. Also checked 1,001 tangents at the chosen price against the exact remainder, 250 first and 3,100 second charges, 27,280 mixed moments and 20,000 swaps in divided translation lifts. These tests do not verify vanishing cut errors, the compactness argument or the quadratic input.
