# Three tests on a triangle and an independently restricted arm

[JOINT PROOF, provisional hand proof] The standing assumptions are the subcubic half regime of [partner probes §1](partner-probes.md). Sections 1–2 do not use a vanishing centre statistic. We use [moving glue §§1,3](moving-glue.md). The first two bits below are the unmarked version of the matching argument of [marked sign arrays §1](../marked-sign-arrays.md). We then change the frozen variable to prescribe a third bit. This permits arm choices that depend on the input row and the output label jointly.

## 1. Rectangles at a fixed pair

Take independent free $a,b,s,i$ in $X,Y,Y,X$ respectively. Require cells $(a,s,t)$ and $(i,b,z)$. Allow arbitrary marks
$$
                     A(a,b,s),\qquad B(a,b,i)
$$
in $[0,1]$. Thus $A$ can enforce the actual triangle
$\tau=((a,s,t),(r,b,t),(r,s,c))$ with all its outer holes and any occurrence restriction by the key $a,b,s$. Let $B$ be zero outside the second cell domain. Suppose the marked mass stays bounded below with denominator $n^4$. Then **each** pattern of
$$
                  F(i,s),\qquad H(s,z),\qquad G(i,t)               \tag{1}
$$
has positive lower mass. The constant may depend on the initial mass. In particular at almost every pair $(a,b)$ in the iterated lower-tail sense, every rectangle with sides of sizes at least $\delta n$ in the two allowed domains realizes all eight patterns with positive density in units of $n^2$. No equality of their probabilities is asserted.

**Proof.** Reduce to indicators by taking fixed small positive levels. Impose $F(i,s)$ first by the cut of $F$ at each $a,b$. Freeze $a$ and use position $(i,b)\mapsto z$ with test $s$. The old restrictions are a position mark, an $(i,s)$ mask and a $(b,s)$ mask. Moving glue inserts either value of $H(s,z)$. Now freeze $b$ and use position $(a,s)\mapsto t$ with test $i$. The entire first mark is on the position, the second is on $(a,i)$ and both previous bits are on $(s,i)$. This inserts either value of $G(i,t)$. In each step if the new mass vanished on a subsequence, averaging in full denominators would give frozen fibres of positive old mass and vanishing new mass, a contradiction. To get the conditional assertion, choose worst rectangles at the offending pairs and discard all other pairs. Split by the pattern if needed. The chosen sides need only know $a,b$, as required.

In the last step one may keep **any** previous mark on $(b,i,s)$ if the preceding mass including that mark is positive. In particular if the hypotheses of marked sign arrays (1) hold then one can insert either one of its two invariant marks on the actual arm at $b$ tested by $s$ together with (1). Indeed freeze $a$ when invoking that result for the first two bits. The chosen mark is on the permitted face in the last step here. No simultaneous insertion of the two invariant marks follows.

At fixed $a,b$ one can also take a fixed number of $s$ indices and a fixed number of $i$ indices, with arbitrary separate joint marks on the two tuples depending on $a,b$. If the starting mass with all required cells is positive, prescribe all three bits in every slot. Insert one slot at a time, freezing all other $s,i$ coordinates. Every earlier slot is now a mark on at most one side, with the shared $a,b$ allowed. This proves the assertion by finite induction.

For either sign $\sigma$ set
$$
 X_\sigma=\begin{cases}f(i,s)&g(i,t)=\sigma,\\
                        h(s,z)&g(i,t)=-\sigma.\end{cases}
$$
By [centre split (3)](../centre-split.md) and the angle flip, if $K_\sigma^Y=o(1)$ and $A$ uses only triangles, every slot with $X_\sigma=1$ has
$W=g(a,z)g(i,c)=1$ outside $o(n^4)$ errors in the one-slot count. The errors vanish also in any fixed array by the free extensions. Thus all these forced agreements survive the marks. This gives no prescribed value of $W$ at $X_\sigma=-1$. Indeed the attempted additional prescription of $G(i,c)$ at the last step above would involve all three of $a,s,i$ with $b$ fixed.

## 2. Two lower bounds for the opposite probes

