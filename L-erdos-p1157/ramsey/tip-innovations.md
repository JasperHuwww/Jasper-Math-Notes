# A power threshold for triangle tips and unsigned reversals on dense squares

[PROOF, provisional hand proof for audit] This combines the probes in [rectangle innovations §§2,5](rectangle-innovations.md), the row packing of [innovation walks §2](innovation-walks.md) and p1157 [weighted descent §2](../weighted-descent.md). It replaces every fixed power of the logarithm in weighted descent (2) by a positive power, with exponent allowed to depend on the retained mass. It gives a corresponding extension of weighted descent (12). The proof is independent of the spectral arguments in the two innovation notes.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square of common order $n$ with $(1/2+o(1))n^2$ entries and $N=o(n^3)$ four-entry sets on at most seven points. Put
$$
       R=1+N/n^2,\qquad v=n/R,\qquad m=\lfloor\log v\rfloor .
$$
Use shadows $F,G,H$ on $XY,XZ,YZ$, sign $g=2G-1$, and $P_b p=z,\ T_b z=p$ at an entry $(p,b,z)$. In the half regime the shadows are cut-close to $1/2$ and the three angular flips hold with $o(n^3)$ errors by [half cap §7](../half-cap.md). All denominators are full. Undefined tests are zero.

Take any list of distinct triangles
$$
  (a,s,t),\quad (x,b,t),\quad (x,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $q=q(a,b,c)$ for the number of representations of that tip on the list. At a fixed tip the $s$ are distinct. In fact $(a,b,s)$ determines the triangle by $t=P_s a,\ x=T_b t,\ c=P_s x$. For $z$ with $H(b,z)=1$ write
$$
                W_\tau(z)=g(a,z)g(T_b z,c).
$$
Suppose the two active tests of [adaptive triangles (2)](../adaptive-triangles.md) hold, in the equivalent form
$$
    n^{-4}\sum_\tau\sum_{z:H(b,z)=1}
       1_{\{W_\tau(z)=-1\}}\,[H(s,z)+F(T_b z,s)]=o(1).                   \tag{1}
$$
Then for every fixed $\delta>0$ there is $c_\delta>0$ such that for all large orders
$$
         \boxed{\quad n^{-3}\#\{\tau:q\le v^{c_\delta}\}<\delta.\quad}    \tag{2}
$$
In particular every $v^{o(1)}$ cutoff captures negligible occurrence mass. The estimate holds after arbitrary sublist selection, with its own multiplicities. Only the key $(a,b,s)$, the signs and (1) are used in proving (2).

For $S\subseteq Y$ let
$$
 K(S)=n^{-4}\sum_{b,s\in S}\sum_{\substack{p\in A_b\cap A_s\\
                                          t\in B_b\cap B_s}}
             G(T_b t,P_s p)G(T_s t,P_b p)
$$
where $A_b,B_b$ are the domain and image of $P_b$. For each fixed $\rho>0$ there is $\eta=\eta(\rho)>0$ such that in the half regime
$$
  \boxed{\quad N=O(n^{2+\eta})\quad\Longrightarrow\quad
                   \liminf_n\inf_{|S|\ge\rho n}K(S)>0.\quad}            \tag{3}
$$
It suffices to take $0<\rho\le1$. For $N=n^{2+o(1)}$ or smaller this works for each fixed $\rho$ on the same sequence. We do not obtain an exponent independent of $\rho$. The statistic counts unsigned six-edge reversals, with the usual negligible degeneracies. It is not a four-edge count.

## 2. Mistakes for independent symbols

Take any sublist of mass $d\ge\delta$, where mass means size divided by $n^3$. It still satisfies (1). We will show that its maximum multiplicity is at least $v^{2c_\delta}$. Draw $m$ independent uniform symbols $z_i\in Z$ with replacement. For each fixed probe tuple use **uniform** $a\in X$ for the conditional means
$$
      X_i=g(a,z_i),\quad b_i=X_i-\mathbb E_a[X_i\mid X_1,\ldots,X_{i-1}],
      \qquad Y_i=H(b,z_i)g(T_b z_i,c).
$$
Here $b_i$ is a real prediction error, distinct from the label $b$. For fixed $b,c$ and probes, $Y_i$ has no dependence on $a$. We have $|b_i|\le2$, $0\le b_iX_i\le2$. Fix the earlier probe symbols arbitrarily. With current symbol $z$, let $A(a,z)$ indicate a mistake by the sign of the conditional mean, predicting positive at ties. Then $b_i X_i\ge A(a,z)$. The predictor does not use later probes.

By cut of $H$, $|B_b|\ge n/4$ at all but $o(n)$ labels $b$. At a fixed such strip, as $z$ varies there are at most $2^{i-1}\le2^m$ predicted sign strings, one for each possible earlier history. By [innovation walks §2](innovation-walks.md) with $\kappa=1/4$, all but $o(n)$ rows $a$ disagree with every such string on more than $\lambda n$ places of $B_b$, with $\lambda=1/3200$. The error is uniform over strips and lists of strings, bounded by the exceptional fraction from the cut plus $O(\sqrt{2^m/v})$. There are at most $n$ occurrences per $(a,b)$. Hence writing $\int$ for the sublist sum divided by $n^3$,
$$
                     \int\mathbb E_z H(b,z) A(a,z)\ge\lambda\delta-o(1).
                                                                         \tag{4}
$$
There is no conditioning of the uniform law of $a$ on membership in the triangle list.

## 3. A one-probe signed gain

On $H(b,z)=1$ put $h(s,z)=2H(s,z)-1$. Off the errors in (1),
$$
              W_\tau(z)\ge h(s,z)+2(1-H(s,z))F(T_b z,s).                 \tag{5}
$$
Indeed when either test is positive the right side is one and agreement is required. Otherwise the right side is minus one. This is the symbol version of [weighted descent §2](../weighted-descent.md). Multiply by $b_i X_i\ge0$. The signed term has integral $o(1)$ by the cut of $H$. At each fixed $a,b$ the sublist is a binary mask on $s$ by Latin uniqueness, and $H(b,z)b_i X_i$ is a bounded function of $z$. A failure in (1) costs at most four, with no factor depending on the prefix.

The remaining term gives
$$
    \int\mathbb E_{z_i} b_iY_i\ge
          2\int\mathbb E_z H(b,z) A(a,z)(1-H(s,z))F(T_b z,s)-o(1)
                                  \ \ge\ \gamma_\delta>0.               \tag{6}
$$
For the last inequality, insert $1-H(s,z)$ into (4) by cut at fixed $a,b$ exactly as for the signed term. Then freeze $a$ and use the actual partial Latin position $(b,z)\mapsto p=T_b z$ with independent test $s$ in [moving glue §1](moving-glue.md). The list is a mask on $(b,s)$, $1-H(s,z)$ is a mask on $(z,s)$, and $A(a,z)$ is a position restriction. Thus insert $F(p,s)=1$ on positive mass. Otherwise some fixed-$a$ fibres would have initial mass bounded below and vanishing activated mass, contradicting (2) there. This is uniform in $i$ and every earlier probe string by the same contrary-sequence argument. In particular only fixed-complexity removal is used.

## 4. Multiplicity by exact normalization

For a fixed $0<t\le\min(1/4,\gamma_\delta/8)$ put $P=\prod_{i=1}^m(1+t b_iY_i)$. This is positive. Under the uniform law on the sublist and the probes, Jensen and $\log(1+u)\ge u-u^2$ for $|u|\le1/2$ give
$$
      \int\mathbb E_{\mathbf z}P
          \ge d\exp\big((t\gamma_\delta/d-4t^2)m\big)
          \ge \delta\exp(t\gamma_\delta m/2).                           \tag{7}
$$
At **every** fixed $b,c,\mathbf z$ one has $\mathbb E_a P=1$. Indeed the $Y_i$ are constants, and removing the last factor by conditioning on the earlier $X_i$ leaves the earlier product. Iterate down to the empty product. All triangles at a tip have the same product. Consequently
$$
        \int\mathbb E_{\mathbf z}P
            =\mathbb E_{a,b,c,\mathbf z} q(a,b,c)P\le \max q.             \tag{8}
$$
In (8) the multiplicities are those on the sublist. Taking $c_\delta=t\gamma_\delta/8$ works for large $v$. A sublist of mass at least $\delta$ formed by all occurrences with original $q\le v^{c_\delta}$ would violate (7)–(8). This proves (2). We used (1) only in the mean for one probe, without demanding a rate relative to $\log v$.

## 5. From a triangle list to dense label squares

Fix $\rho>0$. By [three-input paths (1)](three-input-paths.md) there is a uniform $\Delta=\Delta(\rho)>0$ such that on all large orders for the complete triangle list with $s,b\in S$, $|S|\ge\rho n$,
$$
  n^{-4}\sum_\tau |U_{abc}|\ge \Delta,\qquad
  U_{abc}=\{p\in A_b:g(p,c)\ne g(a,P_b p)\}.                             \tag{9}
$$
This is the unmasked discrepancy. Uniformity over half-regime sequences follows by a contrary diagonal taking all defining errors to zero. Alternatively [finite options (2)](../finite-options.md) suffices here on choosing $\eta<1/2$ below.

Suppose along a subsequence $K(S)=o(1)$. Then (1) holds by [adaptive triangles §7](../adaptive-triangles.md). To check both tests directly, on the common active domain the two crossed signs are opposite up to $o(n^4)$ errors. Their agreement indicator is twice the product of the occupied indicators minus half the sum of the signs, and each single-sign sum at fixed labels is negligible by cut and partial injections. For $p=T_b z$,
* if $F(p,s)=1$, use the swap at $p,t$ to obtain $g(a,z)=-g(x,P_s p)=g(p,c)$ by the angular flip at $s$ on $x,p$,
* if $H(s,z)=1$, use the swap at $x,z$ to obtain $g(p,c)=-g(T_s z,t)=g(a,z)$ by the angular flip at $s$ on $T_s z,a$.

The quadruple for either swap recovers the triangle and test, and each exceptional angular flip has at most $n$ lifts by choosing $b$. Coincident angle vertices have negligible full mass.

Use (2) with $\delta=\Delta/4$. Choose a fixed
$$
      0<\eta<\min\{1/2,\ c_\delta/(1+c_\delta)\}.
$$
For $N=O(n^{2+\eta})$, $R=O(n^\eta)$ and $v^{c_\delta}/R\to\infty$. Discard all occurrences with $q\le v^{c_\delta}$. This costs at most $\Delta/4$ of (9), so there are still at least $3\Delta n^3/4$ occurrences. Choose a tip proportionally to its surviving multiplicity, then $s$ uniformly at that tip. The maximum conditional atom is at most $v^{-c_\delta}$ since entire tips were kept or discarded. The marginal atoms are $O_\Delta(1/n)$ because $a,b$ determine the occurrence when $s$ is given. By (1),
$$
              \mathbb E\, n^{-1}\sum_{p\in U_{abc}} F(p,s)=o(1).
$$
Apply [fresh flip (4)–(5)](../fresh-flip.md) with the tip as parameter and $l_n=v^{c_\delta}$. It gives $\mathbb E|U_{abc}|/n=o(1)$ on the retained occurrences, contradicting (9). This proves (3). The proof works in all three orientations. No conclusion for an arbitrary graph of pairs follows from (9), which concerns a square.

For an arbitrary list satisfying (1) at $R=n^{o(1)}$, the same argument gives $n^{-4}\sum_\tau |U_{abc}|=o(1)$ without using (9), since (2) yields $q/R\to\infty$ in occurrence mass. By [adaptive triangles §7](../adaptive-triangles.md) the two-draw argument then rules out any positive sublist with $q/v\to0$ uniformly. For fixed $N=O(n^{2+\eta})$ with $\eta>0$ the dependence on $\delta$ in (2) matters, so that last full-sequence deduction is not being made at an arbitrary fixed $\eta$.

## 6. An explicit local exponent on the extra strip

For $0<\kappa\le1$ let
$$
   L_{bs}=\{z:H(b,z)=1,\ H(s,z)=0,\ F(T_b z,s)=1\},\qquad
                  \lambda_\kappa=\kappa^2/200 .
$$
Then, under (1), with $c(\kappa)=\lambda_\kappa^2/64$,
$$
      n^{-3}\#\{\tau: |L_{bs}|\ge\kappa n,\ q\le v^{c(\kappa)}\}=o(1).
                                                                         \tag{10}
$$
In this statement the exponent is independent of the retained triangle density. It needs no removal lemma beyond the input assumptions on the shadows.

Indeed consider any contrary sublist of positive mass $d$. At each fixed $b,s$ apply the packing of §2 on $L_{bs}$ itself. Each $a$ supports at most one occurrence at this pair. Thus the number of row exceptions is $o(n)$ uniformly per pair, so the extra term on the right of (6), including its factor two, is at least $2d\lambda_\kappa-o(1)$. The signed term is still $o(1)$ by cut with the restricted list. The one-probe gain under the probability law on this list is therefore at least $\lambda_\kappa$. Use $t=\lambda_\kappa/8$ in (7)–(8) to contradict the claimed cutoff.

Conversely, apart from a set of label pairs of arbitrarily small fixed mass, $|L_{bs}|/n$ stays above a sufficiently small fixed $\kappa$. Otherwise a dense selector of pairs with uniformly vanishing strip sizes allows insertion of $1-H(s,z)$ on the actual positions $(b,z)$ by cut, then $F(T_b z,s)$ by moving glue with that selector, a contradiction. This is another proof of (2). The bound on exceptional mass here depends on $\kappa$. By [reverse words §5](../reverse-words.md), $|L_{bs}|/n=(1-d_{bs})/8+o_{L^1}(1)$ for the matching correlation defined there. Thus for small fixed $\kappa$, the low tips remaining at the exponent in (10) can occur on positive mass only near the extreme positive correlation.

## 7. A gain relative to the effective input rank

Let $d_\epsilon$ be the least rank capturing $1-\epsilon$ of the squared singular mass of $g/n$. For fixed $0<\epsilon<1$ put $r=d_\epsilon$ and assume $v/r\to\infty$. Under (1), for each fixed $\delta>0$ there is $c=c(\epsilon,\delta)>0$ with
$$
        \boxed{\quad n^{-3}\#\{\tau:q\le r(v/r)^c\}<\delta\quad}           \tag{11}
$$
for all large orders. This is an increase over the tightness bound in [residual masks §5](../residual-masks.md). It can be used without knowing a rate for $r$ or the shadow errors.

Suppose otherwise. Take sublists of mass at least $\delta$ with maximum own multiplicity $Q\le r(v/r)^{o(1)}$ on a contrary diagonal. Put $s_0=\min(\sqrt r,\exp\sqrt{\log(v/r)})$, tending to infinity since $g$ is cut-small. Choose a separated dyadic rank $k$ between $r/s_0$ and $r-1$ by [adaptive triangles (6)](../adaptive-triangles.md). Thus $\sqrt{k}\sigma_{k+1}(g/n)=o(1)$, $Q/k\le(v/r)^{o(1)}$ and $Q=o(v)$. The residual $U=g-g^{[k]}$ has row norms at most one, probability operator norm at most $1/\sqrt k$, and squared energy above $\epsilon$.

Use $\Xi=Y\times Z$, $\xi=(b,c)$ and
$$
       T(a,\xi)=q(a,b,c),\qquad V_\xi(z)=H(b,z)g(T_b z,c).
$$
The two marginal densities of $T$ are at most one by the keys $(a,b,s)$ and $(b,c,s)$. In the second key recover $x=T_s c$, then $t=P_b x$ and $a=T_s t$. Using full probability norms we have
$$
   \langle U,TV\rangle
       =\int \mathbb E_z H(b,z)U(a,z)U(T_b z,c)+o(1)\ge\tau>0.            \tag{12}
$$
The first step is the head-tail estimate [residual masks (4)](../residual-masks.md). At fixed $b,s$ both $a,c$ are injective in the occurrence and $p=T_b z$ is injective in $z$, so the head costs at most $\sqrt k\sigma_{k+1}$. Positivity is exactly [residual masks (12)](../residual-masks.md) for a separated tail, which uses both active tests without any multiplicity bound.

Follow [rectangle innovations §6.1](rectangle-innovations.md) verbatim on this new endpoint space. It gives a mask $D_0(i,\xi)$ on $\Xi^2$ such that
$$
    \mathbb E_{a,i,\xi}T(a,i)T(a,\xi)D_0(i,\xi)\gg_\tau1,
        \qquad\sup_\xi\mathbb E_i D_0(i,\xi)\ll_\tau1/k .
$$
Condition the prediction on $i$ with weights $T(a,i)$ on $a$, using $m'=\lfloor\log(v/Q)\rfloor$ independent uniform symbols. For every fixed $b$ with $|B_b|\ge n/4$, weighted packing in [rectangle innovations (11)](rectangle-innovations.md) costs $O(\sqrt{2^{m'}Q/v})+o(1)=o(1)$ under the joint weight $T(a,i)$ on $a,i$. This bound is valid for any finite index space. For each fixed $a,b$ the average of $T(a,(b,c))$ over $c$ is at most one by the first key. Hence (4) retains positive mass in the weighted law $T(a,i)D_0(i,\xi)$ on occurrences and $i$.

