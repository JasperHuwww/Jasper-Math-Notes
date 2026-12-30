# Extending the residual signs at a shared label

[JOINT CONSEQUENCE, provisional hand proof] The following addresses the restriction in [residual profiles §6](residual-profiles.md). We use the shared **label** skew of p1157 [square synchronization (5)](../square-synchronization.md), [residual masks (3)](../residual-masks.md), [Gram window §2](gram-window.md) and [coloured paths](coloured-paths.md). All densities of labelled records below use full denominators. No cut bound on the shadow restricted to the labels of $S$ will be required.

## 1. Statement

Use the half regime of [Gram window §1](gram-window.md) with $N=o(n^3)$. Let $S\subset Y$ have density $\rho\ge\rho_0>0$. Suppose $1\le r\le n$ satisfies the **row defect condition** of that note. Thus for every fixed $\eta>0$, outside $o(n)$ rows there are $O_\eta(nr)$ pairs of distinct rows with at least $\eta n$ common symbols at which both opposite cells are occupied. We claim
$$
      \boxed{\quad K(S)=o(1)\quad\Longrightarrow\quad
                    B_g(A r)\to1\quad\text{for every }A\to\infty .
                     \quad}                                      \tag{1}
$$
This holds for arbitrary moving $S$, not just those satisfying the extra cut condition of residual profiles (13). The same claim holds with the symbol defect condition in place of the row condition by transposing the host. In particular use $r=1+N/n^2$ in either orientation.

