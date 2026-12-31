# Realizing every shift of a fixed odd group on one system of arms

[PROOF, provisional hand proof] This strengthens the two-table reduction in [crossing composition §7](crossing-composition.md). It uses the packing and rounding arguments in [crossing cycles](crossing-cycles.md) and [crossing catalogue](crossing-catalogue.md). The group below acts on rows inside each matching. No global group law on the actual table is assumed.

## 1. Statement

Let $\Gamma$ be any fixed finite group of odd order $k\ge3$. Choose a set $P$ containing one member of each pair $\{a,a^{-1}\}$ of nonidentity elements. Take a sequence of partial Latin tables $M$ of order $n$ on $X,Y,Z$, with occupied row-column board $E$. Use any fixed bounded palette on its entries. For fixed $\epsilon>0$ the following choices are possible.

At each label $s\in Z$ keep a subset $D_s$ of the domain of $M_s$, with
$$
                 \sum_s |D_s|\ge |E|-\epsilon n^2 .
$$
Choose a free left $\Gamma$-action $R_s$ on $D_s$, with every orbit monochromatic in the given arm colouring. For **every** $g\in\Gamma$ the matchings
$$
                   T_{g,s}=M_s R_s(g)
$$
constitute a partial Latin table $T_g$. In particular $T_1$ consists of actual entries of $M$. The following properties hold.
* Every positive shift ($g\in P$) is supported on $E$. If the number of ordered occupied nonloop crossings at the $Z$ pivot is $o(n^3)$, every negative shift ($g^{-1}\in P$) can be required to be supported outside $E$.
* All the tables have identical row-label and column-label shadows. Their matchings are pairwise disjoint **at each label**, and
$$
              T_{a,s} T_{b,s}^{-1} T_{c,s}=T_{ab^{-1}c,s} .         \tag{1}
$$
In particular $T_{g,s}T_{g^2,s}^{-1}T_{g,s}=T_{1,s}$ for every $g\ne1$, with $g^2\ne1$.
* Every partial Latin subtable of the union of the $T_g$ for $g\ne1$ has (H) at all pivots, with the linear bound (3) of [crossing integrals](crossing-integrals.md) for a fixed constant. The same choice gives the mixed bound (4) there for any two **different** shifts at the designated pivot, even if one shift is the identity.

The supports of different positive shifts can overlap as subsets of $X\times Y$. The same applies among negative shifts. We use **separate** capacity classes for them. The estimates need not be uniform in the group order or as $\epsilon$ tends to zero.

## 2. Pricing the full orbit

Take one vertex class consisting of the arms $E$, and for each $a\in P$ a separate class of sources $E$ and a separate class of targets $X\times Y$. At a label $s$ a candidate is a list of $k$ distinct arms $(x_i,y_i)$ indexed by $i\in\Gamma$, with a common arm colour. For each $a\in P$ require the $k$ sources $(x_i,y_{ai})$ to be occupied. The targets in its companion class are $(x_{ai},y_i)$. Thus the arcs from $i$ to $ai$ form a tournament. This is the only use of odd order in the embedding. The hyperedge of the candidate has size $k^2$.

Let $F=1_E$ and put nonnegative prices $b$ on arms, $u_a$ on the $a$ sources and $v_a$ on their targets. Extend arm and source prices by zero off $E$ and truncate all prices to one. Write $\Pi$ for the total. If
$$
                   \Pi\le |E|/k-\delta n^2,\qquad 0<\delta<1/k,
$$
we shall find $\Omega_{\delta,k,l}(n^{k+1})$ candidates of total price at most $1-c_{\delta,k,l}$, for a positive constant depending also on the colour bound $l$. Unlike [the single-capacity price](crossing-cycles.md), the prices for the different directions can be unrelated.

For this purpose consider the bounded list
$$
        F,\quad b,\quad (u_a,v_a)_{a\in P},\qquad
                   J=F/k-b-\sum_{a\in P}(u_a+v_a).                \tag{2}
$$
We will also use indicators of classes by colour and arm-price bin. Write $h=\delta/2$, and choose a mesh $\eta>0$ with $\eta<h/(100k)$. Bin $b$ on $E$ into intervals of width $\eta$ starting at zero, together with the arm colour. Let $L$ be the resulting bounded number of classes.

## 3. A regular region with positive slack

