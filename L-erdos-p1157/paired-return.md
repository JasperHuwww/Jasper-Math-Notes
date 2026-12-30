# A cubic saving by returning along the paired column

[PROOF, provisional hand proof for independent audit] This strengthens [small budgets](small-budgets.md). The last step of core resampling used extrapolation from agreement or disagreement on the paired core to the whole table. Here a second actual angle replaces that step. We retain the need to pay for a conditional sampling test with only order $r^2 n$ common inputs.

## 1. Conclusion

In the setting of [ambiguity cost §1](ambiguity-cost.md), for an absolute $c>0$ and all sufficiently small fixed $b>0$, the log covering number in bits per $n^2$ has upper limit at most
$$
      \frac{(3-\sqrt{9-64b})^2}{128}-c b^3.                       \tag{1}
$$
This is at density tending to half with $\limsup N/n^2\le b$, in vanishing relative cell-edit distance. No specific value of $c$ is given. The improvement is in the cubic term. The leading term is still $(8/9)b^2$.

## 2. Scales from the budget

Suppose to the contrary that the filling exponent approaches $\Psi(b)$ with loss $o(b^3)$ as $b\downarrow0$. This suffices by the same uniform interpretation as in small budgets §1. Use the same order of limits, $8b=3r-2r^2$, $r\to0$, taking the fixed-budget limits first. Call fixed-budget errors made $o(r^{100})$ in full normalized units negligible. This refers to the same quantities as in small budgets §1. For convenience write the paired sets as $A,B,C$ and use $X_0,Y_0,Z_0$ for their complements.

Here are the changes in the estimates of small budgets §§2–4.

