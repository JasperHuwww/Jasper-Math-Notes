# A prism moment bound and the structure required at equality

[PROOF, provisional hand proof] Use [universal switching §§1–5](universal-switching.md) in all three coordinate orders. Assume the half regime and $N=o(n^3)$ as in [half cap §7](half-cap.md). For an outer triple $\omega=(a,b,c)$ let $m(\omega)$ count representations
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)                       \tag{1}
$$
by three distinct cells of the partial Latin square. We prove
$$
          P=n^{-4}\sum_\omega m(\omega)^2\ \le\ 1/128+o(1).        \tag{2}
$$
Restricting to missing outer triples makes only a vanishing difference by the angle flips. This improves the numerical bound in [octahedron angles §7](ramsey/octahedron-angles.md). We establish necessary conditions for equality. A [later argument](rectangle-labels.md) excludes the endpoint under the extra condition $N=O(n^2)$. [Block transpose](block-transpose.md) determines the two multiplicity regimes and gives a further obstruction from spectral energy on any one dense strip. **Update.** [Strict prism](strict-prism.md) now excludes this endpoint at general subcubic counts, without additional assumptions.

## 1. Two uses of the same colour

Write $\chi_X,\chi_Y,\chi_Z$ for the three signs on actual edges given by universal switching. In an ordered pair of representations of one root, outside $o(n^4)$ errors, the two edges meeting at an **internal** vertex have opposite signs for that coordinate, and the two edges meeting at an **outer** vertex have equal signs for that coordinate. These are precisely (7) and (8) there with the three roles permuted. Only the matching symbol in each application has to be preserved. In particular these assertions apply to full moment weights before any restriction to high roots.

For a real edge $e$ and part $U$, let $c_U(e)$ be the fraction of edges through its $U$ endpoint having the same $\chi_U$ as $e$. We normalize by the actual degree at that endpoint. Uniformly for any function $g$ on $[0,1]$ satisfying
$$
                      xg(x)+(1-x)g(1-x)=0
$$
we have $\mathbb E_e g(c_U(e))=0$ exactly under uniform actual edges, by summing separately at each pivot.

Discard roots with $m<\lambda_n n$ for $\lambda_n\to0$ sufficiently slowly. They cost at most $\lambda_n n^4$ from the moment, since a choice of $r,s,t$ determines the representation. For the retained roots there are only $o(n^3)$ occurrences of any internal sign failure, by multiplying each such occurrence by the number of partners before discarding. Discard these occurrences and those with a flip failure. This costs $o(n^4)$ since $m\le n$. Let $\mathcal T$ be the remaining triangles and $m_0$ their new multiplicities. Write $e_U$ for the edge of a triangle in the role with outer vertex in $U$. Let $\alpha_U(e)$ count occurrences in this role at $e$.

For distinct $U,V,W$ we have, in mean positive excess under uniform $e$,
$$
            4\alpha_U(e)/n\le\min(1-c_V(e),1-c_W(e))+o(1).         \tag{3}
$$
For example let $e=(a,s,t)$, $U=X,V=Y$. The other edge $(r,s,c)$ at $s$ must have opposite $\chi_Y$ and $G(r,t)=1$. At fixed $s$ the possible $r$ in each of the two colour classes are a fixed set. Cut of $G$ gives half the corresponding size up to $o(n)$ in absolute mean as $t$ varies injectively over the matching. Use the two estimates before picking the opposite colour and degree concentration at $s$. Each eligible $r$ gives at most one triangle. The other roles follow by permutation.

At a fixed $e=(a,s,t)$ the $\alpha_X(e)$ occurrences have different $b$ since $b,t$ fix $r$ and then $c$. A partner at the same outer triple gives an edge $(a,j,u)$ with the same $\chi_X$ as $e$ except for the aggregate exceptions of §1, and $H(b,u)=1$. The argument $u$ varies injectively over these candidate edges at $a$, and each candidate gives at most one partner at the specified root. Cut of $H$ between the list of $b$ and this set of $u$ gives, for each $U$,
$$
   \sum_{\tau\in\mathcal T}
       \big(m_0(\omega_\tau)- n c_U(e_U)/4\big)_+=o(n^4).         \tag{4}
$$
Indeed use only the violating sublist of $b$ at each $e$, costing $o(n^2)$ uniformly per edge plus exceptions. The cost of the degree replacement is negligible in the sum because $\alpha_U(e)\le n$. The colour of partners is tested at the **outer** vertex in (4), unlike the test at an internal vertex in (3).

