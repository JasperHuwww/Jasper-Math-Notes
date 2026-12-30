# Two real paths with a prescribed coincidence of colours

[PROOF, provisional hand proof] This combines the doubling argument of p1157 [two-path count §§3,5](../two-path-count.md) with a directed colouring at a row, [moving glue §§1,3](moving-glue.md), and a scalar version of [one branch §2](one-branch.md). All path steps below use real edges. Only one comparison of two rows at a common hole needs a colour coincidence. In particular there is no need to round the classes of a restricted internal label to permutations.

**Update.** [Three-input paths](three-input-paths.md) inserts the final test edge on this same configuration using a three-coordinate position. Consequently hypotheses 1 and 2 below already contradict each other. The positive count in §§2–5 and the calculations in §§6–7 are used in that argument.

## 1. Statement

Use the half regime of [pair centres §1](pair-centres.md) with $N=o(n^3)$. Let $S\subset Y$ have density at least a fixed $\rho_0>0$. Write $P_b p=z,\ T_b z=p,\ M_z p=b$ for $(p,b,z)\in E$. Use $F,G,H$ for the **host** shadows and $g=2G-1$. Put $K(S)=\mathbb E_{b,s}1_S(b)1_S(s) K_3(b,s)$. We will show that the following are incompatible.

1. $K(S)=o(1)$.
2. On triangles
$$
      (a,s,t),(p,b,t),(p,s,c),\qquad b,s\in S,\qquad
                   F(a,b)=G(a,c)=H(b,c)=0,                       \tag{1}
$$
there is full active agreement
$$
                  g(q,c)=g(a,P_b q)\qquad (q\in A_b)              \tag{2}
