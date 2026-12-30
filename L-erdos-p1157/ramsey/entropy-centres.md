# An entropy-weighted sign tree with a shifted comparison

[JOINT CONSEQUENCE, provisional hand proof] The inputs are [hidden centres §§2–4](hidden-centres.md), including the use of [diamond transfer (6)](diamond-transfer.md), and the occupied-cycle inequality of [centre split §3](../centre-split.md). The tree combines the stopping argument of [prism errors §4](prism-errors.md) and the probe selection of [adaptive probes](../adaptive-probes.md). A bounded overshoot and a martingale difference estimate allow the node weights to be proportional to conditional entropy without changing the original occurrence law in total variation in the limit. The posterior optimizer and its loss from deleting rewarded messages are unnecessary for this estimate.

## 1. Statement

Use the half regime of [half cap §7](../half-cap.md). In an order $n$ partial Latin square with $(1/2+o(1))n^2$ cells, let $N=o(n^3)$ count four-cell sets spanning at most seven vertices. Use $R=1+N/n^2$ and $v_*=n/R\to\infty$. Write $F,G,H$ for the projections on $XY,XZ,YZ$, and $f,g,h$ for their signs. At a label $b\in Y$ the matching is $P_b:A_b\to B_b$ with inverse $T_b$. Use the uniform law of full-list triangles
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
             F(a,b)=G(a,c)=H(b,c)=0 .
$$
Write $m=m(a,b,c)$ for the full multiplicity of the outer triple. Use
$$
 Q_\tau=\frac2n\sum_{p\in A_b}g(a,P_b p)g(p,c),\quad
 \bar Q_n=\mathbb E_\tau Q_\tau,\quad
 \theta_n=\mathbb E_\tau 1_{\{\tau\notin\mathcal E_n\}}\log m\,/\,\log v_* ,
$$
where $\Pr(\mathcal E_n)=o(1)$ is arbitrary. All logarithms are natural. Suppose $K_\sigma=o(1)$ at one fixed sign in [centre split §1](../centre-split.md), with output $Y$. Along any subsequence with convergent $\bar Q_n,\theta_n$ and finite limits,
$$
             \boxed{\quad\bar Q\le .304+2\sqrt{4.1\theta}.\quad}      \tag{1}
$$
In particular at $K_+=o(1)$, for every fixed $C>0$ and $0\le\beta<\beta_*$,
$$
 \boxed{\quad
   \liminf_n\Pr_\tau(m>Cv_*^\beta)>0,\qquad
   \beta_*=\frac{(1/3-.304)^2}{4\cdot4.1}>\frac1{20000} .\quad}       \tag{2}
$$
The occupied-cycle lower bound gives $\bar Q_n\ge1/3-o(1)$ by the count $(1/8+o(1))n^3$ of full-list triangles. A contrary subsequence allows omitting the displayed upper tail in $\theta_n$, giving (1) with $\theta\le\beta$. Taking a slightly larger exponent in (2) also gives $M/v_*^\beta\to\infty$ for $M=n^{-3}\sum_{a,b,c}m^2$ and each $\beta<\beta_*$. Thus $M=O(v_*^{1/20000})$ suffices for $\liminf K_+>0$. No analogous lower bound on $\bar Q$ is used or claimed at missing centres. The conclusion concerns reversals and multiplicity, not a strict half-density gap.

**Sign convention and discarded attempt.** With $L,Y,B$ as in §3 below the comparison in conditional mean is $L\,\mathbb E[Y\mid a,z]\ge B(a,z)$ up to negligible error. An exploratory estimate used $L(\mathbb E[Y\mid a,z]-B)$ as the surplus. That replacement would be invalid on $L=-1$. In particular the unshifted centred test against $Y$ needs the term $\mathbb E\nu L B$ in its lower bound, and a covariance calculation for $\mathbb E\nu B$ does not supply it. The tentative exponent $2\cdot10^{-6}$ from that calculation was withdrawn. The proof here uses the actual sign on each branch and only the absolute bound for $B$.

## 2. A deterministic tree with entropy weights

The following argument is finite before taking the limit. Let $A$ be a random row, $C$ terminal data, and $i$ a public index. Suppose $\max_a\Pr(A=a\mid i)\le C_0/n$ uniformly for a fixed $C_0$. There is a finite family of binary questions about $A$ at each $i$. Fix $0<\lambda<1/4$, $0<\alpha<1$, and put $T=\alpha\log v_*$. For an internal node $u$ (including $i$), define
$$
     \rho_u=\max_J\frac{I(J;C\mid u)}{\mathcal H(\Pr(J=1\mid u))},
       \qquad \mathcal H(p)=-p\log p-(1-p)\log(1-p),