Sample an index $i(a)$ at each row with subprobabilities $T(a,i)/|\Xi|$. At a null index discard the row. Otherwise restrict occurrences by $D_0(i(a),\xi)$. For every fixed function so chosen the mistake is again a mask on $(a,z)$, and (5) with the signed cut estimate applies to the thinned list. For a positive fraction of choices the initial mistake mass stays positive, so both insertions of (6) work uniformly there. For the other choices the lower bound is $-o(1)$. This yields a positive averaged one-probe gain in the weighted law. The Jensen lower bound and exact conditional normalization of [rectangle innovations (12)](rectangle-innovations.md) now give $Q/k\gg(v/Q)^\alpha$ for fixed $\alpha>0$. This contradicts $Q/k\le(v/r)^{o(1)}$ and proves (11).

The relative improvement concerns the input rank. It does not on its own give $q\gg R$ when $R$ is allowed to be much larger than $v$, and it does not extend (3) to all $o(n^3)$ counts.

## 8. Finite accounting

[DATA] [Exact checks](check_tip_innovations.py), seed 1157371, tested 950 masked cyclic tables of orders 1 through 10, including all masks through order 3. They counted 1,972 selected triangles, 112 occurrences at repeated tips, 10,955 active tests, 1,254 extra-strip tests, 23,096 signed inequalities with the actual error, 20,272 conditional normalizations and 899 whole-tip trims. The script checks the two swap recovery maps and the angular error loads. The checks do not certify packing, removal, asymptotic agreement or the exponents.