$$
outside $o(n^4)$ choices. Here $A_b$ is the domain of $P_b$.
3. For each $b\in S$ colour $s\in S$ by $\chi_b(s)$ with a fixed finite palette. At a fixed $b,c,s$ the row $a$ of (1) is unique if present, denoted $a_c(s)$. Up to $o(n^5)$ errors for the five indices $b,c,s,s',L$, whenever both rows exist and $\chi_b(s)=\chi_b(s')$,
$$
                     g(a_c(s),L)=g(a_c(s'),L).                   \tag{3}
$$

The palette can depend on the sequence, but its size stays bounded. The colour is on the ordered pair. No symmetry in $b,s$ is imposed. The transposed statement follows by exchanging the two input parts. The separate [label profiles](label-profiles.md) supplies these hypotheses if $K(S)$ vanishes and a positive tail of the input spectrum persists above the defect scale.

## 2. The real configuration

Use independent uniform $x,t,j,k,o,i,l$ in $X,Z,Y,Y,Y,Y,Y$ respectively. All seven labels $j,k,o,i,l,d,e$ in the two rectangles must belong to $S$. Use the following edges
$$
\begin{array}{llllll}
(x,j,u)&(y,o,u)&(y,i,z)&(x,d,z)&(r,i,t)&(r,o,v)\\
(x,k,u')&(y',o,u')&(y',l,z')&(x,e,z')&(r',l,t)&(r',o,v').
\end{array}                                                       \tag{4}
$$
All variables other than the seven free ones are determined. Require
$$
\begin{gathered}
 F(x,o)=H(o,t)=H(d,t)=H(e,t)=H(j,v)=H(k,v')=1,\\
 F(y',j)=H(i,v')=H(e,u)=H(d,u')=1,\\
 H(j,u')=F(r',i)=0,\qquad
 \chi_j(k)=\chi_j(o)=\chi_k(o),                                  \tag{5}\\
 H(k,u)=F(r,l)=1,\qquad
   F(y,e)=F(r',d)=F(Q,i)=F(a,k)=1,\qquad
           Q=T_k u,\quad a=T_i v'.
\end{gathered}
$$
We prove that (4)–(5) have mass bounded below in units $n^7$, for **every** bounded colouring and without hypotheses 1 and 2. All new tests are in the host, including those at the extra letters $d,e$. Write $L_0$ for the table obtained by keeping exactly the labels of $S$. In particular the $XY$ and $YZ$ shadows at those labels remain the full host indicators. Its $XZ$ shadow need not satisfy any cut estimate.

## 3. Completing an arbitrary dense family of first steps

At each $x$ use the labels of $S$ active at $x$. Put $j\to o$ for $j\ne o$ when $H(o,P_j x)=1$ and $H(j,P_o x)=0$. This gives one orientation on all but $o(n^3)$ pairs counted over $x$, by the angle flip at $x$. Give the arc colour $\chi_j(o)$. At a fixed $x,j,o$ on an arc and a symbol $t$, put
$$
   h_{xjo}(t)=\mathbb E_i 1_{\{\text{first row of (4) in }L_0,\
                    H(o,t)=H(d,t)=H(j,v)=1\}}.
$$
On any positive-mass restriction of the arcs $x,j,o$, the integral of $h$ in the full denominator has positive lower limit.

Indeed write $u=P_j x$ and $y=T_o u$. At fixed $j,o$, take a second arc from the **same restriction**, with a fresh $x_1$ and $v=P_j x_1,\ r=T_o v$. There are $\Omega(n^4)$ such choices by Cauchy. These choices are recovered from $x,y,r,o$, since $u=P_o y$, $j=M_u x$ and $x_1=T_j P_o r$. They include $H(j,P_o r)=1$. Now at fixed $x,y,r$ take two choices $o,i$ from the resulting list. The second choice gives $z=P_i y,\ d=M_z x\in S$ and $t=P_i r$ with $H(d,t)=1$. There are $\Omega(n^5)$ choices by Cauchy again. Insert $H(o,t)=1$ by the cut of $H$ between the list and its injective image under $i\mapsto P_i r$, at cost a factor $1/2$ up to $o(1)$. The free variables $x,t,j,o,i$ recover $y,r$. This proves the assertion. This argument uses the full $H$ on the retained labels. In particular it works after a restriction depending on $x,j,o$ jointly.

## 4. A common symbol with coincident arc colours

We may argue on a subsequence on which the desired mass is assumed to tend to zero. There exist sets of active labels $A_x$ with $\sum_x |A_x|=\Omega(n^2)$ and a single colour $\alpha$ such that **every** family $B_x\subseteq A_x$ with positive mass has a positive lower density of arcs of colour $\alpha$ in its induced sets, in the $n^3$ denominator. This assertion includes all further subsequences. To see it, start with the whole active sets, which have positive mass by the cut of $F$. Try the colours one at a time. If the assertion fails for the current colour, restrict to a positive-mass subfamily on a subsequence with negligible mass of its arcs. Previously discarded colours remain negligible. We cannot discard them all, since Cauchy and the angle flip give a positive total arc mass in every positive-mass family.

Use arcs $j\to o$ of colour $\alpha$ in $A_x$. Their integral of $h_{xjo}(t)$ is positive by §3. Hence for some fixed $\gamma>0$ the sets
$$
   B_{xot}=\{j\in A_x:j\to o\text{ has colour }\alpha,\
                     h_{xjo}(t)\ge\gamma\},\qquad o\in A_x,
$$
have positive total mass. Set them empty for $o\notin A_x$. We have $\Omega(n^5)$ tuples $x,t,o,j,k$ with $j,k\in B_{xot}$ and $j\to k$ of colour $\alpha$. Otherwise choose a common pair $o,t$ at each order on a contrary subsequence with a positive mass of vertices over $x$ and negligible internal colour-$\alpha$ arc mass, by averaging. This contradicts the choice of $A_x$. Thus the three oriented arcs give $H(k,u)=1,\ H(j,u')=0$ and all the colour coincidences in (5).

Impose $F(y',j)=1$ before choosing $i,l$. Freeze $x,t$. Use the partial Latin position $(o,u')\mapsto y'=T_o u'$ and test $j$. The letter $k=M_{u'}x$ depends only on $u'$ at fixed $x$. Membership of $k$ in $B_{xot}$ is a position mark, membership of $j$ is a mask on $o,j$, and the coloured arc $j\to k$ is a mask on $u',j$. Moving glue gives positive mass with the desired bit. Each of the two sets of path completions then has size at least $\gamma n$, so choose $i,l$ independently from their respective sets.

Insert $H(i,v')=1$ by the cut of $H$ in $i,l$ at the fixed other variables, since $l\mapsto v'$ is injective. Next insert $H(e,u)=1$ with $x,o,t,k,i$ fixed, varying $j,l$. The labels $e$ and symbols $u$ vary injectively in $l,j$, respectively. All the previous tests split except for the coloured arc $j\to k$, which at fixed $k,x$ is just a condition on $j$. In particular $H(i,v')$ is a condition on $l$. Both insertions retain positive mass. We may now forget the auxiliary classes, arc restrictions except the bits and colours of (5), and the lower bounds on completion counts. Do **not** require $H(d,u')$ yet.

## 5. Inserting the remaining bits

We give all the positions and masks since changes in the order of these insertions can leave a test depending on all three free variables. For each row of the table use [moving glue §§1,3](moving-glue.md) on the indicated Latin position with the indicated independent test. A mask may see the position, or one input of the position together with the test. The changes of variables are injective in both directions on the relevant partial domains, including the old position marks. Four frozen variables and the new three variables use the original denominator $n^7$.

| Bit imposed | Frozen | Position and output | Test |
|---|---|---|---|
| $F(r',i)=0$ | $x,t,j,k$ | $(o,v')\mapsto r'=T_o v'$ | $i$ |
| $F(y,e)=1$ | $x,t,k,i$ | $(o,u)\mapsto y=T_o u$ | $e$ |
| $F(r',d)=1$ | $x,o,t,k$ | $(i,j)\mapsto d=M_{P_i T_o P_j x}x$ | $l$ reindexed by $r'=T_l t$ |
| $F(Q,i)=1$ | $x,o,t,l$ | $(j,k)\mapsto Q=T_k P_j x$ | $i$ |
| $H(d,u')=1$ | $x,t,j,l$ | $(o,i)\mapsto d=M_{P_i T_o P_j x}x$ | $k$ reindexed by $u'=P_k x$ |
| $F(a,k)=1$ | $x,o,t,j$ | $(i,v')\mapsto a=T_i v'$ | $k$ |

* In the first row $l=M_t r'$ is a position variable and $v=P_o T_i t$ uses $o,i$. The condition $H(i,v')$ is a mask on $v',i$. By the flip at $t$ we may now retain $F(r,l)=1$, since $t,i,l$ leave at most $n^4$ choices. There is no longer any need to impose this redundant test separately, though it too is an allowed mask in the subsequent rows.
* In the second row $j=M_u x$, $y'=T_o u'$, $z'=P_e x$ and $l=M_{z'}y'$ depends on $o,e$. The first rectangle is specified on the position, and the second on $o,e$. The cross $H(e,u)$ uses $u,e$. Both $F(r',i)$ and $H(i,v')$ use $o,e$. The three colours use only $o,u$ at fixed $k$.
* In the third row $d$ is injective in $i$ for fixed $j$ by Latin uniqueness at $y$, and injective in $j$ at fixed $i$ by the successive partial injections. The first path is on the position. The second path depends on $l$, with $H(i,v')$ and $F(r',i)$ using $i,l$. Both $F(y,e)$ and $H(e,u)$ use $j,l$. All three colour tests depend on $j$ at most.
* In the fourth row the two rectangles use $j,i$ and $k$, respectively. The tests $F(r',d)$ and $H(d,t)$ use $j,i$, while $F(y,e),H(e,u)$ use $j,k$. The colours are position marks. The absence of $H(d,u')$ from the conditions so far is essential here.
* In the fifth row $d$ is injective also in $o$ at fixed $i$, since $u$ is fixed. The first rectangle is on $o,i$, the second on $o,k$ since $r'=T_l t$ is fixed. The test $F(Q,i)$ uses $k,i$, $F(r',d)$ uses the position and $F(y,e)$ uses $o,k$. The colours are on $o,k$ at fixed $j$. The other tests use only the indicated masks.
* In the last row $y,d,r,v$ depend at most on $i$ and $r',l$ on $v'$. The second rectangle and $F(y,e)$ use $v',k$. Both $H(d,u')$ and $F(Q,i)$ use $i,k$. The position includes $H(i,v'),F(r',d)$ and $F(r',i)=0$. The colours depend at most on $k$.

For a reindexed test use the image of the injection, with the old test variable recovered on it, extending by zero elsewhere. All boundedly many frozen parameters can be handled by averaging and choosing a contrary sequence of fibres if any insertion fails. This completes the count of (4)–(5).


## 6. The incompatible scalar signs

By the cut comparison of the two single crosses on a label pair, hypothesis 1 gives
$$
                g(T_b t,P_s p)=-g(T_s t,P_b p)                   \tag{6}
$$
apart from $o(n^4)$ choices of $b,s\in S,t,p$ with both labels incident to both vertices. Use $w=P_j y'$, $L=P_l r$, $Q'=T_o w$. The following three extra incidences hold outside $o(n^7)$ records,
$$
                        H(o,w)=F(a,o)=H(l,w)=1.                  \tag{7}
$$
Use the flips at $y'$ with $j,o$ and at $v'$ with $i,o$ for the first two, by $H(j,u')=F(r',i)=0$. For the last, $H(e,u)=1$ gives $H(j,z')=0$ at $x$, then flip at $y'$ with $j,l$. The loads of these flips are detailed below.

Define
$$
   C_d=g(T_d t,z'),\qquad C_e=g(T_e t,z),\qquad
   A=g(T_j v,z'),\qquad B=g(T_k v',z).
$$
By (6) at $x,t,d,e$ we have $C_d=-C_e$. Along the two paths compute
$$
\begin{split}
 C_d &=g(y',P_d r')=-g(T_d u',v')=-B,\\
 C_e &=-g(r,P_e y)=-g(T_e u,v)=-A .                               \tag{8}
\end{split}
$$
Here the middle change of sign in the first row is (6) at $r',u',o,d$. The initial minus in the second row is (6) at $y,t,i,e$. Every other comparison in (8) uses (2). Thus $A=-B$. On the other hand
$$
\begin{split}
 A &=g(T_l w,v)=-g(Q',L),\\
 B &=g(y,P_k a)=-g(Q,P_o a)=-g(r',P_i Q)=-g(Q,L).                 \tag{9}
\end{split}
$$
The two minus signs come from (6) at $r,w,o,l$ and $a,u,k,o$. To make the remaining substitutions explicit, the following table gives the arguments $a,s,t,p,b,c$ of (1) and the testing row of (2) in their order of use. Letters in the table have the values from (4)–(7).

| Comparison | Outer row | Inner label | Inner symbol | Inner row | Outer label | Outer symbol | Test row |
|---|---|---|---|---|---|---|---|
| (8) first | $T_d t$ | $d$ | $t$ | $r'$ | $l$ | $P_d r'$ | $y'$ |
| (8) first | $T_d u'$ | $d$ | $u'$ | $x$ | $k$ | $z$ | $T_k v'$ |
| (8) second | $T_e u$ | $e$ | $u$ | $y$ | $o$ | $P_e y$ | $r$ |
| (8) second | $T_e u$ | $e$ | $u$ | $x$ | $j$ | $z'$ | $T_j v$ |
| (9) first | $T_l w$ | $l$ | $w$ | $y'$ | $j$ | $z'$ | $T_j v$ |
| (9) second | $T_k v'$ | $k$ | $v'$ | $a$ | $i$ | $P_k a$ | $y$ |
| (9) second | $r'$ | $o$ | $v'$ | $a$ | $i$ | $P_o a$ | $Q$ |
| (9) second | $r'$ | $l$ | $t$ | $r$ | $i$ | $L$ | $Q$ |

Finally $Q',Q$ are two row outputs at the **same** hole $(j,u')$ with internal labels $o,k$ respectively. The triangles are
$$
 (Q',o,w),(y',j,w),(y',o,u'),\qquad
 (Q,k,u),(x,j,u),(x,k,u').
$$
Since $\chi_j(o)=\chi_j(k)$, (3) gives $g(Q',L)=g(Q,L)$, hence $A=B$. This contradicts (8) on the positive mass from §§3–5.

## 7. Error denominators

The following lists of variables on the configuration law have masses at most their full product masses,
$$
      (x,t,d,e),\qquad (x,t,d,k,o,l),\qquad
      (x,t,e,j,o,i),\qquad (x,t,i,j,k,l,o).
$$
For the first specify $o,j,k$ additionally, recovering $i,l$ from $z=P_d x,z'=P_e x$ and $y,y'$. For the next two specify $j$ or $k$ respectively. In (8) use the second law for the first line and the third for the second. In (9) use the last law. In each row of the table the two labels are distinct formal slots of this law. With the labels of the law fixed, the inner symbol and the test row are injective images of $x,t$ in some order, taking each input separately. For instance in row seven they are $v'=P_o T_l t$ and $Q=T_k P_j x$. The inner symbol and two labels recover all three cells of the triangle. Thus missing outer pairs can be required by the ordinary flips with total error $o(n^7)$, since an offending angle recovers its third cell. Each application of (2) has the claimed load. Likewise in the scalar swaps the two tested vertices are separate injective images of $x,t$. The first two flips of (7) follow by the last law, the flip at $x,j,e$ by the third, and the final one at $y',j,l$ by the last. Coincidences among distinct formal slots of any law used in a test cost $O(1/n)$ in that law.

In the last two triangles the labels and $u'$ recover the three cells separately and $u'$ is an injective image of $x$ at fixed $k$. The five indices $j,u',o,k,L$ used in (3) leave at most $n^2$ choices, since $x=T_k u'$ and given $i,l$ one gets $r=T_l L$ and $t=P_i r$. In particular the test at $L$ is not being inferred from a mean error at an uncontrolled dependent coordinate. This proves §1.


## 8. Finite accounting

[DATA] [Dependency checks](check_coloured_paths.py) model partial Latin uniqueness by allowing any two slots in a cell to determine the third. For all seven insertions in §§4–5 the script checks recovery of the original free slots, the three partial injections of the new Latin position, the test reindexing and containment of each existing cell and predicate in an allowed pair of axes. It checked 194 such masks and 55 masks for the two cuts. In particular putting $H(d,u')$ before the fourth insertion of §5 fails this dependency test. The negative control is specific to the indicated parametrization. There are 18 load certificates for swaps, triangle comparisons, flips and the final colour test. Each of the 14 sign coordinates occurs twice with five negations overall. The first dependency test run guessed the wrong three auxiliary slots at the swap on $r',u',o,d$. The correct slots $j,k,l$ agree with §7. This checks finite identities and recoveries only. The positive lower counts, cut estimates and moving-glue implications are hand arguments.