$$
using only available questions with both answers of probability at least $\lambda$, and taking zero for an empty maximum. Conditional quantities at a node use the law given that specific node.

Starting at each public root, stop when the probability of the transcript so far **conditional on the public index** is at most $\exp(-T)$. At each live node use a maximizing question. In the empty case use any deterministic binary split of $A$ with both masses at least $1/4$. Such a split exists at all live nodes for large $n$, since conditional row atoms are at most
$$
                       C_0\exp(T)/n=o(1/R).
$$
Indeed membership of a row in a node is deterministic given $i$. One can accumulate atoms until the first time their sum reaches $1/4$. Every question increases the negative log transcript probability by an amount between $-\log(1-\lambda)$ and $-\log\lambda$. In particular all paths stop after $O_\lambda(T+1)$ questions. Denote the entropy of the question used at a node by $h_u$, and put $D=\mathbb E\sum_{u\ {\rm visited}} h_u$, summing only live nodes.

Sample a live node with weight $\Pr(u)h_u/D$, then sample the original data conditional on that node. Write $\mathbb E_*$ for this law. We have
$$
       T\le D\le T-\log\lambda,\qquad
       \mathbb E_*\rho_u\le I(A;C\mid i)/D .                      \tag{3}
$$
Indeed $D$ is the transcript entropy conditional on the public index by the chain rule, and the negative log probability at every leaf is between the stated bounds. The information given to the terminal data at each used question is at least $\rho_u h_u$, including the fallback case. Sum by the chain rule and use that the transcript is determined by $A,i$.

The original data marginal in this sampling has density
$$
              \frac{\sum_{u\ {\rm visited}}h_u}{D}
$$
relative to the initial law. This density is bounded by a fixed constant depending on $\lambda$ and tends to one in $L^1$ as $T\to\infty$. In fact if $s_j$ denotes the increment in negative log probability at step $j$, the differences $s_j-h_{u_j}$, padded by zeros after stopping, have conditional mean zero given the earlier transcript and $i$. Their absolute values are at most $-\log\lambda$. The expected squared sum is $O_\lambda(T+1)$ by orthogonality. Since the total $s_j$ lies in $[T,T-\log\lambda]$, the assertion follows by Cauchy. This check is needed when a lower bound is available only in the full occurrence law. Weighting by a realized branch increment in place of its conditional entropy would change the conditional row law at the node.

## 3. Application with a hidden terminal label

Use the clipped absolute bias averages $D_a,D'_z\in[0,1]$ of [hidden centres §2](hidden-centres.md). Partition rows in fixed bins of $D_a$ of width at most $\epsilon>0$. Delete $\mathcal E_n$, rows with fewer than $n^2/16$ surviving occurrences and bins of vanishing mass, after extracting limits for the finitely many bins. This costs $o(1)$ by the full row count of hidden centres §2. Use the retained uniform occurrence law. Only the bin $i$ is public, $A=a$, $C=(b,c)$, and the questions are $g(a,z)$ for all $z$. The input atom condition holds by the positive limiting bin masses and the row key. By [hidden centres (9)](hidden-centres.md),
$$
          I(A;C\mid i)\le (1+o(1))\theta_n\log v_*+O(1).
$$
Consequently $\mathbb E_*\rho_u\le\theta/\alpha+o(1)$. The sampled occurrence marginal is asymptotically uniform in total variation on the full triangle law. At fixed retained row and node the conditional occurrence law remains the original retained one, since the path reads only that row.

At a fresh independent uniform symbol $z$ put $\chi=H(b,z)$, $p_0=T_b z$ on activation,
$$
        L=g(a,z),\qquad Y=2\chi g(p_0,c),\qquad
        \nu=\mathbb E_*[L\mid u,z],\qquad q=(1-|\nu|)/2.
$$
Here $Y$ as a random variable is zero off activation. Then
$$
                  \mathbb E_*LY=\bar Q_n+o(1),\qquad
                  \mathbb E_*Y=o(1).                              \tag{4}
