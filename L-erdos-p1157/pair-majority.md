# Majority recovery and a strict rectangle bound for unsigned reversals

[PROOF, provisional hand proof] The standing assumptions are the partial Latin half regime, $N=O(n^2)$ and the notation of [comparison components](comparison-components.md). This application of the two transports uses **no** covering assumption on the host or on the graph of bad pairs.

## 1. Statement

Let $D$ be a symmetric indicator on the labels, with $\mathbb E D K_3=o(1)$. Write $d=1/\sqrt 2$. For every fixed $\beta>0$ and $|I|,|J|\ge\beta n$ we obtain
$$
      \limsup_n \frac{|D\cap(I\times J)|}{|I||J|}<d .                 \tag{1}
$$
The strict gap is uniform at fixed $\beta$ and fixed upper bound on $N/n^2$, by diagonalization. In particular with any $\lambda_n\to0$, taking the graph where $K_3(i,j)\le\lambda_n$ and using [universal switching (11)](universal-switching.md) gives
$$
      \limsup_n \Pr[K_3(i,j)\le\lambda_n]<\frac1{2\sqrt 2}.           \tag{2}
$$
Indeed after $o(n^2)$ deletions the graph lies across a cut. If both sides have density at least $1/5$, apply (1) on the cut. Otherwise the ordered density is at most $8/25+o(1)$. The diagonal can always be deleted. In particular the good pairs have lower limiting fraction strictly greater than $1-1/(2\sqrt 2)$ even at some fixed positive threshold, by a slow diagonal. This leaves an individual-pair lower tail open.

All measures below have full denominators unless explicitly conditioned. All functions and index sets may vary with the order.

## 2. Two elementary recovery facts

For a fixed label set $L$ put
$$
 (M_L b)(x)=n^{-1}\sum_{k\in L\cap N_F(x)} b(P_k x).
$$
Here $N_F(x)$ denotes real labels at $x$. This operator on the probability spaces has Hilbert–Schmidt norm at most one by Latin uniqueness. Its row degrees are $|L|/(2n)+o_{L^1}(1)$ by the cut of $F$, uniformly in $L$, and likewise for column degrees by $H$.

