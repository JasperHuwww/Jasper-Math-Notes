# Tests depending on the whole hole

**Update.** [Fresh flip](fresh-flip.md) now rules out the joint hypotheses $K_3^Y=o(1)$ and $N=O(n^2)$ at half density. The conditional arguments below are retained for their methods. Statements at arbitrary density or with weaker count hypotheses have separate scope.

[PROOF, provisional hand proof] Use the half regime of [tensor descent](tensor-descent.md), with $N=O(n^2)$ actual four-edge configurations and $K_3^Y=o(1)$. Write a uniform triangle $\tau$ with absent outer pairs as
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad \omega=(a,b,c).
$$
Write $m=m(\omega)$ for the number of representations. Put $A_b=\{p:F(p,b)=1\}$, $P_b p=L(p,b)$ on it, and
$$
            u_\omega(p)=g(p,c)g(a,P_b p),\qquad
            B_\omega=\{p\in A_b:u_\omega(p)=-1\}.
$$
Thus the discrepancy set depends on the outer triple alone. The tests of [reverse words (6)](reverse-words.md) say that except on $o(n^4)$ choices $\tau,p$ with $p\in B_\omega$, both $F(p,s)$ and $H(s,P_b p)$ vanish. Use uniform probability on all $n$ rows for integrals, including those restricted to subsets. We also use $m\to\infty$ in triangle probability by [three reversals §3](three-reversals.md).

## 1. Statement

Choose arbitrary sets $D_{ab}\subseteq A_b$, one per hole, and put $d_{ab}=|D_{ab}|/n$. Uniformly for these choices,
$$
  \mathbb E_\tau\left[
    \frac{d_{ab}^2}{4-d_{ab}}
          -\frac1n\sum_{p\in D_{ab}}u_\omega(p)\right]_+=o(1).   \tag{1}
$$
This strengthens [masked tests (3)](ramsey/masked-tests.md) in the parallel thread by allowing dependence on $a$, providing an explicit bound and including all multiplicities. It does not allow dependence on $c$. The dual assertion holds on the other side for sets depending on $b,c$.

The point is that one can compare **internal labels at the same outer triple**. In the case of small sign bias they would have to agree too often on $D_{ab}$. The comparison is the restricted-output estimate of [overlay moments §5](ramsey/overlay-moments.md), applied within the fibre. No simultaneous activation into row sets from different holes is required.

## 2. Proof

Condition on $\omega$ in the original triangle law. Each of the $m$ internal labels $s$ occurs exactly once. For each such $s$ consider its actual matching from $Z$ to $X$, retaining only outputs in
$$
               J=D_{ab}\setminus B_\omega,\qquad h_0=|J|/n.
$$
Write $v$ for the average size of this restricted matching divided by $n$. In the outer law
$$
                     v=d_{ab}/2+o_{L^1}(1).                      \tag{2}
$$
Indeed, for fixed $a,b$ the cut estimate on $F$ gives
$$
          \sum_s\left|\sum_{p\in D_{ab}}F(p,s)-|D_{ab}|/2\right|
                        =o(n^2)
$$
uniformly. Each $a,b,s$ determines at most one triangle, so this gives the assertion before deleting the outputs in $B_\omega$. The deletions cost $o(1)$ in normalized mean by the first comparison test. Pass to conditional expectations. This is the step that uses independence of $D_{ab}$ from $c$ given the hole.

Sample two internal labels independently at $\omega$. Let $e_\omega$ be their expected number of common inputs with both opposite crosses occupied in the original matchings, divided by $n$, charging all repetitions as failures. Then $\mathbb E_\omega e_\omega=o(1)$. In fact discard the event $m<L$ for a fixed $L$. The first label has atoms $O(1/n)$ and the second has atoms at most $1/L$ given the entire first triangle. Thus the remaining cost is
$$
                        O(1/L)+O(N/(n^2 L)).
$$
For distinct labels a common input with both crosses occupied witnesses an actual four-edge configuration, with bounded multiplicity. First let $n$ increase and then $L$ increase. In particular no rate on angles with two missing crosses is needed.

For $p\in J$ let $\theta_p$ be the probability of occurrence as an output. Counting the expected common inputs by Cauchy–Schwarz from below and a missing cross from above gives
$$
      v^2\le 2n^{-1}\sum_{p\in J}\theta_p(1-\theta_p)+e_\omega
         \le 2(v-v^2/h_0)+e_\omega .                              \tag{3}