$$
The first follows by summing on the matching. For the second, $\int Y=2n^{-1}\sum_{p_0\in A_b}g(p_0,c)$ has vanishing absolute mean by the cut of $g$ and the $(b,c)$ load of at most $n$ triangles per pair. This cancellation permits a fixed shift of $L$.

Use $X_\tau(p_0)=f(p_0,s)$ if $g(p_0,t)=\sigma$ and $h(s,z)$ otherwise. With $B=2\mathbb E_{\tau\mid a}\chi X_\tau(p_0)$ the two centre tests give $L\,\mathbb E[Y\mid a,z]\ge B$ up to vanishing integrated positive-part error. The two cut replacements and deletion estimate of [hidden centres (3), §5](hidden-centres.md) therefore give
$$
       L\,\mathbb E_*[Y\mid a,u,z]\ge -(D_i^++D'_z)/2-\mathrm{err}(a,z),
                   \qquad \mathbb E_*\mathrm{err}=o(1),            \tag{5}
$$
where $D_i^+$ is the upper bin endpoint and the error is nonnegative. All estimates at a node are integrated with (3), including those using the conditional atom bound and the averaged $O(1/n)$ row cap. Thus [hidden centres (5)–(7)](hidden-centres.md) apply with these nodes as data.

## 4. A shift and two conditional responses

Take $\xi=7/25$ and let $s_0=+1$ when $\nu\ge\xi$ and $-1$ otherwise. Set $p=\Pr_*(L=-s_0\mid u,z)$. On $q\ge\lambda$ write $y_j$ for the conditional mean of $Y$ given $u,z,L=j$. Then
$$
 \mathbb E_*[(L-\xi)Y\mid u,z]
   =(\nu-\xi)y_{-s_0}
       +s_0(1-s_0\xi)(1-p)(y_{s_0}-y_{-s_0}).                    \tag{6}
$$
This is obtained by subtracting the mean on the $-s_0$ branch. That branch need not be the minority when $0<\nu<\xi$. By (5), $(-s_0)y_{-s_0}\ge -(D_i^++D'_z)/2$ up to an error of negligible absolute mean on these probes, since conditioning on that branch costs at most $1/\lambda$. Thus the first term is at most $|\nu-\xi|(D_i^++D'_z)/2$ in mean positive excess.

For the other term, put $I_z=I(L;C\mid u)$ for the question indexed by this fixed $z$. On $q\ge\lambda$,
$$
          \tfrac14 p(1-p)(y_+-y_-)^2\le I_z+o_{L^1(u,z)}(1),
                        \qquad I_z\le\rho_u\mathcal H(p).          \tag{7}
$$
Here $y_\pm$ refer to the actual signs. The first estimate is in mean positive excess. To verify it, let $d_j$ be the activation probability and $x_j$ the conditional active mean of $Y/2$ at sign $j$. Denote the corresponding quantities without the sign condition by $d,x$. Use zero at null conditioning events. Since $\Pr(b\mid a)\le16/n$ by the row trim and the key $(a,b,s)$, the cut of $H$ gives
$$
              \sup_a\mathbb E_z|\Pr(\chi=1\mid a,z)-1/2|=o(1)
$$
over retained rows. Consequently $d,d_j$ differ from $1/2$ by $o(1)$ in mean absolute error on the cutoff probes, by first averaging the absolute row error and paying at most $1/\lambda$ for the sign. By data processing to $Y$, then the chain rule on activation and the active sign, binary Pinsker gives
$$
      I_z\ge\tfrac12\sum_j\Pr_*(L=j\mid u,z)d_j(x_j-x)^2 .
$$
Replace $d_j$ by $1/2$, $x_j$ by $y_j=2d_jx_j$ and $x$ by $2dx$ in absolute mean. The resulting conditional variance divided by four is (7). The estimate is needed only for a fresh uniform $z$. It is not assumed at an adaptively chosen maximizing question.

Put
$$
     A_\xi^2=(1-s_0\xi)^2\,\frac{1-p}{p}\mathcal H(p)
$$
on cutoff probes and zero elsewhere. By (7), the absolute value of the second term of (6) in expectation on the cutoff probes is at most
$$
                       2\sqrt{\mathbb E_*\rho_u\,\mathbb E_* A_\xi^2}+o(1)    \tag{8}
$$
by Cauchy. The square root of the positive-part error in (7) costs $o(1)$ since $p,1-p\ge\lambda$ with $\lambda$ fixed. The omitted probes cost at most $2(1+\xi)(7\lambda+o(1))$ by hidden centres (7).

## 5. The weighted shifted mean

Write $f_j(t)=t(j-t)/(j+t)$ for $j=2,4$. For each event of nodes and probes of mass $r$ the integral of $\nu$ there is at most $f_2(r)+o(1)$ and that of $-\nu$ is at most $f_4(r)+o(1)$. Indeed apply [hidden centres (6)](hidden-centres.md) and Cauchy directly to the **signed** integral $l$ on the event. In the first case $(r+l)^2\le 2(r-l^2/r)+o(1)$ gives $l\le f_2(r)+o(1)$, by dividing out $r+l$ away from zero. The cases $r\to0$ or $r+l\to0$ follow by boundedness or $l\le o(1)$. The second case uses $4$ instead. This argument avoids assuming $f_2$ is increasing on the full interval.

We have $\mathbb E_*\nu=o(1)$ by degrees, also after conditioning on any one bin of positive limiting mass. Since $f'_2(1/2)=\xi$, writing $r=\Pr_*(\nu\ge\xi)$ gives
$$
   \mathbb E_*|\nu-\xi|\le 2f_2(r)+\xi(1-2r)+o(1)
                        \le 2f_2(1/2)+o(1)=.6+o(1)
$$
by concavity. Apply this bound in the public bins and use [diamond transfer (7)](diamond-transfer.md) and the near-uniform row law. It follows that
$$
                \mathbb E_*|\nu-\xi|D_i^+\le .3+.6\epsilon+o(1).   \tag{9}
$$

For the symbol side put $w_z=\mathbb E_{*u}|\nu(u,z)-\xi|$. For any set of symbols of density $t$ the integral of $\nu$ on it over nodes and symbols is $o(1)$ uniformly, by the cut of $g$ against the averaged row law of bounded density. Let $d$ be the mass within this set with $\nu\ge\xi$. Therefore the integral of $w$ on the set, with denominator $n$, is at most
$$
               \xi(t-2d)+2\min\{f_2(d),f_4(t-d)\}+o(1).            \tag{10}
$$
Use the two tangents at $x=.226$, $y=.199$ respectively. Put
$$
 a_2=f'_2(x),\quad a_4=f'_4(y),\quad
 \ell=\frac{a_4+\xi}{a_2+a_4},\quad
 k=\xi+2(1-\ell)a_4,\quad
 b_0=2\ell(f_2(x)-xa_2)+2(1-\ell)(f_4(y)-ya_4).
$$
Here $0<\ell<1$. Bound the minimum by the convex combination of the two tangents with weights $\ell,1-\ell$. The coefficient of $d$ in (10) cancels. In particular $\mathbb E_z(w_z-k)_+\le b_0+o(1)$ by taking the set $w_z>k$.

Apply the simultaneous cut argument of [hidden centres §4](hidden-centres.md). Explicitly, on a typical independent tuple of $h$ symbols, the clipped absolute biases at ordered distinct indices are bounded by the separation probabilities of a common random cut up to $o(1)$ at fixed $h$. Weight each ordered pair by the first vertex weight $w_z$, bounded by $1+\xi$. For a realized cut of smaller fraction $t$ this gives at most $t\overline w+(1-2t)(kt+\overline{(w-k)_+})$ with ordered denominator $h^2$, using the tuple means indicated by bars. Their expected absolute deviations from population means are $O(h^{-1/2})$. Take limits first in $n$ and then in $h$ to obtain
$$
       \limsup_n\mathbb E_z w_zD'_z
          \le b_0+\frac{(.6+k-2b_0)^2}{8k}<.308 .                 \tag{11}
$$
Thus the nonnegative majorant of the first term of (6), averaged without the cutoff, is at most $.304+.3\epsilon+o(1)$.

## 6. The information cost of a probe

Let $d=\Pr_*(s_0=+1)$, $t=1-d$. We claim $\mathbb E_* A_\xi^2\le4.1+o(1)$. For $0<p<1$,
$$
     \frac{1-p}{p}\mathcal H(p)
       \le (1-p)\{\log(1/p)+1\}
       \le \log(1/p)+1-p .
$$
The first bound uses $-\log(1-p)\le p/(1-p)$. Use the final bound on both parts, dropping the subtraction of $p$ on $s_0=+1$. On $s_0=-1$ we have $p=(1+\nu)/2$, hence
$$
            \mathbb E_*1_{\{s_0=-1\}}p\ge(t-d)/2-o(1)
$$
by the zero mean of $\nu$ and the upper bound one on the other part.

For the logarithm on $s_0=+1$, every subset there of mass $r\le d$ has integral of $p=(1-\nu)/2$ at least $r^2/(2+r)-o(1)\ge r^2/3-o(1)$ by §5. On $s_0=-1$ the corresponding bound is $r^2/5-o(1)$ using $f_4$. On a part of mass $m_0$ with bound $r^2/j$ this implies
$$
      \mathbb E_*1_{\rm part}1_{\{q\ge\lambda\}}\log(1/p)
                \le m_0(1+\log(j/(2m_0)))+o(1).
$$
Indeed the integral of $(s-p)_+$ on the part is at most $\max_{0\le r\le m_0}(sr-r^2/j)+o(1)=\int_0^{m_0}(s-2x/j)_+\,dx+o(1)$. Compare the decreasing convex logarithm continued by its tangent below $\lambda$ as in hidden centres §3, now up to $p=1$. The continuation is nonnegative. Integrating the uncontinued logarithm on $2x/j$ gives the bound including the limit zero at $m_0=0$.

With $a=(1-\xi)^2$ and $b=(1+\xi)^2$ we may bound the constant and $-p$ terms on the full parts because $1-p\ge0$. This gives
$$
       \mathbb E_* A_\xi^2
       \le a d(2+\log(3/(2d)))+
                 b\{t(2+\log(5/(2t)))-(t-d)/2\}+o(1).
$$
Take the tangents of the two concave logarithmic expressions including their linear terms at $d=1/7,t=6/7$. Using $\log(21/2)<2.36$ and $\log(35/12)<1.08$, the result is at most
$$
       \frac{a+6b}{7}+\max\{3.36a+b/2,\ 2.08b-b/2\}+o(1)
                               =4.067072+o(1)<4.1+o(1).            \tag{12}
$$

Combine (3), (4), (6), (8), (9), (11) and (12), then send $\epsilon,\lambda$ down to zero and $\alpha$ up to one after the limit in $n$. This proves (1). All threshold dependencies are fixed before the large-order estimate. The exact value of $\beta_*$ in (2) is $121/2306250$.

## 7. A uniform consequence for deletions and growing edge counts

[CONSEQUENCE, provisional] Suppose $K_+=o(1)$ as in (2). Let $0<\beta<\beta_*$ and $V=v_*^\beta$. There is a fixed $\delta>0$ such that after deleting at most $\delta n^3$ **occurrences** from the full list, the remaining list $\mathcal L$ has
$$
      M_{\mathcal L}=n^{-3}\sum_\omega m_{\mathcal L}(\omega)^2,
      \qquad \inf_{\mathcal L} M_{\mathcal L}/V\longrightarrow\infty .
                                                                    \tag{13}
$$
This is its own multiplicity. Indeed fix $\beta<\gamma<\beta_*$ and $W=v_*^\gamma$. At least $4\delta n^3$ original occurrences have $m>W$ for all large $n$, by (2) and the original list size. At any such root where $m_{\mathcal L}\le W/2$, the survivors are no more numerous than the deletions. So at least $2\delta n^3$ occurrences survive at roots of retained multiplicity $>W/2$. This gives $M_{\mathcal L}\ge\delta W$ uniformly. The constants can be taken along the sequence under consideration.

Let $T_e(\mathcal L)$ count distinct unordered sets of $e$ edges on **exactly** $e+3$ vertices obtainable as unions of triangles from this list. Uniformly over $e=6$ or $9\le e\le V$, writing $h=\lfloor e/3\rfloor$, we get
$$
       \boxed{\quad\inf_{\mathcal L,e}
          \frac{(h-1)!\,T_e(\mathcal L)}{n^3 V^{h-1}}
                   \ \longrightarrow\ \infty .\quad}              \tag{14}
$$
In particular this gives $\omega(n^3 V)$ distinct six-edge prisms. The direct identity for six is $2T_6^{\rm prism}=\sum_\omega m_{\mathcal L}(m_{\mathcal L}-1)$ by [Wu–Peng map §4](wp-map.md). The proof of (14) needs only one additional gluing, and uses an unordered choice for all further triangles to control the dependence on $e$.

Put $M_0=M_{\mathcal L}$. By [mixed incidence §§2–3](mixed-incidence.md) we have at least $3n^3M_0/32$ surviving records consisting of pairs of triangles at one root of multiplicity $\ge M_0/2$. Each slot of each such record has at least $M_0/64$ surviving choices. Use a first record and put $s=e-3h$, $j=1_{\{s>0\}}$.

* For $s=0$ use just this record as the initial configuration.
* For $s=1$ attach a second record through the two central edges. For $s=2$ attach it through an internal label and the central edge of the **other** triangle. Fix one such slot by a deterministic ordering. Insist on new outer row and symbol and fresh off-slot indices. As in mixed incidence §3 this forbids $O(1)$ choices and leaves at least $M_0/128$. It adds $3+s$ edges and $3+s$ vertices.

Now take $k=h-2-j$ additional triangles at the first root, avoiding every internal index already present. At least $\lfloor M_0/3\rfloor$ of the original retained incidences are eligible, since at a fixed root either type of index determines its incidence and only a bounded number have been used. Different choices there are automatically disjoint in their internal vertices. Take an unordered $k$-subset. Each triangle adds three edges and three vertices.

A final set has at most $e^{12}$ descriptions with these conventions. Identify the first and possible second records by assigning edges to their ordered triangle positions, allowing repeated positions for shared central edges. This recovers the first root and both records. Remove their union. Every remaining edge containing the first outer row $a$ specifies one additional triangle uniquely at that root by its internal label. Thus there is no further ordering factor. In particular for $M_0$ sufficiently large and $k\le M_0/24$,
$$
  T_e(\mathcal L)\ \ge\
  \frac{3 n^3 M_0}{32 e^{12}}
       (M_0/128)^j \binom{\lfloor M_0/3\rfloor}{k}
  \ \ge\ \frac{3 n^3 M_0}{32 e^{12}}
       (M_0/128)^j \frac{(M_0/4)^k}{k!}.
$$
By (13) this range includes all indicated $e$. Since $1+j+k=h-1$ and $e\le 3h+2$, the ratio in (14) is at least a constant times $(M_0/(128V))^{h-1}/(3h+2)^{12}$. Its infimum tends to infinity, for example by bounding $(3h+2)^{12}$ by $8^{12(h-1)}$ for $h\ge2$.

Deleting $d$ host edges discards at most $3nd$ occurrences. For each of three positions, fixing the edge leaves at most $n$ choices, by choosing the other label for the first two positions or the shared symbol for the third. The holes in every surviving triangle remain holes. Thus (14) holds even after deleting $\delta n^2/3$ host edges, using the original scale $V$. Greedy deletion gives at least $\lfloor\delta n^2/(3e)\rfloor$ pairwise edge-disjoint examples of each such size. More generally, any prescribed sequence of admissible sizes of total at most $\delta n^2/3$ can be realized with all the edge sets mutually disjoint. No assertion about disjoint vertices is intended.

The two omitted sizes $7,8$ require other completions. A partial copy at a single root adds more vertices than edges. In particular the list bound in (13) need not reach the scale required by [cut extensions](cut-extensions.md). The gluings themselves admit no four-edge contradiction by mixed incidence §4.


## 8. Scope of the checks

[DATA] [Finite checks](check_entropy_centres.py) use seeds 1157409 and 1157410 for the response and tree tests. The rational certificate gives the upper bound
$$
     \frac{20677950111955780558730419443}{67156265661932536837562266250}
$$
in (11), the bound $63548/15625$ in (12), and the exponent $121/2306250$. The grid gave 5,151 tangent comparisons. The 3,528 response tests included 432 branches on the more frequent side, 72 ties, 3,456 changes in activation and 496 null cases. The 96 trees had 1,031 live nodes with 383 fallbacks, 1,127 leaves and 2,062 branches. The entropy and information sums, the second moment calculation and the density error bound passed. All trees exhibited nonconstant path reweighting at finite size.

For §7 there were 511 choices of unordered extra subsets for each residue, on explicit partial Latin boards with prescribed slots. The test verifies the holes, counts, and recovery after identifying the initial records. The separate integer test gave 19,824 checks of the loss charged to deletions. The checks for [hidden centres](check_hidden_centres.py) and [signed erasures](check_signed_erasures.py) passed again. These calculations are finite checks of parts of the arguments. The limiting statements and applicability of the inputs are hand proofs pending independent review.