## 2. A scalar inequality

Summing (4) over the three choices of $U$, using (3) and $|E|/n^2\to1/2$, gives
$$
   96P\le \mathbb E_e\, R(c_X,c_Y,c_Z)+o(1),\qquad
   R(a,b,c)=\sum_{\rm cyclic} a\min(1-b,1-c).
$$
For the constants, the left side before rescaling is $3\sum m_0^2$, bounded by $(n/4)\sum_{e,U}c_U(e)\alpha_U(e)+o(n^4)$. Put
$$
                 g(x)=(1-x)(x-1/2)|x-1/2|.
$$
Then $xg(x)+(1-x)g(1-x)=0$ and
$$
        R(a,b,c)+g(a)+g(b)+g(c)\le3/4,                            \tag{5}
$$
with equality only at $a=b=c=1/2$. This gives (2).

To verify (5), sort $a\le b\le c$. Then $R=(a+b)(1-c)+c(1-b)$. If $b\ge1/2$ put $x=b-1/2$. Replacing $a$ by $b$ in $R$ only increases it, giving $3/4-3x^2-(3b-1)(c-b)$. Both $g(a),g(b)$ are at most $x^2/2$, and $g(c)\le(x^2+c-b)/2$ since $(c-1/2)^2-x^2\le c-b$. This is strict if $x>0$. If $x=0<c-1/2$, the last estimate is strict, and when $b=c=1/2$ equality requires $a=b$.

If $b<1/2$, put $x=1/2-b>0$, $y=c-1/2$. Replacing $a$ by $b$ increases or preserves both terms involving $a$, since $g$ is increasing below $1/2$. The upper bound on the excess over $3/4$ is
$$
               (3x-1/2)y-x/2-(1+2x)x^2+g(c).
$$
For $-x\le y\le0$ the linear part without the negative square is negative at both endpoints and $g(c)\le0$. For $0\le y\le1/2$ use $g(c)\le y/16$ by $y(1/2-y)\le1/16$. The resulting affine function is strictly negative at zero and at $1/2$ its value is
$$
                       1/32-(1/2-x)^2-2x^3<0.
$$
For $x\le1/4$ the square alone exceeds $1/32$, and for $x>1/4$ the cubic term does. This proves the claimed equality test.

## 3. Necessary equality structure

Suppose $P\to1/128$. Then every $c_U(e)$ tends to $1/2$ in edge probability by compactness in (5), and equality in the averages in (3) forces $\alpha_U/n\to1/8$ in that law. Almost all opposite-colour angles at every type of pivot are therefore retained, in aggregate. For example at a symbol, the number of unordered opposite-colour pairs is $(1/16+o(1))n^3$ summed over symbols. The number of retained triangles is also $(1/16+o(1))n^3$, by summing $\alpha_X$. Each retained triangle uses one such angle with the orientation unique by the flip. Thus, except on $o(n^3)$ triangles, the three products of endpoint colours at their internal intersections are **equal**, and are negative exactly for the retained family. By (4) and equality in the total moment, $m_0/n\to1/8$ in retained triangle probability. The same holds for $m/n$ because the total multiplicity lost at retained roots was $o(n^3)$.

We give the consequence for the original host. On $F(x,i)=1$ write $a(x,i),b(x,i)$ for the $X,Y$ signs of its unique cell. On $G(x,z)=1$ write $a'(x,z),c(x,z)$ for the $X,Z$ signs, and on $H(i,z)=1$ use $b'(i,z),c'(i,z)$ for the $Y,Z$ signs. On all but $o(n^3)$ triangles of the three shadows,
$$
                  a a'=b b'=c c'.                                \tag{6}
$$
Actual cells give only $O(n^2)$ of these shadow triangles. In particular $a(x,i)$ and $a'(x,z)$ separately factor into products of signs of single coordinates up to $o(n^2)$ errors on their supports.