For $\tau$ and $\omega$ in the order of [partner probes §1](partner-probes.md), let $w=P_b i$, $u=P_s i$ be the two probe symbols. A $10$ test in (1) gives precisely this pair up to $o(n^4)$ exceptions by [tip costs §7](tip-costs.md). At $s$ the angle flip gives $g(a,u)=-g(i,t)$ except on $o(n^4)$ tests. Thus for arbitrary $A(a,b,s)$ on forward triangles and $B(a,b,i)$ as in §1 of positive joint mass there are $\Omega(n^4)$ opposite pairs with either prescribed sign of $g(a,u)$, keeping both marks. The first symbol $w$ can be used in $B$. For example, for each fixed $\delta>0$ take arbitrary $T_a\subset Z$ of size at least $\delta n$ at each row. Then on almost all forward triangles in the iterated lower-tail sense, linearly many opposite occurrences have $w\in T_a$ and a prescribed sign of $g(a,u)$. Indeed at fixed $a$, $\mathbb E_i F(i,b)1_{T_a}(P_b i)=|T_a|/(2n)+o_{L^1(b)}(1)$ uniformly by the cut of $H$. This supplies the joint mass for any positive forward sublist. The exchanged version uses a separate insertion at the end of this section.

Here is a separate lower bound when **both** probe sets are chosen by the row. Use any $T_a,U_a\subseteq Z$ with both sizes at least $\delta n$ and **any** positive-density relation $J(a,i)$. There are $\Omega(n^4)$ opposite pairs with
$$
                  J(a,i)=1,\qquad w\in T_a,\qquad u\in U_a.        \tag{2}
$$
This time the forward list is unrestricted. Both marks can depend on the order.

To prove this, put
$$
 x_{ai}=\mathbb E_b F(i,b)(1-F(a,b))1_{T_a}(P_b i),\qquad
 y_{ai}=\mathbb E_s F(i,s) F(a,s)1_{U_a}(P_s i).
$$
Both are bounded away from zero in probability in the iterated sense. For instance, before imposing $F(a,b)=0$ the first sum is $\mathbb E_w G(i,w)1_{T_a}(w)$, at least $\delta/2-o(1)$ in mean deficit by the cut of $G$. On any positive set of pairs $(a,i)$ apply moving glue with position $(i,w)\mapsto b$, test $a$, the pair mark and the $(w,a)$ mask. This imposes $F(a,b)=0$. Taking low sublevel sets proves the assertion. The $y$ argument inserts the positive bit instead.

Consequently $\mathbb E J x_{ai}y_{ai}$ has positive lower limit. Insert $H(b,P_s a)=1$ by the cut of $H$ at fixed $a,i$, as in partner probes §1. To insert $H(b,P_s i)=1$, freeze $a$ and use position $(i,s)\mapsto u$ with test $b$. The mark $J$ and the $U_a$ test are position marks, the $T_a$ test is an $(i,b)$ mask and the earlier incidence is an $(s,b)$ mask. The remaining one-coordinate requirements are allowed. The two positive incidences recover $r=T_b P_s a$ and $k=T_b P_s i$. For the forward triangle the flip at $t$ gives $F(r,s)=1$ from $F(a,b)=0$, then the flips at $r,s$ give the other holes. For the reverse triangle the flip at $i$ gives $H(s,w)=0$ and those at $u,b$ give the other holes. A failed angle fixes its offending triple of coordinates up to the Latin reconstruction and leaves at most $n$ extensions. This proves (2). The steps do not give (2) with an arbitrary further restriction on the joint pair $(b,s)$, which could already change the initial product.

To mark $u$ and prescribe $g(a,w)$, keep $F(i,s)=1$ with $w=P_b i$ and $u=P_s i$. At fixed $a,s$, averaging over $i$ with $u\in U_a$ and $F(i,s)=1$ gives $|U_a|/(2n)+o_{L^1(s)}(1)$. Now $F(i,b)=1$ costs a factor $1/2$ by the cut of $F$ at fixed $a,s$ against $A(a,b,s)$. Freeze $a$ and use $(i,b)\mapsto w$ with test $s$ to insert $H(s,w)=0$. Freeze $s$ and use the same position with test $a$ to insert either value of $G(a,w)$. All masks now use only the permitted faces. This proves the exchanged version for the row-dependent $U_a$ with arbitrary forward restriction. The conclusion does not use a false identification of the $01$ centre sign with $g(a,w)$.

