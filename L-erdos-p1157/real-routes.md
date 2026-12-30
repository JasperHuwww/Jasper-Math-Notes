# A forced missing entry on two real paths

[PROOF, provisional hand proof] This calculation uses [two-path count](two-path-count.md), the crossing weight of [weighted tests §§1–3](ramsey/weighted-tests.md) and [moving glue §§1,3](ramsey/moving-glue.md). We use a single orientation of the unsigned reversal count. The outcome is an opposite-sign test and a necessary missing incidence on a positive family of arrays, with no choice of permutation extensions.

**Later result.** [Three-input paths](ramsey/three-input-paths.md) uses the other branch at the last two steps and three inputs for the last insertion, excluding full active agreement throughout the subcubic regime. [Angular rectangles §5](angular-rectangles.md) localizes that chain.

## 1. Statement

Use the half regime, $N=o(n^3)$, and fix $S\subset Y$ with $|S|/n$ bounded below. Write $L$ for all edges on these labels. All indicators $F,G,H$ below are **host** projections. Write the two paths as
$$
\begin{array}{llllll}
 xju & you & yiz & xdz & rit & rov\\
 xkU & YoU & YlZ & xeZ & Rlt & RoV .
\end{array}                                                       \tag{1}
$$
In this display and the cell lists below each three-character string is an edge in row, label, symbol order. Capitals within a string are vertex names, so $Y,R,U,V,Z$ in (1) stand for $y',r',u',v',z'$ of two-path count. The seven free parameters are $x,t,o,j,i,k,l$. All seven labels $o,j,i,k,l,d,e$ in (1) belong to $S$. Use the additional cells
$$
\begin{array}{llllll}
 xoX & pot & Ddt & Eet & Jjv & KkV\\
 Yjw & aiV & cku & rlQ & How & aoA\\
 hlw & YdB & bdU & yeL & meu & akN\\
 IjQ .
\end{array}                                                       \tag{2}
$$
In particular $c=T_k u$, and $L$ in the cell $yeL$ is a symbol. Use also $H(j,U)=F(R,i)=0$. Every vertex added after (1) is determined by the displayed cells.

There are $\Omega(n^7)$ such arrays. Suppose in addition that $K(S)=o(1)$ as in [square synchronization §1](square-synchronization.md), and that there is full active agreement, meaning
$$
        g(p,c_0)=g(a_0,P_b p)\qquad (p\in A_b)                     \tag{3}
$$
up to $o(n^4)$ errors on triangles $(a_0,s,t_0),(r_0,b,t_0),(r_0,s,c_0)$ with $b,s\in S$ and all outer pairs missing. Then
$$
              g(c,Q)=-g(c,A),\qquad F(c,i)=0\quad\text{apart from }o(n^7)
                           \text{ arrays of (1)–(2)}.            \tag{4}
$$
For example, (3) follows on the contrary side of a proposed rank bound $B_g(A r)\to1$ whenever $A\to\infty$ and $r$ satisfies the defect hypothesis of [Gram window §1](ramsey/gram-window.md). Indeed on a subsequence with a fixed tail at this rank, [residual masks (3)](residual-masks.md) forces $m/r\to\infty$ in occurrence measure on the square, and Gram window (3) removes the first test as in §3 there.

## 2. Simultaneous placement of the real edges

Begin with the positive count of (1)–(3) of two-path count applied to $L$. In particular this gives the first row of (2) here, $Yjw,aiV$, and $H(d,U)=H(e,u)=1$. For fixed $x,o,t$ the two paths are independent indices $(j,i),(k,l)$ before the four crossing conditions. We require in addition
$$
                         F(Y,d)=F(y,e)=1.                        \tag{5}
$$
Here and throughout the symbol $Y$ inside an indicator is the second row name.

For almost every $o$ the matrix on labels $d$ and active rows $Y$ at $o$ given by
$$
                       F(Y,d)H(d,P_oY)
$$
has positive mass on every rectangle whose sides have fixed positive densities, uniformly in the chosen sets. More precisely, the maximum rectangle area of rectangles with density tending to zero vanishes in probability over $o$. Otherwise choose one such rectangle for each offending $o$. On the position $(o,Y)\mapsto P_oY$ use test $d$, the two set marks and the mask $F(Y,d)$. The cut of $F$ gives positive starting mass and moving glue inserts $H(d,P_oY)=1$ on positive mass, a contradiction. This argument also applies to the same matrix with names $e,y$.

To insert the first product fix $x,o,t,j,l$ and vary $i,k$. Apart from $H(d,U)$ all the current constraints factor separately. The maps $i\mapsto d$ and $k\mapsto Y$ are injective. Positive total mass gives a positive proportion of dense fibres, and the preceding rectangle statement applies there. Next fix $x,o,t,i,k$ and vary $j,l$. Now $d,Y,U$ depend on $j$ alone or are fixed, so the first product is retained. The maps $j\mapsto y$, $l\mapsto e$ are injective. Insert the second product the same way, replacing the condition $H(e,u)$ in its fibre. This proves positive mass with both products.

For the first extra sign $H(j,U)=0$ apply [weighted tests (3)](ramsey/weighted-tests.md) at fixed $x,o,t$. In its two arbitrary crossed matrices use the products in (5) with their $H$ factors, namely $F(Y_k,d)H(d,U_k)$ and $F(y_j,e)H(e,u_j)$. Use $H(i,V_l)$ as the matrix on $i,l$. The remaining $F(Y_k,j)$ is precisely the mask allowed at the end of §3 there. Hence the first extra sign is retained on positive mass.

