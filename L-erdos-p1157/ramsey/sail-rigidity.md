# Stability and exact rigidity of sail-free binary projective line families

[PROOF, provisional hand proof for independent audit] This uses only the elementary Fano-plane count of [projective sails §1](projective-sails.md). No return theorem or box inverse is used. There is no claim of novelty.

## 1. Statements

Put $q=2^d$, $n=q-1$, $V=\mathbb F_2^d$, $d\ge3$. A line means a triple of distinct nonzero vectors adding to zero. Write $r_0=1$ for even $d$ and $r_0=2$ for odd $d$. For a binary alternating form $B$ put
$$
          \mathcal L_B=\{\{x,y,x+y\}: B(x,y)=1\}.
$$
Every such family is sail-free and has $(q-|\operatorname{rad}B|)q/12$ lines.

* If a family of at least $(1/2-o(1))n(n-1)/6$ lines has $o(q^3)$ sails, then it differs on $o(q^2)$ lines from some $\mathcal L_B$.
* For **every $d\ge3$**, the maximum size of a sail-free family is exactly
$$
                             m_*=(q-r_0)q/12.                     \tag{1}
$$
The only maximizers are the families $\mathcal L_B$ for maximum-rank alternating forms. Section 4 proves the full classification by direct incidence counting, independently of the stability argument in §3.

By [projective sails §2](projective-sails.md), these are also statements about families avoiding four blocks on exactly seven points inside a single binary projective Steiner system. In particular a nontrivial matched rectangle in that system does not automatically supply such an exact-seven configuration.

## 2. A plane deficit and approximate linearity

For a family of size $m$ let $d_x$ be its degrees and $k_H$ its number of lines on a Fano plane $H$. Double counting gives
$$
        \sum_H k_H(4-k_H)=\frac{3mq}{4}-\sum_x d_x^2
                             \le \frac{3mq}{4}-\frac{9m^2}{q-1}.  \tag{2}
$$
Indeed each line lies on $(n-3)/4$ planes and two intersecting distinct lines span a unique plane. Put $f(x,y)=1$ if the pair generates a selected line and zero otherwise, including at a zero or repeated input. It is symmetric and satisfies $f(x,y)=f(x,x+y)$. For uniform independent $x,y,z\in V$ define
$$
                \epsilon=\Pr(f(x,y)+f(x,z)\ne f(x,y+z)),
$$
with binary addition. A dependent triple does not violate this identity: for fixed $x\ne0$ pass to $V/\langle x\rangle$, where it is automatic for dependent $y,z$. Every independent triple belongs to one Fano plane as an ordered basis. On a plane with no selected lines, or four selected lines with no sail, all seven pencils have even size in the family. For the latter, a degree-three point would give a sail, hence the four lines have six distinct pairwise intersections and give degrees two or zero. The test is exactly parity on the pencil at $x$. Thus for a sail-free family
$$
             \epsilon q^3\le 168\,\#\{H:1\le k_H\le3\}
                 \le 56\left(\frac{3mq}{4}-\sum_x d_x^2\right).   \tag{3}
$$
The factor $168$ counts ordered bases of a three-dimensional binary space. With $o(q^3)$ sails, there are $o(q^3)$ exceptional planes, since each sail belongs to a unique plane. They affect the right side of (3) by only $o(q^3)$, even allowing negative terms in (2). The bound of projective sails (1) gives $m\le(1/2+o(1))n(n-1)/6$ in the stability regime. It follows that $\epsilon=o(1)$ there.

For a sail-free family of size $m\ge m_*$ the right side of (2) is zero in even dimension by (2) of projective sails. In odd dimension $3m\ge(q-2)q/4$. The function $tq/4-t^2/(q-1)$ decreases above this lower endpoint, where its value is $(q-2)q^2/(16(q-1))<q^2/16$. Hence
$$
                         \epsilon\le 7/(2q).                      \tag{4}
$$

## 3. Correcting the line function

We give details of both linearity corrections to track the constants. At each $x$ take a linear functional $a_x$ maximizing the correlation of the sign $(-1)^{f(x,y)}$ with a character in $y$. Its largest real Fourier coefficient is at least the sum of the signed cubes of the coefficients, by Parseval. That sum is one minus twice the failure probability in the linearity test at $x$. Thus
$$
                   \Pr_{x,y}\{a_x(y)\ne f(x,y)\}\le\epsilon .
