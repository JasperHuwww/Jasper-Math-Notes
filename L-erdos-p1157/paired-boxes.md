# Tests on two independently chosen cells at the aligned endpoint

[PROOF, provisional hand proof] The cut graph on the two label halves has density one half on every large rectangle up to vanishing cut error. After exposing a pair of cells through their **other** endpoints there is a further restriction. We use the four-variable box norm, and first prove a support statement which distinguishes zero from positive conditional density.

## 1. Statement

Use [block diagonal §6](block-diagonal.md) at the one-quarter endpoint. Thus $|E|=(1/2+o(1))n^2$, $N=O(n^2)$ and $D$ is a symmetric graph on labels with $\mathbb E DK_3=o(1)$ and density tending to $1/4$. We can retain just the crossing edges of $D$ and delete atypical vertices from it. Its two sides $I,J$ have sizes $(1/2+o(1))n$, and $D-1/2$ has vanishing normalized cut on $I\times J$. Up to $o(n^2)$ deleted actual cells we have a binary addition with label classes $I,J$. In particular the four half-size blocks have density $1/2+o(1)$ and all three shadow cuts within $o(n^2)$ of half by [half cap §7](half-cap.md). Throughout, denominators for individual free vertices are $n$, even in one block.

Take **any two different blocks** with distinct label parts. They have a common row part or a common symbol part. Exchanging the row and symbol axes as needed, write them as
$$
       (X_1,I,Z_0),\qquad (X_0,J,Z_0).
$$
Select arbitrary subsets of their cells $A,B$, each of size at least $\xi n^2$ for some fixed $\xi>0$. Use the coordinates $(a,t)$ for $A$, $(x,z)$ for $B$, and let $i=M_t a,\ k=M_z x$ be the labels determined by the two cells. These subsets need not meet any common symbol. In the case of transposition the roles of the letters are transposed throughout.

On a further subsequence of every subsequence there are four indicator functions $L_\nu$ on the four triples of coordinates, each omitting coordinate $\nu$ of $(a,t,x,z)$, for which
$$
 \begin{split}
  \mathbb E_{a,t,x,z} A(a,t)B(x,z)\prod_{\nu=1}^4 L_\nu &\ \gg 1,\\
  \mathbb E_{a,t,x,z} A(a,t)B(x,z)\prod_{\nu=1}^4 L_\nu\,D(i,k)
                                                  &=o(1).         \tag{1}
 \end{split}
$$
The positive bound in (1) can depend on the extraction. For a conclusion on the full sequence put
$$
      Q(a,t,x,z)=A(a,t)B(x,z)(2D(M_t a,M_z x)-1)
$$
with zero on undefined positions. For independent uniform pairs of values on the four axes, writing $y=(a,t,x,z)$ and $y^\epsilon=(y_1^{\epsilon_1},\ldots,y_4^{\epsilon_4})$, we have
$$
         \mathbb E_{y^0,y^1}
                 \prod_{\epsilon\in\{0,1\}^4} Q(y^\epsilon)
                                \gg 1.                            \tag{2}
$$
Thus the average product on the sixteen label pairs of two independent marked rectangles is positive at constant scale. The rectangles themselves need only be occupied on $A$ and $B$. The signs in (2) refer to the label graph. No equality of the label arrays is required. The estimate follows from (1) by four Cauchy–Schwarz steps, each doubling one variable after dropping its independent mask. The left side of (2) is the sixteenth power of the box norm. Repeated coordinates cost $O(1/n)$.

## 2. Supplying records with a prescribed row set

Set $R=\{x:\sum_z B(x,z)\ge \xi n/2\}$, so $|R|\ge\xi n/2$. We use the two-representation records
$$
 (a,i,t),(x,j,t),(x,i,v),\qquad
 (a,l,u),(p,j,u),(p,l,v),\qquad (p,i,w)                           \tag{3}
$$
of [comparison components §2](comparison-components.md) with $D(i,j)D(l,j)=1$ and the usual missing outer pairs at $(a,j,v)$. We require also
$$
                   A(a,t)A(a,u)=1,\qquad x,p\in R .
$$
There are $\Omega(n^4)$ such records with $g(p,v)=-g(x,w)$.

Indeed first count $A(a,t)$ with $x\in R$ and $(x,j,t)$ actual in the second block. At almost all $t\in Z_0$ the number of such $x$ is $|R|/2+o(n)$ by the local cut. At fixed $t$ the two lists of labels $i,j$ are injective, so imposing $D(i,j)=1$ keeps half the count up to $o(n^3)$ total error. Use [moving glue](ramsey/moving-glue.md) to impose $F(a,j)=0$ on $(t,i)\mapsto a=T_i t$ with test $j$, the masks being $D(i,j)$ and $1_{\{T_j t\in R\}}$. The position mark is $A(a,t)$. This gives positive mass, and the angle flip at $t$ then supplies $F(x,i)=1$ up to negligible error. The other two flips give the remaining holes. The own-list moment argument of [pair majority §4](pair-majority.md) and the $F(p,i)$ cut at the tip now give (3). The last discrepancy follows by the flip at $i$, leaving only $j$ free at fixed $x,p,i$.

## 3. A discrepancy on the second mark

At fixed $t,u,i$ write $R_i$ for the possible $j$ in these records. At the same $t,u$ take another index $o$ with partner row $a'=T_o t$ and second label $l'=M_u a'$. A positive fraction of the $n^4$ choices $\omega=(a,a',t,u)$ have
$$
             |R_i\cap R_o|\ge \delta n,\qquad
                   A(a,t)A(a,u)A(a',t)A(a',u)=1                 \tag{4}