Suppose (1) fails. Choose a separated rank $k$ with $k/r\to\infty$ and a residual $U$ of limiting energy $e_0>0$ as in residual profiles §1. We work first with symbol outputs, to match the row defect assumption. At $b,s\in S$ use
$$
 (a,s,t),(i,b,t),(i,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.          \tag{2}
$$
Write $H_b=\{a:F(a,b)=0\}$ for the row holes at $b$ and $I_{bs}\subset H_b$ for the rows giving (2), with output $c_a(s)$. Given $a,b,s$ the rest of (2) is determined. We shall construct a fixed finite colouring $\chi_b(s)$ of ordered label pairs for which, except for $o(n^5)$ choices of $b,s,j,a,p$,
$$
  a\in I_{bs}\cap I_{bj},\quad \chi_b(s)=\chi_b(j)
           \quad\Longrightarrow\quad g(p,c_a(s))=g(p,c_a(j)).      \tag{3}
$$
This is the transpose of [coloured paths (3)](coloured-paths.md). Full active agreement for (2) is invariant under transposition, and the unsigned reversal statistic is also invariant. Thus (3) and that agreement will contradict coloured paths.

## 2. A signed graph on the holes

The argument of [residual profiles §§1–2](residual-profiles.md) applies with $b,s\in S$. In particular use the **restricted** multiplicity in residual masks (3). Every positive-mass restriction must have $m/r\to\infty$ in occurrence measure, giving full active agreement by the trimmed fresh flip. The counts at either kind of hole are $\rho n/4+o_{L^1}(n)$ by [square synchronization §2](../square-synchronization.md). Use uniform eligible holes with at least $\rho n/8$ choices and two independent draws there. Write $u_c=U(\cdot,c)$. From residual profiles (4)–(6) we have the following facts.

* The column energies are $e_0+o_{L^1}(1)$, with half on each side of the matching. For any fixed $\eta>0$, when $\langle u_c,u_{c'}\rangle\ge\eta$ the two full sign columns agree up to vanishing mean squared error in the original resampling denominator.
* The two residual columns agree in mean square on $A_b=X\setminus H_b$. On $H_b$ they agree up to a sign in mean square. Thus as in residual profiles §3 choose a reference column $w_a$ per hole and signs $\epsilon_a(s)$ on the valid entries such that
$$
          \mathbb E_{p\in X}1_{H_b}(p)
                   |u_{c_a(s)}(p)-\epsilon_a(s)w_a(p)|^2
                                    =o_{L^1(b,a,s)}(1) .          \tag{4}
$$
Clipping $w_a$ to $[-1,1]$ on the holes and zeroing elsewhere gives $v_a$, with $\mathbb E_p|v_a(p)|\ge\delta$ on all but $o(n^2)$ holes for a fixed $\delta>0$. Suppress dependence on $b$.

Here (4) is indexed by the internal label instead of the internal symbol. This is just an injective reindexing at a hole. For $a,p\in I_{bs}$,
$$
            \epsilon_a(s)v_a(p)\simeq-\epsilon_p(s)v_p(a)         \tag{5}
$$
in absolute mean. Indeed the shared-label skew holds for $g$ and for its separated leading projection by [square synchronization (5)](../square-synchronization.md), hence for $U$ by subtraction. Alternatively apply the three projected flips to $a,p$ at $s$ and their images at $b$. Each use of (4) is tested at the independent other row before restriction. Clipping is odd and $1$-Lipschitz.

Form an undirected signed graph $W_b$ on $H_b$ by joining $a\ne p$ when $\max(|v_a(p)|,|v_p(a)|)\ge\delta/2$, with edge sign
$$
                  \sigma_{ap}=-\operatorname{sgn}(v_a(p)v_p(a))
$$
and either sign when the product is zero. Its degree at all but $o(n^2)$ holes is at least $\delta_1 n$ for fixed $\delta_1>0$, say $\delta/3$. In the graph induced on $I_{bs}$ the observed signs satisfy
$$
                         \epsilon_a(s)=\sigma_{ap}\epsilon_p(s)   \tag{6}
$$
with just $o(n^4)$ errors in $b,s,a,p$. Indeed a violation costs at least $\delta/2$ in (5).

## 3. Inserting a shared label at finitely many holes

We need the following consequence of moving glue. Take any fixed number of auxiliary indices $\xi$ in uniform $n$-sets, any mark on $b,\xi,s$ with $b,s\in S$, and any set $D_{b,\xi}$ of bounded-length tuples of holes at $b$. On marked parameters with $|D_{b,\xi}|\ge\gamma n^l$ for some fixed $\gamma>0$ and tuple length $l$, the fraction
$$
          n^{-l}\#\{(p_1,\ldots,p_l)\in D_{b,\xi}:
                              p_1,\ldots,p_l\in I_{bs}\}           \tag{7}
$$
stays away from zero in measure over $b,\xi,s$. Equivalently no positive-mass subfamily can have (7) tending uniformly to zero. The initial tuple set may depend on $b,\xi$ arbitrarily but not additionally on $s$.

Indeed start on any positive-mass restriction of the marked parameters and these tuples. Insert $p_j\in I_{bs}$ one slot at a time. At each step first insert $F(p_j,s)=1$ by cut of $F$ at fixed $b,\xi$ and other holes, since the current restrictions separate in $p_j,s$. Now freeze $\xi$ and those other holes, leaving the independent variables $b,s,p_j$. Use the actual position $(p_j,s)\mapsto P_s p_j$ and test $b$. The mark and the earlier activations are a mask on $b,s$, and the tuple restriction is a mask on $b,p_j$. Thus [moving glue §§1,3](moving-glue.md) gives $H(b,P_s p_j)=1$ on positive mass. These two bits give membership apart from negligible error by [square synchronization (4)](../square-synchronization.md). Its exceptions have bounded normalized lift, since all other coordinates are free in the full denominator. After the fixed number of steps we still have positive mass, proving (7). This is an averaged assertion. No uniformity at one prescribed $b$ is used.

## 4. Extending the signs via paths of lengths two and three

We construct signs $z_s(a)$ on **all** holes at $b$ agreeing with the observed signs on $I_{bs}$ outside $o(n^3)$ errors. They satisfy (6) on the whole graph with $o(n^4)$ errors. This step uses no assertion that the entire set of active holes has a uniform density on every row of the graph.

For $a\in H_b$ let each $p\in I_{bs}$ adjacent to $a$ vote for the sign $\sigma_{ap}\epsilon_p(s)$. Let $z_s(a)$ be their majority with arbitrary ties. By (7) for one vertex, the number of votes divided by $n$ stays away from zero in measure, using the degree bound of §2. At an active $a$, (6) then gives the required agreement by a majority argument.

For $\ell=2,3$, consider walks of length $\ell$ in $W_b$ with endpoints $p,q\in I_{bs}$. Repeated vertices are allowed. The sign of a walk is the product of its edge signs. We claim that all but $o(n^{\ell+3})$ of these marked walks have sign $\epsilon_p(s)\epsilon_q(s)$, **even though the internal vertices need not be active**. Count first for each prescribed sign separately. For fixed $b,p,q$ the internal tuples of walks of that sign give a set $D_{b,p,q}$ as in (7). If its size is below $\gamma n^{\ell-1}$ the total normalized contribution is at most $\gamma$. Otherwise, on parameters where the sign is wrong, each walk with all inner vertices active must contain an error of (6). The total number of these fully active wrong walks is $o(n^{\ell+3})$, since each bad edge leaves at most $n^{\ell-1}$ choices for other vertices. Apply (7) with the mark that the endpoints are active and their product is wrong. The remaining large sets with this mark have negligible parameter mass. Let $\gamma$ decrease. This proves the claim without choosing any particular alternate path.

Two conflicting votes at a hole give a wrong length-two walk with that hole in the middle. If the total numbers of positive and negative votes there are $d_+,d_-$, summation thus gives $\sum_{b,s,a}d_+d_-=o(n^5)$. Hence the total minority vote count is $o(n^4)$ by Cauchy. The number of majority votes divided by $n$ stays away from zero in measure. For any edge $a,a'$ with $\sigma_{aa'}z_s(a)z_s(a')=-1$, taking any majority voter at each endpoint produces a wrong length-three walk. If such edges had positive mass, there would be a positive subfamily where both endpoints have at least $\gamma n$ majority voters for fixed $\gamma>0$, by the lower tails and the bounded single-end loads. This contradicts the length-three conclusion. Thus
$$
              z_s(a)=\sigma_{aa'} z_s(a')\qquad(aa'\in W_b)
                              \quad\text{up to }o(n^4).           \tag{8}
$$

## 5. A bounded palette

At fixed $b$ let $L$ be the matrix of the signed graph, padded with zeros, acting by probability averaging. Extend the sign vectors by zeros off $H_b$. For each $s$ the image $Lz_s$ differs from $z_s(a)\deg(a)/n$ in absolute mean by at most twice the fraction of erroneous ordered edges in (8) in units $n^2$. Outside $o(n^2)$ pairs $b,s$ this fraction tends uniformly to zero, and we may discard $o(n)$ labels $b$ to have just $o(n)$ holes below the degree bound uniformly. On every remaining vector the image has the assigned sign with margin $\delta_1/2$ at all but $o(n)$ holes.

The probability Hilbert–Schmidt norm of $L$ is at most one. For a sufficiently small fixed $\nu>0$ cover the image of its unit ball by a fixed number of balls of radius $\nu$, by truncating to $\lceil4/\nu^2\rceil$ singular directions and taking a $\nu/2$-net as in [residual profiles §4](residual-profiles.md). Assign $\chi_b(s)$ by the ball containing $Lz_s$, breaking ties arbitrarily. Use any colour for discarded pairs. Two retained labels of the same colour then disagree on at most
$$
                          (4\nu^2/\delta_1^2+o(1))n
$$
holes. Choose $\nu$ so this is below $\delta_1 n/2$. Each differing hole of degree at least $\delta_1 n$ has at least $\delta_1 n/2$ neighbours of agreement, and every such edge is erroneous for one of the vectors. Thus the number of differing holes is actually $o(n)$ uniformly on these pairs.

Consequently on almost all $b,s,j,a$ with the conditions in (3) the two original $\epsilon$ signs agree, by the majority agreement in §4. Use (4) and the residual agreement on $A_b$ to obtain equality in mean square of the residual columns on this restricted set of pairs. Their norms squared are $e_0+o_{L^1}(1)$, hence their residual Gram entry is at least $e_0/2$ up to negligible mass. By (5) of residual profiles the two **original** columns agree in mean square. All resampling estimates apply before imposing the colours, with ineligible holes contributing negligible mass. This proves (3). Invoking the transposed [coloured paths §§1–7](coloured-paths.md) gives the promised contradiction and proves (1).

In particular the two graphs with controlled degrees and the disjoint four-edge packings of [residual profiles §7](residual-profiles.md) now follow on an arbitrary dense square with $K(S)\to0$. Use (1) individually in both orientations. No argument here passes to a general positive-density set of label pairs or separates the two centre bits.


## 6. Checks and application

[DATA] [Finite graph checks](check_coloured_paths.py), seed 1157322, tested 1,560 partial sign profiles in 156 signed graphs, with errors and repeated vertices retained. There were 33,192 wrong walks of length two, 303,758 of length three and 108,840 charges using majority endpoints. The tests also included 9,828 margin estimates and the disagreement boundary inequality. Neither the insertion argument nor the spectral limit is certified by these tests.

[Label blocks](label-blocks.md) extracts large sets of labels with common omissions in every dense subset of $S$. The two applications of Gram window in this proof need only its implication (3) for conditional label laws on the chosen subset. Under p1157 [finite options](../finite-options.md) the two orientations can be synchronized on one original tip.

