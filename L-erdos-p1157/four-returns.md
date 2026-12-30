# Four different labels in an odd signed Latin table

[PROOF, provisional hand proof] We use only one of the odd signings in [checker lift §1](checker-lift.md). The bound is on the multiplicity of a cyclic word in the actual table. For a pair of labels repeated twice see instead [odd row sums](ramsey/odd-row-sums.md).

## 1. Statement

Let an order-$n$ partial Latin table have parts $X,D$ and labels $Y$. Put signs $H$ on its occupied positions. Opposite entries with the same label in any fully occupied nontrivial rectangle must give sign product $-1$ on that rectangle. Put $h=n^2-|T|$. A word $w=abcd$ in **four distinct** labels walks on $X\sqcup D$, using the matching with the indicated label at each step, in the order written. Let $k_w$ count starts in $X$ on which the entire walk is present and closes. Thus it counts rectangles with exactly that cyclic order, rooted at their first row. Write $l_w$ for the count from $D$.

In a full table,
$$
                  k_w\le n/2+8,\qquad
                  k_w+l_w\le n\quad\text{if }\min(k_w,l_w)>8.       \tag{1}
$$
The 8 cannot be reduced uniformly. In the [order-sixteen example](star-orbits.md) with $Y$ the second vertex part, there are 336 ordered words with $k_w=16$. The distinction between the two sides matters.

For partial tables we will prove
$$
          \sum_{w}(k_w-n/2-8)_+\le C h n^2                         \tag{2}
$$
with an absolute constant and the same for $l_w$. The sums are over all ordered words as above. Thus at $h=o(n^2)$ even a list of $\Omega(n^3)$ different words cannot have a positive limiting mean excess over half. The natural mass is $n^3$ here, since three labels and a starting point determine the fourth label on closure. With $k_w$ counted in rows this also gives
$$
            n^{-5}\sum_w k_w^2\le \tfrac12+8/n+C h/n^2 .          \tag{3}
$$
The numerator counts pairs of rectangles on the same cyclic word, with repeats permitted. The argument does not assume the second or third signing and does not exclude near-full odd tables.

## 2. Simultaneous walks

Complete the matchings separately by arbitrary bijections on their unmatched points. Give added edges sign one and fill $H$ by one in holes. The walk of a word of even length $s$ is a permutation $P$ on $X$ and $Q$ on $D$, with signs $u_x,v_z$ equal to the respective path products. For parallel walks from $x,z$ let $c(x,z)$ be the number of steps on which they traverse the same edge. Whenever the walks use only genuine matching edges and their paired positions at all times $0,\ldots,s$ are occupied, we have
$$
              H(Px,Qz)=u_x v_z H(x,z)(-1)^{c(x,z)}.               \tag{4}
$$
On one step the two walks trade parts. The sign of the new pair is minus the old sign times both edge signs by the matched rectangle condition, except for a collision, when the old sign is preserved and the edge signs have product one. This proves (4). For fixed $z$ there are at most $s$ choices of $x$ causing a collision, since all prefixes are bijections. The same holds with the roles reversed.

Distinct columns of the original $H$ are orthogonal when $h=0$. In general, if the columns $z,z'$ miss $d_z,d_{z'}$ positions, their filled versions satisfy
$$
                   |\langle H_z,H_{z'}\rangle|\le 2(d_z+d_{z'}).   \tag{5}
$$
Indeed match the rows of the two columns by common labels. On each matched arrow the products of the two filled column entries at its endpoints cancel unless a cross is missing, costing at most $2(d_z+d_{z'})$ in the sum of endpoint products. At most $2(d_z+d_{z'})$ more is lost by the missing domain and image rows. This bounds twice the inner product.

## 3. A return in the first edge

Write $F$ for the $k=k_w$ genuine fixed rows of $w$, and $A$ for the first matching from $X$ to $D$. Suppose $x\in F$ and put $z=Ax$. The following local implication is useful. Suppose

* the two walks on $ww$ from $x,z$ are actual, all paired positions are occupied,
* $Q^2 z=z$ with $v_zv_{Qz}=1$.

Then
$$
                             Qz=z,\qquad u_x=-v_z.                 \tag{6}
$$
Indeed the doubled walk collides on step one. There cannot be another collision at cyclic distance one, two or three from that step. To see the forward assertion write the genuine row walk as
$$
                  x\xrightarrow a z\xrightarrow b x'
                   \xrightarrow c z'\xrightarrow d x.
$$
After step one the other walk is at $x$. A second-step collision requires $b=a$. A third-step collision requires the $b$-neighbour of $x$ to be $z'$, so $b=d$. A fourth-step collision requires the $c$-neighbour of this $b$-neighbour to be $x$, so $c=b$. The backward assertion follows by reversing the two closed walks starting just after step one, with letter order $a,d,c,b$. By (4) the number of collisions is even. The only possible second collision is step five. It implies $Qz=z$. On the first four steps there is just one collision, so (4) gives (6).