$$
By symmetry the analogous linearity test in $x$ also has failure $\epsilon$. Substituting $a$ on its three terms gives error at most $4\epsilon$. Two different binary linear functionals disagree on exactly half the inputs, so
$$
          \eta=\Pr_{x,x'}\{a_x+a_{x'}\ne a_{x+x'}\}\le8\epsilon .
$$

Suppose $\eta<1/6$. For each $x$, take the mode $b_x$ of $a_{x+t}+a_t$ at uniform $t$. Two independent draws of this value agree with probability at least $1-2\eta$, by applying the test to $(x+t,x+t')$ and $(t,t')$. The largest atom is at least this collision probability. Thus the mode is unique. For any $x,y$ use the three differences at $x$ with base $t$, at $y$ with base $x+t$ and at $x+y$ with base $t$. Their sum is identically zero. With probability at least $1-6\eta>0$ they are simultaneously their modes. This proves $b_{x+y}=b_x+b_y$. If $a_x\ne b_x$, the test at that $x$ fails at least $1-2\eta$ of the time. The bilinear form $B(x,y)=b_x(y)$ therefore satisfies
$$
       \tau:=\Pr_{x,y}\{B(x,y)\ne f(x,y)\}
              \le \epsilon+\frac{\eta}{2(1-2\eta)} .              \tag{5}
$$
When $\tau<1/8$ the form is alternating. Indeed $B+B^\top$ has weight at most $2\tau<1/4$, while a nonzero bilinear form has weight at least $1/4$. Thus $B$ is symmetric. Then $B(x,x)$ is linear, and by $f(x,x+y)=f(x,y)$ its weight is at most $2\tau<1/2$. It vanishes.

Each differing line accounts for exactly six ordered pairs. Equations (3) and (5) now prove stability, and at equality in even dimension give the classification immediately. The standard elimination of a hyperbolic pair and its orthogonal complement shows that alternating ranks are even, giving the lower bound $r_0$ on radical size. In dimension three a maximal family consists of the four lines avoiding one point. These are precisely the forms with that point spanning the radical.

## 4. Exact classification in all dimensions by the nonlinear rows

This argument needs only (2) and the elementary plane types in §2. Suppose $\mathcal F$ is sail-free and $m\ge m_*$. Write $t=q/4$ and let $G$ consist of the nonzero points $x$ for which $f(x,\cdot)$ is a linear functional. Write $U$ for the remaining nonzero points. We claim that for **every** vector hyperplane $H\le V$,
$$
                         |U\setminus H|\le 4t/3.                 \tag{6}
$$

For a plane $W$ let $o_W$ count points on it incident to an odd number of its selected lines and outside $H$. If $k_W=1,2$ there are respectively three and four odd points before restriction. With three nonconcurrent lines there are three. With three concurrent lines all seven are odd but at most four are outside $H$. With zero or four selected lines all degrees are even. Consequently
$$
     \sum_W o_W\le\frac43\sum_W k_W(4-k_W)
          =\frac43\sum_x d_x(t-d_x)\le\frac43 t(t-1).              \tag{7}
$$
In the last inequality put $a_x=t-d_x$. We have $\sum_x a_x=(q-1)t-3m\le t$ from (1), and $a_x^2\ge a_x$ for every integer, including negative values. Thus $\sum_x d_x(t-d_x)\le(t-1)\sum_x a_x$.

For each $x\in U$ the function $f(x,\cdot)$ descends to a nonlinear function on $V/\langle x\rangle$, of order $2t$, vanishing at zero. The planes through $x$ with odd incidence there correspond exactly to the lines in this quotient on which the three function values sum to one. At least one such line exists by nonlinearity. Every Fano plane in the quotient containing that line contains at least two more odd lines. Indeed the parity of the number of odd lines through any point of that Fano plane is the sum of all seven point bits, as the point itself is counted three times and the other points once. A set of one or two odd lines does not have this constant parity property. The additional lines are distinct for distinct planes containing the original line, so the count is at least
$$
                       1+2(2t-4)/4=t-1 .
$$
This works also when the quotient has just four elements. Summing over $U\setminus H$ in (7) proves (6).

In particular $G$ spans $V$, since every hyperplane has $2t$ points outside it. Choose a basis in $G$. Its linear rows extend uniquely to a bilinear form $B$. Symmetry and zero diagonal entries on the basis make $B$ alternating. For every $x\in G$, symmetry of $f$ shows that its row agrees with $B(x,\cdot)$ on the basis, hence everywhere. Thus any line in the symmetric difference of $\mathcal F$ and $\mathcal L_B$ consists entirely of points of $U$. The form is nonzero. Otherwise two distinct basis points would be isolated. Even one isolated point contributes $t^2$ to $\sum_x a_x^2$, which is at most $t\sum_x a_x\le t^2$ by (2).

Now suppose $L\in\mathcal F\setminus\mathcal L_B$ contains a nonradical point $x$. Let $H=\ker B(x,\cdot)$ and let $W_0$ be the two-dimensional vector space of $L$. We have $W_0\subseteq H$ and $B$ vanishes on $W_0\times W_0$. Partition $V\setminus H$ into its $q/8$ cosets $z+W_0$. In the Fano plane spanned by $z$ and $L$ the six lines other than $L$ are indexed by the six pairs in this coset, with their points on $L$ given by pair differences. The pairs selected by $B$ are exactly those with difference $y$ satisfying $B(y,z)=1$. This selects two of the three parallel classes since $B(x,z)=1$. The resulting four pairs form a four-cycle. At most two of their lines can be retained in $\mathcal F$. Any three include a disjoint pair of edges of the same direction. Their lines together with $L$ form a pencil, and the third selected line completes a sail.

Thus every coset has at least two distinct missing pairs, whose union has at least three points. These are all in $U$, since their lines belong to the symmetric difference. This gives
$$
                       |U\setminus H|\ge 3q/8=3t/2,
$$
contradicting (6). Every extra line therefore lies entirely in the radical.

Finally let $r=|\operatorname{rad}B|$. We have $r_0\le r\le q/4$ since $B$ is nonzero alternating. If $r>r_0$ then
$$
       m\le(q-r)q/12+(r-1)(r-2)/6 <(q-r_0)q/12,
$$
since $r_0\le2$ and $2(r-1)<q$. This is impossible. At $r=r_0$ the radical contains no line, and $m\ge m_*$ forces equality and $\mathcal F=\mathcal L_B$. This proves (1) with the full stated classification.


## 5. An exact linear window and a lower bound above the threshold

The incidence proof also gives a linear window of rigidity, including families initially permitted to contain sails. Let $s$ count them and put $\Delta=m_*-m$, possibly negative. If
$$
             4\Delta+(1+4/(t-1))s<t/6,                            \tag{8}
$$
then the family is contained in the selection of a maximum-rank alternating form. In particular it has no sails. Thus, for example, any family with $m>m_*$ has at least $(t/6+4(m-m_*))/(1+4/(t-1))$ sails, as well as the separate incidence lower bound of projective sails (1).

Indeed the upper bound on one plane becomes
$$
              o_W\le(4/3)k_W(4-k_W)+4s_W ,
$$
where $s_W$ is the number of sails in it. For four lines with a sail use $o_W\le4$. For five, six and seven lines the sail counts are respectively $4,12,28$, by counting full pencils times the other lines. The estimate follows directly. Thus for every hyperplane,
$$
     |U\setminus H|\le \frac43(t+3\Delta)+4s/(t-1)<3t/2-s.       \tag{9}
$$
This still implies that $G$ spans. It also excludes two isolated points. In fact (2) and the modified plane estimate imply
$$
  \sum_x a_x^2\le t(t+3\Delta)+3s
                 < t^2+t^2/8+
                    (3-3t(1+4/(t-1))/4)s .
$$
The last coefficient is nonpositive for $t\ge2$ (use $t+4t/(t-1)>4$). Hence the extended alternating form is nonzero as in §4.

In each coset used in the proof of (6)'s contradiction, write $W$ for the resulting plane. At least $3-s_W$ points in the coset are in $U$. Indeed two or more missing pairs imply at least three. Just one missing pair puts both endpoints in $U$ and the remaining three pairs of the four-cycle give at least one sail with the extra line. With no missing pair there are at least five lines and four sails. The cosets correspond to different planes, so an extra line not wholly radical would give $|U\setminus H|\ge3t/2-s$, contrary to (9).

If $r>r_0$, the size deficit forced by the radical is at least
$$
           (r-r_0)q/12-(r-1)(r-2)/6\ge(r-r_0)q/24
$$
because $r\le q/4$. This contradicts $\Delta<t/24=q/96$. Hence $r=r_0$ and all lines are in the alternating selection. The condition (8) is sufficient, with no sharpness assertion for the window.


## 6. Sharp supersaturation just above the maximum

[PROOF, provisional] Let $1\le k\le q/512$ be an integer. Every selection of $m_*+k$ lines contains at least
$$
          \gamma_d q k\ \text{ sails},\qquad
          \gamma_d=\begin{cases}3/4&d\text{ even},\\
                                  1/2&d\text{ odd}.\end{cases}   \tag{10}
$$
This is attained throughout the range in even dimension. In odd dimension it is attained precisely for $k\le2^{(d-1)/2}-1$ within the stated range.

It suffices to study a family with $s\le\gamma_d qk$. In particular $q\ge512$, $t=q/4\ge128$ and $s\le3tk$. The first inequality of (9) holds with no smallness assumption on $s$ and with $\Delta=-k$. It gives
$$
             |U\setminus H|\le4t/3-4k+4s/(t-1)
                              \le4t/3+9k
$$
for every hyperplane. This is less than $2t$, so the linear rows span and again give an alternating form $B$. It is nonzero because $\sum_x a_x^2\le t(t-3k)+3s\le t^2+6tk<2t^2$.

Let $P'$ count the extra lines not wholly in the radical. For each such line $L$ let $s_L$ count just the sails in $\mathcal F$ with $L$ as their only line outside $\mathcal L_B$. In a coset of §4 with at most one missing pair of the four-cycle, count only the sails on $L$ and the remaining cycle lines. Three cycle lines supply one, four supply four, since the four cycle lines by themselves have no sail. Thus the same three-points-per-coset argument as in §5 yields
$$
         s_L\ge 3t/2-|U\setminus H|\ge q/24-9k\ge q/42 .
$$
These counted sails for different extra lines are disjoint, even if they lie in the same plane. Therefore $P'\le42s/q\le(63/2)k<q/12$. If $r>r_0$ the radical deficit in §5 forces $P'\ge (r-r_0)q/24\ge q/12$, a contradiction. So $B$ has maximum rank and $P=P'$ counts all extras. There are $D=P-k$ missing lines of $\mathcal L_B$.

Consider first the family $\mathcal L_B\cup\{L\}$ for one extra line. As in §4 exactly $3q/16$ planes through $L$ carry a four-cycle if $L$ has no radical point, and $q/8$ if it has one. Each gives four sails, all using $L$. Other planes contribute none. A missing line can spoil at most four of these sails for this $L$, since a pair of different lines determines at most one plane. Hence
$$
        s\ge\sum_L s_L\ge P(\gamma_d q-4D)
            =k\gamma_d q+D(\gamma_d q-4P).
$$
Since $P<q/12$, the last coefficient is positive. This proves (10). Equality requires $D=0$, only minimum-cost extra lines and no sails with at least two extras.

In even dimension choose a totally isotropic vector subspace of dimension $d/2$ by taking the first members of a symplectic basis. Inside it one can select at least $k$ sail-free lines, using any maximum-rank selection on that subspace, and retain exactly $k$ of them. Indeed the available number is at least $\sqrt q(\sqrt q-2)/12\ge q/512$. A plane containing two such extra lines is contained in the subspace and has no base lines. It also has no sail by construction. Thus the individual costs add exactly.

In odd dimension each extra line at equality must contain the radical point. Such lines correspond to nonzero vectors of the quotient by the radical. If two such vectors pair to one, their plane contains both extras and four base lines. The six lines have twelve sails, while at most eight use just one of these extras, ruling out equality. Thus the vectors must be pairwise orthogonal, so their span in the nondegenerate quotient has dimension at most $(d-1)/2$. Conversely take any $k$ distinct nonzero vectors in such a totally isotropic space and lift to the corresponding lines through the radical. Planes with at least two extras have no base lines, and the extras form a pencil, which has no sail by itself. This proves attainability in exactly the stated range. The lower bound (10) still holds beyond that range up to $q/512$.


## 7. The next interval in odd dimension

[PROOF, provisional] Put $h=2^{(d-1)/2}$ for odd $d$, so $q=2h^2$. If
$$
          k=h-1+b,\qquad 1\le b\le h/40,\qquad k\le q/512 ,
$$
then the exact minimum at $m_*+k$ lines is
$$
                            qk/2+2hb .                           \tag{11}
$$
In the quotient by the radical this first interval beyond (10) is governed by nearly orthogonal subsets of a symplectic space.

First take the base selection of a maximum-rank form $B$ and add $k$ lines through the radical, identified with a set $S$ of nonzero vectors in the symplectic quotient $W$ of size $h^2$. Let $e$ count unordered pairs in $S$ pairing to one, and $a$ count full triples $\{x,y,x+y\}\subset S$ with pairing one. The total sail count is
$$
                         qk/2+4e+4a.                             \tag{12}
$$
To see this count in planes through the radical. A quotient line with zero pairing produces no sails. With pairing one the corresponding plane contains four base lines, and with $j=0,1,2,3$ extras its sail count is $0,4,12,28$. Subtracting $4j$ leaves $4\binom j2+4\binom j3$. This proves (12), since all individual costs are $q/2$ and there are no sails elsewhere.

Take a maximal totally isotropic subspace $H$ of size $h$ and all its nonzero points. For the other $b$ points take any distinct elements of $z+(H\cap z^\perp)$ for $z$ outside $H$. This coset has size $h/2$, and the added points are mutually orthogonal. They contribute exactly $bh/2$ pairs with the original points, and no nonisotropic line is fully present. This gives (11) as an upper bound.

Conversely, any family at or below (11) has $s\le3qk/4$. The proof of §6 through the bound $P<q/12$ uses only that inequality. A missing line would force an excess of at least $q/2-4P>q/6$ over $qk/2$. This exceeds $2hb\le q/40$. With no missing lines, an extra avoiding the radical would already cost an additional $q/4$. Thus (12) applies. It remains to show $e\ge bh/2$.

Put $A=S\cup\{0\}$, $n_0=|A|=h+b$. Write $\omega$ for the quotient symplectic form, $d(x)=|\{y\in A:\omega(x,y)=1\}|$, $f=1_A$ and
$$
      \widehat f(x)=\sum_{y\in A}(-1)^{\omega(x,y)}=n_0-2d(x).
$$
Suppose $e\le bh/2$. Then $\sum_{x\in A} d(x)=2e\le bh$, so
$$
 \sum_{x\in A}\widehat f(x)\ge h^2+b^2,\qquad
 \sum_{x\in W}|\widehat f(x)-h f(x)|^2\le2hb(h-b)
$$
by unnormalized Parseval. Take $A_0=\{x\in A:d(x)\le h/8\}$. This set contains zero and has at least $h-7b$ points. Every $x\in A_0+A_0$ has $d(x)\le h/4$, hence $\widehat f(x)\ge h/2$. The squared error bounds the number of such points outside $A$ by $8b$, giving
$$
               |A_0+A_0|\le h+9b<3|A_0|/2 .
$$
Thus $H=A_0+A_0$ is a subspace. Indeed for each $a+a'\in H$ the intersection of $a+A_0$ and $a'+A_0$ has size greater than $|A_0|/2$, so more than half of $A_0$ can be translated by $a+a'$ within $A_0$. For any two such translations there is a common starting point, proving closure of $H$ under addition. Its size, a power of two between $h-7b$ and $h+9b$, is $h$. If some $x\in H$ paired nontrivially with $H$ then $d(x)\ge |A_0|-h/2>h/4$, impossible. Thus $H$ is totally isotropic.

Put $l=|H\setminus A|\le8b$. Each of the $b+l$ outside points has at least $h/2-l$ nonorthogonal neighbours inside. Consequently
$$
                 e\ge(b+l)(h/2-l)=bh/2+l(h/2-b-l)\ge bh/2.
$$
This proves (11). It also gives equality conditions. All the nonzero points of a maximal totally isotropic subspace must be present, and the remaining $b$ points must be mutually orthogonal. These conditions suffice since they force $a=0$ in (12).

