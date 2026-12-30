# Completing the two paths with a third free input

[PROOF, provisional hand proof] The extra positive incidence is the one used before the last comparison in p1157 [real routes §§1–3](../real-routes.md). We insert it on the **other** family of two paths in [coloured paths §§2–7](coloured-paths.md). The change of variables below makes both obstructing masks into valid faces for [moving glue §4](moving-glue.md). The result removes the rate and the two auxiliary graph conditions of [finite options (2)](../finite-options.md).

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square in the half regime, with $|E|=(1/2+o(1))n^2$ and $N=o(n^3)$ four-edge sets on at most seven points. Denote the shadows by $F,G,H$ on $XY,XZ,YZ$, and put $g=2G-1$. Write $P_b p=z,\ T_b z=p,\ M_z p=b$ for $(p,b,z)\in E$. Take any $S\subseteq Y$ of density at least a fixed $\rho_0>0$. Use triangles
$$
     (a_0,s,t_0),\quad (x_0,b,t_0),\quad (x_0,s,c_0),
           \qquad b,s\in S,\quad F(a_0,b)=G(a_0,c_0)=H(b,c_0)=0.
$$
Write $A_b=\operatorname{dom} P_b$. Then
$$
 \boxed{\quad\liminf_n\ \inf_{|S|\ge\rho_0 n}\Delta_S>0,
   \qquad
   \Delta_S=n^{-4}\sum_{\text{triangles}}\sum_{p\in A_b}
            1_{\{g(p,c_0)\ne g(a_0,P_b p)\}} .\quad}              \tag{1}
$$
This is the **unmasked** discrepancy, with no test of the internal label at the extra edge. No assumption on the unsigned reversal count is needed. The statement applies in each orientation.

Suppose $\Delta_S=o(1)$ along a subsequence. We have the two rules
$$
 \begin{split}
 &g(p,c_0)=g(a_0,P_b p) \qquad(p\in A_b),\\
 &g(T_b t,P_s p)=-g(T_s t,P_b p)
       \qquad(p\in A_b\cap A_s,\ t\in\operatorname{im}P_b\cap\operatorname{im}P_s)
 \end{split}                                                       \tag{2}
$$
with $o(n^4)$ errors each for $b,s\in S$. To see the second rule directly, put $x_0=T_b t,a_0=T_s t$. Outside the usual angular exceptions, exactly one of $(x_0,s),(a_0,b)$ is real. Use the order with $(x_0,s)$ real, and $c_0=P_s x_0$. The other two outer pairs are holes by the flips at $s,x_0$. The first rule and the flip at $s$ on $p,x_0$ give the second. Each bad angle costs at most $O(n)$ completions, and the same is true of repetitions within a tested angle on this scale. This is the unsigned comparison of [square synchronization §1](../square-synchronization.md).

## 2. Choosing the two paths

Use capital letters $Y_1,R,U,V,Z_1$ for $y',r',u',v',z'$ of coloured paths. To simplify the strings below use $Y,Z$ for $Y_1,Z_1$ inside the cell lists and in variable formulas. The names $c,Q$ in this note are respectively $Q,L$ in coloured paths. A string of three names in row, label, symbol order denotes a real cell. Take the positive count of [coloured paths (4)–(5)](coloured-paths.md) with one colour. Its seven free variables are $x,t,j,k,o,i,l$. The paths are
$$
 \begin{array}{llllll}
   xju & you & yiz & xdz & rit & rov \\
   xkU & YoU & YlZ & xeZ & Rlt & RoV .
 \end{array}                                                       \tag{3}
$$
All $j,k,o,i,l,d,e$ are in $S$. We have the following additional tests:
$$
 \begin{array}{l}
  F(x,o)=H(o,t)=H(d,t)=H(e,t)=H(j,v)=H(k,V)=1,\\
  F(Y,j)=H(i,V)=H(e,u)=H(d,U)=1,\qquad H(j,U)=F(R,i)=0,\\
  H(k,u)=F(r,l)=F(y,e)=F(R,d)=F(c,i)=F(a,k)=1,
        \qquad c=T_k u,\quad a=T_i V .
 \end{array}                                                       \tag{4}
$$
Use $Q=P_l r$. The extra three tests $H(o,w)=F(a,o)=H(l,w)=1$ with $w=P_j Y$ follow outside $o(n^7)$ errors by [coloured paths (7)](coloured-paths.md). They can be imposed after the insertion below.

We claim that there are $\Omega(n^7)$ choices retaining (3)–(4) with
$$
                              H(j,Q)=1 .                          \tag{5}
$$
At fixed $x,o,t,k$ the direct position $(r,l)\mapsto Q$ and test $j$ would leave the factor $F(R,d)$ depending on all three. Instead **freeze $c,k,t$** and use three inputs $o,z,R$ with test $j$. For clarity the full decoding is
$$
 \begin{array}{lll}
  u=P_k c,& y=T_o u, & i=M_z y,\\
  r=T_i t,& l=M_t R,& Q=P_l r,\\
  v=P_o r,& V=P_o R,& a=T_i V,\\
  x=T_j u,& d=M_z x,& U=P_k x,\\
  Y=T_o U,& Z=P_l Y,& e=M_Z x .
 \end{array}                                                       \tag{6}