In a full table suppose $k>n/2+8$. For any $z$ apply (4) to $ww$ on $F$. The column $H_z$ and $v_zv_{Qz}H_{Q^2z}$ agree on at least $k-8>n/2$ positions. By (5) they are the same signed column. Hence (6) holds throughout $F$. More generally if $k,l_w>8$, all signs of the fixed rows and columns are the same. In fact (4) on $w$ equates any fixed row sign to all but at most four fixed column signs, and conversely. Two fixed rows have a common such column and every fixed column has such a row. But any $x\in F$ with $Ax$ fixed gives the opposite signs by the first four steps in §3. Hence $A(F)$ avoids the fixed columns. This proves both inequalities of (1).

## 4. Counting losses on a heavy list

Let $\mathcal W$ consist of words with $\eta_w=k_w-n/2-8>0$. For any prescribed three labels and their three positions, summing $k_w$ over the remaining label gives at most $n$. Indeed the genuine path from a given initial row can be traced forwards and backwards to force that label. In particular
$$
          |\mathcal W|\le 2n^3,\qquad
          \sum_{\mathcal W} g_w\le 8n^2 h,                        \tag{7}
$$
where $g_w$ sums the numbers of missing edges in the four label matchings. A prescribed label in any one position occurs at most $2n^2$ times.

Fix $w\in\mathcal W$. Call $z$ exceptional if $Q^2 z\ne z$ or $v_zv_{Qz}\ne1$. Comparing columns on $F$ as before gives
$$
               \eta_w \#\{\text{exceptional }z\}
                         \le 11 h+2n g_w=:E_w.                     \tag{8}
$$
Indeed the losses at $z$ in addition to eight possible collisions are bounded by $d_z+d_{Q^2 z}$ from (5), the number of failed paired-position tests on $F$ at times 0 through 8, and $n$ if its walk is not genuine. These sum to at most the right hand side by prefix injectivity. This counts all $F\times D$ pairs, without assuming that the first-edge pairs $(x,Ax)$ are distributed like independent entries.

Let $B_w$ count $x\in F$ with $Ax$ nonexceptional but failing the local occupancy or path conditions of (6). We claim
$$
                         \sum_{\mathcal W}B_w\le22 n^2 h .          \tag{9}
$$
The path failures cost at most $2g_w$ for fixed word, since $x\mapsto Ax$ is injective. For genuine paths write $A,B,C,D$ for the four bijections from rows to columns. At times 0,1,8 the paired position is occupied. Here are the remaining six tests in (row, column) order. The last column gives a label to recover from the tested position.

| time | position | recover |
|---|---|---|
| 2 | $(B^{-1}A x,Bx)$ | $a$ |
| 3 | $(C^{-1}B x,Dx)$ | $b$ |
| 4 | $(x,D C^{-1}B x)$ | $b$ |
| 5 | $(B^{-1}C D^{-1}z,z)$ | $d$ |
| 6 | $(C^{-1}D x,C D^{-1}A x)$ | $a$ |
| 7 | $(D^{-1}A x,Dx)$ | $a$ |

Use $z=Ax$ and trace the other walk backwards from time 8 for times 5 through 7. At time 6 use $x'=C^{-1}D x$. At each time a hole and two further labels determine at most one record. Specify the other two labels of a triple containing all those displayed, recover $x$ (or $z$ at time 5) and the indicated label, then recover the omitted fourth label from closure. At time 5 the distinguished start $z$ is the vertex of the closed row path just after the first step, so the omitted label is still determined. All label recoveries use genuine edges. Thus each line costs at most $n^2h$. Together with (7) this proves (9).

Let $G\subseteq F$ be the rows passing (6) by this argument, of size $m\ge k_w-E_w/\eta_w-B_w$. For $x,y\in G$ with $u_x=u_y$, (6) gives $u_xv_{Ay}=-1$. Both endpoints are fixed. Hence a collision or a missing paired position is necessary on $w$ by (4). Both walks are actual. Counting pairs gives
$$
                              m^2/2\le4m+5h.                      \tag{10}
$$
If $m>k_w/2>n/4$, this implies $\eta_w<m-8\le40h/n$, since $k_w\le n$. Otherwise $\eta_w k_w/2\le E_w+\eta_w B_w$. Combining and using $\eta_w\le n/2$ gives
$$
              \eta_w\le 40h/n+4E_w/n+2B_w.
$$
Now (7)–(9) give (2) with $C=276$. Finally $\sum k_w\le n^4$ by recording a row and three letters, which proves (3).