1. The limiting $t$ is in $[r^2-o(r^3),r^2]$. Thus $3r-\sum a_i=o(r^2)$ and $\sum_{i<j}(a_i a_j-t)=o(r^3)$. As in that proof $\mathbb E(A_*-1)_+=o(r^2)$ and similarly on the other parts. The three probabilities of class size two are asymptotic to $r$, have sum $3r+o(r^2)$ and pair products $r^2+o(r^3)$. Each paired set has size $(r+o(r))n$.
2. There are $o(r^3 n^2)$ cells with exactly two paired vertices. The number incident to at least one paired vertex is $(3r-2r^2+o(r^2))n^2/2$. Therefore the total excess witness incidence beyond one on these cells, plus all witness incidences at cells of type $000$, is $o(r^2 n^2)$. This uses both charges for a prescribed mate as in small budgets §3. Outside $o(r^2 n^2)$ losses we again have the prescribed Pasches with the propagated neighbourhood agreements to negligible error. In each mixed type these Pasches have exactly the prescribed paired part and both other parts in the complements.
3. Drop vertices of the complements at which the witness load is above $.01n$, or either degree is atypical. This costs $o(r^2 n)$ vertices on each part, since the nonexcess cost at any such vertex is $O(rn)$. Among the remaining vertices, two distinct rows with $G$ distance at most $.001n$ have $F$ intersection at most $.011n$ by the load bound. Each row has at most one such partner as in small budgets §4. The same holds with the two shadows exchanged, in all parts.
4. The $001$ Pasches give involutions $P_X,P_Y$ on the complements preserving $G,H$ respectively, with negligible neighbourhood error. Similarly use $Q_X$ from $010$ preserving $F$ and $Q_Y$ from $100$ preserving $F$. All are extended by fixing uncovered vertices. Each misses only $o(rn)$ vertices, since each typical vertex sees $(r/2+o(r))n$ incidences to the corresponding paired part and the total lost is $o(r^2 n^2)$. They give the prescribed partners on all but $o(r^2 n^2)$ mixed cells of each type. In particular $P_X$ complements $F$ on $B$ except at $o(r^2 n^2)$ positions. Indeed simultaneous hits with distinct rows give a witness by $G$ proximity. If this were the prescribed $010$ Pasch then these rows would also have $F$ proximity, impossible by the intersection bound. The fixed rows cost $o(rn)|B|$. Use the cut degree to $B$ to count simultaneous misses.
5. The type $010$ positions in $X_0\times Z_0$ are preserved by $P_X$ up to $o(r^2 n^2)$ errors. Use the symbol-side product in [core resampling (3)](core-resampling.md), multiplied by the indicator that the symbol is moved by the corresponding mixed involution. This avoids paying for all the rows at the fixed symbols, as in small budgets §4. Thus almost every such position has the two actual cells
$$
                   (x,b,t),\qquad (P_X x,b',t),\quad b,b'\in B     \tag{2}
$$
in distinct paired column classes. Here $b$ in a cell denotes a column. The comparison law is uniform on $(r/2+o(r))n^2$ positions. Its $x,t$ marginals are $O(1/n)$, its $b,b'$ marginals $O(1/(rn))$, and each of the two actual cells has atom $O(1/(rn^2))$.

The little-oh errors in these steps are summed errors at the indicated scales. We next use this before conditioning at any particular comparison key.

## 3. What is required in the core

Write
$$
 I_b=\{a\in A:F(a,b)=1\},\qquad J_b=\{c\in C:H(b,c)=1\},
$$
and similarly at $b'$. We need only
$$
                   \mathbb E |I_b\cap I_{b'}|=o(rn).               \tag{3}
$$
For clarity we give the estimates for this version of the argument. Write $I=I_b\cap I_{b'}$, $S=\{c\in C:G(x,c)=1\}$, $R=\{a\in A:G(a,t)=1\}$. As in core resampling §§3–4 we have
$$
 \mathbb E|(J_b\triangle J_{b'})\cap S|=o(r^2 n),\qquad
                   |J_b\cap S|=(r/4+o(r))n                        \tag{4}
$$
with the second estimate off vanishing probability. The first uses that the $o(r^2 n^2)$ failures of the $001$ prescriptions are sampled by an $x$ marginal of order $1/n$. At each good $(x,y,c)$ use the other cell $(P_Xx,P_Yy,c)$ at the same $c$, the two flips from (2) and $H$ agreement on the $P_Y$ pair. The fixed-budget flip and propagation errors are negligible after division by $r$. For the second estimate use the cut on $S$ against $J_b$ and the atom bound on $x,b$.

The true matchings at $b,b'$ on the core miss $o(r^2 n)$ members of their projected sets in mean, by the $o(r^3 n^2)$ two-paired count and the column marginals. They carry $A\setminus R$ into $S$ and $R$ outside $S$ up to negligible flip errors. Let $E_{bb'}$ count both-positive angles at a common $a\in A$ with two core cells on $b,b'$ in different paired classes. Its sum is $o(r^2 n^2)$ by the witness excess, so its expectation is $o(rn)$. By (4), a common row outside $R$ gives such an angle except for the stated losses. Thus
$$
                    |I\setminus R|\le E_{bb'}+D,\qquad
                             \mathbb E D=o(r^2 n).                \tag{5}
$$
We can restrict to $E_{bb'}\le r^2 n$ when proving (3). Indeed there are $o(n)$ larger-load pairs. On this list the cut of $G$ against $J_b\triangle J_{b'}$ transfers the first estimate in (4) to the whole of $C$, since each $x$ occurs at most once per pair. More precisely the sum in expectation of $|J_b\triangle J_{b'}|$ times the list indicator is $o(rn)$. For each pair, the error from replacing the intersection size by half the size sums over all $x$ to at most twice the cut discrepancy times $n^2$. Sum over the list and divide by the comparison count. A common row then gives a positive angle except at the cost of the missing core incidences and this symmetric difference. This proves (3) on the list.

If (3) fails on the remainder, condition at probability bounded away from zero on $|I|\ge\xi rn$ there. Then (5) gives $\mathbb E|I\setminus R|=o(r^2 n)$. The symbols in $J_b\cap J_{b'}\cap S$ have both preimages outside $R$ up to the stated errors. By (5) and injectivity almost all of these yield two negative crosses. Hence except for vanishing mass the key $(b,b')$ supports at least $rn/5$ double-negative angles, on a list of size $o(r^{90}n^2)$.

Discard keys of probability less than $r^{-20}/n^2$. Conditional on a retained key draw $t$ twice independently. Each conditional atom is $O(r^{19})$ by the $b,t$ atom bound and the marginal is $O(1/n)$. Thus repetitions cost $o(r^2 n)$ even at cost $n$ each, and every distinct pair has joint atom $O(r^{19}/n)$. The expected both-positive load is $o(r^2 n)$ by the global $O(n^2)$ load bound. But in the two inverse matchings from columns to rows at these symbols, restrict the outputs to $I$. They miss $o(r^2 n)$ such outputs in mean by (5). By Cauchy and conditional independence at least $(\xi r n-o(r^2 n))^2/n$ inputs are common in expectation. Each common input costs one positive angle except at most the sum of the missed amounts and the repetitions, a contradiction. This proves (3).

In particular, by the two near-half degrees to $A$, the expected number of $a\in A$ with $F(a,b)=F(a,b')=0$ is $o(rn)$. We make **no** extrapolation of this estimate to $X_0$.

## 4. A single bit change on a $000$ cell

For all but $o(r n^2)$ actual $(u,y,t)$ of type $000$, the cell
$$
                              (P_Xu,P_Yy,t)                        \tag{6}
$$
is actual as well. This assertion requires no prior four-point model. The needed tolerance for the number of exceptions is larger than in §3.

Both $P_Y$ and $Q_Y$ cover all but $o(rn)$ of $Y_0$, and similarly for $X_0$. On a moved pair of typical light vertices preserving one neighbourhood to negligible error, the other neighbourhoods are complementary up to $o(n)$. To justify the vanishing error, discard also vertices in the complements with more than $\sqrt r\,n$ witness incidences. These cost $o(rn)$ vertices by the $O(rn)$ nonexcess cost and the $o(r^2 n^2)$ total excess. Use injectivity on the common inputs of a moved pair as in §2 to bound the intersection of the other neighbourhoods by $(\sqrt r+o(1))n$. The degree bounds give the complement assertion. This applies at all but $o(rn)$ vertices including their partners.

Put $y'=P_Yy$. The cell $(u',y',t)$ exists by $H$ agreement except on a negligible set of starting positions. Its type is $000$ outside $o(r^2 n^2)$ exceptions. Indeed the $100$ projection in $Y_0\times Z_0$ is invariant under $P_Y$ to that accuracy by the same symbol-side product argument as for $010$ in §2, now using $H$ agreement. The transformation of the starting pair $y,t$ into $y',t$ is injective. Thus we can require all the typicality statements on the two actual cells and all the needed partners at a total cost $o(rn^2)$.

At the pivot $t$ compare the flips from these two cells with an actual $(w,d,t)$. We obtain
$$
                 F(u,d)=1-F(w,y),\qquad F(u',d)=1-F(w,y').
$$
The right sides are opposite for all but $o(n)$ inputs by the preceding complement assertion at $y,y'$ and injectivity. Thus $F_{u'}$ is close to the complement of $F_u$ on the active columns of $t$. This extends to all columns up to $o(n)$ errors. Indeed outside $B$ the two columns in a $Q_Y$ pair have almost identical $F$ values at both rows, and almost complementary $H$ values at $t$. For these last pointwise tests, sum the column errors first. The total $H$ complement error on the $Q_Y$ pairs is $o(n^2)$, but we need only $o(n)$ errors per tested $t$ outside $o(rn)$ symbols. The following stronger pointwise argument provides it.

For a fixed typical light $t\in Z_0$ count $Q_Y$ pairs with both $H$ values one there. If their two preimage rows at $t$ are in the common $F$ neighbourhood, this gives a witness at $t$. Otherwise charge an $F$ discrepancy between the columns. The latter errors summed over $t$ are negligible by the negligible $F$ agreement and injectivity of each column matching. Thus for all but $o(rn)$ symbols there are $o(n)$ such simultaneous hits, using the $\sqrt r\,n$ witness bound and bounded angle multiplicity. There are also only $o(n)$ simultaneous misses by the degree of $t$, the $o(n)$ columns in $B$ and the uncovered vertices. Likewise the pointwise $F$ agreement across $Q_Y$ fails at $o(n)$ columns at each of the two rows after excluding $o(rn)$ rows by negligible total agreement error. Hence the extension to almost all columns holds with the required exception count.

Now $F_{u'}$ is within $o(n)$ of $F_{P_Xu}$ by the complement assertion at $u$. If the two rows are distinct, they must be paired by $Q_X$ since $P_Xu$ can be required covered and there is at most one partner at distance $.001n$ among light rows. Here the $o(rn)$ exceptional vertices may be pulled back by $P_X$. In this case $(P_Xu,t)$ and $(u',t)$ are both active in $G$ up to negligible exceptions by $G$ agreement of $u,P_Xu$. These two rows now agree on $F$ to negligible tolerance by the actual $Q_X$ pairing. Thus except at negligible cost they produce a witness through $(u',y',t)$. Indeed at each $Q_X$ pair the images of their common symbols fail to lie in the common column set at most as many times as the $F$ distance, by injectivity. Summing uses each input pair $u',t$ at most once. This contradicts the $o(r^2 n^2)$ witness incidence budget on $000$ except for that many further cells. It follows that $u'=P_Xu$ outside $o(r n^2)$ losses, proving (6).

## 5. The final count

Use a comparison (2) and the set of columns $y$ with a prescribed $001$ Pasch at $(x,y,c)$ for some $c\in C$, respecting $P_X,P_Y$. Call this set $V_x$. Its size is $(r/2+o(r))n$ in mean absolute error at this scale over $x$ in (2). The cut of $H$ against $V_x$ and the atom bound on $x,t$ give
$$
               \mathbb E|\{y\in V_x:H(y,t)=1\}|=(r/4+o(r))n.       \tag{7}
$$
Take the actual $(u,y,t)$ at each such position. Since $F(x,y)=F(P_Xx,y)=1$ by the prescribed Pasch, the two flips at $t$ with (2) force
$$
                          F(u,b)=F(u,b')=0
$$
apart from negligible losses. The expected number with $u\in A$ is $o(rn)$ by §3 and injectivity. Thus an order $r^2 n^3$ count remains with the cell of type $000$.

Apply (6). Each discarded $y,t$ has at most $|C|$ choices of $x$ because $y\in V_x$ and $y,c$ determine $x$. Hence this costs $o(r^2 n^3)$ triples, precisely why §4 needed $o(r n^2)$ exceptions. Now $F(x,P_Yy)=1$ also holds by the **same** prescribed $001$ Pasch. The flip at $t$ between $(x,b,t)$ and $(P_Xu,P_Yy,t)$ forces $F(P_Xu,b)=0$. These are ordinary angles, with bounded multiplicity since the two actual cells recover $x,t,P_Yy$. However $F(u,b)=0$ as well, violating the $P_X$ complement rule on $B$. Each exceptional $u,b$ costs at most $n$ triples, since $t,b$ fixes $x$ and $u,t$ fixes $y$. The $o(r^2 n^2)$ complement errors therefore cost $o(r^2 n^3)$, contrary to (7).

This proves (1). Both applications of the flip at $t$ use the same physical cell $(x,b,t)$ and the same column $b$. Only the first application needs the second paired column $b'$.