$$
Undefined expressions reject the choice. Thus the original seven free variables and the new seven determine one another on the actual records, using $c=T_kP_j x,\ z=P_iT_oP_j x,\ R=T_l t$ for the forward map. Conversely every accepted choice in (6) yields (3) by these very equations. There is no assumption of independence after imposing the tests.

The output of the position is
$$
                   Q=P_{M_t R}\,T_{M_z T_o P_k c}\,t.
$$
It is injective separately in each of $o,z,R$ with the other two fixed. For $o$ the successive partial injections are $o\mapsto y\mapsto i\mapsto r\mapsto Q$, for $z$ they are $z\mapsto i\mapsto r\mapsto Q$, and for $R$ they are $R\mapsto l\mapsto Q$. Thus even after any position restrictions, each output atom conditional on **any two inputs** is at most $1/n$ in the full counting law.

All of (6) down to $a$ and their tests independent of $j$ may be imposed on the position, including $o,i,l\in S$, $H(o,t),H(k,V),H(i,V),1-F(R,i),F(c,i),F(a,k)$. Here is the rest of the decoding and all remaining tests, grouped by the input omitted from their mask.

| Inputs with $j$ | Computations and conditions |
|---|---|
| $z,R$ | $x=T_j u,\ d=M_z x,\ U=P_k x$, $j,d\in S$, $H(d,t)=H(d,U)=F(R,d)=1$, $H(j,U)=0$ |
| $o,R$ | $x=T_j u,\ U=P_k x,\ Y=T_o U,\ Z=P_l Y,\ e=M_Z x$, $e\in S$, $F(x,o)=H(e,t)=F(Y,j)=H(e,u)=F(y,e)=1$ |
| $o,z$ | $H(j,v)=1$ with $v=P_o T_{M_z T_o u}t$ |

Repeated computations give identical values by uniqueness. The tests $H(k,u)$ and $F(r,l)$ are automatic on the indicated domains. The colour conditions could also be kept as masks on $j,o$ at fixed $k$. Thus these are precisely the pair-subset masks of [moving glue §4](moving-glue.md), using the part order with generated symbol $Q$ and label test $j$. That result, including §3 for the positive direction of insertion, gives (5) on positive mass. In detail the positive full count of (3)–(4) gives a positive fraction of frozen triples with uniformly positive four-coordinate mass. Failure of the insertion in the total denominator would select a sequence of such fibres with inserted mass tending to zero, contrary to moving glue.

## 3. Closing the sign chain

Put $D=T_d t,\ E_1=T_e t,\ J=T_j v,\ K=T_k V,\ q=T_o w,\ I=T_j Q$. Use the following other names:
$$
       m=T_e u,\quad b_1=T_d U,\quad h_1=T_l w,\quad
       D_1=P_d R,\quad L_1=P_e y,\quad N_1=P_k a,\quad
       A=P_o a,\quad P=P_i c .
$$
The sign chain below uses $g$ on the displayed row and symbol. Each arrow indicates equality or negation between the two adjacent entries:
$$
 \begin{split}
 (D,Z)&\ \xrightarrow{-}\ (E_1,z)
      \ \xrightarrow{-}\ (r,L_1)
      \ \xrightarrow{+}\ (m,v)
      \ \xrightarrow{+}\ (J,Z)
      \ \xrightarrow{+}\ (h_1,v)
      \ \xrightarrow{-}\ (q,Q)\\
 &\ \xrightarrow{+}\ (I,U)
      \ \xrightarrow{+}\ (c,Q)
      \ \xrightarrow{+}\ (R,P)
      \ \xrightarrow{+}\ (c,A)
      \ \xrightarrow{-}\ (y,N_1)
      \ \xrightarrow{+}\ (K,z)\\
 &\ \xrightarrow{+}\ (b_1,V)
      \ \xrightarrow{-}\ (Y,D_1)
      \ \xrightarrow{+}\ (D,Z).
 \end{split}                                                       \tag{7}
$$
The five negative steps apply the second rule of (2) to $de,ei,lo,ko,od$ meeting at $(x,t),(y,t),(r,w),(a,u),(R,U)$ respectively. The positive steps use the first rule on a middle edge, an internal label and a testing row. In order these are
$$
       (you,e,r),\ (xju,e,J),\ (Yjw,l,J),\
       (Yjw,o,I),\ (xju,k,I),\ (rit,l,c),\ (aiV,o,c),\
       (aiV,k,y),\ (xkU,d,K),\ (Rlt,d,Y).
$$
In particular the two formerly colour-dependent steps through $(I,U)$ use the triangles with common hole $(j,U)$ and test edge $(I,j,Q)$ from (5). They give $g(q,Q)=g(I,U)=g(c,Q)$ directly.

