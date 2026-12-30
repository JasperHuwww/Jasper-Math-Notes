# Local intercalate triangles force monochromatic matched rectangles

[PROOF, provisional hand proof, for independent checking] This changes the hypothesis in [triangle moves](ramsey/triangle-moves.md) and [triangle threshold](ramsey/triangle-threshold.md). We use the two variable paths of the first note, the single helper acting into the transposed chart of the second, the common column of [triangle overlap](triangle-overlap.md) and the four faces of [three moves](three-moves.md). The swaps can all be imposed inside the counting kernels. No graph of pairs that interchange on almost all inputs is needed.

## 1. Statement

Consider **any** order-$m$ partial Latin table. Let $P_s$ interchange the vertices of each actual edge of the matching of label $s$. We compose from right to left, using partial maps only. At a row or column $t$, draw the simple graph $G_t$ on the $m$ labels with $i,j$ adjacent if $t$ belongs to an intercalate on those labels. Equivalently, for $i\ne j$ both paths $P_iP_j t,P_jP_i t$ exist and agree. An edge $ij$ of $G_t$ is also present at $P_i t$ and $P_j t$.

Let $\tau$ be the mean ordered triangle density of $G_t$ for a uniform **column** $t$:
$$
           \tau=\mathbb E_{t,b,i,a} G_t(b,i)G_t(b,a)G_t(i,a).     \tag{1}
$$
Every variable has the full uniform law, including unused vertices and labels. For fixed $\tau_0>0$ and palette size $q$, if $\tau\ge\tau_0$ then **every** $q$-colouring of the occupied cells gives $\Omega_{\tau_0,q}(m^3)$ monochromatic nontrivial matched rectangles in this projection for sufficiently large $m$. The row version follows by transposition.

In particular in any sequence with only $o(m^3)$ such rectangles in some fixed finite colouring,
$$
             4I/m^3\le1/2+o(1),                                  \tag{2}
$$
where $I$ is the number of intercalates. The same ordered mean bound holds on every fixed positive fraction of the labels. For an odd signing in just this projection such a colouring exists, by using its signs. The table may have arbitrary holes.

## 2. Two adjacent switches

For a helper letter $b$ write $B_b(x,v)=1$ on a row-column position if its actual letter forms an intercalate with $b$ at $x$. This event is the same at $v$. Define
$$
      T_b(x,u)=\mathbb E_v B_b(x,v)B_b(u,v).
$$
For fixed $b,i,k$ write $U=P_kP_i$ on either part. Define a zero-one kernel $L(x,w)$ on rows and columns as follows. There must be a letter $a$ at $(x,w)$ and $t=P_b x$ must exist. Impose precisely
$$
   G_t(b,i)G_t(b,a)G_t(i,a)=1,\qquad
   G_{P_i t}(b,k)G_{P_i t}(a,k)=1 .                              \tag{3}
$$
Thus $Ux$ exists, $P_b Ux=U P_b x$, $P_b P_a x=P_a P_b x$, and $P_a U t=U P_a t$. To check the first two claims move $b$ past $i$ and $k$. The first swap holds at $x$ by invariance along $b$. The second holds at $P_i x=P_b P_i t$, also by invariance along $b$. The last claim just moves $a$ along the word $i,k$ from $t$. All displayed products are actual on (3). Also
$$
           B_b(x,P_i x)=B_b(Ux,P_i x)=1.                           \tag{4}
$$
The second letter here is $k$ at the other endpoint of the second step, and the same intercalate applies there.

Put $g(x)=\mathbb E_w L(x,w)$, suppressing the fixed letters. Then
$$
                        \mathbb E_{b,i,k,x} g(x)\ge\tau^2.         \tag{5}
$$
Indeed, in an actual triangle at $t$ replace $w$ by $a$, $x$ by $t=P_b x$, then $t$ by the row $z=P_i t$. Each change is an injection for fixed other letters, with the reverse change defined on every contributing record. Let $F(z,b,a,i)$ indicate the first three tests in (3) at $t=P_i z$, taking zero if undefined. It has mean $\tau$. By invariance along $i$ it implies $G_z(b,i)G_z(a,i)=1$. Thus conditional on $z,b,a$ the mass of choices of $k$ passing the last two tests of (3) is at least $\mathbb E_i F(z,b,a,i)$. Cauchy gives (5). In particular we need no triangle test at the second vertex.

## 3. A common column and an extra row

Define
$$
           J_v(x)=B_b(x,v)B_b(Ux,v)
$$
with undefined terms set to zero. At fixed $b$ push the measure with density $g(x)$ on $x,i,k$ onto $x,u=Ux$. Its density $K_b(x,u)$ with respect to uniform independent rows is at most $T_b(x,u)$ by (4). In detail each common column gives at most one pair $i,k$ on the path from $x$ to $u$ and each weight is at most one. Therefore
$$
 \mathbb E_{b,i,k,x,v,w} J_v(x)L(x,w)
    =\mathbb E_{b,x,u} K_b(x,u) T_b(x,u)
    \ge (\mathbb E K_b)^2\ge\tau^4 .                              \tag{6}
$$
Duplicate $x$ by Cauchy at fixed $b,i,k,v,w$. There are at least $\tau^8 m^7$ records
$$
             b,i,k,v,w,x,y\quad\text{with}\quad
        J_v(x)L(x,w)J_v(y)L(y,w)=1 .                              \tag{7}
$$
This operation uses exactly the same restrictions at the two rows.

## 4. Labels and the order of the words

