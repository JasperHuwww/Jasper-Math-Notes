# Covering a red edge by tests from the other matching

[PROOF, local, provisional] Work in the one-colour half regime of [half cap](../half-cap.md). An order-$n$ partial Latin square $E\subset X\times Y\times Z$ has $(1/2+o(1))n^2$ edges and $o(n^3)$ four-edge sets on at most seven vertices. Use the resulting $o(n^2)$ rectangle discrepancies from density one half of $F,G,H$ on $XY,XZ,YZ$, and the $o(n^3)$ exceptions to the rule that exactly one cross of an angle is occupied, in each orientation. Write $f,g,h$ for twice these indicators minus one. Put $L(x,b)=t$ for $(x,b,t)\in E$.

## 1. A lower tail estimate independent of reversal

For $e=(r,s,c)\in E$, $p\in X$, define
$$
 A_p=\{b:F(p,b)=1\},\quad N_{p,s}=\{b\in A_p:H(s,L(p,b))=1\},
 \qquad U_e=\{b:f(r,b)h(b,c)=1\}.
$$
Write
$$
 W_{e,p}=\#\{b\in N_{p,s}: F(r,b)=1,\ H(b,c)=0\}.
$$
For any choice of sets $D_e\subseteq X$,
$$
 \sum_{e,\ p\in D_e} W_{e,p}=o(n^4)
 \quad\Longrightarrow\quad
 \sum_e |D_e|=o(n^3).                                             \tag{1}
$$
In particular $\lim_{\lambda\downarrow0}\limsup_n
 \Pr_{e,p}(W_{e,p}\le\lambda n)=0$ for independent uniform red edge and row, by diagonal selection. We make no assertion of a single uniform lower bound outside a vanishing fraction.

Fix $p,s$. The rows $r$ of the edges with this $s$ and $p\in D_e$ are a set, and so are their matched symbols $c$. On these rows against $N_{p,s}$ the sum of $F(r,b)-H(b,c)$ is $o(n^2)$ uniformly, by applying the two rectangle bounds separately. The summands are the indicators of $(1,0)$ minus those of $(0,1)$. Summing first in $p,s$ and using the hypothesis in (1) gives
$$
                    \sum_{e,\ p\in D_e}|N_{p,s}\setminus U_e|=o(n^4).
$$
The following estimates are in mean absolute error over all indicated indices, with no restriction to the chosen lists:
$$
 |N_{p,s}|=\sum_zG(p,z)H(s,z)=n/4+o_{L^1(p,s)}(n),\quad
 |U_e|=n/2+o_{L^1(e)}(n),\quad
 |A_p\cap U_e|=n/4+o_{L^1(e,p)}(n).
$$
For the first, fix $s$ and test $G$ on its $H$-neighbourhood, then use the degree estimate. For the second, fix $c$ and test $f$ against $h(\cdot,c)$, summing absolute errors in $r$. The pair $(r,c)$ specifies at most one edge. The last uses the same cut bound for $F$ with $U_e$ fixed. The first estimate allows summation over $e,p$ since $s$ has at most $n$ edges. As $N_{p,s}\subseteq A_p$, we get
$$
             \sum_{e,\ p\in D_e}|N_{p,s}\triangle(A_p\cap U_e)|=o(n^4).
                                                                    \tag{2}
$$