The error bounds for the old steps are those of [coloured paths §7](coloured-paths.md). For the two new equalities, prescribing $j,U,o,k,Q$ leaves at most $n^2$ choices, since $x=T_k U$ and given $i,l$ we have $r=T_l Q,\ t=P_i r$. In the first new triangle $j,o,U$ determine the three cells and in the second $j,k,U$ do so. Each error with the test at $I$ fixes the respective three coordinates and $Q$, so has at most $n^3$ lifts. Each bad angle fixes the three triangle coordinates and has at most $n^4$ lifts. This is sufficient in the $n^7$ denominator. The old bounds still hold on the new subfamily. Hence a positive mass of records satisfies the whole chain. The odd number of sign changes is impossible, proving (1).

## 4. Consequences and limits

In [angular support §§5,7](angular-support.md) one may replace $N=o(n^{5/2})$ by $N=o(n^3)$ throughout for a square with $K(S)=o(1)$. Indeed (1) is the only use of that smaller count scale there. If $R=1+N/n^2$ is bounded, [weighted descent §6](../weighted-descent.md) already excludes such a square. Otherwise the trimmed list of angular support §7 is available and the estimates there work also when $R\log(2+R)\ge n$, in which case no tip is discarded. Likewise the input for [finite options (8)](../finite-options.md) now holds at this scale. On any contrary subsequence (1) gives a positive mass of tips in the occurrence law with a positive proportion of disagreements. If these all escape past every fixed multiple of $R$, pass to a positive sublist with $m/R\to\infty$ uniformly and apply [fresh flip (5)](../fresh-flip.md) to their fixed disagreement sets and a uniform choice of representation. The first active test rules this out. This also supplies the common-tip input of [label blocks §7](label-blocks.md).

The new assertion does not by itself prove a positive lower bound for $K(S)$. In the case $K(S)=o(1)$ both tests may still be missing at almost every actual disagreement. In (7) the ten positive steps use unmasked agreement, which would require further incidences to be deduced from that case alone. There is no strict half-density gap claimed here.

## 5. Checks and the outstanding activations

[DATA] [Coordinate search](route_charts.py) produced the successful change of variables. [Direct certificate](check_three_input_paths.py) checks the explicit decoding in (6), the three separate inversions without the test, 33 face predicates, 49 upper-load certificates, five negative and ten positive transitions. It also checks that the original two-variable attempt fails on $F(R,d)$. The first two test failures were transcription errors in the code for $u=P_k c$ and the name of $T_o w$ in the imported cell list. After correcting these the certificate and the earlier seven insertions pass. The closed-chain calculation uses the encoded cells and Latin uniqueness. The positive-density and removal implications remain hand arguments.

To use just $K(S)=o(1)$ in (7), the active tests of [adaptive triangles §7](../adaptive-triangles.md) would allow either of the following extra incidences at each positive transition. An entry with a row first denotes an $F$ test, an entry with a label first an $H$ test.

| Middle cell and internal label | First | Second |
|---|---|---|
| $you,e$ | $re$ | $ev$ |
| $xju,e$ | $Je$ | $ev$ |
| $Yjw,l$ | $Jl$ | $lv$ |
| $Yjw,o$ | $Io$ | $oQ$ |
| $xju,k$ | $Ik$ | $kQ$ |
| $rit,l$ | $cl$ | $lP$ |
| $aiV,o$ | $co$ | $oP$ |
| $aiV,k$ | $yk$ | $kz$ |
| $xkU,d$ | $Kd$ | $dV$ |
| $Rlt,d$ | $Yd$ | $dZ$ |

[EXPLORATORY DATA] [Chart enumeration](route_tests.cpp) and [order search](route_order.py) test a restricted scheme. Start after $H(i,V)=H(e,u)=1,\ F(R,i)=0$ and the resulting $F(r,l)=1$. Allow the six required predicates $Rd,dU,ye,ak,ci,jQ$ and additional tests in the table to be inserted one at a time in any order. When $ci$ or $jQ$ is inserted the corresponding symbol $P$ or row $I$ becomes available. Use a seven-name basis recovered by pairwise Latin closure, with one endpoint of the desired bit among the basis names as test. The opposite endpoint must be determined by the six position coordinates. A coordinate can be omitted from a face when the other five and the output recover it without using the test. Each previously required cell or predicate must lie in the Latin closure of one allowed face or of the position. The program keeps maximal allowed masks, representing necessary syntactic checks for this scheme. Each successful chart would still need scrutiny of the actual decoder and its faces.

For the fully specified chain with no rearrangement, 207,475 seven-name bases pass Latin closure. Allowing the specified rearrangements, the best syntactic score is three of the ten comparisons, with four maximal choices found. This is not an impossibility proof for other changes of variables, simultaneous insertions, other chains or indirect implications of the host. A shortfall in this search has no bearing on the proof of (1).