For $F(R,i)=0$ fix $x,t,j,k$ and use position $(o,V)\mapsto R$ with test $i$. The names $y,Y$ depend only on $o$, $d$ on $o,i$, and $e$ on the position. Thus the new factors are allowed, as in two-path count §5. For $F(a,k)=1$ fix $x,o,t,j$ and use $(i,V)\mapsto a$ with test $k$. Now $d$ depends on $i$, $Y$ on $k$, $e$ on $V,k$ and $y$ is fixed. Again all masks are allowed. The ordinary flips in that note, with the same loads, supply $cku,rlQ,hlw$. The flips at $Y$ and $V$ supply $How,aoA$ as in [one branch (4)](ramsey/one-branch.md).

Finally insert $H(j,Q)=1$. Fix $x,o,t,k$ and take $(r,l)\mapsto Q$ with test $j$. Recover $i$ from $r,t$. The first path is on $r,j$ and the second on $l$. The extra tests with $d$ are on $r,j$, those with $e$ on $l,j$. The tests $F(R,i),H(i,V),F(a,k)$ are on the position. The terms $Yjw,How,hlw$ are on $j$ or $l,j$. All remaining factors are allowed as well. This proves the claimed supply.

## 3. The sign cycle

If $F(c,i)=1$ put $P=P_i c$, i.e. add $ciP$. Omit steps 9 and 10 and the vertex $RP$ when this extra cell is unavailable. A two-character string below denotes the value of $g$ on that row and symbol. Use the following cyclic chain:
$$
\begin{array}{rrrrrrrr}
 DZ&-Ez&-rL&+mv&+JZ&+hv&-HQ&+IU\\
 &+cQ&+RP&+cA&-yN&+Kz&+bV&+RB&-DZ .
\end{array}                                                       \tag{6}
$$
Here the sign immediately before a string records the **transition** from the preceding string. In order, the fifteen tests are
$$
\begin{array}{c|l}
 \text{negation by the scalar swap} & \text{step number, labels, row and symbol}\\
 & 1:de,xt\quad 2:ei,yt\quad 6:lo,rw\quad 11:ko,au\quad 15:dl,Yt\\ \hline
 \text{equality by (3)} & \text{step number, middle cell, other label}\\
 & 3:you,e\quad 4:xju,e\quad 5:Yjw,l\quad 7:Yjw,o\quad 8:xju,k\\
 & 9:rit,l\quad 10:aiV,o\quad 12:aiV,k\quad 13:xkU,d\quad 14:YoU,d .
\end{array}                                                       \tag{7}
$$
The scalar swap is (3) of square synchronization. In each equality the displayed middle cell has both opposite incidences of the other label. The remaining cross holes for that triangle follow off the ordinary flip exceptions. For instance step 9 uses $rit,Rlt,rlQ$ and tests at $ciP$. It compares $cQ$ with $RP$.

For error control use the four free laws
$$
          (x,t,d,e),\quad (x,t,o,e,i,j),\quad
          (x,t,o,d,l,k),\quad (x,t,o,i,j,l,k)
$$
as in [marked paths §3](marked-paths.md). Each is dominated by uniform law before normalization on the array. For the first law allow $n^3$ completions, for the next two $n$ each and for the last at most one. For each step fix all labels in the corresponding law. The meeting vertices of the swap vary injectively in the separate variables $x,t$. For an equality, the middle cell is obtained from one variable and the testing edge from the other by partial matchings. The two labels and these two edges determine the full comparison. Thus each exceptional comparison has at most $n^3$ lifts to the free parameters, and each exceptional ordinary flip in its triangle at most $n^4$. The corresponding laws for steps $1$, $2$–$4$, $5$–$12$, $13$–$15$ are respectively the first, second, fourth and third. Repetitions of formal labels within the law of a step cost $O(n^6)$ arrays. The long route from $cA$ through $DZ$ to $cQ$ has five negations even without the extra cell. It gives the first assertion of (4). The two equalities through $RP$, if available, contradict that conclusion. This proves (4).

More explicitly, $R$ is a hole at $i$, and $Q,A$ are its two outputs via the internal labels $l,o$ in (1) of square synchronization, with the respective middle cells $rit,aiV$. Thus on this same family the original columns at a common hole differ on the designated test. For a fixed $i,R,l,o,c$ there are at most $n^2$ lifts, since $t=P_l R$ and $j,k$ recover $x=T_jP_k c$. Consequently on $\Omega(n^4)$ choices of $i,R,l,o$ there are $\Omega(n)$ distinct test rows with these opposite signs, witnessed by the additional real paths.

## 4. The remaining incidence

The previous proof imposes $F(c,i)=0$ in the small-count case. It does not show that $F(c,i)=1$ can be inserted. At fixed $x,o,t,l$ one might try the position $(k,u)\mapsto c$ with test $i$. But $d$ then depends on $u,i$ and $Y,U$ depend on $k$. The factor $F(Y,d)H(d,U)$ sees all three variables. The moving-mask lemma does not handle such a factor as an arbitrary mask. In particular no contradiction to full active agreement follows here without more input.

## 5. Checks

[DATA] [Route checks](code/check_codex_real_routes.py) construct the comparisons from the formal triples, verify the three Latin uniqueness conditions and check the thirteen-step open route and the fifteen-step closed route. The five negations are identical on the two routes. All 28 step tests include separate reachability of the meeting points from the two free sources with the indicated labels held fixed. This is a finite sign and dependency test. It does not check the asymptotic supply or prove that the extra cell occurs.
