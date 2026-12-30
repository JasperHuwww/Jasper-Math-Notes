# Ordered label tests on the two paths

[PROOF, provisional hand proof] The positive comparisons on [three-input paths (7)](ramsey/three-input-paths.md) admit **seven ordered bias tests and three ordinary activations simultaneously**. Two bias tests initially share a dependence that prevents direct cut insertion. We obtain both from one rectangle before duplicating the path. This gives a density-dependent quantitative range and a uniform improvement under an additional cut condition.

## 1. Statement

Use the half regime for a partial Latin square $E$ on $X,Y,Z$, with $N=o(n^3)$ four-edge sets on at most seven vertices. Set $R=1+N/n^2$, $v_*=n/R$. The star distinguishes this parameter from a symbol $v$ below. Write $F,G,H$ for its three shadow indicators and $f,g,h$ for their signs. The matching at label $b$ is $P_b:A_b\to B_b$ with inverse $T_b$. Use the unsigned reversal count $K(S)$ of [tip innovations §1](ramsey/tip-innovations.md), with both labels in a moving $S\subset Y$ of density $\rho=|S|/n\ge\rho_0>0$. Write $G_S$ for the $XZ$ projection of the retained edges.

Set
$$
 \gamma(\epsilon)=\frac{\epsilon^2}{10000(1+\tfrac1{10}\log(1/(16\epsilon)))}.
$$
Then
$$
 R=O(v_*^{\gamma(\epsilon)})\quad\Longrightarrow\quad
                    \liminf K(S)>0                                      \tag{1}
$$
in either of these cases:

* $\epsilon=\rho_0/36$ with arbitrary $S$.
* $\epsilon=1/16$ when $\|G_S-\rho/2\|_\square=o(1)$ in probability normalization. This includes $S=Y$.

In the second case $N=O(n^{2+1/2560001})$ suffices. In the first one can take the better of this density-dependent exponent and the absolute range of [relative activation](relative-activation.md). The conclusion concerns unsigned reversals. It does not give a four-edge lower bound.

## 2. A directed comparison filter

Suppose $K(S)=o(1)$ along a subsequence. Use
$$
 d_{bs}=\frac2n\sum_{p\in A_b} f(p,s)h(s,P_b p),\qquad
             L(b,s)=1_{\{d_{bs}\le 1-\epsilon\}} .
$$
By [reverse words §5](reverse-words.md), $d_{bs}=-d_{sb}+o_{L^1}(1)$ and the four counts of $(F(p,s),H(s,P_b p))$ in the matching of $b$, divided by $n$, are
$$
              (1+d_{bs})/8\quad\text{for each equal pair},\qquad
              (1-d_{bs})/8\quad\text{for each unequal pair}              \tag{2}
$$
up to $o_{L^1(b,s)}(1)$. Also $|d|\le1$ up to vanishing mean excess. The matrix $d$ is cut-small. Indeed summing over $b$ in a set and $s$ in another gives, up to scale, a sum of $f(p,s)h(s,z)$ on a fixed $pz$ mark. At fixed $p$ use the cut of $h$. Thus in every rectangle $U\times V$, uniformly,
$$
     n^{-2}\sum_{U\times V}(1-L)\le
                      \frac{|U||V|}{(2-\epsilon)n^2}+o(1).               \tag{3}
$$

For triangles $(a,s,t),(x,b,t),(x,s,c)$ with all outer pairs absent and $b,s\in S$, let $W(z)=g(a,z)g(T_b z,c)$ on $B_b$. The scalar swap and both active tests follow from $K(S)=o(1)$ as in [tip innovations §5](ramsey/tip-innovations.md). Thus on either $F(T_b z,s)=1$ or $H(s,z)=1$ we have $W(z)=1$ up to $o(n^4)$ errors. On the sublist with $L(b,s)=1$ we claim
$$
                       W(z)=1\quad (z\in B_b)                           \tag{4}
$$
up to $o(n^4)$ errors under the rate in (1).

Here are the constants. On any sublist of positive mass with these label restrictions and own multiplicities $\le C v_*^{\gamma(\epsilon)}$, (2) and the two active tests give
$$
             \Pr(z\in B_b,\ H(s,z)=0,\ W(z)=1)
                          \ \ge\epsilon/8-o(1)
