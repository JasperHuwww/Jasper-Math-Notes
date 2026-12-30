# A one-sided walk count and a sharper bound on minority probes

[JOINT PROOF, provisional hand proof] This strengthens [rare strips §§1–7](rare-strips.md). The first proof there used two distance ranges and length 22. Here a single weighted path estimate works at every distance and supports any fixed odd half-length.

**Literature comparison.** The split into lengths $k$ and $k-1$ with an extra edge is adapted from [Oliver Janzer, arXiv:2006.01062v3, Lemmas 2.3 and 2.5, proof on pp. 6–8](https://arxiv.org/pdf/2006.01062#page=6). The cited statements require a symmetric relation. Our test error relation is directed and can have arbitrarily many tests failing at one supplier. We use the supplier as the extra edge, sum over both directions of traversal, and apply weighted Cauchy with the normalized $k$-step kernel, dispensing with the dyadic decomposition. The trace interpolation corresponds to Lemma 2.6 and Corollary 2.7 there. The repeated-colour comparison in [Kim, Lee, Liu and Tran, arXiv:2211.03291v1, Claim 2.2](https://arxiv.org/pdf/2211.03291#page=3) uses equality of colours. We do not use that assertion for a general ordered relation. The proof below needs no external counting theorem. No novelty claim for the graph estimate is intended.

## 1. Weighted ordered conflicts

Let $P$ be the symmetric normalized adjacency of a nonempty simple graph with at most $2n$ vertices and minimum degree $m>0$. Put $T_j=\operatorname{tr}|P|^j$ with the spectral absolute value, and $L_0=2n/m$. For every undirected test edge $e$ let $B_e$ be the set of supplying edges causing an error. Suppose that at every vertex $v$ the number of incident edges in $B_e$ is at most $\kappa d_v$, where $d_v$ denotes the degree. There is no bound with the roles interchanged. For each integer $k\ge2$ the total weight of closed $2k$-walks with any ordered conflict between distinct slots is at most
$$
 \boxed{\quad 4k\sqrt{k\kappa T_{2k}T_{2k-2}}
       \le 4k^{3/2}\sqrt\kappa\,L_0^{1/(2k-2)} T_{2k}.\quad}        \tag{1}
$$
Weights are products of the $P$ entries along the walk with the starting slot specified. The second inequality follows by Hölder as in rare strips (3).

Fix the supplier slot and one direction. Walk $k$ steps from $x$ to $z$ starting just after the supplier. Let $a$ be this path of weight $w(a)$, and consider a supplier step $y\to x$ that is in $B_e$ for some edge $e$ of $a$. Write $I(a,y)$ for this indicator, with $x$ understood. Close from $z$ to $y$ in $k-1$ steps. The count is
$$
       \sum_{x,z,a,y} w(a)P_{xy}I(a,y)(P^{k-1})_{zy}.
$$
Write $H_{xz}=(P^k)_{xz}$ and $b_x=\sqrt{d_x}$. Only terms with $H_{xz}>0$ occur. By Cauchy the squared count is at most the product
$$
 \begin{split}
   &\left(\sum w(a)P_{xy}I(a,y)H_{xz}\, b_y/b_x\right)\\
   &\hspace{10mm}\cdot
    \left(\sum w(a)P_{xy}I(a,y)
          \frac{((P^{k-1})_{zy})^2}{H_{xz}}\, b_x/b_y\right).
 \end{split}
$$
The first factor is at most $k\kappa T_{2k}$ since $P_{xy}b_y/b_x$ is the random walk transition and each fixed path has at most $k\kappa d_x$ bad choices at $x$. Sum $w(a)$ to obtain the other factor $H_{xz}$ in the square. For the second factor discard the indicator, sum $w(a)$ to cancel the denominator, then extend the nonnegative sum to all $x,z$. Now $\sum_x P_{xy}b_x/b_y=1$, leaving $T_{2k-2}$. The case of a test in the other half follows by reversing the walk, retaining the very same supplier. Taking the union over $2k$ possible supplier slots and these two directions proves (1).

## 2. Product separation on a small set

For every fixed odd $k\ge3$, [rare strips (1)](rare-strips.md) holds with its error radius replaced by
$$
       \boxed{\quad R_k(\delta,d)=\frac{\delta}{1024 k^3}
                                    \left(\frac{\delta d}{32}\right)^{1/(k-1)}.
                    \quad}                                       \tag{2}
$$
Use the same activation, deletion of diagonal errors and pruning. With $m=\delta dn/16$, $\kappa=16R_k/\delta$, the ratio bound in (1) is $1/2$. The bad flip cost is $o(1)$ for fixed $k$ since prescribing two labels at distinct slots leaves $O(n^{2k-2})$ walks, and every walk has weight at most $m^{-2k}$. Thus a walk with all comparisons valid exists. The $k(2k-1)$ off-diagonal pairs give negative product because $k$ is odd, and the vertex factors and cell scalars cancel as before. No uniformity for $k$ growing with $n$ is being used.

## 3. Exponentially small minority sets

Use [rare strips §4](rare-strips.md), assuming only the half regime, subcubic count and one vanishing centre sign. In that notation fix a row weight floor $W_c\ge\rho n^2$, put $\delta=\rho/2$, and take fixed $0<\eta<1$. Up to $o(n)$ exceptional symbols as in rare strips (5), for every **fixed odd** $k\ge3$ we have
$$
     \limsup_n\max_c d_c
        \le \frac{32}{\delta}
                \left(\frac{2048 k^3\eta}{\delta}\right)^{k-1}.   \tag{3}
$$
Indeed, a positive fixed excess leaves $d_c$ bounded below with $R_k(\delta,d_c)>2\eta$, contrary to the same three-bit expansion and Markov step with a fixed positive buffer smaller than the gap between $R_k(\delta,d_c)$ and $2\eta$. At $h=(\delta/(4096\eta))^{1/3}\ge5$ choose the largest odd $k\le h$ to get
$$
                 \limsup_n\max_c d_c\le(32/\delta)2^{3-h}.         \tag{4}
$$
Here $\eta$ is fixed before $n$ goes to infinity. In particular (4) is a stretched exponential in $1/\eta$ for a fixed positive row weight floor. Neither tip information bounds nor saturation of any score are necessary for (3) and (4).

## 4. Explicit score and multiplicity thresholds

For $0<\xi\le1$ let
$$
  \rho=\xi/16,\qquad \delta=\xi/32,\qquad
  J=\lceil\log_2(1/\delta)\rceil,\qquad k=10J+61,\qquad
  r=\frac{\delta}{2^{15}k^3},\qquad b_*=\frac{r^4}{2^{20}}.
$$
With the hypotheses of [rare strips (11)](rare-strips.md) the stronger parameters above give for any fixed $C_0>0$
$$
 \boxed{\quad
   \limsup_n\frac{1}{n^3}\sum_\tau w_\tau
       1_{\{S\ge1-b_*,\ m_w\le C_0 v_*^{b_*^2}\}}\le\xi .
 \quad}                                                          \tag{5}
$$
The score gap is of order $\xi^4/(1+\log(1/\xi))^{12}$ and the exponent of $v_*$ is of order $\xi^8/(1+\log(1/\xi))^{24}$ as $\xi\downarrow0$.

Indeed $J\ge5$ and $k\le 2^{J+2}$ by induction. Thus
$$
        \frac{32\cdot192}{\delta r^2}
          < 2^{43}k^6\delta^{-3}\le2^{55+9J}<2^{k-1}.
$$
In (3) with $\eta=4r$ we have $2048 k^3\eta/\delta=1/4$. The upper bound on the minority probability is therefore less than $r^2/192$. As in rare strips §7, the contrary list can be restricted to a sign pattern with positive $Q_Y$ and to $c$ with weight at least $\rho n^2$. The deficit and projection error bounds there require $26 b_*\le(r/80)^3$ and $(\sqrt{26b_*}+2b_*)^2\le64b_*$, both valid already for $r\le2^{-20}$. The same lower hinge calculation gives a minority probability at least $r^2/64$, a contradiction. All limits at each $\xi$ use a single fixed walk length.

**Scope.** The short proof of (5) uses rare strips §§3–4,7 with (1) here in place of its two distance bounds. Its two logically distinct ingredients are the upper bound on a terminal tail at one fixed outer vertex and the lower bound on that tail from nearly maximal combined score at low information. This does not give a lower bound forcing that score regime.


## 5. Charging only the minority sign

[JOINT PROOF, provisional hand proof] We can improve the power four in the preceding score gap to three. Keep $\rho,\delta,J,k,r$ as in §4 and replace $b_*$ in **both** places in (5) by
$$
                  b=r^3/2^{26},\qquad \gamma=b^2.                 \tag{6}
$$
This gives a score gap of order $\xi^3/(1+\log(1/\xi))^9$ and a multiplicity exponent of order $\xi^6/(1+\log(1/\xi))^{18}$. Here $b$ denotes a positive real number, with the matching label written $B$.

Assume a contrary list and restrict to the same sign pattern and weight floor as in §4. Use $p\in X$ for a uniform probe, $A,B,C$ for the random tip, and $z=P_Bp$ on activation $\chi=F(p,B)$. Let $\ell=g(p,C)$ and $j=g(A,z)$. Denote the two private histories at $C,A$ by $U,V$, and their predictions by $u=u_U(p),v=v_V(z)$ respectively. The histories are independent given the tip and each uses only its own vertex. The full terminal predictions at the two ends are
$$
      \ell^*=\mathbb E[\ell\mid U,A,B,p],\qquad
      j^*=\mathbb E[g(A,z)\mid V,C,B,z]
$$
evaluated on the matching. For brackets $[Z]=\mathbb E\,2\chi Z$ use the same common observation experiment as in [axis saturation (4)–(5)](axis-saturation.md) and its transpose. In limits we have
$$
  [(\ell^*-u)^2],\,[(j^*-v)^2]\le4\gamma,\quad
  [(v-u)^2]\le G=26b,\qquad \lambda_C\le G\le(r/80)^3.           \tag{7}
$$
The positive sign of $Q_Y$ on our selected list is needed for $v-u$ in (7). Limits can be taken as in rare strips §7, retaining the variables at both endpoints. All uses of conditional expectation below are made **before** taking a limit.

Put $x=(1+u)/2$. Use a continuous function $\phi:[0,1]\to[0,1]$ equal to one on $[0,r]$ and zero on $[2r,1]$. Define the minority weight $H=1_{\{\ell=+1\}}\phi(x)$ and write $P_0=\mathbb E H$ in the full probe law. In the limit
$$
      P_0=\mathbb E x\phi(x)\ge r^2/48
$$
by [rare strips (12)](rare-strips.md). The terminal tail (3) at $\eta=8r$ has upper limit at most $r^2/192$ by the scalar comparison in §4, since now $2048 k^3\eta/\delta=1/2$. We have $u\le-1+4r$ on the support of $H$, while $y(C,p)\ge-1-o_{L^1}(1)$ by the cut of $F$ and the weight floor. Thus in limiting notation
$$
   \mathbb E H(y-u)
       \ge 4r(P_0-2r^2/192)\ge2rP_0.                            \tag{8}
$$
Indeed when $\ell=+1$, outside the tail $y\ge-1+8r$, and inside the tail we lose at most $4r$ below zero up to the integrated error. This lower estimate uses only the marginal tail bound, with no conditional tail assumption after observation.

For the other direction, the claim in limiting notation is
$$
   \boxed{\quad
     \mathbb E H(y-u)
        \le 2\sqrt\gamma\sqrt{P_0}
                 +(\sqrt{2r P_0}+\sqrt\gamma)\sqrt G .
   \quad}                                                        \tag{9}
$$
In the original finite laws, $\mathbb E H y=[Hj]$ by the conditional definition of $y$ and the private generation of $U$. Also $[Hu]=\mathbb E Hu+o(1)$ and $[H]=P_0+o(1)$ by cut replacement for the first endpoint alone. In $[H(j-v)]$ replace $j$ by $j^*$ exactly since $H$ only adds information from $C$ and its independent private coins once $B,C,z$ are known on the matching. This costs at most $2\sqrt\gamma\sqrt{P_0}$ by (7) and $H^2\le H$. For the other term project the **minority sign**, using that $v$ only uses the other endpoint and its private coins. This gives
$$
      [H(v-u)]
       =[\phi(x)(x+(\ell^*-u)/2)(v-u)] .
$$
The residual costs at most $\sqrt{\gamma G}$. For the main term
$$
        [\phi(x)^2x^2]\le2r[\phi(x)x]
              =2r\mathbb E[\phi(x)x]+o(1)=2r P_0+o(1).
$$
Here the cut replacement is applied only to the private prediction. Cauchy proves (9).

Finally, divide (9) by $rP_0$. The three summands are at most
$$
            14r/2^{26},\qquad
            \sqrt{96\cdot26/2^{26}},\qquad
            48\sqrt G/2^{26}
$$
respectively. Their sum is less than one, contrary to (8). This proves (6). The gain depends on projecting the sign before taking absolute values. Using only the squared error of the terminal mean on the whole probe space gives the weaker fourth power in §4.

## 6. The weighted version and comparison with p1157

The independent [adaptive parity §§1–3](../adaptive-parity.md) of p1157 uses an adaptive length and the shorter-segment argument of rare strips. Its finite pruning and normalized graph give a weighted extension of (1). In the notation of adaptive parity (1) one can use **one** length $2k$ and replace $q_h(a)$ in its disjunction by
$$
                q=\frac1{64 k^3}(a/16)^{1/(k-1)}
                        \qquad(k\ge3\text{ odd}).                 \tag{10}
$$
For completeness, its data include edge weights on two finite probability spaces, with sum at most one at each position and label masses at either vertex at most $C/n$ against the other probability measure. The mean activated weight is $a$. The assignment atom bound is $1/n$ and the ordered flip error with repetitions is $\Delta$. Assuming $\varepsilon d\le aq/(16C)$ and $\Delta\le a^2q/(64C^2)$, delete diagonal errors and labels with more than $\theta n$ bad partners, $\theta=aq/(16C)$. The losses in mean are at most $\varepsilon d$ and $C\Delta/\theta\le a/4$. Some test has weight at least $a/2$ left. Prune to minimum integrated degree $m=a/8$ on both sides, losing at most $2m$.

With original vertex masses $\mu_i$ on the disjoint union of the two sides, let $W_{ij}$ be total remaining weight at the position, $d_i=\sum_j\mu_j W_{ij}$, and $P_{ij}=W_{ij}\sqrt{\mu_i\mu_j/(d_i d_j)}$ on retained vertices of positive mass. Its positive unit-eigenvalue vector has entries $b_i=\sqrt{\mu_i d_i}$. It is similar to random walk, and $T_2\le 2/m=16/a$ since $W_{ij}^2\le W_{ij}$. Resolve each step into labels in proportion to their weight. A conflict at a fixed test edge is a wrong argument or a bad flip. The combined supplier weight at any vertex is at most $C(\varepsilon d+\theta)\le qm$. Thus (1) applies with $\kappa=q$, $L_0=16/a$. Indeed sum over resolved paths in the Cauchy step, using the resolved supplier weight, and forget the labels in the second factor after dropping the conflict. The ratio is at most $1/2$, so a conflict-free walk exists, contradicting parity. This proves the claimed finite disjunction. Choosing the length on a shrinking set requires the **actual** $a,\Delta$ bounds, without treating any limiting cut error as zero.


## 7. Checks

[DATA] [Integer path checks](check_ordered_conflicts.py) kept both Cauchy factors with their degree weights. They tested 3,301,987 marked paths on 29 graphs, 27 having an asymmetric relation, and 58 Cauchy comparisons. In 23 of those comparisons they also directly enumerated the complete closed walks to check the supplier orientation and union bound. There were 292 rational parameter checks for §4. [Parallel-label checks](check_parallel_conflicts.py) used a separate matrix-power subtraction for the set of paths with at least one test conflicting with a fixed supplier. All 80 comparisons passed at $k=3,5,7,11$ on 20 weighted graphs with asymmetric conflicts. The tests exercise the walk count, not the general hypothesis supplying $a$ and $\Delta$.

[DATA] [Projection checks](check_minority_projection.py) verified the finite identities behind (8)–(9) on 48 tip laws, with 33,892 active weighted atoms and 292 parameter checks. The unnormalized active law and the full law were kept distinct. In 37 instances the active mass correction is nonzero and in 37 the sign projection has a nonzero residual. None of the numerical tests certifies the posterior limiting arguments.