$$
For the first inequality, at a common input the first output may fail to belong to the second matching, or conversely. In each direction drop the condition that the second matching uses that input. Each output of the first matching occurs once, giving the displayed sum by independence. For $h_0=0$ take $v^2/h_0=0$.

Thus $h_0\ge v/(1-v/2)-o_{L^1}(1)$ in the sense of the mean negative error. For $v$ above a fixed positive threshold this follows by rearrangement and the small mean of $e_\omega$. For $v$ below the threshold the right side is at most twice the threshold. Let the threshold decrease to zero. Equation (2) gives
$$
            h_0\ge\frac{2d_{ab}}{4-d_{ab}}-o_{L^1}(1).
$$
The test sum divided by $n$ is $2h_0-d_{ab}$, proving (1).

## 3. Arbitrary dense sublists

Take any law of single triangle occurrences with atoms $O(n^{-3})$. At the random hole $a,b$ put
$$
                  q_{ab}(p)=\mathbb E(u_\omega(p)\mid a,b)
                           \qquad(p\in A_b).
$$
For every fixed $t\ge0$,
$$
   \mathbb E_{a,b}\frac1n\#\{p\in A_b:q_{ab}(p)\le t\}
                          \le\frac{4t}{1+t}+o(1).                 \tag{4}
$$
Indeed this law is dominated by a fixed multiple of the original triangle law. Use the indicated set as $D_{ab}$ in (1), and write $d=d_{ab}$. We obtain
$\mathbb E d^2/(4-d)\le t\,\mathbb E d+o(1)$.
The function of $d$ on the left is convex, giving (4) by Jensen, including the case of vanishing mean density. The negative part of $q$ is negligible in mean. Constants in the error may depend on the atom bound. The leading estimate does not.

In particular (4) holds after selecting arbitrary dense sublists at the holes and any fixed positive fraction of those holes. No global selection with a shrinking fraction is asserted. For the original full lists it gives a quantitative version of [product columns (2)](product-columns.md) under the stronger count bound here.

## 4. A discrepancy test on an arbitrary subset

For a fixed $M_n=o(n)$ take any family of triangles with $m\le M_n$. For each $b$ let $E_b\subseteq A_b\times Y$ be an arbitrary set of positions $(p,s)$. No product structure is required. Write
$$
            B^E_\tau=\{p\in B_\omega:(p,s)\in E_b\}.
$$
Let $L_b$ be real matrices vanishing off $A_b\times Y$ with $\|L_b/n\|_{\rm op}\le n^{-\alpha}$ for a fixed $\alpha>0$. Suppose the sampled columns have bounded norm $\|(L_b)_s\|_2\le C$ on the family, where $C\ge1$ is fixed. For any fixed $\delta>0$ the triangles of this family satisfying both
$$
  |B^E_\tau|/n\ge\delta,\qquad
  e_\tau:=n^{-1}\sum_{p\in B_\omega}
                 \big(1_{E_b}(p,s)-L_b(p,s)\big)_+
                                  \le\delta^2/64                 \tag{5}
$$
have vanishing triangle mass. The constant on the right is independent of $C,\alpha$. In contrast to requiring $L_b\ge1$ on nearly all discrepancies, (5) asks only for domination of a chosen indicator on them. Negative entries on the other discrepancies are charged in $e_\tau$.

Suppose a positive mass satisfies (5). As in [tensor descent §2](tensor-descent.md) keep dense lists at a positive fraction of holes. At each such hole select any fixed positive fraction of the list and take the uniform conditional law there. Write $L_s=(L_b)_s$, $U=-L_s g_c/C$ and let $c'$ be the output of a second independent occurrence there. At each hole the vector $\mathbb E_s L_s$ has norm $o(1)$ uniformly, since the conditional density of $s$ relative to uniform is bounded and $\|L_b/n\|_{\rm op}\le n^{-\alpha}$. Use
$$
          -L_s(p)u_\omega(p)=-L_s(p)+2L_s(p)1_{B_\omega}(p).