$$
by the $10$ positions, using the bound $n$ on occurrences per label pair. Choose a uniform occurrence on the sublist and an independent uniform probe symbol. Repeat [relative activation §§4–5](relative-activation.md) with prior $\pi=.99\mu+.01\,{\rm Unif}$ for $\mu$ the actual row marginal, and $m=\lfloor(7/5)\log v_*\rfloor$ independent uniform symbols. For a probe $z$ with row sign $X=g(a,z)$ and conditional mean $\nu$ given the prefix under $\pi$, put
$$
 q=(1-|\nu|)/2,\quad \lambda=\epsilon/800,\quad
 B=(X-\nu)/(2\max(q,\lambda)),\quad Y_*=1_{B_b}(z)g(T_b z,c),
 \quad V_*=220+22\log(1/(16\epsilon)).
$$
The uncertainty estimate there gives $\Pr(q<\lambda)\le22\lambda+o(1)$ and
$$
       \limsup\mathbb E B^2\le
          (100+21\log(8/\epsilon))/.99<V_* .
$$
The strict inequality follows from $\log128<5$. In fact $\mathbb E (BY_*)^2\le V_*/2$ for large orders. At fixed $a$ and prefix, $B^2$ is a bounded function of $z$, while the multiplicity of each $b$ on this row is at most $n$. Remove $H(b,z)$ by its cut bound. Similarly the baseline $BXh(s,z)H(b,z)$ has mean $o(1)$ by cut at fixed $a,b$, since $s$ determines an occurrence. Since $BX\ge0$ and $BX\ge1$ at $q\ge\lambda$,
$$
                   \mathbb E BY_*\ge \epsilon/4-44\lambda-o(1).
$$
All constants here are fixed before taking the limit.

Take $t_*=\epsilon\,220/(1600V_*)$, so $t_*/\lambda\le1/2$. Jensen for the logarithm gives a product expectation with exponent in $v_*$ at least
$$
 \frac75\, t_*(\epsilon/4-44\lambda-t_*V_*/2)-o(1)
                       >\gamma(\epsilon)
$$
with fixed slack. The product of $1+t_*BY_*$ has integral one under the prior at fixed $b,c$ and symbols by successive conditioning. Thus its expectation on the sublist is $O(v_*^{\gamma(\epsilon)})$ by counting multiplicities and using $\pi\ge .01\,{\rm Unif}$. This contradicts positive mass for any fixed $C$. Hence own multiplicity divided by $R$ escapes every fixed bound in occurrence probability. Apply [fresh flip (5)](fresh-flip.md) to the discrepancy sets at tips after a slow cutoff, using the first active test, to get (4). The internal letter marginal is $O(1/n)$ by the triangle keys.

## 3. Obtaining the three initial marks

Write a cell as a row, label and symbol in that order. We want
$$
          xju,\quad you,\quad yiz,\quad xdz,\quad rit,\quad rov
$$
with all labels in $S$, $H(d,t)=H(j,v)=1$ and
$$
                       L(j,o)L(i,o)L(o,d)=1 .                         \tag{5}
$$
We do **not** require $F(x,o)$ or $H(o,t)$ in the sign argument. In fact we use $F(x,o)=0$ for the count.

At fixed $x,y,r$, list pairs $(o,j)$ with $xju,you$ real at some $u$, $j,o\in S$, $F(x,o)=0$, $L(j,o)=1$, and $rov$ real with $H(j,v)=1$. This is a matching on the two label copies. Before the $r$ test the total normalized mass is at least
$$
              \frac{\rho^2}8 \left(1-\frac{\epsilon}{2-\epsilon}\right)-o(1).
$$
Indeed use the $01$ count of (2) at $j,o$ and remove the failed $L$ pairs by (3). For typical $j,o$ the number of possible $r$ is $(1/4+o(1))n$ by the cut of $H$, also valid here since each $j,o$ had at most $n$ choices.

Draw a second slot $(i,d)$ from the same list. Impose $H(o,z)=0$ where $z=P_i y=P_d x$. This retains half up to $o(1)$ by cut at each $x,y,r$, since $o$ and $z$ vary injectively in the two separate slots. By Cauchy the total mass in units $n^5$ is at least
$$
             \frac{\rho^4}{2048}
                   \left(1-\frac{\epsilon}{2-\epsilon}\right)^2-o(1).   \tag{6}
