# A direct lower bound for the triangle construction

[PROOF, provisional hand proof] The choice of two variable pairs and their common helper comes from the parallel argument [triangle moves §§1–5](ramsey/triangle-moves.md), extending the four-face construction in [three moves §4](three-moves.md). Here is a polynomial lower bound for the input to removal. It dispenses with the partition in triangle moves §2. Only tetrahedron removal remains qualitative.

## 1. Parameters

On an order-$m$ partial Latin table let $G$ be any simple graph on the labels whose edges have intercalate fraction $f\ge1-\theta$, as in [five swaps §1](five-swaps.md). Write $\tau$ for its ordered triangle density with denominator $m^3$. For example one can take
$$
                          \theta\le \tau^{16}/100                  \tag{1}
$$
to ensure $\Omega_{\tau,q}(m^3)$ nontrivial monochromatic matched rectangles in every $q$-colouring at fixed positive $\tau$. The threshold in (1) is independent of the number of colours. In particular with one odd signing the triangle density is at most $(100\theta)^{1/16}+o(1)$ for fixed $\theta>0$.

## 2. A column common to three rows

Use uniform measures throughout. For a label set $A$, write $B_A(x,v)$ for its incidence indicator on rows and columns and $T_A(x,y)=\mathbb E_v B_A(x,v)B_A(y,v)$. Fix a helper $b$, put $D=N(b)$, and for $c=(c_1,c_2)\in D^2$ put
$$
 A=D\cap N(c_1)\cap N(c_2),\quad a=|A|/m,\quad U=P_{c_2}P_{c_1}.
$$
Set $a=0$ outside $D^2$. Undefined paths contribute zero. Put $\mu_c=\mathbb E_x T_D(x,Ux)$ with this convention. For fixed $c$ the mass of choices $x,a_1,a_2,h$ with $a_1,a_2\in A$, $h\in D$, $u=Ux$, $y=P_{a_2}P_{a_1}x$ and $P_h u=P_s y$ for some $s\in D$ is
$$
  \mathbb E_{x,y} T_A(x,y) T_D(y,Ux)
                   \ \ge\ a^2(\mu_c-\theta)_+^2 .               \tag{2}
$$
To check the equality, the common columns determining the two kernels determine the labels of the respective paths uniquely. For the lower bound fix the column $v$ in $T_D$ and let
$$
            J_v=\{x:B_D(x,v) B_D(Ux,v)=1\}.
$$
Use only $x,y\in J_v$. Cauchy gives
$$
 \mathbb E_{x,y}1_{J_v}(x)1_{J_v}(y)T_A(x,y)
   =\mathbb E_w(\mathbb E_x1_{J_v}(x)B_A(x,w))^2
   \ \ge\ a^2(|J_v|/m-\theta)_+^2
$$
since each member of $A$ occupies at least $(1-\theta)m$ rows. Average over $v$ and apply Jensen. No choice of a partition or conditional lower bound on $T_A$ is needed.

Write $t_b=\mathbb E_{c_1,c_2}1_D(c_1)1_D(c_2)G(c_1,c_2)$. Then $\mathbb E_c a\ge t_b^2$ by Cauchy over the possible common neighbour in $D$. The measure on $(x,Ux)$ obtained by integrating $x,c$ with weight $a$ on actual paths has density $K(x,u)\le T_D(x,u)$, since each common column gives at most one pair. Its mass is at least $(1-2\theta)\mathbb E_c a$. Thus
$$
 \mathbb E_c a\mu_c=\mathbb E_{x,u} K T_D
       \ge \mathbb E K^2 \ge (1-2\theta)^2 t_b^4
$$
for $\theta\le1/2$. Consequently averaging (2) over $c$ and then $b$ gives mass at least
$$
   \mathbb E_b\big((1-2\theta)^2 t_b^4-\theta\big)_+^2
                      \ge (\tau^4-5\theta)_+^2
                      \ge \tau^8-10\theta .                       \tag{3}
$$

## 3. Simultaneous tests and losses

Put $V=P_{a_1}P_{a_2}$. Then $Vy=x$ and $UVy=P_h P_s y$. Move $U$ past $V$ by four interchanges at a cost at most $4\theta$ in (3). For fixed $b,c_1,c_2,a_1,a_2,h$ each tested vertex is injective in $x$, and both labels of every interchange form an edge of $G$. No label $s$ needs to be fixed in this estimate.

Index keys by $y,c_1,c_2,a_1,a_2,h$. Each key determines $x$ and $s$ on the retained list. The mass in (3) after the loss is bounded above by the mean fraction of eligible helpers for these keys, with ineligible keys given zero. Two independent eligible helpers for the same key thus have mass at least $(\tau^8-14\theta)_+^2$. Move their two-step path through both four-step words and the short two-step word. This requires at most twenty interchanges. All use edges of $G$. With all free letters fixed each tested input is injective in $y$ except for the apparent dependence via $s$. For the step at $h$ the input $P_s y=P_h U V y$ is injective. For the step at $s$ fix $s$ instead of $h$, recovering $h$ at $(UVy,P_s y)$. This is precisely the separate multiplicity check of [triangle moves §4](ramsey/triangle-moves.md). We have mass at least
$$
                  (\tau^8-14\theta)_+^2-20\theta
                              \ge \tau^{16}-48\theta.             \tag{4}
$$
After transport to $t$ one loses at most $m$ in multiplicity, since the first helper and $y,t$ determine the second. Freeze $y,h,a_1,c_1$. With (1) this leaves at least $\tau^{16}m^3/2$ triples $a_2,c_2,t$ for which
$$
                         UVt=VUt=P_hP_{s(a_2,c_2)}t.
$$
Here $s$ is recovered from the original key, independently of $t$. Both partial families $V_{a_2}$ and $U_{c_2}$ determine their variable from the input and output on actual paths. Thus after choosing a colour, [three moves §4](three-moves.md) applies with these two families in place of its two uses of $U$. On both diagonal faces require the actual label recovered from the key. There is no need to restrict the other labels. The initial density for [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) in face-disjoint units is at least $\tau^{16}/(2q)$. This proves §1.

For one odd signing and $o(m^2)$ ordinary holes this recovers the improved $5/8+o(1)$ bound on the ordered mean of $f$ in every fixed positive fraction of the label set. Indeed take a slow high threshold using [five swaps (4)](five-swaps.md). The graph has $o(m^3)$ triangles, hence edge density at most $1/2+o(1)$ on every such subset by the common-neighbour count. Use $1/4+o(1)$ on the remaining pairs outside $o(m^2)$ exceptions.
