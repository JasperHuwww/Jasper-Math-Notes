# Two thresholds at the middle cell

[JOINT PROOF, provisional, with an exact scalar certificate] This strengthens the label-square result of [cycle surplus §5](cycle-surplus.md) using [centre split (2)](../centre-split.md) on three lists. The extra ingredient is a bound for omitted arcs with a charge at each end. It is local to one matching. In particular we need no independence of the two opposite cells and no concentration of their omitted degrees.

## 1. Statement

Use the half regime of [half cap §7](../half-cap.md), with $N=o(n^3)$. Fix any $S\subseteq Y$ of density $\rho\ge\rho_0>0$. Use the uniform law on the full list $\mathcal M$ of triangles
$$
     \tau=((a,s,t),(r,b,t),(r,s,c')), \qquad s,b\in S,\qquad
                  F(a,b)=G(a,c')=H(b,c')=0 .
$$
Use $Q_\tau=(2/n)\sum_{p\in A_b}g(a,P_b p)g(p,c')$ on the original host and take the occupied sign $K_+$ at output $Y$. Put
$$
      c=12/35,\qquad A=13/10,\qquad h_0=87/4000 .
$$
For any sublist $\mathcal L$ of fraction $p$ put $w=1-p$. At each actual cell $e$ with label in $S$ let $x_e$ be the number of omitted occurrences with middle cell $e$, divided by $\rho n/4$. For an occurrence with that middle cell let
$$
     v_\tau=\tfrac12(1_{\{x_e\ge1/5\}}+1_{\{x_e\ge2/5\}}).
$$
Then
$$
 \boxed{\quad
   \mathbb E_{\mathcal M}1_{\mathcal L}(3+v_\tau)
                         (3 Q_\tau/\rho-c)+768 K_+/\rho^3
        \ \ge\ 9/28000+(467/70)(p-3/4)-o(1).\quad}               \tag{1}
$$
In particular
$$
 \boxed{\quad
 \Pr_{\mathcal M}[Q_\tau\le4\rho/35]
   \le \frac34-\frac9{186800}+\frac{53760}{467}\frac{K_+}{\rho^3}+o(1).
 \quad}                                                         \tag{2}
$$
For (2) apply (1) to precisely the low scores. If at least three quarters have these low scores then $K_+\ge (9/21504000)\rho^3-o(1)$. At $K_+=o(1)$ both the old threshold $5003\rho/45000$ and the guaranteed excess $1/200000$ improve. A three-quarter list need not itself have low scores for (1).

## 2. Three cycle bounds

Put $D_*=\rho n/2$. In each orientation, symbol or row, use the matching arcs of [cycle surplus §5.1](cycle-surplus.md). Every occurrence has the same start $(r,b,t)$ in both orientations. The end is $(a,s,t)$ in the symbol orientation and $(r,s,c')$ in the row orientation. Use the actual lists throughout. For each arc matrix $T$ of $\mathcal M$ write $B$ for the omitted arcs and $L=T-B$.

Both orientations have $n$ matchings. All but $o(n)$ in each have order $m=D_*+o(n)$ and full cut error $o(n^2)$ from $1/2$, uniformly on the good matchings. The discarded angle errors and these cut estimates are exactly those in cycle surplus §5.1. In particular $|\mathcal M|=nD_*^2/2+o(n^3)$. In a good matching use $2/m^2$ per arc and $8/m^3$ per ordered cycle. For vertex functions use the uniform vertex law. Write
$$
 x_i=2\deg_B^+(i)/m,\quad y_i=2\deg_B^-(i)/m,\quad
 w'=\mathbb E x,\qquad H^{\rm loc}=\mathbb E xy .
$$
Here $w'$ denotes one number for the matching. We use $x_e$ of §1 to make **all threshold decisions**, even if many values are close to a threshold. The local $x_i$ differs by $o(1)$ uniformly, so membership places it within $o(1)$ of the corresponding closed interval. The full normalized outdegrees and indegrees differ from one by $o(1)$ in mean absolute value, by the cut estimate. Thus distances of $x_i,y_i$ from $[0,1]$ have mean $o(1)$.

Use angle brackets for the average over the two orientations and all matchings, giving exceptional matchings weight zero with the original denominator. We have $\langle w'\rangle=w+o(1)$. Write $H_*=\langle H^{\rm loc}\rangle$. In these units every sublist $\mathcal J$ satisfies
$$
 \mathbb E_{\mathcal M}1_{\mathcal J}(3Q_\tau/\rho)
        +192 K_+/\rho^3 \ \ge\ \langle C(\mathcal J)\rangle-o(1) , \tag{3}
$$
where $C$ denotes the normalized ordered cycle count. Indeed in [centre split (2)](../centre-split.md) the two unnormalized cycle sums together are $2nD_*^3\langle C\rangle/8+o(n^4)$. Multiply that inequality by $3n^3/(\rho|\mathcal M|)$. Changing $m$ to $D_*$ after forming the normalized counts costs $o(1)$.

First take the full retained list. The expansion $LLL=TTT-3BTT+3BBT-BBB$ in cyclic notation and $BBB\le BBT$ give $C(\mathcal L)\ge 1-3w'+2H^{\rm loc}-o(1)$. Replace full arcs by $1/2$ one by one after fixing the third index. Consequently
$$
 \mathbb E_{\mathcal M}1_{\mathcal L}(3Q_\tau/\rho-c)+192 K_+/\rho^3
      \ge 1-3w-cp+2H_*-o(1).                                     \tag{4}
$$

Now let $U,V$ be the sets of vertices passing the lower and upper thresholds respectively, with fractions $r,s$ inside the given matching, $0\le s\le r\le1$. In the local calculation $r,s$ are fractions, independent of the notation for the triangle. Set $b_U=2|B\cap U^2|/m^2$, and define $b_V$ likewise. Use (3) on the retained arcs **starting** in $U$, and then in $V$. Both lists are common to the orientations. The cycle count for the first is at least $(r^3-3r b_U)_+-o(1)$ by counting full cycles inside $U$ and subtracting the three possible omitted arcs. Its retained arc mass is $r-\mathbb E 1_U x+o(1)$, including arcs ending outside $U$.

Put $f=(3/2)\min(r,1/2)$ and $g=(3/2)\min(s,1/2)$ locally. Half the first positive part is at least $f(r^2/3-b_U)$, including when $r=0$. Define
$$
 J=\frac{fr^2+gs^2}{3}-f b_U-g b_V
          -\frac c2(r+s)+ c\,\mathbb E x(1_U+1_V)/2 .
$$
Averaging the two inequalities gives
$$
 \mathbb E_{\mathcal M}1_{\mathcal L}v_\tau(3Q_\tau/\rho-c)
       +192 K_+/\rho^3\ge\langle J\rangle-o(1).                  \tag{5}
$$
The local estimate proved below is
$$
                  J+6H^{\rm loc}+A(1/4-w')\ge h_0-o(1).          \tag{6}
$$
Add (5) to three copies of (4). The two-step path terms cancel. The right side becomes $3(1-3w-cp)+h_0+A(w-1/4)-o(1)$, proving (1).


## 3. Charging an omitted arc

Write $a=1/5$, $b=2/5$, $z=r-s$, $E=A-c$. Use three classes $0,1,2$ given by $U^c,U\setminus V,V$. Choose a number
$$
          D\in\{0,(6a-f)/2,6a-f\}
$$
separately in each matching. Put the start prices $d_i$ equal to $0,D,E$ in the three classes. These are bounded by $6a$. Define
$$
 R_{ij}=d_i+f1_U(i)1_U(j)+g1_V(i)1_V(j).
$$
The exact identity
$$
 \begin{split}
  J+6H^{\rm loc}+A(1/4-w')
  ={}&P_0-\mathbb E_i (A-c(1_U(i)+1_V(i))/2-d_i)x_i\\
   &-\frac{2}{m^2}\sum_{ij} B_{ij}(R_{ij}-6x_j),\\
       P_0={}&(fr^2+gs^2)/3-c(r+s)/2+A/4
 \end{split}                                                     \tag{7}
$$
uses $6H^{\rm loc}=(2/m^2)\sum B_{ij}6x_j$. In the last sum take positive parts, enlarge $B$ to $T$, and replace $2T$ by one. This costs $o(1)$ because on each start class the positive part is a bounded function of the end alone. The bound is uniform even though the partition was computed from $B$.

For an end $j$ in class $l$ the combined loss is now at most the maximum, on its closed $x$ interval, of the convex function
$$
      (A-cl/2-d_j)x+\mathbb E_i (R_{ij}-6x)_+ .
$$
Clamping to these intervals costs $o(1)$ in mean by §2 and bounded Lipschitz constants. At the endpoints one obtains the following three bounds.
$$
 \begin{array}{ll}
 L_0=\max\{zD+sE,\ Aa\},\\
 L_1=\max\{a(A-c/2-D)+s(E+f-6a)_+,\ b(A-c/2-D)\},\\
 L_2=s(E+f+g-6b)_+ .
 \end{array}                                                     \tag{8}
$$
Indeed $D+f\le 6a$, $E+f\le6b$, and the linear coefficient for the high class is zero. Only the high start can have a positive part at the left endpoint in either nonzero class. It remains to check
$$
 \max_D\{P_0-(1-r)L_0-zL_1-sL_2\}\ \ge\ h_0
                       \qquad(0\le s\le r\le1).                  \tag{9}
$$
This is where using two price levels in addition to the zero price matters. The proof never uses an upper bound by the product of **global** class fractions for the arc mass between two classes.

## 4. Checking (9) on a continuum

[EXACT CERTIFICATE] The first part of [check_cycle_transport.py](check_cycle_transport.py) supplies a reproducible rational proof. Split the triangle by $r,s=1/2$ and a diagonal of the remaining square as in the function certificate. On each closed piece $f,g$ are affine. For any one of the three allowed choices of $D$, take both alternatives in $L_0$, the three alternatives in $L_1$ after expanding the positive part, and both in $L_2$. This gives twelve polynomials of total degree at most three after subtracting $h_0$. Each must be nonnegative for the chosen $D$ to certify the piece.

For clarity the verification rule for a subtriangle with vertices $i,j,k$ is as follows. Express the cubic $P$ in barycentric coordinates, homogenizing to degree three, and write $B_{uvw}$ for its symmetric trilinear coefficients, so $P(\sum t_i i)=\sum_{u,v,w}B_{uvw}t_ut_vt_w$ with ordered triples. The corner values are $B_{iii}=P(i)$. For distinct $i,j$ the edge values satisfy
$$
 18 B_{iij}=54P((2i+j)/3)-27P((i+2j)/3)-15P(i)+6P(j).
$$
Finally $36 B_{ijk}=6(27P((i+j+k)/3)-\sum_u P(u))-\sum_{u\ne v}18B_{uuv}$. These formulas follow by expanding at the indicated points. Nonnegative coefficients suffice everywhere in the closed triangle. If none of the three choices passes all twelve tests, subdivide into four at the edge midpoints and repeat.

The certificate ends after 58 leaves, with largest vertex denominator 128. Choices $0,(6a-f)/2,6a-f$ certify 23, 16 and 19 leaves respectively. All evaluations are integers after multiplication by $(3\cdot28000\cdot\mathrm{den})^3$, with $\mathrm{den}$ the vertex denominator. The divisions in branches are exact since the point coordinates in these units are multiples of 28000 and the scale is divisible by $3\cdot28000$. The covering follows by recursive subdivision and is also checked by adding the relative areas. This proves (9) and hence (6).

## 5. Multiplicity and limitations

Suppose $K_+=o(1)$ and retain any $\mathcal R$ of at least three quarters of $\mathcal M$. At least $(9/186800-o(1))|\mathcal M|$ retained occurrences have $Q_\tau>4\rho/35$. On a positive proportion of those, $D_4m_{\mathcal R}\ge c_0>0$ by [cycle surplus §3](cycle-surplus.md), with $m_{\mathcal R}$ computed **after** deletion. Under either [sublist centres (1)](sublist-centres.md) on $\mathcal R$ or [arm energy §5](arm-energy.md), for any fixed $C>0$ a positive proportion satisfies all three inequalities
$$
      Q_\tau>4\rho/35,\qquad D_4m_{\mathcal R}\ge c_0,\qquad
                  m_{\mathcal R}>C v_*^{\rho_0^2/609}.           \tag{10}
$$
Indeed $(2.82\cdot35/4)^2=608.855625<609$. Without either added hypothesis the alternative of arm energy §5 still applies to the low-multiplicity part if (10) fails. This gives no unconditional polynomial tail after arbitrary quarter deletion. An arbitrary two-cell mark need not give the same lists in (5) after transposition. The missing centre and the strict half gap remain separate.


## 6. Additional checks

[DATA] The second part of [the script](check_cycle_transport.py), seed 1157421, used 1,034 normalized tables including all binary matrices up through order three. It computes the three cycle counts directly, checks the identity (7), evaluates losses separately by class and compares with the integer polynomial implementation at each of the 3,102 price choices. There were 351 tables with all classes present and 180 exact vertex threshold equalities. On 42 paired grids with row and column matchings the retained arc masses and vertex counts agreed in aggregate for each of the three lists, while the two indegrees differed at 1,562 entries. A first version of the additional test used an integer zero for an empty positive part and introduced a floating division by the order. The corrected test keeps rational zeros and checks the resulting types. The cubic certificate uses integer arithmetic independently of those tests. The passage from actual Latin tables to the estimates with vanishing errors is a hand argument.