$$
The last two failures in (5) now cost little, **each at a different endpoint**.

* If $d_{io}>1-\epsilon$, then $(y,i,z)$ has type $10$ against $o$. By (2)–(3) the number of such $y,i,o$ in units $n^3$ is at most $\rho^2\epsilon/[8(2-\epsilon)]+o(1)$. For given $y,i,o$ the symbols $u,z$ are known. Allow $x$ with $G_S(x,u)G_S(x,z)=1$.
* If $d_{od}>1-\epsilon$, then $(x,d,z)$ has type $00$ against $o$. By skew and (2)–(3) the same bound holds on $x,d,o$. Allow $y$ with $F(y,o)G_S(x,P_o y)G_S(y,z)=1$.

Each completion determines the other labels. In both cases the remaining $r$ has at most $(1/4+o(1))n$ choices at typical $i,o$ by $F(r,i)F(r,o)=1$. The exceptional pairs cost $o(n^5)$ by the two list injections. In general both $x$ and $y$ completion counts above are bounded by $(\rho/2+o(1))n$ in mean using $G_S$ column degrees. The projected $z$ laws have bounded densities by Latin uniqueness. Thus the loss in units $n^5$ is at most
$$
                       \frac{\rho^3\epsilon}{32(2-\epsilon)}+o(1).    \tag{7}
$$
This is strictly below (6) at $\epsilon=\rho_0/36$ since $\rho\ge\rho_0$.

Under the additional cut assumption the two completion fractions instead equal $\rho^2/4$ and $\rho^2/8$ up to $o(1)$ in mean. For the first use common neighbours in $G_S$ on $u,z$, whose joint law is dominated by uniform by specifying $y$. For the second fix $o,x$ and apply the cut in $y,z$ to replace $G_S(y,z)$ in the sum over $y$, in absolute mean over $z$. The remaining sum is $\mathbb E_u H(o,u)G_S(x,u)=\rho/4+o_{L^1(o,x)}(1)$. The triple $o,x,z$ has bounded load since $x,z$ determine $d$. Thus (7) becomes
$$
                   \frac{3\rho^4\epsilon}{256(2-\epsilon)}+o(1),       \tag{8}
$$
strictly below (6) at $\epsilon=1/16$. This proves positive mass with (5) in both cases.

At fixed $x,o,t$ take two independent choices of this path, writing $k,l,e,Y,R,U,V,Z$ in place of $j,i,d,y,r,u,v,z$ on the second. Here $R,Y,Z$ in cell strings are vertex names. By Cauchy we have $\Omega(n^7)$ records with cells
$$
    xju,\ you,\ yiz,\ xdz,\ rit,\ rov,\ xkU,\ YoU,\ YlZ,\ xeZ,\ Rlt,\ RoV,\ KkV
$$
and marks $dt,et,jv,jo,io,oe$. A mixed-axis pair denotes an occupied projection. A pair of labels denotes $L$ in the given order. Drop all other restrictions. In particular $oe$ comes from $od$ on the second path. The parameters $x,t,o,j,k,i,l$ determine the entire array.

## 4. Insertion certificate

The following table supplies a checkable sequence. Each line gives the condition, seven independent coordinates, test vertex, and exchangeable coordinates for moving glue. A dash means apply (3) on two free label coordinates. With $rl,iV,ku$ add the respective cells $rlQ,aiV,cku$ immediately. For every other condition retain the indicated pair mark. The labels in $S$ are exactly the seven original formal labels throughout.

~~~text
ik ijklotu i -
il ijklotu i -
jl eijlorx j -
je eijlorx e -
eu eijlorx e jx
Yj eijlorx j elx
rl deilotx l it
iV ijkltxy i jltxy
ku aeiloux u elo
ye eijkrxY e jkY
Rd rtxyRVY R rtxy
dU aijloxU U ijo
ak diklotx k ilot
ci eiklrxy i ely
jQ cjklotz j cklotz
dZ djklxyR d jkly
kQ dikloxV k ioV
Kd adeilox d aeilo
~~~