Here is the elementary factorization used in that deduction. If $A(x,i) B(x,z) C(i,z)=1$ up to $o(n^3)$ errors on the shadow triangles, multiply on a four-cycle of $F$ using one common $z$. Typical choices of the two rows and two labels have $(1/16+o(1))n$ such $z$ by the cuts of $G,H$. This follows by successively imposing each fresh row or label constraint on the previous intersection, taking absolute means over the fresh variable. Each triangle error costs at most $n^2$ choices. Therefore the product of $A$ around all but $o(n^4)$ such four-cycles is positive. For typical rows $x,y$ the product $A(x,i)A(y,i)$ is within $o(n)$ errors of one sign $d(x,y)$ on the common labels, by the four-cycle test and the typical common degree $n/4+o(n)$. On typical row triples all three products hold on at least one common label by the typical triple degree $n/8+o(n)$. Hence $d(x,y)d(y,w)=d(x,w)$ in vanishing error. Fixing a good $w$ gives $d(x,y)=u(x)u(y)$ in mean. The signs $A(x,i)u(x)$ are then constant up to $o(n^2)$ errors by majority at each label and its typical degree. This gives the factorization. For $a$ use $a(a'c)c'=1$ from (6). For $a'$ use $(ab)a'b'=1$ with $G$ in the first role.

Thus write $a(x,i)=u(x)\lambda_Y(i)$ and $a'(x,z)=v(x)\lambda_Z(z)$ up to these errors. The two $\lambda$ signs are balanced since the $X$ switching is balanced at typical rows and $F,G$ have the half cuts. On actual edges $a=a'$ by definition. Thus with $\lambda_X=uv$,
$$
               \lambda_X(x)\lambda_Y(i)\lambda_Z(z)=1
                               \quad\text{on almost all edges}.    \tag{7}
$$
The remaining sign $\lambda_X$ is balanced by testing $\lambda_Y\lambda_Z$ on $H$ and using row degree concentration. On shadow triangles the left side of (7) agrees with the product $aa'$ up to $o(n^3)$ errors. Hence it is negative exactly on the high family up to these errors.

## 4. A nearly complete complementary square at equality

In (1) write the three internal variables as $r,s,t$. Discard the negligible number of retained triangles using an edge failing (7), or failing the negative-product test on their internal triangle. Each exceptional actual edge costs at most $O(n)$ representations. The coordinate signs of the internal vertices are then the negatives of the corresponding outer signs. For example $\lambda_X(r)=-\lambda_X(a)$ follows by comparing the internal product with the actual edge $(a,s,t)$. We can also require the outer pairs all missing in $E$, losing $o(n^3)$ by the flips. Write $m_1$ for the new multiplicity. Since the total loss from $m_0$ is $o(n^3)$ and root multiplicity is at most $n$, $m_1/n\to1/8$ in the remaining occurrence law.

At a fixed pair $(a,b)$ every such representation uses a different $t$ with $G(a,t)H(b,t)=1$ and $\lambda_Z(t)=-\lambda_X(a)\lambda_Y(b)$. The number of these candidates is $(1/8+o(1))n$ for all but $o(n^2)$ pairs, by the cuts on the two prescribed symbol sets. The sign of $c$ here is $\lambda_X(a)\lambda_Y(b)$ by multiplying (7) on the three edges. The same count holds at the other two types of outer pairs. Exceptional pairs cost at most $n$ occurrences each. Thus after retaining only roots with $m_1\ge n/10$ and with at most $3n/20$ candidates at each outer pair, we lose $o(n^3)$ more occurrences and obtain a partial Latin square $W$ of roots. Indeed two roots sharing a pair would need at least $n/5$ different candidates. At the final roots $m_1/n\to1/8$ also in uniform root probability since each has at least $n/10$ representations. Consequently $|W|=(1/2+o(1))n^2$.

The original and complementary tables $E,W$ now have disjoint shadows and their union covers all but $o(n^2)$ positions on every pair of axes. Both obey the same binary rule (7), with the original negligible errors in $E$. There is an additional array identity. For almost all choices of $t$ and of two actual cells $(a,s,t),(r,b,t)$ with $\lambda_X(a)\ne\lambda_X(r)$, the full entries at $(a,b)$ and $(r,s)$ in $E\cup W$ coincide, one in each table. Indeed the flip chooses the one occupied in $E$. If it is $(r,s,c)$, the internal triangle $(r,s,t)$ has negative product by (7) at the two original cells. Thus its outer triple $(a,b,c)$ is in $W$ except on a negligible set of such angles. The other case is symmetric. This is a partial completion statement in probability and does not assert an exact Latin completion on the remaining holes.

## 5. Checks

[DATA, 2026-12-28] [Finite accounting](code/check_codex_switching_moment.py), seed 12228, checked 302,621 sorted scalar triples at denominator 120, including the equality test. On 12,093 partial squares it checked 397,284 internal counting bounds and 27,549 ordered representation pairs counted with the three role choices. The colourings were arbitrary and the outer colour errors retained in the finite inequalities. These checks do not certify the cut replacements or the limiting proof.