In (7) denote the letters at $(x,w),(y,w),(Ux,v),(y,v)$ respectively by $a_1,a_2,h,s$. Put
$$
                V=P_{a_1}P_{a_2},\qquad t=P_b y .
$$
First, $Vy=x$ and $UVy=P_h P_s y$. Thus $s$ is recovered at $(y,P_h UVy)$ **without using $b$**. We do not need $VU y=UV y$ on the row part.

On columns one has the actual identities
$$
                    UVt=VUt=P_hP_s t .                           \tag{8}
$$
Indeed $Vt=P_b x$ since $b$ interchanges with the two letters on the common $w$ column, giving $UVt=P_b Ux$. Also $P_s t=P_b v$ by $B_b(y,v)$ and $P_h P_b v=P_b Ux$ by $B_b(Ux,v)$. Finally on each of $P_b y,P_b x$ the corresponding letter at $w$ commutes with $U$ by (3). The two images by that letter before applying $U$ are both $P_b w$. After applying $U$ both are $U P_b w$, so $V U t=U P_b x$ as claimed.

The seven parameters $y,h,a_1,i,a_2,k,t$ recover every record in (7). Indeed $b$ is the actual letter at $(y,t)$, $w=P_{a_2}y$, $x=P_{a_1}w$, and $v=P_h Ux$. Freeze $y,h,a_1,i$ leaving at least $\tau^8 m^3$ triples $a_2,k,t$. The label $s=s(a_2,k)$ uses just the frozen parameters and the two free letters. It need only be defined on the active pairs.

## 5. Removal and consequences

For completeness the four faces in this order are as follows. On the column part set $V_a=P_{a_1}P_a$ and $U_k=P_kP_i$. Write $[r,l]=(P_h l,r)$ for the original table position. Take independent parameters $a,k,p,d$ with $p,d$ columns, and put
$$
      r_1=V_a^{-1}p,\quad r_2=U_k^{-1}d,\qquad
      l_1=U_k p,\quad l_2=V_a d .
$$
Require $[r_j,l_j]$ to have label $s(a,k)$ on the two diagonal faces and all four cells to have the same prescribed colour. Each individual face requires the actual steps used there. The diagonal tests omit $d,p$ respectively, the crosses omit $k,a$. Among the preceding triples take $a=a_2$ and prescribe a colour realized by $[t,P_hP_s t]$ on at least $\tau^8 m^3/q$ of them. They supply face-disjoint tetrahedra with $p=V_a t,d=U_k t$ by (8). Each diagonal face recovers $t$ by inversion. Either cross face recovers $t$ by one inverse and then the other letter by the actual two-step input and output, since the remaining step is fixed.

By [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) there are $\Omega_{\tau_0,q}(m^4)$ accepted tuples. Equal $r_1,r_2$ cost at most $m^3$ by fixing $a,k,p$. Different columns imply different rows by the diagonal label. For a fixed ordered output and $a$, the first column gives $p$, its row recovers $l_1$ by $h$, then $p,l_1$ give $k$ and $r_2$ gives $d$. This proves the claimed cubic count, also in unordered units.

With negligible monochromatic count the mean local triangle density tends to zero, also on any subset of at least $\delta m$ labels for fixed $\delta>0$. If $d_t$ is the ordered edge density of the restricted graph at $t$, its ordered triangle density is at least $2d_t^2-d_t$ by summing common-neighbour bounds. Jensen gives $\mathbb E_t d_t\le 1/2+o(1)$. On all labels the mean is $4I/m^3$ as each intercalate uses two columns and two label orders. This proves (2). It needs neither a cycle dichotomy nor the five-swap bound.

A related sufficient criterion, in the notation of [triangle threshold](ramsey/triangle-threshold.md), is $\tau_G>3\theta$ by a fixed margin. For each triangle of the graph of pairs with $f\ge1-\theta$, at most $3\theta m$ columns can miss one of its three swaps. This criterion is secondary to the direct local test (1).

## 6. A mark at one of the three incident positions

In the spirit of [triangle marks](ramsey/triangle-marks.md), for arbitrary marks $E$ on the actual table replace $\tau$ by
$$
          \tau_E=\mathbb E_{t,b,i,a}
            G_t(b,i)G_t(b,a)G_t(i,a)\,1_E(P_i t,t).
$$
A fixed positive lower bound gives the same conclusion for **any fixed finite colouring of the marks**, with all four output cells in $E$. By symmetry one may count local triangles with at least one of the three entries on column $t$ marked, losing at most a factor three.

Indeed include the mark in the first test of (3). In (5) the transported indicator $F$ now includes the mark, so the mass of choices of $k$ is still at least $\mathbb E_i F$. For the common-column count replace $B_b(x,v)$ in the **first** factor only by
$$
                      B_b(x,v)\,1_E(P_b v,P_b x).
$$
By the $b,i$ interchange, $P_b P_i x=P_i t$ for $t=P_b x$. Thus (4) still holds with the new first factor and the weight $K_b$ in (6) is dominated by the resulting possibly nonsymmetric kernel. The copy at $y$ in (7) now guarantees the mark at $(P_b v,P_b y)$, which is exactly the entry $[t,P_hP_s t]$ in §5 since $P_s t=P_b v$. Apply removal requiring the marks on every face.

For example, if all but $o(m^2)$ occupied positions at their own columns and labels have at least $\kappa m^2$ ordered completions to local triangles, every family of at least $\delta m^2$ cells has cubic supersaturation in this orientation. In the threshold graph criterion of §5 one can weight each ordered triangle by the marked fraction of its $i$ label, then subtract $3\theta$ in the full denominator. No bound on a mark at one of the six *other* positions of a local triangle is used here.