## 3. A strict loss in the baseline after any positive retention

This section first uses no reversal assumption. Given weights $0\le R\le1$ on the forward occurrences, put $p_a=\mathbb E[R\mid a]$ in the original row law. Let $z$ be fresh uniform, $\chi=H(b,z)$ and $i=T_b z$ on activation. Let $L_R^\pi(a,z)$ be the conditional mean of $2\chi R 1_\pi$ for a pattern $\pi$ of (1). For each fixed $\rho>0$,
$$
  \lim_{\epsilon\downarrow0}\limsup_n
        \Pr_{a,z}\left\{p_a\ge\rho,\ \min_\pi L_R^\pi(a,z)
                                 \le\epsilon\right\}=0 .           \tag{3}
$$
In fact the sum over the patterns equals $p_a+o_{L^1}(1)$ by the cut of $H$ and the label atom bound at each typical row. A positive set of offending $(a,z)$ with one common pattern of vanishing mass gives the second mark of §1 via $z=P_b i$. Use the actual triangle condition times $R$ as first mark. In the original row law the probability integral of $2\chi R$ on these cells equals $2/(nM_0)$ times their weighted count, where $M_0$ is the total number of triangles. Uniform rows give the same estimate up to $o(1)$ by row count concentration. This contradicts §1. The conclusion holds for every sequence of occurrence masks.

Write $C_R$ for the disagreement profile of [opposite charge §2](opposite-charge.md), $B_R=\mathbb E_{\tau\mid a}2\chi R X_\sigma$ for the signed baseline, and
$$
     \Lambda_R=2\min_{j=\pm1}\mathbb E_{\tau\mid a}
                         2\chi R\,1_{\{F(i,s)\ne H(s,z),\ X_\sigma=j\}} .
$$
For the clipped version of $C_R$ also clip $\Lambda_R$ down to $C_R$. Then
$$
              0\le\Lambda_R\le C_R,\qquad
              |B_R|\le C_R-\Lambda_R+o_{L^1}(1).                 \tag{4}
$$
On disagreements the absolute signed sum is precisely the total minus twice the smaller mass. On equal bits the contribution of $(f(i,s)+h(s,z))/2$ is negligible after averaging by the two linear cuts in [label cycles §7.1](label-cycles.md). This linear expression vanishes on disagreements. The clipping changes the estimates by negligible integrated errors. By (3), $\Lambda_R$ is bounded away from zero in probability on $p_a\ge\rho$, with the same order of limits. This assertion concerns the full row and probe measure. It is not a uniform pointwise inequality or a full list of row approximants for $\Lambda_R$.

## 4. A strict version of the paired charge

Assume now $K_+^Y=o(1)$. Fix any one row of the parameter table of [partner probes §4](partner-probes.md) and $p_*>0$. For any sequence of masks with $\liminf p\ge p_*$, the right side of partner probes (6) can be decreased by a constant $\kappa>0$ for all sufficiently large orders, up to $o(1)$. The gain here is qualitative. In particular for the cap in that note, the lower limit in (8) is **strictly larger** than its right side at the listed parameters.

Use its constants and write $d=\alpha-\gamma_0>0$. First replace the cap $\alpha$ in the definition of $m$ and the coefficient $M$ by $\gamma_0$ itself. This leaves $h$ in (3) of that note unchanged, so (2) still holds. In the first line of the price comparison following (6) use (4) for a further part of the charge. At fixed $z$ put
$$
        N(j,z)=(V-M)\frac{\min(v,\alpha)-m}{v-m}