**Majority.** Fix $\alpha>0$. Consider all pairs $a(x),b(z)$ in $[-1,1]$ for which there is some $L'\subset L$ with
$$
 |L'|\ge |L|/2+\alpha n,\qquad
 n^{-2}\sum_{(x,k,z)\in E,\ k\in L'} |a(x)-b(z)|\le e.             \tag{3}
$$
For each $\epsilon>0$ all these $a$ are within $C_\alpha e+\epsilon+o(1)$ in $L^1$ of a list depending only on $L$, the host and the two tolerances, of bounded size. To prove this let $m(x)$ be a median of $b(P_k x)$ on real $k\in L$ at $x$, zero on empty rows. On all but $o(n)$ rows the real $L'$ degree exceeds half the real $L$ degree by at least $\alpha n/4$, by the uniform cut estimate separately for each proposed $L'$. At least $\alpha n/4$ of the observations in $L'$ are on the far side of the median from $a(x)$, including ties. Thus $\|a-m\|_1\le 4e/\alpha+o(1)$.

For an actual finite net, round $b$ to a fixed mesh of spacing at most $\epsilon/2$. For each mesh threshold $s$ approximate $M_L 1_{\{b\le s\}}$ in $L^1$ to a small fixed accuracy by a finite list. Such lists of uniformly bounded size exist by truncating the singular expansion at a sufficiently large fixed rank and then netting its unit ball. At each row take the first threshold with approximated count at least half the real degree, defaulting to the largest mesh point. Outside a set of arbitrarily small measure all count errors are at most $\alpha/16$ by Markov and the finite union bound. There are then at least $\alpha n/8$ observations in $L'$ at or beyond this estimate in the required direction, up to the rounding error. Hence (3) gives the claimed finite lists, for example with $C_\alpha=8/\alpha$. We do not require stability of an arbitrary median under perturbations.

**Dropping a conditioning index.** On a subprobability space let random variables $a,b,c$ range over three $n$-sets with joint mass at most $C/n^3$ per triple. A random function $r$ in a metric space may depend on further randomness. Suppose it is within $\epsilon$ of a list of at most $q$ points depending on $(a,b)$ and also within $\epsilon$ of such a list depending on $(a,c)$, except on mass $\zeta$ in total. For any $\xi>0$, except on mass $\zeta+\xi$ it is within $3\epsilon$ of a bounded list depending on $a$ alone.

Indeed for each $a$ take the distribution on the second list obtained with uniform $c$ and uniform slot, padding lists to $q$. A point of the first list whose closed $2\epsilon$ ball has mass below $\xi/(2Cq^2)$ can match any second slot within $2\epsilon$ on at most the fraction $\xi/(2Cq)$ of the $c$'s. Sum over the first slots and then use the triple load. For the other first points sample a bounded number of points from the second distribution for each $a$ so that the probability of missing any given heavy ball is below $\xi/(2Cq)$. Sum over first slots and average to fix the samples. We will also use this fact with $a$ absent and the pair load $C/n^2$.

## 3. A consequence of the forced diagonal

We work on any positive sublist of records (4) of comparison components, requiring $i,l\in I$, $j\in J$. We may take the graph used to construct the transports to have positive minimum nonzero degree by pruning as specified below. In each fibre $t,u$ write
$$
      S_i=J\cap D_i\cap D_l,\quad R_i=\{j:(i,j)\text{ is a record}\},
      \qquad l=M_u T_i t.
$$
Write $o$ for an additional reference row in this fibre and $m=M_uT_o t$ for its partner. Letters $i,o$ here index the record table, not the original row part $X$. Set $H_0=S_o$ and $K=S_i\cap H_0$. For fixed $\delta>0$ consider only
$$
                         |R_i\cap R_o|\ge\delta n.                 \tag{4}
$$
In particular at least $\delta n$ of the $k\in K$ have $t,u\in B_k$ and give common records.

For these quadruples $(t,u,i,o)$ use the two distance thresholds of comparison components §4 with $\eta=\delta^3/10^6$, denoting their indicators by $U_i(x),V_i(z)$. In constructing them use **all** of $K$ in the edge sum, retaining $t,u\in B_k$ only in the seed sum. This is valid because (10)–(11) there require only the four graph edges to $k$. Thus
$$
 n^{-2}\sum_{(x,k,z)\in E,\ k\in K}|U_i(x)-V_i(z)|=o(1)            \tag{5}
$$
in quadruple mean. Off a set of vanishing mass the $U_i$ contain $T_k t$ at all but $o(n)$ of the common records.

At any fixed list size, and with centres allowed to depend on $(t,u,o)$, the mass in (4) with $U_i$ within $\gamma=\delta^3/10^6$ in $L^1$ of the list is $o(1)$. Indeed a positive mass gives the fixed strip of comparison components §§5–6, using the common records in (4) to guarantee its size. Centres can be taken to be indicators, or reduce $\gamma$ by a factor two and round. The only required input there is a positive fraction near one centre in a typical fibre. We call this the **separation** in (4).

Consequently for any $L\subseteq H_0$ depending on the fibre $(t,u,o)$,
$$
            (|S_i\cap L|-|L|/2)_+=o(n)                            \tag{6}
$$
in mean over (4). A positive excess on positive mass would give a fixed $\alpha$ in (3) with $L'=S_i\cap L$, contradicting separation by (5). In particular one may choose the worst $L$ in each fibre for a sum of the positive parts. The conclusion does not assert that a different $L$ can be chosen for each $i$.

## 4. The non-strict bound and its equality case

Suppose first that the density on $I\times J$ exceeds $d$ by a fixed amount. Delete from the graph all vertices of degree below $\xi n$ iteratively, at a loss at most $2\xi n^2$ ordered pairs. For small fixed $\xi$ a fixed excess remains. Restrict $I$ to a positive fraction having $|D_i\cap J|/|J|\ge d+c$ at every $i$, for some fixed $c>0$.

There are $\Omega(n^3)$ triangles $(a,i,t),(x,j,t),(x,i,v)$ with $i\in I$, $j\in J$, $ij\in D$ and the three outer pairs missing. For the orientation, first take $x,j,i$ with $F(x,j)F(x,i)=1$ on this graph. The coactive count is positive by cut (at fixed $j$, sum over $x\in A_j$ and $i\in D_j\cap I$). Impose $H(i,P_j x)=1$ by [moving glue §§1,3](ramsey/moving-glue.md), using $(x,j)\mapsto P_j x$ with test $i$ and the two masks on $(x,i),(j,i)$. The three flips give the missing pairs up to negligible error. The **own** list second moment is $\Omega(n^4)$ by [pair Gram (3)](ramsey/pair-gram.md), since a subsequence of vanishing normalized moment contradicts $\mathbb E D K_3=o(1)$.

At each tip take two independent representations from the list with inner labels $i,l$. The mean of $|S_i|/|J|$ is at least $(d+c)^2$ by Jensen over $k\in J$. In this formula $t,u$ are the respective inner symbols, so indeed $l=M_u T_i t$. The same lower bound up to $o(1)$ holds in the total squared-list law after requiring $F(p,i)=1$, $p$ the internal row of the second representation. To see this, at a tip the two lists of $i,p$ are injective. For each fixed $k$ the weight $D(i,k)D(l,k)$ separates, so the cut of $F$ replaces this activation by half with uniform error $o(n^2)$ per tip, also for the unweighted count. First use tips with at least $\zeta n$ representations, of which there are $O_\zeta(n^2)$, then send $\zeta$ down since the omitted square mass is $O(\zeta n^4)$. Drop the flip exceptions in (4) of comparison components. We obtain a positive sublist of records with
$$
                        |S_i|/|J|\ge 1/2+c'                       \tag{7}
$$
for a fixed $c'>0$.

Write $b_i=|S_i|/|J|$. At each $t,u,j$ let $I_j$ be the rows having that record, and put $\bar b$ equal to the average of $b_i$ on $I_j$ when nonempty. For independent uniform $i,o\in I_j$,
$$
  \mathbb E_{i,o}\left(\frac{|S_i\cap S_o|}{|J|}-\frac{b_o}2\right)
           \ \ge\ \bar b^2-\bar b/2 .                            \tag{8}
$$
This is again Jensen over $J$. Weight by $|I_j|^2$ and sum. The total weight is $\Omega(n^5)$ by Cauchy. Quadruples outside (4) cost at most $\delta n^5$. On (4), use (6) at $L=H_0$ and the trivial $n$ choices of $j$. For small enough fixed $\delta$ this contradicts (7)–(8). This proves the non-strict local bound on every moving rectangle, equivalently
$$
                     \sup_{I,J}\sum_{I\times J}(D-d)=o(n^2).
$$

It remains to exclude convergence to $d$ on a rectangle of fixed positive side densities. On such a sequence $D-d$ restricted to $I\times J$ has cut norm $o(n^2)$, since the negative error on any subrectangle is controlled by the three complementary rectangles and the total. Remove the $o(n)$ vertices on either side of atypical cross degree and use only cross edges and their reversals in $D$. This gives the needed minimum nonzero degree and preserves the cut estimate. Use all records from the two-draw construction without (7). Their mass is still positive by the same proof.

Here $b_i=1/2+o(1)$ in mean over $(t,u,i)$ with $i,l\in I$. Indeed for uniform $i,l\in I$ the common degree in $J$ is $(d^2+o(1))|J|$ in absolute mean by two applications of the cut estimate, and for given $i,l$ the choice of $a$ determines $t,u$. Thus (8) summed with its weights has right side at least $-o(n^5)$. The total positive part on its left is $o(n^5)$ by (6) and then $\delta\downarrow0$. The negative part is therefore $o(n^5)$ too. For any fixed $\delta$ this gives
$$
       \big||S_i\cap H_0|-|H_0|/2\big|=o(n)
                        \quad\text{in mean on (4)},              \tag{9}
$$
since each such quadruple occurs at least $\delta n$ times. Fix $\delta$ small enough to leave positive mass in (4) from now on.

Let $\mathcal I$ be the set of rows satisfying (4) in the fibre $(t,u,o)$. Equations (6),(9) imply that
$$
 Q(i,k)=1_{\mathcal I}(i)1_{H_0}(k)(1_{S_i}(k)-1/2)
       \quad\text{has normalized cut norm }o(1)                  \tag{10}
$$
in mean over the fibres. Use (6) on a maximizing column set for positive excess. For a negative excess take its complement in $H_0$ and apply (9).

## 5. The residual changes sign on the other half

In each fibre work on $i\in\mathcal I$ with $U_i,V_i$ from (5). For any $\epsilon>0$ we can partition $\mathcal I$ into boundedly many classes, depending on the fibre, so that, writing $\bar U_i,\bar V_i$ for the class means and
$$
                      r_i=U_i-\bar U_i,\qquad s_i=V_i-\bar V_i ,
$$
we have $|\langle r_i,M_{H_0}s_i\rangle|\le\epsilon$ for all these rows. Indeed, truncate $M_{H_0}$ in operator norm to error $\epsilon/2$ at rank $O(\epsilon^{-2})$ and group the projections of $U_i$ on the retained left singular vectors into cells of diameter $\epsilon/2$. Both residual functions are in $[-1,1]$.

Write $\int_{H_0}$ for summation over $i\in\mathcal I$ and actual $(x,k,z)$ with $k\in H_0$, divided by $n^3$ in each fibre and averaged over fibres. Let $\int_+$ and $\int_-$ impose respectively $k\in S_i$ and $k\notin S_i$. In these integrals a test of the form $a(i,x)b(z)$, or $a(i,z)b(x)$, bounded by one in both factors, has $\int_+-\tfrac12\int_{H_0}=o(1)$ by (10). For example fix $x$, so $b(P_k x)F(x,k)$ is a column test. This remains true for a bounded sum of such terms, allowing the factors to depend on the fibre. In particular with $D_0=U_i(x)-V_i(z)$ and $\bar D_0=\bar U_i(x)-\bar V_i(z)$,
$$
    \int_{H_0}\bar D_0^2=\int_{H_0}D_0\bar D_0
                          =2\int_+D_0\bar D_0+o(1)=o(1).
$$
The first equality uses the common class partition on $i$ with the measure on edges independent of $i$. Expand the class means separately in the second equality. The last uses (5). It follows that $\int_+(r_i-s_i)^2=o(1)$. Also
$$
    \int_-(r_i+s_i)^2
      =\int_+(r_i-s_i)^2+2\int_{H_0} r_i s_i+o(1)
      \le 2\epsilon+o(1),                                        \tag{11}
$$
because the two square terms alone are balanced by (10). All small-order errors here are taken after fixing $\epsilon$.

## 6. Four pair lists and the endpoint contradiction

Under the full quadruple law of $(t,u,i,o)$ restricted by (4), **every three** of $i,l,o,m$ have joint atoms at most $n^{-3}$. Given three labels, one of the pairs $i,l$ and $o,m$ is complete. Choose its starting row, which determines $t,u$. Either member of the other pair then determines its mate. No product-law assertion for all four labels is needed.

Choose $a\in\{i,l\}$ and $b\in\{o,m\}$ and denote the other reference label by $b'$. Take
$$
          L=J\cap D_a^c\cap D_b,\qquad L'=L\cap D_{b'} .