$$
for fixed $\delta>0$. This follows by Cauchy over $t,u,j$ and the bijection of $i,o$ with the two rows on their domains. Let $\Omega$ be the family in (4), and put $K_\omega=J\cap D_i\cap D_l\cap D_o\cap D_{l'}$.

Apply [pair majority §3](pair-majority.md), which permits any positive sublist. For two indicator functions $U_\omega(y),V_\omega(z)$ we obtain
$$
 \begin{split}
 \mathbb E_{\omega\in\Omega}\mathbb E_{y,z}
  G(y,z)1_{M_z y\in K_\omega}|U_\omega(y)-V_\omega(z)|&=o(1),\\
 \mathbb E_{\omega\in\Omega}\frac1n\sum_{j\in R_i\cap R_o}
                         (1-U_\omega(T_j t))&=o(1).               \tag{5}
 \end{split}
$$
Here $G$ is the row-symbol shadow. We will use the separation there **restricted to $R$**. For some fixed $\gamma>0$ the proportion of $\omega$ with $U_\omega$ within $\gamma n$ disagreements on $R$ of a bounded list of sets tends to zero, even if the list depends on $t,u,o$. Indeed the strip argument in that proof for an approximant $U$ uses
$$
         \{k\in J:\ t,u\in B_k,\ D(o,k)D(l',k)=1,\ T_k t\in U\}.
$$
Intersect this strip with $T_k t\in R$. All the common records still supply its size lower bound up to the approximation and seed errors, and only the disagreement on $R$ contributes to the transport distance on the resulting strip. All estimates in [comparison components §§5–6](comparison-components.md) now use this smaller strip. The final triangle argument uses the surviving record edges to force both remaining neighbour tests. This proves the restricted assertion without requiring the indicator outside $R$ to be approximated.

Consequently
$$
          \mathbb E_{\omega\in\Omega}\mathbb E_{x,z}
                    B(x,z)|U_\omega(x)-V_\omega(z)|\gg 1 .       \tag{6}
$$
Otherwise, on a further subsequence, $U_\omega$ on $R$ is within $o(1)$ in normalized mean of
$$
            1_R(x)\frac{\sum_z B(x,z)V_\omega(z)}{\sum_z B(x,z)},
$$
with zero off $R$. The operator in this display has bounded normalized Hilbert–Schmidt norm since its kernel is bounded by $2/\xi$. Its unit-ball image has bounded covering numbers at each fixed radius by singular truncation and a Euclidean net. Threshold the approximants at $1/2$ and use Markov. This contradicts restricted separation.

## 4. Deleting three label tests and fixing the other row and symbol

With free coordinates $(a,a',t,u,x,z)$ write
$$
      W=1_{\omega\in\Omega} B(x,z)|U_\omega(x)-V_\omega(z)|.
$$
Use the four ordered tests $D(b,k)$ with $b=i,l,o,l'$ and $k=M_z x$. With no tests the mean of $W$ is bounded below by (4),(6). With all four tests it tends to zero by (5). These statements give the following conclusion **on a subsequence of every subsequence**. Take limits of all five successive means. At the first zero limit there is a positive previous limit. Call the corresponding test $D(b,k)$. Retain precisely the preceding tests and split the absolute difference in $W$ into its two orientations. Keep a positive orientation.

The label $b$ belongs to one corner of the $A$ rectangle. Relabel its row and symbol $a,t$ and freeze the other two coordinates $a',u$. There is a choice giving positive lower mass before the test and vanishing mass after it, by boundedness and averaging. At these frozen values the restriction $\omega\in\Omega$ depends just on $a,t$. In the chosen orientation the two extra factors depend on $(a,t,x)$ and $(a,t,z)$ respectively. Each preceding label test sees at most one of $a,t$, together with $x,z$. They are all allowed masks in (1). The domain $A(a,t)$ is already required by (4). This proves the subsequential version of (1). The two frozen coordinates never enter the choices of the two independent marked cells after this step.

For (2) no extraction is needed. A subsequence with box norm tending to zero would have a further subsequence satisfying (1), which is impossible. A quantitative form at fixed order follows as well. If the mean without tests is $d$ and the mean with all tests is $\varepsilon$, telescope by replacing each test in turn by $1/2$. After the same freezing and orientation split, one replacement costs at most $\|Q\|_{\Box^4}$ by Cauchy–Schwarz, including the factor $1/2$ from $D-1/2$. Hence
$$
                   d/16\le \varepsilon+4\|Q\|_{\Box^4}.           \tag{7}
$$
This avoids any comparison between a regularity error and a removal constant.

## 5. Scope

For either common-symbol choice of the two blocks, the proof permits interchanging their order. A common-row choice follows from the transposed argument. The marks may depend on the graph or the host at each order. In particular, if some such pair of positive-density marks has vanishing box norm for the lifted cross sign, the proposed one-quarter endpoint on that cut is impossible. The conclusion does not apply to a pair of blocks using the same label half.

The mask test in (1) is stronger in one respect than a correlation of unknown sign. On its positive set of two cells the label pair is almost always outside $D$. It need not give a new rectangle in the two label coordinates. In particular (1) and the original cut condition are on different probability spaces.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_paired_boxes.py) used 77 pairs of independent marked partial tables of orders two through five. The four choices of frozen corner gave 93,884 face decompositions. The signed products on 875,101 pairs of ordered rectangles were counted directly and by the sum-of-squares expansion on one doubled coordinate. All 308 replacement inequalities for (7) passed in integer arithmetic. These checks do not establish separation for the field of sets in §3.