Suppose $\sum_e|D_e|\gg n^3$ along a subsequence. By squaring the numbers of edges at each $p,s$ there are $\gg n^4$ ordered triples $(e,e',p)$ with the same $s$ and $p\in D_e\cap D_{e'}$. On these triples the sum of $|A_p\cap(U_e\triangle U_{e'})|$ is $o(n^5)$ by (2), since each term of (2) is used at most $2n$ times. For each fixed pair of edges, the $F$ rectangle on $(D_e\cap D_{e'})\times(U_e\triangle U_{e'})$ replaces $A_p$ in this sum by weight $1/2$ at uniform cost $o(n^2)$. There are at most $n^3$ pairs. Thus
$$
       \sum_{e,e':\,s=s'} |D_e\cap D_{e'}|\ |U_e\triangle U_{e'}|=o(n^5).
$$
A slowly vanishing $\epsilon$ leaves $\gg n^4$ triples with $|U_e\triangle U_{e'}|\le\epsilon n$. Dropping $p$ costs at most $n$, hence there are $\gg n^3$ such pairs. Taking a largest ball at each $s$ contradicts [product columns §1](../product-columns.md), since a label has at most $n$ possible centres among its edges. This proves (1).

For clarity, the last obstruction uses no reversal assumption. If $\gg n^2$ edges have $u_e=f(r,\cdot)h(\cdot,c)$ within $o(n)$ entries of some $v_s$ for each label, put $\xi(e,e')=u_e(s')u_{e'}(s)$. On edges sharing $r$ or $c$, the angle rule makes $\xi=-1$ except for $o(n^3)$ pairs. For pairs sharing $r$, replacement by $v_s,v_{s'}$ costs $o(n^3)$ pairs since each other label occurs at most once at that row. Choose one row whose incident labels have $o(n^2)$ exceptional label pairs and retain $\gg n^2$ edges of the subfamily carrying these labels. Such a row exists because the sum of the retained sizes over all rows is the sum of squared label multiplicities, $\gg n^3$. Now $\xi=-1$ for all but $o(n^4)$ pairs of retained edges, since each label occurs at most $n$ times. Their simple bipartite graph on $X,Z$ has $\gg n^6$ simple six-cycles by squaring counts of three-step paths by endpoints after trimming to linear minimum degree and discarding $O(n^5)$ repetitions. Exceptional adjacent pairs spoil $o(n^3)n^3$ cycles and exceptional disjoint pairs spoil $o(n^4)n^2$. Yet the product of the fifteen $\xi$ on any such cycle is $+1$, since $u_e(s)=1$ and each endpoint occurs twice at each test label. This contradicts fifteen negatives.

## 2. A forced agreement and the odd reversal consequence

Assume $K_3^Y=o(1)$ as in [reverse words §3](../reverse-words.md). For each witness $b$ counted in $W_{e,p}$ put $t=L(r,b),\ z=L(p,b)$. By the angle at $r$, $H(s,t)=1$, so there is $(a,s,t)\in E$. By the angles at $t,s$ we have $F(a,b)=G(a,c)=0$. These steps cost $o(n^4)$ exceptions in all: each offending angle recovers the third edge by an occupied pair and there are at most $n$ choices of $p$. We claim that, with the same error scale,
$$
                             g(a,z)=g(p,c).                        \tag{3}
$$
This is the second test of [reverse words (6)](../reverse-words.md). Directly, $(q,s,z)$ exists by the choice of $N_{p,s}$. Use the two arms with labels $b,s$ at $(r,z)$, whose respective endpoints in $X,Z$ are $(p,t),(q,c)$. Exactly one of $G(p,c),G(q,t)$ is occupied up to $o(n^4)$ errors. Indeed two positives count $K_3^Y$ and the marginal sums are balanced by $G$ cut discrepancy at fixed $r,z$ with injective endpoint maps. The data $r,z,b,s$ recover the whole record. At the angle $(q,s,z),(a,s,t)$ exactly one of $G(q,t),G(a,z)$ is occupied. These data allow at most $n$ choices of $r$, then $b$ is fixed by $r,t$ and $p$ by $b,z$. This proves (3) without requiring $F(p,s)=1$.

Now suppose $K_j(X,Z;Y)=o(1)$ for some fixed odd $j\ge5$. By [odd extension §§1–2](../odd-extension.md) we have $K_3^Y=o(1)$ and signs $Z_p(x,y)$ agreeing with $g(x,L(p,y))$ when $F(p,y)=1$ outside $o(n^3)$ triples, changing sign across a diagonal move outside $o(n^4)$ quadruples. Take
$$
                D_e=\{p:-Z_p(r,s)\ne g(p,c)\}.
$$
Each witness from §1 supplies the move $(r,s)\leftrightarrow (a,b)$ at $t$. Consequently
$$
              -Z_p(r,s)= Z_p(a,b)=g(a,z)=g(p,c)
$$
outside $o(n^4)$ records. A move at $t$ with $r,s,p$ given determines $b$ and all the data. A bad specified triple $a,b,p$ lifts at most $n$ times, by choosing $t$, then recovering $r,s,c$. Thus (1) gives $\sum_e|D_e|=o(n^3)$. Equivalently
$$
            \mathcal R=\mathbb E_{e,p}[-Z_p(r,s)g(p,c)]\longrightarrow1.
                                                                    \tag{4}
$$
This implication needs no spectral cutoff, multiplicity estimate, or separation of columns.

Together with the provisional saturation obstruction in [metric completion](../metric-completion.md), [signed transfer §§1–7](../signed-transfer.md) and [paired collision](paired-collision.md), this proves in the half regime
$$
        \liminf_n K_j(X,Z;Y)>0\qquad\text{for every fixed odd }j\ge5.
                                                                    \tag{5}
$$
Indeed a subsequence tending to zero forces (4) and $K_5=o(1)$, contradicting [signed transfer (17)](../signed-transfer.md). The same proof applies to every fixed orientation. The proof of (1) and the implication (4) are separate from the longer obstruction needed to deduce (5).

With just $K_3^Y=o(1)$, (1)–(3) give many agreeing diagonal neighbours for a typical $e,p$ in the lower-tail sense of §1. This alone does not give agreement at every neighbour. Positive simultaneous definitions of reversed words are not in themselves four-edge boxes.