Here is the verification procedure. From a basis mark its seven coordinates known. Repeatedly take an earlier cell with two known coordinates, decode the third by Latin uniqueness and reject on undefined values. Assign the new name the union of the two sets of basis coordinates used. This exhausts the cells, each introducing one coordinate. The change of variables is bijective on successful assignments since the original seven parameters decode by the same rule.

For each cut line the two displayed labels are in the basis. Every earlier cell or mark uses at most one of them, so fixing the other five coordinates gives a rectangle, and (3) retains a positive fraction. For the other lines the output is the other endpoint of the requested incidence. Its decoding omits the test. Each listed exchangeable coordinate is recovered from the output and the other five position coordinates using only cells decoded without the test. Every earlier cell and mark omits the test or at least one exchangeable coordinate. A singleton membership condition uses no more coordinates than an incident cell. Thus the product of earlier masks has precisely the form in [moving glue §4](ramsey/moving-glue.md). The conditional atom bound is $1/n$ by recovery. This proves positive mass after each line, with no numerical estimate on the removal constants.

For example, on the last line the test is $d$ and the output $K$. With $a,e,i,l,o,x$ given, one obtains $V=P_i a,\ R=T_o V,\ t=P_l R,\ r=T_i t$. To find $k$, use $Z=P_e x,\ Y=T_l Z,\ U=P_o Y,\ k=M_U x$. Thus $K=T_k V$. The five letters $a,e,i,l,o$ are separately exchangeable on this domain (for $l,o$ use the chain through $Y,U$). The marks involving the other half of the path still omit at least one of these letters whenever they use $d$. In particular the basis for this line keeps the row $K$ as an actual decoded coordinate. Using only $H(d,V)$ as the alternative activation need not allow the same order.

## 5. The contradiction and the scope of the calculation

The ordinary flips at $x$ with $j,k$ and at $t$ with $i,l$ give $H(j,U)=F(R,i)=0$. Write $w=P_jY$. Then $H(o,w)=F(a,o)=1$ by the flips at $Y,V$ respectively, and $H(l,w)=1$ by $H(e,u)=1$ followed by the flips at $x,Y$. These deductions do not use $F(x,o)$ or $H(o,t)$.

Use [three-input paths (7)](ramsey/three-input-paths.md). Its five negative swaps have both labels in $S$. For clarity the ten equalities use these data, with $J=T_j v$, $I=T_j Q$:

| Middle | Internal | Test row | Justification |
|---|---|---|---|
| $you$ | $e$ | $r$ | $oe$ |
| $xju$ | $e$ | $J$ | $je$ |
| $Yjw$ | $l$ | $J$ | $jl$ |
| $Yjw$ | $o$ | $I$ | $jo$ |
| $xju$ | $k$ | $I$ | $H(k,Q)$ |
| $rit$ | $l$ | $c$ | $il$ |
| $aiV$ | $o$ | $c$ | $io$ |
| $aiV$ | $k$ | $y$ | $ik$ |
| $xkU$ | $d$ | $K$ | $F(K,d)$ |
| $Rlt$ | $d$ | $Y$ | $H(d,Z)$ |

For a label pair use (4). The other three rows use the original active tests. For every swap or tested triangle the four required coordinates can be enlarged to a determining set of seven with three of the original parameters. Likewise each angle test extends by four. Thus the two error bounds $o(n^4),o(n^3)$ give $o(n^7)$ bad arrays. The five negations around the closed chain are impossible on the surviving positive mass. This proves (1).

[DATA] The [independent certificate](code/check_codex_pair_certificate.py) checks all 18 lines against this table, including 495 cell or mark tests, 50 recoveries using only position cells, and 51 upper-load bounds. It also checks the five swaps and ten equalities from the formal incidence maps and the rational margins of (6)–(8) and §2. The exploratory [chart enumerator](code/codex_pair_charts.cpp) and [order search](code/check_codex_pair_charts.py) used a smaller menu of auxiliary rows. No maximality of the displayed schedule is needed.

The loss of $\rho_0$ in (7) comes from allowing all completions of a fixed projection in an arbitrary $G_S$. The full host cut does not justify (8) on its own. None of these estimates gives a positive lower bound on both centre bits or on every labelled pair.
