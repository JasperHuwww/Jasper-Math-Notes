# Two rectangles with a common test and four crossed conditions

[PROOF, provisional hand proof] A counting lemma for **any** dense partial Latin square. This will allow different swaps in [the marked path argument](marked-paths.md) to use different ends of a word. All lower bounds here are qualitative. In particular no discrepancy hypothesis on the three shadows of the given square is made.

## 1. The configuration

Write a partial Latin square of density at least $\delta>0$ as $L\subset X\times Y\times Z$, all parts of size $n$. Write $P_b x=u$, $T_b u=x$, $L(x,u)=b$ for its three partial operations, and $F,H$ for its $XY,YZ$ shadows. Here $F,H$ are indicators. They refer only to $L$.

Use free variables $x,o,t$ in $X,Y,Z$. A first path is specified by $j,i\in Y$. Require the rectangle and the two test edges
$$
 \begin{array}{llll}
  (x,j,u), &(y,o,u), &(y,i,z), &(x,d,z),\\
  (r,i,t), &(r,o,v),
 \end{array}                                                       \tag{1}
$$
all in $L$, together with
$$
           F(x,o)=H(o,t)=H(d,t)=H(j,v)=1.                        \tag{2}
$$
The letters $u,y,z,d,r,v$ are determined. A second path uses $k,l$ in place of $j,i$ and $u',y',z',e,r',v'$ in place of $u,y,z,d,r,v$, with the same $x,o,t$. Require also
$$
       F(y',j)=H(i,v')=H(d,u')=H(e,u)=1.                          \tag{3}
$$

**Claim.** There are $\Omega_\delta(n^7)$ choices of the seven free indices $x,o,t,j,i,k,l$. Indices may coincide. The variables $y,r$ may be used instead of $j,i$ at fixed $x,o,t$, since $u=P_o y$, $j=L(x,u)$ and $i=L(r,t)$. This change and its inverse are injective on the relevant domains.

## 2. Reciprocal incidences

Here is a subsequence convention for indicators $A=A_n$ on two $n$-sets. There are step kernels $P=P_n\in[0,1]$ with
$$
 \|A-P\|_\square=o(1)
$$
and, for every fixed $\epsilon>0$, kernels $P^0$ constant on boundedly many row and column classes such that $\|P-P^0\|_1\le\epsilon$ for large $n$. All these norms have probability normalization. To see this, build nested rectangular partitions by cut energy increment to errors $1/j$ for successive positive integers $j$. For any fixed depth sizes are bounded independently of $n$, since each failed test splits classes on the two sides by a cut and increases squared conditional mean by at least $1/j^2$. Pass to a subsequence with convergent energies at each depth. Choose the depth of $P$ tending to infinity so slowly that its energy tends to the limit of these limiting energies. Orthogonality to each coarser partition gives the required approximation, with $P^0$ a coarser conditional mean of $A$. We may arrange this simultaneously for $F,H$, with approximants denoted by $P_F,P_H$ (distinct from the matching notation). We will argue by contradiction on a subsequence with vanishing density in the claim.

Take at most $n^a$ indices $w$, each giving a matching $J_w$ contained in $A$, with
$$
       \sum_w |J_w|\ge c n^{a+1}.
$$
Suppose each pair $(s,b)\in A$ occurs at most $n^{a-1}$ times. We will use the following additional property. For any row set $C$ containing $s$, and any $b$, there are at most $|C| n^{a-1}$ ordered pairs of slots
$$
          (s,h),(s',b)\in J_w,\qquad s'\in C                      \tag{4}
$$
with $s,b$ prescribed, summed over $w$. We then get $\Omega(n^{a+2})$ ordered pairs of slots with
$$
                    A(s,b)=1,\qquad P(s',h)\ge\gamma              \tag{5}
$$
for some fixed $\gamma>0$.

Indeed choose $\eta=c/4$, and a fixed coarse $P^0$ to precision $\epsilon$ sufficiently small in terms of $c$ alone. Delete slots with $P^0(s,h)<\eta$. The deleted mass in units $n^{a+1}$ is at most $\eta$ by the load bound and the conditional mean property. Use only pairs with both rows in the same row class $C$ of $P^0$, weighting each by $n/|C|$. The total in units $n^{a+2}$ is at least $(c-\eta)^2$ by Jensen, summing squares of relative list sizes in each class. In this weighted law each of the two cross marginals is bounded by the uniform law on row-column pairs, by (4) and symmetry. The weighted average here and below is unnormalized.

Insert $A(s,b)$ into this sum. At fixed $w,C$ the two slots range independently and both component maps of the matching are injective. Thus replacing $A$ by $P$ costs $o(1)$ for fixed coarse partition. For classes of size below $\tau n$ drop their contribution first, at most $\tau$ times the fixed number of classes, since each has at most $|C|$ slots per list. Then let $\tau$ decrease to zero. Replacing $P$ by $P^0$ costs at most $\epsilon$ by the marginal bound. Now $P^0(s,b)=P^0(s',b)\ge\eta$. Likewise $P^0(s',h)\ge\eta$, so restricting to $P(s',h)\ge\eta/2$ costs at most $2\epsilon/\eta$ on the original weighted sum. We have a positive weighted lower bound if $\eta(c-\eta)^2>\epsilon+2\epsilon/\eta$. Discard the tiny classes at fixed sufficiently small $\tau$, then undo the bounded weights to prove (5).

## 3. A path with three positive step entries

We will obtain $\Omega(n^5)$ choices in (1)–(2) with the additional **step** conditions
$$
              P_F(y,j),\ P_H(d,u),\ P_H(i,v)\ \ge\gamma           \tag{6}
$$
for some fixed $\gamma>0$. No actual edges are sought at these three positions.

First apply §2 to $F$ with lists indexed by $u$, consisting of the matching at $u$ on $X,Y$. The load is one, and in (4) specifying $s',b$ determines $u$. We get $\Omega(n^3)$ choices of $x,y,u$ with
$$
       (x,k,u),(y,q,u)\in L,\qquad F(x,q)=1,\quad P_F(y,k)\ge\gamma_0.
$$
At fixed $q,k$ the data are specified by $y$. Take a second such choice $r,v$ at these same labels, using $r$ in place of $y$ and a fresh row in place of $x$. By Cauchy there are $\Omega(n^4)$ choices. In particular
$$
     (r,q,v)\in L,\quad H(k,v)=1,\quad P_F(r,k)\ge\gamma_0 .
$$
The fresh row is determined by $k,v$. Thus each choice is recovered from $x,y,r,q$.

At fixed $x,y,r$ make a list of the resulting $(q,v)$ in $H$. This is a matching by injectivity at $r$. Each pair $q,v$ fixes $r$ and has load at most $n^2$. Denote the list size averaged in full units by $c$, bounded below by a fixed positive number. Apply the argument of §2 with the following refinement. Take a coarse $P_H^0$ of precision $\epsilon$ and discard slots for which either $P_H^0(q,v)$ or $P_H^0(k,u)$ is below $\eta=c/4$. The loss is at most $2\eta$, since fixing $k,u$ fixes $x$ and leaves at most $n^2$ choices for $y,r$. Group $q$ by its row class and the column class of $u=P_q y$ at the same time, with an extra class for undefined images. These classes depend on $y$ alone. Couple two $q$ choices in the same class at weight $n$ divided by its size, as in §2. Use $o,i$ for these choices and $v,t$ for their paired symbols, $j,d$ for their associated $k$ values. Thus $u=P_o y$, $z=P_i y$.

Before any restrictions this coupling draws $x,y,r$ independently uniformly and $o,i$ with uniform individual laws given $y$. Both cross marginals $(o,t),(i,v)$ are dominated by the uniform law by varying $r$, and so is $(d,u)$ by varying $x$ to determine $d=L(x,z)$. Insert $H(o,t)$ by the cut argument of §2, since the classes are fixed at each list. Its coarse value equals $P_H^0(i,t)\ge\eta$. The coarse values on $(i,v),(d,u)$ equal those on $(o,v),(d,z)$ respectively, also at least $\eta$. Thus we can retain $P_H(i,v),P_H(d,u)\ge\eta/2$ at additional weighted cost at most $4\epsilon/\eta$. Use a fixed lower bound for $c$ in choosing $\eta,\epsilon$ and discard tiny classes as in §2. This gives (1)–(2) with (6), decreasing $\gamma$ if necessary.

## 4. Crossing two paths

Retain the paths of §3. Choose two of them with the same $x,o,t$, independently in counting measure. We first insert (3) by replacing its **four** indicators by their respective step kernels, at total cost $o(n^7)$ even with arbitrary separate restrictions on the paths. To verify this, work at fixed $x,o,t$ on indices $(j,i),(k,l)$.

* Take $H(d,u')$ first. Fix $j,l$ and vary $i,k$. Each other factor depends on at most one of $i,k$. The map $i\mapsto d$ is injective since $y$ is fixed, $z=P_i y$ and $d=L(x,z)$. Also $k\mapsto u'$ is injective. Likewise replace $H(e,u)$ fixing $i,k$ and varying $j,l$.
* Next replace $F(y',j)$ at fixed $i,l$. The maps $k\mapsto y'$ and $j\mapsto j$ are injective. For the other two step kernels involving $d,e$ first use bounded step approximations and expand their rectangles, separating $j,k$.
* Finally replace $H(i,v')$ at fixed $j,k$ by injectivity of $l\mapsto v'$.

Every bounded step approximation here can first have arbitrarily small fixed $L^1$ error, since each pair of tested coordinates is dominated by the uniform law after dropping the other factors, by the same injectivities. Take $n\to\infty$ and then the precision to zero. The statement also holds with the two paths restricted by any bounded number of fixed class coincidences, by expanding the classes.

To see positivity with the step kernels we explain a weighted version of this last count. Choose bounded coarse approximations $P_F^0,P_H^0$ at precision $\epsilon$, to be fixed in terms of $\gamma$ and the density in §3. At fixed $o$ classify pairs $y,r$ by the joint class of $y$ in the row partition of $P_F^0$ and $P_o y$ in the column partition of $P_H^0$, and separately by the column class of $P_o r$ in $P_H^0$. Use a null class for undefined images. Require $y,y'$ to have the same class and $r,r'$ to have the same joint class. Weight by $n/|C_y|$ times $n/|C_{o,r}|$, where the two class sizes refer to subsets of $X$. Since the allowed indices at fixed $x,o,t$ are a subset of $X^2$ in $y,r$, Jensen gives a fixed positive mass $c_1$ in units $n^7$, the square of the lower density in §3. Classes smaller than $\tau n$ cost at most twice the total class bound times $\tau$ by dropping all path restrictions. For the other classes the replacements above still work, since the weights are bounded at fixed $\tau$ and the classes are fixed at each $o$.

In the weighted law, all the pairs used in (3) and (6) on either path have marginal at most the uniform law. Indeed before requiring the paths sample uniform $o,x,t$ and conditionally sample $y,y'$ and $r,r'$ by two independent same-class couplings of uniform variables. Given $o$, all individual marginals are uniform. For the $F$ pairs involving $j,k$ vary $x$ at fixed $o,y,y'$ (labels determined by $x$ at the fixed symbol). For $H$ pairs involving $d,e$ vary $x$ also fixing $r,r',t$, with $u,u'$ given by $o,y,y'$. For the remaining $H$ pairs use injectivity in $t$ of $i=L(r,t)$ or $l=L(r',t)$, with the opposite symbol determined by $o,r,r'$. Undefined terms have zero weight.

Thus outside weighted mass $O(\epsilon/\gamma)$, the coarse approximants on both diagonals (6) are at least $\gamma/2$, and the step kernels on the four crosses differ from their coarse versions by at most $\gamma/4$. The four coarse cross values are diagonal values by the class equalities. Take $\epsilon$ sufficiently small, then $\tau$ sufficiently small, to retain weight at least $c_1/2$ with all four step factors at least $\gamma/4$. Undo the replacements and then the bounded weights. This proves the claimed positive lower bound and contradicts the contrary subsequence.

## 5. Three extra signs in a half host

Suppose now that $L$ is a positive-density edge subset of a half host $E$ with $N=o(n^3)$. Retain the notation $F,H$ for **marked** projections, and explicitly write $F_E,H_E$ for host projections. In (1)–(3) define $a=T_i v'$ and $w=P_j y'$ using the marked crosses of (3). There are still $\Omega(n^7)$ choices after imposing
$$
      H_E(j,u')=0,\qquad F_E(r',i)=0,\qquad F_E(a,k)=1.           \tag{7}
$$
In particular on all but $o(n^7)$ of these choices,
$$
      H_E(k,u)=1,\qquad F_E(r,l)=1,\qquad H_E(l,w)=1.             \tag{8}
$$

Here is a proof with the order of approximations made explicit. We will apply [moving glue §§1,3](ramsey/moving-glue.md) only to actual masks. A lower bound given by removal on a fixed step rectangle might be smaller than the error used to approximate a step kernel. We avoid that issue by counting the two free second labels at fixed first labels **uniformly** before using moving glue.

We use the following form of [the list lemma](marked-octahedra.md). For at most $n^a$ indexed matchings in a bipartite graph on $n+n$ vertices, with edge load at most $n^{a-1}$ and total length $\Omega(n^{a+1})$, there are $\Omega(n^{a+2})$ ordered pairs of slots in one list with the first left endpoint adjacent to the second right endpoint. Indeed sample $n$ indices with replacement, padding to $n^a$ by empty lists. Each edge has probability at most $1/n$ per sample, so the expected distinct edge count is at least half the expected total length. With positive probability one gets $\Omega(n^2)$ distinct edges. Assign each to one sample containing it to get that many edge-disjoint triangles on the two parts and the sample indices. Graph removal and expectation give the result.

For each $x,o,t$ view the paths (1)–(2) with (6) as a matrix $A(j,i)$. The dependence on $x,o,t$ will be suppressed. Put $u_j=P_j x$, $y_j=T_o u_j$, $r_i=T_i t$, $v_i=P_o r_i$, and $d(j,i)=L(x,P_i y_j)$ on used slots. Values needed only on a zero term may be left undefined. Define
$$
     J(j,k)=\mathbb E_{i,l} A(j,i) A(k,l) P_H(i,v_l).
$$
There is a fixed $c>0$ with $\Omega(n^4)$ choices of $x,o,t,j$ satisfying $J(j,j)\ge c$. Indeed at these four indices list $(i,v_i)$ for all the paths, a matching in $1_{\{P_H\ge\gamma\}}$. The length sum is $\Omega(n^5)$, the load at most $n^3$ since $x,o,j$ with $i,v_i$ recover $r_i,t$. Use the list lemma and average.

On these good $j$ form a bounded number of classes at each $x,o,t$, retaining $\Omega(n^4)$ choices, such that for any two retained $j,k$ in the same class,
$$
        J(j,k)\ge c/2,\qquad
        \|P_H(\cdot,u_j)-P_H(\cdot,u_k)\|_1\le c\gamma/64.        \tag{9}
$$
For the first condition approximate $P_H$ in $L^1$ to error below $c/16$ by its bounded coarse partition. The cost in every $J$ is at most that error since $l\mapsto v_l$ is injective. For each column class of that partition quantize the total mass in $l$ of $A(k,l)$ with $v_l$ in that class. A sufficiently fine fixed mesh makes the sum of quantization errors below $c/16$, so the coarse values at $(j,j)$ and $(j,k)$ are within $c/8$. For the second condition take a finer fixed partition and discard symbols with column error above $c\gamma/128$. Their number can be made arbitrarily small relative to $n$ before the exact class count is used. Each $j\mapsto u_j$ is injective. Retain the column class of $u_j$ in this finer partition as part of the name.

At these same-class pairs we have uniformly
$$
 \mathbb E_{i,l} A(j,i)A(k,l) H(i,v_l)
               P_H(d(j,i),u_k) P_H(d(k,l),u_j) \ \gg 1               \tag{10}
$$
For the first of the two step factors use $P_H(d(j,i),u_j)\ge\gamma$ and (9). At most $c/32$ of the $i$ can lose more than $\gamma/2$ by injectivity of $i\mapsto d(j,i)$. The same loss bound holds on $l$. Use (9) and replace $P_H(i,v_l)$ by $H(i,v_l)$ by cut uniformly, since the two other factors are separate at fixed $j,k$.

We still need many same-class pairs with $F(y_k,j)=1$. At each $x,o,t$ list the matching $(y_j,j)$ of retained indices inside each class, in the graph $1_{\{P_F\ge\gamma\}}$. Choose a largest class. It retains a fixed positive fraction. A slot has load at most $n^2$, since $o,t$ fix $u_j,x$ given $y_j,j$. Hence $\Omega(n^5)$ pairs have $P_F(y_k,j)\ge\gamma$ by the list lemma, and the same order have $F(y_k,j)=1$ by the cut at fixed $x,o,t$.

Insert $H_E(j,u_k)=0$ on this last family. Freeze $x,t$ and use position $(o,y_k)\mapsto u_k=P_o y_k$ in $L$ with test $j$. The label $k=L(x,u_k)$ is determined by the position. Class membership of $j$ is a mask on $o,j$, and class membership of $k$ a position mark. Split by the boundedly many class names. The remaining cross $F(y_k,j)$ is precisely a mask on $y_k,j$. Moving glue gives positive mass with the desired negative sign. Here and below a fixed number of external variables can be frozen since a positive global mass gives a positive proportion of choices with uniformly positive fiber mass. All the indicated reparametrizations are injective in both directions on the tested domains.

Now sum (10) in the stated step version, to obtain $\Omega(n^7)$ choices with this first extra sign. Restore the last two factors to actual $H$ by the first bullet in §4. The new factor $H_E(j,u_k)$ and class restrictions depend only on $j,k$ at fixed $x,o,t$. Drop all the auxiliary path and class restrictions, retaining just (1)–(3) and the first extra sign.

For the second sign freeze $x,t,j,k$. Use position $(o,v')\mapsto r'=T_o v'$ in $L$ with test $i$. Here $u,u'$ are fixed, $l=L(r',t)$, $y=T_o u$, $y'=T_o u'$. Every factor is a position mark or a mask on $o,i$ or $v',i$. This includes $H(i,v')$, the previously imposed first sign, $H(d,u')$ with $d$ determined by $o,i$, and $H(e,u)$ with $e$ determined by the position. Moving glue inserts $F_E(r',i)=0$.

Finally freeze $x,o,t,j$. Use position $(i,v')\mapsto a=T_i v'$ in $L$ with test $k$. Now $r',l$ depend only on $v'$, $y',u'$ only on $k$, and $d$ only on $i$. Thus $H(d,u')$ is a mask on $i,k$, and $H(e,u)$ a mask on $v',k$. All remaining conditions are allowed as well. This gives the last sign of (7).

The first two signs of (8) follow by flips at $x,t$ respectively. For the last, $H(e,u)=1$ gives $H_E(j,z')=0$ at $x$. At $y'$ this gives $H_E(l,w)=1$. Each exceptional flip has at most $n^4$ lifts. For instance $(x,j,e)$ leaves $o,t,k$ free and then $z'=P_e x$, $y'=T_o P_k x$ fix $l$, with $i$ free. Given $y',j,l$ one may specify $o,k$ to recover $x$, leaving $t,i$. This proves (7)–(8).