$$
Multiplying by the conditional $q_{ab}(p)$ and averaging gives
$$
 \begin{split}
 C\mathbb E\langle U,g_{c'}\rangle
    &\ge 2\mathbb E\,n^{-1}\sum_{p\in B^E_\tau}(q_{ab}(p))_+
                                         -2\mathbb E e_\tau-o(1)\\
    &\ge 2(\delta/8)(\delta/2)-2\delta^2/64-o(1)
      \ \ge\ \delta^2/16-o(1).
 \end{split}                                                       \tag{6}
$$
The negative part of $q$ costs $o(1)$ by (4), boundedness and Cauchy–Schwarz with the column bound. For the second line apply (4) at $t=\delta/8$. The fraction of low tests lost from $B^E_\tau$ is at most the fraction in the entire active set even when $B^E_\tau$ depends on $s,c$. No conditional independence of this last set is used.

The same lower bound holds on every fixed positive fraction of retained holes. Apply the simultaneous covariance selection of [anchor walk §2](ramsey/anchor-walk.md) to $U,g_c$ before taking the two draws. Thus for every fixed $\xi>0$ the mixed comparison is at least a fixed $\lambda>0$ outside mass $\xi+o(1)$, by the conditional variance bound and (6). The threshold can be chosen independently of $\xi$. For projections of rank $\lfloor n^\alpha\rfloor$ (decrease $\alpha$ to below one if necessary), the average squared projection of $U$ is $O_\xi(n^{-\alpha})$ by the $b,s,c$ atom bound and the low operator norm at each $b$. This is precisely [tensor descent (4)](tensor-descent.md). Sections 3–5 there give the contradiction, proving (5).

The same conclusion holds for $L_{b,j}$ with norm bound $\|L_{b,j}/n\|_{\rm op}\le j^{-\alpha}$ where $j$ is the upper dyadic endpoint of $m$. In (6) use the summable low-part estimate of [ordered descent §6](ordered-descent.md) and its proof of the adaptive projection estimate (3) there, followed by the prefix argument. The sampled column bound is again imposed at the chosen $b,j,s$ only.


## 5. A bounded minorant detecting every part of the disagreement measure

For any family of triangles $\mathcal T$ define
$$
     W_b(p,s)=\frac1n
       \#\{\tau\in\mathcal T:\ b,s\text{ as specified},\
                                              p\in B_\omega\}.
$$
Each entry belongs to $[0,1]$ since a fixed $b,s$ leaves at most $n$ choices. Write $\langle T,L\rangle=\mathbb E_{b,p,s}T_b(p,s)L_b(p,s)$ and use the corresponding normalized norm. A sequence $T$ will be called approximable here if for some $k_n=n^{o(1)}$ there are matrices $T'_b$ of rank at most $k_n$ for every $b$ with $\|T-T'\|_2=o(1)$ in this common norm. This refers to approximation in mean, with no bound on entries of $T'$.

We prove the following strengthening of the single-minorant argument in the parallel [masked tests](ramsey/masked-tests.md). There is **one** approximable sequence $0\le T\le W$ satisfying
$$
         \lim_{\epsilon\downarrow0}\limsup_n
               \mathbb E_{b,p,s} W_b(p,s)
                           1_{\{T_b(p,s)<\epsilon\}}=0.           \tag{8}
$$
In particular for **any** sequence of test sets of positive $W$ mass bounded away from zero, the same $T$ has mass bounded away from zero on them, even if the sets are chosen after $T$. The bound can depend on that mass. This does not claim that $W$ itself is approximable.

First restrict to $m\le M_n=o(n)$ losing $o(1)$ total $W$ mass, possible by [reverse words (18)](reverse-words.md) and diagonal selection. We may also omit the vanishing mass of disagreements with $F(p,s)=1$ or $H(s,P_b p)=1$, so $T$ may be required to vanish there. In what follows write $W$ for the restricted array. Omitting these records changes the normalization in (5) by $o(1)$ in triangle mean for bounded test indicators. For the unbounded tests below use the mean-square bound and Cauchy–Schwarz. Indeed each $b,s$ supports at most $n$ triangles, and all omissions refer to a vanishing fraction of the $n^4$ records.

### 5.1. A fixed target

For every fixed $\rho\in(0,1]$ and all $E\subseteq\{(b,p,s):p\in A_b\}$ with $\langle W,1_E\rangle\ge\rho$, we have for any fixed $C\ge1,\alpha>0$ and all sufficiently large $n$
$$
    \inf_L\left\langle W,(1_E-L)_+\right\rangle
                             \ge \beta_\rho,\qquad
                   \beta_\rho=\rho^3/4096.                       \tag{9}
