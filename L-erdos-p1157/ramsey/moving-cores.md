# Summing over different cores on the two pairs of blocks

[PROOF, provisional, high priority independent review] Strengthens [residual palettes §5](residual-palettes.md). This lower bound uses the colour transfer of [greedy entropy §7](greedy-entropy.md). No deletion of a colour class is required in the full-host lower bound.

## 1. Statement

Fix $r>t\ge3$, $\ell=r-t$. Put
$$
 \begin{split}
  c&=t-2h-1,\qquad b=3h+1-i,\qquad N=c+2b,\\
  D_{h,i}&=\frac{N!}{2(b!)^2 c!},\\
  L_{r,t}&=\sum_{h=1}^{\min(\ell,\lfloor(t-1)/2\rfloor)}
       \frac{(\ell!)^4}{4((\ell-h)!)^4}
             \sum_{i=h+1}^{2h}\frac{D_{h,i}^{\,2}}{(i!)^2 N!}.
 \end{split}                                                         \tag{1}
$$
With high probability in the full uniform labelled $S(t,r,n)$ at admissible orders, **every** subset of density $\alpha$ has at least
$$
                 (L_{r,t}\alpha^4-o(1))n^{t+1}                         \tag{2}
$$
unordered four-block sets spanning exactly $4\ell+t+1$ points. For a fixed $k$-colouring this gives $(L_{r,t}k^{-3}-o(1))n^{t+1}$ monochromatic sets. In particular $C^*_{r,t}\ge L_{r,t}$ in [residual palettes (1)](residual-palettes.md). The $h=1$ contribution alone is
$$
          \frac{3\ell^4}{128(t-3)!}\binom{t+1}{4}.                     \tag{3}
$$
For $t=4,r=5$ this is $15/128$, up from $3/128$ by using different core points on the two sides. For fixed $h,i$ the improvement factor on the corresponding term of residual palettes (8) is $\binom N c$.

## 2. A marked representation

Use a set $Y$ of $N$ positions. A state on $Y$ is an unordered pair of disjoint $b$-subsets $U,V$. Write $C=Y\setminus(U\cup V)$, of size $c$. There are $D_{h,i}$ states. Take two states independently, with **no** common-core condition. For each state form two blocks
$$
               Z\cup C\cup U,\qquad Z\cup C\cup V
$$
and add $\ell-h$ private points to each. Here the $i$ points in $Z$ are new, different between the two states and disjoint from all other groups. Thus exactly four blocks result, each with $t+h$ nonprivate points, of total span $N+2i+4(\ell-h)=4\ell+t+1$. Every position of $Y$ occurs at least once on each side.

A within-state pair intersects in $i+c\le t-1$ points. Across states the intersection has size at most $c+b=t+h-i\le t-1$. A triple missing one block has $d=t+h+1$, since it loses only the missing block's private points. Also the partner of the missing block meets the other two in at most $c+b\le t-1$ points in total. Thus the patterns pass [trimmed designs (1)](trimmed-designs.md), and are among the types left after [residual tensor (6)](residual-tensor.md). The marking is a perfect matching of the four blocks into two sides.

Conversely, an unmarked set determines $h$ by its number of private points on each block. For a proposed matching, the exclusive intersection of a pair consists of those points in its two blocks and neither other block. In a valid marking both exclusive intersections have size $i$, recovering $i$ and both $Z$ sets. The remaining nonprivate positions are $Y$, and on each side the state is then determined. Each unmarked set has at most **two** valid markings, even across different choices of $i$. To see this, fix one marking. If both alternative matchings were valid, in any given block there would be two other exclusive intersections of size at least $h+1$ each. These are disjoint and can use only the single-side part $U$ or $V$ of that block, since the current $Z,C$ already belong to its current partner. But $b\le2h$. This contradiction proves the bound.

## 3. Counting and Cauchy

For a single symmetric function $0\le f\le1$ on $r$ independent labels, integrate the private labels to obtain a function $g$ of $t+h$ labels. At fixed $Y$ labels, for each state use
$$
         K_{U,V}(Y)=\mathbb E_Z g(Z,C,U)g(Z,C,V).
$$
The mean over the $Y$ labels is at least $(\mathbb E f)^2$ by conditioning on the labels of $Z,C$, since $U,V$ are independent there. The product integral averaged over all ordered pairs of states is exactly $\mathbb E_Y(\mathbb E_{U,V}K_{U,V}(Y))^2\ge(\mathbb E f)^4$. Averaging the states before squaring allows their $C$ sets to differ.

For clarity, count assignments on $v=4\ell+t+1$ distinct actual points from $[n]$. First choose $Y$, two ordered collections of $i$ new points, the two states and the private sets. Within a state one may use any fixed rule to order its two distinguishable subsets for attaching private sets. Divide by two for the order of the two states **with their different new points**. The resulting number of marked sets is
$$
               \frac{(n)_v D_{h,i}^2}{2 N!(i!)^2((\ell-h)!)^4}.
$$
The same constant converts the injective weighted count to the average over states. In the fractional reference design each position costs $1/\binom{n-t}\ell$. Passing to independent point labels costs $O_{r,t}(1/n)$ on the normalized product. Each marked pattern has the required transfer hypothesis by §2. Use a single field for the selected subset and the blank colour on a common trimming. Its mean is $\alpha+o(1)$ and the count loss in using this transfer is $o(n^{t+1})$. Going from marked to unmarked loses at most the factor two in §2 by nonnegativity. This gives (1)–(2) on the trimming and hence the lower bound in the whole host. Summing over colours proves the claim about $k$. The same product proof works directly on mean-one fields for (3) of residual tensor.

## 4. A special case

For $t=4,r=5$ there is just $h=1,i=2$, so a state chooses one pivot among five external positions and one of three pairings of the other four. Fixing a first state, the second is identical once, has the same pivot but a new pairing twice, has a new pivot preserving one pair four times, and has a new pivot preserving neither pair eight times. The identical case admits two markings, the others one each. The four unmarked weights in units of $1/128$ are respectively $1,4,8,16$. Thus these four types have total weight $29/128$. As checked in [check_moving_cores.py](check_moving_cores.py), these exhaust the patterns for this parameter pair remaining after the three-edge test. The gap for the large-palette constant is therefore contained in $[15/128,29/128]$.