$$
Here $D_a^c$ denotes the complement of the neighbourhood. By the rectangle cut estimate and the triple loads, for all but negligible quadruple mass
$$
            |L|/|J|=(1-d)d+o(1),\qquad |L'|/|J|=(1-d)d^2+o(1).
$$
To justify the triple estimate, apply the cut on $I\times J$ in the last varying row against the fixed product of the other two row tests on $J$, then repeat. Since $d>1/2$, there is an absolute margin relative to $|J|$ in (3). Moreover $L'\subseteq H_0\setminus S_i$ because either missing factor of $D_iD_l$ suffices. Thus by (11) and majority applied to $r_i,-s_i$, we can approximate $r_i$ by a bounded list depending on $(a,b)$ **only**.

More precisely, choose fixed $\epsilon_0>0$ and a small fixed exceptional mass $\xi>0$. Choose $\epsilon$ in §5 sufficiently small in terms of these and the side-density bound. By (11), Markov and Cauchy, the error in (3) for $r_i,-s_i$ is below $\epsilon_0/(2C_\alpha)$ outside mass $\xi$ for large orders. Use mesh tolerance less than $\epsilon_0/3$ in §2. This gives distance at most $\epsilon_0$ to each of the four lists, with total exception at most $4\xi+o(1)$. These lists may depend on the entire host and graph, which are fixed before sampling. The class partition used to define $r_i$ need not be known to any of the lists.

For $a=i$ drop $o,m$ by the triple-load version of §2 on the two reference choices. Repeat for $a=l$. Finally use the pair-load version on $i,l$. This supplies a single bounded list independent of the fibre, approximating $r_i$ within $9\epsilon_0$ except on mass at most $7\xi+o(1)$. In each fibre add the boundedly many possible $\bar U_i$ back, then round at $1/2$ at cost at most a factor two. Take $18\epsilon_0<\gamma$ and $8\xi$ below the positive mass in (4). This contradicts separation in §3 and proves (1).

The mechanism at the endpoint uses the complement of an **intersection of two** moving neighbourhoods. Its two possible missing factors supply separate lists. Replacing the intersection by a single unspecified selector of density one half would not give these four lists.