$$
The infimum uses matrices vanishing off the active rows with $\|L_b/n\|_{\rm op}\le n^{-\alpha}$ for each $b$ and $\|L\|_2\le C$. The lower bound is independent of $C,\alpha$. To see this, among the triangles of the family at least $(\rho/2)n^3$ have $|B^E_\tau|/n\ge\rho/2$, since there are at most $n^3$ triangles. Remove at most $(\rho/8)n^3$ with column norm above $C\sqrt{8/\rho}$ by the pair count. On the others (5) with $\delta=\rho/2$ implies $e_\tau>\rho^2/256$ apart from $o(n^3)$ choices. The sum divided by $n^3$ is the pairing in (9) up to the omission error. This gives (9), uniformly since any failing choices would define a contrary sequence.

For a fixed $L$ the pairing in (9) is the maximum of $\langle T,1_E-L\rangle$ over $0\le T\le W$. Both feasible sets are compact convex in finite dimension and the pairing is affine in each variable. The finite-dimensional minimax theorem gives such a $T$ with
$$
          \langle T,1_E\rangle\ge\beta_\rho,\qquad
                     \sup_L\langle T,L\rangle\le1.               \tag{10}
$$
For each $b$ let $T_b^{\rm low}$ be the part of $T_b$ with singular values of $T_b/n$ at most $n^{-\alpha}/C$. The test $L_b=C T_b^{\rm low}$ is feasible, since projection leaves the zero rows zero. Thus $\|T^{\rm low}\|_2^2\le1/C$. Each remaining matrix has rank at most $C^2 n^{2\alpha}$ by its squared norm. Taking $C$ slowly increasing and $\alpha$ slowly decreasing to zero gives the stated approximation property for a fixed target sequence. All estimates before the diagonal are uniform in $E$.

### 5.2. One choice for all targets

At fixed $\rho$ and fixed $C,\alpha$, start from the whole set of positions. While the remaining set has $W$ mass at least $\rho$, use (10) on it and remove all its entries where the new $T$ is at least $\beta_\rho/2$. This removes $W$ mass at least $\beta_\rho/2$, since the other entries carry at most $\beta_\rho/2$ in $T$ mass. At most $J_\rho=\lceil 2/\beta_\rho\rceil$ rounds are required. Sum all chosen arrays and divide by $J_\rho$, calling the result $T^{(\rho)}$, with zero if no round was needed. It lies between zero and $W$, is at least $\beta_\rho/(2J_\rho)$ outside a set of $W$ mass below $\rho$, and has an approximation of rank at most $J_\rho C^2 n^{2\alpha}$ per matrix at common norm error at most $1/\sqrt C$.

Use $\rho_i=2^{-i}$ and $T=\sum_{i=1}^{l}2^{-i}T^{(\rho_i)}$. First fix $l$, take $C=l^2$, $\alpha=1/l$ and take $n$ large enough for all the preceding estimates for $i\le l$. Increase $l=l(n)\to\infty$ slowly enough that the sum of the rank bounds is $n^{o(1)}$. This gives the approximation, since the total error is at most $1/l$. For each fixed $i$ and all sufficiently large $n$, at threshold $2^{-i}\beta_{\rho_i}/(2J_{\rho_i})$ the omitted $W$ mass is at most $\rho_i$. This proves (8), also after reinstating the discarded $o(1)$ mass.

## 6. Projection onto the two incident shadows

Set $\bar W(p,s)=\mathbb E_b W_b(p,s)$ and $\bar T(p,s)=\mathbb E_b T_b(p,s)$. Then $0\le\bar T\le\bar W$, $\bar T$ vanishes on $F=1$, and the version of (8) with $\bar W,\bar T$ holds. Indeed for any $\epsilon,\theta>0$ the $\bar W$ mass on $\bar T<\epsilon$ is at most the $W$ mass on $T<\theta$ plus $\epsilon/\theta$, by $W\le1$. Also $\bar T$ is approximable by one matrix of rank $n^{o(1)}$. Average the approximations $T'_b$ and use convexity of the nuclear norm. The nuclear norm after division by $n$ is at most $\sqrt{k_n}(\mathbb E_b\|T'_b/n\|_{\rm Frob}^2)^{1/2}=O(\sqrt{k_n})$. Truncation to $\lceil k_n\log n\rceil$ directions has squared error $O(1/\log n)$, since the singular values are decreasing. The dual statement on $YZ$ follows either by swapping the two sides at the outset or by pushing each $T_b$ along the partial injection $P_b$ before averaging.

For the full triangle family, the parallel thread's [marked pivots (2)](ramsey/marked-pivots.md) ensures positive total disagreement mass even after requiring the first and second edges to lie inside any common positive-density mark set. In applying (8) the array can be constructed for each chosen family. No assertion here makes the disagreement law uniform over all missing pairs.