Use the row averaging argument of [crossing trades §3](crossing-trades.md) on the list including the indicators, with $J$ as the distinguished function of mean at least $\delta$. Its positive part is bounded by one, and its magnitude is bounded by $k+1$, so the same proof works with a fixed change in the energy bound. More explicitly, for any small constant $\tau>0$ we obtain a row set $U$ of size $r\gg n$ with mean of $J$ at least $h$. On $U$ let $P_y L'$ denote the average at column $y$ of a list member $L'$. For every family of label matchings subsequently restricted to $U$, with row and column endpoints $A_s,C_s$, we have
$$
 \sum_s \sum_{L'}\ \max_{I\subseteq A_s,\ J'\subseteq C_s}
       \left|\sum_{x\in I,y\in J'}(L'(x,y)-P_y L')\right|
                                  \le 2\tau r^2 n.                 \tag{3}
$$
Indeed, take the normalized fine cut tolerance per function to be $\tau(\delta/(4m))^2$ divided by the list length, with $m$ the coarse partition size. Take the summed coarse-to-fine absolute error at most $\tau rn$ on $U$ with $r\ge\delta n/(4m)$. Each column occurs at most $r$ times. This proves (3) including the maxima.

At least $hn/2$ columns have $P_y J\ge h/2$. For one such column put $f=P_y F$, $B=P_y b$. Then $f\ge kh/2$. The set of occupied cells with $b\le B/f+\eta$ has column mass at least $f\eta/(1+\eta)$ by Markov. Put
$$
                        \gamma=\frac{kh\eta}{4L}.
$$
Some arm class of column mass at least $\gamma$ meets this low-price set, so that its entire price range is bounded above by $B/f+2\eta$. Choose one such class. Retain a common choice on a set $V$ of columns, also requiring the averages of $F,b,u_a,v_a$ each to lie in a common bin of width $\eta$ for that function. Then $|V|\ge c_0 n$ for a fixed $c_0>0$ independent of $\tau$ and $r$. Use any reference column in $V$ and write $f,B,U_a,V_a$ for its respective averages. If $b_*$ is the upper price bound of the chosen class (capped by one), then
$$
         b_*\le B/f+2\eta,\qquad
         B+\sum_a(U_a+V_a)\le f/k-h/2 .                            \tag{4}
$$
Define the individual arc thresholds
$$
                 t_a=(U_a+V_a+h/(4k))/f .
$$
In particular $0<t_a\le1$ by (4) and $k\ge3$. The choice of $\eta$ gives
$$
            b_*+\sum_a t_a\le 1/k-h/4 .                           \tag{5}
$$
Indeed $|P|<k/2$ so the remaining slack before $2\eta$ is at least $3h/(8f)$.

## 4. Finding all the required arcs at once

Restrict the label matchings to the chosen class in $U\times V$, so $\sum_s |A_s|\ge\rho rn$ for $\rho=c_0\gamma$. Put $\Delta=h/(16k)$ and $\theta=(\Delta/4)^k/(8k)$. By (3), taking $\tau$ sufficiently small in terms of $\rho,\theta,\Delta$, at least $\rho n/4$ labels with $d_s=|A_s|\ge\rho r/2$ have summed error at most $\Delta\theta^2 d_s^2$. The parameters determining $\rho,\theta,\Delta$ are fixed before the partitions. The good column class can be chosen using the same fixed lower bound $c_0$ whatever the partitions.

For any such label, for each $a$ and any two subsets $I,J'\subseteq A_s$ of sizes at least $\theta d_s$, the mean on $(x,u)\in I\times J'$ of
$$
      t_a F(x,M_s u)-u_a(x,M_s u)-v_a(u,M_s x)                      \tag{6}
$$
is at least $h/(4k)-3\eta-\Delta>\Delta$. This uses (3) on two opposite rectangles, with all the relevant column averages controlled on $V$. Expression (6) is at most one. A positive value requires an occupied source and the actual two prices to sum to less than $t_a$. Thus at least a $\Delta$ fraction of every such rectangle consists of eligible directed pairs.

Greedily embed the labelled tournament, retaining at least $\Delta/4$ times the size of every future candidate set at each step. For each future vertex the exceptional choices number less than $\theta d_s$, by applying the rectangle bound for that individual arc relation. There is only one requirement between any two vertices. This gives $\Omega(d_s^k)$ ordered copies, and altogether $\Omega(n^{k+1})$. Each costs at most $k(b_*+\sum_a t_a)\le1-kh/4$ by (5).

## 5. Packing and the joint tests

The deficit proof gives fractional weights of at most $C n^{1-k}$ and total at least $|E|/k-\delta n^2$ by [crossing trades §5](crossing-trades.md), even after $o(n^{k+1})$ exceptional copies are discarded. At subcubic crossing count delete all copies with any occupied target. For a fixed position pair this costs at most $Q^\circ n^{k-2}$ by fixing its two arms. Pair loads are $O(1/n)$ by the argument of [crossing composition §6](crossing-composition.md), since no directed pair of indices occurs twice. Opposite directed pairs determine the two original arms and their label. Apply [catalogue rounding](crossing-catalogue.md) with $N=n^2$, including total size and the observables below. Taking $\delta<\epsilon/(2k)$ gives the required coverage. On each selected tuple let $R_s(g)x_i=x_{gi}$. Every shift has distinct cells by the capacities, and within each label the selected tuples have disjoint arms. This proves the matching statements and (1).

Include all tests of [crossing integrals](crossing-integrals.md) on the shifted tables in all orientations, and on the individual row rotations and their column conjugates at the given label. For any nonidentity shift a specified triple pins two arms and admits at most $k n^{k-2}$ candidate tuples. Hence the fractional densities are bounded and the catalogue comparison holds. For (4) of that note, when comparing shifts $a,b$ the rotations are $R_s(b^{-1}a)$ and $M_s R_s(ba^{-1})M_s^{-1}$, both nonidentity. This formula keeps the multiplication order for noncommuting groups. The claimed (H) estimates now follow.

In particular the restricted BES assertion of [crossing composition §7](crossing-composition.md) can be strengthened by requiring this entire family for any fixed odd group that contains an element of order three. For example choose one representative $g$ of order three in $P$ and take $A=T_g,B=T_{g^{-1}}$. The identity shift is still an actual subtable of a hypothetical dense free input. No step gives a joint (H) bound on the identity shift alone.