$$
with zero at $v=m$. Thus $0\le N\le V-M\le2$ and $\mathbb E_j N=\min(v,\alpha)-m$. Use $C_R-\Lambda_R$ for $N$, and $G_0+C_D$ for $V-M-N$. These bounds follow from $L\mathbb E_{\tau\mid a} RY\ge B_R$ up to the usual comparison error, where $L=g(a,z)$ and $Y=2\chi g(i,c)$. The part $M$ is paid as in partner probes. Before counting the gain the price is the same. In original row units the two savings available are
$$
  (\alpha-v)_+ C_R,\qquad
              N\,\mathbb E[\Lambda_R(a,z)\mid j,z,L=-s_0] .        \tag{5}
$$
The second quantity is averaged over $j$ and then over probes. The first uses the common approximation to $C_R$. Indeed $m+\mathbb E_j N=\min(v,\alpha)$, and the remaining weight is $(v-\alpha)_+$. The nominal sum of the two saving coefficients at each column is $\alpha-m\ge d$.

Here are the cutoff details. Fix $0<l<d/100$ and $0<\epsilon<dl/100$. By (3)–(4) there is a fixed $\delta>0$ such that a set of rows of original mass at least $p_*/4$ has
$$
              p_a\ge p_*/2,\qquad
              \Pr_z(\Lambda_R(a,z)<\delta)\le\epsilon
$$
for all large orders. Indeed the first condition by itself has mass at least $p_*/3$ eventually by the mean. Use Markov on the exceptional grid mass with threshold $\epsilon$. Choose $\delta$ before any further subdivision into posterior bins. This argument only needs a positive fraction of good rows. Do not infer the same fixed $\delta$ on all but $o(1)$ rows.

On this set prove the row estimate of partner probes (6) with a saving $\delta d/2$ in mean positive excess. Run its violating-bin argument inside the set. For the first saving use the original row $C_R\ge\Lambda_R$, losing at most $\delta\epsilon$ from the exceptional columns, with the net error sent to zero. For the second saving only count $q\ge l$. The omitted coefficient has integral at most $14l+o(1)$ by [hidden centres (7)](hidden-centres.md). In that restricted integral the probability of the exceptional grid under opposite conditioning is at most $\epsilon/l$ by the density bound $1/p_-\le1/l$ and the good-row property before conditioning. This uses the light row law, which is supported on the same good rows and still has an independent fresh probe. The corresponding coefficient loss is at most $2\epsilon/l$. Therefore the two savings together are at least
$$
               \delta(d-\epsilon-14l-2\epsilon/l)-o(1)
                                 \ge \delta d/2-o(1).
$$
The fixed $l$ restricts **only the gain**. In the proof of the underlying upper bound use the usual separate probability cutoff below $l$ and send that cutoff to zero. The $\Lambda_R$ term is used only through the lower bound on the good grid. Thus no net or uniform error bound for $\Lambda_R$ on a selected sparse set is invoked. All other terms, including the $M/p_-$ error charge, are unchanged.

Apply the original bound on the remaining rows, which holds in mean positive excess. The transpose has the same proof with a possibly smaller $\delta$. This proves the claimed gain after averaging. The constants can be chosen by the iterated lower tail on the given sequence, or uniformly by a contrary diagonal choice at fixed $p_*$ and parameters. If equality in the cap ratio held along a subsequence, $p$ would stay bounded below there since the ratio is less than one. The gain then gives a contradiction to (7)–(8) of partner probes. This reasoning does not supply an explicit new decimal digit or a quarter-deletion result.

## 5. Checks and scope

[DATA] [Finite checks](check_probe_rectangles.py), seed 1157524, covered 19 faces in the insertions, 7,840 other-slot restrictions, 1,500 charge identities, 26,808 baseline entries and 24,200 baseline sums. The 110 finite partial boards had 23,796 records after enlarging the domain, including 23,300 reconstruction exceptions and 496 exact opposite pairs. Of those exact pairs 247 had an exceptional sign flip. These examples test the accounting with errors retained. They do not model a limiting half-regime host. The removal and posterior steps remain hand proofs.

[REFERENCE] Rechecked [Tao, *A variant of the hypergraph removal lemma*, Corollary 1.14, p. 6](https://arxiv.org/pdf/math/0503572#page=6) for the input to moving glue. The application there takes four parts, the four three-element faces and the deletion bound separately in each full face denominator. It supplies no numerical constant of useful size for §4 here.
